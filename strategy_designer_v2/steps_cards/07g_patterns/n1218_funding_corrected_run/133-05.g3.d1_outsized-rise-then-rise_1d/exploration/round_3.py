def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=20).std()
            ts = pd.to_datetime(b["timestamp"])
            vol = b["volume"].astype(float)
            vrel = vol / vol.rolling(20, min_periods=20).mean().shift(1)
            clpos = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            rng = (b["high"] - b["low"]) / c
            rngrel = rng / rng.rolling(20, min_periods=20).mean().shift(1)
            idx = np.arange(len(b))
            d = pd.DataFrame({"coin": coin, "w": w, "z": r1 / sd20, "vrel": vrel, "clpos": clpos,
                              "rngrel": rngrel, "sd20": sd20,
                              "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                              "day": ts.dt.floor("D"), "yr": ts.dt.year, "idx": idx,
                              "f1": c.shift(-1) / c - 1, "f2": c.shift(-2) / c - 1})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    def tday(g, col):
        g = g.dropna(subset=[col])
        dd = g.groupby("day")[col].sum()
        return pd.Series({"n": len(g), "days": len(dd), "mean%": g[col].mean() * 100,
                          "t_day": dd.mean() / (dd.std() / np.sqrt(len(dd))) if len(dd) > 2 else np.nan})
    for h in (1, 2):
        G = D[(D.idx % h) == 0].copy()
        drift = G.groupby("coin")[f"f{h}"].mean()
        G["u"] = (G[f"f{h}"] - G["coin"].map(drift)) / G["sd20"]   # in usual daily moves
        G["lowclose"] = (0.5 - G["clpos"])  # graded: + when close near low
        G["s"] = G["lowclose"] * G["u"]     # signed outcome of the graded bet
        G = G.dropna(subset=["s", "rngrel"])
        out[f"h{h}_graded_lowclose_all"] = tday(G, "s")
        out[f"h{h}_graded_by_trend"] = G.groupby("trend").apply(lambda g: tday(g, "s"))
        out[f"h{h}_graded_by_agit"] = G.groupby("agit").apply(lambda g: tday(g, "s"))
        G["rb"] = pd.qcut(G["rngrel"], 3, labels=["narrow", "mid", "wide"])
        out[f"h{h}_graded_by_width"] = G.groupby("rb").apply(lambda g: tday(g, "s"))
        G["vb"] = pd.qcut(G["vrel"], 3, labels=["lowvol", "midvol", "highvol"])
        out[f"h{h}_graded_by_relvol"] = G.groupby("vb").apply(lambda g: tday(g, "s"))
        out[f"h{h}_graded_by_year"] = G.groupby("yr").apply(lambda g: tday(g, "s"))
        out[f"h{h}_graded_by_coin"] = G.groupby("coin").apply(lambda g: tday(g, "s"))
    # relative volume continuation graded with sign of day
    G = D.copy()
    drift = G.groupby("coin")["f1"].mean()
    G["u"] = (G["f1"] - G["coin"].map(drift)) / G["sd20"]
    G["sv"] = np.sign(G["z"]) * np.log(G["vrel"].clip(lower=1e-6)) * G["u"]
    out["h1_signed_relvol_graded"] = tday(G.dropna(subset=["sv"]), "sv")
    G["uv"] = np.log(G["vrel"].clip(lower=1e-6)) * G["u"]
    out["h1_unsigned_relvol_graded"] = tday(G.dropna(subset=["uv"]), "uv")
    return out
