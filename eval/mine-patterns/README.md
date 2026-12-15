# Mined patterns: the record

What `scripts/mine_patterns.py` and `scripts/write_mined_patterns.py` decided on 2026-12-14 and 15, kept because
the run folder (`eval/runs/mine-patterns/`) is ignored.

- `candidates.json`: the 150 candidates both models agreed were new, general patterns (`--mine`).
- `joined.json`: those candidates after `--join`: 117 groups (a group joins only when both models put every pair
  in it together), 13 an existing pattern already states, and each drafted `new:` element matched to an existing
  canonical element where both models named the same one. `scripts/link_design_patterns.py` reads it for each
  design's mined pattern.
- `pages.ndjson`: one line per page the writer attempted, with its cost and every problem the mechanical checks
  and the reviewing model raised in each round. `creative-thinking-development-sequence` is held: the reviewer
  still faulted it after five rounds, so it was not written.

The maintainer read the candidate list and approved writing the pages on 2026-12-14.
