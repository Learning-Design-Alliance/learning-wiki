#!/usr/bin/env python3
"""
screen_sources.py — screen a defined universe of candidate sources by abstract, before anything is
ingested, so that "every source in it was reviewed" is a statement the record can back.

Topic search added volume by taking the top few hits per wiki topic, so there was never a list of
"the remaining ERIC and PubMed articles" to finish. This defines one: a universe is a saved query
against a source's own search API (UNIVERSES below), frozen as an id list, and every member gets a
recorded decision:

  1. --build <universe>   run the query, save each member's id, title, year and DOI to
                          eval/screening/<universe>.ndjson (committed), and its abstract to
                          eval/runs/screening/<universe>-abstracts.ndjson (ignored: abstracts are the
                          publishers', not ours to republish).
  2. --screen <universe>  two models from different families read each abstract against
                          INCLUSION.md. Their votes go to eval/screening/decisions.ndjson (committed).
  3. --record <universe>  settle each member: a source the manifest already holds is left as it is;
                          one both models exclude is written to sources/manifest.ndjson as rejected,
                          with its INCLUSION.md code; every other one passes, and is written to an
                          ingest queue (eval/runs/queues/screen-<universe>.ndjson) for a person to
                          approve. A split vote passes: INCLUSION.md's default is to include.

Nothing here ingests. A pass means "worth reading in full", and the full read happens only in an
approved batch, whose extraction can still reject it.

    python3 scripts/screen_sources.py --build pmc-teaching-trials
    python3 scripts/screen_sources.py --screen pmc-teaching-trials --limit 50   # pilot: check cost
    python3 scripts/screen_sources.py --screen pmc-teaching-trials
    python3 scripts/screen_sources.py --record pmc-teaching-trials
    python3 scripts/screen_sources.py --summary

The arXiv universe needed a second, narrower pass (maintainer, 2026-11-16). Its first screen passed
physics written "for teaching" (a derivation, an apparatus, a history piece) as being about learning,
and about half the sources of the first arXiv batch were that. --rescope re-asks every member still
passing with SCOPE_PROMPT, the subject test alone; both models excluding makes it out-of-scope, and a
split keeps it, as INCLUSION.md's default is to include. Its abstracts cache is rebuilt from DataCite
(each arXiv paper's own DOI record carries its abstract) when the snapshot is not at hand:

    python3 scripts/screen_sources.py --abstracts arxiv-education-research
    python3 scripts/screen_sources.py --screen arxiv-education-research --rescope
    python3 scripts/screen_sources.py --record arxiv-education-research --apply

A universe is frozen, so newly published sources come in as dated ADDITIONS (maintainer, 2026-12-17:
"build the monthly refresh"). --refresh <universe> runs a refresh query (REFRESH below, recorded in the
addition's header) and keeps only sources no earlier file of that universe holds, by id or DOI, writing
eval/screening/<universe>--<YYYY-MM-DD>.ndjson. An addition is screened and recorded like a universe, by
its own name, and rebuild_queues.py puts its passes in the sweep's refresh queue:

    python3 scripts/screen_sources.py --refresh pmc-teaching-trials
    python3 scripts/screen_sources.py --screen pmc-teaching-trials--2026-12-17
    python3 scripts/screen_sources.py --record pmc-teaching-trials--2026-12-17 --apply

The refresh queries differ from the frozen ones only where time does: PubMed Central asks for records
PubMed added since the universe's last file (Entrez date), with no upper publication year; ERIC re-runs
its query with the upper year set to this year; OpenAlex reads this year and last year with no citation
minimum, because a new paper has not had time to be cited. arXiv's own interfaces refuse automated
clients (export.arxiv.org's robots.txt disallows everything), so its refresh reads DataCite, which
registers every arXiv paper (10.48550/arXiv.<id>) with its categories, abstract and creation date: the
papers created since 45 days before the universe's last file, per category, through the same filter the
snapshot build applies. scripts/sweep/refresh.sh runs all four; README.md there has the monthly routine.
"""
import argparse
import collections
import concurrent.futures
import html
import json
import os
import re
import sys
import time
import xml.etree.ElementTree as ET
from datetime import date, timedelta
from pathlib import Path

import requests

WIKI_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(WIKI_ROOT))
import okf_lib  # noqa: E402

SCREEN_DIR = WIKI_ROOT / "eval" / "screening"
DECISIONS = SCREEN_DIR / "decisions.ndjson"
CACHE_DIR = WIKI_ROOT / "eval" / "runs" / "screening"
QUEUE_DIR = WIKI_ROOT / "eval" / "runs" / "queues"
MODELS = ("z-ai/glm-5.3-flash", "openai/gpt-5.6-luna")
EXCLUDE_CODES = ("opinion-piece", "out-of-scope", "no-ingestable-content")
CONTACT = os.environ.get("EVAL_HARNESS_CONTACT_EMAIL", "contact@learningdesignalliance.org")

ERIC_URL = "https://api.ies.ed.gov/eric/"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

# A universe's query is part of its definition: changing one is defining a new universe, so give it
# a new name rather than editing a query whose members were already screened.
UNIVERSES = {
    "eric-intervention-studies": {
        "source": "eric",
        "query": ('e_fulltextauth:1 AND peerreviewed:T AND publicationdateyear:[2010 TO 2026] AND '
                  'publicationtype:"Reports - Research" AND '
                  '(subject:"Instructional Effectiveness" OR subject:"Intervention" OR subject:"Teaching Methods") AND '
                  '(subject:"Experimental Groups" OR subject:"Quasiexperimental Design" OR '
                  'subject:"Randomized Controlled Trials" OR subject:"Control Groups" OR subject:"Meta Analysis")'),
        "note": "ERIC-hosted full text, peer reviewed, research reports since 2010, indexed as instruction "
                "or intervention studies with an experimental, quasi-experimental, RCT or meta-analytic design",
    },
    "pmc-teaching-trials": {
        "source": "pmc",
        "query": ('open access[filter] AND ("Teaching"[MeSH Major Topic] OR "Educational Measurement"[MeSH Major Topic] '
                  'OR "Computer-Assisted Instruction"[MeSH Major Topic] OR "Simulation Training"[MeSH Major Topic]) '
                  'AND (randomized controlled trial[pt] OR meta-analysis[pt]) AND 2010:2026[pdat]'),
        "note": "PMC open access since 2010, with teaching, educational measurement, computer-assisted "
                "instruction or simulation training as a major MeSH topic, typed RCT or meta-analysis",
    },
    # arXiv's search API is closed to automated clients (robots.txt), so this universe is read from the
    # Kaggle metadata snapshot (--snapshot, or ARXIV_SNAPSHOT). Its query is the filter below, applied to
    # every record: physics.ed-ph in any category, or a primary category among ARXIV_CS_CATEGORIES with
    # an education term and a learning-outcome term in the title or abstract.
    # OpenAlex (2026-11-28, after the pilot in eval/openalex-pilot/): papers PubMed, ERIC and arXiv index
    # poorly. A raw topic sweep is mostly regional, non-English or descriptive (199 of a 200 sample were new
    # to the wiki, and few were usable), so the universe is narrowed to the 100 journals the wiki already
    # cites most (eval/screening/openalex-venues.json, frozen when built), education and educational
    # psychology topics, English, open access, cited 10+ times, and a title or abstract naming a synthesis
    # or a trial (OPENALEX_DESIGN).
    "openalex-education-syntheses-trials": {
        "source": "openalex",
        "query": ("primary_location.source.id in eval/screening/openalex-venues.json, "
                  "primary_topic.subfield.id:3304|3204, type:article, has_doi, is_oa, language:en, "
                  "publication_year 2005 on (one query a year), cited_by_count > 9; title+abstract match OPENALEX_DESIGN"),
        "note": "OpenAlex articles in the 100 journals the wiki cites most, on education or educational "
                "psychology, English, open access, cited 10+ times, naming a synthesis or a trial",
    },
    # Interface and interaction design bearing on learning (maintainer, 2026-12-21; INCLUSION.md). Two parts:
    # works in OpenAlex's Human-Computer Interaction subfield whose title or abstract names learners or
    # education, and works in education or educational psychology whose TITLE names an interface concept;
    # both English, open access, cited 10+ times, since 2005, with an evidence design or a usability study
    # named in the title or abstract (HCI_EVIDENCE). The ten-synthesis pilot (eval/runs/queues/hci-pilot*)
    # came first; seven of its ten were paywalled, hence open access only.
    "openalex-hci-learning": {
        "source": "openalex-hci",
        "query": ("[primary_topic.subfield.id:1709, title+abstract match HCI_EDU] or "
                  "[primary_topic.subfield.id:3304|3204, title match HCI_TERMS]; type:article, has_doi, is_oa, "
                  "language:en, publication_year 2005 on (one query a year), cited_by_count > 9; "
                  "title+abstract match HCI_EVIDENCE"),
        "note": "OpenAlex: HCI papers about learners or education, and education papers whose title names an "
                "interface concept, English, open access, cited 10+ times, naming an evidence design or usability study",
    },
    "arxiv-education-research": {
        "source": "arxiv",
        "query": "categories contains physics.ed-ph; or primary in cs.CY, cs.HC, cs.AI, cs.CL, cs.LG, stat.AP "
                 "and title+abstract match ARXIV_EDU and ARXIV_OUTCOME",
        "note": "arXiv physics education research, and computing and statistics papers about learners "
                "or instruction that name a learning outcome or an experimental design",
    },
}

ARXIV_CS_CATEGORIES = ("cs.CY", "cs.HC", "cs.AI", "cs.CL", "cs.LG", "stat.AP")
ARXIV_EDU = re.compile(r"\b(students?|learners?|pupils?|classroom|teachers?|tutor(ing)?|instruction(al)?|"
                       r"curricul\w*|courses?|courseware|education(al)?|MOOCs?)\b", re.I)
ARXIV_OUTCOME = re.compile(r"(learning (outcomes?|gains?)|achievement|post-?test|pre-?test|randomi[sz]ed|"
                           r"controlled (trial|experiment)|quasi-experiment|effect size|meta-analy|"
                           r"improv\w* (learning|performance|understanding)|experimental (group|condition))", re.I)

OPENALEX_DESIGN = re.compile(r"(meta-?analy|systematic review|randomi[sz]ed|controlled trial|quasi-?experiment|"
                             r"experimental (group|condition|study|design)|field experiment|cluster[- ]randomi)", re.I)
OPENALEX_VENUES = Path(__file__).resolve().parent.parent / "eval" / "screening" / "openalex-venues.json"
HCI_EDU = re.compile(r"\b(students?|learners?|pupils?|classrooms?|teachers?|tutor(ing|s)?|instruction(al)?|curricul\w*|"
                     r"courses?|courseware|e-?learning|education(al)?|MOOCs?|training|trainees?)\b", re.I)
HCI_TERMS = re.compile(r"(usability|user experience|\bUX\b|user interface|interface design|interaction design|accessib|"
                       r"assistive technolog|screen reader|captions?|navigation|dashboards?|learner control|"
                       r"notifications?|nudg|screen layout|visual design|emotional design|pedagogical agents?|"
                       r"conversational agents?|chatbots?|human-computer|human–computer)", re.I)
HCI_EVIDENCE = re.compile(OPENALEX_DESIGN.pattern + r"|usability (test|study|studies|evaluation)|user stud(y|ies)|"
                          r"think-?aloud|eye[- ]tracking|system usability scale|between-subjects|within-subjects", re.I)

PROMPT = """You are screening a source for a learning-design wiki, from its title and abstract only.
The default is to INCLUDE. Anyone designing learning, in any setting, uses this wiki.

Include when all three hold:
I1. It is about learning or designing for it, in any setting (schools, universities, workplaces, health
    professions, clinical training, military, museums, families, sport, online), any age, any domain.
    Design processes, teachers, programme evaluation and educational technology are in.
I2. It offers something extractable: a finding, a reasoned argument, a model, a design method, a
    described practice, or a synthesis.
I3. It gives evidence or reasoning for what it proposes. Strength of evidence never decides inclusion.
A narrow population or unusual setting is NEVER a reason to exclude. Every research paradigm is in.

Exclude only for one of these:
- opinion-piece: asserts positions with neither data nor a developed argument (editorial, commentary).
- out-of-scope: not about learning or its design. The test is the subject, not the domain: how nurses
  learn a procedure is in; nurse staffing levels are out. A patient-education or health-promotion study
  is in only if what it tests is how people learn (an instructional design, a teaching method, a
  training programme, learning outcomes); a trial whose outcome is a clinical or health result of a
  treatment is out. A research-methods paper is out unless it helps someone design an intervention.
  Interface and interaction design is in when its evidence is about learning, a learner's use of a
  learning tool, or access to learning (usability of a learning app, accessible course materials,
  dashboards for learners); a general interface study of a tool that is not for learning is out.
- no-ingestable-content: nothing to extract (a protocol announcement with no results, an erratum, a
  table of contents, a bare bibliography).
When in doubt, include.

Title: {title}
Publication type: {ptype}
Abstract: {abstract}

Reply with JSON only: {{"decision": "include" or "exclude", "code": null or one of "opinion-piece",
"out-of-scope", "no-ingestable-content", "reason": "<one sentence>"}}"""


SCOPE_PROMPT = """You are checking one thing about a source for a learning-design wiki: is its subject
learning or teaching? Judge from the title and abstract only.

Include when the source studies learners, students or teachers (what they know, think, do or achieve, how
they respond to instruction), evaluates or argues for a way of teaching, a course or curriculum, an
assessment or an educational technology, or describes a teaching practice with reasons for it.

Exclude it as out-of-scope when its substance is the subject matter, not learning it: a derivation,
proof, explanation or new treatment of a physics, mathematics or other topic; an apparatus, experiment,
demonstration, simulation or code described for how it works or what it measures; or history or
biography. Saying a topic is pedagogical, "for students" or "for the classroom" does not make the source
about learning. If the abstract reports anything about learners (a test, survey, observation or
outcome) or develops an argument about how to teach, include it. When in doubt, include.

Title: {title}
Publication type: {ptype}
Abstract: {abstract}

Reply with JSON only: {{"decision": "include" or "exclude", "code": null or "out-of-scope",
"reason": "<one sentence>"}}"""


ADDITION = "--"   # <universe>--<YYYY-MM-DD> names a dated addition to a universe


def base_of(name):
    return name.split(ADDITION, 1)[0]


def spec_of(name):
    return UNIVERSES[base_of(name)]


def universe_name(name):
    """argparse type: a universe, or an addition to one that has been built."""
    if name in UNIVERSES or (base_of(name) in UNIVERSES and (SCREEN_DIR / f"{name}.ndjson").exists()):
        return name
    raise argparse.ArgumentTypeError(f"{name}: not a universe or a built addition to one")


def universe_files(base):
    """The universe's own file, then its additions, oldest first."""
    return [p for p in [SCREEN_DIR / f"{base}.ndjson"] + sorted(SCREEN_DIR.glob(f"{base}{ADDITION}*.ndjson"))
            if p.exists()]


def _get(url, params, tries=5):
    for attempt in range(tries):
        try:
            r = requests.get(url, params=params, timeout=60)
            if r.status_code in (429, 500, 502, 503):
                time.sleep(int(r.headers.get("Retry-After") or 2 ** (attempt + 1)))
                continue
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt == tries - 1:
                raise
            time.sleep(2 ** (attempt + 1))
    raise RuntimeError(f"{url}: gave up after {tries} tries")


def build_eric(spec):
    members, start = [], 0
    while True:
        resp = _get(ERIC_URL, {"search": spec["query"], "format": "json", "rows": 200, "start": start,
                               "fields": "id,title,publicationdateyear,description,publicationtype,author,doi"})
        body = resp.json()["response"]
        for d in body["docs"]:
            eid = d["id"].strip()
            members.append({
                "id": f"eric-{eid.lower()}", "title": html.unescape(d.get("title") or "").strip(),
                "year": d.get("publicationdateyear"),
                "doi": (d.get("doi") or "").lower() or None,
                "ptype": "; ".join(d.get("publicationtype") or []),
                "authors": ", ".join(d.get("author") or []) or "et al.",
                "abstract": html.unescape(d.get("description") or "").strip(),
                "url": f"https://eric.ed.gov/?id={eid}",
                "fetch_url": f"https://files.eric.ed.gov/fulltext/{eid}.pdf",
            })
        start += 200
        if start >= body["numFound"]:
            return members
        time.sleep(2)


def build_pmc(spec):
    search = _get(EUTILS + "esearch.fcgi", {"db": "pmc", "term": spec["query"], "retmax": 100000,
                                            "retmode": "json", "email": CONTACT}).json()["esearchresult"]
    uids = search["idlist"]
    print(f"{len(uids)} PMC ids", flush=True)
    members = {}
    for i in range(0, len(uids), 200):
        chunk = uids[i:i + 200]
        res = _get(EUTILS + "esummary.fcgi", {"db": "pmc", "id": ",".join(chunk), "retmode": "json",
                                              "email": CONTACT}).json().get("result", {})
        for uid in chunk:
            doc = res.get(uid)
            if not isinstance(doc, dict) or not (doc.get("title") or "").strip():
                continue
            ids = {a.get("idtype"): a.get("value") for a in doc.get("articleids", [])}
            m = re.search(r"\b(19|20)\d{2}\b", doc.get("pubdate") or doc.get("epubdate") or "")
            members[uid] = {
                "id": f"pmc-{uid}", "title": html.unescape(re.sub(r"<[^>]+>", "", doc["title"])).strip(),
                "year": int(m.group(0)) if m else None, "doi": (ids.get("doi") or "").lower() or None,
                "pmid": ids.get("pmid"), "ptype": "", "abstract": "",
                "authors": ", ".join(a.get("name", "") for a in doc.get("authors", []) if a.get("name")) or "et al.",
                "url": f"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC{uid}",
                "fetch_url": f"https://pmc-oa-opendata.s3.amazonaws.com/metadata/PMC{uid}.1.json",
                "pmcid": f"PMC{uid}",
            }
        time.sleep(0.4)
    # Abstracts and publication types come from PubMed, whose records are small; the PMC record is the
    # whole article.
    by_pmid = {m["pmid"]: m for m in members.values() if m.get("pmid")}
    pmids = list(by_pmid)
    for i in range(0, len(pmids), 200):
        xml = _get(EUTILS + "efetch.fcgi", {"db": "pubmed", "id": ",".join(pmids[i:i + 200]),
                                            "retmode": "xml", "email": CONTACT}).text
        for art in ET.fromstring(xml).iter("PubmedArticle"):
            pmid = art.findtext(".//MedlineCitation/PMID")
            m = by_pmid.get(pmid)
            if m is None:
                continue
            m["abstract"] = " ".join("".join(t.itertext()).strip() for t in art.iter("AbstractText")).strip()
            m["ptype"] = "; ".join(t.text for t in art.iter("PublicationType") if t.text)
        time.sleep(0.4)
    return list(members.values())


def openalex_windows(base, year):
    """One OpenAlex filter per year, or per month for a year past its 10,000 results a query."""
    import calendar
    import openalex
    n = (openalex.get("/works", {"filter": f"{base},publication_year:{year}", "per-page": 1}) or {}).get(
        "meta", {}).get("count", 0)
    if n <= 10000:
        return [f"{base},publication_year:{year}"]
    return [f"{base},from_publication_date:{year}-{m:02d}-01,"
            f"to_publication_date:{year}-{m:02d}-{calendar.monthrange(year, m)[1]:02d}" for m in range(1, 13)]


def build_openalex_hci(spec):
    """The two parts of the HCI universe, one query a year each, kept by the HCI word lists above (a server-side
    text search over-matches, so the server filter stays narrow and the words are matched here)."""
    import openalex
    extra = spec.get("openalex_extra", ",cited_by_count:>9")
    # The education part is 330,000 open works, past paging; OpenAlex's title search narrows it (it stems
    # broadly, "usability" matching "use", about 2,000 a year) and HCI_TERMS then decides.
    title_terms = ("usability|accessibility|accessible|dashboard|dashboards|interface|interfaces|navigation|caption|"
                   "captions|captioning|chatbot|chatbots|nudge|nudges|nudging|notification|notifications|"
                   "\"user experience\"|\"emotional design\"|\"pedagogical agent\"|\"pedagogical agents\"|"
                   "\"learner control\"|\"assistive technology\"|\"screen reader\"|\"conversational agent\"")
    parts = (("1709", "", lambda t, a: HCI_EDU.search(f"{t} {a}")),
             ("3304|3204", f",title.search:{title_terms}", lambda t, a: HCI_TERMS.search(t)))
    members, seen, ids = [], 0, set()
    for subfield, server_text, keep in parts:
        base = (f"primary_topic.subfield.id:{subfield},type:article,has_doi:true,is_oa:true,language:en" + extra
                + server_text)
        for flt in [f for year in (spec.get("years") or range(2005, date.today().year + 1))
                    for f in openalex_windows(base, year)]:
            page = 1
            while True:
                data = openalex.get("/works", {"filter": flt, "per-page": 200, "page": page,
                                               "select": "id,doi,title,publication_year,authorships,"
                                                         "abstract_inverted_index,best_oa_location,type"})
                if not data or data.get("error"):
                    sys.exit(f"OpenAlex could not be read ({flt}, page {page}); nothing written")
                count = (data.get("meta") or {}).get("count", 0)
                if count > 10000:
                    sys.exit(f"{flt} has {count} works, past OpenAlex's 10,000 a query; split it")
                results = data.get("results", [])
                for w in results:
                    seen += 1
                    inv = w.get("abstract_inverted_index") or {}
                    abstract = " ".join(word for _, word in sorted((pos, word) for word, ps in inv.items() for pos in ps))
                    title = " ".join((w.get("title") or "").split())
                    if not title or not keep(title, abstract) or not HCI_EVIDENCE.search(f"{title} {abstract}"):
                        continue
                    wid = w["id"].rsplit("/", 1)[-1].lower()
                    if wid in ids:
                        continue
                    ids.add(wid)
                    doi = openalex.clean_doi(w.get("doi"))
                    oa = openalex.open_copy(w) or {}
                    members.append({
                        "id": f"oa-{wid}", "title": title, "year": w.get("publication_year"), "doi": doi or None,
                        "ptype": w.get("type") or "", "abstract": abstract,
                        "authors": ", ".join((a.get("author") or {}).get("display_name", "")
                                             for a in (w.get("authorships") or [])[:6]) or "et al.",
                        "url": f"https://doi.org/{doi}" if doi else w["id"],
                        "fetch_url": oa.get("url") or f"https://doi.org/{doi}",
                        "fetch_source": "oa" if oa.get("pdf") else "web",
                    })
                if len(results) < 200 or page * 200 >= count:
                    break
                page += 1
                time.sleep(0.2)
    print(f"{seen} OpenAlex works read; {len(members)} kept for the HCI universe", flush=True)
    return members


def build_openalex(spec):
    """Page through the OpenAlex filter one publication year at a time; keep works whose title or abstract
    names a design. Cursor paging past the first page needs an API key since late 2026, and page numbers
    stop at 10,000 results a query, so each year is its own query (the largest year is well under that)."""
    import openalex
    venues = "|".join(v["id"] for v in json.loads(OPENALEX_VENUES.read_text(encoding="utf-8")))
    base = (f"primary_location.source.id:{venues},primary_topic.subfield.id:3304|3204,type:article,has_doi:true,"
            "is_oa:true,language:en" + spec.get("openalex_extra", ",cited_by_count:>9"))
    members, seen = [], 0
    for flt in [f for year in (spec.get("years") or range(2005, date.today().year + 1)) for f in openalex_windows(base, year)]:
        year = flt
        page, count = 1, None
        while True:
            data = openalex.get("/works", {"filter": flt, "per-page": 200, "page": page,
                                           "select": "id,doi,title,publication_year,authorships,abstract_inverted_index,"
                                                     "best_oa_location,type"})
            if not data or data.get("error"):
                sys.exit(f"OpenAlex could not be read ({year}, page {page}); nothing written")
            count = (data.get("meta") or {}).get("count", 0)
            if count > 10000:
                sys.exit(f"{flt.rsplit(',', 2)[-2:]} has {count} works, past OpenAlex's 10,000 a query; split it")
            results = data.get("results", [])
            for w in results:
                seen += 1
                inv = w.get("abstract_inverted_index") or {}
                words = sorted(((pos, word) for word, ps in inv.items() for pos in ps))
                abstract = " ".join(word for _, word in words)
                title = " ".join((w.get("title") or "").split())
                if not title or not OPENALEX_DESIGN.search(f"{title} {abstract}"):
                    continue
                doi = openalex.clean_doi(w.get("doi"))
                oa = openalex.open_copy(w) or {}
                wid = w["id"].rsplit("/", 1)[-1]
                members.append({
                    "id": f"oa-{wid.lower()}", "title": title, "year": w.get("publication_year"), "doi": doi or None,
                    "ptype": w.get("type") or "", "abstract": abstract,
                    "authors": ", ".join((a.get("author") or {}).get("display_name", "") for a in (w.get("authorships") or [])[:6]) or "et al.",
                    "url": f"https://doi.org/{doi}" if doi else w["id"], "fetch_url": oa.get("url") or f"https://doi.org/{doi}",
                    # an open PDF is fetched as such; anything else through the DOI, with the open-copy fallback
                    "fetch_source": "oa" if oa.get("pdf") else "web",
                })
            if len(results) < 200 or page * 200 >= count:
                break
            page += 1
            time.sleep(0.2)
    print(f"{seen} OpenAlex works read; {len(members)} name a synthesis or a trial", flush=True)
    return members


# DataCite's subject strings for the categories the universe reads ("Machine Learning (cs.LG)").
ARXIV_SUBJECT_NAMES = {"physics.ed-ph": "Physics Education", "cs.CY": "Computers and Society",
                       "cs.HC": "Human-Computer Interaction", "cs.AI": "Artificial Intelligence",
                       "cs.CL": "Computation and Language", "cs.LG": "Machine Learning", "stat.AP": "Applications"}
ARXIV_SUBJECT = re.compile(r"\(([a-z-]+(?:\.[A-Za-z-]+)?)\)\s*$")
# A coarse pre-filter for DataCite's search, so a category of thousands of papers a month comes back as
# the ones naming learners or teaching; ARXIV_EDU and ARXIV_OUTCOME then decide, as for the snapshot.
ARXIV_DATACITE_EDU = ("(student* OR learner* OR pupil* OR classroom* OR teacher* OR tutor* OR instruction* "
                      "OR curricul* OR course* OR education* OR MOOC*)")


def build_arxiv_datacite(spec):
    """arXiv papers DataCite registered since spec["since"], kept by the snapshot build's filter: physics.ed-ph
    in any category, or a primary category among ARXIV_CS_CATEGORIES with an education term and a
    learning-outcome term in the title or abstract. DataCite lists a paper's arXiv categories primary first."""
    seen, members = set(), []
    queries = [("physics.ed-ph", "")] + [(c, f" AND descriptions.description:{ARXIV_DATACITE_EDU}")
                                          for c in ARXIV_CS_CATEGORIES]
    for cat, extra in queries:
        q = f'subjects.subject:"{ARXIV_SUBJECT_NAMES[cat]} ({cat})" AND created:[{spec["since"]} TO *]{extra}'
        url, params = "https://api.datacite.org/dois", {"client-id": "arxiv.content", "query": q,
                                                        "page[size]": 1000, "page[cursor]": 1}
        while url:
            body = _get(url, params).json()
            for d in body.get("data", []):
                a = d.get("attributes") or {}
                doi = (a.get("doi") or "").lower()
                aid = doi.split("arxiv.", 1)[-1] if "arxiv." in doi else None
                if not aid or aid in seen:
                    continue
                cats = [m.group(1) for s in a.get("subjects") or [] if s.get("subjectScheme") == "arXiv"
                        for m in [ARXIV_SUBJECT.search(s.get("subject") or "")] if m]
                title = " ".join(((a.get("titles") or [{}])[0].get("title") or "").split())
                abstract = " ".join(" ".join(x.get("description") or "" for x in a.get("descriptions") or []
                                             if x.get("descriptionType") == "Abstract").split())
                text = f"{title} {abstract}"
                if not ("physics.ed-ph" in cats or (cats and cats[0] in ARXIV_CS_CATEGORIES
                                                     and ARXIV_EDU.search(text) and ARXIV_OUTCOME.search(text))):
                    continue
                seen.add(aid)
                rel = [r.get("relatedIdentifier") for r in a.get("relatedIdentifiers") or []
                       if r.get("relationType") == "IsVersionOf" and r.get("relatedIdentifierType") == "DOI"]
                m = re.search(r"\b(19|20)\d{2}\b", str(a.get("created") or a.get("publicationYear")))
                members.append({
                    "id": f"arxiv-{aid}", "title": title, "year": int(m.group(0)) if m else None,
                    "doi": (rel[0] or "").lower() or None if rel else None,
                    "ptype": f"arXiv preprint ({' '.join(cats)})", "abstract": abstract,
                    "authors": ", ".join(c.get("name", "") for c in (a.get("creators") or [])[:6]) or "et al.",
                    "url": f"https://arxiv.org/abs/{aid}", "fetch_url": f"https://arxiv.org/pdf/{aid}",
                })
            url, params = (body.get("links") or {}).get("next"), None
            time.sleep(0.5)
    print(f"{len(members)} arXiv papers pass the universe's filter", flush=True)
    return members


def build_arxiv(snapshot):
    path = snapshot or os.environ.get("ARXIV_SNAPSHOT")
    if not path or not Path(path).exists():
        sys.exit("arXiv needs the Kaggle metadata snapshot: --snapshot <arxiv-metadata-oai-snapshot.json>")
    members = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            p = json.loads(line)
            cats = (p.get("categories") or "").split()
            text = f"{p.get('title') or ''} {p.get('abstract') or ''}"
            if not ("physics.ed-ph" in cats or (cats and cats[0] in ARXIV_CS_CATEGORIES
                                                 and ARXIV_EDU.search(text) and ARXIV_OUTCOME.search(text))):
                continue
            aid = p["id"].strip()
            versions = p.get("versions") or []
            m = re.search(r"\b(19|20)\d{2}\b", str(versions[0].get("created") if versions else p.get("update_date")))
            members.append({
                "id": f"arxiv-{aid}", "title": " ".join((p.get("title") or "").split()),
                "year": int(m.group(0)) if m else None, "doi": (p.get("doi") or "").lower() or None,
                "ptype": f"arXiv preprint ({' '.join(cats)})" + (f"; published as {p['journal-ref']}"
                                                                 if p.get("journal-ref") else ""),
                "authors": p.get("authors") or "et al.",
                "abstract": " ".join((p.get("abstract") or "").split()),
                "url": f"https://arxiv.org/abs/{aid}", "fetch_url": f"https://arxiv.org/pdf/{aid}",
            })
    return members


def refresh_spec(base):
    """The refresh query for a universe: its frozen query, changed only where time does."""
    spec, today = UNIVERSES[base], date.today()
    built = [json.loads(p.read_text(encoding="utf-8").split("\n", 1)[0])["built"] for p in universe_files(base)]
    if not built:
        sys.exit(f"{base} has not been built; --build it first")
    since = max(built)
    if spec["source"] == "pmc":
        q = spec["query"].replace("2010:2026[pdat]", "2010:3000[pdat]")
        assert q != spec["query"], "the PMC query's publication-date range has changed; update refresh_spec"
        q += f" AND {since.replace('-', '/')}:3000[edat]"
        return {"source": "pmc", "query": q, "since": since,
                "note": f"PubMed Central records added to PubMed since {since}, by the universe's query"}
    if spec["source"] == "eric":
        q = spec["query"].replace("publicationdateyear:[2010 TO 2026]", f"publicationdateyear:[2010 TO {today.year}]")
        assert q != spec["query"] or today.year == 2026, "the ERIC query's year range has changed; update refresh_spec"
        return {"source": "eric", "query": q, "since": since,
                "note": "the universe's ERIC query re-run, upper year this year; earlier members dropped"}
    if spec["source"] == "openalex":
        years = [today.year - 1, today.year]
        return {"source": "openalex", "years": years, "openalex_extra": "", "since": since,
                "query": spec["query"].replace(", cited_by_count > 9", "").replace(
                    "publication_year 2005 on (one query a year)", f"publication_year {years[0]}-{years[1]}"),
                "note": "the universe's OpenAlex query for this year and last, with no citation minimum"}
    if spec["source"] == "openalex-hci":
        years = [today.year - 1, today.year]
        return {"source": "openalex-hci", "years": years, "openalex_extra": "", "since": since,
                "query": spec["query"].replace(", cited_by_count > 9", "").replace(
                    "publication_year 2005 on (one query a year)", f"publication_year {years[0]}-{years[1]}"),
                "note": "the HCI universe's OpenAlex query for this year and last, with no citation minimum"}
    if spec["source"] == "arxiv":
        start = (date.fromisoformat(since) - timedelta(days=45)).isoformat()
        return {"source": "arxiv", "since": start,
                "query": f"DataCite arXiv records created since {start}, filtered as the universe: {spec['query']}",
                "note": "arXiv papers registered since the universe's last file (less 45 days), from DataCite"}
    sys.exit(f"{base}: no refresh is defined for source {spec['source']}")


def refresh(base):
    """Write the sources a universe's refresh query finds that no earlier file of it holds, as a dated
    addition. Nothing is written when there are none."""
    name = f"{base}{ADDITION}{date.today().isoformat()}"
    if (SCREEN_DIR / f"{name}.ndjson").exists():
        sys.exit(f"{name} already exists; screen it, or wait for tomorrow")
    spec = refresh_spec(base)
    known_ids, known_dois = set(), set()
    for p in universe_files(base):
        for line in p.read_text(encoding="utf-8").splitlines()[1:]:
            if line.strip():
                m = json.loads(line)
                known_ids.add(m["id"])
                if m.get("doi"):
                    known_dois.add(m["doi"].lower())
    found = {"eric": build_eric, "pmc": build_pmc, "openalex": build_openalex, "openalex-hci": build_openalex_hci,
             "arxiv": build_arxiv_datacite}[spec["source"]](spec)
    members = [m for m in found if m["id"] not in known_ids and not (m.get("doi") and m["doi"].lower() in known_dois)]
    print(f"{base}: the refresh query found {len(found)}, {len(members)} new to the universe")
    if not members:
        return
    write_members(name, spec | {"refresh_of": base}, members)


def write_members(name, spec, members):
    SCREEN_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    head = {"universe": name, "source": spec["source"], "query": spec["query"], "note": spec["note"]}
    head |= {k: spec[k] for k in ("refresh_of", "since") if spec.get(k)}
    with (SCREEN_DIR / f"{name}.ndjson").open("w", encoding="utf-8") as fh:
        fh.write(json.dumps(head | {"built": date.today().isoformat(), "members": len(members)}) + "\n")
        for m in members:
            fh.write(json.dumps({k: m.get(k) for k in ("id", "title", "year", "doi")}, ensure_ascii=False) + "\n")
    with (CACHE_DIR / f"{name}-abstracts.ndjson").open("w", encoding="utf-8") as fh:
        for m in members:
            fh.write(json.dumps(m, ensure_ascii=False) + "\n")
    print(f"{name}: {len(members)} members, {sum(1 for m in members if m['abstract'])} with an abstract")


def build(name, snapshot=None):
    spec = UNIVERSES[name]
    members = {"eric": build_eric, "pmc": build_pmc, "openalex": build_openalex,
               "openalex-hci": build_openalex_hci}[spec["source"]](spec) if spec["source"] != "arxiv" \
        else build_arxiv(snapshot)
    write_members(name, spec, members)


def load_members(name):
    path = CACHE_DIR / f"{name}-abstracts.ndjson"
    if not path.exists():
        sys.exit(f"no abstracts for {name}: run --build {name} first")
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def settled_ids():
    """Source ids, and DOIs, the manifest already holds a verdict or an ingest for."""
    ids, dois = set(), set()
    for e in okf_lib.load_manifest():
        if not okf_lib.manifest_rejection_is_final(e):
            continue   # a failed run says nothing about the source, so it is screened like any other
        ids.add(e.get("id"))
        if e.get("doi"):
            dois.add(str(e["doi"]).lower())
    # A study a claim's evidence already cites is in the wiki, whatever the manifest says: many were
    # ingested before the manifest recorded DOIs, or reached the wiki through another source. 627 of the
    # 3,214 members of the OpenAlex universe were (2026-11-28), and screening them again would ingest them
    # twice.
    doi_re = re.compile(r"10\.\d{4,9}/[^\s)\]>\"<]+")
    for p in (WIKI_ROOT / "claims").glob("*.md"):
        ev = p.read_text(encoding="utf-8", errors="replace").split("\n## Evidence", 1)
        if len(ev) == 2:
            dois.update(m.rstrip(".,;:").lower() for m in doi_re.findall(ev[1]))
    return ids, dois


def decided():
    out = {}
    if DECISIONS.exists():
        for line in DECISIONS.read_text(encoding="utf-8").splitlines():
            if line.strip():
                d = json.loads(line)
                out[(d["universe"], d["id"])] = d
    return out


def ask(model, m, key, prompt=None):
    from scripts.eval import openrouter_client as oc
    from scripts.eval.jsonutil import extract_json
    gen = oc.generate(model, "Reply with one JSON object.",
                      (prompt or PROMPT).format(title=m["title"], ptype=m.get("ptype") or "not given",
                                    abstract=(m.get("abstract") or "(no abstract available)")[:6000]),
                      key, max_tokens=1500)
    d = extract_json(gen.raw_text) or {}
    dec = str(d.get("decision") or "").strip().lower()
    code = d.get("code") if d.get("code") in EXCLUDE_CODES else None
    if dec not in ("include", "exclude") or (dec == "exclude" and not code):
        dec, code = None, None
    return {"decision": dec, "code": code, "reason": str(d.get("reason") or "")[:300],
            "cost_usd": gen.cost_usd or 0}


def screen(name, limit, workers, rescope=False):
    key = os.environ.get("OPENROUTER_API_KEY") or sys.exit("OPENROUTER_API_KEY is not set")
    members = load_members(name)
    ids, dois = settled_ids()
    recs = decided()
    if rescope:
        # Every member still passing, once: a member already rescoped is not asked again unless a
        # vote was missing. Its record supersedes the earlier one (decided() keeps the last).
        done = {k for k, r in recs.items() if str(r.get("basis", "")).endswith("-scope") and verdict(r)[0] != "retry"}
        passing = {k for k, r in recs.items() if verdict(r)[0] != "exclude"}
        todo = [m for m in members if (name, m["id"]) in passing and (name, m["id"]) not in done
                and m["id"] not in ids and not (m.get("doi") and m["doi"] in dois)]
    else:
        # A record with a missing vote (a failed call) is asked again; its new record supersedes it.
        done = {k for k, r in recs.items() if verdict(r)[0] != "retry"}
        todo = [m for m in members if (name, m["id"]) not in done
                and m["id"] not in ids and not (m.get("doi") and m["doi"] in dois)]
    if limit:
        todo = todo[:limit]
    print(f"{name}: {len(members)} members, {len(todo)} to screen", flush=True)

    def one(m):
        votes = {}
        for model in MODELS:
            try:
                votes[model] = ask(model, m, key, SCOPE_PROMPT if rescope else None)
            except Exception as e:  # noqa: BLE001 - a failed call is a missing vote, never a decision
                votes[model] = {"decision": None, "error": f"{type(e).__name__}: {e}"[:200], "cost_usd": 0}
        basis = "abstract" if m.get("abstract") else "title"
        return {"universe": name, "id": m["id"], "basis": basis + ("-scope" if rescope else ""),
                "votes": votes, "at": date.today().isoformat()}

    cost = 0.0
    with DECISIONS.open("a", encoding="utf-8") as fh, concurrent.futures.ThreadPoolExecutor(workers) as ex:
        for i, fut in enumerate(concurrent.futures.as_completed([ex.submit(one, m) for m in todo])):
            rec = fut.result()
            cost += sum(v.get("cost_usd") or 0 for v in rec["votes"].values())
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            fh.flush()
            if i % 250 == 0:
                print(i, f"${cost:.2f}", flush=True)
    print(f"screened {len(todo)}: ${cost:.2f}" + (f" (${cost / len(todo):.4f} each)" if todo else ""))


def verdict(rec):
    """'exclude' with a code when both models exclude; 'retry' when a vote is missing; else 'include'."""
    votes = list(rec["votes"].values())
    if any(v.get("decision") is None for v in votes):
        return "retry", None
    if all(v["decision"] == "exclude" for v in votes):
        # Both exclude but may name different rules; the first model's code is recorded, and the
        # manifest reason quotes both models' reasons, so the disagreement stays visible.
        return "exclude", votes[0]["code"]
    return "include", None


def arxiv_abstracts(name, workers):
    """Rebuild the abstracts cache of an arXiv universe from DataCite, when the Kaggle snapshot is not at
    hand: every arXiv paper has a DataCite DOI (10.48550/arXiv.<id>) whose record carries its abstract."""
    if spec_of(name)["source"] != "arxiv":
        sys.exit(f"{name} is not an arXiv universe")
    lines = (SCREEN_DIR / f"{name}.ndjson").read_text(encoding="utf-8").splitlines()
    members = [json.loads(l) for l in lines[1:] if l.strip()]
    path = CACHE_DIR / f"{name}-abstracts.ndjson"
    have = {json.loads(l)["id"] for l in path.read_text(encoding="utf-8").splitlines() if l.strip()} \
        if path.exists() else set()

    def one(m):
        aid = m["id"].removeprefix("arxiv-")
        try:
            a = (_get(f"https://api.datacite.org/dois/10.48550/arxiv.{aid}", {}).json().get("data") or {}) \
                .get("attributes") or {}
        except (requests.RequestException, RuntimeError, ValueError):
            a = {}   # no record: the member is screened on its title, as any member without an abstract
        abstract = " ".join(" ".join(d.get("description") or "" for d in a.get("descriptions") or []
                                     if d.get("descriptionType") == "Abstract").split())
        return m | {"abstract": abstract, "ptype": "arXiv preprint",
                    "url": f"https://arxiv.org/abs/{aid}", "fetch_url": f"https://arxiv.org/pdf/{aid}"}

    todo = [m for m in members if m["id"] not in have]
    print(f"{name}: {len(members)} members, {len(todo)} abstracts to fetch", flush=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh, concurrent.futures.ThreadPoolExecutor(workers) as ex:
        for i, rec in enumerate(ex.map(one, todo)):
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if i % 500 == 0:
                print(i, flush=True)


def record(name, apply):
    members = {m["id"]: m for m in load_members(name)}
    ids, dois = settled_ids()
    counts = collections.Counter()
    queue = []
    for (u, sid), rec in decided().items():
        if u != name or sid not in members:
            continue
        m = members[sid]
        if sid in ids or (m.get("doi") and m["doi"] in dois):
            counts["already in the manifest"] += 1
            continue
        v, code = verdict(rec)
        counts[v if v != "exclude" else f"exclude: {code}"] += 1
        if v == "exclude" and apply:
            reasons = "; ".join(f"{k.split('/')[0]}: {x['reason']}" for k, x in rec["votes"].items())
            okf_lib.append_manifest_entry(sid, m["title"], "rejected", doi=m.get("doi"), reason_code=code,
                                          reason=f"abstract screen of universe {name} ({rec['at']}), both "
                                                 f"models excluded on {rec['basis']}: {reasons}"[:900])
        elif v == "include":
            queue.append({k: m.get(k) for k in ("id", "title", "authors", "year", "url", "fetch_url", "pmcid", "doi")
                          if m.get(k) is not None}
                         | {"source": m.get("fetch_source") or {"eric": "eric", "pmc": "pubmed", "arxiv": "arxiv"}[
                             spec_of(name)["source"]],
                            "topic_hint": f"screen:{name}"})
    for k, n in sorted(counts.items()):
        print(f"  {k:32} {n}")
    if apply:
        QUEUE_DIR.mkdir(parents=True, exist_ok=True)
        path = QUEUE_DIR / f"screen-{name}.ndjson"
        path.write_text("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in queue), encoding="utf-8")
        print(f"wrote {len(queue)} passing source(s) to {path.relative_to(WIKI_ROOT)}")
    else:
        print("(dry run: --apply writes the rejections to the manifest and the passes to a queue)")


def summary():
    recs = decided()
    for name in [p.stem for base in UNIVERSES for p in universe_files(base)] or list(UNIVERSES):
        path = SCREEN_DIR / f"{name}.ndjson"
        if not path.exists():
            print(f"{name}: not built")
            continue
        total = json.loads(path.read_text(encoding="utf-8").splitlines()[0])["members"]
        mine = [r for (u, _), r in recs.items() if u == name]
        c = collections.Counter(verdict(r)[0] for r in mine)
        cost = sum(v.get("cost_usd") or 0 for r in mine for v in r["votes"].values())
        print(f"{name}: {total} members, {len(mine)} screened ({dict(c)}), ${cost:.2f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--build", choices=UNIVERSES)
    g.add_argument("--refresh", choices=list(UNIVERSES),
                   help="write a dated addition: sources the refresh query finds that the universe lacks")
    g.add_argument("--screen", type=universe_name, metavar="UNIVERSE[--DATE]")
    g.add_argument("--record", type=universe_name, metavar="UNIVERSE[--DATE]")
    g.add_argument("--summary", action="store_true")
    g.add_argument("--abstracts", choices=UNIVERSES, help="rebuild an arXiv universe's abstracts from DataCite")
    ap.add_argument("--limit", type=int, default=0, help="with --screen: screen only this many (a pilot)")
    ap.add_argument("--rescope", action="store_true",
                    help="with --screen: re-ask every member still passing, with the subject test alone")
    ap.add_argument("--workers", type=int, default=24)
    ap.add_argument("--apply", action="store_true", help="with --record: write the manifest and the queue")
    ap.add_argument("--snapshot", help="with --build of an arXiv universe: the Kaggle metadata snapshot")
    a = ap.parse_args()
    if a.build:
        build(a.build, a.snapshot)
    elif a.refresh:
        refresh(a.refresh)
    elif a.screen:
        screen(a.screen, a.limit, a.workers, a.rescope)
    elif a.abstracts:
        arxiv_abstracts(a.abstracts, min(a.workers, 8))
    elif a.record:
        record(a.record, a.apply)
    else:
        summary()


if __name__ == "__main__":
    main()
