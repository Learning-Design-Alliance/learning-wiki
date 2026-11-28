"""OpenAlex pilot: what four uses of OpenAlex would add to the wiki, measured on samples.

1. backward  - reference lists of the strong-study seeds (chase_citations.seeds), OpenAlex
               referenced_works against Crossref's deposited references, on the same sample.
2. forward   - newer syntheses and trials citing the studies the most design pages lean on.
3. open      - legal open copies for the fetch-failed queue.
4. retracted - OpenAlex is_retracted for every DOI the wiki cites, against retracted.ndjson.

Writes NDJSON and a summary to the output folder. Touches no wiki page.
"""
import json, re, sys, time, random, collections, concurrent.futures
from pathlib import Path
import requests

W = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(W / 'scripts'))
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / 'eval' / 'openalex-pilot'
OUT.mkdir(parents=True, exist_ok=True)
API = 'https://api.openalex.org'
DOI_RE = re.compile(r'10\.\d{4,9}/[^\s)\]>"<]+')
SYN = re.compile(r'meta-?analy|systematic review|research synthesis', re.I)
TRIAL = re.compile(r'randomi[sz]ed|controlled trial|field experiment', re.I)
S = requests.Session(); S.headers['User-Agent'] = 'learning-wiki-openalex-pilot'


def get(url, params=None, tries=4):
    for i in range(tries):
        try:
            r = S.get(url, params=params, timeout=30)
            if r.status_code == 200:
                return r.json()
            if r.status_code == 404:
                return None
            time.sleep(2 ** i)
        except requests.RequestException:
            time.sleep(2 ** i)
    return {'error': True}


def clean(d):
    return d.rstrip('.,;:').lower()


def wiki_dois():
    out = set()
    for folder in ('claims', 'principles', 'patterns', 'elements', 'theories', 'strategies', 'designs', 'products'):
        for p in (W / folder).glob('*.md'):
            for m in DOI_RE.findall(p.read_text(encoding='utf-8', errors='ignore')):
                out.add(clean(m))
    for l in (W / 'sources' / 'manifest.ndjson').read_text().splitlines():
        try:
            d = json.loads(l).get('doi')
        except json.JSONDecodeError:
            continue
        if d:
            out.add(clean(d))
    return out


def works_by_doi(dois, select):
    """OpenAlex records for a list of DOIs, 50 per request."""
    res = {}
    dois = list(dois)
    def batch(chunk):
        q = '|'.join(chunk)
        data = get(f'{API}/works', {'filter': f'doi:{q}', 'per-page': 50, 'select': select})
        return chunk, data
    chunks = [dois[i:i + 50] for i in range(0, len(dois), 50)]
    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        for chunk, data in ex.map(batch, chunks):
            if not data or data.get('error'):
                for d in chunk:
                    res.setdefault(d, {'error': True})
                continue
            for w in data.get('results', []):
                if w.get('doi'):
                    res[clean(w['doi'].replace('https://doi.org/', ''))] = w
    return res


def retracted_check(all_dois):
    known = {json.loads(l)['doi'].lower() for l in (W / 'eval/source-validity/retracted.ndjson').read_text().splitlines() if l.strip()}
    recs = works_by_doi(sorted(all_dois), 'doi,is_retracted,title,publication_year')
    flagged = [dict(doi=d, title=w.get('title'), year=w.get('publication_year'), already_recorded=d in known)
               for d, w in recs.items() if w.get('is_retracted')]
    errors = sum(1 for w in recs.values() if w.get('error'))
    with open(OUT / 'retracted.ndjson', 'w') as fh:
        for f in flagged:
            fh.write(json.dumps(f) + '\n')
    found = sum(1 for w in recs.values() if not w.get('error'))
    return dict(dois=len(all_dois), in_openalex=found, lookup_errors=errors, flagged=len(flagged),
                flagged_already_recorded=sum(f['already_recorded'] for f in flagged),
                recorded_not_flagged=sorted(known - {f['doi'] for f in flagged}))


def open_copies():
    """The fetch-failed queue names ids only; their DOIs come from the queue files that listed them."""
    failed = set()
    for l in (W / 'eval/runs/queues/fetch-failed.ndjson').read_text().splitlines():
        try:
            failed.add(json.loads(l)['id'])
        except (json.JSONDecodeError, KeyError):
            continue
    id2doi = {}
    for q in (W / 'eval/runs/queues').glob('*.ndjson'):
        for l in q.read_text(errors='ignore').splitlines():
            try:
                d = json.loads(l)
            except json.JSONDecodeError:
                continue
            if isinstance(d, dict) and d.get('id') in failed and d.get('doi'):
                id2doi[d['id']] = d['doi']
    rows = [{'id': i, 'doi': d} for i, d in id2doi.items()]
    dois = {clean(r['doi']) for r in rows}
    recs = works_by_doi(dois, 'doi,title,best_oa_location,open_access')
    out = []
    for d in sorted(dois):
        w = recs.get(d) or {}
        loc = w.get('best_oa_location') or {}
        out.append(dict(doi=d, in_openalex=bool(w) and not w.get('error'), oa_status=(w.get('open_access') or {}).get('oa_status'),
                        pdf_url=loc.get('pdf_url'), landing=loc.get('landing_page_url'),
                        license=loc.get('license')))
    with open(OUT / 'open-copies.ndjson', 'w') as fh:
        for o in out:
            fh.write(json.dumps(o) + '\n')
    return dict(failed_ids=len(failed), failed_with_doi=len(dois), in_openalex=sum(o['in_openalex'] for o in out),
                with_pdf_url=sum(1 for o in out if o['pdf_url']),
                with_any_oa=sum(1 for o in out if o['pdf_url'] or (o['oa_status'] not in (None, 'closed'))))


def backward(have, n=300):
    import chase_citations as cc
    seeds = sorted(cc.seeds())
    random.seed(11); sample = random.sample(seeds, min(n, len(seeds)))
    recs = works_by_doi(sample, 'id,doi,referenced_works')
    # Crossref deposited references for the same seeds
    def cr(d):
        m = get(f'https://api.crossref.org/works/{d}')
        refs = ((m or {}).get('message') or {}).get('reference') or [] if m and not m.get('error') else None
        return d, refs
    with concurrent.futures.ThreadPoolExecutor(6) as ex:
        crossref = dict(ex.map(cr, sample))
    oa_refs = {d: (recs.get(d) or {}).get('referenced_works') or [] for d in sample}
    # resolve OpenAlex ids of all referenced works to DOIs
    ids = sorted({w for v in oa_refs.values() for w in v})
    id2doi = {}
    def ids_batch(chunk):
        q = '|'.join(x.rsplit('/', 1)[-1] for x in chunk)
        return get(f'{API}/works', {'filter': f'openalex:{q}', 'per-page': 50, 'select': 'id,doi,title,type,publication_year'})
    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        for data in ex.map(ids_batch, [ids[i:i + 50] for i in range(0, len(ids), 50)]):
            for w in (data or {}).get('results', []) if data and not data.get('error') else []:
                id2doi[w['id']] = w
    co = collections.Counter()
    for d, refs in oa_refs.items():
        for r in set(refs):
            w = id2doi.get(r)
            if w and w.get('doi'):
                co[clean(w['doi'].replace('https://doi.org/', ''))] += 1
    cr_co = collections.Counter()
    for d, refs in crossref.items():
        for r in {clean(x['DOI']) for x in refs or [] if x.get('DOI')}:
            cr_co[r] += 1
    cand = {k: v for k, v in co.items() if v >= 2 and k not in have}
    cr_cand = {k: v for k, v in cr_co.items() if v >= 2 and k not in have}
    meta = {clean(w['doi'].replace('https://doi.org/', '')): w for w in id2doi.values() if w.get('doi')}
    with open(OUT / 'backward-candidates.ndjson', 'w') as fh:
        for k, v in sorted(cand.items(), key=lambda kv: -kv[1]):
            w = meta.get(k, {})
            fh.write(json.dumps(dict(doi=k, seeds_citing=v, title=w.get('title'), type=w.get('type'),
                                     year=w.get('publication_year'), also_via_crossref=k in cr_cand)) + '\n')
    return dict(seeds_sampled=len(sample),
                seeds_with_refs_openalex=sum(1 for v in oa_refs.values() if v),
                seeds_with_refs_crossref=sum(1 for v in crossref.values() if v),
                mean_refs_openalex=round(sum(len(v) for v in oa_refs.values()) / len(sample), 1),
                mean_doi_refs_crossref=round(sum(len([x for x in v or [] if x.get('DOI')]) for v in crossref.values()) / len(sample), 1),
                cocited_not_in_wiki_openalex=len(cand), cocited_not_in_wiki_crossref=len(cr_cand),
                overlap=len(set(cand) & set(cr_cand)))


def forward(have, n=100, since=2023):
    rev = json.load(open(W / 'reverse-index.json'))['edges']['claims']
    ranked = sorted(rev, key=lambda s: -(len(rev[s].get('designs', [])) + 5 * len(rev[s].get('principles', [])) + 5 * len(rev[s].get('patterns', []))))
    dois = []
    for slug in ranked:
        p = W / 'claims' / f'{slug}.md'
        if not p.exists():
            continue
        m = DOI_RE.search(p.read_text(encoding='utf-8').split('## Evidence', 1)[-1])
        if m and clean(m.group(0)) not in dois:
            dois.append(clean(m.group(0)))
        if len(dois) >= n:
            break
    recs = works_by_doi(dois, 'id,doi,cited_by_count')
    found = []
    def citing(d):
        w = recs.get(d)
        if not w or w.get('error'):
            return d, []
        wid = w['id'].rsplit('/', 1)[-1]
        data = get(f'{API}/works', {'filter': f'cites:{wid},from_publication_date:{since}-01-01,type:article',
                                    'per-page': 200, 'select': 'doi,title,publication_year,type,cited_by_count'})
        return d, (data or {}).get('results', []) if data and not data.get('error') else []
    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        res = dict(ex.map(citing, dois))
    total = 0
    with open(OUT / 'forward-candidates.ndjson', 'w') as fh:
        for d, ws in res.items():
            for w in ws:
                total += 1
                t = w.get('title') or ''
                kind = 'synthesis' if SYN.search(t) else 'trial' if TRIAL.search(t) else None
                if not kind or not w.get('doi'):
                    continue
                wd = clean(w['doi'].replace('https://doi.org/', ''))
                if wd in have:
                    continue
                found.append(wd)
                fh.write(json.dumps(dict(cites=d, doi=wd, title=t, year=w.get('publication_year'), kind=kind,
                                         cited_by=w.get('cited_by_count'))) + '\n')
    return dict(load_bearing_studies=len(dois), in_openalex=sum(1 for d in dois if recs.get(d) and not recs[d].get('error')),
                citing_works_since=since, citing_articles_seen=total,
                new_syntheses_or_trials=len(set(found)),
                note='first 200 citing articles per study (one page)')


if __name__ == '__main__':
    have = wiki_dois()
    summary = {'wiki_dois': len(have)}
    for name, fn in (('open_copies', open_copies), ('backward', lambda: backward(have)),
                     ('forward', lambda: forward(have)), ('retracted', lambda: retracted_check(have))):
        t = time.time(); summary[name] = fn(); summary[name]['seconds'] = round(time.time() - t)
        print(name, json.dumps(summary[name]), flush=True)
        (OUT / 'summary.json').write_text(json.dumps(summary, indent=1))
