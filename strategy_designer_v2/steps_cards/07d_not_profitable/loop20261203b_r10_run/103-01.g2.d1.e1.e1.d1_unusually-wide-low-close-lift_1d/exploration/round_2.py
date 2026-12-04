def explore(data):
    import pandas as pd, numpy as np
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b = b.sort_values("ts").reset_index(drop=True)
            b["day"] = b["ts"].dt.floor("D")
            for h in [1, 2, 3, 5]:
                b["fwd%d" % h] = b["close"].shift(-h) / b["close"] - 1
            b["past5"] = b["close"] / b["close"].shift(5) - 1
            b["past3"] = b["close"] / b["close"].shift(3) - 1
            b["past10"] = b["close"] / b["close"].shift(10) - 1
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"]
            b["coin"] = coin; b["window"] = w
            b["year"] = b["ts"].dt.year
            b["g2"] = (np.arange(len(b)) % 2 == 0)
            b["g5"] = (np.arange(len(b)) % 5 == 0)
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    reg = df[df["inreg"]].copy()
    def tst(x):
        x = x.dropna()
        return pd.Series({"n": len(x), "mean%": x.mean()*100,
                          "t": x.mean()/(x.std()/np.sqrt(len(x))) if len(x) > 2 else np.nan})
    # past-return sign split (fall vs rise), all in-regime days (overlapping noted) and grid
    for pc in ["past3", "past5", "past10"]:
        g = reg[reg["g2"]].dropna(subset=[pc, "fwd2"]).copy()
        g["fell"] = np.where(g[pc] < 0, "fell", "rose")
        g["sig"] = g["forecast"] > 0
        out["fwd2_sign_" + pc] = g.groupby(["fell", "sig"])["fwd2"].apply(tst).unstack()
    # graded within fell: signal cases, past5 depth halves
    g = reg[reg["g2"] & (reg["forecast"] > 0)].dropna(subset=["past5", "fwd2"]).copy()
    g["depth"] = pd.qcut(g["past5"], 4, labels=False)
    out["sig_by_past5_quart"] = g.groupby("depth")["fwd2"].apply(tst).unstack()
    # longer horizons for signal after fall vs rise
    for h, gc in [(3, "g2"), (5, "g5")]:
        g = reg[reg[gc]].dropna(subset=["past5", "fwd%d" % h]).copy()
        g["fell"] = np.where(g["past5"] < 0, "fell", "rose")
        g["sig"] = g["forecast"] > 0
        out["fwd%d_sign_past5" % h] = g.groupby(["fell", "sig"])["fwd%d" % h].apply(tst).unstack()
    # simulated contribution book: pos * fwd1, all vs only when past5<0 at signal
    reg["contrib"] = reg["pos"] * reg["fwd1"]
    reg["fellflag"] = reg["past5"] < 0
    def book(sub):
        d = sub.groupby("day")["contrib"].mean().dropna()
        alld = reg.groupby("day")["contrib"].size().index
        d = d.reindex(alld).fillna(0)
        eq = (1 + d).cumprod()
        dd = (eq / eq.cummax() - 1).min()
        yr = eq.iloc[-1] ** (365 / len(d)) - 1
        return pd.Series({"mean_bps": d.mean()*1e4, "sharpe": d.mean()/d.std()*np.sqrt(365),
                          "maxdd": dd, "yearly": yr, "calmar": yr / -dd if dd < 0 else np.nan})
    # position decided at signal bar: tag position days with past5 at the most recent signal bar
    tags = []
    for (c, w), s in reg.groupby(["coin", "window"]):
        s = s.copy()
        last = s["past5"].where(s["forecast"] > 0).ffill()
        s["sigfell"] = last < 0
        tags.append(s)
    r2 = pd.concat(tags)
    out["book_variants"] = pd.DataFrame({
        "all": book(r2),
        "only_after_fall": book(r2[r2["sigfell"]]),
        "only_after_rise": book(r2[~r2["sigfell"]]),
        "only_fc_pos": book(r2[r2["forecast"] > 0]),
    })
    # by year contribution split fall/rise
    r2["grp"] = np.where(r2["sigfell"], "fell", "rose")
    out["contrib_year_grp"] = r2.groupby(["year", "grp"])["contrib"].sum().unstack()
    return out
