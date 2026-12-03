def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = 10
    drift = {}
    sdh = {}
    for coin, ws in bars.items():
        vals = []
        for w, b in ws.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            vals += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(vals)
        sdh[coin] = np.std(vals, ddof=1)
    rows = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            z3 = (c / c.shift(3) - 1) / sd
            r20 = c / c.shift(20) - 1
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            fwd = c.shift(-H) / c - 1
            fc = b["forecast"]
            n = len(b)
            for g0 in range(0, n, H):
                cell = range(g0, min(g0 + H, n))
                # all regime grid starts (unconditional short in regime)
                i = g0
                if reg[i] and pd.notna(fwd[i]):
                    rows.append(dict(kind="regime_any", coin=coin, window=w, i=i, z3=z3[i], fc=fc[i], r20=r20[i],
                                     unus=-(fwd[i] - drift[coin]), tot=-fwd[i], str_=-(fwd[i] - drift[coin]) / sdh[coin],
                                     day=str(b["timestamp"][i])[:10]))
                # first short bet in cell (forecast turning negative / deepening by >=2)
                for j in cell:
                    if reg[j] and fc[j] <= -2 and (j == 0 or fc[j] - min(0, fc[j - 1]) <= -2) and pd.notna(fwd[j]):
                        rows.append(dict(kind="signal", coin=coin, window=w, i=j, z3=z3[j], fc=fc[j], r20=r20[j],
                                         unus=-(fwd[j] - drift[coin]), tot=-fwd[j], str_=-(fwd[j] - drift[coin]) / sdh[coin],
                                         day=str(b["timestamp"][j])[:10]))
                        break
    df = pd.DataFrame(rows)

    def summ(g):
        d = g.groupby("day")["unus"].sum()
        n = len(d)
        t = d.mean() / (d.std(ddof=1) / np.sqrt(n)) if n > 1 else np.nan
        return pd.Series(dict(n=len(g), days=n, unus=g["unus"].mean(), tot=g["tot"].mean(),
                              strength=g["str_"].mean(), t_day=t))

    out = {}
    out["by_kind"] = df.groupby("kind").apply(summ)
    out["by_kind_coin"] = df.groupby(["kind", "coin"]).apply(summ)
    s = df[df.kind == "signal"].copy()
    s["fcbin"] = pd.qcut(s["fc"].rank(method="first"), 3, labels=["deep", "mid", "shallow"])
    out["signal_by_fc_tercile"] = s.groupby("fcbin").apply(summ)
    s["r20bin"] = pd.qcut(s["r20"].rank(method="first"), 3, labels=["low_r20", "mid_r20", "high_r20"])
    out["signal_by_prior20d_return"] = s.groupby("r20bin").apply(summ)
    out["signal_rho_fc_unus"] = pd.Series(dict(rho=stats.spearmanr(-s.fc, s.unus)[0],
                                              p=stats.spearmanr(-s.fc, s.unus)[1]))
    a = df[df.kind == "regime_any"].copy()
    a["r20bin"] = pd.qcut(a["r20"].rank(method="first"), 3, labels=["low_r20", "mid_r20", "high_r20"])
    out["regime_any_by_prior20d_return"] = a.groupby("r20bin").apply(summ)
    return out
