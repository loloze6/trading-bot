def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r = c / c.shift(1) - 1
            up = (r > 0).astype(float); dn = (r < 0).astype(float)
            mu = (v * up).rolling(20).sum() / up.rolling(20).sum()
            md = (v * dn).rolling(20).sum() / dn.rolling(20).sum()
            b["lr"] = np.log(mu / md)
            b["share"] = (v * up).rolling(20).sum() / v.rolling(20).sum()
            b["upfrac"] = up.rolling(20).mean()
            b["p20"] = c / c.shift(20) - 1
            b["vrel"] = np.log(v.rolling(20).mean() / v.rolling(120, min_periods=60).mean())
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["trend"] = b["regime_trend"]; b["agit"] = b["regime_agitation"]
            b["coin"] = coin; b["win"] = w; b["i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["coin","win","i","year","lr","share","upfrac","p20","vrel","f1","f3","f5","f10","rc","trend","agit","forecast"]])
    B = pd.concat(rows, ignore_index=True)

    def ols(G, cols, y="ex"):
        G = G.dropna(subset=cols + [y])
        X = np.column_stack([np.ones(len(G))] + [G[c].values for c in cols])
        yy = G[y].values
        beta, *_ = np.linalg.lstsq(X, yy, rcond=None)
        res = yy - X @ beta
        s2 = res @ res / (len(yy) - X.shape[1])
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        d = {"n": len(yy)}
        for k, cname in enumerate(cols):
            d["t_" + cname] = beta[k+1] / se[k+1]
        return d

    def grid(h, mask=None):
        G = B[(B["i"] % h == 0) & B[f"f{h}"].notna()].copy()
        cm = G.groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(cm)
        return G if mask is None else G[mask(G)]

    rs = []
    for h in (1, 3, 5, 10):
        G = grid(h, lambda g: g["rc"])
        d = {"h": h}
        d.update({k + "_alone": v for k, v in ols(G, ["lr"]).items()})
        d.update(ols(G, ["lr", "p20", "upfrac", "vrel"]))
        d["t_share_alone"] = ols(G, ["share"])["t_share"]
        rs.append(d)
    out["rc_multi"] = pd.DataFrame(rs)

    # same raw ratio in other regimes, 5d grid
    G5 = grid(5)
    G5["reg"] = G5["trend"] + " " + G5["agit"]
    out["by_regime_5d"] = pd.DataFrame({k: ols(g, ["lr"]) for k, g in G5.groupby("reg") if len(g.dropna(subset=["lr"])) > 40}).T
    G1 = grid(1); G1["reg"] = G1["trend"] + " " + G1["agit"]
    out["by_regime_1d"] = pd.DataFrame({k: ols(g, ["lr"]) for k, g in G1.groupby("reg") if len(g.dropna(subset=["lr"])) > 40}).T

    # per coin and per year, rising calm, 1d grid
    R1 = grid(1, lambda g: g["rc"])
    out["coin_1d"] = pd.DataFrame({k: ols(g, ["lr"]) for k, g in R1.groupby("coin") if len(g.dropna(subset=["lr"])) > 20}).T
    out["year_1d"] = pd.DataFrame({k: ols(g, ["lr"]) for k, g in R1.groupby("year") if len(g.dropna(subset=["lr"])) > 20}).T
    # quintiles of lr in rc, 3d grid, with day-grouped excess
    R3 = grid(3, lambda g: g["rc"]).dropna(subset=["lr"]).copy()
    R3["q"] = pd.qcut(R3["lr"], 5, labels=False)
    out["lr_quint_3d"] = R3.groupby("q").agg(n=("ex","size"), lr=("lr","mean"), ex_pct=("ex", lambda x: x.mean()*100),
        p20=("p20","mean"), upfrac=("upfrac","mean"))
    return out
