# Termux checklist (in this order)

    pkg install -y git python unzip
    termux-setup-storage
    cd ~
    git clone <OLD_REPO_URL> old_repo          # your old repo, read-only source
    mkdir new_repo && cd new_repo && git init
    unzip ~/storage/downloads/tnm_package.zip -d ~/pkg    # this package

1. Copy the 28 old files untouched (stops if one is missing):

       bash ~/pkg/tnm_package/copy_from_old.sh ~/old_repo ~/new_repo

2. Copy Claude's files over (this replaces only main, ui_hud, ui_cards, tech_screen, theme, docs):

       cp -r ~/pkg/tnm_package/. ~/new_repo/

3. Put the font in: assets/NotoSansDevanagari-Regular.ttf and assets/OFL.txt come from the old repo (script does it).
   If the old repo has no ttf, add it by hand.
4. Check completeness:      cd ~/new_repo && python3 check_repo.py      (must print: OK - nothing missing)
5. Prove 0 removal:          python3 removal_check.py ~/old_repo ~/new_repo   (must print: Removed Features Check: 0 removed)
6. No secrets:               ls -a | grep -E "\.env|\(1\)"  (must print nothing);  grep -rniE "sk-[A-Za-z0-9]{20}" . (nothing)
7. Do not copy the old build.yml or the old buildozer.spec (the new ones are already in place).
8. git add -A && git commit -m "Titan Matic: add-only UI, voice bar, tokens, risk rules" && git remote add origin <NEW_URL> && git push -u origin main
9. In buildozer.spec confirm the line source.include_exts has ttf. Then watch the Actions tab.
10. Revoke the OpenAI key that was pasted in the chat, make a new one.
