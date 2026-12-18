import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 5
    per = []
    for coin, wins in data["bars"].items():
        gs = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            rate = b["bitfinex_usd_lending"].astype(float)
            m90 = rate.rolling(90, min_periods=30).mean()
            b["rr"] = rate / m90
            lr = np.log(c).diff()
            b["vol20"] = lr.rolling(20).std()
            for L in (1, 3, 5, 10, 20):
                b[f"r{L}"] = c / c.shift(L) - 1
                b[f"s{L}"] = np.log(c / c.shift(L)) / (b["vol20"] * np.sqrt(L))
            b["fwd"] = c.shift(-H) / c - 1
            g = b.iloc[::H].copy()
            g["coin"] = coin; g["win"] = w
            g["wn"] = int(str(w).lstrip("w"))
            g["day"] = pd.to_datetime(g["timestamp"]).dt.floor("D")
            gs.append(g)
        G = pd.concat(gs).dropna(subset=["fwd"])
        G["ex"] = G["fwd"] - G["fwd"].mean()
        G["exs"] = G["ex"] / G["fwd"].std()
        per.append(G)
    D = pd.concat(per, ignore_index=True)
    D["reg"] = D["regime_trend"].astype(str) + "_" + D["regime_agitation"].astype(str)

    def slope(df, x):
        df = df.dropna(subset=[x, "exs"])
        if len(df) < 30: return {"n": len(df)}
        X = df[x].clip(-4, 4)
        Xc = X - X.mean()
        beta = (Xc * df["exs"]).sum() / (Xc ** 2).sum()
        resid = df["exs"] - df["exs"].mean() - beta * Xc
        sc = (Xc * resid).groupby(df["day"]).sum()
        se = np.sqrt((sc ** 2).sum()) / (Xc ** 2).sum()
        return {"n": len(df), "days": df["day"].nunique(), "beta": beta, "t_day": beta / se,
                "corr": np.corrcoef(X, df["exs"])[0, 1]}

    res = {}
    res["slope ex on scaled past return, all"] = pd.DataFrame(
        {f"s{L}": slope(D, f"s{L}") for L in (1, 3, 5, 10, 20)}).T
    res["slope s3 by regime"] = pd.DataFrame({k: slope(g, "s3") for k, g in D.groupby("reg")}).T
    res["slope s10 by regime"] = pd.DataFrame({k: slope(g, "s10") for k, g in D.groupby("reg")}).T
    D["half"] = np.where(D["wn"] <= 11, "w4-11", "w12-18")
    res["slope s3/s10 by half"] = pd.DataFrame(
        {f"{h}_{x}": slope(g, x) for h, g in D.groupby("half") for x in ("s3", "s10")}).T
    E = D.dropna(subset=["rr"]).copy()
    E["rrh"] = np.where(E["rr"] < 1, "rate_low", "rate_high")
    res["slope s3 by rate half"] = pd.DataFrame({k: slope(g, "s3") for k, g in E.groupby("rrh")}).T
    F = E[E["r3"] < 0]
    res["falls: slope on s3 by rate half"] = pd.DataFrame({k: slope(g, "s3") for k, g in F.groupby("rrh")}).T
    res["falls: slope ex on rate ratio"] = pd.Series(slope(F.assign(rrc=F["rr"] - 1), "rrc"))
    fc = D[D["reg"] == "falling_calm"]
    res["falling_calm by s3 sign & half"] = fc.groupby([np.where(fc["s3"] < 0, "fall", "rise"), "half"]).agg(
        n=("ex", "size"), mean_ex=("ex", "mean"), strength=("exs", "mean"))
    res["slope s10 by coin"] = pd.DataFrame({k: slope(g, "s10") for k, g in D.groupby("coin")}).T
    return res
