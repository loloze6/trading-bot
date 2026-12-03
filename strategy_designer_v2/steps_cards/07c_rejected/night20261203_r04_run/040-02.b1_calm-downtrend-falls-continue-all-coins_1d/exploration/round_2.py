import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            rr = ((b["high"] - b["low"]) / c).rolling(30, min_periods=20).mean()
            r3 = c / c.shift(3) - 1
            sc = r3 / rr
            fcst = b["forecast"]
            raw = b.get("debug_info.components.scaled_fall.last_history_value")
            for h in H:
                idx = np.arange(0, len(b) - h, h)
                for i in idx:
                    rows.append(dict(coin=coin, win=w, h=h, ts=b["timestamp"].iloc[i],
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                     sc=sc.iloc[i], f=fcst.iloc[i],
                                     raw=(raw.iloc[i] if raw is not None else np.nan),
                                     alloc=b["postRebalance_current_allocation"].iloc[i],
                                     ex=(c.iloc[i + h] / c.iloc[i] - 1) - drift[(coin, h)]))
    d = pd.DataFrame(rows)
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    fc = d[(d.trend == "falling") & (d.agit == "calm")].copy()

    def tday(x):
        s = x.groupby("day")["ex"].sum()
        n = len(s)
        if n < 3: return np.nan
        return s.mean() / (s.std(ddof=1) / np.sqrt(n))

    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex_pct=100 * g["ex"].mean(), t_days=tday(g)))

    out = {}
    g3 = fc[fc.h == 3].copy()
    g3["fneg"] = g3["f"] < 0
    g3["fell"] = g3["sc"] < 0
    out["h3_fneg_vs_fell"] = g3.groupby(["fneg", "fell"]).apply(summ)
    out["corr_raw_sc"] = float(g3[["raw", "sc"]].dropna().corr().iloc[0, 1]) if g3["raw"].notna().any() else np.nan
    out["corr_f_sc"] = float(g3[["f", "sc"]].dropna().corr().iloc[0, 1])
    out["fneg_by_h"] = fc[fc.f < 0].groupby("h").apply(summ)
    out["fell_by_h"] = fc[fc.sc < 0].groupby("h").apply(summ)
    # gradedness among falls only, h=3 and h=5
    for h in [3, 5]:
        g = fc[(fc.h == h) & (fc.sc < 0)].copy()
        g["q"] = pd.qcut(g["sc"], 3, labels=False)
        out[f"falls_h{h}_terciles"] = g.groupby("q").apply(
            lambda x: pd.concat([summ(x), pd.Series(dict(sc_mean=x["sc"].mean()))]))
        r = stats.spearmanr(-g["sc"], -g["ex"])
        out[f"falls_h{h}_spearman_size_vs_decline"] = f"rho {r.correlation:.3f} p {r.pvalue:.3f} n {len(g)}"
    # by forecast size among f<0
    g = g3[g3.f < 0].copy()
    if len(g) > 10:
        g["q"] = pd.qcut(g["f"], 3, labels=False, duplicates="drop")
        out["fneg_h3_by_f_tercile"] = g.groupby("q").apply(
            lambda x: pd.concat([summ(x), pd.Series(dict(f_mean=x["f"].mean(), sc_mean=x["sc"].mean()))]))
    # held short share in falling calm
    out["fc_share_short"] = float((fc[fc.h == 1].alloc < 0).mean())
    return out
