def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            r = np.r_[np.nan, c[1:] / c[:-1] - 1]
            rets.append(r[1:])
        drift[coin] = np.nanmean(np.concatenate(rets))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = r / sd
            n = len(b)
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in (1, 2, 3, 5):
                fwd = c.shift(-h) / c - 1
                df = pd.DataFrame({"coin": coin, "win": w, "year": yr, "h": h, "z": z,
                                   "fwd": fwd - drift[coin] * h, "fwd_raw": fwd, "fa": fa,
                                   "pos": np.arange(n), "day": b["timestamp"].astype(str).str[:10]})
                rows.append(df)
    d = pd.concat(rows).dropna(subset=["z", "fwd"])
    out = {}
    d["zb"] = pd.cut(d["z"], [-99, -2, -1, -0.5, 0, 0.5, 1, 2, 99])
    for regname, sub in [("fa", d[d.fa]), ("all", d)]:
        for h in (1, 3, 5):
            s = sub[(sub.h == h)]
            s = s[s.pos % h == 0] if h > 1 else s
            g = s.groupby("zb", observed=True)["fwd"].agg(["count", "mean", "std"])
            g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
            out[f"{regname}_h{h}_by_zbin"] = g.round(4)
    s = d[d.fa & (d.h == 1)]
    up = s[s.z > 0]
    out["fa_h1_up_corr_z_fwd"] = float(np.corrcoef(up.z, up.fwd)[0, 1])
    dn = s[s.z < 0]
    out["fa_h1_down_corr_z_fwd"] = float(np.corrcoef(dn.z, dn.fwd)[0, 1])
    # all-day corr in fa (signed): negative = reversal
    out["fa_h1_all_corr"] = float(np.corrcoef(s.z, s.fwd)[0, 1])
    for h in (1, 3):
        s2 = d[d.fa & (d.h == h)]
        s2 = s2[s2.pos % h == 0] if h > 1 else s2
        u = s2[s2.z > 1]
        g = u.groupby("coin")["fwd"].agg(["count", "mean"])
        g["t"] = u.groupby("coin")["fwd"].apply(lambda x: x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan)
        out[f"fa_h{h}_z>1_by_coin"] = g.round(4)
        g = u.groupby("year")["fwd"].agg(["count", "mean"])
        out[f"fa_h{h}_z>1_by_year"] = g.round(4)
        dd = s2[s2.z < -1]
        out[f"fa_h{h}_z<-1_by_year"] = dd.groupby("year")["fwd"].agg(["count", "mean"]).round(4)
    out["fa_share_days"] = float(d[(d.h == 1)].fa.mean())
    return out
