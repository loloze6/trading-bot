import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(30).std()
            feats = {}
            for k in (3, 5, 10, 14):
                feats["s%d" % k] = (c / c.shift(k) - 1) / (vol * np.sqrt(k))
            feats["dd20"] = (c / c.rolling(20).max() - 1) / vol
            cc = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            ma200 = None
            pos = b["postRebalance_current_allocation"].astype(float)
            for h in (3, 7):
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(b), h):
                    if pd.isna(fwd.iloc[i]):
                        continue
                    d = dict(coin=coin, w=w, h=h, fwd=fwd.iloc[i], cc=bool(cc.iloc[i]), pos=pos.iloc[i],
                             day=pd.Timestamp(b["timestamp"].iloc[i]).floor("D"),
                             year=pd.Timestamp(b["timestamp"].iloc[i]).year)
                    for k, v in feats.items():
                        d[k] = v.iloc[i]
                    rows.append(d)
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["unus"] = df["fwd"] - df["drift"]
    out = {}
    cc = df[df.cc].copy()
    def agg(g):
        return pd.Series(dict(n=len(g), x=np.nan, unus=g.unus.mean(), fwd=g.fwd.mean(),
                              t=g.unus.mean() / (g.unus.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan))
    res = []
    for f in ("s3", "s5", "s10", "s14", "dd20"):
        for h in (3, 7):
            g = cc[(cc.h == h) & cc[f].notna()]
            rho, p = stats.spearmanr(g[f], g.unus)
            lo = g[g[f] <= g[f].quantile(1/3)]; hi = g[g[f] >= g[f].quantile(2/3)]
            res.append(dict(f=f, h=h, n=len(g), rho=rho, p=p, lo_unus=lo.unus.mean(), hi_unus=hi.unus.mean(),
                            t_hi_minus_lo=stats.ttest_ind(hi.unus, lo.unus, equal_var=False)[0]))
    out["cc_feature_scan"] = pd.DataFrame(res)
    g = cc[(cc.h == 3) & cc.s5.notna()].copy()
    g["q"] = pd.qcut(g.s5, 4, labels=False)
    out["cc_h3_s5_quartile"] = g.groupby("q").apply(lambda x: pd.Series(dict(n=len(x), s5=x.s5.mean(),
        unus=x.unus.mean(), t=x.unus.mean()/(x.unus.std()/np.sqrt(len(x))))))
    out["cc_h3_s5_quartile_by_coin_lowq"] = g[g.q == 0].groupby("coin").unus.agg(["size", "mean"])
    out["cc_h3_s5_quartile_by_year_lowq"] = g[g.q == 0].groupby("year").unus.agg(["size", "mean"])
    g = cc[(cc.h == 3) & cc.dd20.notna()].copy()
    g["q"] = pd.qcut(g.dd20, 4, labels=False)
    out["cc_h3_dd20_quartile"] = g.groupby("q").apply(lambda x: pd.Series(dict(n=len(x), dd=x.dd20.mean(),
        unus=x.unus.mean(), t=x.unus.mean()/(x.unus.std()/np.sqrt(len(x))))))
    # book: what carries its gain on cc position days
    drows = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = bars[coin][w]
            last = b.groupby(pd.to_datetime(b["timestamp"]).dt.floor("D")).last()
            d = d.copy()
            d["cc"] = ((last["regime_trend"] == "choppy") & (last["regime_agitation"] == "calm")).shift(1).values
            d["pos"] = last["postRebalance_current_allocation"].shift(1).values
            d["coin"] = coin; d["w"] = w
            drows.append(d)
    dd = pd.concat(drows)
    dd = dd[(dd.cc == True) & (dd.pos > 0)]
    drift = pd.concat(drows).groupby("coin").coin_return.mean()
    dd["mkt"] = dd.pos * dd.coin.map(drift)
    out["book_pos_days_by_coin"] = dd.groupby("coin").agg(n=("book_return", "size"), book=("book_return", "mean"),
        coin_ret=("coin_return", "mean"), from_drift=("mkt", "mean"), pos=("pos", "mean"))
    out["book_pos_days_by_window"] = dd.groupby("w").agg(n=("book_return", "size"), book=("book_return", "mean"),
        coin_ret=("coin_return", "mean"))
    return out
