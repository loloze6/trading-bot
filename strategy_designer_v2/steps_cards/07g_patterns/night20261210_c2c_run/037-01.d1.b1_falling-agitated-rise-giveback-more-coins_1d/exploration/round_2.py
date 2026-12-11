import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float)
            allr.append(c.pct_change().dropna())
        drift1 = pd.concat(allr).mean() if allr else 0.0
        for w, b in wins.items():
            c = b["close"].astype(float); h = b["high"].astype(float)
            r1 = c.pct_change()
            vol30 = r1.rolling(30, min_periods=20).std()
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).astype(int)
            # days since entering regime (within window)
            grp = (fa != fa.shift()).cumsum()
            age = fa.groupby(grp).cumcount() + 1
            ma200 = c.rolling(200, min_periods=150).mean()
            d = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "fa": fa.astype(bool), "age": age.where(fa.astype(bool)),
                "z1": r1 / vol30,
                "z5": (c / c.shift(5) - 1) / (vol30 * np.sqrt(5)),
                "z20": (c / c.shift(20) - 1) / (vol30 * np.sqrt(20)),
                "gap200": (c / ma200 - 1),
                "vol30": vol30,
                "i": np.arange(len(b)),
                "nxt5": c.shift(-5) / c - 1 - 5 * drift1,
                "nxt1": c.shift(-1) / c - 1 - drift1,
                "pos": b["postRebalance_current_allocation"].astype(float),
                "gpos": b["postRebalance_current_allocation"].astype(float) * (c.shift(-1) / c - 1),
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    F = D[D.fa].copy(); F["day"] = F.ts.dt.floor("D")

    def clt(df, col):
        df = df.dropna(subset=[col])
        if len(df) < 5: return pd.Series({"mean": np.nan, "t": np.nan, "n": len(df), "days": 0})
        g = df.groupby("day")[col].sum() - df.groupby("day")[col].count() * df[col].mean()
        G = len(g); n = len(df)
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / n
        return pd.Series({"mean": df[col].mean(), "t": df[col].mean() / se, "n": n, "days": G})

    out = {}
    G5 = F[F.i % 5 == 0].copy(); G5["s5"] = -G5.nxt5
    out["grid5_all"] = clt(G5, "s5").to_frame().T
    for v in ["z5", "z20", "gap200", "age", "vol30"]:
        G5[v + "_q"] = pd.qcut(G5[v], 4, labels=False, duplicates="drop")
        out["grid5_by_" + v] = G5.groupby(v + "_q").apply(lambda x: clt(x, "s5"))
    F["s1"] = -F.nxt1
    F["age_q"] = pd.qcut(F.age, 4, labels=False, duplicates="drop")
    out["day1_by_age"] = F.groupby("age_q").apply(lambda x: clt(x, "s1"))
    # book: largest gains/losses days context
    P = F[F.pos != 0].dropna(subset=["gpos"])
    P["gq"] = pd.qcut(P.gpos, 4, labels=False, duplicates="drop")
    out["book_by_gain_q"] = P.groupby("gq")[["z1", "z5", "z20", "gap200", "age"]].mean()
    out["book_pos_by_z1q"] = P.assign(zq=pd.qcut(P.z1, 3, labels=False)).groupby("zq")["gpos"].agg(["mean", "count"])
    return out
