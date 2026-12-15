# Deviations from the pre-registration

1. **2026-12-15, `score` crashed on families with no test queries.** `queries_with_relevant` read `per["S"]` from a
   `defaultdict`, which created an empty entry for families A, C and D (this study has test queries only in B), and
   the mean of that empty entry was `None`. Fixed to `per.get("S", {})`. The fix changes no number for B; it only
   lets the script finish.
2. **2026-12-15, edge use counted by a separate script.** The pre-registration asks for the edges the tuned expansion
   traversed for the test queries; `search_graph_tasks.py` has no command for it. `edge_use.py` (in this folder)
   counts, for each test query's filtered G2-route top 50, the pages each edge type reached under the tuned weights,
   and how many of them changed since the re-test's report commit (`48eb178f078`; the changed paths are in
   `changed-since-retest.txt`). It reads only files the study wrote, and was written after scoring.
