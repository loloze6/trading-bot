import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    Ls = [1, 3, 7, 14, 30]
    Hs = [1, 3, 7, 14]
    recs = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = np.log(df["close"].astype(float).values)
            oc = np.log(df[[f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in df]].astype(float).values)
            n = len(df)
            tr = df["regime_trend"].values
            ag = df["regime_agitation"].values
            # volatility: 30d std of daily log returns
            r1 = np.r_[np.nan, np.diff(c)]
            vol = pd.Series(r1).rolling(30, min_periods=20).std().values
            ts = pd.to_datetime(df["timestamp"])
            for H in Hs:
                for t in range(0, n - H, H):
                    fo = c[t + H] - c[t]
                    fon = oc[t + H] - oc[t]
                    fwd_rel = fo - np.nanmean(fon) if np.isfinite(fon).any() else np.nan
                    for L in Ls:
                        if t - L < 0:
                            continue
                        g = (c[t] - c[t - L])
                        go = oc[t] - oc[t - L]
                        if not np.isfinite(go).any():
                            continue
                        gap = g - np.nanmean(go)
                        recs.append((coin, w, H, L, t, str(ts[t].date()), ts[t].dayofweek, tr[t], ag[t],
                                     gap, g, np.nanmean(go), fwd_rel, fo, vol[t]))
    d = pd.DataFrame(recs, columns=["coin","w","H","L","t","day","wd","trend","agit","gap","own","mkt",
                                    "fwd_rel","fwd_own","vol"]).dropna(subset=["gap","fwd_rel"])
    d["gz"] = d["gap"] / (d["vol"] * np.sqrt(d["L"]))
    d["v"] = -d["gz"].clip(-4, 4) * d["fwd_rel"]  # fade payoff, positive = gives back

    def tday(sub):
        s = sub.groupby("day")["v"].sum()
        if len(s) < 5: return (np.nan, np.nan, len(s))
        return (s.mean(), s.mean() / (s.std(ddof=1) / np.sqrt(len(s))), len(s))

    out = {}
    # 1) fade t by L x H, all regimes
    rows = []
    for (H, L), sub in d.groupby(["H", "L"]):
        m, t, nd = tday(sub)
        rho = stats.spearmanr(sub["gap"], sub["fwd_rel"], nan_policy="omit")[0]
        rows.append((H, L, len(sub), nd, m, t, rho))
    out["fade_t_by_H_L_all"] = pd.DataFrame(rows, columns=["H","L","cases","days","mean_v","t_v","rho_gap_fwdrel"])

    # 2) by trend regime, L x H
    rows = []
    for (tr, H, L), sub in d.groupby(["trend", "H", "L"]):
        m, t, nd = tday(sub)
        rows.append((tr, H, L, len(sub), nd, round(t, 2) if t == t else t))
    tb = pd.DataFrame(rows, columns=["trend","H","L","cases","days","t_v"])
    out["fade_t_by_trend"] = tb.pivot_table(index=["trend","H"], columns="L", values="t_v")

    # 3) by agitation, L x H
    rows = []
    for (a, H, L), sub in d.groupby(["agit", "H", "L"]):
        m, t, nd = tday(sub)
        rows.append((a, H, L, t))
    out["fade_t_by_agit"] = pd.DataFrame(rows, columns=["agit","H","L","t_v"]).pivot_table(index=["agit","H"], columns="L", values="t_v")

    # 4) combined regime, L=7,H=7 and L=3,H=3
    rows = []
    for (tr, a), sub0 in d.groupby(["trend", "agit"]):
        for (L, H) in [(7,7),(3,3),(14,7),(1,1),(30,14)]:
            sub = sub0[(sub0.L==L)&(sub0.H==H)]
            m, t, nd = tday(sub)
            rows.append((tr, a, f"L{L}H{H}", len(sub), t))
    out["fade_t_by_box"] = pd.DataFrame(rows, columns=["trend","agit","LH","cases","t_v"]).pivot_table(index=["trend","agit"], columns="LH", values="t_v")

    # 5) quintiles of gap z, L=7 H=7, choppy vs others: mean fwd_rel
    s = d[(d.L==7)&(d.H==7)].copy()
    s["q"] = pd.qcut(s["gz"], 5, labels=False)
    s["grp"] = np.where(s.trend=="choppy","choppy","other")
    out["q_L7H7_fwd_rel_pct"] = (s.groupby(["grp","q"])["fwd_rel"].agg(["mean","count"]).assign(mean=lambda x: x["mean"]*100))
    # own fwd (not relative) by quintile
    out["q_L7H7_fwd_own_pct"] = s.groupby(["grp","q"])["fwd_own"].mean().unstack()*100
    # 6) market move (others' mean) as predictor of coin's own fwd: L7 H7, L3H3
    rows=[]
    for (H,L), sub in d.groupby(["H","L"]):
        x = sub["mkt"]; y = sub["fwd_own"]
        r, p = stats.pearsonr(x, y)
        rows.append((H,L,len(sub),r))
    out["mkt_move_vs_own_fwd_corr"] = pd.DataFrame(rows, columns=["H","L","n","r"])
    return out
