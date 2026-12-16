def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    coin_mean_h = {}
    for coin, wins in data["bars"].items():
        hr = {h: [] for h in (1, 3, 5, 10)}
        for w, b in wins.items():
            c = b["close"].values
            for h in hr:
                idx = np.arange(0, len(c) - h, h)
                hr[h].extend(list(c[idx + h] / c[idx] - 1))
        coin_mean_h[coin] = {h: np.mean(v) for h, v in hr.items()}
    grid = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            v = b["volume"].values.astype(float)
            r = pd.Series(c).pct_change().values
            up = np.where(r > 0, v, np.nan); dn = np.where(r < 0, v, np.nan)
            mu = pd.Series(up).rolling(20, min_periods=5).mean().values
            md = pd.Series(dn).rolling(20, min_periods=5).mean().values
            raw = np.log(mu / md)
            usual = pd.Series(raw).shift(1).rolling(60, min_periods=30).mean().values
            # up-volume share over 20 days
            sh = (pd.Series(np.where(r > 0, v, 0)).rolling(20).sum() / pd.Series(v).rolling(20).sum()).values
            ret20 = c / pd.Series(c).shift(20).values - 1
            vnorm = v / pd.Series(v).rolling(60, min_periods=30).mean().values
            reg = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            for h in (1, 3, 5, 10):
                for t in range(0, len(b) - h, h):
                    if reg[t]:
                        grid.append(dict(coin=coin, w=w, h=h, day=day[t], fc=b["forecast"].iloc[t],
                                         ex=c[t + h] / c[t] - 1 - coin_mean_h[coin][h],
                                         raw=raw[t], dev=raw[t] - usual[t], sh=sh[t], ret20=ret20[t],
                                         vn=vnorm[t]))
    g = pd.DataFrame(grid)

    def clt(x, col):
        x = x.dropna(subset=[col, "ex"])
        if len(x) < 20:
            return (np.nan, np.nan, len(x))
        X = x[col].values; X = X - X.mean(); y = x.ex.values
        b = (X * y).sum() / (X * X).sum()
        e = y - y.mean() - b * X
        sc = pd.Series(X * e).groupby(x.day.values).sum()
        se = np.sqrt((sc ** 2).sum()) / (X * X).sum()
        return (b, b / se, len(x))
    res = []
    for h in (1, 3, 5, 10):
        x = g[g.h == h]
        for col in ("fc", "raw", "dev", "sh", "ret20", "vn"):
            b, t, n = clt(x, col)
            res.append(dict(h=h, var=col, slope=b, t_day=t, n=n))
    out["slopes_all_regime_cases"] = pd.DataFrame(res).pivot(index="var", columns="h", values="t_day")
    x = g[g.h == 5].dropna(subset=["raw", "ret20"]).copy()
    # partial: lean residual on ret20
    bb = np.polyfit(x.ret20, x.raw, 1)
    x["raw_res"] = x.raw - np.polyval(bb, x.ret20)
    out["h5_raw_resid_on_ret20"] = pd.Series(clt(x, "raw_res"), index=["slope", "t_day", "n"])
    out["corr_raw_ret20"] = float(np.corrcoef(x.raw, x.ret20)[0, 1])
    for col in ("raw", "sh", "ret20"):
        y = x.copy(); y["q"] = pd.qcut(y[col], 5, labels=False, duplicates="drop")
        out[f"h5_{col}_quintiles"] = y.groupby("q").agg(n=("ex", "size"), ex_pct=("ex", lambda s: s.mean() * 100),
                                                        mid=(col, "median"))
    x1 = g[g.h == 1].dropna(subset=["raw"]).copy()
    x1["q"] = pd.qcut(x1.raw, 5, labels=False, duplicates="drop")
    out["h1_raw_quintiles"] = x1.groupby("q").agg(n=("ex", "size"), ex_bps=("ex", lambda s: s.mean() * 1e4))
    x5 = g[g.h == 5].copy(); x5["top"] = x5.fc > 0
    out["h5_fc_pos_by_coin"] = x5.groupby(["coin", "top"]).ex.agg(["size", "mean"]).unstack()
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t):
                tt = t.copy(); tt["coin"] = coin; tr.append(tt)
    T = pd.concat(tr)
    s = T.net_profit_loss_percent.sort_values(ascending=False)
    out["trades"] = pd.Series(dict(n=len(T), mean=T.net_profit_loss_percent.mean(), median=s.median(),
                                   win=(s > 0).mean(), top5_share=s.head(5).sum() / s.sum(),
                                   top10_share=s.head(10).sum() / s.sum(), mean_days=T.duration_minutes.mean() / 1440))
    return out
