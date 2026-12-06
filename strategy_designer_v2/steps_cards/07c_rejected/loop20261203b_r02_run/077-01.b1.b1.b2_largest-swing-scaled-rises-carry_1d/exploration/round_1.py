import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        # drift per horizon from grid on all windows
        for h in (3, 7, 14):
            pass
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(30).std()
            ssr = (c / c.shift(14) - 1) / (vol * np.sqrt(14))
            r5 = c / c.shift(5) - 1
            cc = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            pos = b["postRebalance_current_allocation"].astype(float)
            for h in (3, 7, 14):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                for i in idx:
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, fwd=fwd.iloc[i], ssr=ssr.iloc[i],
                                     cc=bool(cc.iloc[i]), pos=pos.iloc[i], r5=r5.iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["unus"] = df["fwd"] - df["drift"]
    out = {}
    cc = df[df.cc & df.ssr.notna()].copy()
    cc["q"] = cc.groupby("h")["ssr"].transform(lambda s: pd.qcut(s, 5, labels=False))
    def agg(g):
        return pd.Series(dict(n=len(g), ssr=g.ssr.mean(), unus=g.unus.mean(), fwd=g.fwd.mean(),
                              t=g.unus.mean() / (g.unus.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan))
    out["cc_by_h_quintile"] = cc.groupby(["h", "q"]).apply(agg)
    out["cc_corr_ssr_unus_by_h"] = cc.groupby("h").apply(lambda g: pd.Series(dict(
        n=len(g), rho=stats.spearmanr(g.ssr, g.unus)[0], p=stats.spearmanr(g.ssr, g.unus)[1])))
    c7 = cc[cc.h == 7]
    out["cc7_by_coin"] = c7.groupby("coin").apply(agg)
    out["cc7_by_year"] = c7.groupby("year").apply(agg)
    out["cc7_pos_vs_flat"] = c7.groupby(c7.pos > 0).apply(agg)
    c7b = c7.copy(); c7b["q5"] = pd.qcut(c7b.r5, 3, labels=False)
    out["cc7_ssr_sign_x_r5tercile"] = c7b.groupby([c7b.ssr > 0, "q5"]).apply(agg)
    allh = df[(df.h == 7) & df.ssr.notna()].copy()
    allh["q"] = pd.qcut(allh.ssr, 5, labels=False)
    out["all_regimes_h7_quintile"] = allh.groupby("q").apply(agg)
    # book days
    drows = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = bars[coin][w]
            last = b.groupby(pd.to_datetime(b["timestamp"]).dt.floor("D")).last()
            d = d.copy()
            d["cc"] = ((last["regime_trend"] == "choppy") & (last["regime_agitation"] == "calm")).shift(1).values
            d["pos"] = last["postRebalance_current_allocation"].shift(1).values
            d["coin"] = coin
            drows.append(d)
    dd = pd.concat(drows)
    dd = dd[dd.cc == True]
    out["book_days_cc"] = dd.groupby(dd.pos > 0).agg(n=("book_return", "size"),
        book=("book_return", "mean"), coin=("coin_return", "mean"))
    return out
