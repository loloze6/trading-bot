import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            cols = ["close"] + [c for c in b.columns if c.startswith("other_close_")]
            C = b[cols].astype(float)
            lr = np.log(C).diff()
            for H in (1, 3, 5, 10):
                pass
            r3 = np.log(C / C.shift(3))
            mkt = r3.mean(axis=1, skipna=True)
            breadth = (np.sign(r3).gt(0).sum(axis=1) - np.sign(r3).lt(0).sum(axis=1)) / r3.notna().sum(axis=1)
            own = r3["close"]
            gap = mkt - own
            mz = mkt / mkt.abs().shift(1).rolling(60, min_periods=20).mean()
            gz = gap / gap.abs().shift(1).rolling(60, min_periods=20).mean()
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for H in (1, 3, 5, 10):
                fwd = b["close"].shift(-H) / b["close"] - 1
                # forward market (other coins mean simple return)
                fm = (C.shift(-H) / C - 1).drop(columns="close").mean(axis=1)
                idx = np.arange(0, len(b), H)
                d = pd.DataFrame({"coin": coin, "w": w, "H": H, "fwd": fwd.iloc[idx].values,
                                  "fmkt": fm.iloc[idx].values,
                                  "mkt": mkt.iloc[idx].values, "mz": mz.iloc[idx].values,
                                  "breadth": breadth.iloc[idx].values, "gap": gap.iloc[idx].values,
                                  "gz": gz.iloc[idx].values, "day": day.iloc[idx].values,
                                  "yr": yr.iloc[idx].values,
                                  "trend": b["regime_trend"].iloc[idx].values,
                                  "agit": b["regime_agitation"].iloc[idx].values})
                rows.append(d)
    D = pd.concat(rows, ignore_index=True).dropna(subset=["fwd", "mkt", "gap"])
    drift = D.groupby(["coin", "H"])["fwd"].transform("mean")
    D["ex"] = D["fwd"] - drift
    fdrift = D.groupby(["coin", "H"])["fmkt"].transform("mean")
    D["exm"] = D["fmkt"] - fdrift
    D["rel"] = D["fwd"] - D["fmkt"]  # coin vs market forward

    def tcl(v, days):
        v = pd.Series(np.asarray(v, float)); dd = pd.Series(np.asarray(days))
        m = v.mean(); n = len(v)
        s = (v - m).groupby(dd.values).sum()
        G = len(s)
        if G < 3: return (m, np.nan, n, G)
        se = np.sqrt((s**2).sum() * G / (G - 1)) / n
        return (m, m / se, n, G)

    out = {}
    res = []
    for H in (1, 3, 5, 10):
        S = D[D.H == H]
        for name, sig in [("mkt_mom", S["mkt"]), ("laggard_gap", S["gap"])]:
            s = np.sign(sig)
            for lab, mask in [("all", s != 0), ("sig>0", s > 0), ("sig<0", s < 0)]:
                for oc in ["ex", "rel", "exm"]:
                    m, t, n, G = tcl((S.loc[mask, oc] * s[mask]).values, S.loc[mask, "day"].values)
                    res.append({"H": H, "signal": name, "part": lab, "outcome": oc, "mean%": m*100, "t": t, "n": n, "days": G})
    out["signed_outcome_by_signal"] = pd.DataFrame(res)
    # laggard gap in broad move: H=3, by terciles of |gz| within broad moves (|breadth|>0.5)
    S = D[(D.H == 3)].dropna(subset=["gz", "mz"]).copy()
    S["broad"] = S["breadth"].abs() > 0.5
    S["sgap"] = np.sign(S["gap"])
    S["q"] = pd.qcut(S["gz"].abs(), 3, labels=["lo", "mid", "hi"])
    r2 = []
    for (br, q), g in S.groupby(["broad", "q"], observed=True):
        for oc in ["ex", "rel"]:
            m, t, n, G = tcl((g[oc] * g["sgap"]).values, g["day"].values)
            r2.append({"broad": br, "gap_tercile": q, "outcome": oc, "mean%": m*100, "t": t, "n": n})
    out["H3_gap_by_breadth_size"] = pd.DataFrame(r2)
    S["mq"] = pd.qcut(S["mz"], 5, labels=False)
    r3 = []
    for q, g in S.groupby("mq"):
        m, t, n, G = tcl(g["ex"].values, g["day"].values)
        m2, t2, _, _ = tcl(g["exm"].values, g["day"].values)
        r3.append({"mz_quintile": q, "mz_mean": g["mz"].mean(), "coin_ex%": m*100, "t": t, "mkt_ex%": m2*100, "t_mkt": t2, "n": n})
    out["H3_coin_ex_by_market_move_quintile"] = pd.DataFrame(r3)
    r4 = []
    for key in ["trend", "agit", "yr"]:
        for k, g in S.groupby(key):
            m, t, n, G = tcl((g["ex"] * np.sign(g["mkt"])).values, g["day"].values)
            m2, t2, _, _ = tcl((g["rel"] * g["sgap"]).values, g["day"].values)
            r4.append({"by": key, "k": k, "mom_signed%": m*100, "t_mom": t, "gap_rel%": m2*100, "t_gap": t2, "n": n})
    out["H3_by_regime_year"] = pd.DataFrame(r4)
    return out
