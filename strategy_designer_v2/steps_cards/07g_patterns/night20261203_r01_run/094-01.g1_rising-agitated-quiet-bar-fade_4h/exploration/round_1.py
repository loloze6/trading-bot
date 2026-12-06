import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        g6 = []
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rng = (h - l)
            b["rr"] = rng / rng.rolling(84, min_periods=42).mean()
            b["clv"] = ((c - l) / rng.replace(0, np.nan))
            b["r1"] = c / c.shift(6) - 1
            b["r3"] = c / c.shift(18) - 1
            b["r7"] = c / c.shift(42) - 1
            b["r14"] = c / c.shift(84) - 1
            b["dh"] = c / h.rolling(84).max() - 1
            b["dl"] = c / l.rolling(84).min() - 1
            b["bar"] = c / o - 1
            b["vol1"] = np.log(c).diff().rolling(42).std()
            b["vrel"] = b["vol1"] / np.log(c).diff().rolling(360, min_periods=180).std()
            b["volr"] = b["volume"] / b["volume"].rolling(84, min_periods=42).mean()
            b["f6"] = c.shift(-6) / c - 1
            b["f18"] = c.shift(-18) / c - 1
            b["pos"] = np.arange(len(b))
            b["win"] = w
            ts = pd.to_datetime(b["timestamp"])
            b["hour"] = ts.dt.hour; b["wd"] = ts.dt.weekday; b["year"] = ts.dt.year
            b["dayk"] = ts.dt.floor("D")
            frames.append(b)
        B = pd.concat(frames)
        grid6 = B[B["pos"] % 6 == 0]
        d6 = grid6["f6"].mean(); s6 = grid6["f6"].std()
        grid18 = B[B["pos"] % 18 == 0]
        d18 = grid18["f18"].mean()
        B["u6"] = (B["f6"] - d6)
        B["z6"] = B["u6"] / s6
        B["u18"] = B["f18"] - d18
        B["coin"] = coin
        B["ra"] = (B["regime_trend"] == "rising") & (B["regime_agitation"] == "agitated")
        # scale past returns by usual 6-bar std
        for k, m in [("r1", 1), ("r3", 3), ("r7", 7), ("r14", 14)]:
            B[k + "z"] = B[k] / (s6 * np.sqrt(m))
        rows.append(B)
    A = pd.concat(rows)
    R = A[A["ra"] & (A["pos"] % 6 == 0)].dropna(subset=["u6"])
    out = {}
    out["n grid cases RA"] = len(R)
    out["mean u6 RA, t"] = f"{R['u6'].mean():.5f} t={stats.ttest_1samp(R['u6'], 0).statistic:.2f}"
    def tab(col, q=5, df=R, y="u6"):
        d = df.dropna(subset=[col, y]).copy()
        d["q"] = pd.qcut(d[col].rank(method="first"), q, labels=False)
        gg = d.groupby("q")
        t = gg[y].agg(["mean", "count"])
        t["t"] = gg[y].apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))))
        t["xmean"] = gg[col].mean()
        return t.round(5)
    for col in ["rr", "clv", "r1z", "r3z", "r7z", "r14z", "dh", "dl", "bar", "vrel", "volr"]:
        out["q " + col] = tab(col)
    out["q r7z u18"] = tab("r7z", df=R[R["pos"] % 18 == 0].dropna(subset=["u18"]), y="u18")
    out["q dh u18"] = tab("dh", df=R[R["pos"] % 18 == 0].dropna(subset=["u18"]), y="u18")
    for col in ["hour", "wd", "year", "coin"]:
        gg = R.groupby(col)["u6"]
        t = gg.agg(["mean", "count"]); t["t"] = gg.apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))))
        out["by " + col] = t.round(5)
    gg = R.groupby("win")["u6"]
    t = gg.agg(["mean", "count"]); t["t"] = gg.apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))))
    out["by window"] = t.round(5)
    return out
