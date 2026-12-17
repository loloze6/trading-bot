def explore(data):
    import numpy as np, pandas as pd
    out = {}
    recs = []
    ac1 = []; ac6 = []
    grid = {"0.30": 0, "0.20": 0, "0.15": 0, "0.10": 0, "q80/q20 of r24": 0}
    allr24 = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            cr = b["coin_rank"]
            r24 = cr.rolling(24, min_periods=24).mean() - 0.5
            allr24.append(r24.dropna())
            ac1.append(cr.autocorr(1)); ac6.append(cr.autocorr(6))
            yr = pd.to_datetime(b["timestamp"]).dt.year
            recs.append(pd.DataFrame({"coin": coin, "window": w, "year": yr, "r24": r24, "cr": cr}))
    A = pd.concat(recs, ignore_index=True)
    s = pd.concat(allr24)
    out["r24 summary"] = pd.Series({"std": s.std(), "hourly rank std": A["cr"].std(),
        "iid expectation std/sqrt24": A["cr"].std() / np.sqrt(24),
        "share |r24|>=0.3": (s.abs() >= 0.3).mean(), "share |r24|>=0.2": (s.abs() >= 0.2).mean(),
        "share |r24|>=0.15": (s.abs() >= 0.15).mean(), "share |r24|>=0.1": (s.abs() >= 0.1).mean(),
        "max |r24|": s.abs().max(), "q01": s.quantile(.01), "q20": s.quantile(.2), "q80": s.quantile(.8), "q99": s.quantile(.99),
        "rank autocorr lag1 (mean)": np.nanmean(ac1), "rank autocorr lag6 (mean)": np.nanmean(ac6)})
    A["absr"] = A["r24"].abs()
    out["by year"] = A.groupby("year").agg(bars=("r24", "size"), std=("r24", "std"), max_abs=("absr", "max"),
        ge30=("absr", lambda x: (x >= 0.3).sum()), ge20=("absr", lambda x: (x >= 0.2).sum()))
    # grid cases (positions 0,6,12.. with t+6 in window) per cutoff
    q20, q80 = s.quantile(.2), s.quantile(.8)
    cases = {k: 0 for k in grid}; days = {k: set() for k in grid}
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            r24 = (b["coin_rank"].rolling(24, min_periods=24).mean() - 0.5).values
            ts = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            n = len(b)
            for i in range(0, n - 6, 6):
                v = r24[i]
                if np.isnan(v): continue
                for k, c in [("0.30", .3), ("0.20", .2), ("0.15", .15), ("0.10", .1)]:
                    if abs(v) >= c: cases[k] += 1; days[k].add(ts[i])
                if v >= q80 or v <= q20: cases["q80/q20 of r24"] += 1; days["q80/q20 of r24"].add(ts[i])
    out["grid cases by cutoff"] = pd.DataFrame({"cases": cases, "days": {k: len(v) for k, v in days.items()}})
    # denominators of rank -> how many coins in the market
    fr = A["cr"].dropna()
    fr = fr[(fr > 0) & (fr < 1)]
    den = fr.apply(lambda x: min(range(1, 30), key=lambda d: abs(x * d - round(x * d))))
    out["rank denominator (coins-1)"] = A.assign(den=den).groupby("year")["den"].agg(["median", "max"])
    return out
