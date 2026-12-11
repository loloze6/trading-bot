def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; days = data["days"]
    H = 5
    # coin mean 5-bar return over all windows (grid)
    rows = []
    for coin, ws in bars.items():
        allg = []
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            for i in range(0, len(b) - H, H):
                allg.append(c[i+H]/c[i]-1)
        cm = np.mean(allg) if allg else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values
            vs = b.get("debug_info.components.vol_spell.last_history_value")
            nm = b.get("debug_info.components.near_mean.last_history_value")
            # recompute stretch: (close - sma20)/std of 1-bar returns *... use simple
            sma = pd.Series(c).rolling(20).mean().values
            sd = pd.Series(c).pct_change().rolling(20).std().values
            dist = (c/sma - 1)/sd
            vr = np.log(pd.Series(v).rolling(5).mean() / pd.Series(v).shift(5).rolling(30).mean()).values
            for i in range(0, len(b) - H, H):
                rows.append(dict(coin=coin, w=w, f=b["forecast"].iloc[i], pos=b["postRebalance_current_allocation"].iloc[i],
                    tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                    r=c[i+H]/c[i]-1, ex=c[i+H]/c[i]-1-cm, dist=dist[i], vr=vr[i],
                    year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    g = pd.DataFrame(rows)
    ris = g[g.tr == "rising"].copy()
    act = ris[ris.f > 0].copy()
    out = {}
    def summ(x):
        return pd.Series(dict(n=len(x), mean_ex=x.ex.mean(), t=x.ex.mean()/(x.ex.std()/np.sqrt(len(x))) if len(x)>2 else np.nan, mean_r=x.r.mean()))
    out["rising: forecast>0 vs 0"] = ris.groupby(ris.f > 0).apply(summ)
    act["fq"] = pd.qcut(act.f, 4, labels=False, duplicates="drop")
    out["active by forecast quartile"] = act.groupby("fq").apply(summ)
    ris2 = ris.dropna(subset=["dist", "vr"]).copy()
    ris2["dq"] = pd.qcut(ris2.dist, 4, labels=False)
    ris2["heavy"] = ris2.vr > 0
    out["rising: stretch quartile x heavy"] = ris2.groupby(["dq", "heavy"]).apply(summ)
    ris2["vq"] = pd.qcut(ris2.vr, 4, labels=False)
    out["rising: volume quartile"] = ris2.groupby("vq").apply(summ)
    out["active by agitation"] = act.groupby("ag").apply(summ)
    out["active by coin"] = act.groupby("coin").apply(summ)
    out["active by year"] = act.groupby("year").apply(summ)
    # book: daily, market rise part
    dr = []
    for coin, ws in days.items():
        for w, d in ws.items():
            b = bars[coin][w]
            pos = b.groupby(pd.to_datetime(b["timestamp"]).dt.floor("D"))["postRebalance_current_allocation"].last()
            d = d.copy(); d["day"] = pd.to_datetime(d["day"])
            d["pos_prev"] = d["day"].map(pos).shift(1)
            d["coin"] = coin; d["w"] = w
            dr.append(d)
    D = pd.concat(dr)
    cmd = D.groupby("coin").coin_return.mean()
    D["mkt"] = D.pos_prev * D.coin.map(cmd)
    D["timing"] = D.pos_prev * D.coin_return - D.mkt
    out["book daily: mean book_ret, market part, timing (bps)"] = pd.Series(dict(
        book=D.book_return.mean()*1e4, market=D.mkt.mean()*1e4, timing=D.timing.mean()*1e4))
    D["year"] = D["day"].dt.year
    out["book by year (bps sum)"] = D.groupby("year")[["book_return", "mkt", "timing"]].sum()*1e4
    out["book by coin (bps sum)"] = D.groupby("coin")[["book_return", "mkt", "timing"]].sum()*1e4
    return out
