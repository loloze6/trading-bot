import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            o = b["open"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            r1 = c.pct_change()
            fwd = c.shift(-H) / c - 1
            ret30 = c / c.shift(30) - 1
            sd20 = r1.rolling(20).std()
            depth = np.log(c / c.shift(30)) / (sd20 * np.sqrt(30))
            ret5 = c / c.shift(5) - 1
            sd30 = r1.rolling(30).std()
            rng = (hi - lo) / c
            clv = (c - lo) / (hi - lo).replace(0, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "fwd": fwd, "r1": r1 / sd20, "r1raw": r1, "depth": depth, "ret30": ret30,
                "ret5z": ret5 / (sd20 * np.sqrt(5)), "sd30": sd30, "rng": rng / sd20, "clv": clv,
                "fc": b["forecast"].astype(float),
                "raw": b.get("debug_info.components.fall_scaled.last_history_value", pd.Series(np.nan, index=b.index)).astype(float),
                "wd": ts.dt.weekday, "year": ts.dt.year,
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            df["grid"] = (df["pos"] % H == 0)
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    drift = A[A.grid].groupby("coin")["fwd"].mean()
    A["ex"] = A["fwd"] - A["coin"].map(drift)
    G = A[A.grid].dropna(subset=["ex"])
    out = {}

    def summ(g):
        x = g["ex"]
        return pd.Series({"n": len(x), "mean_ex%": 100 * x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})

    Gd = G.dropna(subset=["depth"])
    Gd = Gd.assign(dbin=pd.cut(Gd["depth"], [-np.inf, -2.5, -1.5, -0.75, 0, 0.75, 1.5, 2.5, np.inf]))
    out["depth_bins (30d logret/(sd20*sqrt30))"] = Gd.groupby("dbin", observed=True).apply(summ)

    Gr = G.dropna(subset=["r1"])
    Gr = Gr.assign(b1=pd.cut(Gr["r1"], [-np.inf, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5, np.inf]))
    out["last_day_z_bins"] = Gr.groupby("b1", observed=True).apply(summ)

    G5 = G.dropna(subset=["ret5z"])
    G5 = G5.assign(b5=pd.cut(G5["ret5z"], [-np.inf, -2, -1, 0, 1, 2, np.inf]))
    out["5day_z_bins"] = G5.groupby("b5", observed=True).apply(summ)

    Gc = G.dropna(subset=["clv"])
    Gc = Gc.assign(bc=pd.cut(Gc["clv"], [0, 0.2, 0.4, 0.6, 0.8, 1.0], include_lowest=True))
    out["close_location_bins"] = Gc.groupby("bc", observed=True).apply(summ)

    Gg = G.dropna(subset=["rng"])
    Gg = Gg.assign(bg=pd.qcut(Gg["rng"], 5))
    out["range_over_sd_quintiles"] = Gg.groupby("bg", observed=True).apply(summ)

    out["weekday"] = G.groupby("wd").apply(summ)
    out["year"] = G.groupby("year").apply(summ)

    # depth x last-day interaction
    Gx = G.dropna(subset=["depth", "r1"])
    Gx = Gx.assign(fall=np.where(Gx.depth < -0.75, "deepfall", np.where(Gx.depth > 0.75, "rise", "flat")),
                   day=np.where(Gx.r1 < -1, "down", np.where(Gx.r1 > 1, "up", "mid")))
    out["depth_x_lastday"] = Gx.groupby(["fall", "day"]).apply(summ)

    # book: daily returns, largest gains/losses
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            D.append(d.assign(coin=coin, w=w))
    D = pd.concat(D)
    out["book_daily_by_coin"] = D.groupby("coin").agg(mean_book=("book_return", "mean"), mean_coin=("coin_return", "mean"), n=("book_return", "count"))
    return out
