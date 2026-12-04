import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            r1 = c / c.shift(1) - 1
            sc = r1.abs().rolling(60, min_periods=20).mean()
            z = r1 / sc
            hi20 = h.rolling(20, min_periods=20).max(); lo20 = l.rolling(20, min_periods=20).min()
            rp = (c - lo20) / (hi20 - lo20)
            r5 = c / c.shift(5) - 1
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "r1": r1, "z": z, "rp": rp, "r5": r5,
                "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1,
                "f5": c.shift(-5) / c - 1, "f10": c.shift(-10) / c - 1,
                "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
            })
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin, per horizon on own grid
    for hz in [1, 3, 5, 10]:
        g = A[A["pos"] % hz == 0]
        A[f"d{hz}"] = A["coin"].map(g.groupby("coin")[f"f{hz}"].mean())
        A[f"x{hz}"] = A[f"f{hz}"] - A[f"d{hz}"]
    R = A[A["reg"]]
    G = R[R["pos"] % 3 == 0].dropna(subset=["f3", "z"])
    G = G.assign(down=G["r1"] < 0)
    def summ(df, col="x3"):
        x = df[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out["3d excess: down vs up days (regime grid)"] = pd.DataFrame({k: summ(v) for k, v in G.groupby("down")}).T
    Gd = G[G["down"]].copy()
    Gd["zq"] = pd.qcut(-Gd["z"], 4, labels=["small", "q2", "q3", "large"])
    out["down days by fall size quartile, 3d excess"] = pd.DataFrame({k: summ(v) for k, v in Gd.groupby("zq")}).T
    out["down days by fall size quartile, 3d total"] = pd.DataFrame({k: summ(v, "f3") for k, v in Gd.groupby("zq")}).T
    G2 = G.dropna(subset=["rp"]).copy()
    G2["rpq"] = pd.cut(G2["rp"], [-0.01, 0.25, 0.5, 0.75, 1.01], labels=["low", "ml", "mh", "high"])
    t = G2.groupby(["down", "rpq"]).apply(lambda v: summ(v)).unstack()
    out["3d excess by down x range position"] = t
    # horizons for large falls vs all regime
    hz_tab = {}
    for hz in [1, 3, 5, 10]:
        g = R[R["pos"] % hz == 0].dropna(subset=["z", f"f{hz}"])
        gd = g[g["r1"] < 0]
        big = gd[-gd["z"] > (-gd["z"]).median()]
        hz_tab[f"{hz}d"] = {"all regime ex%": 100 * g[f"x{hz}"].mean(), "down ex%": 100 * gd[f"x{hz}"].mean(),
                            "bigfall ex%": 100 * big[f"x{hz}"].mean(), "bigfall t": big[f"x{hz}"].mean() / (big[f"x{hz}"].std() / np.sqrt(len(big))), "n big": len(big),
                            "up ex%": 100 * g[g["r1"] >= 0][f"x{hz}"].mean()}
    out["horizons"] = pd.DataFrame(hz_tab).T
    # book on days: regime days at daily level (1d bars: day = bar)
    Rb = A[A["reg"]].dropna(subset=["f1"])
    Rb = Rb.assign(gain=Rb["alloc"] * Rb["f1"], inpos=Rb["alloc"].abs() > 1e-6, sig=Rb["fc"] > 0)
    out["book components per coin-day (bps)"] = pd.DataFrame({
        "share": Rb.groupby(["inpos", "sig"]).size() / len(Rb),
        "mean gain bps": 1e4 * Rb.groupby(["inpos", "sig"])["gain"].mean(),
        "coin ret bps": 1e4 * Rb.groupby(["inpos", "sig"])["f1"].mean(),
        "mean alloc": Rb.groupby(["inpos", "sig"])["alloc"].mean()})
    out["mean alloc in regime"] = Rb["alloc"].mean()
    out["coin mean daily ret on regime days bps"] = 1e4 * Rb["f1"].mean()
    # by year
    out["by year: gain vs coin bps"] = pd.DataFrame({"gain": 1e4 * Rb.groupby("year")["gain"].mean(),
        "coin": 1e4 * Rb.groupby("year")["f1"].mean(), "n": Rb.groupby("year").size()})
    # prior 5-day context for big falls
    Gd5 = Gd.dropna(subset=["r5"]).copy()
    Gd5["r5q"] = pd.qcut(Gd5["r5"], 3, labels=["fell5", "mid5", "rose5"])
    out["down days by prior 5d return, 3d excess"] = pd.DataFrame({k: summ(v) for k, v in Gd5.groupby("r5q")}).T
    return out
