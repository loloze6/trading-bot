def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["cl"] = (b["close"] - b["low"]) / rng
            r1 = b["close"].pct_change()
            b["r1"] = r1
            b["sd20"] = r1.rolling(20, min_periods=10).std().shift(1)
            b["zr"] = r1 / b["sd20"]
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            for h in [1, 2, 3, 5]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b[["coin", "win", "pos", "cl", "r1", "zr", "yr", "rc", "f1", "f2", "f3", "f5"]])
    df = pd.concat(rows, ignore_index=True)
    # normal drift per coin per h, non-overlapping grid all windows
    for h in [1, 2, 3, 5]:
        g = df[df["pos"] % h == 0].groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(g)
    out = {}
    rc = df[df["rc"]].copy()
    out["rc bars per coin"] = rc.groupby("coin").size()
    # by close-location quintile, grid per horizon
    res = {}
    for h in [1, 2, 3, 5]:
        s = rc[(rc["pos"] % h == 0)].dropna(subset=["cl", f"x{h}"]).copy()
        s["q"] = pd.qcut(s["cl"], 5, labels=False)
        m = s.groupby("q")[f"x{h}"].agg(["mean", "count"])
        res[f"h{h} mean"] = m["mean"]
        sl = stats.linregress(s["cl"], s[f"x{h}"])
        res[f"h{h} n"] = m["count"]
        out[f"h{h} slope on cl, t"] = f"{sl.slope:.5f} t={sl.slope/sl.stderr:.2f} n={len(s)}"
    out["excess by cl quintile per horizon"] = pd.DataFrame(res)
    s = rc[rc["pos"] % 2 == 0].dropna(subset=["cl", "x2", "zr"]).copy()
    s["qc"] = pd.qcut(s["cl"], 3, labels=["lowC", "midC", "hiC"])
    s["qz"] = pd.qcut(s["zr"], 3, labels=["lowZ", "midZ", "hiZ"])
    out["x2 cl x zr tercile mean"] = s.pivot_table(index="qc", columns="qz", values="x2", aggfunc="mean")
    out["x2 cl x zr tercile n"] = s.pivot_table(index="qc", columns="qz", values="x2", aggfunc="count")
    s["prod"] = s["cl"] * s["zr"].clip(lower=0)
    sl = stats.linregress(s["zr"], s["x2"])
    out["h2 slope on zr"] = f"{sl.slope:.5f} t={sl.slope/sl.stderr:.2f}"
    sl = stats.linregress(s["prod"], s["x2"])
    out["h2 slope on cl*max(zr,0)"] = f"{sl.slope:.5f} t={sl.slope/sl.stderr:.2f}"
    s["up"] = np.where(s["r1"] > 0, "up", "down")
    out["x2 by up/down and cl tercile"] = s.pivot_table(index="qc", columns="up", values="x2", aggfunc=["mean", "count"])
    out["x2 hiC by coin"] = s[s["qc"] == "hiC"].groupby("coin")["x2"].agg(["mean", "count"])
    out["x2 by year and cl tercile"] = s.pivot_table(index="yr", columns="qc", values="x2", aggfunc="mean")
    out["x2 by cl tercile raw f2"] = s.groupby("qc")["f2"].agg(["mean", "count"])
    # all regimes comparison
    a = df[df["pos"] % 2 == 0].dropna(subset=["cl", "x2"]).copy()
    a["qc"] = pd.qcut(a["cl"], 3, labels=["lowC", "midC", "hiC"])
    out["all bars x2 by rc and cl tercile"] = a.pivot_table(index="qc", columns="rc", values="x2", aggfunc="mean")
    return out
