def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    raw = "debug_info.components.high_cluster.last_history_value"
    out = {}
    rows = []
    for h in (5, 10, 20):
        for coin, wins in bars.items():
            grid_all = []
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                for i in range(0, len(b) - h, h):
                    r = c[i + h] / c[i] - 1
                    grid_all.append(dict(coin=coin, win=w, h=h, ret=r,
                        f=b["forecast"].iloc[i], raw=b[raw].iloc[i] if raw in b else np.nan,
                        tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                        year=pd.Timestamp(b["timestamp"].iloc[i]).year))
            g = pd.DataFrame(grid_all)
            if len(g) == 0: continue
            g["ex"] = g["ret"] - g["ret"].mean()
            rows.append(g)
    G = pd.concat(rows)
    G["rc"] = (G.tr == "rising") & (G.ag == "calm")
    summ = []
    for h in (5, 10, 20):
        d = G[(G.h == h) & G.rc].dropna(subset=["f"])
        s = stats.linregress(d.f, d.ex)
        pos = d[d.f > 0]; zero = d[d.f <= 0]
        summ.append(dict(h=h, n=len(d), slope=s.slope, t=s.slope / s.stderr,
            mean_pos=pos.ex.mean(), n_pos=len(pos), mean_zero=zero.ex.mean(), n_zero=len(zero),
            welch_t=stats.ttest_ind(pos.ex, zero.ex, equal_var=False).statistic))
    out["by_horizon_rising_calm"] = pd.DataFrame(summ)
    d = G[(G.h == 10) & G.rc].dropna(subset=["f"]).copy()
    d["fb"] = pd.cut(d.f, [-0.1, 0, 5, 10, 15, 21])
    out["h10_by_forecast_bucket"] = d.groupby("fb").ex.agg(["count", "mean", "median", "std"])
    d["rb"] = pd.cut(d.raw, [-0.1, 0, 2, 4, 7, 21])
    out["h10_by_raw_count"] = d.groupby("rb").ex.agg(["count", "mean", "median"])
    def tstat(x):
        return x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
    out["h10_by_coin"] = d.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), npos=(x.f > 0).sum(),
        mean_pos=x[x.f > 0].ex.mean(), mean_zero=x[x.f <= 0].ex.mean(), corr=x.f.corr(x.ex))))
    out["h10_by_year"] = d.groupby("year").apply(lambda x: pd.Series(dict(n=len(x), npos=(x.f > 0).sum(),
        mean_pos=x[x.f > 0].ex.mean(), mean_zero=x[x.f <= 0].ex.mean(), corr=x.f.corr(x.ex))))
    # other regimes, same signal (raw count where recorded only in regime; use forecast unavailable outside) -> report regime mix
    out["grid_counts_by_regime_h10"] = G[G.h == 10].groupby(["tr", "ag"]).size()
    return out
