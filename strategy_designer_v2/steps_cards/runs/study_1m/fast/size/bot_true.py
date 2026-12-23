"""The bot by state again, on its TRUE positions (fast/bot_positions_to_2021.csv.gz, 0 gap to the replay), its strategies' bars apart (asked by the study session).   VENV_PYTHON size/bot_true.py   -> size/bot_true.json
Written before its result. Known: with equal weights the bot earned MOST in agitation (bot_by_state.py: 103 bps a day held, 53 with the move, 149 against it), so I expect the same here.
- Table: net gain (gross - traded x 9.5 bps x 0.82 - held x funding) per unit held at the close before, bps a day, by the coin's state at that close and by whether the bet goes with the coin's last 24 hours; by bar (1d, 4h, 1h). Error from the days.
  And what each state brings to the bot's whole gain, days without a position at the close before included.
- GATE for the two variants proposed (a: bets with the move dropped in agitation; b: all bets dropped in agitation): each is run ONLY if the bets it drops lost money net in this table, all bars together. Dropping bets that earned cannot pay, and a
  variant run for nothing would still count.
Limits: strategies confirmed on all years; day by day only; an hourly strategy's position at midnight stands for its day. Why this can't leak: state and move from hours closed at the close before; the file ends in 2021."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import minutes, fast, sign2; from breaks import limits
X = pd.read_csv(HERE.parent / "bot_positions_to_2021.csv.gz", parse_dates=["day"]); assert X.day.max() <= pd.Timestamp("2021-12-31"); days = pd.date_range(X.day.min(), X.day.max()); F = fast.cs.funding(days, sorted(X.coin.unique())); F.index.name = None; F = F.stack(); i = pd.MultiIndex.from_arrays([X.day, X.coin]); fu = pd.Series(F.reindex(i).to_numpy()).fillna(pd.Series(np.where(X.held > 0, .000237, 0)))
X["net"] = X.gross - X.traded * 9.5e-4 * .82 - X.held * fu.to_numpy(); n = X.groupby("day").coin.nunique(); X["net"] /= X.day.map(n); X["size"] = X.held.abs() / X.day.map(n); bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; y = pd.concat([X.groupby("day").net.sum(), bot], axis=1).dropna(); R = {"link with bot_daily": round(float(y.corr().iloc[0, 1]), 4), "sharpe here, there": [fast.sh(y.iloc[:, 0]), fast.sh(y.iloc[:, 1])]}
C = fast.panel("1h")["close"]; q = sign2.ratio(C)[0]; lo, hi = limits(q, .2), limits(q, .8); S = (q.lt(lo, axis=0) * 1. - q.gt(hi, axis=0) * 1.).where(q.notna()); mv = np.sign(C / C.shift(24) - 1); mid = lambda z: z[z.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize() + pd.Timedelta("1D"))).stack(); X["state"], X["way"] = mid(S).reindex(i).to_numpy(), np.sign(X.held) * mid(mv).reindex(i).to_numpy(); N = {1.: "calm", 0.: "between", -1.: "agitated"}
def tab(Z):
    o = {}
    for s, k in N.items(): z = Z[(Z.state == s) & (Z["size"] > 0)]; a, b = z.groupby("day").net.sum(), z.groupby("day")["size"].sum(); m = a.sum() / b.sum(); o[k] = [round(1e4 * float(m), 1), "+/-", round(1e4 * float(((a - m * b) ** 2).sum() ** .5 / b.sum()), 1)]
    return o
for b in ("all", "1d", "4h", "1h"):
    Z = X if b == "all" else X[X.bar == b]
    for w, m in (("all bets", Z.held != 0), ("with the move", Z.way > 0), ("against it", Z.way < 0)): R[f"{b}, {w}"] = tab(Z[m])
tot = X.net.sum(); R["share of the bot's gain, %"] = {k: round(100 * float(X.net[X.state == s].sum() / tot), 1) for s, k in N.items()}; R["share of the money held, %"] = {k: round(100 * float(X["size"][X.state == s].sum() / X["size"].sum()), 1) for s, k in N.items()}; R["state unknown, share of the gain %"] = round(100 * float(X.net[X.state.isna()].sum() / tot), 1)
R["GATE"] = {"a (with the move, in agitation, lost money)": R["all, with the move"]["agitated"][0] < 0, "b (all bets in agitation lost money)": R["all, all bets"]["agitated"][0] < 0}
for k, v in R.items(): print(k, v)
(HERE / "bot_true.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
