import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; o = b["open"].values; h = b["high"].values; l = b["low"].values
            n = len(b)
            ret1 = pd.Series(c).pct_change()
            vol20 = ret1.rolling(20, min_periods=10).std().values
            for t in range(n):
                r = {"coin": coin, "win": w, "pos": t,
                     "trend": b["regime_trend"].iat[t], "agit": b["regime_agitation"].iat[t],
                     "drop": (o[t]-l[t])/o[t] if o[t] > 0 else np.nan,
                     "rec": (c[t]-l[t])/(o[t]-l[t]) if o[t] > l[t] else np.nan,
                     "shadow": (min(o[t], c[t])-l[t])/c[t],
                     "vol": vol20[t], "dayret": ret1.iat[t]}
                for hz in (1, 3, 5, 10):
                    r[f"f{hz}"] = c[t+hz]/c[t]-1 if t+hz < n else np.nan
                    r[f"g{hz}"] = (t % hz == 0)
                rows.append(r)
    df = pd.DataFrame(rows)
    out = {}
    # coin drift per horizon over all windows (grid)
    for hz in (1, 3, 5, 10):
        m = df[df[f"g{hz}"]].groupby("coin")[f"f{hz}"].mean()
        df[f"x{hz}"] = df[f"f{hz}"] - df["coin"].map(m)
    ca = df[(df.trend == "choppy") & (df.agit == "agitated")].copy()
    ca["shadow_v"] = ca["shadow"]/ca["vol"]
    ca["drop_v"] = ca["drop"]/ca["vol"]
    out["n_ca_days"] = len(ca)
    def summ(sub, label):
        res = {}
        for hz in (1, 3, 5, 10):
            s = sub[sub[f"g{hz}"]][f"x{hz}"].dropna()
            t = s.mean()/(s.std()/np.sqrt(len(s))) if len(s) > 2 else np.nan
            res[f"h{hz}_mean%"] = round(100*s.mean(), 3); res[f"h{hz}_t"] = round(t, 2); res[f"h{hz}_n"] = len(s)
        return pd.Series(res, name=label)
    # all CA days baseline
    tbl = [summ(ca, "all_CA")]
    sharp = ca[ca["drop"] >= 0.05]
    tbl.append(summ(sharp, "drop>=5%"))
    for lo, hi, lab in [(0, 0.33, "rec<1/3"), (0.33, 0.67, "rec mid"), (0.67, 10, "rec>2/3")]:
        tbl.append(summ(sharp[(sharp.rec >= lo) & (sharp.rec < hi)], "drop5 " + lab))
    # shadow vs vol quantiles on all CA days
    ca["sq"] = pd.qcut(ca["shadow_v"], 5, labels=False, duplicates="drop")
    for q in sorted(ca["sq"].dropna().unique()):
        tbl.append(summ(ca[ca.sq == q], f"shadow_v q{int(q)}"))
    ca["dq"] = pd.qcut(ca["drop_v"], 5, labels=False, duplicates="drop")
    for q in sorted(ca["dq"].dropna().unique()):
        tbl.append(summ(ca[ca.dq == q], f"drop_v q{int(q)}"))
    ca["rq"] = pd.qcut(ca["dayret"]/ca["vol"], 5, labels=False, duplicates="drop")
    for q in sorted(ca["rq"].dropna().unique()):
        tbl.append(summ(ca[ca.rq == q], f"dayret_v q{int(q)}"))
    out["CA groups (excess, %)"] = pd.DataFrame(tbl)
    # correlations, every-bar grid per horizon
    cr = {}
    for hz in (1, 3, 5, 10):
        s = ca[ca[f"g{hz}"]].dropna(subset=[f"x{hz}", "shadow_v", "rec"])
        r1 = stats.spearmanr(s["shadow_v"], s[f"x{hz}"])
        s2 = s[s["drop"] >= 0.05]
        r2 = stats.spearmanr(s2["rec"], s2[f"x{hz}"]) if len(s2) > 5 else (np.nan, np.nan)
        r3 = stats.spearmanr(s["dayret"]/s["vol"], s[f"x{hz}"])
        cr[f"h{hz}"] = {"shadow_v rho": r1[0], "p": r1[1], "rec|drop5 rho": r2[0], "p2": r2[1], "n2": len(s2),
                        "dayret_v rho": r3[0], "p3": r3[1], "n": len(s)}
    out["spearman"] = pd.DataFrame(cr).T.round(3)
    # by coin, drop>=5 h3
    s = sharp[sharp.g3]
    out["drop5 by coin h3"] = s.groupby("coin")["x3"].agg(["count", "mean"]).round(4)
    return out
