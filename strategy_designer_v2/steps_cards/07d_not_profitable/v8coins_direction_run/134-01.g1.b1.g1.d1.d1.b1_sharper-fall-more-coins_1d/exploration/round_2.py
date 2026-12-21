def explore(data):
    import pandas as pd, numpy as np
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            g = b.groupby("day").last().reset_index()
            g["coin"] = coin; g["window"] = w; g["wnum"] = int(w[1:])
            g["dret"] = g["close"].pct_change()
            g["vol20"] = g["dret"].rolling(20).std()
            g["fall"] = g["dret"].shift(2) / g["vol20"].shift(3)
            g["norb"] = (g["close"].rolling(3).max() == g["close"].shift(2))
            g["slide"] = (g["close"] / g["close"].shift(2) - 1) / g["vol20"]
            g["f20"] = g["close"].shift(-20) / g["close"] - 1
            g["r20"] = g["close"] / g["close"].shift(20) - 1
            g["r60"] = g["close"] / g["close"].shift(60) - 1
            g["dist_low60"] = g["close"] / g["close"].rolling(60).min() - 1
            g["inreg"] = (g["regime_trend"] == "falling") & (g["regime_agitation"] == "calm")
            g["pos"] = g["postRebalance_current_allocation"]
            g["bv"] = g["postRebalance_total_value"]
            g["book_next"] = g["bv"].shift(-1) / g["bv"] - 1
            g["idx"] = np.arange(len(g))
            rows.append(g)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin: non-overlapping 20d over all windows
    grid = D[D["idx"] % 20 == 0].dropna(subset=["f20"])
    drift = grid.groupby("coin")["f20"].mean()
    D["unus"] = -(D["f20"] - D["coin"].map(drift))
    D["sig"] = D["inreg"] & (D["fall"] <= -2) & D["norb"]
    S = D[D["sig"]].dropna(subset=["f20"])
    S = S.assign(cell=S["idx"] // 20).drop_duplicates(["coin", "window", "cell"])
    def summ(x):
        return pd.Series({"n": len(x), "mean_unus": x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out["signal cases all"] = summ(S["unus"])
    S["slide_b"] = pd.cut(S["slide"], [-50, -2, -1, 0, 50])
    out["cases by slide (usual moves)"] = S.groupby("slide_b")["unus"].apply(summ).unstack()
    S["fall_b"] = pd.cut(S["fall"], [-50, -4, -3, -2])
    out["cases by fall"] = S.groupby("fall_b")["unus"].apply(summ).unstack()
    S["r20_b"] = pd.cut(S["r20"], [-5, -0.2, -0.1, 0, 5])
    out["cases by past20"] = S.groupby("r20_b")["unus"].apply(summ).unstack()
    S["low_b"] = pd.cut(S["dist_low60"], [-0.01, 0.0001, 0.05, 0.15, 10])
    out["cases by dist above 60d low"] = S.groupby("low_b")["unus"].apply(summ).unstack()
    # condition alone: in regime, no sharp fall, by slide bucket (non-overlap grid)
    G = D[D["inreg"] & (D["idx"] % 20 == 0) & ~((D["fall"] <= -2) & D["norb"])].dropna(subset=["f20", "slide"])
    G["slide_b"] = pd.cut(G["slide"], [-50, -2, -1, 0, 50])
    out["regime no-signal grid by slide"] = G.groupby("slide_b")["unus"].apply(summ).unstack()
    G["low_b"] = pd.cut(G["dist_low60"], [-0.01, 0.0001, 0.05, 0.15, 10])
    out["regime no-signal grid by dist low60"] = G.groupby("low_b")["unus"].apply(summ).unstack()
    # drawdown episodes of the book
    R = D[D["inreg"] & D["book_next"].notna()]
    bk = R.groupby(["wnum", "day"]).agg(r=("book_next", "mean")).reset_index().sort_values(["wnum", "day"])
    bk["ch"] = (1 + bk["r"]).cumprod()
    bk["dd"] = bk["ch"] / bk["ch"].cummax() - 1
    i = bk["dd"].idxmin()
    peak = bk.loc[:i, "ch"].idxmax()
    ep = bk.loc[peak:i]
    out["deepest fall: days, depth, windows"] = f"{len(ep)} {bk.loc[i,'dd']:.3f} {sorted(ep['wnum'].unique())}"
    # positions held during deepest fall
    seg = R.merge(ep[["wnum", "day"]], on=["wnum", "day"])
    seg = seg[seg["pos"] < 0]
    out["deepest fall coin-days held: coin, n, coin ret sum, r20 mean at those days"] = seg.groupby("coin").agg(n=("pos", "size"), coin_up=("dret", "sum"), r20=("r20", "mean"), dl=("dist_low60", "mean"))
    return out
