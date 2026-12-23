#!/usr/bin/env python3
"""
build_pooled_estimates.py — `pooled-estimates.md`: the pooled effects published meta-analyses report, side by side.

The wiki pools nothing itself (maintainer, 2026-12-23). A pool of its own would rest on whichever studies it happens
to hold, not on a systematic search. So this page sets published estimates beside each other, as printed, and never averages them.

A row is a standardised mean difference (d, g, SMD, or a printed "ES"), with its confidence interval where the claim
page prints one, read by
build_claim_index.parse_effects from a claim's own evidence entry on a meta-analysis (kind quant-synthesis). Which of a
review's many numbers are its main results is a judgement, so two models label each number (--code; labels in
eval/pooled/labels.ndjson, committed) and only a number both call a main result of the same approach gets a row; where they read
the outcome or comparison differently, the page says so. A label is keyed on the study and the number, so rewording a page keeps it, and a number no longer
on any page drops out by itself.

    python3 scripts/build_pooled_estimates.py --code      # label numbers not yet labelled (paid, about $0.001 each)
    python3 scripts/build_pooled_estimates.py             # write pooled-estimates.md
    python3 scripts/build_pooled_estimates.py --check     # exit 1 if it is stale
"""
import argparse
import collections
import concurrent.futures
import json
import os
import re
import sys
from pathlib import Path

WIKI_ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(WIKI_ROOT), str(WIKI_ROOT / "scripts")]
import build_claim_index as bci  # noqa: E402
import okf_lib as ok  # noqa: E402

LABELS = WIKI_ROOT / "eval" / "pooled" / "labels.ndjson"
OUT = WIKI_ROOT / "pooled-estimates.md"
MODELS = ("z-ai/glm-5.3-flash", "openai/gpt-5.6-luna")
METRICS = ("d", "g", "SMD", "ES")

APPROACHES = {
    "retrieval-practice": "Retrieval practice and testing", "spacing": "Spaced practice", "interleaving": "Interleaved practice",
    "worked-examples": "Worked examples", "self-explanation": "Self-explanation", "scaffolding": "Scaffolding and guidance",
    "feedback": "Feedback", "formative-assessment": "Formative assessment", "peer-assessment": "Peer and self-assessment",
    "explicit-instruction": "Explicit instruction", "inquiry-learning": "Inquiry and discovery learning",
    "problem-based-learning": "Problem- and case-based learning", "project-based-learning": "Project-based learning",
    "team-based-learning": "Team-based learning", "collaborative-learning": "Collaborative and cooperative learning",
    "peer-tutoring": "Peer tutoring", "tutoring": "Tutoring by adults", "flipped-classroom": "Flipped classroom",
    "blended-online-learning": "Online and blended learning", "mobile-learning": "Mobile learning",
    "virtual-augmented-reality": "Virtual and augmented reality", "simulation": "Simulation (mannequin, patient or computer)",
    "games-gamification": "Games and gamification", "ai-tutors-chatbots": "AI tutors, chatbots and generative AI",
    "educational-technology": "Other educational technology", "multimedia-design": "Multimedia and video design",
    "embodied-learning": "Gesture and embodied learning", "metacognition-srl": "Metacognition and self-regulated learning",
    "motivation-mindset": "Motivation, mindset and autonomy support", "social-emotional-learning": "Social and emotional learning",
    "mindfulness-wellbeing": "Mindfulness and wellbeing programmes", "physical-activity": "Physical activity",
    "cognitive-training": "Cognitive training", "reading-instruction": "Reading instruction",
    "writing-instruction": "Writing instruction", "vocabulary-language": "Vocabulary and second-language instruction",
    "mathematics-instruction": "Mathematics instruction", "stem-instruction": "Science and STEM instruction",
    "early-childhood": "Early childhood programmes", "teacher-development": "Teacher professional development",
    "behaviour-support": "Behaviour support and special education", "concept-mapping": "Concept mapping and graphic organisers",
    "arts-music": "Arts and music", "health-education": "Health education programmes",
    "other": "Other approaches"}
OUTCOMES = {
    "knowledge": "Knowledge or achievement", "skills": "Skills or performance", "retention": "Delayed retention",
    "transfer": "Transfer", "thinking": "Critical thinking, problem solving or creativity",
    "cognition": "Memory, attention or executive function", "language-literacy": "Language or literacy",
    "motivation-affect": "Motivation, attitudes or satisfaction", "wellbeing": "Anxiety, stress or wellbeing",
    "behaviour": "Behaviour or engagement", "load": "Cognitive load or effort", "overall": "Learning outcomes combined",
    "other": "Other"}
COMPARISONS = {
    "usual": "usual or lecture-based teaching", "none": "no treatment or waiting list", "active": "another active method",
    "mixed": "mixed controls", "pre-post": "before and after, no control group", "unstated": "not stated on the page",
    "unsettled": "see the claim page"}
ROLES = ("main", "subgroup", "sensitivity", "not-an-approach")

PROMPT = """A wiki entry reports numbers from one meta-analysis. Label each listed number, using only the text.

Claim: {title}

Entry:
{text}

Numbers:
{numbers}

For each number give:
- role: "main" (the review's pooled result for one approach on one outcome, over all its eligible studies), "subgroup" (one level of a moderator, a subset of studies, a contrast between subgroups, one domain of a test), "sensitivity" (trimmed, bias-corrected, outliers removed), or "not-an-approach" (compares kinds of people, or is not the effect of a teaching or learning approach)
- approach: what was tested, one of: {approaches}. Name the approach itself before the subject it was used in; "other" if none fits.
- outcome: one of: {outcomes}
- comparison: what it was compared with, one of: usual (usual, traditional or lecture teaching), none, active (another named method), mixed, pre-post, unstated
- lower_is_better: true if a negative value is the good direction for the learner (anxiety, errors, time), else false
- k: number of studies or effect sizes behind this number if the text says so, else null

Reply with one JSON object: {{"labels": [{{"n": 1, "role": "...", "approach": "...", "outcome": "...", "comparison": "...", "lower_is_better": false, "k": null}}, ...]}}"""


def study(text: str, anchor: str) -> str:
    m = re.search(r"10\.\d{4,9}/(?:\([^\s()]*\)|[^\s()\]>\"])+", text)
    return m.group(0).rstrip(".,;").lower() if m else re.sub(r"-\d$", "", anchor)


def entries() -> list:
    """[{claim, title, anchor, study, citation, text, effects}] for meta-analysis entries printing an SMD."""
    out = []
    for path in sorted((WIKI_ROOT / "claims").glob("*.md")):
        t = path.read_text(encoding="utf-8")
        if "`quant-synthesis" not in t and "· quant-synthesis" not in t:
            continue
        t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
        if "\n## Evidence" not in t:
            continue
        head, ev = t.split("\n## Evidence", 1)
        ev = re.split(r"\n## (?!#)", ev, maxsplit=1)[0]
        title = re.search(r"^# (.+)$", head, re.M)
        for block in re.split(r"^### ", ev, flags=re.M)[1:]:
            if "quant-synthesis ·" not in block:
                continue
            lines = [l for l in block.split("\n") if l.strip()]
            if len(lines) > 1 and re.match(r"\W*What Works Clearinghouse", lines[1]):
                continue                     # an intervention report: often one study's effect, not a pool
            anchor = ok.slugify(lines[0].strip())
            text = "\n".join([l for l in head.split("\n") if f"(#{anchor})" in l] + lines)
            effects = []
            for e in bci.parse_effects(text):
                if e["metric"] not in METRICS:
                    continue
                # a value outside its own interval was paired with another number's interval
                ci = e["ci"] if e["ci"] and e["ci"][0] <= e["value"] <= e["ci"][1] else None
                effects.append({"metric": e["metric"], "value": e["value"], "ci": ci})
            withci = {e["value"] for e in effects if e["ci"]}      # the same number is often repeated without it
            effects = [e for e in effects if e["ci"] or e["value"] not in withci]
            effects = list({(e["value"], *(e["ci"] or ())): e for e in reversed(effects)}.values())[::-1]
            if effects and title:
                out.append({"claim": path.stem, "title": title.group(1).strip(), "anchor": anchor, "text": text,
                            "study": study(text, anchor), "citation": lines[1] if len(lines) > 1 else "", "effects": effects})
    return out


def key(st: str, e: dict) -> str:
    return f"{st}|{e['value']:g}" + (f"|{e['ci'][0]:g}|{e['ci'][1]:g}" if e["ci"] else "")


def find(labels: dict, st: str, e: dict) -> "dict | None":
    """The number's label; one given before its interval was read from the page still holds."""
    return labels.get(key(st, e)) or labels.get(key(st, {"value": e["value"], "ci": None}))


def load_labels() -> dict:
    if not LABELS.exists():
        return {}
    return {r["key"]: r for r in map(json.loads, LABELS.read_text(encoding="utf-8").splitlines())}


def ask(model: str, ent: dict, api_key: str) -> tuple:
    from scripts.eval import openrouter_client as oc
    from scripts.eval.jsonutil import extract_json
    nums = "\n".join(f"{i}. {e['metric']} = {e['value']:g}" + (f", CI {e['ci'][0]:g} to {e['ci'][1]:g}" if e["ci"] else "")
                     for i, e in enumerate(ent["effects"], 1))
    gen = oc.generate(model, "Reply with one JSON object.", PROMPT.format(
        title=ent["title"], text=ent["text"][:5000], numbers=nums, approaches=", ".join(APPROACHES),
        outcomes=", ".join(f"{k} ({v})" for k, v in OUTCOMES.items())), api_key, max_tokens=10000)
    got = {}
    for x in (extract_json(gen.raw_text) or {}).get("labels") or []:
        if (isinstance(x, dict) and x.get("role") in ROLES and x.get("approach") in APPROACHES
                and x.get("outcome") in OUTCOMES and x.get("comparison") in COMPARISONS):
            got[x.get("n")] = {"role": x["role"], "approach": x["approach"], "outcome": x["outcome"],
                               "comparison": x["comparison"], "lower_is_better": bool(x.get("lower_is_better")),
                               "k": x["k"] if isinstance(x.get("k"), int) else None}
    return got, gen.cost_usd or 0


def code(ents: list, budget: float) -> None:
    api_key = os.environ.get("OPENROUTER_API_KEY") or sys.exit("OPENROUTER_API_KEY is not set")
    have, todo, claimed = load_labels(), [], set()
    for ent in ents:
        new = [e for e in ent["effects"] if not find(have, ent["study"], e) and key(ent["study"], e) not in claimed]
        claimed |= {key(ent["study"], e) for e in new}
        if new:
            todo.append(ent | {"effects": new})
    spent, wrote = 0.0, 0
    LABELS.parent.mkdir(parents=True, exist_ok=True)

    def one(ent):
        votes, cost = {}, 0.0
        for m in MODELS:
            try:
                votes[m], c = ask(m, ent, api_key)
                cost += c
            except Exception as e:  # noqa: BLE001 - a failed call is a missing vote; asked again next run
                print(f"  {ent['claim']} {m}: {type(e).__name__}", file=sys.stderr)
                votes[m] = {}
        return ent, votes, cost

    with LABELS.open("a", encoding="utf-8") as fh, concurrent.futures.ThreadPoolExecutor(24) as ex:
        futures = []
        for ent in todo:
            futures.append(ex.submit(lambda en: one(en) if spent < budget else None, ent))
        for f in concurrent.futures.as_completed(futures):
            r = f.result()
            if r is None:
                continue
            ent, votes, cost = r
            spent += cost
            for i, e in enumerate(ent["effects"], 1):
                v = {m: votes[m].get(i) for m in MODELS}
                if all(v.values()):
                    fh.write(json.dumps({"key": key(ent["study"], e), "claim": ent["claim"], "votes": v}, ensure_ascii=False) + "\n")
                    wrote += 1
    print(f"{len(todo)} entries asked, {wrote} numbers labelled, ${spent:.2f}")


def rows(ents: list) -> tuple:
    """(rows both models call a main result of the same approach; counts of the rest)."""
    labels, out, tally, seen = load_labels(), [], collections.Counter(), set()
    withci = {(ent["study"], e["value"]) for ent in ents for e in ent["effects"] if e["ci"]}
    for ent in ents:
        for e in ent["effects"]:
            k = key(ent["study"], e)
            if k in seen or (not e["ci"] and (ent["study"], e["value"]) in withci):
                continue
            rec = find(labels, ent["study"], e)
            if rec is None:
                seen.add(k)
                tally["unlabelled"] += 1
                continue
            if rec["claim"] != ent["claim"] and any(x["claim"] == rec["claim"] and x["study"] == ent["study"] for x in ents):
                continue                     # shown from the claim it was labelled on
            seen.add(k)
            a, b = rec["votes"].values()
            if a["role"] != "main" or b["role"] != "main":
                tally["both not main" if a["role"] != "main" and b["role"] != "main" else "disagree"] += 1
                continue
            if any(a[f] != b[f] for f in ("approach", "lower_is_better")):
                tally["disagree"] += 1
                continue
            n = a["k"] if a["k"] == b["k"] and a["k"] and re.search(
                rf"\bk\s*=\s*{a['k']}\b(?!\.\d)|(?<![\d.]){a['k']} (?:[\w-]+ ){{0,4}}(?:studies|trials|RCTs|experiments|effect "
                rf"sizes|effects|comparisons|interventions|samples|articles)\b", ent["text"]) else None
            out.append(ent | {"e": e, "approach": a["approach"], "k": n,
                              "outcomes": sorted({a["outcome"], b["outcome"]}, key=list(OUTCOMES).index),
                              "comparison": a["comparison"] if a["comparison"] == b["comparison"] else "unsettled",
                              "lower": a["lower_is_better"]})
    return out, tally


def who(ent: dict) -> str:
    """Author and year, from the citation line's own words."""
    y = re.search(r"\((\d{4})[a-z]?[^)]{0,20}\)", ent["citation"]) or re.search(r"\b((?:19|20)\d{2})\b", ent["citation"])
    first = re.split(r"[,;&·(]| and ", ent["citation"].lstrip("*[ "), maxsplit=1)[0].strip().rstrip(".")
    return f"{first[:40]} {y.group(1)}" if y and first else ent["anchor"]


def cell(s: str) -> str:
    return s.replace("|", "/").replace("[", "(").replace("]", ")").replace("\n", " ")


def fmt(v: float) -> str:
    return f"{v:.2f}".replace("-", "−")


def direction(r: dict) -> str:
    if not r["e"]["ci"]:
        return "none"
    lo, hi = r["e"]["ci"]
    if lo <= 0 <= hi:
        return "unclear"
    return "for" if (r["e"]["value"] > 0) != r["lower"] else "against"


def build() -> str:
    ents = entries()
    rs, tally = rows(ents)
    by = collections.defaultdict(list)
    for r in rs:
        by[r["approach"]].append(r)
    order = sorted(by, key=lambda a: (a == "other", APPROACHES[a]))
    L = ["# Published Pooled Estimates", "",
         "What published meta-analyses report, side by side, for each teaching or learning approach. Every number is on "
         "the claim page it links to, as the review prints it. **Nothing here is averaged or converted.**", "",
         f"**{len(rs):,} estimates** from **{len({r['study'] for r in rs})} meta-analyses** across {len(order)} approaches; "
         f"{sum(bool(r['e']['ci']) for r in rs)} of them with a confidence interval on the claim page.", "",
         "## How to read this", "",
         "- **Effect** is a standardised mean difference as the review prints it (*d*, *g* or SMD), with its confidence "
         "interval. An interval that includes 0 means the review did not establish a difference. *No interval* means "
         "none was found on the claim page; the review may print one.",
         "- **Look at what it was compared with.** An effect against no treatment and an effect against another active "
         "method answer different questions. *See the claim page* means the two labelling models read the comparison "
         "differently.",
         "- **Reviews overlap.** Two meta-analyses of one approach often pool some of the same studies, so agreement between "
         "them is not independent confirmation. That is also why they are not averaged.",
         "- **Large is not the same as sound.** Estimates above 2 are marked †: a difference of two standard deviations is "
         "rare in education, so read how the review got it. The claim page gives its design tier, rigour and heterogeneity.",
         "- **k** is the number of studies or effect sizes behind the estimate, where the claim page gives it.",
         "- **Coverage is what the wiki has read,** not every meta-analysis that exists. An approach missing here has no "
         "standardised mean difference on a claim page yet.",
         "- Which of a review's numbers is its main result was labelled by two language models, and only numbers they "
         "agreed on are shown. No person has checked the labels.", "",
         "## At a glance", "",
         "Of the estimates with an interval, how many favour the approach, how many are unclear (the interval includes 0) and "
         "how many favour the comparison. They are not votes: overlapping reviews and several outcomes from one review are "
         "all counted.", "",
         "| Approach | Meta-analyses | Estimates | Favour it | Unclear | Favour the comparison | No interval |",
         "|---|---|---|---|---|---|---|"]
    for a in order:
        d = collections.Counter(direction(r) for r in by[a])
        L.append(f"| [{APPROACHES[a]}](#{ok.slugify(APPROACHES[a])}) | {len({r['study'] for r in by[a]})} | {len(by[a])} | {d['for']} | "
                 f"{d['unclear']} | {d['against']} | {d['none']} |")
    L += ["", "Where lower is better (anxiety, errors, time), a negative effect is counted as favouring the approach; the tables "
          "below keep the printed sign.", ""]
    for a in order:
        L += [f"## {APPROACHES[a]}", "", "| Outcome | Compared with | Effect | k | Finding | Review |", "|---|---|---|---|---|---|"]
        for r in sorted(by[a], key=lambda r: (list(OUTCOMES).index(r["outcomes"][0]), list(COMPARISONS).index(r["comparison"]),
                                              -r["e"]["value"], r["claim"])):
            e = r["e"]
            m = {"ES": "ES", "SMD": "SMD"}.get(e["metric"], f"*{e['metric']}*")
            title = r["title"] if len(r["title"]) <= 130 else r["title"][:127].rsplit(" ", 1)[0] + "…"
            shown = f"{fmt(e['ci'][0])} to {fmt(e['ci'][1])}" if e["ci"] else "no interval"
            big = " †" if abs(e["value"]) > 2 else ""
            L.append(f"| {' / '.join(OUTCOMES[o] for o in r['outcomes'])}{' (lower is better)' if r['lower'] else ''} | {COMPARISONS[r['comparison']]} | "
                     f"{m} = {fmt(e['value'])} ({shown}){big} | {r['k'] or '–'} | "
                     f"[{cell(title)}](claims/{r['claim']}.md) | {cell(who(r))} |")
        L.append("")
    L += ["## What is left out", "",
          f"{tally['both not main']} printed estimates that both models labelled a subgroup, sensitivity or non-teaching result, "
          f"and {tally['disagree']} they labelled differently"
          + (f"; {tally['unlabelled']} are not labelled yet" if tally["unlabelled"] else "") + ". "
          "They are on their claim pages. Other statistics (odds ratios, correlations) are not on this page.", "",
          "*Generated by `scripts/build_pooled_estimates.py`; do not edit by hand.*", ""]
    return "\n".join(L)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--code", action="store_true")
    ap.add_argument("--budget", type=float, default=3.0)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.code:
        code(entries(), args.budget)
        return
    text = build()
    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            sys.exit("pooled-estimates.md is stale: run python3 scripts/build_pooled_estimates.py")
        print("pooled-estimates.md is current")
        return
    OUT.write_text(text, encoding="utf-8")
    print("wrote pooled-estimates.md")


if __name__ == "__main__":
    main()
