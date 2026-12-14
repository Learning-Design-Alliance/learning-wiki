# Deviations from the pre-registration

Each entry is dated and gives its reason. PREREGISTRATION.md is not edited.

## 2026-12-13: the local model's vectors were computed by a hosted copy of the same weights

The pre-registration says `BAAI/bge-base-en-v1.5` runs through sentence-transformers on CPU.
A pilot of 313 pages measured 4 pages a second on this container's 4 cores. At that rate the
139,366 pages would take about 9.8 hours, with the citation batches competing for the same
cores.

OpenRouter serves the same weights as `baai/bge-base-en-v1.5`. The hosted copy refuses input
over 512 tokens, where the local run cuts it off silently. So texts are cut to 510 word pieces
with the model's own tokenizer, which is what sentence-transformers does at
`max_seq_length = 512`, and then sent.

Before use, the hosted copy was checked against the CPU run on the 313-page pilot:

- document cosine: minimum 0.99994, mean 0.999999
- query cosine on 40 queries: minimum 0.999999
- mean top-10 overlap: 0.995 (one swap between near-tied pages)

What the comparison rests on is the model, not where it ran. The cost and time recorded
for "local" in `embedding-choice.json` are the CPU figures: cost $0, and the hours
extrapolated from the pilot. The hosted run's own cost is recorded beside them.
