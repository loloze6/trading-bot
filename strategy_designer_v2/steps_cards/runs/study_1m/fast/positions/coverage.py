"""How complete is each column? Counts only, no price.   /root/venv/bin/python positions/coverage.py   -> positions/tables/coverage.json"""
import json, sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); import fetch_metrics as FM
out = {}
for f in sorted(FM.D.glob("*.npz")):
    if f.name.startswith("part"): continue
    x = FM.load(f.stem); a = x.index[0]; x = x["2022":]; ok = (x.age <= 70); y = x.index.year
    out[f.stem] = {"from": str(a.date()), "hours usable, of 100": {c: {int(k): round(100 * float(v.mean()), 1) for k, v in ((x[c] > 0) & ok).groupby(y) if k < 2025} for c in FM.COLS}}
(Path(__file__).resolve().parent / "tables/coverage.json").write_text(json.dumps(out, indent=1) + "\n")
for p, o in out.items(): print(p, o["from"], {c: list(v.values()) for c, v in o["hours usable, of 100"].items()})
