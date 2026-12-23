"""Bet 21 of RUN.md: Kraken's own notices on our coins, to 2021-12-31.   /root/venv/bin/python -W ignore events/venue.py   -> events/results/venue.json
Why this can't leak: a notice counts from its created_at; its planned hour, often revised later, is not read; prices are the first at or after each time."""
import json, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import prices as P, study as S
from types import SimpleNamespace as N
L = [x for x in json.loads((HERE.parents[2] / "night_20261218/data_mechanism/kraken_events.json").read_text())["events"] if x["created_at"] < "2022"]
E = [N(kind="network" if x["network"] else "maintenance", coin=c, t=int(pd.Timestamp(x["created_at"]).timestamp() * 1000), src="") for x in L for c in x["coins"] if c not in P.NEVER]
E = [e for e in E if P.opening(e.coin) and P.opening(e.coin) + S.DAY < e.t]
for e in E:
    for d in {(e.t + h * S.H) // S.DAY * S.DAY for h in (-1, 0, 6, 24, 26)}:
        if d < P.LAST: P.fetch_day(P.pair_at(e.coin, e.t), d); P.fetch_day("BTCUSDT", d)
T = pd.DataFrame([S.row(e) for e in E]); T["day"] = T.t // S.DAY; out = {"notices": len(L), "cases with a price": len(T)}
for k, x in T.groupby("kind"):
    out[k] = {c: {"cases": int(x[c].count()), "mean bps": round(1e4 * x[c].mean()), "middle bps": round(1e4 * x[c].median()), "less BTC, bps": round(1e4 * x[c + "*"].mean()), "up, of 100": round(100 * (x[c].dropna() > 0).mean()), "t after 19 bps": S.tstat(x[c] - 2 * S.COST, x.day), "less BTC, t after 19 bps": S.tstat(x[c + "*"] - 2 * S.COST, x.day)} for c in ("-24h", "-1h", "at once", "1m+1h", "1m+4h", "1m+24h", "1m+72h", "61m+24h")}
    print("\n##", k); print(pd.DataFrame(out[k]).T.to_string())
(S.OUT / "venue.json").write_text(json.dumps(out, indent=1) + "\n"); print(out["notices"], out["cases with a price"])
