import numpy as np
import pandas as pd

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            if len(b) < 30:
                continue
            b["ts"] = pd.to_datetime(b["timestamp"], utc=True, errors="coerce")
            rng = (b["high"] - b["low"]).abs()
            b["width"] = rng / rng.rolling(20, min_periods=20).mean() - 1
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["ret1"] = b["close"].pct_change()
            b["fwd1"] = b["close"].shift(-1) / b["close"] - 1
            b["fwd3"] = b["close"].shift(-3) / b["close"] - 1
            b["fwd5"] = b["close"].shift(-5) / b["close"] - 1
            b["sd20"] = b["ret1"].rolling(20, min_periods=20).std()
            b["grid3"] = (np.arange(len(b)) % 3) == 0
            b["grid5"] = (np.arange(len(b)) % 5) == 0
            b["coin"] = coin
            b["day"] = b["ts"].dt.floor("D")
            b["alloc"] = b["postRebalance_current_allocation"]
            b["gain"] = b["alloc"] * b["fwd1"]
            rows.append(b[["coin", "win", "day", "width", "clv", "ret1", "fwd1", "fwd3", "fwd5", "sd20",
                           "grid3", "grid5", "regime_trend", "regime_agitation", "alloc", "gain"]] if "win" in b else
                        b.assign(win=w)[["coin", "win", "day", "width", "clv", "ret1", "fwd1", "fwd3", "fwd5", "sd20",
                           "grid3", "grid5", "regime_trend", "regime_agitation", "alloc", "gain"]])
    df = pd.concat(rows, ignore_index=True)
    d1 = df.dropna(subset=["fwd1"]).groupby("coin")["fwd1"].mean()
    d3 = df[df.grid3].dropna(subset=["fwd3"]).groupby("coin")["fwd3"].mean()
    df["ex1"] = df.fwd1 - df.coin.map(d1)
    df["ex3"] = df.fwd3 - df.coin.map(d3)
    cc = df[(df.regime_trend == "choppy") & (df.regime_agitation == "calm")].copy()

    def ct(x, days):
        x = x.dropna(); dd = days.loc[x.index]
        if len(x) < 5: return np.nan
        m = x.mean(); r = (x - m).groupby(dd).sum()
        se = np.sqrt((r ** 2).sum()) / len(x)
        return m / se

    def slope_t(t, xcol, ycol):
        t = t.dropna(subset=[xcol, ycol])
        x = t[xcol] - t[xcol].mean(); y = t[ycol]
        b = (x * (y - y.mean())).sum() / (x ** 2).sum()
        e = y - y.mean() - b * x
        r = (x * e).groupby(t["day"]).sum()
        se = np.sqrt((r ** 2).sum()) / (x ** 2).sum()
        return pd.Series({"slope": b, "t": b / se, "n": len(t), "days": t.day.nunique()})

    s1 = cc.dropna(subset=["ex1", "width", "clv"])
    s3 = cc[cc.grid3].dropna(subset=["ex3", "width", "clv"])
    out["slopes"] = pd.DataFrame({
        "width_h1": slope_t(s1, "width", "ex1"), "clv_h1": slope_t(s1, "clv", "ex1"),
        "ret1_h1": slope_t(s1, "ret1", "ex1"), "sd20_h1": slope_t(s1, "sd20", "ex1"),
        "width_h3": slope_t(s3, "width", "ex3"), "clv_h3": slope_t(s3, "clv", "ex3"),
        "ret1_h3": slope_t(s3, "ret1", "ex3")}).T.round(4)
    for nm, s, y in [("h1", s1, "ex1"), ("h3", s3, "ex3")]:
        s = s.copy()
        s["wq"] = pd.qcut(s.width.rank(method="first"), 3, labels=["narrow", "mid", "wide"])
        s["cq"] = pd.qcut(s.clv.rank(method="first"), 3, labels=["low", "mid", "high"])
        g = s.groupby(["wq", "cq"])[y]
        r = g.agg(["mean", "count"])
        r["t"] = [ct(s.loc[idx, y], s.day) for idx in g.groups.values()]
        out["width_x_clv_" + nm] = r.round(4)
        s["wc"] = s.width.clip(lower=0) * (s.clv - 0.5)
        out["wq_by_dir_" + nm] = s.assign(dir=np.where(s.ret1 > 0, "up", "down")).groupby(["wq", "dir"])[y].agg(["mean", "count"]).round(4)
    s1 = s1.copy(); s1["wc"] = s1.width.clip(lower=0) * (s1.clv - 0.5)
    s3 = s3.copy(); s3["wc"] = s3.width.clip(lower=0) * (s3.clv - 0.5)
    out["slope_widthxclv"] = pd.DataFrame({"h1": slope_t(s1, "wc", "ex1"), "h3": slope_t(s3, "wc", "ex3")}).T.round(4)
    # book: in regime, position vs not
    bk = cc.dropna(subset=["fwd1"])
    out["book_inpos"] = bk.groupby(bk.alloc > 0)["fwd1"].agg(["mean", "count"]).round(5)
    out["book_gain_by_coin"] = bk.groupby("coin")["gain"].agg(["mean", "count"]).round(5)
    q = bk.gain.quantile([0.05, 0.95])
    out["before_big_loss"] = bk[bk.gain <= q.iloc[0]][["width", "clv", "ret1", "alloc"]].mean().round(4)
    out["before_big_gain"] = bk[bk.gain >= q.iloc[1]][["width", "clv", "ret1", "alloc"]].mean().round(4)
    out["all_inpos"] = bk[["width", "clv", "ret1", "alloc"]].mean().round(4)
    return out
