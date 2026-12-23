"""removal_check.py OLD_DIR NEW_DIR - proves 0 removal: every class, function, method and top-level constant of every .py in
OLD_DIR must still exist in NEW_DIR. Exit code 0 only when nothing is missing."""
import ast
import os
import sys


def names(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    out = set()
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out.add(n.name)
            if isinstance(n, ast.ClassDef):
                for m in n.body:
                    if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        out.add(n.name + "." + m.name)
                    elif isinstance(m, ast.Assign):
                        out.update(n.name + "." + t.id for t in m.targets if isinstance(t, ast.Name))
        elif isinstance(n, ast.Assign):
            out.update(t.id for t in n.targets if isinstance(t, ast.Name))
    return out


old, new = sys.argv[1], sys.argv[2]
bad = 0
for f in sorted(os.listdir(old)):
    if not f.endswith(".py"):
        continue
    p = os.path.join(new, f)
    if not os.path.exists(p):
        print("FILE MISSING in new:", f)
        bad += 1
        continue
    gone = sorted(names(os.path.join(old, f)) - names(p))
    if gone:
        print("%s: MISSING %s" % (f, gone))
        bad += len(gone)
print("Removed Features Check: 0 removed" if not bad else "REMOVAL FOUND: %d" % bad)
sys.exit(1 if bad else 0)
