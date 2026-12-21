def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 20
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                rets.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(rets) if rets else np.nan
        usual = np.std(rets, ddof=1) if len(rets) > 1 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            vol = r.rolling(20).std()
            z = r / vol
            n = len(b)
            for t in range(22, n):
                zf = z.iloc[t - 2]
                if not np.isfinite(zf):
                    continue
                fwd = c.iloc[t + H] / c.iloc[t] - 1 if t + H < n else np.nan
                slide = (c.iloc[t] / c.iloc[t - 2] - 1) / vol.iloc[t - 2]
                rows.append(dict(coin=coin, win=w, t=t, cell=t // H, day=str(b["timestamp"].iloc[t])[:10],
                                 zf=zf, slide=slide, fwd=fwd, unus=fwd - drift[coin], usual=usual,
                                 trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t],
                                 wd=pd.Timestamp(b["timestamp"].iloc[t]).weekday(),
                                 alloc=b["postRebalance_current_allocation"].iloc[t]))
    df = pd.DataFrame(rows).dropna(subset=["fwd"])

    def summ(sub, sign=-1):
        if len(sub) == 0:
            return pd.Series(dict(n=0))
        sub = sub.sort_values("t").groupby(["coin", "win", "cell"]).head(1)
        v = sign * sub["unus"]
        d = (v - v.mean()).groupby(sub["day"]).sum()
        se = np.sqrt((d ** 2).sum()) / len(v)
        return pd.Series(dict(n=len(v), days=sub["day"].nunique(), mean_unus=v.mean(),
                              t=v.mean() / se if se > 0 else np.nan,
                              tot=(sign * sub["fwd"]).mean(), strength=(v / sub["usual"]).mean()))

    sharp = df["zf"] <= -2
    fail = df["slide"] < 0
    out = {}
    g = {}
    for name, m in [("sharp_fail", sharp & fail), ("sharp_rebound", sharp & ~fail),
                    ("noSharp_slideDeep", (df["zf"] > -1) & (df["slide"] < -1.5))]:
        for (tr, ag), sub in df[m].groupby(["trend", "agit"]):
            g[(name, tr, ag)] = summ(sub)
        g[(name, "all", "calm")] = summ(df[m & (df["agit"] == "calm")])
        g[(name, "all", "agitated")] = summ(df[m & (df["agit"] == "agitated")])
    out["short_signed_by_situation_regime"] = pd.DataFrame(g).T.round(4)

    # grading within sharp & fail calm: by slide depth and by fall size terciles
    s = df[sharp & fail].sort_values("t").groupby(["coin", "win", "cell"]).head(1).copy()
    gg = {}
    for col in ["slide", "zf"]:
        for agn in ["calm", "agitated"]:
            ss = s[s["agit"] == agn]
            if len(ss) > 10:
                q = pd.qcut(ss[col], 3, labels=False, duplicates="drop")
                for k, sub in ss.groupby(q):
                    gg[(col, agn, k)] = pd.Series(dict(n=len(sub), lo=sub[col].min(), hi=sub[col].max(),
                                                       short_unus=-sub["unus"].mean()))
                rr = stats.spearmanr(ss[col], -ss["unus"])
                gg[(col, agn, "spearman")] = pd.Series(dict(n=len(ss), lo=rr.correlation, hi=rr.pvalue, short_unus=np.nan))
    out["grading"] = pd.DataFrame(gg).T.round(4)

    # all bars: large-move continuation by agitation, both signs
    gr = {}
    for agn in ["calm", "agitated"]:
        for lab, m in [("z<=-2", df["zf"] <= -2), ("-2<z<2", df["zf"].abs() < 2), ("z>=2", df["zf"] >= 2)]:
            gr[(agn, lab)] = summ(df[m & (df["agit"] == agn)], sign=1)
    out["raw_unusual_after_z_day_lag2"] = pd.DataFrame(gr).T.round(4)

    # book daily by trend within calm, and weekday
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            d = d.copy()
            d["trend"] = b["regime_trend"].values[:len(d)] if len(b) == len(d) else np.nan
            d["agit"] = b["regime_agitation"].values[:len(d)] if len(b) == len(d) else np.nan
            d["pos"] = b["postRebalance_current_allocation"].shift(1).values[:len(d)] if len(b) == len(d) else np.nan
            dd.append(d)
    D = pd.concat(dd)
    D["trend_prev"] = D["trend"]
    act = D[D["pos"].abs() > 1e-6]
    out["book_on_position_days_by_trend"] = act.groupby("trend")["book_return"].agg(["count", "mean", "std"]).round(5)
    out["coin_return_on_short_days_by_trend"] = act.groupby("trend")["coin_return"].agg(["count", "mean"]).round(5)
    out["n_events_total"] = len(df)
    return out
