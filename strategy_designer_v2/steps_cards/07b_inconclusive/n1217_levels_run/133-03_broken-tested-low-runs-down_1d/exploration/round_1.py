import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    # per-coin drift per horizon: non-overlapping grid over all windows
    drift = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = (np.mean(rs) if rs else np.nan, np.std(rs) if rs else np.nan)
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            fc = b["forecast"].fillna(0).values
            raw = b.get("debug_info.components.break.last_history_value")
            raw = raw.values if raw is not None else np.full(len(b), np.nan)
            n = len(b)
            for start in range(0, n, 5):
                idx = [i for i in range(start, min(start + 5, n)) if fc[i] <= -2]
                if not idx:
                    continue
                i = idx[0]
                r = {"coin": c, "win": w, "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                     "f": -fc[i], "raw": raw[i], "trend": b["regime_trend"].iloc[i],
                     "agit": b["regime_agitation"].iloc[i], "day": i}
                for h in H:
                    if i + h < n:
                        tot = -(cl[i + h] / cl[i] - 1)
                        r[f"u{h}"] = tot + drift[(c, h)][0]
                        r[f"t{h}"] = tot
                # pre-break: 20d return before signal
                r["past20"] = cl[i] / cl[max(0, i - 20)] - 1
                rows.append(r)
    d = pd.DataFrame(rows)
    def summ(g, col="u5"):
        x = g[col].dropna()
        if len(x) < 3:
            return pd.Series({"n": len(x), "mean": x.mean(), "t": np.nan})
        return pd.Series({"n": len(x), "mean": x.mean(),
                          "t": x.mean() / (x.std(ddof=1) / np.sqrt(len(x))),
                          "hit": (x > 0).mean()})
    out = {}
    out["horizons"] = pd.DataFrame({h: summ(d, f"u{h}") for h in H}).T
    out["horizons_total"] = pd.DataFrame({h: summ(d, f"t{h}") for h in H}).T
    out["by_coin"] = d.groupby("coin").apply(summ)
    out["by_year"] = d.groupby("year").apply(summ)
    out["by_trend"] = d.groupby("trend").apply(summ)
    out["by_agit"] = d.groupby("agit").apply(summ)
    out["by_trend_agit"] = d.groupby(["trend", "agit"]).apply(summ)
    d["fq"] = pd.qcut(d["f"].rank(method="first"), 4, labels=False)
    out["by_forecast_q"] = d.groupby("fq").apply(summ)
    d["rq"] = pd.qcut(d["raw"].rank(method="first"), 4, labels=False)
    out["by_raw_q"] = d.groupby("rq").apply(summ)
    d["pq"] = pd.qcut(d["past20"].rank(method="first"), 4, labels=False)
    out["by_past20_q"] = d.groupby("pq").apply(summ)
    out["by_trend_u10"] = d.groupby("trend").apply(lambda g: summ(g, "u10"))
    out["by_trend_u20"] = d.groupby("trend").apply(lambda g: summ(g, "u20"))
    return out
