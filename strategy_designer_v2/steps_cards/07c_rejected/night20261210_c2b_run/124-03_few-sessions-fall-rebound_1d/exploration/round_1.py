def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allret = {h: [] for h in (1, 3, 5, 10, 20)}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            for h in allret:
                for i in range(0, n - h, h):
                    allret[h].append(c[i + h] / c[i] - 1)
            r = pd.Series(c).pct_change().values
            for i in range(10, n, 5):
                tr = b.loc[i, "regime_trend"]; ag = b.loc[i, "regime_agitation"]
                if not (tr == "falling" and ag == "agitated"):
                    continue
                net = c[i] / c[i - 10] - 1
                dr = r[i - 9:i + 1]
                drops = np.sort(dr[dr < 0])
                logfall = np.log(c[i] / c[i - 10])
                share = np.nan
                if net < 0:
                    top2 = -np.log1p(drops[:2]).sum() if len(drops) else 0
                    share = top2 / (-logfall)
                vol = np.nanstd(r[max(1, i - 60):i + 1])
                maxdrop = drops[0] if len(drops) else 0
                lastday = r[i]
                last2 = c[i] / c[i - 2] - 1
                row = dict(coin=coin, w=w, net10=net, share=share, vol=vol,
                           maxdrop_z=maxdrop / vol if vol > 0 else np.nan,
                           last2=last2, fc=b.loc[i, "forecast"],
                           year=pd.Timestamp(b.loc[i, "timestamp"]).year)
                for h in (1, 3, 5, 10, 20):
                    row[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(row)
        drift[coin] = {h: np.mean(v) for h, v in allret.items()}
    df = pd.DataFrame(rows)
    for h in (1, 3, 5, 10, 20):
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(lambda k: drift[k][h])
    out = {}
    out["n regime grid"] = len(df)
    fall = df[df.net10 < 0].copy()
    out["n falls"] = len(fall)
    def summ(g):
        d = {}
        for h in (1, 3, 5, 10, 20):
            x = g[f"x{h}"].dropna()
            d[f"m{h}"] = x.mean(); d[f"t{h}"] = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
        d["n"] = len(g)
        return pd.Series(d)
    out["all regime grid"] = summ(df)
    out["up10 vs down10"] = df.groupby(df.net10 < 0).apply(summ)
    fall["share_q"] = pd.qcut(fall.share.clip(upper=5), 3, labels=["low", "mid", "high"])
    out["by share tercile"] = fall.groupby("share_q").apply(summ)
    fall["depth_q"] = pd.qcut(fall.net10, 3, labels=["deep", "mid", "shallow"])
    out["by depth tercile"] = fall.groupby("depth_q").apply(summ)
    out["depth x share mean x5"] = fall.pivot_table(index="depth_q", columns="share_q", values="x5", aggfunc="mean")
    out["depth x share n"] = fall.pivot_table(index="depth_q", columns="share_q", values="x5", aggfunc="count")
    fall["mdz_q"] = pd.qcut(fall.maxdrop_z, 3, labels=["mild", "mid", "violent"])
    out["by maxdrop z tercile"] = fall.groupby("mdz_q").apply(summ)
    fall["last2_q"] = pd.qcut(fall.last2, 3, labels=["fell", "mid", "rose"])
    out["by last2 tercile"] = fall.groupby("last2_q").apply(summ)
    out["by coin x5"] = fall.groupby("coin").apply(summ)[["m5", "t5", "n"]]
    out["by year x5"] = fall.groupby("year").apply(summ)[["m5", "t5", "n", "m10", "t10"]]
    cors = {}
    for v in ["share", "net10", "maxdrop_z", "last2"]:
        for h in (1, 3, 5, 10, 20):
            s = fall[[v, f"x{h}"]].dropna()
            rr, p = stats.spearmanr(s[v].clip(upper=5) if v == "share" else s[v], s[f"x{h}"])
            cors[(v, h)] = rr
    out["spearman (falls)"] = pd.Series(cors).unstack()
    return out
