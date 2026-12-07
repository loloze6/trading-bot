def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    raw = "debug_info.components.high_cluster.last_history_value"
    rows = []
    for h in (3, 5, 10):
        for coin, wins in bars.items():
            g = []
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                for i in range(0, len(b) - h, h):
                    g.append(dict(coin=coin, win=w, h=h, ret=c[i + h] / c[i] - 1,
                        f=b["forecast"].iloc[i], raw=b[raw].iloc[i] if raw in b else np.nan,
                        tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                        day=pd.Timestamp(b["timestamp"].iloc[i]).floor("D")))
            g = pd.DataFrame(g)
            if len(g) == 0: continue
            g["ex"] = g["ret"] - g["ret"].mean()
            g["usd"] = g["ret"].std()
            rows.append(g)
    G = pd.concat(rows)
    G = G[(G.tr == "rising") & (G.ag == "calm")]
    out = {}
    summ = []
    for h in (3, 5, 10):
        d = G[G.h == h].dropna(subset=["raw", "f"]).copy()
        d["z"] = d.ex / d.usd
        s1 = stats.linregress(d.raw, d.ex)
        s2 = stats.linregress(d.raw, d.z)
        rho = stats.spearmanr(d.raw, d.ex)
        lo, hi = d.ex.quantile([0.05, 0.95])
        dw = d.assign(exw=d.ex.clip(lo, hi))
        s3 = stats.linregress(dw.raw, dw.exw)
        s4 = stats.linregress(d.f, d.z)
        summ.append(dict(h=h, n=len(d), t_raw=s1.slope / s1.stderr, t_raw_scaled=s2.slope / s2.stderr,
                         spearman=rho.correlation, sp_p=rho.pvalue, t_raw_winsor=s3.slope / s3.stderr,
                         t_fc_scaled=s4.slope / s4.stderr, share_raw0=(d.raw == 0).mean()))
    out["raw_count_tests"] = pd.DataFrame(summ)
    d = G[G.h == 5].dropna(subset=["raw"]).copy()
    d["z"] = d.ex / d.usd
    d["rb"] = pd.cut(d.raw, [-0.1, 0, 2, 4, 7, 21])
    out["h5_by_raw"] = d.groupby("rb").agg(n=("ex", "size"), mean=("ex", "mean"), median=("ex", "median"),
                                            mean_z=("z", "mean"), up_share=("ex", lambda x: (x > 0).mean()))
    out["h5_by_coin"] = d.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x),
        corr_raw=x.raw.corr(x.ex), mean_z=x.z.mean())))
    return out
