"""Compare the cap's and fall.json's proof runs (topic 70, "The proof").

    VENV_PYTHON live_preparation/leverage_cap_proof/compare.py AFTER BEFORE

BEFORE: runs with the code before the change (safety_stop_proof.py: `base_none` without stop_fall, `base_above` with
stop_fall 0.05). AFTER: runs with the change (leverage_cap_proof.py): `none`, `cap3` (max_leverage 3, not reached),
`above` (stop_fall 0.05), `cap3_above` (both), `acts` (max_leverage 0.3, reached).
A: none = base_none, every file but session.json (start time, commit) and summary.md (the run's name).
A2: cap3 = none, plus the run's portfolio.json and summary.md's sizing line; no cap.csv.
C: above = base_above, plus the new fall.json; C2: cap3_above = above, as A2.
B: acts: every hour before the cap's first act identical to none; at that hour every coin's target = none's x the
   factor in cap.csv, and factor = 0.3 / the leverage before.
D: fall.json (above) = (highest - total) / highest from account.csv at the last hour checked (the window end's closing
   row, a second row at that hour, is not checked by the safety stop)."""
import filecmp, json, sys
from pathlib import Path
import pandas as pd

after, before = Path(sys.argv[1]), Path(sys.argv[2])
files = lambda d: sorted(p.relative_to(d) for p in d.rglob("*") if p.is_file())


def cmp(a, b, allowed, new=frozenset()):
    fa, fb = files(a), files(b)
    differ = [str(f) for f in fa if f in fb and not filecmp.cmp(a / f, b / f, shallow=False)]
    extra = [str(f) for f in fb if f not in fa]
    return {"files": len(fa), "identical": len(fa) - len(differ), "differ": differ, "only_in_second": extra,
            "pass": {Path(x).name for x in differ} <= allowed and {Path(x).name for x in extra} <= new
            and not [f for f in fa if f not in fb]}


out = {"A none vs base_none": cmp(before / "base_none", after / "none", {"session.json", "summary.md"}),
       "A2 cap3 vs none": cmp(after / "none", after / "cap3", {"session.json", "summary.md", "portfolio.json"}),
       "C above vs base_above": cmp(before / "base_above", after / "above", {"session.json", "summary.md"}, {"fall.json"}),
       "C2 cap3_above vs above": cmp(after / "above", after / "cap3_above", {"session.json", "summary.md", "portfolio.json"})}
s = "session_01"
c0, c1 = pd.read_csv(after / "none" / s / "coins.csv"), pd.read_csv(after / "acts" / s / "coins.csv")
cap = pd.read_csv(after / "acts" / s / "cap.csv")
first = cap.hour.iloc[0]
same_before = c1[c1.hour < first].reset_index(drop=True).equals(c0[c0.hour < first].reset_index(drop=True))
t0, t1 = (c[c.hour == first].set_index("coin").target for c in (c0, c1))
held = t0.abs() > 0
ratio = (t1[held] / t0[held])
out["B acts"] = {"hours capped": len(cap), "of hours": int(c1.hour.nunique()), "first": first,
                 "every hour before identical to none": bool(same_before),
                 "targets at the first act / none's: min, max": [float(ratio.min()), float(ratio.max())],
                 "factor in cap.csv": float(cap.factor.iloc[0]),
                 "factor = 0.3 / leverage before (largest gap)": float((cap.factor - 0.3 / cap.leverage_before).abs().max()),
                 "leverage before: max": float(cap.leverage_before.max()),
                 "pass": bool(same_before) and float((ratio - cap.factor.iloc[0]).abs().max()) < 1e-9}
acc = pd.read_csv(after / "above" / s / "account.csv")
acc = acc[~acc.hour.duplicated()]          # the window's end adds a second row at its last hour: the closing, not checked
fj = json.loads((after / "above" / "fall.json").read_text())
expected = 1 - acc.total.iloc[-1] / acc.total.cummax().iloc[-1]
out["D fall.json"] = {"fall.json": fj, "from account.csv (the last hour checked)": round(float(expected), 6),
                      "pass": abs(fj["fall"] - expected) < 1e-6 and str(fj["hour"]) == str(acc.hour.iloc[-1])}
out["all pass"] = all(v["pass"] for k, v in out.items() if isinstance(v, dict))
print(json.dumps(out, indent=1, default=str))
(Path(__file__).resolve().parent / "result.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
