def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            o3 = O / O.shift(3) - 1
            up = (o3 > 0).sum(axis=1); dn = (o3 < 0).sum(axis=1); n = o3.notna().sum(axis=1)
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r3": c / c.shift(3) - 1,
                "share_up": up / n.replace(0, np.nan),
                "net": (up - dn) / n.replace(0, np.nan),
                "mkt3": o3.mean(axis=1),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            for h in H:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for h in H:
        g = d[d.pos % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        d[f"u{h}"] = d[f"f{h}"] - d.coin.map(drift)
    def tstat(sub, h):
        s = sub[sub.pos % h == 0].dropna(subset=[f"u{h}"])
        if len(s) < 10: return (len(s), np.nan, np.nan, np.nan)
        dd = s.groupby("day")[f"u{h}"].sum()
        # t clustered by day
        m = s[f"u{h}"].mean()
        se = np.sqrt(((dd - dd.index.map(s.groupby("day").size()) * m) ** 2).sum()) / len(s)
        return (len(s), dd.shape[0], m * 100, m / se if se > 0 else np.nan)
    out = {}
    d["own"] = np.where(d.r3 > 0, "up", "down")
    d["breadth"] = pd.cut(d.share_up, [-0.01, 0.2, 0.5, 0.8, 1.01], labels=["<=.2", ".2-.5", ".5-.8", ">.8"])
    res = []
    for tr in ["choppy", "rising", "falling", "all"]:
        sub0 = d if tr == "all" else d[d.trend == tr]
        for own in ["up", "down"]:
            for br in ["<=.2", ".2-.5", ".5-.8", ">.8"]:
                sub = sub0[(sub0.own == own) & (sub0.breadth == br)]
                for h in [1, 5, 10]:
                    n, nd, m, t = tstat(sub, h)
                    res.append([tr, own, br, h, n, m, t])
    out["unusual move (long dir, %) by trend/own3d/breadth_up/h"] = pd.DataFrame(res, columns=["trend","own","breadth","h","n","mean%","t"]).round(3)
    # relative move: own r3 minus market r3; does the coin's excess revert?
    d["rel3"] = d.r3 - d.mkt3
    res2 = []
    for tr in ["choppy", "all"]:
        sub0 = d if tr == "all" else d[d.trend == tr]
        for h in [1, 3, 5, 10]:
            s = sub0[sub0.pos % h == 0].dropna(subset=["rel3", f"u{h}", "mkt3"])
            rho1 = stats.spearmanr(s.rel3, s[f"u{h}"])
            rho2 = stats.spearmanr(s.mkt3, s[f"u{h}"])
            res2.append([tr, h, len(s), rho1[0], rho1[1], rho2[0], rho2[1]])
    out["spearman fwd unusual vs rel3 and mkt3"] = pd.DataFrame(res2, columns=["trend","h","n","rho_rel3","p","rho_mkt3","p2"]).round(4)
    return out
