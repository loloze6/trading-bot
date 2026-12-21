def explore(data):
    import pandas as pd, numpy as np
    out = {}
    def safe(name, fn):
        try:
            out[name] = fn()
        except Exception as e:
            out[name] = "ERR " + type(e).__name__ + ": " + str(e)[:150]
    bars = data.get("bars", {})
    coins = [c for c in bars if isinstance(bars[c], dict) and len(bars[c]) > 0]
    out["coins with bars"] = len(coins)
    cols = []
    for c in coins:
        for w, b in bars[c].items():
            cols = list(b.columns); break
        if cols: break
    out["bar columns"] = ", ".join(cols)[:1500]
    tc = [c for c in cols if ("count" in c.lower()) and "debug" not in c.lower()]
    dbg = [c for c in cols if "debug" in c.lower()]
    out["count cols"] = str(tc) + " | debug: " + str(dbg)[:400]

    rows = []
    for c in coins:
        for w, b in bars[c].items():
            try:
                b = b.reset_index(drop=True)
                if len(b) < 50: continue
                cl = b["close"].astype(float)
                r1 = cl / cl.shift(1) - 1
                d = pd.DataFrame({"coin": c, "win": w,
                                  "fwd": cl.shift(-10) / cl - 1,
                                  "r3": cl / cl.shift(3) - 1,
                                  "r1": r1,
                                  "vol20": r1.rolling(20).std(),
                                  "vr": b["volume"] / b["volume"].shift(1).rolling(30).mean() - 1})
                d["trend"] = b["regime_trend"] if "regime_trend" in b else "na"
                d["agit"] = b["regime_agitation"] if "regime_agitation" in b else "na"
                d["pos"] = b["postRebalance_current_allocation"] if "postRebalance_current_allocation" in b else np.nan
                d["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
                if tc:
                    n = b[tc[0]].astype(float).replace(0, np.nan)
                    d["cr"] = n / n.shift(1).rolling(30).mean() - 1
                    s3 = b["volume"].rolling(3).sum() / n.rolling(3).sum()
                    s30 = b["volume"].rolling(30).sum() / n.rolling(30).sum()
                    d["sr"] = s3 / s30 - 1
                rows.append(d.iloc[::10])
            except Exception:
                continue
    if not rows:
        out["grid"] = "no rows"
        return out
    G = pd.concat(rows).dropna(subset=["fwd"])
    mu = G.groupby("coin")["fwd"].mean()
    G["ex"] = G["fwd"] - G["coin"].map(mu)
    out["n grid"] = len(G)
    def summ(df):
        x = df["ex"].dropna()
        if len(x) < 5:
            return pd.Series({"n": float(len(x)), "mean": np.nan, "t": np.nan})
        return pd.Series({"n": float(len(x)), "mean": x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x)))})
    G["r3s"] = np.sign(G["r3"])
    safe("by trend x agit", lambda: G.groupby(["trend", "agit"]).apply(summ))
    safe("by trend x r3 sign", lambda: G.groupby(["trend", "r3s"]).apply(summ))
    def q(s, k):
        return pd.qcut(s.rank(method="first"), k, labels=False)
    G["r3q"] = G.groupby("trend")["r3"].transform(lambda s: q(s, 4))
    safe("by trend x r3 quartile", lambda: G.groupby(["trend", "r3q"]).apply(summ))
    G["volq"] = G.groupby("coin")["vol20"].transform(lambda s: q(s, 3))
    safe("by trend x vol tercile", lambda: G.groupby(["trend", "volq"]).apply(summ))
    G["vrq"] = G.groupby("coin")["vr"].transform(lambda s: q(s, 3))
    safe("by trend x volume ratio tercile", lambda: G.groupby(["trend", "vrq"]).apply(summ))
    if "cr" in G:
        G["crq"] = G.groupby("coin")["cr"].transform(lambda s: q(s, 3))
        G["srq"] = G.groupby("coin")["sr"].transform(lambda s: q(s, 3))
        safe("rising r3>0 by count tercile x size tercile",
             lambda: G[(G["trend"] == "rising") & (G["r3"] > 0)].groupby(["crq", "srq"]).apply(summ))
        safe("all trends r3<0 by count tercile x size tercile",
             lambda: G[G["r3"] < 0].groupby(["crq", "srq"]).apply(summ))
        safe("by trend x size tercile", lambda: G.groupby(["trend", "srq"]).apply(summ))
    safe("by weekday", lambda: G.groupby("wd").apply(summ))
    # book days
    def book():
        D = []
        for c in data.get("days", {}):
            for w, d in data["days"][c].items():
                dd = d.copy(); dd["coin"] = c; dd["win"] = w; D.append(dd)
        D = pd.concat(D)
        bd = D.groupby(["win", "day"])["book_return"].mean().dropna()
        bd = bd[bd != 0]
        return pd.Series({"n active days": len(bd), "mean": bd.mean(), "top5% share of sum": bd[bd > bd.quantile(0.95)].sum() / bd.sum()})
    safe("book active days", book)
    def trades():
        T = []
        for c in data.get("trades", {}):
            for w, t in data["trades"][c].items():
                if len(t): T.append(t)
        T = pd.concat(T)
        T["efq"] = pd.qcut(T["entry_forecast"].rank(method="first"), 4, labels=False)
        return T.groupby("efq")["net_profit_loss_percent"].agg(["count", "mean", "median"])
    safe("trades by entry forecast quartile", trades)
    return out
