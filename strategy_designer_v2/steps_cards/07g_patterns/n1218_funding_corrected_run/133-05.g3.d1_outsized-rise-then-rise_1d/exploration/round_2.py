def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=20).std()
            z = r1 / sd20
            ts = pd.to_datetime(b["timestamp"])
            vol = b["volume"].astype(float)
            vrel = vol / vol.rolling(20, min_periods=20).mean().shift(1)
            clpos = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            rngz = ((b["high"] - b["low"]) / c) / ((b["high"] - b["low"]) / c).rolling(20, min_periods=20).mean().shift(1)
            idx = np.arange(len(b))
            d = pd.DataFrame({"coin": coin, "w": w, "z": z, "vrel": vrel, "clpos": clpos, "rngz": rngz,
                              "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                              "wd": ts.dt.weekday, "day": ts.dt.floor("D"), "idx": idx})
            for h in (1, 3, 5):
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["reg"] = D["trend"] + "_" + D["agit"]
    out = {}
    def summ(g, col):
        x = g[col].dropna()
        gg = g.loc[x.index]
        dd = gg.groupby("day")[col].sum()
        t = dd.mean() / (dd.std() / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series({"n": len(x), "mean%": x.mean() * 100, "t_day": t})
    for h in (1, 3):
        G = D[(D.idx % h) == 0].copy()
        drift = G.groupby("coin")[f"f{h}"].mean()
        G["u"] = G[f"f{h}"] - G["coin"].map(drift)
        G["zbin"] = pd.cut(G["z"], [-99, -2, -1, 0, 1, 2, 99])
        out[f"h{h}_by_z"] = G.groupby("zbin").apply(lambda g: summ(g, "u"))
        out[f"h{h}_by_relvol"] = G.groupby(pd.qcut(G["vrel"], 5, duplicates="drop")).apply(lambda g: summ(g, "u"))
        out[f"h{h}_by_closepos"] = G.groupby(pd.cut(G["clpos"], [0, .2, .4, .6, .8, 1], include_lowest=True)).apply(lambda g: summ(g, "u"))
        out[f"h{h}_by_weekday"] = G.groupby("wd").apply(lambda g: summ(g, "u"))
        out[f"h{h}_by_regime"] = G.groupby("reg").apply(lambda g: summ(g, "u"))
    # robustness of round-1 cells on 5-day horizon with all 5 grid offsets
    res = []
    for off in range(5):
        G = D[(D.idx % 5) == off].copy()
        drift = G.groupby("coin")["f5"].mean()
        G["u"] = G["f5"] - G["coin"].map(drift)
        for name, m in {"choppyunk_down": (G.reg == "choppy_unknown") & (G.z < -1),
                        "risingcalm_down": (G.reg == "rising_calm") & (G.z < -1),
                        "fallingcalm_down": (G.reg == "falling_calm") & (G.z < -1),
                        "z_gt2": G.z > 2, "relvol_top": G.vrel > G.vrel.quantile(0.8)}.items():
            s = summ(G[m], "u")
            res.append({"off": off, "cell": name, **s.to_dict()})
    out["robust_5d_offsets"] = pd.DataFrame(res).pivot(index="cell", columns="off", values="t_day")
    out["robust_5d_mean"] = pd.DataFrame(res).pivot(index="cell", columns="off", values="mean%")
    return out
