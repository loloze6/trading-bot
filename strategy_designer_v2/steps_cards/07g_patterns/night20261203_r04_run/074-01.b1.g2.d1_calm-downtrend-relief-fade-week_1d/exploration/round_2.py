def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            usual = r.abs().rolling(30, min_periods=20).mean()
            vol = b["volume"]
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "r0u": r / usual,
                "r3u": (c / c.shift(3) - 1) / usual,
                "r10u": (c / c.shift(10) - 1) / usual,
                "volr": vol / vol.rolling(30, min_periods=20).median(),
                "volchg": usual / r.abs().rolling(90, min_periods=60).mean(),
                "gap_hi": (b["high"] - c) / c / usual,
                "ret5": c.shift(-5) / c - 1,
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
                "alloc": b["postRebalance_current_allocation"],
                "fc": b["forecast"],
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    fc = D[(D.tr == "falling") & (D.ag == "calm")]
    g5 = fc[fc.pos % 5 == 0]
    def summ(x):
        x = x.dropna(); n = len(x)
        return pd.Series({"n": n, "mean%": 100 * x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
    def q(by, df, k=4):
        dd = df[[by, "ret5"]].dropna().copy()
        dd["bin"] = pd.qcut(dd[by].rank(method="first"), k, labels=False)
        res = dd.groupby("bin")["ret5"].apply(summ).unstack()
        res["mid"] = dd.groupby("bin")[by].median()
        return res
    out = {}
    for col in ["r0u", "r3u", "r10u", "volr", "volchg", "gap_hi"]:
        out[f"grid ret5 by {col}"] = q(col, g5)
        dd = g5[[col, "ret5"]].dropna()
        out[f"spearman {col}"] = f"{dd[col].corr(dd['ret5'], method='spearman'):.3f} n {len(dd)}"
    # by window: falling calm grid ret5 mean
    out["fc grid ret5 by window"] = g5.groupby("win")["ret5"].apply(summ).unstack()
    out["fc grid ret5 by coin"] = g5.groupby("coin")["ret5"].apply(summ).unstack()
    # trades
    T = pd.concat([t.assign(coin=c, win=w) for c, ws in data["trades"].items() for w, t in ws.items()], ignore_index=True)
    if len(T):
        T["dep"] = pd.qcut(T["entry_forecast"].abs().rank(method="first"), 4, labels=False)
        out["trades by |entry fc| quartile"] = T.groupby("dep")["profit_loss_percent"].apply(summ).unstack()
        out["trades n, mean pl%"] = f"{len(T)} {T.profit_loss_percent.mean():.3f}"
    return out
