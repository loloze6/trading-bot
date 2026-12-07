def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rr = ((h - l) / c).rolling(30).mean()
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "s1": r1 / rr,
                "s5": c.pct_change(5) / (rr * np.sqrt(5)),
                "s20": c.pct_change(20) / (rr * np.sqrt(20)),
                "dhi": c / h.rolling(20).max() - 1,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "body": (c - o) / (h - l).replace(0, np.nan),
                "vr": b["volume"] / b["volume"].rolling(30).mean(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "rngz": ((h - l) / c) / rr,
                "pos": b["postRebalance_current_allocation"],
            })
            pos = np.arange(len(b))
            for H in (3, 5):
                fr = c.shift(-H) / c - 1
                f[f"fr{H}"] = fr
                f[f"g{H}"] = (pos % H == 0)
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    for H in (3, 5):
        g = d[d[f"g{H}"]]
        drift = g.groupby("coin")[f"fr{H}"].mean()
        d[f"u{H}"] = d[f"fr{H}"] - d["coin"].map(drift)
    ra = d[d.ra]
    out["counts"] = pd.Series({"all bars": len(d), "ra bars": len(ra), "ra grid3": int(ra.g3.sum())})

    def tab(feat, H, q=5):
        g = ra[ra[f"g{H}"]].dropna(subset=[feat, f"u{H}"])
        b = pd.qcut(g[feat], q, duplicates="drop")
        r = g.groupby(b, observed=True)[f"u{H}"].agg(["mean", "std", "count"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        sp = stats.spearmanr(g[feat], g[f"u{H}"])
        r.loc["spearman", "mean"] = sp[0]; r.loc["spearman", "t"] = sp[1]
        return r.round(4)

    for feat in ["s1", "s5", "s20", "dhi", "clv", "body", "vr", "rngz"]:
        out[f"{feat} u5"] = tab(feat, 5)
    out["s5 u3"] = tab("s5", 3)
    out["dhi u3"] = tab("dhi", 3)
    g = ra[ra.g5].dropna(subset=["u5"])
    r = g.groupby("wd")["u5"].agg(["mean", "std", "count"])
    r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
    out["weekday u5"] = r.round(4)
    r = g.groupby("coin")["u5"].agg(["mean", "std", "count"])
    r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
    out["coin u5 ra"] = r.round(4)
    return out
