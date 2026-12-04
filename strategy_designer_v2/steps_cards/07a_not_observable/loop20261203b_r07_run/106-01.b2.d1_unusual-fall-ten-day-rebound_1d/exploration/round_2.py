def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    cases = []
    reg_periods = []
    off_counts = {k: 0 for k in range(10)}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            reg = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values
            # regime periods
            r = pd.Series(reg.astype(int))
            starts = ((r == 1) & (r.shift(1, fill_value=0) == 0)).sum()
            if reg.any():
                lens = r.groupby((r != r.shift()).cumsum()).sum()
                lens = lens[lens > 0]
                for L in lens: reg_periods.append(dict(coin=coin, len=int(L)))
            fpos = (b["forecast"] > 0).values
            fwd = (b["close"].shift(-10) / b["close"] - 1).values
            for off in range(10):
                g = np.zeros(n, bool); g[off::10] = True
                off_counts[off] += int((fpos & g & ~np.isnan(fwd)).sum())
            g = np.zeros(n, bool); g[::10] = True
            # coin drift over grid
            for i in np.where(fpos & g & ~np.isnan(fwd))[0]:
                cases.append(dict(coin=coin, window=w, f=b["forecast"].iloc[i], fwd=fwd[i]))
    c = pd.DataFrame(cases)
    out["grid cases by offset (explore half)"] = pd.Series(off_counts)
    out["case fwd10 by coin"] = c.groupby("coin")["fwd"].agg(["count", "mean", "std"])
    if len(c) > 3:
        s = stats.linregress(c["f"], c["fwd"])
        out["slope fwd on f, grid cases"] = pd.Series(dict(n=len(c), slope=s.slope, t=s.slope / s.stderr, r=s.rvalue))
    p = pd.DataFrame(reg_periods)
    out["regime periods per coin"] = p.groupby("coin")["len"].agg(["count", "median", "mean", "max"])
    # rate of grid cases per 1000 coin-days per coin
    bars = pd.Series({coin: sum(len(b) for b in wins.values()) for coin, wins in data["bars"].items()})
    out["grid cases per 1000 coin-days"] = (c.groupby("coin").size() / bars * 1000)
    return out
