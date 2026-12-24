"""Direction 12, table 1: each of the 15 live strategies (v8), each year.   VENV_PYTHON by_strategy.py   -> tables/by_strategy.csv, tables/by_strategy.md, tables/by_year.json
Written before its figures. Nothing is chosen; the bot is not touched. Known: v8 earned nothing from 2025 to 2026-08; three long strategies made 55 % of 2023-24 (WHY_V8_STOPPED_EARNING_RUN.md).
For a strategy, on the coins open that day in equal parts, spot prices, from its common record (data.py):
- before costs a dollar = gain before costs / dollars traded, bps.   dollars = traded a year, in times its money.   costs = dollars x 9.5 bps.   funding.   net = points a year, % of its money.   sharpe of its net days.
- trades (chart_trades: entry and exit prices): how many a year, won of 100, average win and loss before costs, %.
- 2026 is 8 months: points and trades are put on a full year; its error is large (Sharpe +/- 1.2; a full year +/- 1.0).
THE BOOK = the live weights x the strategies (sum of weights 2.1; no sizing by swing), so its points are the live book's at size 1, before netting (the bot sends about 82 % of these trades).
THE FALL IS SPLIT, from 2018-21 to 2022-24 and to 2025-26: net a day = dollars x (before costs a dollar) - costs - funding. Three parts, each changed alone, order averaged: fewer dollars traded; less gain a dollar; costs and funding.
And gain a dollar = (how large the move of a trade is) x (how well it is caught): move = the average |price change| of its trades; caught = gain before costs / sum of |moves|.
EXPECTED: the gain a dollar falls for most strategies, the number of trades little, costs the same in bps so heavier in share; moves smaller by a quarter to a third; caught lower as well. The three rising-market strategies fall most from 2025."""
import json
import numpy as np, pandas as pd, itertools
import data, fast
from data import rd, HERE, STEPS
T = HERE / "tables"; T.mkdir(exist_ok=True); COST = 9.5e-4; PER = {"2016-17": (2016, 2017), "2018-21": (2018, 2021), "2022-24": (2022, 2024), "2025-26": (2025, 2026)}
def trades(k, r): t = pd.read_csv(STEPS / "04_backtest" / r["run"] / "common/backtests" / r["id"] / "chart_trades.csv.gz"); t = t[t.coin.isin([c + "USD" for c in data.cn.common_record_coins()])]; t["day"] = pd.to_datetime(t.entry_time, format="ISO8601", utc=True).dt.tz_localize(None); t["g"] = np.where(t.direction == "LONG", 1, -1) * (t.exit_price / t.entry_price - 1); t["m"] = (t.exit_price / t.entry_price - 1).abs(); return t.drop_duplicates(["coin", "entry_time", "exit_time", "direction"])
def book_days(X, w):
    """net, gross, cost, fund by day for each strategy: mean over the coins open that day"""
    X = X.assign(cost=X.turn * COST); X["net"] = X.gross - X.cost - X.fund; return X.groupby(["key", "day"])[["net", "gross", "cost", "fund", "turn"]].mean()
if __name__ == "__main__":
    w, R = data.rows("v8"); X = data.days("v8"); D = book_days(X, w); out = []; TR = {k: trades(k, r) for k, r in R.items()}
    for k, r in R.items():
        d, t = D.loc[k], TR[k]
        for n, (a, b) in {**{str(y): (y, y) for y in range(2016, 2027)}, **PER}.items():
            z = d[(d.index.year >= a) & (d.index.year <= b)]; q = t[(t.day.dt.year >= a) & (t.day.dt.year <= b)]; f = 365 / max(len(z), 1); win, lo = q.g[q.g > 0], q.g[q.g <= 0]
            out.append({"strategy": data.tag(r), "bar": r["bar"], "weight": round(w[k], 3), "years": n, "days": len(z), "before costs a dollar, bps": round(1e4 * z.gross.sum() / z.turn.sum(), 1) if z.turn.sum() > 0 else None, "dollars a year, x": round(z.turn.sum() * f, 1), "costs, points": round(100 * z.cost.sum() * f, 2), "funding, points": round(100 * z.fund.sum() * f, 2), "net, points a year": round(100 * z.net.sum() * f, 2), "sharpe": fast.sh(z.net) if len(z) else None,
                        "trades a year": round(len(q) * f), "won, of 100": round(100 * float((q.g > 0).mean()), 1) if len(q) else None, "average win %": round(100 * float(win.mean()), 2) if len(win) else None, "average loss %": round(100 * float(lo.mean()), 2) if len(lo) else None, "average move %": round(100 * float(q.m.mean()), 2) if len(q) else None, "caught %": round(100 * float(q.g.sum() / q.m.sum()), 1) if len(q) else None})
    O = pd.DataFrame(out); O.to_csv(T / "by_strategy.csv", index=False); per = O[O.years.isin(PER)]; J = {}
    def piv(c, ys): p = O[O.years.isin(ys)].pivot(index="strategy", columns="years", values=c)[ys]; return p.loc[[data.tag(R[k]) for k in sorted(w, key=lambda k: -w[k])]]
    ys = [str(y) for y in range(2016, 2027)]; md = ["# The 15 live strategies by year (`by_strategy.py`; spot, 25 coins, 9.5 bps a side and funding; 2026 to August, put on a year)\n"]
    for c in ("net, points a year", "sharpe", "before costs a dollar, bps", "dollars a year, x", "trades a year", "won, of 100"):
        p = piv(c, ys); md += [f"\n## {c}\n| strategy | " + " | ".join(ys) + " |\n" + "|---" * 12 + "|"] + [f"| {i} | " + " | ".join("" if v != v else str(v) for v in q) + " |" for i, q in zip(p.index, p.to_numpy())]
    p = per.set_index(["strategy", "years"]); md += ["\n## By period: before costs a dollar (bps) / average move of a trade % / caught % / average win, loss % / Sharpe\n| strategy | " + " | ".join(PER) + " |\n" + "|---" * 5 + "|"]
    for s in piv("sharpe", ys).index: md.append(f"| {s} | " + " | ".join(" / ".join(str(p.loc[(s, n), c]) for c in ("before costs a dollar, bps", "average move %", "caught %")) + f" / {p.loc[(s, n), 'average win %']}, {p.loc[(s, n), 'average loss %']} / {p.loc[(s, n), 'sharpe']}" for n in PER) + " |")
    B = sum(D.loc[k] * v for k, v in w.items()).dropna(); A = pd.concat([t.assign(w=w[k]) for k, t in TR.items()]); rows = {}
    for n, (a, b) in {**{y: (int(y), int(y)) for y in ys}, **PER}.items(): z = B[(B.index.year >= a) & (B.index.year <= b)]; q = A[(A.day.dt.year >= a) & (A.day.dt.year <= b)]; f = 365 / len(z); rows[n] = {"net": 100 * z.net.sum() * f, "sharpe": fast.sh(z.net), "swing a day %": 100 * z.net.std(), "dollars a year": z.turn.sum() * f, "bps a dollar": 1e4 * z.gross.sum() / z.turn.sum(), "costs": 100 * z.cost.sum() * f, "funding": 100 * z.fund.sum() * f, "move %": 100 * float((q.m * q.w).sum() / q.w.sum()), "caught %": 100 * float((q.g * q.w).sum() / (q.m * q.w).sum()), "won": 100 * float(((q.g > 0) * q.w).sum() / q.w.sum()), "strategies above 0": int((O[O.years == n]["net, points a year"] > 0).sum())}
    Y = pd.DataFrame(rows).T; J["book by year"] = {n: {c: round(float(v), 2) for c, v in q.items()} for n, q in rows.items()}; print(Y.round(2).to_string())
    def split(p0, p1, names, fn):
        acc = dict.fromkeys(names, 0.); per_ = list(itertools.permutations(names))
        for o in per_:
            cur = dict(p0)
            for x in o: v = fn(cur); cur[x] = p1[x]; acc[x] += (fn(cur) - v) / len(per_)
        return {k: round(v, 2) for k, v in acc.items()}
    g = lambda q: {"dollars traded": q["dollars a year"], "move of a trade": q["move %"], "how well it is caught": q["bps a dollar"] / q["move %"], "funding": q["funding"]}; fn = lambda c: c["dollars traded"] * (c["move of a trade"] * c["how well it is caught"] - 9.5) / 100 - c["funding"]
    for a, b in (("2018-21", "2022-24"), ("2022-24", "2025-26"), ("2018-21", "2025-26")): J[f"net points a year, {a} to {b}"] = {"from": round(rows[a]["net"], 1), "to": round(rows[b]["net"], 1), **split(g(rows[a]), g(rows[b]), list(g(rows[a])), fn)}; print(a, b, J[f"net points a year, {a} to {b}"])
    c = pd.DataFrame({n: {data.tag(R[k]): 100 * w[k] * (lambda z: z.net.sum() * 365 / len(z))(D.loc[k][(D.loc[k].index.year >= a) & (D.loc[k].index.year <= b)]) for k in w} for n, (a, b) in PER.items()}); c["fall to 2025-26"] = c["2025-26"] - c["2018-21"]; c = c.sort_values("fall to 2025-26"); print(c.round(1).to_string()); J["points a year of the book, by strategy"] = c.round(2).T.to_dict(); md += ["\n## What each brings to the book, points a year (weight x net)\n| strategy | " + " | ".join(c.columns) + " |\n" + "|---" * (len(c.columns) + 1) + "|"] + [f"| {i} | " + " | ".join(str(round(v, 1)) for v in q) + " |" for i, q in zip(c.index, c.to_numpy())]
    (T / "by_strategy.md").write_text("\n".join(md) + "\n"); (T / "by_year.json").write_text(json.dumps(J, indent=1, default=float) + "\n")
