"""How cheap must a trade be? The 4 books of together.py and the bot, 2022-01-01 to 2024-12-31, Sharpe after funding at each cost a side (asked by the study session; no choice in it, no new variant).
  STUDY_CACHE=DIR VENV_PYTHON -W ignore recent/costs.py    -> tables/costs.json      (after together.py build)
The books are rebuilt from together.py's own files and must give its published Sharpe at 9.5 bps. The bot: ../bot_positions_from_2022.csv.gz (its replay without hindsight, traded prices), 82 % of its trades charged, as in
bot_daily.csv.gz, which it must follow; its rows after 2024-12-31 are skipped as the file is read. `reaches 1.0 at`: the highest cost with a Sharpe of 1.0 or more, by straight search.
A cost here is everything a trade loses: fee, half spread, slip, and what the orders NOT filled would have earned.   Why this can't leak: finished positions, the cost is taken off after the fact."""
import csv, gzip, io, json
import numpy as np, pandas as pd, recent as r
from recent import fast, CACHE, T, OLD, NEW, LAST
F = pd.read_pickle(CACHE / "families.pkl"); px = r.binance("1h"); like = px["close"]; P = json.loads((T / "together.json").read_text()); k = float(max(P["threshold to 2021"], key=P["threshold to 2021"].get))
def scaled(s): x = sum(v for (a, _), v in F.items() if a == s) / sum(a == s for a, _ in F); return (x / float(np.quantile(np.abs(x[OLD:"2021-12-31"].where(like.notna()).stack().to_numpy()), .99))).clip(-1, 1)
def band(x):
    v = x.to_numpy(float); o = np.zeros_like(v); w = np.zeros(v.shape[1])
    for t in range(len(v)): w = np.where(np.abs(v[t] - w) >= k, v[t], w); o[t] = w
    return pd.DataFrame(o, x.index, x.columns)
a = scaled("all"); B = {}
for n, p in {"all": a, "all24": a.rolling(24, min_periods=1).mean(), "paid": scaled("paid"), "band": band(a)}.items():
    _, _, g, _, f, t, m = fast.run(p, px); s = lambda x: x.sum(axis=1).div(m).fillna(0).resample("D").sum()[NEW:LAST]; B[n] = (s(g) - s(f), s(t)); mine = fast.sh(B[n][0] - fast.COST * B[n][1]); assert abs(mine - P[n]["new"]["sharpe"]) < .02, (n, mine)
rows = [q for q in csv.DictReader(io.TextIOWrapper(gzip.open(r.FAST / "bot_positions_from_2022.csv.gz"))) if q["day"] <= LAST]; x = pd.DataFrame(rows); x["day"] = pd.to_datetime(x.day); x[["held", "gross", "traded"]] = x[["held", "gross", "traded"]].astype(float)
U = fast.cs.funding(pd.date_range(NEW, LAST), sorted(x.coin.unique())).fillna(.000237).stack(); x["fund"] = x.held * U.reindex(pd.MultiIndex.from_arrays([x.day, x.coin])).to_numpy(); q = x.groupby(["day", "coin"])[["gross", "fund", "traded"]].sum().groupby("day").mean(); B["the bot"] = (q.gross - q.fund, q.traded * .82)
ref = pd.read_csv(r.FAST / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0][NEW:LAST]; mine = B["the bot"][0] - fast.COST * B["the bot"][1]; z = pd.concat([ref, mine], axis=1).dropna(); print("the bot, days here beside its file: link", round(float(z.corr().iloc[0, 1]), 5), "largest gap", float((z.iloc[:, 0] - z.iloc[:, 1]).abs().max())); assert z.corr().iloc[0, 1] > .999
C = (0, 2, 3, 4, 5, 6, 7.5, 9.5); O = {}
for n, (g, t) in B.items():
    S = lambda c: float((g - c * 1e-4 * t).mean() / (g - c * 1e-4 * t).std() * 365 ** .5); ok = [c for c in np.arange(0, 60.01, .1) if S(c) >= 1]; O[n] = {"sharpe at": {str(c): round(S(c), 2) for c in C}, "reaches 1.0 at, bps a side": round(float(max(ok)), 1) if ok else None, "traded a day, share of the account": round(float(t.mean()), 3)}; print(n, O[n])
(T / "costs.json").write_text(json.dumps(O, indent=1) + "\n")
