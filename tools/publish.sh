#!/usr/bin/env bash
# Publish this repository to GitHub Pages in one step.
#   1. the repository must exist (github.com/new -> drkim-lab -> Public -> Create)
#   2. bash tools/publish.sh
# Pushes main, turns on Pages (main /docs), waits for the build, prints the live URL.
set -euo pipefail

REPO="${REPO:-kimhg0000/drkim-lab}"
BRANCH="${BRANCH:-main}"
cd "$(dirname "$0")/.."

if ! gh repo view "$REPO" >/dev/null 2>&1; then
  cat <<EOF
The repository $REPO does not exist yet, and the connected GitHub app cannot create it.

Create it once, empty, at https://github.com/new
  Repository name: ${REPO#*/}
  Visibility:      Public
  (leave README, .gitignore and licence unchecked)

Then run this script again.
EOF
  exit 2
fi

if ! git remote get-url origin >/dev/null 2>&1; then
  git remote add origin "https://github.com/$REPO.git"
fi

git push -u origin "$BRANCH"

if gh api "repos/$REPO/pages" >/dev/null 2>&1; then
  gh api -X PUT "repos/$REPO/pages" \
    -f "source[branch]=$BRANCH" -f "source[path]=/docs" >/dev/null
else
  gh api -X POST "repos/$REPO/pages" \
    -f "source[branch]=$BRANCH" -f "source[path]=/docs" >/dev/null
fi

URL="$(gh api "repos/$REPO/pages" --jq '.html_url')"
echo "Pages enabled: $URL"

for _ in $(seq 1 40); do
  STATE="$(gh api "repos/$REPO/pages/builds/latest" --jq '.status' 2>/dev/null || echo pending)"
  echo "  build status: $STATE"
  [ "$STATE" = "built" ] && break
  sleep 15
done

for path in "" "posts/gemini-notebook-5-prompts/" "posts/nano-banana-3-prompt-formula/" \
            "about/" "privacy/" "contact/" \
            "rss.xml" "sitemap.xml" "robots.txt" "ads.txt"; do
  code=$(curl -s -o /dev/null -w '%{http_code}' "$URL$path")
  echo "$code  $URL$path"
done
