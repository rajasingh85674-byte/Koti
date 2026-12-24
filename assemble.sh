#!/bin/bash
# assemble.sh OLD_REPO NEW_REPO - run from inside the unzipped tnm_package folder.
# 1 copy the 28 untouched old files  2 lay Claude's files on top  3 checks  4 stops before git (you push yourself)
set -u
OLD="$(cd "$1" && pwd)"; NEW="$2"; PKG="$(cd "$(dirname "$0")" && pwd)"
[ -f "$OLD/main.py" ] || { echo "OLD_REPO has no main.py"; exit 1; }
mkdir -p "$NEW" && NEW="$(cd "$NEW" && pwd)"
bash "$PKG/copy_from_old.sh" "$OLD" "$NEW" || exit 1
for f in main.py ui_hud.py ui_cards.py tech_screen.py theme.py risk_rules.py connector_contract.py check_repo.py removal_check.py \
         RISK_RULES.json buildozer.spec FEATURE_LIST.md copy_from_old.sh assemble.sh MANIFEST.md TERMUX_CHECKLIST.md; do
  cp "$PKG/$f" "$NEW/$f" || { echo "cannot copy $f"; exit 1; }
done
mkdir -p "$NEW/.github/workflows" "$NEW/assets" "$NEW/docs"
cp "$PKG/.github/workflows/build-apk.yml" "$NEW/.github/workflows/"
cp "$PKG/assets/README.md" "$NEW/assets/README.md"
cp "$PKG"/docs/* "$NEW/docs/"
cd "$NEW" || exit 1
echo "--- check_repo"; python3 check_repo.py || exit 1
echo "--- removal_check"; python3 removal_check.py "$OLD" "$NEW" || exit 1
echo "--- spec"; grep -n "include_exts" buildozer.spec
echo "--- secrets / duplicates"
ls -a | grep -E "^\.env$| \([0-9]+\)" && { echo "STOP: remove the files above"; exit 1; }
grep -rnE "sk-[A-Za-z0-9]{20,}" --include="*.py" --include="*.json" --include="*.md" --include="*.yml" . && { echo "STOP: a key-like text was found"; exit 1; }
echo "ASSEMBLE OK - now: git add -A, git commit, git push"
