def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]; days = data["days"]
    rows = []
    for coin, wins in bars.items():
        # drift/usual per coin, per horizon
        g = {1: [], 3: [], 6: []}
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["p6h"] = b["high"].shift(1).rolling(6).max()
            b["p6l"] = b["low"].shift(1).rolling(6).min()
            b["vr"] = b["volume"] / b["volume"].shift(1).rolling(30).mean()
            b["ret1b"] = c / c.shift(1) - 1
            b["rng"] = (b["high"] - b["low"]) / c
            b["rng30"] = b["rng"].shift(1).rolling(30).mean()
            for h in (1, 3, 6):
                b[f"f{h}"] = c.shift(-h) / c - 1
                grid = b.iloc[::h][f"f{h}"].dropna()
                g[h].append(grid)
            b["cell"] = np.arange(len(b)) // 3
            b["coin"] = coin; b["window"] = w
            frames.append(b)
        drift = {h: pd.concat(g[h]).mean() for h in g}
        usual = {h: pd.concat(g[h]).std() for h in g}
        for b in frames:
            for h in (1, 3, 6):
                b[f"u{h}"] = (b[f"f{h}"] - drift[h]) / 1.0
                b[f"s{h}"] = b[f"u{h}"] / usual[h]
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    B["ts"] = pd.to_datetime(B["timestamp"])
    B["day"] = B["ts"].dt.floor("D")
    B["hour"] = B["ts"].dt.hour
    B["wd"] = B["ts"].dt.weekday
    B["reg"] = B["regime_trend"].astype(str) + "_" + B["regime_agitation"].astype(str)
    B["depth"] = (B["close"] / B["p6h"] - 1) * 100
    B["ddepth"] = (B["p6l"] / B["close"] - 1) * 100
    conds = {
        "BO_heavy": (B["close"] > B["p6h"]) & (B["vr"] > 1),
        "BO_light": (B["close"] > B["p6h"]) & (B["vr"] <= 1),
        "BD_heavy": (B["close"] < B["p6l"]) & (B["vr"] > 1),
        "BD_light": (B["close"] < B["p6l"]) & (B["vr"] <= 1),
        "sweepHi": (B["high"] > B["p6h"]) & (B["close"] <= B["p6h"]),
        "sweepLo": (B["low"] < B["p6l"]) & (B["close"] >= B["p6l"]),
        "inside": (B["high"] <= B["p6h"]) & (B["low"] >= B["p6l"]),
    }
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
    out = {}
    summ = []
    C = {k: cases(v) for k, v in conds.items()}
    for k, d in C.items():
        r = {"cond": k}
        for h in (1, 3, 6):
            t, n, D = tday(d, f"u{h}")
            r[f"u{h}_bp"] = d[f"u{h}"].mean() * 1e4; r[f"t{h}"] = t
        r["n"] = n; r["days"] = D
        r["str3"] = d["s3"].mean()
        summ.append(r)
    out["conditions (raw unusual move, up=+)"] = pd.DataFrame(summ).round(3)
    def byg(d, key, col="u3"):
        res = []
        for gk, gd in d.groupby(key):
            t, n, D = tday(gd, col)
            res.append({"grp": gk, "bp": gd[col].mean() * 1e4, "t": t, "n": n})
        return pd.DataFrame(res).round(2)
    for k in ["BO_heavy", "BD_heavy", "sweepHi", "sweepLo"]:
        out[f"{k} u3 by regime"] = byg(C[k], "reg")
    out["BO_heavy u3 by hour"] = byg(C["BO_heavy"], "hour")
    out["BD_heavy u3 by hour"] = byg(C["BD_heavy"], "hour")
    d = C["BO_heavy"].copy()
    d["dq"] = pd.qcut(d["depth"], 5, labels=False, duplicates="drop")
    d["vq"] = pd.qcut(d["vr"], 5, labels=False, duplicates="drop")
    out["BO_heavy u3 by depth quint"] = byg(d, "dq")
    out["BO_heavy u3 by vol quint"] = byg(d, "vq")
    d = C["BD_heavy"].copy()
    d["dq"] = pd.qcut(d["ddepth"], 5, labels=False, duplicates="drop")
    d["vq"] = pd.qcut(d["vr"], 5, labels=False, duplicates="drop")
    out["BD_heavy u3 by depth quint"] = byg(d, "dq")
    out["BD_heavy u3 by vol quint"] = byg(d, "vq")
    # all-bar: large 1-bar moves vs range
    G = B[(B.groupby(["coin", "window"]).cumcount() % 3) == 0].copy()
    G["z"] = G["ret1b"] / G["rng30"]
    G["zq"] = pd.qcut(G["z"], 10, labels=False, duplicates="drop")
    out["all grid bars u3 by 1-bar ret/range decile"] = byg(G, "zq")
    # book by regime
    dd = []
    for coin, wins in days.items():
        for w, dy in wins.items():
            b = bars[coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").tail(1)[["day", "regime_trend", "regime_agitation"]]
            x = dy.copy(); x["day"] = pd.to_datetime(x["day"]).dt.floor("D")
            x = x.merge(last, on="day", how="left")
            x["reg"] = x["regime_trend"].shift(1).astype(str) + "_" + x["regime_agitation"].shift(1).astype(str)
            dd.append(x)
    DD = pd.concat(dd)
    res = []
    for gk, gd in DD.groupby("reg"):
        br = gd["book_return"].dropna(); cr = gd["coin_return"].dropna()
        res.append({"reg": gk, "book_bp": br.mean() * 1e4, "t": br.mean() / br.std() * np.sqrt(len(br)),
                    "coin_bp": cr.mean() * 1e4, "n": len(br)})
    out["book coin-day by regime"] = pd.DataFrame(res).round(2)
    return out
