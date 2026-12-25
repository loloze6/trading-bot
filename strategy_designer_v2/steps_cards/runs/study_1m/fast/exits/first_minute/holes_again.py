"""The hole at 22:00 UTC, asked again on days not yet drawn.   VENV_PYTHON holes_again.py FOLDER_OF_BOOK_PY   -> holes_again.json (raw: /root/holes_again.jsonl)      COSTS ONLY.
holes.py found 12 holes on 40 days at 22 UTC, and all 12 are the 12 days drawn from 2026-06-10 on: that date was seen AFTER, so it is asked again here.
RULES, written before the fetch (2026-12-25, 00:23 Paris): 30 days drawn (seed 23) from 2026-05-01 to 2026-08-31, none of the 40. Same 7 coins, same definition of a hole (middle coin at +20 s over twice -60 s).
DAILY SINCE JUNE if there is a hole on over 9 in 10 of the days from 2026-06-10 on. The days before say when it began. Also +5, +40, +60 and +120 s: only the length of the hole: the first instant where the
middle coin is back under 1.25 times its cost at -60 s. Expected: daily, over by 60 s. Why this can't leak: as holes.py."""
import json, random, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
sys.path.insert(0, sys.argv[1]); import book
HERE = Path(__file__).resolve().parent; OUT = Path("/root/holes_again.jsonl"); COINS = "AAVE ATOM CRV DOGE DOT FIL GRT".split(); AT = (-60, 5, 20, 40, 60, 120)
seen = {json.loads(l)["k"][0] for l in open("/root/holes.jsonl")}; D = sorted(random.Random(23).sample([d for d in (str(x.date()) for x in pd.date_range("2026-05-01", "2026-08-31")) if d not in seen], 30))
had = {tuple(json.loads(l)["k"]) for l in OUT.open()} if OUT.exists() else set(); K = [(d, c, s) for s in AT for d in D for c in COINS if (d, c, s) not in had]
def one(k): x, _ = book.at(k[1], int(pd.Timestamp(k[0]).timestamp() + 22 * 3600 + k[2]) * 1000); return {"k": k, "c": None if x is None or x[250] is None else round(5 + x[250], 2)}
with ThreadPoolExecutor(16) as ex, OUT.open("a") as f:
    for i, o in enumerate(ex.map(one, K)):
        f.write(json.dumps(o) + "\n"); f.flush()
        if i % 200 == 199: print(i + 1, "of", len(K), time.strftime("%T"), flush=True)
T = pd.DataFrame([dict(zip(("day", "coin", "s"), q["k"]), c=q["c"]) for q in map(json.loads, OUT.open())]); P = T.pivot(index=["day", "coin"], columns="s", values="c"); M = P.groupby("day").median(); M["ratio"] = M[20] / M[-60]; a = M[M.index >= "2026-06-10"]; b = M[M.index < "2026-06-10"]
o = {"days from 2026-06-10": len(a), "holes": int((a.ratio > 2).sum()), "days before": len(b), "holes before": int((b.ratio > 2).sum()), "too thin or absent": int(T.c.isna().sum()), "middle coin by second, since 10 June": a[list(AT)].mean().round(1).to_dict(), "all coins, average, since 10 June": P[P.index.get_level_values(0) >= "2026-06-10"].mean().round(1).to_dict(), "by coin at 20 s, middle day": P[P.index.get_level_values(0) >= "2026-06-10"][20].groupby("coin").median().round(1).to_dict(), "by day, ratio at 20 s": M.ratio.round(2).to_dict()}
(HERE / "holes_again.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(o, indent=1))
