import sys, pandas as pd, numpy as np
FALLS = [("2016-06-16", "2016-06-22"), ("2017-01-04", "2017-01-11"), ("2017-03-16", "2017-03-18")]
def daily(path):
    c = pd.read_csv(path); c["day"] = pd.to_datetime(c.timestamp).dt.normalize()
    c = c.sort_values(["coin", "window", "day"]).drop_duplicates(["coin", "day"])
    c["ret"] = c.groupby(["coin", "window"]).value.pct_change()
    c = c[(c.day >= "2016-01-01") & (c.day <= "2021-12-31")].dropna(subset=["ret"])
    return c.groupby("day").ret.mean()
for p in sys.argv[1:]:
    d = daily(p)
    out = []
    for a, b in FALLS:
        s = d[(d.index > a) & (d.index <= b)]
        out.append(f"{100*s.sum():+.2f}% ({len(s)}d)")
    print(p.split('/')[-2][:40].ljust(40), " | ".join(out), "| all-days mean %+.3f%%" % (100 * d.mean()))
