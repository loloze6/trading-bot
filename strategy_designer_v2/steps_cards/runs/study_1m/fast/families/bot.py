"""Dig 15, beside: why do the 573 ideas not show the split of 2025-26 that the bot's strategies showed (B11, B12)?   VENV_PYTHON families/bot.py   -> families/tables/bot_*.csv
Written after memory.py's tables: a description, no mark. The bot's DAILY strategies that are in the list (families.csv): (1) each family's average strategy, its gain as memory.py counts it (whole gain, trend in, one hour late, net); (2) the bot's own money by family: position held (weights in) x the coin's move 01:00 to 01:00, less costs of the family's netted trades, bps of the account a day;
(3) the SAME gain split as in B11: the part that ten plain things of the average coin explain (calm/hind.py, fitted before 2022) and the rest, each family's choice of days on the average coin, before costs, for the 573 and for the bot's. Why this can't leak: nothing is chosen here; memory.py's timing."""
import sys, json, warnings; warnings.filterwarnings("ignore"); sys.argv = ["x", "later"]
import numpy as np, pandas as pd, memory as Me
from memory import HERE, FA, T, sh, fast, L
import hind as Hh; pd.set_option("display.width", 260); pd.set_option("display.max_columns", 30)
I = pd.read_csv(HERE / "families.csv").set_index("idea"); names = json.loads((FA / "bot_held_by_window.json").read_text())["names"]; short = {s: n.split("_run__")[-1] for s, n in names.items()}; G = Me.gains()["2018-09-01":"2026-08-30"]; held = [k for k in set(short.values()) if k in G]; P = {"2018-21": ("2018-09", "2021"), "2022-24": ("2022", "2024"), "2025": ("2025", "2025"), "2026": ("2026", "2026-08-30"), "2025-26": ("2025", "2026-08-30")}; N = sorted(I.family.unique()); R = []
for lab, ks in (("573 ideas", list(I.index)), ("those that reach 2026", [k for k in G if G[k]["2026-08"].notna().any()]), ("the bot's daily strategies", held)):
    for f in N: k = [x for x in ks if x in G and I.family[x] == f]; b = G[k].mean(axis=1) if k else None; R.append({"book": lab, "family": f, "number": len(k), **({p: round(sh(b[a:c].dropna()), 2) for p, (a, c) in P.items()} if k else {})})
A = pd.DataFrame(R); A.to_csv(T / "bot_average.csv", index=False); print(A.to_string())
X = pd.concat([pd.read_csv(FA / f"bot_by_strategy_{k}.csv.gz", parse_dates=["day"]) for k in ("to_2021", "from_2022")]); n = X.groupby("day").coin.nunique(); X["family"] = X.strategy.map(short).map(I.family).fillna("hourly, 4-hour or not in the list"); h = pd.concat([fast.panel("1h")["close"], fast.panel("1h", observe=True)["close"]["2022":]]); h = h[~h.index.duplicated()]; a = h[h.index.hour == 0].pipe(lambda z: z.set_axis(z.index.normalize())); m = (a.shift(-1) / a - 1).clip(-.9, 3); K = L.cost(); O = []
for f, x in X.groupby("family"):
    p = x.pivot_table(index="day", columns="coin", values="held", aggfunc="sum").reindex(n.index).fillna(0); p = p[[c for c in p if c in m]]; c = pd.DataFrame({q: [K.loc[q, y] if y >= 2022 and q in K.index else 9.5 for y in p.index.year] for q in p}, p.index); g = 1e4 * (p * m.reindex(p.index)[p.columns].fillna(0) - p.diff().abs().fillna(0) * c * 1e-4 - p.clip(lower=0) * .000237).sum(axis=1) / n; O.append({"family": f, "strategies": x.strategy.nunique(), **{q: f"{g[u:v].mean():+.2f} ({Hh.tw(g[u:v].dropna()):+.1f})" for q, (u, v) in P.items()}})
B = pd.DataFrame(O); B.to_csv(T / "bot_money.csv", index=False); print("\nthe bot's money, bps of the account a day (errors), net, an hour late\n", B.to_string())
_, Q, M = Hh.market(); S = pd.read_pickle(Hh.CA); O = []
for lab, ks in (("573 ideas", [k for k in I.index if k in S]), ("the bot's", [k for k in held if k in S])):
    for f in N:
        q = [Hh.split(S[k], Q) + (S[k],) for k in ks if I.family[k] == f and (S[k][:"2021"].reindex(Q[:"2021"].index).dropna() != 0).sum() >= 100]
        if len(q) < 2: continue
        r = {"book": lab, "family": f, "number": len(q)}
        for w, j in (("trend part", 0), ("rest", 1)): e = pd.concat([z[j] / (z[2][:"2021"] * M.reindex(z[2][:"2021"].index)).std() for z in q], axis=1).mean(axis=1); r |= {f"{w} {p}": (lambda x: f"{sh(x):.2f} ({Hh.tw(x):+.1f})")(Hh.tim(e, M, a, b)) for p, (a, b) in P.items() if p in ("2018-21", "2022-24", "2025-26")}
        O.append(r)
C = pd.DataFrame(O); C.to_csv(T / "bot_parts.csv", index=False); print("\nchoice of days, yearly Sharpe before costs (errors)\n", C.to_string())
