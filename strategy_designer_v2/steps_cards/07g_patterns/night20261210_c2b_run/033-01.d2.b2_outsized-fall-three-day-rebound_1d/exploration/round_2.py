def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        g3 = []
        for w, b in wins.items():
            c = b["close"].values
            n = min(len(c[0::3]), len(c[3::3]))
            g3 += list(c[3::3][:n] / c[0::3][:n] - 1)
        d3 = np.mean(g3)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c, h, l = b["close"], b["high"], b["low"]
            r = c.pct_change()
            sd = r.rolling(30).std()
            dn = (r < 0).astype(int)
            run = dn.groupby((dn == 0).cumsum()).cumsum()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "fall": (-r).clip(lower=0) / sd,
                "run": run,
                "f3d": (-(c / c.shift(3) - 1)).clip(lower=0) / (sd * np.sqrt(3)),
                "lo10": c / l.rolling(10).min() - 1,
                "hi_off": (h - c) / c / sd,
                "f3": c.shift(-3) / c - 1 - d3,
                "fc": b["forecast"],
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
            })
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    G = A[A["fa"] & (A["pos"] % 3 == 0)].dropna(subset=["f3"])
    out = {}
    def tab(df, col, q=4):
        d = df.dropna(subset=[col, "f3"])
        d = d.assign(qb=pd.qcut(d[col].rank(method="first"), q))
        t = d.groupby("qb", observed=True)["f3"].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        t["xmean"] = d.groupby("qb", observed=True)[col].mean()
        return t.round(4)
    D = G[G["fall"] > 0]
    out["down grid n"] = len(D)
    for col in ["fall", "run", "f3d", "lo10", "hi_off", "fc"]:
        out[f"down 3d by {col}"] = tab(D, col)
        d = D.dropna(subset=[col, "f3"])
        s = stats.linregress(d[col], d["f3"])
        out[f"slope {col}"] = f"n {len(d)} t {s.slope/s.stderr:.2f}"
    out["all grid 3d mean"] = f"n {len(G)} mean {G['f3'].mean():.4f} t {G['f3'].mean()/(G['f3'].std()/np.sqrt(len(G))):.2f}"
    # trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()], ignore_index=True)
    if len(T):
        T["q"] = pd.qcut(T["entry_forecast"].rank(method="first"), 4)
        out["trades by entry forecast"] = T.groupby("q", observed=True)["net_profit_loss_percent"].agg(["count", "mean", "median"]).round(3)
        T["dur_d"] = T["duration_minutes"] / 1440
        T["dq"] = pd.qcut(T["dur_d"].rank(method="first"), 4)
        out["trades by duration"] = T.groupby("dq", observed=True).agg(n=("dur_d", "size"), dur=("dur_d", "mean"), pnl=("net_profit_loss_percent", "mean")).round(3)
    return out
