def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [5, 10, 20, 40]
    rows = []
    allret = {h: {} for h in H}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            hi = c.rolling(20, min_periods=20).max()
            vol = c.pct_change().rolling(30, min_periods=30).std()
            slip = (c - hi) / hi / vol
            col = "debug_info.components.slip.post_pipeline_value"
            fc = b[col] if col in b.columns else pd.Series(np.nan, index=b.index)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in H:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                allret[h].setdefault(coin, []).extend(fwd.iloc[idx].dropna().tolist())
                for i in idx:
                    if i + h < len(b) and rc.iloc[i] and not np.isnan(slip.iloc[i]):
                        rows.append(dict(coin=coin, win=w, h=h, slip=slip.iloc[i], fc=fc.iloc[i],
                                         ret=fwd.iloc[i], year=b["timestamp"].iloc[i].year if hasattr(b["timestamp"].iloc[i], "year") else pd.to_datetime(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    drift = {h: {k: np.mean(v) for k, v in allret[h].items()} for h in H}
    df["ex"] = df.apply(lambda r: r["ret"] - drift[r["h"]][r["coin"]], axis=1)
    out = {}
    # by horizon: correlation slip vs excess, and t of slope
    hz = []
    for h in H:
        d = df[df.h == h].dropna(subset=["slip", "ex"])
        sl = stats.linregress(d["slip"], d["ex"])
        q = pd.qcut(d["slip"], 3, labels=["deep", "mid", "shallow"])
        g = d.groupby(q)["ex"].mean()
        hz.append(dict(h=h, n=len(d), slope=sl.slope, t=sl.slope / sl.stderr, ex_mean=d["ex"].mean(),
                       raw_mean=d["ret"].mean(), deep=g["deep"], mid=g["mid"], shallow=g["shallow"]))
    out["by_horizon"] = pd.DataFrame(hz)
    d20 = df[df.h == 20].copy()
    d20["q"] = pd.qcut(d20["slip"], 5, labels=False)
    out["h20_quintile"] = d20.groupby("q").agg(n=("ex", "size"), slip=("slip", "mean"), ex=("ex", "mean"),
                                               ret=("ret", "mean"), share_neg=("ret", lambda x: (x < 0).mean()))
    def corr_t(g):
        if len(g) < 5: return pd.Series(dict(n=len(g), corr=np.nan, ex=g["ex"].mean()))
        r = np.corrcoef(g["slip"], g["ex"])[0, 1]
        return pd.Series(dict(n=len(g), corr=r, t=r*np.sqrt((len(g)-2)/(1-r*r)), ex=g["ex"].mean(), slip=g["slip"].mean()))
    out["h20_by_coin"] = d20.groupby("coin").apply(corr_t)
    out["h20_by_year"] = d20.groupby("year").apply(corr_t)
    d10 = df[df.h == 10].copy()
    out["h10_by_year"] = d10.groupby("year").apply(corr_t)
    # deepest slips: excess vs rest
    thr = d20["slip"].quantile(0.2)
    a = d20[d20.slip <= thr]["ex"]; bb = d20[d20.slip > thr]["ex"]
    out["h20_deep20pct_vs_rest"] = pd.Series(dict(deep=a.mean(), rest=bb.mean(), n_deep=len(a), t=stats.ttest_ind(a, bb, equal_var=False).statistic))
    out["drift20_by_coin"] = pd.Series(drift[20])
    return out
