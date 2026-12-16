def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10, 20]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            raw = b.get("debug_info.components.upvol_shift.last_history_value")
            for h in H:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, i=i, ts=b["timestamp"].iloc[i],
                                     ret=c[i + h] / c[i] - 1,
                                     rc=(b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "calm"),
                                     raw=raw.iloc[i] if raw is not None else np.nan,
                                     fc=b["forecast"].iloc[i]))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["ret"].transform("mean")
    df["ex"] = df["ret"] - df["drift"]
    rc = df[df.rc & df.raw.notna()].copy()
    rc["day"] = pd.to_datetime(rc["ts"]).dt.floor("D")
    out = {}

    def tday(s, days):
        g = (s - s.mean()).groupby(days).sum()
        D = len(g)
        if D < 3:
            return np.nan
        se = np.sqrt((g ** 2).sum() * D / (D - 1)) / len(s)
        return s.mean() / se

    # by raw quintile, per horizon
    tab = []
    for h in H:
        x = rc[rc.h == h].copy()
        x["q"] = pd.qcut(x["raw"].rank(method="first"), 5, labels=False)
        for q, g in x.groupby("q"):
            tab.append(dict(h=h, q=q, n=len(g), raw_mean=g.raw.mean(), ex_mean=g.ex.mean(),
                            ret_mean=g.ret.mean(), up_share=(g.ret > 0).mean(), t=tday(g.ex, g.day)))
        r, p = stats.spearmanr(x.raw, x.ex)
        tab.append(dict(h=h, q=-1, n=len(x), raw_mean=r, ex_mean=p, ret_mean=x.ret.mean(), up_share=(x.ret > 0).mean(), t=tday(x.ex, x.day)))
    out["quintiles_by_h (q=-1: all, raw_mean=spearman, ex_mean=p)"] = pd.DataFrame(tab).round(4)

    # sign of raw shift, h=5 and 10
    s = []
    for h in [5, 10]:
        x = rc[rc.h == h]
        for sg, g in x.groupby(x.raw > 0):
            s.append(dict(h=h, pos=sg, n=len(g), ex=g.ex.mean(), t=tday(g.ex, g.day)))
    out["sign_of_shift"] = pd.DataFrame(s).round(4)

    # per coin h=5 spearman and mean ex top vs bottom half
    pc = []
    x = rc[rc.h == 5]
    for coin, g in x.groupby("coin"):
        if len(g) < 10: continue
        med = g.raw.median()
        pc.append(dict(coin=coin, n=len(g), rho=stats.spearmanr(g.raw, g.ex)[0],
                       hi=g[g.raw > med].ex.mean(), lo=g[g.raw <= med].ex.mean()))
    out["per_coin_h5"] = pd.DataFrame(pc).round(4)
    pw = []
    for yr, g in x.groupby(pd.to_datetime(x.ts).dt.year):
        if len(g) < 8: continue
        pw.append(dict(year=yr, n=len(g), rho=stats.spearmanr(g.raw, g.ex)[0], ex=g.ex.mean()))
    out["per_year_h5"] = pd.DataFrame(pw).round(4)
    # all rc bars ex mean (regime drift)
    out["rc_all_h5_ex"] = float(df[(df.h == 5) & df.rc].ex.mean())
    out["rc_all_h5_n"] = int(((df.h == 5) & df.rc).sum())
    return out
