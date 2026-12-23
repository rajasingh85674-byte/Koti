#!/bin/bash
# copy_from_old.sh OLD_REPO NEW_REPO - copies the 28 untouched .py files + assets byte for byte and checks the checksums.
OLD="$1"; NEW="$2"
[ -d "$OLD" ] && [ -d "$NEW" ] || { echo "usage: bash copy_from_old.sh OLD_REPO NEW_REPO"; exit 1; }
FILES="agents agent_brain agent_memory agent_roster agent_talk broker budget connectors forex main_leader market_board market_flow mentor multi_scan reply_agent risk_manager view_server voice_engine alerts_local custom_voice learn_desk learn_screen news_impact patterns smc_engine trading_knowledge voice_forex voice_mic"
bad=0
for m in $FILES; do
  if [ ! -f "$OLD/$m.py" ]; then echo "MISSING in old repo: $m.py"; bad=1; continue; fi
  cp "$OLD/$m.py" "$NEW/$m.py"
  [ "$(sha256sum < "$OLD/$m.py")" = "$(sha256sum < "$NEW/$m.py")" ] || { echo "COPY DIFFERS: $m.py"; bad=1; }
done
mkdir -p "$NEW/assets"
for a in NotoSansDevanagari-Regular.ttf OFL.txt; do
  if [ -f "$OLD/assets/$a" ]; then cp "$OLD/assets/$a" "$NEW/assets/$a"; else echo "MISSING in old repo: assets/$a (add it by hand)"; bad=1; fi
done
[ -f "$OLD/.gitignore" ] && cp "$OLD/.gitignore" "$NEW/.gitignore"
[ $bad = 0 ] && echo "COPY OK: 28 files + assets" || { echo "PROBLEMS above - fix before going on"; exit 1; }
