"""Compare the size proof's runs (03_size.md, "The proof"): file by file against the run made before the change.

    VENV_PYTHON live_preparation/size_proof/compare.py ROOT

A: after_none and after_1 against before: every file identical, except the allowed differences named here
   (session.json: its start time and code commit; summary.md: the added "size" on the portfolio line).
B: after_half against before: every record identical (the same decisions); every scale exactly half; every coin's
   target half (within one step); the account's gain (after costs) about half."""
import filecmp, json, sys
from pathlib import Path
import pandas as pd

root = Path(sys.argv[1]); base = root / "before"
ALLOWED = {"session.json", "summary.md"}
out = {}

def files(d):
    return sorted(p.relative_to(d) for p in d.rglob("*") if p.is_file() and not p.name.startswith("_"))

for name in ["after_none", "after_1"]:
    d = root / name
    a, b = files(base), files(d)
    same = [f for f in a if f in b and filecmp.cmp(base / f, d / f, shallow=False)]
    differ = [str(f) for f in a if f in b and f not in same]
    out[name] = {"files": len(a), "identical": len(same), "differ": differ,
                 "only_before": [str(f) for f in a if f not in b], "only_after": [str(f) for f in b if f not in a],
                 "pass": set(Path(x).name for x in differ) <= ALLOWED and len(a) == len(b)}
    s0 = json.loads((base / "session_01/session.json").read_text()); s1 = json.loads((d / "session_01/session.json").read_text())
    out[name]["session.json keys that differ"] = sorted(k for k in s0 if s0[k] != s1.get(k))

h = root / "after_half"
rec = [f for f in files(base) if f.parts[1:2] == ("records",)]
rec_same = sum(filecmp.cmp(base / f, h / f, shallow=False) for f in rec)
s0 = pd.read_csv(base / "session_01/scales.csv"); s1 = pd.read_csv(h / "session_01/scales.csv")
ratio = (s1.scale / s0.scale)[s0.scale > 0]
c0 = pd.read_csv(base / "session_01/coins.csv"); c1 = pd.read_csv(h / "session_01/coins.csv")
tcol = [c for c in c0.columns if "target" in c][0]
gap = (c1[tcol] - c0[tcol] / 2).abs()
a0 = pd.read_csv(base / "session_01/account.csv").total; a1 = pd.read_csv(h / "session_01/account.csv").total
out["after_half"] = {"records": len(rec), "records identical": int(rec_same),
                     "scale ratio min/max": [round(float(ratio.min()), 12), round(float(ratio.max()), 12)],
                     "target vs half of before: largest gap (coins)": float(gap.max()),
                     "target column": tcol,
                     "gain after costs: before / half": [round(a0.iloc[-1] - a0.iloc[0], 2), round(a1.iloc[-1] - a1.iloc[0], 2)]}
print(json.dumps(out, indent=1))
