import sys, filecmp
from pathlib import Path
a, b = Path(sys.argv[1]), Path(sys.argv[2])
fa = {p.relative_to(a) for p in a.rglob("*") if p.is_file()}
fb = {p.relative_to(b) for p in b.rglob("*") if p.is_file()}
same = [f for f in sorted(fa & fb) if filecmp.cmp(a / f, b / f, shallow=False)]
diff = [str(f) for f in sorted(fa & fb) if f not in set(same)]
print(f"files {len(fa)} before, {len(fb)} after; identical {len(same)}")
print("differ:", diff)
print("only before:", sorted(map(str, fa - fb)))
print("only after:", sorted(map(str, fb - fa)))
