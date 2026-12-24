"""Direction 25 (c): the book if half of its risk had to come from what earned in PAST falling months.   VENV_PYTHON half.py   -> tables/half.json, half.md
Written and committed before any figure. A measure by one fixed rule, not a portfolio.
- The book as it is: the bot's replay (bot_daily.csv.gz). The sleeve: pool.py's book F, both sides together (every side of every idea with t of 2 on the past's falling months), chosen anew each 1 January from the years before. Years 2020 to 2025 (the pool has no usable 2026).
- HALF = each at the same past swing (days before the year), half and half. Beside, two controls: half PLAIN SHORT, half SHORT UNDER THE AVERAGE (pool.py): if they do as well, the ideas add nothing to selling the market.
- Each at ONE size giving a 20 % worst fall over the 6 years (known after: flattering, the same for all): points a month in falling, flat, rising months; a year; Sharpe; by year. Difference with the book as it is: Sharpe and points a year, 5 to 95 of 100, blocks of 30 days drawn together, 2,000 times.
- IT HELPS if the year's gain at a 20 % fall is higher AND that difference's 5 to 95 of 100 is above 0. IT PROTECTS if falling months gain more, by the same test, whatever it costs.
EXPECTED: falling months better, rising ones much worse, a lower gain a year; no better than half plain short."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "pool"), str(HERE.parents[1] / "size")]; import pool as p, mix, months as mo
if __name__ == "__main__":
    M = mo.months(); B = pd.read_csv(p.T / "books_daily.csv.gz", index_col=0, parse_dates=True); bot = mix.rd(mix.F / "bot_daily.csv.gz", stop="2025-12-31").asfreq("D").fillna(0); b = pd.concat([p.scaled(bot, Y) for Y in p.YS]); X = {"the book as it is": b, **{f"half {n}": .5 * b + .5 * B[k].reindex(b.index).fillna(0) for n, k in (("from past falling months", "F both"), ("plain short", "plain short"), ("short under the average", "short under the average"))}, "the sleeve alone": B["F both"].reindex(b.index).fillna(0)}
    R, S = {}, {}; md = ["| At a 20 % worst fall, 2020 to 2025 | Falling month | Flat | Rising | A year | Sharpe | " + " | ".join(map(str, p.YS)) + " |", "|---" * 12 + "|"]
    for n, d in X.items(): k = mix.at20(d); d = S[n] = d * k; g = p.bymonth(d, M); y = {Y: round(100 * float((1 + d[str(Y)]).prod() - 1), 1) for Y in p.YS}; R[n] = {**g, "a year %": round(100 * float((1 + d).prod() ** (365 / len(d)) - 1), 1), "sharpe": round(p.c.sh(d), 2), "by year %": y}; md.append(f"| {n} | " + " | ".join(f"{g[q][0]} +/- {g[q][1]}" for q in p.K) + f" | {R[n]['a year %']} % | {R[n]['sharpe']} | " + " | ".join(f"{v} %" for v in y.values()) + " |")
    A = np.column_stack(list(S.values())); N = len(A); rng = np.random.default_rng(0); fa = (pd.Series(b.index.to_period("M").to_timestamp()).map(M.kind) == "falling").to_numpy(); D = []
    for _ in range(2000): i = (rng.integers(0, N - 30, N // 30 + 1)[:, None] + np.arange(30)).ravel()[:N]; z, f = A[i], fa[i]; D.append(np.concatenate([z.mean(0) / z.std(0) * 365 ** .5, 36500 * z.mean(0), 3041.7 * z[f].mean(0)]))
    D = np.array(D).reshape(2000, 3, -1); md += ["\n| Less the book as it is, 5 to 95 of 100 | Sharpe | Points a year at that size | Points a falling month |", "|---" * 4 + "|"]
    for j, n in enumerate(S):
        if j: q = [[round(float(v), 2) for v in np.percentile(D[:, a, j] - D[:, a, 0], [5, 95])] for a in range(3)]; R[n]["difference, 5 to 95: sharpe, points a year, a falling month"] = q; R[n]["helps"], R[n]["protects"] = bool(R[n]["a year %"] > R["the book as it is"]["a year %"] and q[1][0] > 0), bool(q[2][0] > 0); md.append(f"| {n} | " + " | ".join(f"{a} to {z}" for a, z in q) + f" | helps: {'yes' if R[n]['helps'] else 'no'}; protects: {'yes' if R[n]['protects'] else 'no'}")
    R["link of the sleeve with the book, by day"] = round(float(S["the sleeve alone"].corr(b)), 2); (HERE / "tables/half.md").write_text("\n".join(md) + "\n"); (HERE / "tables/half.json").write_text(json.dumps(R, indent=1, default=float) + "\n"); print("\n".join(md)); print(R["link of the sleeve with the book, by day"])
