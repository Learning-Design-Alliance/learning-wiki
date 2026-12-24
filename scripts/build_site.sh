#!/bin/bash
# build_site.sh — build the docs site: the curated tier with mkdocs, the long tail with
# build_longtail.py, then a Pagefind index over both (docs_hooks/two_tier.py says why).
# One script, so the deploy, preview and validate workflows cannot drift apart.
#   scripts/build_site.sh [--strict]        SKIP_SEARCH=1 leaves out the Pagefind index (validate.yml)
#   COMPRESS_LONGTAIL=1 then serves the long tail from gzipped shards (build_longtail.py --compress),
#   after Pagefind, so search still indexes every page's full text.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf docs && mkdir -p docs
for dir in $(python3 -c "import sys; sys.path.insert(0, 'scripts'); import okf_lib; print(' '.join(okf_lib.CONTENT_FOLDERS))") branding; do
  ln -s ../$dir docs/$dir
done
ln -s ../index.md docs/index.md
ln -s ../CLAUDE.md docs/CLAUDE.md
ln -s ../evidence.md docs/evidence.md
ln -s ../checks.md docs/checks.md
ln -s ../pooled-estimates.md docs/pooled-estimates.md
ln -s ../disagreements.md docs/disagreements.md
mkdocs build ${1:-}
python3 scripts/build_longtail.py --site site
if [ -z "${SKIP_SEARCH:-}" ]; then
  # In parts of at most 20,000 pages, merged in the browser: one Pagefind run over the whole site
  # passed 13.6 GB at 140,000 pages and was killed on the 16 GB runner (build_search_index.py).
  python3 scripts/build_search_index.py --site site
fi
if [ -n "${COMPRESS_LONGTAIL:-}" ]; then
  python3 scripts/build_longtail.py --site site --compress
fi
