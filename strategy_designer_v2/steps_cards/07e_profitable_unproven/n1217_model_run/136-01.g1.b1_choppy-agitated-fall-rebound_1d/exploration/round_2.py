def explore(data):
    import numpy as np, pandas as pd
    out = {}
    ev = []
    bk = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            s20 = r.rolling(20).std()
            z = (-r / s20).where(r < 0, 0.0)
            reg6 = b["regime_trend"] + " " + b["regime_agitation"]
            pos = b["postRebalance_current_allocation"].fillna(0)
            v = b["postRebalance_total_value"]
            bn = v.shift(-1) / v - 1
            bk.append(pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"], "z": z, "pos": pos, "bn": bn,
                                    "reg6": reg6, "rn": c.shift(-1) / c - 1}))
            for h in [1, 2]:
                fr = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                ev.append(pd.DataFrame({"coin": coin, "h": h, "z": z.iloc[idx].values, "fr": fr.iloc[idx].values,
                                        "reg6": reg6.iloc[idx].values, "ts": b["timestamp"].iloc[idx].values,
                                        "w": w}))
    B = pd.concat(bk)
    B = B[(B.reg6 == "choppy agitated") & B.bn.notna()]
    B["zq"] = pd.cut(B["z"], [-0.01, 0.0001, 1, 99], labels=["no fall", "fall<1", "fall>=1"])
    B["contrib"] = B["bn"]
    out["book_gain_by_today_fall"] = B.groupby("zq", observed=True).agg(coindays=("bn", "size"), mean_pos=("pos", "mean"),
        sum_bn=("bn", "sum"), mean_bn_bps=("bn", lambda x: x.mean() * 1e4), mean_rn_bps=("rn", lambda x: x.mean() * 1e4))
    E = pd.concat(ev)
    E = E[E.fr.notna()]
    E["un"] = E.fr - E.groupby(["coin", "h"])["fr"].transform("mean")
    def ct(x):
        d = x.groupby("ts")["un"].sum()
        m = x["un"].mean(); n = len(x)
        se = np.sqrt((d - d.index.map(x.groupby("ts").size()) * m).pow(2).sum()) / n
        return pd.Series({"n": n, "days": len(d), "mean_un_pct": m * 100, "t_clustered": m / se if se > 0 else np.nan})
    F = E[E.z > 0].copy()
    F["zq"] = pd.cut(F.z, [0, 1, 99], labels=["<1", ">=1"])
    out["falls_h1h2_by_reg_zq"] = F.groupby(["h", "reg6", "zq"], observed=True).apply(ct)
    CA = F[(F.reg6 == "choppy agitated") & (F.h == 1)]
    out["CA_h1_by_window_z>=1"] = CA[CA.z >= 1].groupby("w").apply(lambda x: pd.Series({"n": len(x), "mean_un_pct": x.un.mean() * 100}))
    out["CA_h1_by_coin_z>=1"] = CA[CA.z >= 1].groupby("coin").apply(lambda x: pd.Series({"n": len(x), "mean_un_pct": x.un.mean() * 100}))
    from scipy.stats import spearmanr
    out["CA_h1_spearman"] = spearmanr(CA.z, CA.un).correlation
    AG = F[F.reg6.str.endswith("agitated") & (F.h == 1)]
    out["agitated_h1_spearman"] = spearmanr(AG.z, AG.un).correlation
    return out
