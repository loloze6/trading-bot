"""Breadth: the checker's points that could move the answer (message of 21:53 UTC, read after my count was pushed). Seen after, decides nothing unless the 5 times changes side.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore breadth/attack.py   -> tables/attack.json
(3) each move over its own swing of the 60 days before, capped at 3; and without the 5 % of days of largest common move; (5) moves of 5 days; (7) one share class a company; (6) stock moves over 30 % listed; error: one month left out in turn (jackknife). By year 2021 to 2026, when the coin lists are full; the years put together by the average of 1/K."""
import sys, json; sys.argv = ["c", "read0"]; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent)); import count as c, read as r, numpy as np, pandas as pd
C, V = r.coins(); L = r.live(); z = pd.read_pickle(c.O / "stocks.pkl"); S = z["close"]; TW = {"GOOG", "FOX", "NWS"}; Y = range(2021, 2027); o = {}
def lists(y): top = V[(V.index < f"{y}-01-01") & (V.index >= f"{y - 1}-12-02")].mean().nlargest(100).index; return {"24 coins": C[[k for k in L if k in C]], "100 coins": C[top], "500 stocks": S[[k for k in z["now"] if k in S and k not in TW]]}
def form(P, y, how):
    keep = r.moves(P, y).columns; m = P[keep].pct_change(fill_method=None).fillna(0).clip(-.5, 1.)
    if how == "over its own swing, capped at 3": m = (m / m.rolling(60, min_periods=30).std().shift(1)).clip(-3, 3)
    if how == "5 days": q = P[keep].ffill(); q = q[q.index.year == y].iloc[::5]; return q.pct_change(fill_method=None).iloc[1:].fillna(0).clip(-.5, 1.).to_numpy()     # capped as the daily moves: LUNA's name was given to a new coin in May 2022, a move of 177,000 times
    m = m[m.index.year == y].fillna(0)
    if how == "without the 5 % worst days": a = m.mean(axis=1).abs(); m = m[a <= a.quantile(.95)]
    return m.to_numpy()
for how in ("as counted", "over its own swing, capped at 3", "without the 5 % worst days", "5 days"):
    W = {}
    for y in Y:
        for n, P in lists(y).items(): X = form(P, y, how); X = X[:, X.std(0) > 0]; W[(n, y, "in")] = 1 / c.K(X, 60); W[(n, y, "out")] = 1 / c.K(c.out(X), 60)
    k = {(n, w): 1 / np.mean([W[(n, y, w)] for y in Y]) for n in ("24 coins", "100 coins", "500 stocks") for w in ("in", "out")}; o[how] = {f"{n}, {w}": round(v, 1) for (n, w), v in k.items()} | {f"stocks over {n}, {w}": round(k[("500 stocks", w)] / k[(n, w)], 1) for n in ("24 coins", "100 coins") for w in ("in", "out")}; print(how, o[how], flush=True)
J = {}
for n in ("24 coins", "100 coins", "500 stocks"):
    E = {"in": [], "out": []}
    for y in Y:
        P = lists(y)[n]; m = r.moves(P, y); mo = m.index.month
        for q in sorted(set(mo)): X = m[mo != q].to_numpy(); E["in"].append((y, 1 / c.K(X, 12))); E["out"].append((y, 1 / c.K(c.out(X), 12)))
    for w, v in E.items(): d = pd.DataFrame(v, columns=["y", "v"]); g = d.groupby("y").v; var = (g.var(ddof=0) * (g.size() - 1)).sum() / len(Y) ** 2; mid = d.v.mean(); J[f"{n}, {w}"] = [round(1 / mid, 1), round(float(var ** .5 / mid / mid), 1)]
o["error by months left out: K, error"] = J; o["stocks over coins, error"] = {f"{n}, {w}": [round(J[f"500 stocks, {w}"][0] / J[f"{n}, {w}"][0], 1), round(J[f"500 stocks, {w}"][0] / J[f"{n}, {w}"][0] * ((J[f"500 stocks, {w}"][1] / J[f"500 stocks, {w}"][0]) ** 2 + (J[f"{n}, {w}"][1] / J[f"{n}, {w}"][0]) ** 2) ** .5, 1)] for n in ("24 coins", "100 coins") for w in ("in", "out")}
b = S[[k for k in z["now"] if k in S]].pct_change(fill_method=None)["2018":].stack(); b = b[b.abs() > .3]; o["stock moves over 30 %"] = {"count": len(b), "over +80 % or under -45 % (a split left in would be here)": [f"{k} {d.date()} {v:+.0%}" for (d, k), v in b.items() if v > .8 or v < -.45]}
(c.T / "attack.json").write_text(json.dumps(o, indent=1) + "\n"); pd.DataFrame([{"year": y, "list": n, "names": " ".join(r.moves(P, y).columns)} for y in r.YS for n, P in lists(y).items()]).to_csv(c.T / "names_by_year.csv.gz", index=False); print(json.dumps({k: v for k, v in o.items() if k not in ("as counted",)}, indent=1))
