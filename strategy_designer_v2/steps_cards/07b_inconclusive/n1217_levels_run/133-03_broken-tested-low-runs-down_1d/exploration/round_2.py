import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    H = [5, 10, 20]
    drift = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
    out = {}
    out["drift_by_coin"] = pd.DataFrame({h: {c: drift[(c, h)] for c in bars} for h in H})
    def cases(h):
        rows = []
        for c, ws in bars.items():
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                cl = b["close"].values
                fc = b["forecast"].fillna(0).values
                raw = b.get("debug_info.components.break.last_history_value")
                raw = raw.values if raw is not None else np.full(len(b), np.nan)
                n = len(b)
                for start in range(0, n, h):
                    idx = [i for i in range(start, min(start + h, n)) if fc[i] <= -2]
                    if not idx:
                        continue
                    i = idx[0]
                    if i + h >= n:
                        continue
                    tot = -(cl[i + h] / cl[i] - 1)
                    first = (i == 0) or (fc[i - 1] > -2)
                    rows.append({"coin": c, "win": w, "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                                 "tot": tot, "u": tot + drift[(c, h)], "f": -fc[i], "raw": raw[i],
                                 "agit": b["regime_agitation"].iloc[i], "trend": b["regime_trend"].iloc[i],
                                 "first": first})
        return pd.DataFrame(rows)
    def summ(g, col):
        x = g.groupby("day")[col].sum()
        n = len(x)
        m = g[col].mean()
        se = np.sqrt(((g.groupby("day")[col].sum() - g.groupby("day")[col].count() * m) ** 2).sum()) / len(g)
        return pd.Series({"cases": len(g), "days": n, "mean": m, "t_pooled": m / se if se > 0 else np.nan,
                          "hit": (g[col] > 0).mean()})
    for h in H:
        d = cases(h)
        out[f"h{h}_all"] = pd.DataFrame({"u": summ(d, "u"), "tot": summ(d, "tot")}).T
        out[f"h{h}_agit_u"] = d.groupby("agit").apply(lambda g: summ(g, "u"))
        out[f"h{h}_agit_tot"] = d.groupby("agit").apply(lambda g: summ(g, "tot"))
        if h == 10:
            out["h10_first_u"] = d.groupby("first").apply(lambda g: summ(g, "u"))
            cal = d[d["agit"] == "calm"].copy()
            cal["rq"] = pd.qcut(cal["raw"].rank(method="first"), 3, labels=False)
            out["h10_calm_rawtercile_u"] = cal.groupby("rq").apply(lambda g: summ(g, "u"))
            out["h10_win_u"] = d.groupby("win").apply(lambda g: pd.Series({"n": len(g), "mean": g["u"].mean()}))
    return out
