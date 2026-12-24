# MANIFEST - Titan Matic / Tactical Neural Matrix (package org.tdn.tacticalneuralmatrix)

## A. Made or merged by Claude (in this package, exact repo paths)
| File | What it is |
|---|---|
| main.py | your 4,393-line app + added: voice hooks (voice_stop, copy_last_output), last_output, BULL/BEAR counter, 44 dp rows. Nothing removed. |
| ui_hud.py | NAVY TERMINAL, MIT DARK, neon all kept + added TERMINAL theme (default) |
| ui_cards.py | + VoiceBar |
| tech_screen.py | + touch crosshair / OHLC / zone tap / faded candles / toggles / VoiceBar |
| theme.py | merge: old tokens + handoff tokens, nothing removed |
| risk_rules.py | handoff file; daily cap 2% (was 3%), 30 min cooldown, 1% per trade |
| RISK_RULES.json | written by Claude from the same values (not in your handoff) |
| connector_contract.py | handoff file, unchanged |
| buildozer.spec | NEW, written fresh for the new repo (ttf in include_exts, ARM64) - never built |
| .github/workflows/build-apk.yml | NEW, never run |
| check_repo.py, removal_check.py | checkers |
| FEATURE_LIST.md, assets/README.md | docs |
| docs/ | UI_SPEC, CONNECTOR_CONTRACT, MASTER_BLUEPRINT (.md + .pdf), CLAUDE_CONTEXT |

## B. Copy from the OLD repo, untouched (28 .py files; Claude has NOT changed or rewritten any of them)
Not available to Claude (18): agents, agent_brain, agent_memory, agent_roster, agent_talk, broker, budget, connectors, forex,
main_leader, market_board, market_flow, mentor, multi_scan, reply_agent, risk_manager, view_server, voice_engine
Available but unchanged (10): alerts_local, custom_voice, learn_desk, learn_screen, news_impact, patterns, smc_engine,
trading_knowledge, voice_forex, voice_mic

## C. Also from the OLD repo
assets/NotoSansDevanagari-Regular.ttf, assets/OFL.txt, .gitignore (and any other asset, e.g. logo.png).
Do NOT copy: old build.yml (replaced by build-apk.yml), old buildozer.spec (replaced), "(1)" files, .env, keys.

## D. Rules kept
0 removal; WAIT / NO-ACTION; manual CONFIRM; OFFLINE / NO LIVE DATA; AI never places orders; no key in the repo.
