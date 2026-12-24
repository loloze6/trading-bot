"""The hole of 24 December 2026, 22:00 UTC (23:00 Paris): from the hour to about 35 s after, the resting orders left the book on nearly every coin (cost of 250 USD at 20 s: 23 bps in the middle coin against 8
a minute before, over 1,000 for GRT). Is it a daily appointment, or an accident? COSTS ONLY, from Kraken's public order history rebuilt by direction 18's book.py (branch study-1m-20261223, spread/).
  VENV_PYTHON holes.py FOLDER_OF_BOOK_PY   -> holes.json (raw rows outside git: /root/holes.jsonl)
RULES, written before any past day was fetched (2026-12-25, 00:20 Paris):
- 40 days drawn (seed 22) from 2025-09-01 to 2026-08-31, nothing after, but the evening itself as a check of the method. Hours: 22 UTC, 21 UTC (the same New York hour, 17:00, in summer time), one other hour drawn a day.
- 7 coins: AAVE ATOM CRV DOGE DOT FIL GRT. Two instants: 60 s before the hour, 20 s after.
- A HOLE = in the middle coin of the 7, the cost of 250 USD (5 bps fee in) at +20 s is over twice the one at -60 s. The evening itself must come out as a hole, or the method cannot see them and nothing is said.
- DAILY if there is a hole on over half the days at that hour; RARE if on 2 of 40 or fewer; between: sometimes. The other hours give the usual rate. The average cost at +20 s, holes included, by hour, is shown beside.
- Expected: rare; if there is an appointment, 17:00 in New York.
Why this can't leak: costs of past books; the middle price is not kept, no return is computed."""
import json, random, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, sys.argv[1]); import book
HERE = Path(__file__).resolve().parent; OUT = Path("/root/holes.jsonl"); COINS = "AAVE ATOM CRV DOGE DOT FIL GRT".split(); EVE = "2026-12-24"
def main():
    r = random.Random(22); D = sorted(r.sample([str(d.date()) for d in pd.date_range("2025-09-01", "2026-08-31")], 40)); J = [(EVE, 22, "evening"), (EVE, 21, "evening, the hour before")] + [x for d in D for x in ((d, 22, "22"), (d, 21, "21"), (d, r.choice([h for h in range(24) if h not in (21, 22)]), "other"))]
    had = {tuple(json.loads(l)["k"]) for l in OUT.open()} if OUT.exists() else set(); K = [(d, h, n, c, s) for d, h, n in J for c in COINS for s in (-60, 20) if (d, h, n, c, s) not in had]
    def one(k): x, _ = book.at(k[3], int(pd.Timestamp(k[0]).timestamp() + k[1] * 3600 + k[4]) * 1000); return {"k": k, "c": None if x is None or x[250] is None else round(5 + x[250], 2)}
    with ThreadPoolExecutor(16) as ex, OUT.open("a") as f:
        for i, o in enumerate(ex.map(one, K)):
            f.write(json.dumps(o) + "\n"); f.flush()
            if i % 200 == 199: print(i + 1, "of", len(K), time.strftime("%T"), flush=True)
    T = pd.DataFrame([dict(zip(("day", "hour", "kind", "coin", "s"), q["k"]), c=q["c"]) for q in map(json.loads, OUT.open())]); P = T.pivot(index=["kind", "day", "hour", "coin"], columns="s", values="c"); G = P.groupby(level=["kind", "day", "hour"]); M = G.median(); M["hole"] = M[20] > 2 * M[-60]; o = {"rows": len(T), "books too thin or absent": int(T.c.isna().sum())}
    for k, m in M.groupby(level="kind"): p = P.loc[k]; o[k] = {"days": len(m), "holes": int(m.hole.sum()), "which": [f"{d} {h}h" for d, h in m[m.hole].index.droplevel("kind") if True], "middle coin, 60 s before": round(float(m[-60].mean()), 2), "20 s after": round(float(m[20].mean()), 2), "all coins, average, 60 s before": round(float(p[-60].mean()), 2), "average, 20 s after": round(float(p[20].mean()), 2), "worst ratio": round(float((m[20] / m[-60]).max()), 2)}
    (HERE / "holes.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(o, indent=1))
main()
