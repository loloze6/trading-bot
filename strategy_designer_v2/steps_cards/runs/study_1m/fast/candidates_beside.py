"""Are the candidates different bets, and what are they worth together? Days to 2021-12-31 only; nothing is chosen here.
  VENV_PYTHON candidates_beside.py      -> candidates_beside.json
Daily series published by each direction, after its own costs. Correlations on sums of 1 and 7 days, 2018-09 to 2021 (the bot's replay starts there); and on the bot's 20 worst days.
TOGETHER: each series divided by its own past swing (the larger of 90 days and all its past, known the day before), equal parts, beside the bot (half the risk to the bot, half shared by the others).
Every candidate was CHOSEN on these days, so what they give together here is a ceiling, not a result. Before 2022 is read for them, this table says only which ones are the same bet.
Why this can't leak: finished series; scales use the days before."""
import json
from pathlib import Path
import numpy as np, pandas as pd, fast
H = Path(__file__).resolve().parent
def r(f, col=None): d = pd.read_csv(H / f, index_col=0, parse_dates=True); return (d[col] if col else d.iloc[:, 0]).astype(float).groupby(level=0).sum()
S = {"bot": r("bot_daily.csv.gz"), "learning": r("learning/tables/trees_4h_binance_daily_to_2021.csv.gz"), "us_buyers": r("premium/avg24_long_daily.csv"), "falls": r("size/falls_daily.csv"), "limits": r("limits/daily/C k4 half.csv.gz"), "twins": None}
t = pd.read_csv(H / "twins/opening_daily.csv.gz", index_col=0, parse_dates=True); print("twins columns", list(t.columns)); h = [c for c in t if c.startswith("h")][0]; S["twins"] = t[h].astype(float)
X = pd.DataFrame(S)["2018-09-02":"2021-12-31"]; print(X.notna().sum().to_dict()); X = X.fillna(0); W = X.resample("7D").sum(); out = {"correlation, days": X.corr().round(2).to_dict(), "correlation, 7 days": W.corr().round(2).to_dict()}
print("days\n", X.corr().round(2).to_string()); print("7 days\n", W.corr().round(2).to_string()); worst = X.bot.nsmallest(20).index; u = X / np.maximum(X.rolling(90, min_periods=60).std(), X.expanding(60).std()).shift(1); u = u.dropna(); sh = fast.sh
out["on the bot's 20 worst days, in usual days"] = {c: round(float(u[c].reindex(worst).mean()), 2) for c in u}; print(out["on the bot's 20 worst days, in usual days"])
C = [c for c in X if c != "bot"]; groups = {"the bot": ["bot"], **{f"bot + {c}": ["bot", c] for c in C}, "bot + the five": ["bot", *C], "the five alone": C}
for n, g in groups.items():
    o = [c for c in g if c != "bot"]; z = (.5 * u.bot if "bot" in g and o else u.bot * ("bot" in g)) + (.5 if "bot" in g else 1) * (u[o].mean(axis=1) * len(o) ** .5 if o else 0); out[n] = {"sharpe": sh(z), "distance": fast.distance(z / 100)}; print(n, sh(z), out[n]["distance"])
(H / "candidates_beside.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
