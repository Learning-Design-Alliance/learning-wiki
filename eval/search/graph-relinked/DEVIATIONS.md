# Graph search re-test: departures from the pre-registration

Each entry is dated and says whether it could have changed a result.

## 2026-12-15 · How the vectors were made

The pre-registration says every page is re-embedded at this study's commit, with page text built as in study 1.
The first study made its vectors by hand from `search_signals.py`; this study adds an `embed` command to
`scripts/search_graph_tasks.py` that builds the page text with `search_signals.cmd_docs` and embeds every page and
query with `qwen/qwen3-embedding-8b` through the API. 140,192 pages, 3,022 seconds, about $0.53 by the running
total in the log (`emb.json` records only the cost of the last call, the queries). No effect on results.

## 2026-12-15 · Judging restarted with more workers

Round-1 judging ran at 8 parallel requests and would have taken about three hours. It was stopped after 1,521
pairs and restarted at 32 (`JUDGE_WORKERS`); judged pairs are skipped on restart, and no line of the judgments file
was torn. The judge, prompt and token cap are unchanged, so no grade could differ. 16,768 pairs were judged in
round 1 and 269 in round 2, none of them missing a grade.

## 2026-12-15 · Second judge on the new pairs only

The pre-registration says the second judge grades a seeded 15% sample of the new pairs. `cmd_agree` sampled from
every judgment, including the 16,509 carried over from the first study, so it was changed to skip those. As in the
first study, the second judge (`z-ai/glm-5.3-flash`) returned nothing for part of the sample: 1,921 of 2,492. No
decision rests on agreement.

## 2026-12-15 · Two tuning rounds

As in the first study, weights were tuned after round 1, the tuned systems' lists were pooled and judged (round 2,
269 new pairs), and weights were tuned again; the second tuning is the one scored. The pre-registration does not
spell out the rounds; this is the first study's procedure, unchanged. Only family B's weights moved in the second
round (one edge weight to 0.5).
