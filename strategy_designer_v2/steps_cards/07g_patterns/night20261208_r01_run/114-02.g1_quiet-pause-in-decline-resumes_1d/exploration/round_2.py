def explore(data):
    import numpy as np, pandas as pd
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            b["fwd"] = c.shift(-H) / c - 1
            mabs = r.abs().rolling(30, min_periods=20).mean()
            rng5 = c.rolling(5).max() - c.rolling(5).min()
            b["quietW"] = rng5 / c / mabs
            b["ret5"] = c / c.shift(5) - 1
            b["ret5m"] = b["ret5"] / c.shift(5) * c.shift(5) / mabs  # 5d return in usual daily moves
            f = (b["regime_trend"] == "falling").astype(int)
            grp = (f != f.shift()).cumsum()
            b["age"] = f.groupby(grp).cumsum().where(f == 1)
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    def summ(df, key):
        g = df.groupby(key, observed=True)["ex"]
        return pd.DataFrame({"n": g.size(), "mean_ex%": g.mean() * 100,
                             "t": g.mean() / (g.std() / np.sqrt(g.size()))}).round(3)
    # main grid
    G = A[(A["pos"] % H == 0) & A["fwd"].notna()].copy()
    drift = G.groupby("coin")["fwd"].mean()
    G["ex"] = G["fwd"] - G["coin"].map(drift)
    F = G[(G["regime_trend"] == "falling")].dropna(subset=["quietW"]).copy()
    cuts = F["quietW"].quantile([0.2, 0.4, 0.6, 0.8]).values
    F["q"] = np.digitize(F["quietW"], cuts)
    F["wide"] = (F["q"] == 4)
    F["dir5"] = np.where(F["ret5"] < 0, "down5", "up5")
    out["falling quintile x 5d direction"] = summ(F, ["q", "dir5"])
    out["falling quintile x agitation"] = summ(F, ["q", "regime_agitation"])
    out["wide week by coin"] = summ(F[F["wide"]], "coin")
    out["wide week by window"] = summ(F[F["wide"]], "win")
    F["ageq"] = pd.cut(F["age"], [0, 20, 40, 80, 1000])
    out["falling quintile x age"] = summ(F, ["ageq", "wide"])
    # slope of ex on quietW within falling, and on signed 5d return in usual moves
    d = F.dropna(subset=["quietW"])
    sl = np.polyfit(d["quietW"], d["ex"], 1)[0]
    resid = d["ex"] - np.polyval(np.polyfit(d["quietW"], d["ex"], 1), d["quietW"])
    se = np.sqrt((resid**2).sum() / (len(d) - 2) / ((d["quietW"] - d["quietW"].mean())**2).sum())
    out["falling: slope ex on quietW (t, n)"] = f"slope {sl*100:.3f}%/unit, t {sl/se:.2f}, n {len(d)}"
    # robustness: other grid offsets (all ten), wide quintile mean
    rob = []
    for off in range(H):
        Go = A[(A["pos"] % H == off) & A["fwd"].notna()].copy()
        Go["ex"] = Go["fwd"] - Go["coin"].map(drift)
        Fo = Go[Go["regime_trend"] == "falling"].dropna(subset=["quietW"])
        q = np.digitize(Fo["quietW"], cuts)
        for k in [0, 4]:
            e = Fo["ex"][q == k]
            rob.append({"off": off, "q": k, "n": len(e), "mean_ex%": e.mean()*100,
                        "t": e.mean() / (e.std()/np.sqrt(len(e)))})
    out["offsets: q0 vs q4"] = pd.DataFrame(rob).round(3)
    # same in non-falling regimes
    O = G[G["regime_trend"].isin(["rising", "choppy"])].dropna(subset=["quietW"]).copy()
    O["q"] = np.digitize(O["quietW"], cuts)
    out["rising/choppy by quietW quintile (falling cuts)"] = summ(O, ["regime_trend", "q"])
    return out
