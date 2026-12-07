def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            n = len(b)
            f = b["forecast"].astype(float)
            fcase = ((f.diff() >= 2) & (f > 0)).to_numpy()
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).to_numpy()
            fwd = (c.shift(-20) / c - 1).to_numpy()
            pos = np.arange(n)
            for i in np.where(fcase)[0]:
                rows.append({"coin": coin, "window": w, "win_bars": n, "pos": i,
                             "first80": i < 80, "last20": i >= n - 20,
                             "rc": bool(rc[i]), "fwd": fwd[i],
                             "fc": f[i]})
    d = pd.DataFrame(rows)
    out = {}
    out["cases_total"] = len(d)
    out["cases_last20_lost"] = int(d["last20"].sum())
    out["cases_first80"] = int(d["first80"].sum())
    out["cases_in_rc"] = int(d["rc"].sum())
    out["fwd_inside_stats"] = d.loc[d.fwd.notna(), "fwd"].describe()
    rc_days = 0; coin_days = 0
    per = []
    for coin, wins in data["bars"].items():
        rcd = sum(((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).sum() for b in wins.values())
        tot = sum(len(b) for b in wins.values())
        per.append({"coin": coin, "rc_days": int(rcd), "days": tot,
                    "cases": int((d.coin == coin).sum())})
    p = pd.DataFrame(per).set_index("coin")
    p.loc["all"] = p.sum()
    p["rc_days_per_case"] = p["rc_days"] / p["cases"].replace(0, np.nan)
    out["per_coin"] = p
    lens = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            lens.append(len(b))
    out["window_len"] = pd.Series(lens).describe()
    return out
