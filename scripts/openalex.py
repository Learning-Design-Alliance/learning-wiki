"""openalex.py — the OpenAlex calls the wiki's tools share.

OpenAlex is free, needs no key, and its data is CC0, so what is derived from it can be committed.
The pilot of 2026-11-28 (eval/openalex-pilot/README.md) measured four uses, and these helpers serve
them:

- `references(dois)`: each work's reference list as DOIs. OpenAlex held reference lists for 288 of
  300 strong-study seeds against Crossref's 256, and 57 references a seed against 45, so
  chase_citations.py unions the two.
- `citing(doi, since)`: newer works citing a study, for the forward chase.
- `open_copy(record)`: the best legal open location, for fetching.
- `works(dois, select)`: records by DOI, 50 a request, e.g. for `is_retracted`. An OpenAlex flag is
  never recorded as a retraction by itself: it missed 8 the wiki records and flagged 1 that Crossref
  carries no notice for, so check_source_validity.py lists it for a person and records a retraction
  only from a Crossref notice.

No request carries an email address or any other detail about the person running it. When the
environment sets OPENALEX_API_KEY (free from openalex.org) it is sent, which raises the rate limit. A failed
request returns None or leaves a DOI out: absence of a record is never read as a verdict.
"""
from __future__ import annotations

import concurrent.futures
import os
import time

import requests

API = "https://api.openalex.org"
SESSION = requests.Session()
SESSION.headers["User-Agent"] = "learning-wiki-tools"
BATCH = 50


def clean_doi(d: str) -> str:
    return (d or "").replace("https://doi.org/", "").rstrip(".,;:").lower()


def get(path: str, params: dict | None = None, tries: int = 7):
    """JSON for an OpenAlex path, None on 404, {"error": True} when it could not be reached.
    A 429 (OpenAlex allows about 10 requests a second) waits longer than other failures, since two
    tools sharing the limit is the usual cause."""
    params = dict(params or {})
    if os.environ.get("OPENALEX_API_KEY"):
        # A free key raises the rate limit and allows cursor paging; without one, page numbers to
        # 10,000 results a query still work. Never logged or written anywhere.
        params["api_key"] = os.environ["OPENALEX_API_KEY"]
    for i in range(tries):
        try:
            r = SESSION.get(f"{API}{path}", params=params, timeout=60)
            if r.status_code == 200:
                return r.json()
            if r.status_code == 404:
                return None
            time.sleep(5 * (i + 1) if r.status_code == 429 else min(2 ** i, 30))
        except requests.RequestException:
            time.sleep(min(2 ** i, 30))
    return {"error": True}


def _batches(items: list) -> list:
    return [items[i:i + BATCH] for i in range(0, len(items), BATCH)]


def works(dois, select: str, workers: int = 4) -> dict:
    """{doi: record} for the DOIs OpenAlex holds. A DOI whose batch failed maps to {"error": True}."""
    dois = sorted({clean_doi(d) for d in dois if d})
    out: dict = {}

    def one(chunk):
        return chunk, get("/works", {"filter": "doi:" + "|".join(chunk), "per-page": BATCH,
                                     "select": select if "doi" in select.split(",") else select + ",doi"})
    with concurrent.futures.ThreadPoolExecutor(workers) as ex:
        for chunk, data in ex.map(one, _batches(dois)):
            if not data or data.get("error"):
                for d in chunk:
                    out.setdefault(d, {"error": True})
                continue
            for w in data.get("results", []):
                if w.get("doi"):
                    out[clean_doi(w["doi"])] = w
    return out


def ids_to_dois(ids, workers: int = 4) -> dict:
    """{openalex id: doi} for works that have one."""
    ids = sorted({i.rsplit("/", 1)[-1] for i in ids if i})
    out: dict = {}

    def one(chunk):
        return get("/works", {"filter": "openalex:" + "|".join(chunk), "per-page": BATCH, "select": "id,doi"})
    with concurrent.futures.ThreadPoolExecutor(workers) as ex:
        for data in ex.map(one, _batches(ids)):
            for w in (data or {}).get("results", []) if data and not data.get("error") else []:
                if w.get("doi"):
                    out[w["id"].rsplit("/", 1)[-1]] = clean_doi(w["doi"])
    return out


def references(dois, workers: int = 4) -> dict:
    """{doi: [referenced DOIs]} for the works OpenAlex holds a reference list for."""
    recs = works(dois, "doi,referenced_works", workers)
    refs = {d: [r.rsplit("/", 1)[-1] for r in (w.get("referenced_works") or [])]
            for d, w in recs.items() if not w.get("error")}
    id2doi = ids_to_dois({r for v in refs.values() for r in v}, workers)
    return {d: sorted({id2doi[r] for r in v if r in id2doi}) for d, v in refs.items() if v}


def citing(doi: str, since: int, per_page: int = 200, select: str = "doi,title,publication_year,type,cited_by_count"):
    """Articles citing `doi` published from `since` on (one page, most-cited first). None if not found."""
    w = get(f"/works/doi:{clean_doi(doi)}", {"select": "id"})
    if not w or w.get("error"):
        return None
    wid = w["id"].rsplit("/", 1)[-1]
    data = get("/works", {"filter": f"cites:{wid},from_publication_date:{since}-01-01,type:article",
                          "sort": "cited_by_count:desc", "per-page": per_page, "select": select})
    if not data or data.get("error"):
        return None
    return data.get("results", [])


def open_copy(record: dict):
    """{url, host, version} for the best legal open location of an OpenAlex record, else None."""
    loc = (record or {}).get("best_oa_location") or {}
    url = loc.get("pdf_url") or loc.get("landing_page_url")
    if not url:
        return None
    return {"url": url, "host": (loc.get("source") or {}).get("type") or "openalex", "version": loc.get("version"),
            "pdf": bool(loc.get("pdf_url"))}
