"""Third look (RUN.md): falls of all later coins at once, seen beforehand?; more coins for the same money?; large winners; the bot by sign.   VENV_PYTHON -W ignore later/third.py   -> later/tables/third.json
Why this can't leak: each month's four things end the evening before it; a quarter's signs before the quarter; the rest describes."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]; import time_coins_lib as L
D1 = pd.Timedelta("1D"); C, V, F = L.P["close"], L.P["value"], L.F; R = pd.read_csv(HERE / "tables/rows.csv.gz", parse_dates=["q"]); out = {}; pr = lambda n, t: (print("\n" + n + "\n", pd.DataFrame(t).to_string()), out.__setitem__(n, json.loads(pd.DataFrame(t).to_json(orient="index"))))
m200 = C.rolling(200, min_periods=200).mean(); M = []
for m in pd.date_range("2022-01-01", "2026-08-01", freq="MS"):
    q = m - pd.DateOffset(months=(m.month - 1) % 3); A = [p for p in R[R.q == q].coin if p != "BTCUSDT" and pd.notna(C.at[m - D1, p])]; e = m + pd.offsets.MonthEnd(0); z = C.loc[m:e, A].ffill().iloc[-1] / C.loc[m - D1, A] - 1; b = C.BTCUSDT; k = C.loc[m - D1, A] / C.loc[m - 91 * D1, A] - 1; g90 = b[m - D1] / b[m - 91 * D1] - 1; on = m200.loc[m - D1, A].notna()
    M.append({"m": m, "less BTC": z.fillna(-1).mean() - (b[e] / b[m - D1] - 1), "funding 30 d": F.reindex(columns=A)[m - 30 * D1:m - D1].sum().mean(), "gain less BTC 90 d": k.mean() - g90, "above 200-day average": (C.loc[m - D1, A] > m200.loc[m - D1, A])[on].mean(), "BTC 90 d": g90})
M = pd.DataFrame(M).set_index("m"); T = {}
for s in M.columns[1:]:
    x = M[[s, "less BTC"]].dropna(); c = x.rank().corr().iloc[0, 1]; g = pd.qcut(x[s], 3, labels=["low", "middle", "high"]); y = 100 * x["less BTC"].groupby(g).mean(); T[s] = {"link": round(c, 2), "t": round(c * ((len(x) - 2) / (1 - c * c)) ** .5, 1), **{f"{k} third, % a month": round(v, 1) for k, v in y.items()}, **{str(n): round(v.rank().corr().iloc[0, 1], 2) for n, v in x.groupby(x.index.year)}}
pr("Average coin less BTC the next month (56 months)", pd.DataFrame(T).T); print("mean % a month", (100 * M["less BTC"].groupby(M.index.year).mean()).round(1).to_dict(), "months above 0:", (M["less BTC"] > 0).groupby(M.index.year).sum().to_dict())
no = {"BTCDOM", "DEFI", "BLUEBIRD", "FOOTBALL", "USDC"}; LAT = "ADA ATOM ALGO TRX DOT AVAX NEAR SUI CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE 1000PEPE".split(); W = {}
for a in ("2022-01", "2023-01", "2024-01", "2025-01", "2026-01", "2026-08"):
    v = V.loc[a, [p for p in V if p[:-4] not in no]].mean().dropna().sort_values(ascending=False); al = v.sum(); W[a] = {"perpetuals traded": len(v), "money a day, $bn": round(al / 1e9, 1), "BTC and ETH, %": round(100 * v[["BTCUSDT", "ETHUSDT"]].sum() / al), "our 18 later, %": round(100 * v.reindex([c + "USDT" for c in LAT]).sum() / al), "all others, %": 0, "middle coin, $m a day": round(v.median() / 1e6, 1)}; W[a]["all others, %"] = 100 - W[a]["BTC and ETH, %"] - W[a]["our 18 later, %"]
pr("Coins and money, Binance perpetuals", pd.DataFrame(W).T)
X = R[R.coin != "BTCUSDT"].copy(); X["y"] = X.q.dt.year; pr("Large winners, coin-quarters of the 59", {y: {"coin-quarters": len(x), "doubled": int((x.gain > 1).sum()), "of 100": round(100 * (x.gain > 1).mean(), 1), "in the best quarter": int((x.gain > 1).groupby(x.q).sum().max()), "average gain, %": round(100 * x.gain.mean(), 1), "without those": round(100 * x.gain[x.gain <= 1].mean(), 1)} for y, x in X.groupby("y")})
b = pd.read_csv(HERE.parent / "bot_positions_from_2022.csv.gz", parse_dates=["day"]); b["q"] = b.day.dt.to_period("Q").dt.start_time; b["coin"] = b.coin.replace("PEPE", "1000PEPE") + "USDT"; B = b.groupby(["q", "coin"])[["gross", "traded"]].sum().reset_index(); B["bps"] = 1e4 * B.gross / B.traded; r = C.pct_change(fill_method=None)
B = B[B.coin.isin([c + "USDT" for c in LAT])].merge(R, on=["q", "coin"], how="inner"); B["swing"] = [r.loc[q - 90 * D1:q - D1, c].std() for q, c in zip(B.q, B.coin)]; S = {}
for s in ("swing", "age", "new supply 12 m", "funding 90 d", "gain on BTC 365 d", "gain"):
    k = B.groupby("q").apply(lambda x: x[[s, "bps"]].dropna().rank().corr().iloc[0, 1] if x[[s, "bps"]].dropna().shape[0] >= 8 else np.nan).dropna(); S[s if s != "gain" else "the coin's own gain of the quarter (not known before)"] = {"quarters": len(k), "link": round(k.mean(), 2), "t": round(k.mean() / (k.std() / len(k) ** .5), 1), **{str(y): round(v.mean(), 2) for y, v in k.groupby(k.index.year)}}
pr("Our later coins: link of the sign with the bot's gain a dollar traded, same quarter", pd.DataFrame(S).T); (HERE / "tables/third.json").write_text(json.dumps(out, indent=1) + "\n")
