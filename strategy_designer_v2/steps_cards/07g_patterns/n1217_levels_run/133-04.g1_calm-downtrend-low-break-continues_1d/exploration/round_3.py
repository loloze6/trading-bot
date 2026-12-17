def explore(data):
    import pandas as pd, numpy as np
    H = 5
    allrows = []; ev = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values; lo = b["low"].astype(float).values; hi = b["high"].astype(float).values
            n = len(b)
            fwd = np.full(n, np.nan); fwd[:n-H] = c[H:] / c[:n-H] - 1
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            vol20 = pd.Series(r1).rolling(20).std().values
            ts = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            trend = b["regime_trend"].astype(str).values; ag = b["regime_agitation"].astype(str).values
            grid = np.arange(n) % H == 0
            for i in range(n):
                if grid[i] and not np.isnan(fwd[i]):
                    allrows.append((coin, fwd[i]))
            sl = [i for i in range(2, n-2) if lo[i] < min(lo[i-1], lo[i-2], lo[i+1], lo[i+2])]
            sh = [i for i in range(2, n-2) if hi[i] > max(hi[i-1], hi[i-2], hi[i+1], hi[i+2])]
            last = {"down": -99, "up": -99}
            for t in range(1, n - H):
                for kind, piv, arr in (("down", sl, lo), ("up", sh, hi)):
                    if t - last[kind] < H: continue
                    lv = [arr[i] for i in piv if t - 90 <= i and i + 2 < t]
                    if not lv: continue
                    if kind == "down":
                        cand = [L for L in lv if c[t] < L <= c[t-1]]
                        if not cand: continue
                        L = max(cand); dep = (L - c[t]) / L
                    else:
                        cand = [L for L in lv if c[t] > L >= c[t-1]]
                        if not cand: continue
                        L = min(cand); dep = (c[t] - L) / L
                    tch = sum(1 for x in lv if abs(x / L - 1) <= 0.02)
                    ev.append((coin, kind, ts[t], fwd[t], tch, dep / vol20[t] if vol20[t] > 0 else np.nan,
                               trend[t], trend[t] + " " + ag[t]))
                    last[kind] = t
    drift = pd.DataFrame(allrows, columns=["coin", "f"]).groupby("coin")["f"].mean()
    e = pd.DataFrame(ev, columns=["coin", "kind", "day", "fwd", "tch", "deps", "trend", "reg"])
    e["ux"] = e["fwd"] - e["coin"].map(drift)
    e["sux"] = np.where(e["kind"] == "down", -e["ux"], e["ux"])  # signed in break direction
    def ct(s):
        x = s["sux"]; dv = pd.Series(x.values - x.mean(), index=s["day"].values).groupby(level=0).sum()
        K = len(dv); se = np.sqrt((dv ** 2).sum() * K / max(K - 1, 1)) / len(x)
        return pd.Series({"n": len(x), "days": K, "mean%": 100 * x.mean(), "t_day": x.mean() / se if se > 0 else np.nan})
    e["tbin"] = pd.cut(e["tch"], [0, 1, 2, 100], labels=["1", "2", "3+"])
    out = {}
    out["breaks signed in break dir, by kind x touches"] = e.groupby(["kind", "tbin"]).apply(ct).round(3)
    out["by kind x trend"] = e.groupby(["kind", "trend"]).apply(ct).round(3)
    out["by kind x regime"] = e.groupby(["kind", "reg"]).apply(ct).round(3)
    e["dq"] = e.groupby("kind")["deps"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["by kind x scaled depth tercile"] = e.groupby(["kind", "dq"]).apply(ct).round(3)
    return out
