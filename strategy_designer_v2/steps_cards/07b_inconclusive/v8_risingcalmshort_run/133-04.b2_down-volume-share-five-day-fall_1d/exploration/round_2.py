def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [3, 5, 10]
    drift = {}
    rows = []
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            v = b["volume"].astype(float)
            dn = (c.diff() < 0).astype(float)
            share = (v * dn).rolling(10).sum() / v.rolling(10).sum()
            ret10 = c / c.shift(10) - 1
            fc = b["forecast"].astype(float)
            n = len(b)
            for h in H:
                for i in range(0, n - h, h):
                    if not (fc.iloc[i] < 0):
                        continue
                    r = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     share=share.iloc[i], afc=-fc.iloc[i], ret10=ret10.iloc[i],
                                     exfall=-(r - drift[(coin, h)])))
    df = pd.DataFrame(rows)
    out = {}
    def st(g):
        m = g.exfall.mean(); s = g.exfall.std(ddof=1)
        return pd.Series(dict(n=len(g), exfall=m, t=m / (s / np.sqrt(len(g))) if len(g) > 2 else np.nan,
                              wmean=(g.exfall * g.afc).sum() / g.afc.sum()))
    out["fc<0_by_h"] = df.groupby("h").apply(st)
    d5 = df[df.h == 5].copy()
    out["h5_corr"] = pd.Series(dict(corr_afc=d5[["afc", "exfall"]].corr().iloc[0, 1],
                                    corr_share=d5[["share", "exfall"]].corr().iloc[0, 1],
                                    corr_afc_share=d5[["afc", "share"]].corr().iloc[0, 1],
                                    corr_ret10=d5[["ret10", "exfall"]].corr().iloc[0, 1]))
    out["h5_by_afc_above_median"] = d5.groupby(d5.afc > d5.afc.median()).apply(st)
    out["h5_by_share_above_median"] = d5.groupby(d5.share > d5.share.median()).apply(st)
    d5["sq"] = pd.qcut(d5.share, 3, labels=False, duplicates="drop")
    out["h5_by_share_tercile"] = d5.groupby("sq").apply(lambda g: pd.concat([st(g), pd.Series(dict(share=g.share.mean()))]))
    d5["aq"] = pd.qcut(d5.afc, 3, labels=False, duplicates="drop")
    out["h5_by_afc_tercile"] = d5.groupby("aq").apply(lambda g: pd.concat([st(g), pd.Series(dict(afc=g.afc.mean()))]))
    d5["rq"] = pd.qcut(d5.ret10, 3, labels=False, duplicates="drop")
    out["h5_by_ret10_tercile"] = d5.groupby("rq").apply(lambda g: pd.concat([st(g), pd.Series(dict(ret10=g.ret10.mean()))]))
    out["h5_by_coin"] = d5.groupby("coin").apply(st)
    out["h5_by_window"] = d5.groupby("w").apply(st)
    d10 = df[df.h == 10].copy()
    out["h10_by_share_above_median"] = d10.groupby(d10.share > d10.share.median()).apply(st)
    # book on rising calm days, by coin
    br = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = bars[coin][w]
            lastb = b.groupby(b["timestamp"].astype(str).str[:10]).tail(1)
            rc = ((lastb["regime_trend"] == "rising") & (lastb["regime_agitation"] == "calm")).values
            pos = lastb["postRebalance_current_allocation"].astype(float).values
            dd = d.copy().reset_index(drop=True)
            if len(dd) != len(rc):
                continue
            nxt = dd["book_return"].shift(-1)
            for k in range(len(dd) - 1):
                if rc[k]:
                    br.append(dict(coin=coin, inpos=pos[k] != 0, bret=nxt.iloc[k], cret=dd["coin_return"].shift(-1).iloc[k]))
    bd = pd.DataFrame(br)
    out["book_rc_days_by_coin"] = bd.groupby("coin").apply(lambda g: pd.Series(dict(days=len(g), share_inpos=g.inpos.mean(),
        book_mean_bps=g.bret.mean() * 1e4, coin_mean_bps=g.cret.mean() * 1e4)))
    return out
