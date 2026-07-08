#!/bin/bash
# One-command publish: build -> leak-check -> sync into git clone -> push.
# Credentials: none stored; git push uses the OS credential helper.
set -e
PROJECT="$(cd "$(dirname "$0")" && pwd)"
CLONE="${SITE_CLONE:-$HOME/Documents/GitHub/my-site}"

echo "-> building site"
python3 "$PROJECT/build_site.py"

echo "-> leak check"
python3 "$PROJECT/tools/leak_check.py" "$PROJECT/site"

if [ ! -d "$CLONE/.git" ]; then
  echo "x repo clone not found at: $CLONE (set SITE_CLONE or clone your pages repo there)"
  exit 1
fi

echo "-> syncing site/ into clone"
cp -R "$PROJECT/site/." "$CLONE/"
touch "$CLONE/.nojekyll"

cd "$CLONE"
git add -A
if git diff --cached --quiet; then
  echo "ok: nothing new to publish"
  exit 0
fi
git commit -m "publish: $(date '+%Y-%m-%d %H:%M')"
git push origin main
echo "ok: pushed"
