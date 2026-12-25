"""Breadth, seen AFTER the reading, decides nothing: stocks with their sector's move out too; the needed link at the costs found by the crowd session.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore breadth/after.py   -> tables/after.json"""
import sys, json; sys.argv = ["c", "read0"]; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent)); import count as c, read as r, numpy as np, pandas as pd
sec = {x[0].replace(".", "-"): x[2] for x in map(c.cells, c.tables()[0]) if len(x) > 5}; z = pd.read_pickle(c.O / "stocks.pkl"); S = z["close"]; C, V = r.coins(); N = pd.read_csv(c.T / "needed.csv"); R = pd.read_csv(c.T / "counts.csv"); o = {}
for y in r.YS:
    m = r.moves(S[[k for k in z["now"] if k in S]], y); X = m.to_numpy(); s = np.array([sec[k] for k in m]); U = c.out(X); W = U.copy()
    for g in set(s): j = s == g; W[:, j] = c.out(U[:, j]) if j.sum() > 5 else U[:, j]
    o[y] = {"sectors": len(set(s)), "K, common move out": round(c.K(U), 1), "K, common and sector out": round(c.K(W), 1), "swing left, bps": round(1e4 * float(W.std(0).mean()))}
A = {"stocks by year": o, "middle, sector out": float(np.median([v["K, common and sector out"] for v in o.values()])), "100 coins, middle": float(R[R.list == "100 coins"]["K out"].median())}
h = N[N.year.isin([2022, 2025, 2026])]; A["link for Sharpe 1, 500 stocks, hard years, by cost"] = {f"{w}, held {q}": {f"{k} bps": round(float(v), 3) for k, v in h[(h.list == "500 stocks") & (h["common move"] == w) & (h.held == q)].groupby("cost bps")["link for Sharpe 1"].mean().items()} for w in ("in", "out") for q in ("a day", "a week")}
g = N[N.year.isin([2019, 2020, 2021, 2023, 2024])]; A["good years, link for Sharpe 1, a day"] = {f"{l}, {w}": round(float(v), 3) for (l, w), v in g[(g.held == "a day") & (g["cost bps"].eq(3) | g.list.str.contains("coins"))].groupby(["list", "common move"])["link for Sharpe 1"].mean().items()}
(c.T / "after.json").write_text(json.dumps(A, indent=1) + "\n"); print(json.dumps(A, indent=1))
