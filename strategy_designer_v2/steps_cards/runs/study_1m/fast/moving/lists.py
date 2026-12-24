"""Which 25 coins, quarter by quarter, 2022 to 2024.   /root/venv/bin/python -W ignore moving/lists.py   -> moving/tables/lists.json
(a) the 25 dollar perpetuals of Binance with the largest traded value over the quarter BEFORE, listed for at least 90 days when the quarter starts, dead ones in; alive = money was traded in it the day
    before the quarter (the archive goes on with empty bars after a coin's end: found by the checker); no dollar, index, wrapped or leveraged token; the 4 final coins left out.
(b) the same, only coins whose Kraken Futures contract was open on the quarter's first day (openingDate of its public list; from 2022-Q2). Contracts Kraken removed since are missing: an upper figure.
Why this can't leak: a quarter's list uses the values of the quarter before and first days; no price is used. top12: the 12 most traded of the same ranking (they pay the lower cost)."""
import json, sys, urllib.request
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "positions")); import universe as U
def coin(p): return p[:-4].removeprefix("1000000").removeprefix("1000").replace("1MBABYDOGE", "BABYDOGE")
def make():
    x = U.load(); v = x["value"]; first = v.apply(pd.Series.first_valid_index); Q = pd.date_range("2022-01-01", "2024-10-01", freq="QS"); A = {}
    for q in Q: s = v[q - pd.DateOffset(months=3):q - pd.Timedelta("1h")].sum(); s = s[(first[s.index] <= q - pd.Timedelta("90D")) & (v[q - pd.Timedelta("1D"):q - pd.Timedelta("1h")].sum()[s.index] > 0)].sort_values(ascending=False); A[q] = s
    I = json.load(urllib.request.urlopen(urllib.request.Request("https://futures.kraken.com/derivatives/api/v3/instruments", headers={"User-Agent": "research-client"}), timeout=60))["instruments"]
    K = {("BTC" if i["base"] in ("XBT", "BTC") else i["base"]): i["openingDate"][:10] for i in I if i["symbol"].startswith("PF_") and i["symbol"].endswith("USD")}
    return {"top12": {str(q.date()): list(s.index[:12]) for q, s in A.items()}, "a": {str(q.date()): list(s.index[:25]) for q, s in A.items()}, "b": {str(q.date()): [p for p in s.index if K.get(coin(p), "9") <= str(q.date())][:25] for q, s in A.items() if q >= pd.Timestamp("2022-04-01")}}
if __name__ == "__main__":
    L = make(); (HERE / "tables/lists.json").write_text(json.dumps(L, indent=1) + "\n"); from fast_coins import COINS; ours = set(COINS)
    for k, d in L.items():
        if k == "top12": continue
        n = {c for l in d.values() for c in l}; print(k, "coins in all", len(n), "| coin-quarters", sum(map(len, d.values())), "| ours, of each 25:", {q: sum(coin(p) in ours for p in l) for q, l in d.items()}, "| least", min(map(len, d.values())))
