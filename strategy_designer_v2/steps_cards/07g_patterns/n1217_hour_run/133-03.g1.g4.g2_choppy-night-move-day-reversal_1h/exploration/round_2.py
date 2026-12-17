def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        v24 = []; v72 = []
        for w, df in wins.items():
            c = df["close"].values
            i = np.arange(0, len(c) - 24, 24); v24.append(c[i + 24] / c[i] - 1)
            i = np.arange(0, len(c) - 72, 72); v72.append(c[i + 72] / c[i] - 1)
        drift[coin] = (np.concatenate(v24).mean(), np.concatenate(v72).mean())
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df[["timestamp", "close", "volume", "regime_trend", "regime_agitation"]].copy().reset_index(drop=True)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            d["hclose"] = (ts.dt.hour + 1) % 24
            c = d["close"]
            r4 = c / c.shift(4) - 1
            d["m4"] = r4 / r4.abs().rolling(720, min_periods=360).mean()
            r8 = c / c.shift(8) - 1
            d["m8"] = r8 / r8.abs().rolling(720, min_periods=360).mean()
            v4 = d["volume"].rolling(4).sum()
            d["vrel"] = v4 / v4.rolling(720, min_periods=360).mean()
            d["ex24"] = c.shift(-24) / c - 1 - drift[coin][0]
            d["ex72"] = c.shift(-72) / c - 1 - drift[coin][1]
            d["day"] = (ts - pd.Timedelta(hours=1)).dt.floor("D").astype("int64")
            d["coin"] = coin; d["win"] = w
            rows.append(d[d["hclose"] == 3])
    N = pd.concat(rows, ignore_index=True).dropna(subset=["m4", "m8", "ex24"])

    def st(sub, x, y):
        sub = sub.dropna(subset=[x, y])
        X = -sub[x].values; Y = sub[y].values
        Xc = X - X.mean(); Yc = Y - Y.mean()
        b = (Xc * Yc).sum() / (Xc ** 2).sum()
        e = Yc - b * Xc
        g = pd.Series(Xc * e).groupby(sub["day"].values).sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / (Xc ** 2).sum()
        rv = -np.sign(sub[x]) * sub[y]
        rg = rv.groupby(sub["day"].values).sum()
        tm = rg.mean() / (rg.std(ddof=1) / np.sqrt(len(rg))) * 1.0
        return pd.Series({"n": len(sub), "slope_bps": b * 1e4, "t": b / se, "rev_bps": rv.mean() * 1e4})

    out = {}
    ch = N[N["regime_trend"] == "choppy"]
    out["choppy_m4_vs_m8_24_72"] = pd.DataFrame({
        "m4_24": st(ch, "m4", "ex24"), "m4_72": st(ch, "m4", "ex72"),
        "m8_24": st(ch, "m8", "ex24"), "m8_72": st(ch, "m8", "ex72")}).T
    ch = ch.copy(); ch["q"] = pd.qcut(ch["m4"].abs(), 10, labels=False)
    out["choppy_rev_by_size_decile"] = ch.groupby("q").apply(lambda s: pd.Series({
        "absm": s["m4"].abs().mean(), "rev24_bps": (-np.sign(s["m4"]) * s["ex24"]).mean() * 1e4,
        "rev72_bps": (-np.sign(s["m4"]) * s["ex72"]).mean() * 1e4, "n": len(s)}))
    # volume: move made on low relative volume
    ch["vq"] = pd.qcut(ch["vrel"], 3, labels=["lowvol", "mid", "highvol"])
    out["choppy_by_volume_tercile"] = ch.groupby("vq").apply(lambda s: st(s, "m4", "ex24"))
    ch["mv"] = ch["m4"] / ch["vrel"]
    out["choppy_move_per_volume"] = pd.DataFrame({"m_over_vol": st(ch, "mv", "ex24")}).T
    # falling regime, night
    fa = N[N["regime_trend"] == "falling"]
    out["falling_night"] = pd.DataFrame({"24": st(fa, "m4", "ex24"), "72": st(fa, "m4", "ex72"),
                                         "m8_24": st(fa, "m8", "ex24")}).T
    out["falling_by_agitation"] = fa.groupby("regime_agitation").apply(lambda s: st(s, "m4", "ex24"))
    # all regimes by coin, night m4 24
    out["by_coin_choppy"] = N[N["regime_trend"] == "choppy"].groupby("coin").apply(lambda s: st(s, "m4", "ex24"))
    # big moves only, all regimes, 72h
    big = N[N["m4"].abs() > N["m4"].abs().quantile(0.8)]
    out["big_all_by_trend_72"] = big.groupby("regime_trend").apply(lambda s: st(s, "m4", "ex72"))
    return out
