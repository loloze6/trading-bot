import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            vals = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd = r.rolling(30, min_periods=15).std()
            z = r / sd
            col = "debug_info.components.rise_usual.last_history_value"
            zr = b[col] if col in b else pd.Series(np.nan, index=b.index)
            z = zr.where(zr.notna(), z)
            fall = (b["regime"] == "unknown")
            for i in range(len(b)):
                rec = {"coin": coin, "win": w, "pos": i, "z": z.iloc[i], "fall": bool(fall.iloc[i]),
                       "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                       "sdrel": sd.iloc[i] / sd.median() if sd.median() > 0 else np.nan}
                for h in H:
                    if i + h < len(b):
                        rec[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]
                # day-by-day: return from day 1 to day 3
                if i + 3 < len(b):
                    rec["d2_3"] = c.iloc[i + 3] / c.iloc[i + 1] - 1
                rows.append(rec)
    df = pd.DataFrame(rows)
    out = {}
    def summ(g, col):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    # grid on 3
    g3 = df[df["pos"] % 3 == 0]
    fu = g3[g3["fall"] & (g3["z"] > 0)].copy()
    fu["zb"] = pd.cut(fu["z"], [0, 0.5, 1, 1.5, 2, 3, 20])
    out["falling up days, 3d unusual by z bucket (long sign)"] = fu.groupby("zb").apply(lambda g: summ(g, "f3"))
    fd = g3[g3["fall"] & (g3["z"] < 0)].copy()
    fd["zb"] = pd.cut(fd["z"], [-20, -3, -2, -1.5, -1, -0.5, 0])
    out["falling down days, 3d unusual by z bucket"] = fd.groupby("zb").apply(lambda g: summ(g, "f3"))
    nf = g3[~g3["fall"] & (g3["z"] > 0)].copy()
    nf["zb"] = pd.cut(nf["z"], [0, 0.5, 1, 1.5, 2, 3, 20])
    out["non-falling up days, 3d by z"] = nf.groupby("zb").apply(lambda g: summ(g, "f3"))
    # horizons for big rises in falling (z>1.5), each on own grid
    hr = []
    for h in H:
        gh = df[(df["pos"] % h == 0) & df["fall"]]
        for lab, m in [("z>1.5", gh["z"] > 1.5), ("0<z<=1.5", (gh["z"] > 0) & (gh["z"] <= 1.5)), ("z<-1.5", gh["z"] < -1.5)]:
            s = summ(gh[m], f"f{h}"); s["h"] = h; s["grp"] = lab; hr.append(s)
    out["falling, by horizon and group (long sign)"] = pd.DataFrame(hr)
    big = fu[fu["z"] > 1.0]
    out["falling z>1 by coin"] = big.groupby("coin").apply(lambda g: summ(g, "f3"))
    out["falling z>1 by year"] = big.groupby("year").apply(lambda g: summ(g, "f3"))
    fu["agit"] = np.where(fu["sdrel"] > 1, "agitated", "calm")
    out["falling up z>1 by agitation"] = fu[fu["z"] > 1].groupby("agit").apply(lambda g: summ(g, "f3"))
    out["falling up z>1: day2-3 raw return"] = summ(big, "d2_3")
    out["falling up corr z vs f3 (spearman)"] = float(stats.spearmanr(fu["z"], fu["f3"], nan_policy="omit")[0])
    return out
