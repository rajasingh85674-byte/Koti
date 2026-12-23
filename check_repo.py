"""check_repo.py - run in the repo root before the first push: python3 check_repo.py
Lists local modules that some .py file imports but that are not in the folder, and checks the safety files."""
import ast
import os
import sys

root = os.path.dirname(os.path.abspath(__file__))
have = {f[:-3] for f in os.listdir(root) if f.endswith(".py")}
std = set(getattr(sys, "stdlib_module_names", ())) | {"kivy", "jnius", "android", "plyer", "requests", "certifi"}
missing = {}
for f in sorted(os.listdir(root)):
    if not f.endswith(".py"):
        continue
    tree = ast.parse(open(os.path.join(root, f), encoding="utf-8").read())
    for n in ast.walk(tree):
        names = []
        if isinstance(n, ast.Import):
            names = [a.name.split(".")[0] for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.level == 0 and n.module:
            names = [n.module.split(".")[0]]
        for m in names:
            if m not in have and m not in std:
                missing.setdefault(m, set()).add(f)
bad = 0
for m, users in sorted(missing.items()):
    print("MISSING module %s.py  (imported by %s)" % (m, ", ".join(sorted(users))))
    bad += 1
for p in ("buildozer.spec", ".github/workflows/build-apk.yml", "assets/NotoSansDevanagari-Regular.ttf", "assets/OFL.txt", "theme.py"):
    if not os.path.exists(os.path.join(root, p)):
        print("MISSING file", p)
        bad += 1
for p in (".env",):
    if os.path.exists(os.path.join(root, p)):
        print("MUST NOT EXIST:", p)
        bad += 1
print("OK - nothing missing" if not bad else "%d problem(s)" % bad)
sys.exit(1 if bad else 0)
