def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        grids = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - 3, 3)
            grids.append(c[idx + 3] / c[idx] - 1)
        g = np.concatenate(grids)
        drift3 = np.nanmean(g); usual3 = np.nanstd(g, ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c).diff()
            oth = [k for k in b.columns if k.startswith("other_close_")]
            olr = np.log(b[oth].astype(float)).diff()
            mkt3 = pd.concat([lr.rename("self"), olr], axis=1).mean(axis=1, skipna=True).rolling(3).sum()
            own3 = lr.rolling(3).sum()
            oth3 = olr.rolling(3).sum().mean(axis=1, skipna=True)
            gap = oth3 - own3
            br3 = np.sign(olr.rolling(3).sum()).mean(axis=1, skipna=True)
            sc = lambda x: x / x.abs().shift(1).rolling(60, min_periods=20).mean()
            fwd = c.shift(-3) / c - 1
            fwd_oth = (b[oth].astype(float).shift(-3) / b[oth].astype(float) - 1).mean(axis=1, skipna=True)
            idx = np.arange(0, len(b) - 3, 3)
            rows.append(pd.DataFrame({
                "coin": coin, "w": w,
                "wn": int(w[1:]),
                "ts": pd.to_datetime(b["timestamp"].iloc[idx]).dt.floor("D").values,
                "trend": b["regime_trend"].iloc[idx].values,
                "agit": b["regime_agitation"].iloc[idx].values,
                "mkt_s": sc(mkt3).iloc[idx].values, "gap_s": sc(gap).iloc[idx].values,
                "br3": br3.iloc[idx].values,
                "fwd": fwd.iloc[idx].values, "fwd_oth": fwd_oth.iloc[idx].values,
                "ex": fwd.iloc[idx].values - drift3, "usual": usual3}))
    D = pd.concat(rows, ignore_index=True).dropna(subset=["fwd", "mkt_s", "gap_s"])
    D["mkt_s"] = D["mkt_s"].clip(-2, 2); D["gap_s"] = D["gap_s"].clip(-2, 2)
    D["reg"] = D["trend"] + " " + D["agit"]

    def dayt(sub, col, y="ex"):
        v = (sub[col] * sub[y]).groupby(sub["ts"]).sum()
        if len(v) < 5: return np.nan, len(v)
        return round(v.mean() / (v.std(ddof=1) / np.sqrt(len(v))), 2), len(v)

    out = {}
    CC = D[D["reg"] == "choppy calm"].copy()
    # stability: by window halves and per coin
    CC["half"] = np.where(CC["wn"] <= 9, "w1-w9", "w10-w18")
    r = []
    for k, s in CC.groupby("half"):
        t, n = dayt(s, "gap_s"); r.append({"grp": k, "t": t, "days": n, "cases": len(s)})
    for k, s in CC.groupby("coin"):
        t, n = dayt(s, "gap_s"); r.append({"grp": k, "t": t, "days": n, "cases": len(s)})
    # sides: lagging up market (gap>0) vs lagging down market (gap<0)
    for k, s in [("gap>0 (lag behind rise)", CC[CC.gap_s > 0]), ("gap<0 (lag behind fall)", CC[CC.gap_s < 0])]:
        r.append({"grp": k, "t": None, "days": s["ts"].nunique(), "cases": len(s),
                  "mean_ex_signed%": round(100 * (np.sign(s.gap_s) * s.ex).mean(), 2),
                  "t_mean": round((np.sign(s.gap_s) * s.ex).mean() / ((np.sign(s.gap_s) * s.ex).std() / np.sqrt(len(s))), 2)})
    out["choppy calm gap stability"] = pd.DataFrame(r)
    CC["q"] = pd.qcut(CC["gap_s"], 5, labels=False, duplicates="drop")
    out["choppy calm gap quintile"] = CC.groupby("q").agg(gap=("gap_s", "mean"), ex_pct=("ex", lambda s: 100 * s.mean()),
                                                        rel_pct=("fwd", lambda s: 0), n=("ex", "size")).round(3)
    out["choppy calm gap quintile rel (coin minus others %)"] = (100 * (CC["fwd"] - CC["fwd_oth"])).groupby(CC["q"]).mean().round(2)
    out["choppy (all agit) gap t"] = str(dayt(D[D.trend == "choppy"], "gap_s"))
    out["calm (all trends) gap t"] = str(dayt(D[D.agit == "calm"], "gap_s"))
    # strength of size in choppy calm
    CC["strength"] = np.sign(CC.gap_s) * CC.ex / CC.usual
    out["choppy calm strength by |gap| tercile"] = CC.groupby(pd.qcut(CC.gap_s.abs(), 3, labels=False))["strength"].agg(["mean", "count"]).round(3)

    # rising: convexity of market move
    R = D[D.trend == "rising"].copy()
    R["q"] = pd.qcut(R["mkt_s"], 10, labels=False, duplicates="drop")
    out["rising mkt decile mean ex% / n"] = R.groupby("q").agg(mkt=("mkt_s", "mean"), ex=("ex", lambda s: 100 * s.mean()),
                                                              n=("ex", "size")).round(2)
    R["half"] = np.where(R["wn"] <= 9, "w1-w9", "w10-w18")
    top = R[R.mkt_s > R.mkt_s.quantile(0.8)]
    out["rising top-quintile mkt: ex% by half and agit"] = top.groupby(["half", "agit"])["ex"].agg(
        lambda s: f"{100*s.mean():.2f} t{s.mean()/(s.std()/np.sqrt(len(s))):.2f} n{len(s)} d{len(s)}")
    R["pos"] = R.mkt_s.clip(lower=0)
    out["rising positive-part mkt t (long only)"] = str(dayt(R, "pos"))
    out["rising positive-part by half"] = str([(k, dayt(s, "pos")) for k, s in R.groupby("half")])
    return out
