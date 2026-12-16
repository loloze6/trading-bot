def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        allret = {5: [], 10: [], 20: []}
        for w, df in wins.items():
            c = df["close"].values
            for h in (5, 10, 20):
                for i in range(0, len(c) - h, h):
                    allret[h].append(c[i + h] / c[i] - 1)
        drift[coin] = {h: (np.mean(v) if v else np.nan) for h, v in allret.items()}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; lo = df["low"]; hi = df["high"]
            lr = np.log(c).diff()
            low20 = lo.shift(1).rolling(20).min()
            high20 = hi.shift(1).rolling(20).max()
            vol20 = lr.rolling(20).std()
            brk = c < low20
            # days since previous break
            last = -10**9; since = []
            for i, b in enumerate(brk.values):
                since.append(i - last if last > -10**8 else np.nan)
                if b: last = i
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(df)),
                "rc": (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm"),
                "brk": brk, "since": since,
                "fromhigh": (c / high20 - 1) / vol20,
                "depth": (c / low20 - 1) / vol20,
                "r1": lr / vol20,
            })
            for h in (5, 10, 20):
                f = c.shift(-h) / c - 1
                d[f"u{h}"] = -(f - drift[coin][h])
                d[f"g{h}"] = d["pos"] % h == 0
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.rc]
    out = {}
    # robustness of fromhigh: by coin and by window, quintile spread sign
    for feat in ["fromhigh", "r1"]:
        for h in (5, 10):
            s = R[R[f"g{h}"]][["coin", "win", feat, f"u{h}"]].dropna().copy()
            s["low_half"] = s[feat] < s[feat].median()
            g = s.groupby(["coin", "low_half"])[f"u{h}"].mean().unstack()
            g["diff_low_minus_high"] = g[True] - g[False]
            g["n"] = s.groupby("coin").size()
            out[f"{feat} h{h} by coin (low half minus high half)"] = g.round(4)
            gw = s.groupby(["win", "low_half"])[f"u{h}"].mean().unstack()
            gw = gw[True] - gw[False]
            out[f"{feat} h{h} windows with diff>0 / with both"] = f"{(gw>0).sum()} / {gw.notna().sum()}"
            # day-clustered style: OLS slope t
            sl = stats.linregress(s[feat], s[f"u{h}"])
            out[f"{feat} h{h} slope, t, n"] = f"{sl.slope:.4f}, {sl.slope/sl.stderr:.2f}, {len(s)}"
    # on-theme: break bars in rising calm (all, not gridded, then first per 10 bars)
    B = R[R.brk].dropna(subset=["u10"])
    out["break bars rc: n, mean u5,u10,u20"] = f"{len(B)}, {B.u5.mean():.4f}, {B.u10.mean():.4f}, {B.u20.dropna().mean():.4f}"
    for feat in ["depth", "fromhigh", "since", "r1"]:
        s = B[[feat, "u10", "coin", "win"]].dropna()
        if len(s) > 10:
            rho, p = stats.spearmanr(s[feat], s["u10"])
            out[f"break bars: spearman {feat} vs u10 (overlapping, n)"] = f"{rho:.3f} p={p:.3f} n={len(s)}"
    out["break bars by window u10"] = B.groupby("win")["u10"].agg(["mean", "count"]).round(4)
    out["non-break rc grid10 mean u10"] = round(R[(~R.brk) & R.g10]["u10"].mean(), 4)
    return out
