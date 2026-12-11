def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            hi3 = h.rolling(3).max(); lo3 = l.rolling(3).min()
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "reg": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                               "z1": r1 / sd30,
                               "z3": (c / c.shift(3) - 1) / (sd30 * np.sqrt(3)),
                               "loc1": (c - l) / (h - l),
                               "loc3": (c - lo3) / (hi3 - lo3),
                               "wick": (h - np.maximum(c, o)) / (sd30 * c),
                               "dd20": c / c.rolling(20, min_periods=10).max() - 1,
                               "vr": volume_ratio(b)})
            for k in [1, 3, 5]:
                df[f"f{k}"] = c.shift(-k) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # regime baseline per horizon (non-overlapping grid), all regime bars
    base = []
    for k in [1, 3, 5]:
        g = d[(d.pos % k == 0) & d.reg].dropna(subset=[f"f{k}"])
        x = g[f"f{k}"]
        base.append([k, len(g), x.mean() * 100, x.mean() / (x.std() / np.sqrt(len(x)))])
    out["regime_all_bars_fwd%"] = pd.DataFrame(base, columns=["h", "n", "mean%", "t"]).round(3)

    def cmean(x, days):
        m = x.mean()
        dev = pd.Series((x - m).values, index=days.values).groupby(level=0).sum()
        se = np.sqrt((dev ** 2).sum()) / len(x)
        return round(m * 100, 3), round(m / se, 2) if se > 0 else np.nan, len(x)

    res = []
    for k in [1, 3, 5]:
        g = d[(d.pos % k == 0) & d.reg].dropna(subset=[f"f{k}", "z3", "loc1", "loc3"]).copy()
        g["sh"] = -g[f"f{k}"]
        up = g[g.z3 > 0]
        dn = g[g.z3 <= 0]
        res.append([k, "z3>0", *cmean(up.sh, up.day)])
        res.append([k, "z3<=0", *cmean(dn.sh, dn.day)])
        for nm, cond in [("up&loc1<0.5", up.loc1 < 0.5), ("up&loc1>=0.5", up.loc1 >= 0.5),
                         ("up&loc3<0.6", up.loc3 < 0.6), ("up&loc3>=0.6", up.loc3 >= 0.6),
                         ("up&dd20<-0.15", up.dd20 < -0.15), ("up&dd20>=-0.15", up.dd20 >= -0.15),
                         ("up&wick>0.5", up.wick > 0.5), ("up&wick<=0.5", up.wick <= 0.5),
                         ("up&vr>1.3", up.vr > 1.3), ("up&vr<=1.3", up.vr <= 1.3)]:
            s = up[cond.fillna(False)]
            if len(s) > 4:
                res.append([k, nm, *cmean(s.sh, s.day)])
        rho_w = stats.spearmanr(up.wick, up.sh, nan_policy="omit")[0]
        rho_l = stats.spearmanr(1 - up.loc1, up.sh, nan_policy="omit")[0]
        rho_d = stats.spearmanr(-up.dd20, up.sh, nan_policy="omit")[0]
        res.append([k, f"rho wick {rho_w:.3f} lowclose {rho_l:.3f} depth {rho_d:.3f}", np.nan, np.nan, len(up)])
    out["short_raw_by_condition"] = pd.DataFrame(res, columns=["h", "group", "short%", "t", "n"])
    g = d[d.reg & (d.z3 > 0)].dropna(subset=["f3"]).copy()
    g["sh"] = -g["f3"]
    g["q"] = pd.qcut(g.z3, 4, labels=False)
    out["z3_quartile_short_h3_allbars%"] = g.groupby("q")["sh"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 100).round(3)
    g["qw"] = pd.qcut(g.wick.rank(method="first"), 4, labels=False)
    out["wick_quartile_short_h3_allbars%"] = g.groupby("qw")["sh"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 100).round(3)
    out["regime_bars_by_coin_year"] = d[d.reg].groupby(["coin"])["year"].agg(["count", "min", "max"])
    return out


def volume_ratio(b):
    v = b["volume"].astype(float)
    return v / v.rolling(20, min_periods=10).mean()
