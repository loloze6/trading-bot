"""Compare the size proof's runs (03_size.md, "The proof"): file by file against the run made before the change.

    VENV_PYTHON live_preparation/size_proof/compare.py ROOT

A: after_none and after_1 against before: every file identical, except the allowed differences named here
   (session.json: its start time and code commit; summary.md: the run's name and the added "size" on the portfolio
   line; for after_1, the run's copy of portfolio.json, which carries "size": 1).
B: after_half against before: every record identical (the same decisions); every scale, per USD of the account's
   total, exactly half (the total itself drifts: half the positions earn about half); every coin's target, per USD of
   the day's total, half; the account's gain (after costs) about half."""
import filecmp, json, sys
from pathlib import Path
import pandas as pd

root = Path(sys.argv[1]); base = root / "before"
ALLOWED = {"session.json", "summary.md", "portfolio.json"}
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
ratio = ((s1.scale / s1.total) / (s0.scale / s0.total))[s0.scale > 0]
c0 = pd.read_csv(base / "session_01/coins.csv"); c1 = pd.read_csv(h / "session_01/coins.csv")
tcol = [c for c in c0.columns if "target" in c][0]
# the day's total that set each hour's targets: the last scales.csv total at or before that hour
tot = lambda s, c: pd.merge_asof(c.assign(h=pd.to_datetime(c.hour)).sort_values("h"),
                                  s.groupby("hour").total.first().rename("t").reset_index().assign(h=lambda x: pd.to_datetime(x.hour))[["h", "t"]].sort_values("h"),
                                  on="h").t.values
rel = (c1[tcol] / tot(s1, c1)) - (c0[tcol] / tot(s0, c0)) / 2
gap = rel.abs()
a0 = pd.read_csv(base / "session_01/account.csv").total; a1 = pd.read_csv(h / "session_01/account.csv").total
out["after_half"] = {"records": len(rec), "records identical": int(rec_same),
                     "scale ratio min/max": [round(float(ratio.min()), 12), round(float(ratio.max()), 12)],
                     "target per USD of total vs half of before: largest gap": float(gap.max()),
                     "target column": tcol,
                     "gain after costs: before / half": [round(a0.iloc[-1] - a0.iloc[0], 2), round(a1.iloc[-1] - a1.iloc[0], 2)]}
print(json.dumps(out, indent=1))
