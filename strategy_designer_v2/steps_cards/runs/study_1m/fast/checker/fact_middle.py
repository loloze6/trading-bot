"""F1 of the facts register, rebuilt: the middle coin loses to bitcoin every year, 2022 to 2026-08, dead ones in.   CACHE=DIR VENV_PYTHON fact_middle.py   -> fact_middle.json   (needs moving_lists.py, facts_fetch.py daily)
Each 1 January the 60 most traded dollar perpetuals of Binance over the 90 days before, listed 90 days, traded the day before (bitcoin aside); price from the last close of the year before to the year's last, or the coin's own last if it stopped.
Asked before the result: lists of 30 and 100; the average beside the middle; each QUARTER of 2022 to 2024 with its own list, not only the calendar years; what a coin that swings that much gives in the middle
if its average did as well as bitcoin (a coin's middle is lower than its average because it swings: exp(-swing^2 / 2), swing against bitcoin); without the coins that stopped. HOLDS if behind in the 5 years on the 3 lists.
Why this can't leak: a list uses the 90 days before; the rest describes finished years, to 2026-08-31."""
import json, os, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
from moving_lists import FINAL, NOT, base
C = Path(os.environ["CACHE"]); OUT = {"PAXG", "XAUT", "EUR", "GBP", "USTC"} | set(json.loads(Path(__file__).with_name("not_coins.json").read_text())) | FINAL | NOT      # not_coins.json: stocks, funds, metals, oil (the names of failed_rise/look.py)
A = {f.stem: x for f in (C / "perp1d").glob("*USDT.pkl") for x in [pd.read_pickle(f)] if len(x) and (x.dollars > 0).any()}; A = {p: x[:x.index[x.dollars > 0][-1]] for p, x in A.items() if base(p) not in OUT}
Q4 = {f.stem[:-8]: x for f in (C / "fd").glob("*_2025-10.pkl") for x in [pd.read_pickle(f)] if x is not None and base(f.stem[:-8]) not in OUT}; Y = {f.stem[:-8]: x for f in (C / "fd").glob("*_2025-01.pkl") for x in [pd.read_pickle(f)] if x is not None}
def ranked(X, s, n):
    y = s - pd.Timedelta("1D"); r = {p: float(x.dollars[s - pd.Timedelta("90D"):y].sum()) for p, x in X.items() if p != "BTCUSDT" and x.index[0] <= s - pd.Timedelta("90D") and x.index[-1] >= y}; return sorted(r, key=r.get, reverse=True)[:n]
def closes(p): c = pd.concat([x[p].close for x in (A, Q4, Y) if p in x]); return c[~c.index.duplicated()].sort_index()
def gain(p, s, e):
    w = closes(p)[s - pd.Timedelta("1D"):e]; r = (np.log(w / w.shift(1)) - np.log(BTC / BTC.shift(1)).reindex(w.index)).dropna(); return float(w.iloc[-1] / w.iloc[0] - 1), w.index[-1] < e, float(r.std() * len(r) ** .5) if len(r) > 20 else np.nan
def row(X, s, e, n):
    L = ranked(X, s, n); g = [gain(p, s, e) for p in L]; b = gain("BTCUSDT", s, e)[0]; v = np.array([x[0] for x in g]); sw = np.array([x[2] for x in g]); st = np.array([x[1] for x in g]); lone = float(np.nanmedian(np.exp(-(sw ** 2) / 2))); return L, {"BTC": round(100 * b), "middle": round(100 * float(np.median(v))), "average": round(100 * float(v.mean())), "ahead of BTC, of 100": round(100 * float((v > b).mean())), "doubled": int((v > 1).sum()), "stopped": [p[:-4] for p, k in zip(L, st) if k], "middle without the stopped": round(100 * float(np.median(v[~st]))), "middle if the average had done as BTC and coins swung as they did": round(100 * ((1 + b) * lone - 1))}
BTC = closes("BTCUSDT")
if __name__ == "__main__":
    out = {}
    for y in range(2022, 2027):
        s = pd.Timestamp(f"{y}-01-01"); e = pd.Timestamp("2026-08-31" if y == 2026 else f"{y}-12-31"); X = Q4 if y == 2026 else A
        for n in (30, 60, 100): L, r = row(X, s, e, n); out[f"{y}, {n} coins"] = r; print(y, n, r, flush=True)
        if y in (2025, 2026): print(" ".join(p[:-4] for p in ranked(X, s, 60)))
    q = []
    for s in pd.date_range("2022-01-01", "2024-10-01", freq="QS"): _, r = row(A, s, s + pd.DateOffset(months=3) - pd.Timedelta("1D"), 60); q.append({"quarter": str(s.date()), **{k: r[k] for k in ("BTC", "middle", "average", "ahead of BTC, of 100")}})
    out["quarters 2022 to 2024, own list each, 60 coins"] = q; out["quarters the middle coin is behind, the average is behind, of 12"] = [sum(x["middle"] < x["BTC"] for x in q), sum(x["average"] < x["BTC"] for x in q)]; print(pd.DataFrame(q).to_string(), list(out.values())[-1]); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
