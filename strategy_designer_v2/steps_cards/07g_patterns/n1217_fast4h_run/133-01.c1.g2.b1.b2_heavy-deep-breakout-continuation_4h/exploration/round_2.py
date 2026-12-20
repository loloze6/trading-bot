def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        g = {1: [], 3: [], 6: []}
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["p6h"] = b["high"].shift(1).rolling(6).max()
            b["p6l"] = b["low"].shift(1).rolling(6).min()
            b["vr"] = b["volume"] / b["volume"].shift(1).rolling(30).mean()
            for h in (1, 3, 6):
                b[f"f{h}"] = c.shift(-h) / c - 1
                g[h].append(b.iloc[::h][f"f{h}"].dropna())
            b["cell"] = np.arange(len(b)) // 3
            b["coin"] = coin; b["window"] = w
            frames.append(b)
        drift = {h: pd.concat(g[h]).mean() for h in g}
        usual = {h: pd.concat(g[h]).std() for h in g}
        for b in frames:
            for h in (1, 3, 6):
                b[f"u{h}"] = b[f"f{h}"] - drift[h]
                b[f"s{h}"] = b[f"u{h}"] / usual[h]
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    B["ts"] = pd.to_datetime(B["timestamp"])
    B["day"] = B["ts"].dt.floor("D")
    B["hour"] = B["ts"].dt.hour
    B["year"] = B["ts"].dt.year
    B["wd"] = B["ts"].dt.weekday
    B["depth"] = (B["close"] / B["p6h"] - 1) * 100
    B["ddepth"] = (B["p6l"] / B["close"] - 1) * 100
    def tday(df, col):
        d = df.dropna(subset=[col])
        if len(d) < 10: return np.nan, len(d), 0
        m = d[col].mean()
        s = (d[col] - m).groupby(d["day"]).sum()
        D = len(s)
        se = np.sqrt((s ** 2).sum() * D / max(D - 1, 1)) / len(d)
        return m / se, len(d), D
    def cases(mask):
        d = B[mask.fillna(False)]
        return d.groupby(["coin", "window", "cell"], sort=False).head(1)
    def byg(d, key, col="u3"):
        res = []
        for gk, gd in d.groupby(key):
            t, n, D = tday(gd, col)
            res.append({"grp": gk, "bp": gd[col].mean() * 1e4, "t": t, "n": n, "days": D})
        return pd.DataFrame(res).round(2)
    out = {}
    calm = B["regime_agitation"] == "calm"
    agit = B["regime_agitation"] == "agitated"
    BDh = (B["close"] < B["p6l"]) & (B["vr"] > 1)
    BDc = cases(BDh & calm).copy()
    BDa = cases(BDh & agit).copy()
    for nm, d in (("BDheavy calm", BDc), ("BDheavy agitated", BDa)):
        r = []
        for h in (1, 3, 6):
            t, n, D = tday(d, f"u{h}")
            r.append({"h": h, "bp": d[f"u{h}"].mean() * 1e4, "t": t, "n": n, "days": D})
        out[nm + " by horizon"] = pd.DataFrame(r).round(2)
    BDc["vq"] = pd.qcut(BDc["vr"], 4, labels=False, duplicates="drop")
    BDc["dq"] = pd.qcut(BDc["ddepth"], 4, labels=False, duplicates="drop")
    out["BDheavy calm u3 by vol quart"] = byg(BDc, "vq")
    out["BDheavy calm u3 by depth quart"] = byg(BDc, "dq")
    out["BDheavy calm u3 by year"] = byg(BDc, "year")
    out["BDheavy calm u3 by coin"] = byg(BDc, "coin")
    BDc["g"] = BDc["vr"] - 1 + BDc["ddepth"]
    x = BDc.dropna(subset=["s3", "vr"])
    sl = np.polyfit(np.log(x["vr"]), x["s3"], 1)[0]
    out["BDheavy calm slope s3 on log vr"] = float(sl)
    # light breakouts reversal
    BOl = cases((B["close"] > B["p6h"]) & (B["vr"] <= 1)).copy()
    BOl["vq"] = pd.qcut(BOl["vr"], 4, labels=False, duplicates="drop")
    out["BOlight u6 by vol quart (low=lightest)"] = byg(BOl, "vq", "u6")
    out["BOlight u6 by year"] = byg(BOl, "year", "u6")
    # heavy breakout by hour, stability
    BOh = cases((B["close"] > B["p6h"]) & (B["vr"] > 1)).copy()
    BOh["sess"] = np.where(BOh["hour"].isin([4, 8, 12]), "4-16h", "16-04h")
    out["BOheavy u3 session"] = byg(BOh, "sess")
    res = []
    for (s, y), gd in BOh.groupby(["sess", "year"]):
        res.append({"sess": s, "year": y, "bp": gd["u3"].mean() * 1e4, "n": len(gd)})
    out["BOheavy u3 session x year"] = pd.DataFrame(res).pivot(index="year", columns="sess", values="bp").round(1)
    # all bars by hour (unconditional, grid)
    G = B[(B.groupby(["coin", "window"]).cumcount() % 3) == 0]
    out["all grid u3 by hour"] = byg(G, "hour")
    return out
