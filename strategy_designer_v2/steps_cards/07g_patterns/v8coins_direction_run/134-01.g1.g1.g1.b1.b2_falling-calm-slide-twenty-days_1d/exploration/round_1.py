import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [5, 10, 20]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(20).std()
            z1 = r1 / vol
            zprev2 = z1.shift(2)
            slide = (c / c.shift(2) - 1) / vol
            past20 = (c / c.shift(20) - 1) / (vol * np.sqrt(20))
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "z1": z1, "zprev2": zprev2, "slide": slide, "past20": past20,
                "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "next1": c.shift(-1) / c - 1,
            })
            for h in H:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per h on grid
    for h in H:
        g = A[(A["pos"] % h == 0)].dropna(subset=[f"f{h}"])
        drift = g.groupby("coin")[f"f{h}"].mean()
        A[f"x{h}"] = A[f"f{h}"] - A["coin"].map(drift)

    def events(mask, h, sign):
        E = A[mask].dropna(subset=[f"x{h}"]).copy()
        E["cell"] = E["pos"] // h
        E = E.sort_values("pos").groupby(["coin", "win", "cell"]).head(1)
        E["y"] = sign * E[f"x{h}"]
        return E

    def summ(E, by):
        res = []
        for k, g in E.groupby(by):
            n = len(g)
            m = g["y"].mean()
            t = m / (g["y"].std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
            res.append({"grp": str(k), "n": n, "mean": round(m, 4), "t": round(t, 2)})
        return pd.DataFrame(res)

    # A: sharp fall then 2-day slide vs rebound, by regime, 20d, short side
    for h in [10, 20]:
        E = events((A["zprev2"] <= -2), h, -1)
        E["kind"] = np.where(E["slide"] < 0, "slide", "rebound")
        out[f"fall_then_{h}_by_reg_kind(short)"] = summ(E, ["reg", "kind"])
    # B: sharp fall today, by regime, 10d long side
    for h in [5, 20]:
        E = events((A["z1"] <= -2), h, 1)
        out[f"sharpfall_today_{h}d_long"] = summ(E, "reg")
        E = events((A["z1"] >= 2), h, 1)
        out[f"sharprise_today_{h}d_long"] = summ(E, "reg")
    # D: past 20d scaled return quintiles by regime, 20d fwd (all grid bars)
    G = A[(A["pos"] % 20 == 0)].dropna(subset=["x20", "past20"]).copy()
    G["q"] = pd.qcut(G["past20"], 3, labels=["low", "mid", "high"])
    G["y"] = G["x20"]
    out["past20_tercile_by_reg_20d"] = summ(G, ["reg", "q"])
    # E: weekday next-day return by regime trend
    W = A.dropna(subset=["next1"]).copy()
    W["y"] = W["next1"]
    W["tr"] = W["reg"].str.split().str[0]
    out["weekday_next1"] = summ(W, "wd")
    out["regime_next1"] = summ(W, "reg")
    return out
