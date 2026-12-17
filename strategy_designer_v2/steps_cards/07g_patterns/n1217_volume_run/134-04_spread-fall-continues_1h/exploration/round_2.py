def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r24 = c / c.shift(24) - 1
            tot = v.rolling(24).sum()
            relvol = tot / v.rolling(720, min_periods=240).mean() / 24
            top3 = v.rolling(24).apply(lambda x: np.sort(x)[-3:].sum(), raw=True)
            share = top3 / tot
            fwd48 = c.shift(-48) / c - 1
            fwd24 = c.shift(-24) / c - 1
            vol24 = np.log(c).diff().rolling(720, min_periods=240).std() * np.sqrt(24)
            idx = np.arange(0, len(b), 48)
            ts = pd.to_datetime(b["timestamp"].iloc[idx])
            rows.append(pd.DataFrame({
                "coin": coin, "win": w, "ts": ts.values,
                "r24": r24.iloc[idx].values, "relvol": relvol.iloc[idx].values,
                "share": share.iloc[idx].values,
                "vol24": vol24.iloc[idx].values,
                "fwd": fwd48.iloc[idx].values, "fwd24": fwd24.iloc[idx].values,
                "trend": b["regime_trend"].iloc[idx].values,
                "agit": b["regime_agitation"].iloc[idx].values}))
    df = pd.concat(rows, ignore_index=True).dropna(subset=["fwd", "r24", "relvol", "vol24"])
    df["u"] = df["fwd"] - df.groupby("coin")["fwd"].transform("mean")
    df["u24"] = df["fwd24"] - df.groupby("coin")["fwd24"].transform("mean")
    df["z"] = df["u"] / df.groupby("coin")["fwd"].transform("std")
    df["fallz"] = (-df["r24"] / df["vol24"]).clip(lower=0)
    df["lrv"] = np.log(df["relvol"])
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    def tday(g, col="u"):
        s = g.groupby("day")[col].sum(); n = len(s)
        return s.mean() / (s.std() / np.sqrt(n)) if n > 2 else np.nan
    def summ(g):
        return pd.Series({"n": len(g), "mean_u%": 100 * g["u"].mean(),
                          "mean_u24%": 100 * g["u24"].mean(),
                          "t_day": tday(g), "share_up": (g["u"] > 0).mean()})
    out = {}
    falls = df[df["r24"] < 0].copy()
    # graded score: fall size x relvol
    falls["score"] = falls["fallz"] * falls["lrv"].clip(lower=0)
    falls["fq"] = pd.qcut(falls["fallz"], 3, labels=["small", "mid", "large"])
    falls["vq"] = pd.qcut(falls["relvol"], 3, labels=["lowv", "midv", "highv"])
    out["falls fall x relvol"] = falls.groupby(["fq", "vq"]).apply(summ)
    hv = falls[(falls["fq"] == "large") & (falls["vq"] == "highv")]
    out["large high-vol falls by year"] = hv.groupby("year").apply(summ)
    out["large high-vol falls by coin"] = hv.groupby("coin").apply(summ)
    out["large high-vol falls by trend"] = hv.groupby("trend").apply(summ)
    out["large high-vol falls by agit"] = hv.groupby("agit").apply(summ)
    # regression of z on fallz*lrv among falls
    x = falls["score"]; y = falls["z"]
    b_ = np.cov(x, y)[0, 1] / x.var()
    res = y - y.mean() - b_ * (x - x.mean())
    out["falls: slope z on fall x lrv"] = pd.Series({"n": len(falls), "beta": b_,
        "t": b_ / np.sqrt(res.var() / (x.var() * (len(falls) - 2)))})
    # rises mirror
    rises = df[df["r24"] > 0].copy()
    rises["risez"] = rises["r24"] / rises["vol24"]
    rises["fq"] = pd.qcut(rises["risez"], 3, labels=["small", "mid", "large"])
    rises["vq"] = pd.qcut(rises["relvol"], 3, labels=["lowv", "midv", "highv"])
    out["rises rise x relvol"] = rises.groupby(["fq", "vq"]).apply(summ)
    out["large rises by trend x agit"] = rises[rises["fq"] == "large"].groupby(["trend", "agit"]).apply(summ)
    out["weekday all"] = df.groupby(pd.to_datetime(df["ts"]).dt.weekday).apply(summ)
    return out
