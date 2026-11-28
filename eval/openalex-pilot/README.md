# OpenAlex pilot (2026-11-28)

A one-off measurement of what OpenAlex would add to the wiki, run on samples before anything is built. OpenAlex is
free, needs no key, and its data is CC0, so these derived lists can be committed. Nothing here touched a wiki page.
The script is `scripts/openalex_pilot.py`; its outputs are in this folder. It ran on the tree before the Tier A
pruning merged (learning-wiki #640), so the wiki DOI count includes the claims that pruning removed.

| Use | Sample | Result |
|---|---|---|
| Backward citations | 300 of 2,585 strong-study seeds (`chase_citations.seeds`) | OpenAlex has reference lists for 288 seeds, Crossref for 256. Mean references per seed: 57.4 against 45.4 with a DOI. Works cited by two or more seeds and not in the wiki: **709 via OpenAlex, 485 via Crossref**, 482 of them in both. |
| Forward citations | the 100 studies the most principle, pattern and design pages lean on | 96 found. Articles citing them since 2023: 11,664 (first 200 per study only). Of those, **192 new syntheses (61) or trials (131)** by title are not in the wiki. |
| Open copies | the 125 entries in `fetch-failed.ndjson` whose DOI is known | 122 found; **22 list an open PDF**, and 40 have some open-access location. |
| Retraction flags | every DOI the wiki cites (20,698) | 20,449 found. 6 flagged retracted: 3 already in `eval/source-validity/retracted.ndjson`, **2 new and confirmed by a Crossref retraction notice**, and 1 that Crossref does not confirm. 8 retractions the wiki already records are not flagged by OpenAlex. |

## What it shows

- **Backward citations: worth switching.** OpenAlex covers more seeds and more references per seed, and adds about
  47% more co-cited candidates than Crossref, almost all of Crossref's included. Among the OpenAlex-only candidates
  are on-topic studies Crossref misses, such as McDaniel, Roediger & McDermott (2007), "Generalizing test-enhanced
  learning from the laboratory to the classroom" (doi:10.3758/bf03194052), and "The testing effect with authentic
  educational materials: A cautionary note" (2014, doi:10.1037/h0101801). Both lists also carry the meta-analysis
  methods literature (PRISMA, metafor, Egger's test). `chase_citations.py` already drops those by venue and title,
  so the raw counts overstate the yield.
- **Forward citations: the most useful new use.** The candidates are recent, well-cited syntheses of exactly what
  the load-bearing claims are about: teacher professional development, growth mindset, feedback, teacher-student
  relationships and autonomy support. This is where replications and contradictions of load-bearing claims would
  appear. A title filter is crude: some candidates are off-topic, such as work motivation and job performance, and
  they still need the scope screen used on every batch.
- **Open copies: a small but cheap gain.** 22 of 125 failed fetches could be retried from a legal open PDF.
- **Retractions: a second source is worth having.** Neither source is complete. OpenAlex found two retractions the
  wiki's check had missed, and it missed eight that the wiki records. Every OpenAlex flag still needs a Crossref
  notice before anything is recorded, because the third flag has none.

## The two confirmed retractions

- `10.1007/s40593-015-0046-z`: McLaren, van Gog et al. (2016), "Worked Examples are more Efficient for Learning than
  High-Assistance Instructional Software", *IJAIED*. The retraction notice is attached to the article's own DOI.
- `10.1371/journal.pone.0325976`: "Nurse educators' challenges of problem-based learning implementation at
  Ethiopian public universities" (2025), *PLOS ONE*; retraction notice `10.1371/journal.pone.0362429`.

Both are now recorded in `eval/source-validity/retracted.ndjson` by the wiki's own check
(`check_source_validity.run_retractions`, which found the Crossref notices once asked), with decisions in
`reviewed.ndjson`. The McLaren paper's only claim page is about its retraction and says so. The PLOS ONE retraction
is dated 2026-11-10, after the check's last look-up, and its eight claims rested on it alone, so they were removed
(`eval/removed/pages.ndjson`).

## Suggested next steps (not done)

1. Use OpenAlex `referenced_works` in `chase_citations.py`, with Crossref as the fallback.
2. Run a forward-citation pass on the load-bearing claims, add it to the monthly schedule, and send its candidates
   through the usual scope screen.
3. Retry the 22 open PDFs.
4. Add OpenAlex `is_retracted` to `check_source_validity.py` as a second source, recording a retraction only on a
   confirming Crossref notice.
