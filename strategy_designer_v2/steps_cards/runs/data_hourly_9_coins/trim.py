import sys, csv
from pathlib import Path
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
CUT = 1767225600  # 2026-01-01 00:00 UTC
for p in sorted(src.glob("*_60.csv")):
    rows = list(csv.reader(p.open()))
    keep = [r for r in rows if int(r[0]) < CUT]
    with (dst / p.name).open("w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(keep)
    print(p.name, len(rows), "kept", len(keep), "after 2025:", len(rows) - len(keep))
