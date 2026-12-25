"""Who makes which of the 215 incomplete common records again (finding 76; topic 84).   VENV_PYTHON -W ignore runs/study_1m/fast/whole/plan.py   -> whole/jobs.csv
Group 1: held by v8, v28 or v28's replay without hindsight. 2: step 5 confirmed AND step 6 profitable on the record as it was. 3: one of the two failed. Inside a group: the largest first, to the part with the least work so far.
Seconds: the record's own, brought to the windows asked today. Why this can't leak: nothing is read of a gain; only names, dates, answers already given and times."""
import gzip, json
from pathlib import Path
import pandas as pd
H = Path(__file__).resolve().parent; S = H.parents[3]; s = pd.read_csv(H.parent / "pull/tables/stale.csv"); s = s[s.missing > 0].copy()
P = S / "orchestration/combine/portfolios"; books = lambda v: {b["key"] for b in json.loads((P / v / "portfolio.json").read_text())["books"]}
text = gzip.open(P / "v28/honest.held.json.gz", "rt").read(); held = {k for k in s.key if k in text}; v8, v28 = books("v8"), books("v28"); R = {}
for k in s.key:
    run, i = k.split("__", 1); d = json.loads((S / "orchestration/common_record" / run / f"{i}.json").read_text()); R[k] = (d["step5"].get("status"), d["step6"].get("status"), d["step5"].get("statistic"), d.get("seconds"))
s[["step5 then", "step6 then", "t then", "seconds then"]] = [R[k] for k in s.key]; s["hours"] = s["seconds then"].astype(float) * s.asked / s.present / 3600
s["in"] = [" ".join(n for n, b in (("v8", v8), ("v28", v28), ("replay", held)) if k in b) for k in s.key]
ok = (s["step5 then"] == "confirmed") & (s["step6 then"] == "profitable enough"); s["group"] = [1 if a else 2 if b else 3 for a, b in zip(s["in"], ok)]
L = {p: 0.0 for p in "ABCD"}; part = {}
for g in (1, 2, 3):
    for k, h in s[s.group == g].sort_values("hours", ascending=False)[["key", "hours"]].itertuples(index=False): p = min(L, key=L.get); part[k] = p; L[p] += h
s["part"] = s.key.map(part); s = s.sort_values(["part", "group", "hours"], ascending=[True, True, False]); s[["part", "group", "key", "bar", "in", "asked", "missing", "step5 then", "t then", "step6 then", "hours"]].round(3).to_csv(H / "jobs.csv", index=False)
print(s.groupby(["part", "group"]).hours.agg(["size", "sum"]).round(1).unstack().to_string()); print(pd.crosstab(s.group, s.bar)); print(pd.crosstab(s["step5 then"].fillna("?"), s["step6 then"].fillna("?")))
