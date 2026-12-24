"""C2 of RUN.md: from which day of the month can a season be told, and what is left then?   VENV_PYTHON -W ignore later/double/early.py   -> later/double/tables/early.json
Why this can't leak: the month's coins are chosen the evening before it; each sign ends at the close of day D and what is left is counted from that close. Nothing after 2026-08-31 is on disk."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "held")]; import held as h
PC, PV, SC, SV, F = h.tables(); D1 = pd.Timedelta("1D"); B = "BTCUSDT"; DD = (3, 5, 7, 10, 15); SG = ("BTC so far", "coins so far", "coins less BTC so far", "up 20 % already"); M = pd.read_csv(H / "tables/months.csv", index_col=0, parse_dates=True); R, side = [], []
for m in M.index:
    C, V = (SC, SV) if m.year <= 2021 else (PC, PV); d = m - D1; v = V[d - 89 * D1:d].sum().sort_values(ascending=False); L = [p for p in v.index if pd.notna(C.at[d - 89 * D1, p]) and pd.notna(C.at[d, p]) and p != B][:59]; X = C.loc[d:m + pd.offsets.MonthEnd(0), L + [B]].ffill(); r = X[L].pct_change(fill_method=None).iloc[1:]; big = (r >= .1).mean(axis=1) >= .25; q = {"m": m, "season": M.soar[m] >= .1, "btc": M.btc[m], "large days": int(big.sum())}
    for k in DD:
        t = m + (k - 1) * D1; g = X.loc[t] / X.loc[d] - 1; z = X.iloc[-1] / X.loc[t] - 1; a = [float(g[B]), float(g[L].mean()), float(g[L].mean() - g[B]), float((g[L] >= .2).mean())]; q |= {(s, k): x for s, x in zip(SG, a)} | {("left", k): float(z[L].mean()), ("left BTC", k): float(z[B]), ("large left", k): int(big[t + D1:].sum())}
    R.append(q); side.append({"m": m, "season": q["season"], "btc": q["btc"], "BTC 30 d before": M["BTC 30 d"][m], "coins 30 d before": M["average coin 30 d"][m], "BTC by day 5": q["BTC so far", 5], "coins by day 5": q["coins so far", 5], "BTC by day 10": q["BTC so far", 10], "coins by day 10": q["coins so far", 10], "BTC, month": q["btc"], "coins, month": M.avg[m], "first large day": int(np.flatnonzero(big)[0] + 1) if big.any() else np.nan})
R = pd.DataFrame(R).set_index("m"); assert len(R) == 96; old = R.index.year <= 2021; parts = {"2018-21": old, "2022-26": ~old}; S = R.season.astype(bool).to_numpy(); up = (R.btc > .05).to_numpy(); out = {}
def show(n, t): t = pd.DataFrame(t); print("\n" + n + "\n", t.to_string()); out[n] = json.loads(t.to_json(orient="index"))
def auc(x, y): k = pd.Series(x).rank().to_numpy(); a = y.sum(); return 100 * (k[y].sum() - a * (a + 1) / 2) / (a * (len(y) - a))
show("Told apart: chance that a season ranks above another month (all months | months when BTC rose over 5 %)", {f"{s}, day {k}": {n: f"{auc(R[s, k][p].to_numpy(), S[p]):.0f} | {auc(R[s, k][p & up].to_numpy(), S[p & up]):.0f}" for n, p in parts.items()} for s in SG for k in DD})
def left(x, y): c = pd.Series(x).rank(pct=True).to_numpy() > 2 / 3; a, b = y[c], y[~c]; return a.mean(), b.mean(), a.mean() - b.mean(), (a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)) ** .5, c
T, real = {}, []
for s in SG:
    for k in DD:
        o = {}; z = []
        for n, p in parts.items(): a, b, df, e, c = left(R[s, k][p].to_numpy(), R["left", k][p].to_numpy()); z.append(df / e); o |= {f"{n}: coins left %, high third; others; difference (error)": f"{100 * a:.1f}; {100 * b:.1f}; {100 * df:+.1f} ({100 * e:.1f})", f"{n}: large days left": f"{R['large left', k][p][c].mean():.1f}; {R['large left', k][p][~c].mean():.1f}"}
        T[f"{s}, day {k}"] = o; real.append(min(z))
show("What is left to the month's end", T); g = np.random.default_rng(0); best = []
for _ in range(1000):
    i = {n: g.permutation(np.flatnonzero(p)) for n, p in parts.items()}; b = -9
    for s in SG:
        for k in DD: b = max(b, min((lambda w: w[2] / w[3])(left(R[s, k][p].to_numpy(), R["left", k].to_numpy()[i[n]])) for n, p in parts.items()))
    best.append(b)
print("best cell, errors in its weaker part:", round(max(real), 2), "| by shuffling, middle and 95 of 100:", np.round(np.quantile(best, [.5, .95]), 2)); out["best cell and luck"] = [round(max(real), 2), *np.round(np.quantile(best, [.5, .95]), 2).tolist()]
show("Seasons themselves: what is left after day D", {f"{n}, day {k}": {"seasons": int((S & p).sum()), "coins made so far %": round(100 * R["coins so far", k][S & p].mean(), 1), "left %": round(100 * R["left", k][S & p].mean(), 1), "large days left, of all": f"{R['large left', k][S & p].mean():.1f} of {R['large days'][S & p].mean():.1f}"} for n, p in parts.items() for k in DD})
Z = pd.DataFrame(side).set_index("m"); Z = Z[Z.btc > .05]; c = list(Z.columns[2:]); show("BTC rose over 5 %: with a season and without; % (error)", {f"{n}, {'season' if w else 'none'}": {"months": len(x)} | {k: (f"{x[k].median():.0f}, none in {int(x[k].isna().sum())}" if k == "first large day" else f"{100 * x[k].mean():.1f} ({100 * x[k].std() / len(x) ** .5:.1f})") for k in c} for n, a in (("2018-21", True), ("2022-26", False)) for w in (True, False) for x in [Z[((Z.index.year <= 2021) == a) & (Z.season == w)]]})
(H / "tables/early.json").write_text(json.dumps(out, indent=1) + "\n")
