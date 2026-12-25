"""Checker B: is a 4-hour row of Kraken's funding export (to 2022-09-29) a rate per hour? Three tests (PLAN.md). To 2023-12-31 at most.   VENV_PYTHON -W ignore unit.py"""
from rates import *
print("1. older contracts against Binance, % a year of the position")
for c, n in (("BTC", "PI_XBTUSD"), ("ETH", "PI_ETHUSD")):
    e = export(n); H = hours(e); b = binance(c); T = pd.DataFrame({"per hour": (e * H).groupby(e.index.year).sum(), "per row": e.groupby(e.index.year).sum(), "Binance": b.groupby(b.index.year).sum(), "rows 4 h apart": (H == 4).groupby(e.index.year).sum()}).loc[2020:2023] * [100, 100, 100, 1]; print(c, "first row", e.index[0]); print(T.round(2).to_string())
    a = slice("2020-01-01", "2022-09-28"); d = pd.concat([(e * H).resample("D").sum(), e.resample("D").sum(), b.resample("D").sum()], axis=1, keys=["h", "r", "b"]); z = slice("2022-10-01", "2023-12-31")
    for nm, s in (("4-hour time", a), ("hourly time", z)): x = d[s].dropna(); print("  ", nm, "slope of Kraken's day on Binance's: per hour %.2f, per row %.2f, link %.2f" % (np.polyfit(x.b, x.h, 1)[0], np.polyfit(x.b, x.r, 1)[0], x.h.corr(x.b)))
print("\n2. PF_ contracts, the bot's coins, coin-days together (days over 1 % either way left out)")
A = []
for c in COINS:
    e = export(PF(c)); H = hours(e); b = binance(c)
    if b is None: print("  no Binance file:", c); continue
    x = pd.concat([(e * H).resample("D").sum(), e.resample("D").sum(), b.resample("D").sum()], axis=1, keys=["h", "r", "b"]).dropna(); x["c"] = c; A.append(x[1:])
A = pd.concat(A)
for nm, s in (("4-hour time", ("2022-03-24", "2022-09-28")), ("hourly, next 6 months", ("2022-09-30", "2023-03-31")), ("hourly 2023", ("2023-01-01", "2023-12-31"))):
    x = A[(A.index >= s[0]) & (A.index <= s[1]) & (A.b.abs() < .01) & (A.h.abs() < .04)]; print("  ", nm, len(x), "coin-days | slope per hour %.2f, per row %.2f | swing of a day against Binance's: per hour %.2f, per row %.2f | link %.2f" % (np.polyfit(x.b, x.h, 1)[0], np.polyfit(x.b, x.r, 1)[0], x.h.std() / x.b.std(), x.r.std() / x.b.std(), x.h.corr(x.b)))
print("\n3. the largest rates a row reaches, and how often exactly the same")
for kind, L in (("PF", [PF(c) for c in COINS]), ("PI", ["PI_XBTUSD", "PI_ETHUSD"])):
    for nm, lo, hi, k in (("4-hour rows", "2018-01-01", "2022-09-29", 4), ("hourly rows", "2022-09-30", "2023-12-31", 1)):
        v = pd.concat([export(n)[lo:hi] for n in L]).abs().round(9); q = v[v > 2e-4].value_counts(); print("  ", kind, nm, "largest %.6f" % v.max(), "| values met 3 times or more:", {k_: int(n) for k_, n in q[q >= 3].head(6).items()})
