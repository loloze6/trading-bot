def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [24, 48, 120]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = (np.mean(rs), np.std(rs))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            v = b["volume"].astype(float)
            sv = v.rolling(24).sum()
            top2 = v.rolling(24).apply(lambda x: np.sort(x)[-2:].sum(), raw=True)
            share = (top2 / sv).values
            r24 = b["close"].pct_change(24).values
            vol24 = sv.values
            vol24rel = (sv / sv.rolling(24*30, min_periods=24*10).mean()).values
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                for i in range(24, len(c) - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, share=share[i], r24=r24[i],
                                     vrel=vol24rel[i], fwd=c[i + h] / c[i] - 1,
                                     day=ts.iloc[i].floor("D"), year=ts.iloc[i].year,
                                     trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["share", "r24", "fwd"])
    df["dr"] = [drift[(a, h)][0] for a, h in zip(df.coin, df.h)]
    df["sd"] = [drift[(a, h)][1] for a, h in zip(df.coin, df.h)]
    df["unus"] = df.fwd - df.dr
    df["cont"] = np.sign(df.r24) * df.unus  # continuation in the direction of the day's move
    df["z24"] = df.r24 / (df.sd * np.sqrt(24 / df.h))
    df["shq"] = pd.qcut(df.share, 4, labels=["s1low", "s2", "s3", "s4high"])
    df["mag"] = pd.qcut(df.z24.abs(), 3, labels=["small", "mid", "large"])
    df["dirn"] = np.where(df.r24 > 0, "up", "down")

    def tcl(g):
        d = g.groupby("day")["cont"].apply(lambda x: (x - g["cont"].mean()).sum())
        G = len(d); se = np.sqrt((d**2).sum() * G / (G - 1)) / len(g)
        return pd.Series(dict(n=len(g), days=G, mean_cont_pct=100 * g["cont"].mean(), t=g["cont"].mean() / se if se > 0 else np.nan))

    out = {}
    out["share_quartile_edges"] = pd.Series(df.share.quantile([0.25, 0.5, 0.75]).values)
    for h in H:
        d = df[df.h == h]
        out[f"h{h}_dir_x_share (cont=+ means move continues)"] = d.groupby(["dirn", "shq"]).apply(tcl)
    d = df[(df.h == 48)]
    out["h48_up_large_mag_x_share"] = d[d.mag == "large"].groupby(["dirn", "shq"]).apply(tcl)
    out["h48_up_share>=0.5_by_trend"] = d[(d.r24 > 0) & (d.share >= 0.5)].groupby("trend").apply(tcl)
    out["h48_all_by_trend_dir"] = d.groupby(["trend", "dirn"]).apply(tcl)
    out["h48_up_share>=0.5_by_coin"] = d[(d.r24 > 0) & (d.share >= 0.5)].groupby("coin").apply(tcl)
    # regression: cont on |z24|, share, vrel
    dd = d.dropna(subset=["vrel"])
    X = np.column_stack([np.ones(len(dd)), dd.z24.abs(), (dd.share - dd.share.mean()), np.log(dd.vrel), (dd.share - dd.share.mean()) * dd.z24.abs()])
    y = dd.cont.values / dd.sd.values
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ beta
    s2 = (res**2).sum() / (len(y) - X.shape[1])
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["h48_reg_cont_strength"] = pd.DataFrame(dict(beta=beta, t=beta / se), index=["const", "absz24", "share", "logvrel", "share_x_absz"])
    out["n_h48"] = len(dd)
    return out
