"""Checker B, dig 20: what Kraken's hourly charge on losses not covered by dollars takes when the coin itself is the margin, 0.0025 % an hour (its global fee page, first step, to 100,000 USD; the European page says such losses are "charged hourly", no rate).
One coin held, one sold on 1 January, dollars of loss = price - price at the last setting; set back = sell coin, cut the perpetual, so the loss is realized. % a year of the pair's size at the start.   VENV_PYTHON -W ignore charge.py"""
from traps import *
RATE = 2.5e-5
for c in ("BTC", "ETH"):
    d = pd.read_csv(L / f"kraken_{c}USD_1h.csv", usecols=["timestamp", "close"]); s = pd.Series(d.close.to_numpy(float), pd.to_datetime(d.timestamp, utc=True, format="ISO8601").dt.tz_localize(None)).sort_index()["2020":END]; b = bi(c); out = []
    for y in range(2020, 2027):
        z = s[str(y)]; f = 100 * b[str(y)].sum(); never = 100 * RATE * (z / z.iloc[0] - 1).clip(lower=0).sum(); ms = z.groupby(z.index.to_period("M")).apply(lambda q: (q / q.iloc[0] - 1).clip(lower=0).sum()).sum() * 100 * RATE; mv = z.resample("ME").last(); mv = pd.concat([z.iloc[:1], mv]); turn = mv.pct_change().abs().sum()
        out.append({"year": y, "funding received %": f, "charge, never set back %": never, "charge, set back monthly %": ms, "traded to set back, x of the pair": turn})
    print("\n#", c); print(pd.DataFrame(out).round(2).to_string(index=False))
