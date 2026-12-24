"""Finding 63, made again from my own rebuilt book (cost_mark.py's): the replay on its 25 research coins against the 19 of them the live bot trades. Same 76 strategies and weights, each coin's and year's own cost, 82 % of the trades, equal shares of the coins kept, each book at its 20 % worst fall. At the last trade and at Kraken's mark.
  CACHE=DIR VENV_PYTHON -W ignore live_19.py    -> live_19.json
HOLDS if my figures are within 2 points a year of theirs at the last trade and the mark keeps the 19 below the 25. The difference is told from 0 at 2 errors: blocks of 30 days, both books drawn on the same days, each at its size of the whole stretch; and the 19 set among 5,000 draws of any 19 of the 25.
Why this can't leak: finished positions and past prices to 2026-08-31, read before for this figure; the live list is today's, used to describe and not to choose; the size is hindsight."""
import json; from pathlib import Path
import numpy as np, pandas as pd
src = Path(__file__).with_name("cost_mark.py").read_text(); a, b = src.split('if __name__ == "__main__":\n'); exec(a); exec("\n".join(l[4:] for l in b.split("    def day(")[0].splitlines()))   # my own book: X (day, coin, gain, turn, held, funding, mark's fix), K (costs)
import subprocess
LIVE = {(c["symbol"] if isinstance(c, dict) else c).replace("USD", "") for c in json.loads(subprocess.check_output(["git", "show", "FETCH_HEAD:trading-bot/portfolios/v8_24coins/portfolio.json"]))["coins"]}
key = lambda c: c.replace("USD", "").replace("1000", ""); ALL = sorted(X.coin.unique()); N19 = [c for c in ALL if key(c) in LIVE]; OUT = [c for c in ALL if c not in N19]; g = np.random.default_rng(0); sh = lambda d: float(d.mean() / d.std() * 365 ** .5); O = {"the 6 out": OUT, "live coins": len(LIVE)}; X["c"] = K["own cost, 250 USD"] * 1e-4 * .82
def mat(mark): z = X.assign(net=X.g - X.turn * X.c - X.prev_pos * X.f + (X.fix if mark else 0)); return z.pivot(index="day", columns="coin", values="net").reindex(days)
def bk(M, C): return M[C].mean(axis=1).fillna(0)     # equal shares of the coins present that day
yr = lambda d, s: round(100 * (float((1 + d * s).prod()) ** (365 / len(d)) - 1), 1)
for nm, mark in (("last trade", False), ("mark", True)):
    M = mat(mark); B = {n: bk(M, C) for n, C in (("25", ALL), ("19", N19), ("the 6", OUT), ("25 less ZEC", [c for c in ALL if key(c) != "ZEC"]))}; S = {n: size(d) for n, d in B.items()}; r = {}
    for n, d in B.items():
        C = {"25": ALL, "19": N19, "the 6": OUT}.get(n, [c for c in ALL if key(c) != "ZEC"]); t = (X[X.coin.isin(C)].pivot(index="day", columns="coin", values="turn").reindex(days).mean(axis=1).fillna(0) * .82 * S[n]); p = lambda s: {"net bps a dollar": round(1e4 * float((d[s] * S[n]).sum() / t[s].sum()), 1), "accounts a day": round(float(t[s].mean()), 2), "% a day": round(100 * float(d[s].mean() * S[n]), 3)}
        r[n] = {"size": S[n], "a year": yr(d, S[n]), "sharpe": round(sh(d), 2), "from 2025: a year, sharpe": [yr(d["2025":], S[n]), round(sh(d["2025":]), 2)], "by year": {int(y): yr(v, S[n]) for y, v in d.groupby(d.index.year)}, "sharpe by year": {int(y): round(sh(v), 2) for y, v in d.groupby(d.index.year)}, "two factors, whole": p(slice(None)), "from 2025": p(slice("2025", None))}
    for w, s in (("whole", slice(None)), ("2022-24", slice(None, "2024")), ("from 2025", slice("2025", None))):
        u = np.c_[B["19"][s] * S["19"], B["25"][s] * S["25"]]; k = len(u) // 30; v = u[:k * 30].reshape(k, 30, 2); D, Q = [], []
        for _ in range(4000): z = v[g.integers(0, k, k)].reshape(-1, 2); D.append(z[:, 0].mean() - z[:, 1].mean()); q = z.mean(0) / z.std(0) * 365 ** .5; Q.append(q[0] - q[1])
        r[f"19 less 25, {w}"] = {"% a day, error": [round(100 * float(u[:, 0].mean() - u[:, 1].mean()), 3), round(100 * float(np.std(D)), 3)], "sharpe, error": [round(sh(B["19"][s]) - sh(B["25"][s]), 2), round(float(np.std(Q)), 2)]}
    A = M[ALL].to_numpy(); late = np.asarray(days >= "2025"); R = []
    for _ in range(5000): d = np.nan_to_num(np.nanmean(A[:, g.choice(len(ALL), len(N19), replace=False)], axis=1)); R.append([d.mean() / d.std() * 365 ** .5, d[late].mean() / d[late].std() * 365 ** .5])
    R = np.array(R); r["any 19 of the 25: sharpe, middle; draws at or under the live 19, of 100 (whole, from 2025)"] = [[round(float(np.median(R[:, i])), 2), round(100 * float((R[:, i] <= sh(B["19"][s])).mean()))] for i, s in ((0, slice(None)), (1, slice("2025", None)))]; O[nm] = r
print(json.dumps(O, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
