#!/bin/bash
# publish_site.sh — replace the published site (the gh-pages branch) with a built one, in one commit.
#   scripts/publish_site.sh <site dir> <custom domain> [open PR numbers...]
#
# This was peaceiris/actions-gh-pages. It empties a checkout with `git rm -r *`, which took 75 minutes at 300,000 files,
# and a PR preview written to gh-pages in that time made GitHub refuse the push: on 2026-12-24 a deploy failed that way twice and
# held the next one up for three hours. This never checks the branch out. It writes the built files straight into a tree,
# puts the open PRs' previews beside them from the branch as it stands at that moment, and pushes within seconds of reading it;
# a push that still loses the race is repeated on the newer branch, reusing the tree.
set -euo pipefail
site=$(cd "$1" && pwd); domain=$2; shift 2
touch "$site/.nojekyll"
echo "$domain" > "$site/CNAME"      # without it every deploy drops the domain, and it falls back to a 404
index=$(mktemp -u); export GIT_INDEX_FILE=$index
# --force: the repository's .gitignore must not decide what the site holds (it names folders the site has).
git -C "$(git rev-parse --show-toplevel)" --work-tree="$site" add --all --force "$site"
git rm -r -q --cached --ignore-unmatch pr-preview
limit=850000000
for try in 1 2 3 4 5; do
  git fetch -q --depth 1 origin gh-pages
  parent=$(git rev-parse FETCH_HEAD)
  git rm -r -q --cached --ignore-unmatch pr-preview
  size=$(du -sb --exclude=pr-preview "$site" | cut -f1)
  for n in "$@"; do
    if git cat-file -e "$parent:pr-preview/pr-$n" 2>/dev/null; then
      add=$(git ls-tree -r -l "$parent:pr-preview/pr-$n" | awk '{s+=$4} END {print s+0}')
      # The site goes first: a preview that would take it past the limit is left out, and comes back when its PR is pushed to.
      if [ $((size + add)) -gt $limit ]; then
        echo "::warning title=PR preview dropped::pr-preview/pr-$n does not fit beside the site under GitHub Pages' limit; this deploy leaves it out."
      else
        git read-tree --prefix="pr-preview/pr-$n/" "$parent:pr-preview/pr-$n"
        size=$((size + add)); echo "carried pr-preview/pr-$n"
      fi
    fi
  done
  commit=$(git commit-tree "$(git write-tree)" -p "$parent" -m "deploy: ${GITHUB_SHA:-$(git rev-parse HEAD)}")
  if git push -q origin "$commit:refs/heads/gh-pages"; then echo "published $commit (try $try)"; rm -f "$index"; exit 0; fi
  echo "gh-pages moved while publishing; trying again on the newer branch"
  sleep $((try * 5))
done
echo "::error title=Site not published::gh-pages kept moving; five pushes were refused."; exit 1
