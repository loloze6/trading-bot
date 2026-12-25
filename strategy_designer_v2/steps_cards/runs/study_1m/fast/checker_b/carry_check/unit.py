"""Checker B, dig 20: are the export's 4-hour rows of 2022 a rate per hour or per 4 hours? Kraken's rate follows the gap of the perpetual over spot just before; the same gap must give the same rate PER HOUR in both periods if the unit is the hour.   VENV_PYTHON -W ignore unit.py"""
import zipfile; from traps import *
Z = zipfile.ZipFile("/root/d/krfund.zip")
for c, n in (("BTC", "PF_XBTUSD"), ("ETH", "PF_ETHUSD")):
    d = pd.read_csv(Z.open(f"exports/{n}.csv")); e = pd.Series(d.relative_rate.to_numpy(float), pd.to_datetime(d.timestamp)).sort_index(); s0 = pd.read_csv(L / f"kraken_{c}USD_1h.csv", usecols=["timestamp", "close"]); s = pd.Series(s0.close.to_numpy(float), pd.to_datetime(s0.timestamp, utc=True, format="ISO8601").dt.tz_localize(None)).sort_index()[:END]; g = (mark(c) / s - 1).dropna()
    print("\n#", c)
    for name, a, z, k in (("4-hour rows", "2022-03-24", "2022-09-29", 4), ("hourly rows after", "2022-09-30", "2023-06-30", 1), ("hourly 2024", "2024-01-01", "2024-12-31", 1)):
        x = e[a:z]; r = []
        for lag in range(0, 9):       # mean gap of the k hours that end `lag` hours before the stamp
            G = g.rolling(k).mean().shift(1 + lag).reindex(x.index); m = pd.concat([x, G], axis=1).dropna(); r.append((round(m.corr().iloc[0, 1], 2), round(float(np.polyfit(m.iloc[:, 1], m.iloc[:, 0], 1)[0]), 3)))
        print(f"{name:18s} link, slope by lag 0 to 8 h:", r, "| mean gap %.1f bps, mean rate x 8 %.1f bps" % (1e4 * g[a:z].mean(), 8e4 * x.mean()), "| largest |rate| %.4f" % x.abs().max(), "times at it", int((x.abs() >= x.abs().max() * .9999).sum()))
    f = e["2022-03-22":"2022-12-31"]; H = (-f.index.to_series().diff(-1).dt.total_seconds() / 3600).fillna(1); print("2022 sum: per hour %.2f %%, per row %.2f %%" % (100 * (f * H).sum(), 100 * f.sum()), "| by month, per hour:", (100 * (f * H).groupby(f.index.month).sum()).round(2).to_dict())
