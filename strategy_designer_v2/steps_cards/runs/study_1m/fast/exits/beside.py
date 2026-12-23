"""Does buying after a 2 ATR fall add to the bot? fast.py scales each side by its last 90 days' swing: a rule that trades 1 day in 6 has almost no swing before a fall and is then scaled up just as it
trades. Here each side is scaled once, by its swing over all the days. A measure, to 2021 only, not a variant; the single scale is known only afterwards, so it is a description, not a result.
  VENV_PYTHON beside.py     -> beside.json"""
import json, sys, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE), str(HERE.parent / "scales/share")]
import numpy as np, pandas as pd, fast, candles, robust as rb, buy_the_stops as bs
bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0][:"2021-12-31"]; out = {}; sh = lambda d: round(float(d.mean() / d.std() * 365 ** .5), 2)
for v, px in (("Kraken", fast.panel("1h")), ("Binance", candles.panel("1h"))):
    for h in (4, 24):
        d = rb.daily(bs.hourly(px, 2, h), px)[0]; z = pd.concat([bot, d], axis=1).dropna(); z = z / z.std(); m = .75 * z.iloc[:, 0] + .25 * z.iloc[:, 1]; x = m / m.std() - z.iloc[:, 0]; n = m[~m.index.isin(pd.to_datetime(["2020-03-12", "2020-03-13", "2021-05-19", "2021-05-20"]))]; b = z.iloc[:, 0].reindex(n.index)
        out[f"{h} h, {v}"] = {"days": len(z), "correlation by day": round(float(z.corr().iloc[0, 1]), 2), "bot": sh(z.iloc[:, 0]), "alone": sh(z.iloc[:, 1]), "a quarter of the risk in it": sh(m), "t of the gain": round(float(x.mean() / x.std() * len(x) ** .5), 2), "without the 2 days of March 2020 and of May 2021: bot, with it": [sh(b), sh(n)], "by year, bot then with it": {int(y): [sh(g.iloc[:, 0]), sh(m[g.index])] for y, g in z.groupby(z.index.year)}}
(HERE / "beside.json").write_text(json.dumps(out, indent=1) + "\n"); [print(k, o) for k, o in out.items()]
