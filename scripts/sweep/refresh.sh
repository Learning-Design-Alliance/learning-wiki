#!/bin/bash
# The monthly source refresh (README.md here): for each source, write a dated addition of what has
# been published or indexed since the universe was last read, screen it with both models, record the
# verdicts, and rebuild the sweep queues. It reads no article; start the driver afterwards with
#   SWEEP_ONLY="ref refsplit" bash scripts/sweep/start.sh
# Usage: bash scripts/sweep/refresh.sh [pmc] [eric] [openalex] [arxiv] [hci]   (default: all five)
set -euo pipefail
W=$(cd "$(dirname "$(readlink -f "$0")")/../.." && pwd)
cd "$W"
[ -n "${OPENROUTER_API_KEY:-}" ] || { echo "OPENROUTER_API_KEY is not set" >&2; exit 1; }
declare -A U=([pmc]=pmc-teaching-trials [eric]=eric-intervention-studies
              [openalex]=openalex-education-syntheses-trials [arxiv]=arxiv-education-research
              [hci]=openalex-hci-learning)
today=$(date +%F)
for s in "${@:-pmc eric openalex arxiv hci}"; do
  for src in $s; do
    u=${U[$src]:?"unknown source $src (pmc, eric, openalex, arxiv or hci)"}
    # a universe not built yet has nothing to refresh (the HCI universe is built once by hand first)
    [ -e "eval/screening/$u.ndjson" ] || { echo "$u is not built yet; skipped"; continue; }
    python3 scripts/screen_sources.py --refresh "$u"
    a="$u--$today"
    [ -e "eval/screening/$a.ndjson" ] || continue   # nothing new
    python3 scripts/screen_sources.py --screen "$a"
    python3 scripts/screen_sources.py --screen "$a"   # once more for any failed call; done ones are skipped
    # arXiv's second screen asks the subject test alone (2026-11-16: physics written "for teaching" is out)
    [ "$src" = arxiv ] && python3 scripts/screen_sources.py --screen "$a" --rescope
    python3 scripts/screen_sources.py --record "$a" --apply
  done
done
python3 scripts/sweep/rebuild_queues.py
python3 scripts/sweep/rank_hci.py --drop --queue eval/runs/queues/sweep-refresh.ndjson   # the interface rule (INCLUSION.md)
python3 scripts/sweep/order_refresh.py   # syntheses, then trials: a month reads six batches at most
