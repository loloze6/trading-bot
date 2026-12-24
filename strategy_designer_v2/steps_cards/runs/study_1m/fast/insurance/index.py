"""Direction 20, the plain measure: is the swing people expect larger than the swing that comes?   DELAY_CACHE=DIR VENV_PYTHON -W ignore insurance/index.py
Written before the result (2026-12-24; the hour is the commit's). 0 variant: nothing is chosen. 2021-04 to 2024-12; nothing from 2025 on is asked for.
- EXPECTED = Deribit's volatility index (BTC, ETH) at 00:00 UTC on the 1st of the month: the swing over the next 30 days that option prices hold, in % a year.
- CAME = the swing of the next 30 days: root of (365 / 30 x sum of squared daily moves), 00:00 to 00:00 UTC, no average taken off (what a seller hedged once a day pays). Beside: from hourly moves.
- The SELLER'S GAIN of a month, points = expected - came. In money, for a swap that pays the difference of the squares: (expected^2 - came^2) / (2 x expected), points: small when calm, a large loss when the market jumps.
- Shown: how often paid, average, middle, five worst months, by year, by falling and rising months of the coin; link with the bot's month and with the coins' month. Also every start day (overlapping), to see that the 1st is not a lucky day.
- READING: worth going on to real option prices if the seller is paid in 60 months of 100 or more and the average in money is above 0 in both coins, in 3 of the 4 years.
EXPECTED BY ME: paid 7 times in 10, 5 to 10 points on average; worst months 2021-05, 2022-06, 2022-11; loses in falling months.
Why this can't leak: the index is read at the start of the 30 days; the bot's figures are the replay's, already read by everyone."""
import json, sys, urllib.request
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "delay"), str(HERE.parent)]
import fetch as F
END = pd.Timestamp("2025-01-01"); ms = lambda t: int(pd.Timestamp(t).timestamp() * 1000)
def dvol(c):
    f = F.CACHE / f"dvol_{c}.csv"
    if not f.exists():
        R = []
        for a, z in (("2021-03-24", "2022-12-31"), ("2023-01-01", "2024-12-31")): R += json.loads(F.get(f"https://www.deribit.com/api/v2/public/get_volatility_index_data?currency={c}&start_timestamp={ms(a)}&end_timestamp={ms(z)}&resolution=1D"))["result"]["data"]
        d = pd.DataFrame(R, columns=["t", "open", "high", "low", "close"]); d["t"] = pd.to_datetime(d.t, unit="ms"); assert d.t.max() < END; d.to_csv(f, index=False)
    d = pd.read_csv(f, parse_dates=["t"]).set_index("t"); return d.open      # the index at 00:00 of the day
def price(c, step): P = np.load(F.CACHE / "spot" / f"{c}.npy", mmap_mode="r")[::step]; return pd.Series(np.asarray(P, float), pd.date_range(F.START, periods=len(P), freq=f"{step}min"))
def swing(p, a, days=30): x = p[a:a + pd.Timedelta(days=days)]; r = np.log(x).diff().dropna(); return 100 * float((r ** 2).sum() * 365 / days) ** .5
def table(c, days):
    v, d, h = dvol(c), price(c, 1440), price(c, 60); rows = []
    for a in days:
        z = a + pd.Timedelta("30D")
        if a not in v.index or z > d.index[-1]: continue
        came = swing(d, a); rows.append({"month": a, "expected": v[a], "came": came, "came, hourly": swing(h, a), "points": v[a] - came, "money": (v[a] ** 2 - came ** 2) / 2 / v[a], "coin %": 100 * (d[z] / d[a] - 1)})
    return pd.DataFrame(rows).set_index("month")
def say(t): g = t.money; return {"months": len(t), "expected": round(t.expected.mean(), 1), "came": round(t.came.mean(), 1), "paid, of 100": round(100 * float((t.points > 0).mean())), "points": round(t.points.mean(), 1), "in money": round(g.mean(), 1), "t": round(float(g.mean() / g.std() * len(g) ** .5), 2) if len(g) > 2 else None, "middle": round(g.median(), 1), "worst": round(g.min(), 1)}
if __name__ == "__main__":
    out = {}; bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0][:"2024-12-31"]; S = {}
    for c in ("BTC", "ETH"):
        t = table(c, pd.date_range("2021-04-01", "2024-12-31", freq="MS")); S[c] = t; b = pd.Series({a: 100 * float(bot[a:a + pd.Timedelta("29D")].sum()) for a in t.index}); every = table(c, pd.date_range("2021-03-24", "2024-12-31"))
        o = out[c] = {"all": say(t), "by year": {int(y): say(g) for y, g in t.groupby(t.index.year)}, "months the coin fell": say(t[t["coin %"] < 0]), "months it fell over 10 %": say(t[t["coin %"] < -10]), "months it rose": say(t[t["coin %"] >= 0]), "months it rose over 10 %": say(t[t["coin %"] > 10]), "every start day (overlapping)": say(every) | {"t": None}, "worst five": {str(i)[:7]: [round(x, 1) for x in r] for i, r in t.nsmallest(5, "money")[["expected", "came", "money", "coin %"]].iterrows()},
            "link with the bot's month": round(float(t.money.corr(b)), 2), "with the coin's month": round(float(t.money.corr(t["coin %"])), 2), "months the bot lost": say(t[b < 0]), "expected against hourly swing, points": round(float((t.expected - t["came, hourly"]).mean()), 1)}
        print(c); [print("  ", k, v) for k, v in o.items()]
    print("BTC and ETH, link of the seller's months:", round(float(S["BTC"].money.corr(S["ETH"].money)), 2)); pd.concat(S, axis=1).round(2).to_csv(HERE / "index_months.csv"); (HERE / "index.json").write_text(json.dumps(out, indent=1) + "\n")
