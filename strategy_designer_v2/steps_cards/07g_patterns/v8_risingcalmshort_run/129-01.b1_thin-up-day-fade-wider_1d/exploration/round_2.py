def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = (np.mean(allr), np.std(allr, ddof=1)) if len(allr) > 1 else (np.nan, np.nan)
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            f = pd.DataFrame(index=b.index)
            f["coin"] = coin; f["win"] = w
            f["pos"] = np.arange(len(b))
            f["ts"] = pd.to_datetime(b["timestamp"])
            f["rc"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            f["r1"] = c.pct_change()
            f["r5"] = c / c.shift(5) - 1
            f["r20"] = c / c.shift(20) - 1
            f["lvol"] = np.log(v / v.shift(1).rolling(30).mean())
            f["vol20"] = c.pct_change().rolling(20).std()
            f["z1"] = f["r1"] / f["vol20"]
            f["z5"] = f["r5"] / (f["vol20"] * np.sqrt(5))
            f["z20"] = f["r20"] / (f["vol20"] * np.sqrt(20))
            f["dhi"] = c / c.rolling(20).max() - 1
            f["dhi60"] = c / c.rolling(60).max() - 1
            rng = (b["high"] - b["low"]).astype(float)
            f["clv"] = (c - b["low"]) / rng.replace(0, np.nan)
            f["width"] = (rng / c) / f["vol20"]
            f["upstreak"] = (f["r1"] > 0).astype(int).groupby(((f["r1"] > 0) == False).cumsum()).cumsum()
            f["fwd"] = c.shift(-H) / c - 1
            f["alloc"] = b["postRebalance_current_allocation"].values
            f["fc"] = b["forecast"].values
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    d["grid"] = (d["pos"] % H == 0)
    d["adj"] = -(d["fwd"] - d["coin"].map(lambda x: drift[x][0]))
    d["day"] = d["ts"].dt.floor("D")
    d["wd"] = d["ts"].dt.dayofweek
    s0 = d[d["rc"] & d["grid"] & d["fwd"].notna()].copy()
    out = {}
    def tday(x):
        n = len(x)
        if n < 5: return np.nan
        m = x["adj"].mean()
        dev = (x["adj"] - m).groupby(x["day"]).sum()
        D = len(dev)
        if D < 3: return np.nan
        se = np.sqrt((dev**2).sum() * D / (D - 1)) / n
        return m / se
    def table(s, col, q=5):
        try:
            x = s.dropna(subset=[col]).copy()
            x["q"] = pd.qcut(x[col], q, labels=False, duplicates="drop")
            res = []
            for k, g in x.groupby("q"):
                res.append({"q": k, "lo": g[col].min(), "hi": g[col].max(), "n": len(g), "days": g["day"].nunique(),
                            "short_adj_%": 100*g["adj"].mean(), "t": tday(g)})
            r = pd.DataFrame(res).set_index("q")
            sl = stats.linregress(x[col], x["adj"])
            r.loc["slope_t"] = [np.nan, np.nan, len(x), np.nan, np.nan, sl.slope / sl.stderr]
            return r
        except Exception as e:
            return "err " + str(e)[:80]
    def grp(s, key):
        res = []
        for k, g in s.groupby(key):
            res.append({"k": k, "n": len(g), "short_adj_%": 100*g["adj"].mean(), "t": tday(g)})
        return pd.DataFrame(res).set_index("k")
    out["all rising calm grid"] = pd.Series({"n": len(s0), "days": s0["day"].nunique(), "short_adj_%": 100*s0["adj"].mean(), "t": tday(s0)})
    for col in ["z1", "z5", "z20", "dhi", "dhi60", "clv", "width", "lvol", "vol20", "upstreak"]:
        out["q " + col] = table(s0, col)
    up = s0[s0["r1"] > 0]
    out["up days lvol"] = table(up, "lvol")
    out["up days z1"] = table(up, "z1")
    out["up days clv"] = table(up, "clv")
    out["weekday"] = grp(s0, "wd")
    out["by coin"] = grp(s0, "coin")
    out["by window"] = grp(s0, "win")
    out["by year"] = grp(s0, s0["ts"].dt.year)
    # book on days in regime
    bk = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            bk.append(dd.assign(coin=coin, win=w))
    if bk:
        bd = pd.concat(bk, ignore_index=True)
        out["book days count"] = pd.Series({"rows": len(bd), "mean_book_ret_bps": 1e4*bd["book_return"].mean()})
    return out
