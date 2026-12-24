"""The main line of judge.py made a second way: the engine's OWN day return (its cost put back, ours taken), summed by hand; no price move is used, no function of judge.py.
  STUDY_CACHE=/root/study_cache /root/venv/bin/python -W ignore elsewhere/check_judge.py
Why this can't leak: it reads the finished days to 2024-12-31 only and chooses nothing."""
import csv, gzip, json, math, os, sys
from collections import defaultdict
from pathlib import Path
import pandas as pd
os.environ["PRICE_SERIES"] = "spot"; H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent), str(H.parents[1])]
import run as R
import replay_days as rd
q = pd.read_pickle(R.PX); real = {str(k.date()): str(pd.Timestamp(v).date()) for k, v in q["fake"].items()}; before = {str(a.date()): float(b) for a, b in zip(q["rf"].index[1:], q["rf"].iloc[:-1])}
E0 = rd.bt.engine_cost("ZGLD"); S = json.loads((H / "tables/strategies.json").read_text())["run"]; total = sum(v["weight"] for v in S.values()); out = {}
for name, ms in (("the 11", R.M11), ("all 26", R.ALL)):
    net, gross, live = defaultdict(float), defaultdict(float), defaultdict(set)
    for k, v in S.items():
        w = v["weight"] / total
        with gzip.open(R.OUT / f"Z_{R.name(k)}.csv.gz", "rt") as f:
            for x in csv.DictReader(f):
                m = x["coin"][1:-3]
                if m not in ms: continue
                d = real[x["day"][:10]]; r, t, p = (float(x[c] or 0) for c in ("ret", "turn", "prev_pos")); g = r + t * E0 * (1 + r) - p * before.get(d, 0.); live[d].add(m); gross[d] += w * g; net[d] += w * (g - 9e-4 * t)
    def sharpe(z, a="2005", b="2024"):
        y = [z[d] / len(live[d]) for d in sorted(z) if a <= d[:4] <= b]; u = sum(y) / len(y); return round(u / math.sqrt(sum((i - u) ** 2 for i in y) / (len(y) - 1)) * math.sqrt(252), 2)
    out[name] = {"sharpe": sharpe(net), "before costs": sharpe(gross), "by stretch": [sharpe(net, a, b) for a, b in (("2005", "2009"), ("2010", "2014"), ("2015", "2019"), ("2020", "2024"))]}; print(name, out[name], flush=True)
(H / "tables/check.json").write_text(json.dumps(out, indent=1) + "\n")
