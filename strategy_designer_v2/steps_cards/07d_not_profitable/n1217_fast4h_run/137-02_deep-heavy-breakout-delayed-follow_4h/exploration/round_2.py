def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [3, 6, 12, 18, 30]
    rows = []; base = []
    coinmean = {}
    for c in bars:
        cm = {h: [] for h in H}
        for w, b in bars[c].items():
            cl = b["close"].values
            for h in H:
                idx = np.arange(0, len(cl) - h, h)
                cm[h].extend(list(cl[idx + h] / cl[idx] - 1))
        coinmean[c] = {h: np.mean(cm[h]) for h in H}
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            hi = b["high"]; lo = b["low"]; cl = b["close"]; v = b["volume"]
            ph = hi.shift(1).rolling(6).max()
            rng = (hi - lo).shift(1).rolling(30).mean()
            mv = v.shift(1).rolling(30).mean()
            depth = (cl - ph) / rng
            vr = v / mv
            prod = (depth.clip(lower=0) * vr)
            # past-only rank of product among this window's earlier breakouts (expanding)
            bp = prod.where(depth > 0)
            n = len(b)
            vals = bp.values
            prank = np.full(n, np.nan)
            hist = []
            for i in range(n):
                if not np.isnan(vals[i]):
                    if len(hist) >= 20:
                        prank[i] = (np.array(hist) < vals[i]).mean()
                    hist.append(vals[i])
            for t in range(0, n, 3):
                hit = None
                for k in range(t, min(t + 3, n)):
                    if pd.notna(depth.iloc[k]) and depth.iloc[k] > 0:
                        hit = k; break
                if hit is None:
                    k = t
                    d = {"coin": c, "trend": b["regime_trend"].iloc[k]}
                    for h in H:
                        if k + h < n:
                            d[f"x{h}"] = cl.iloc[k + h] / cl.iloc[k] - 1 - coinmean[c][h]
                    base.append(d)
                    continue
                k = hit
                d = {"coin": c, "w": w, "day": str(b["timestamp"].iloc[k])[:10],
                     "depth": depth.iloc[k], "vr": vr.iloc[k], "prod": prod.iloc[k], "prank": prank[k],
                     "fc": b["forecast"].iloc[k],
                     "trend": b["regime_trend"].iloc[k], "agit": b["regime_agitation"].iloc[k],
                     "year": str(b["timestamp"].iloc[k])[:4]}
                for h in H:
                    if k + h < n:
                        ret = cl.iloc[k + h] / cl.iloc[k] - 1
                        d[f"x{h}"] = ret - coinmean[c][h]; d[f"r{h}"] = ret
                rows.append(d)
    df = pd.DataFrame(rows); bs = pd.DataFrame(base)
    def ct(s, dcol):
        g = pd.DataFrame({"v": s, "d": dcol}).dropna()
        m = g["v"].mean()
        dsum = (g["v"] - m).groupby(g["d"]).sum()
        se = np.sqrt((dsum ** 2).sum()) / len(g)
        return m, (m / se if se > 0 else np.nan)
    def summ(gr):
        out = {}
        for h in [3, 12, 18, 30]:
            m, t = ct(gr[f"x{h}"], gr["day"])
            out[f"x{h}"] = m * 1e4; out[f"t{h}"] = t; out[f"tot{h}"] = gr[f"r{h}"].mean() * 1e4
        out["n"] = len(gr); out["days"] = gr["day"].nunique()
        return pd.Series(out)
    res = {}
    df["dec"] = pd.qcut(df["prod"].rank(method="first"), 10, labels=False)
    res["by_prod_decile"] = df.groupby("dec").apply(summ)
    df["pr5"] = pd.cut(df["prank"], [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01], labels=False)
    res["by_past_rank_fifth"] = df.groupby("pr5").apply(summ)
    df["fq"] = pd.qcut(df["fc"].rank(method="first"), 5, labels=False)
    res["by_forecast_quintile"] = df.groupby("fq").apply(summ)[["x3", "t3", "tot3", "x18", "t18", "n"]]
    top = df[df["dec"] >= 8]
    res["top20_by_trend"] = top.groupby("trend").apply(summ)[["x12", "t12", "x18", "t18", "x30", "t30", "n"]]
    res["top20_by_year"] = top.groupby("year").apply(summ)[["x3", "t3", "x18", "t18", "n"]]
    res["rest_by_trend"] = df[df["dec"] < 8].groupby("trend").apply(summ)[["x12", "t12", "x18", "t18", "n"]]
    res["nobreak_by_trend"] = bs.groupby("trend")[["x3", "x12", "x18"]].mean() * 1e4
    # trades by entry forecast
    tr = pd.concat([t for c in data["trades"] for t in data["trades"][c].values()])
    tr["efq"] = pd.qcut(tr["entry_forecast"].rank(method="first"), 5, labels=False)
    res["trades_by_entry_fc"] = tr.groupby("efq").agg(fc=("entry_forecast", "mean"),
        gross=("profit_loss_percent", "mean"), net=("net_profit_loss_percent", "mean"),
        n=("net_profit_loss_percent", "count"), win=("net_profit_loss_percent", lambda s: (s > 0).mean()))
    res["corr_fc_prod"] = float(df[["fc", "prod"]].corr(method="spearman").iloc[0, 1])
    return res
