import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float)
            allr.append(c.pct_change().dropna())
        drift1 = pd.concat(allr).mean() if allr else 0.0
        for w, b in wins.items():
            b = b.copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r1 = c.pct_change()
            vol30 = r1.rolling(30, min_periods=20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "z1": r1 / vol30,
                "z3": (c / c.shift(3) - 1) / (vol30 * np.sqrt(3)),
                "z10": (c / c.shift(10) - 1) / (vol30 * np.sqrt(10)),
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "rng": (h - l) / c / vol30,
                "dist_hi20": (c / h.rolling(20, min_periods=10).max() - 1) / vol30,
                "volz": np.log(b["volume"].astype(float).replace(0, np.nan)) - np.log(b["volume"].astype(float).replace(0, np.nan)).rolling(30, min_periods=20).mean(),
                "nxt1": c.shift(-1) / c - 1 - drift1,
                "nxt3": c.shift(-3) / c - 1 - 3 * drift1,
                "pos": b["postRebalance_current_allocation"].astype(float),
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "i": np.arange(len(b)),
            })
            d["vol30"] = vol30
            d["gpos"] = d["pos"] * (c.shift(-1) / c - 1)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    F = D[D.fa].copy()
    F["day"] = F.ts.dt.floor("D")
    F["short1"] = -F.nxt1
    F["short1_u"] = F.short1 / F.vol30

    def clt(df, col):
        df = df.dropna(subset=[col])
        g = df.groupby("day")[col].sum() - df.groupby("day")[col].count() * df[col].mean()
        G = len(g); n = len(df)
        if G < 3: return pd.Series({"mean": np.nan, "t": np.nan, "n": n, "days": G})
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / n
        return pd.Series({"mean": df[col].mean(), "t": df[col].mean() / se, "n": n, "days": G})

    out = {}
    out["fa_all_short1"] = clt(F, "short1").to_frame().T
    for v in ["z1", "z3", "z10", "clv", "rng", "dist_hi20", "volz"]:
        F[v + "_q"] = pd.qcut(F[v], 5, labels=False, duplicates="drop")
        out["by_" + v] = F.groupby(v + "_q").apply(lambda x: clt(x, "short1"))
    F["wd"] = F.ts.dt.weekday
    out["by_weekday"] = F.groupby("wd").apply(lambda x: clt(x, "short1"))
    F["yr"] = F.ts.dt.year
    out["by_year"] = F.groupby("yr").apply(lambda x: clt(x, "short1"))
    out["by_coin"] = F.groupby("coin").apply(lambda x: clt(x, "short1"))
    # 3-day grid by z3 quintile
    G3 = F[F.i % 3 == 0].copy(); G3["short3"] = -G3.nxt3
    out["z3_grid3"] = G3.groupby("z3_q").apply(lambda x: clt(x, "short3"))
    out["z10_grid3"] = G3.groupby("z10_q").apply(lambda x: clt(x, "short3"))
    # book gains on position days
    P = F[F.pos != 0]
    out["book_pos_days"] = pd.Series({"n": len(P), "mean_gain": P.gpos.mean(), "share_short": (P.pos < 0).mean()})
    # spearman of features vs short1
    sp = {}
    for v in ["z1", "z3", "z10", "clv", "rng", "dist_hi20", "volz"]:
        x = F[[v, "short1_u"]].dropna()
        sp[v] = stats.spearmanr(x[v], x["short1_u"])[0]
    out["spearman_vs_short1u"] = pd.Series(sp)
    return out
