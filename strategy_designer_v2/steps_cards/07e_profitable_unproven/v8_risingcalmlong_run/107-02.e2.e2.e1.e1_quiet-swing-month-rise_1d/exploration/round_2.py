def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy().reset_index(drop=True)
            b["coin"] = c; b["win"] = w; b["i"] = np.arange(len(b))
            r = b["close"].pct_change()
            b["ret1"] = b["close"].shift(-1)/b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["inreg"] = (b["regime_trend"]=="rising") & (b["regime_agitation"]=="calm")
            b["sr"] = b["debug_info.components.swing_ratio.last_history_value"]
            b["pp_sr"] = b["debug_info.components.swing_ratio.post_pipeline_value"]
            b["pp_off"] = b["debug_info.components.offset.post_pipeline_value"]
            b["past20"] = b["close"]/b["close"].shift(20) - 1
            b["up20"] = (r > 0).astype(float).rolling(20).mean()
            b["vol20"] = r.rolling(20).std()
            b["vol60"] = r.rolling(60).std()
            b["f20"] = b["close"].shift(-20)/b["close"] - 1
            b["f10"] = b["close"].shift(-10)/b["close"] - 1
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out = {}
    R = B[B["inreg"]]
    out["pipeline values in regime"] = R[["pp_sr","pp_off","forecast","sr","pos","sizing_realised_vol"]].describe().T
    # daily book: does position size (vol target) time returns?
    cm = B.groupby("coin")["ret1"].mean()
    R = R[R["ret1"].notna()].copy()
    R["ex1"] = R["ret1"] - R["coin"].map(cm)
    R["pq"] = R.groupby("coin")["pos"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
    out["daily excess by pos tercile within coin"] = R.groupby("pq").agg(n=("ex1","size"), pos=("pos","mean"), ex_bps=("ex1", lambda s: s.mean()*1e4), vol20=("vol20","mean"))
    # all 20 grid offsets, 20d horizon, excess return on sr, past20, up20 - pooled with offset-averaged t
    res = []
    for h, fc in ((20,"f20"),(10,"f10")):
        cmh = B[(B["i"] % h == 0) & B[fc].notna()].groupby("coin")[fc].mean()
        for off in range(h):
            G = B[((B["i"] - off) % h == 0) & (B["i"] >= off) & B["inreg"] & B[fc].notna()].dropna(subset=["sr","past20","up20"]).copy()
            G["ex"] = G[fc] - G["coin"].map(cmh)
            if len(G) < 15: continue
            X = np.column_stack([np.ones(len(G)), G["sr"], G["past20"], G["up20"]])
            beta, *_ = np.linalg.lstsq(X, G["ex"].values, rcond=None)
            res.append({"h":h,"off":off,"n":len(G),
                        "rho_sr":stats.spearmanr(G["sr"],G["ex"]).correlation,
                        "rho_up20":stats.spearmanr(G["up20"],G["ex"]).correlation,
                        "rho_past20":stats.spearmanr(G["past20"],G["ex"]).correlation,
                        "b_sr":beta[1],"b_past20":beta[2],"b_up20":beta[3]})
    Rs = pd.DataFrame(res)
    out["grid offsets summary"] = Rs.groupby("h").agg(['mean','std','count']).T
    out["share offsets rho_sr<0"] = Rs.groupby("h")["rho_sr"].apply(lambda s: (s<0).mean())
    # sr quartiles at offset grids pooled (cases overlap across offsets; descriptive), by-day t at offset 0 grid
    G = B[(B["i"] % 20 == 0) & B["inreg"] & B["f20"].notna()].dropna(subset=["sr"]).copy()
    cmh = B[(B["i"] % 20 == 0) & B["f20"].notna()].groupby("coin")["f20"].mean()
    G["ex"] = G["f20"] - G["coin"].map(cmh)
    G["lowsr"] = G["sr"] < G["sr"].median()
    out["offset0 by coin, low vs high sr"] = G.groupby(["coin","lowsr"])["ex"].agg(["size","mean"]).unstack()
    out["offset0 by window half"] = G.assign(late=G["win"].str[1:].astype(int)>=11).groupby(["late","lowsr"])["ex"].agg(["size","mean"]).unstack()
    # all-day pooled (overlapping, descriptive) sr quintiles with past20 and up20
    A = B[B["inreg"] & B["f20"].notna()].dropna(subset=["sr"]).copy()
    A["ex"] = A["f20"] - A["coin"].map(cmh)
    A["q"] = pd.qcut(A["sr"], 5, labels=False)
    out["all days sr quintile (overlapping)"] = A.groupby("q").agg(n=("ex","size"), sr=("sr","mean"), ex=("ex","mean"), past20=("past20","mean"), up20=("up20","mean"), days=("day","nunique"))
    A["uq"] = pd.qcut(A["up20"].rank(method="first"), 5, labels=False)
    out["all days up20 quintile (overlapping)"] = A.groupby("uq").agg(n=("ex","size"), up20=("up20","mean"), ex=("ex","mean"), sr=("sr","mean"), past20=("past20","mean"))
    return out
