import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            lr = np.log(c).diff()
            others = []
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col in b:
                    oc = pd.to_numeric(b[col], errors="coerce")
                    others.append(np.log(oc).diff())
            M = pd.concat([lr] + others, axis=1)
            mkt1 = M.mean(axis=1, skipna=True)
            mkt3 = mkt1.rolling(3).sum()
            own3 = lr.rolling(3).sum()
            gap3 = mkt3 - own3
            gsw = gap3.abs().shift(1).rolling(60, min_periods=20).mean()
            msw = mkt3.abs().shift(1).rolling(60, min_periods=20).mean()
            mfwd3 = mkt1.shift(-3).rolling(3).sum()
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "f": b["forecast"].astype(float), "trend": b["regime_trend"],
                              "agit": b["regime_agitation"], "mkt3": mkt3, "own3": own3,
                              "gapz": gap3 / gsw, "mz": mkt3 / msw, "mfwd3": mfwd3})
            d["r3"] = c.shift(-3) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    g = D[D.pos % 3 == 0]
    mu = g.groupby("coin")["r3"].mean()
    D["x3"] = D["r3"] - D["coin"].map(mu)
    mmu = g["mfwd3"].mean()
    case = D[(D.trend == "rising") & (D.f != 0) & (D.pos % 3 == 0)].dropna(subset=["x3", "gapz"]).copy()
    case["sgn"] = np.sign(case.f)
    case["lagz"] = case.sgn * case.gapz  # >0 coin behind market in market's direction
    case["sx"] = case.sgn * case.x3
    case["smf"] = case.sgn * (case.mfwd3 - mmu)
    case["rel"] = case.sgn * (case.x3 - (case.mfwd3 - mmu))  # coin vs market after
    out = {}
    def tday(sub, col):
        ds = sub[col].groupby(sub.day).sum()
        n = len(ds)
        return pd.Series({"cases": len(sub), "days": n, "mean": sub[col].mean(),
                          "t": ds.mean() / (ds.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan})
    case["lq"] = pd.qcut(case.lagz, 5, labels=["q1ahead", "q2", "q3", "q4", "q5lagged"])
    out["by_lag_quint_coin"] = pd.DataFrame({k: tday(s, "sx") for k, s in case.groupby("lq")}).T
    out["by_lag_quint_mktafter"] = pd.DataFrame({k: tday(s, "smf") for k, s in case.groupby("lq")}).T
    out["by_lag_quint_rel"] = pd.DataFrame({k: tday(s, "rel") for k, s in case.groupby("lq")}).T
    # graded: signed lag weighted (the idea of lag-scaled forecast)
    case["lagw"] = case.lagz.clip(-2, 2) * case.sx
    out["lag_weighted_all"] = tday(case, "lagw").to_frame("v").T
    pos = case[case.lagz > 0]
    out["lag_pos_only"] = pd.DataFrame({"sx": tday(pos, "sx"), "rel": tday(pos, "rel"), "smf": tday(pos, "smf"),
                                        "lagw": tday(pos, "lagw")}).T
    out["lag_pos_by_year"] = pd.DataFrame({k: tday(s, "sx") for k, s in pos.groupby("year")}).T
    out["lag_pos_by_side"] = pd.DataFrame({k: tday(s, "sx") for k, s in pos.groupby("sgn")}).T
    out["lag_pos_by_agit"] = pd.DataFrame({k: tday(s, "sx") for k, s in pos.groupby("agit")}).T
    out["corr_lagz_sx"] = pd.Series({"spearman": stats.spearmanr(case.lagz, case.sx)[0],
                                     "n": len(case)})
    return out
