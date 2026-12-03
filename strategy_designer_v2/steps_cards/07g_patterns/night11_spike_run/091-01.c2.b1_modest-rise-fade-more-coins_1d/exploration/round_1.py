import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            z = r1 / sd30
            tr60 = c / c.shift(60) - 1
            tr30 = c / c.shift(30) - 1
            rng = (b["high"] - b["low"]) / c.shift(1)
            clpos = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            for h in (1, 3, 5):
                f = c.shift(-h) / c - 1
                d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "h": h,
                                  "z": z, "tr60": tr60, "tr30": tr30, "rng_z": rng / sd30, "clpos": clpos,
                                  "fwd": f, "day": b["timestamp"].astype(str).str[:10],
                                  "wd": pd.to_datetime(b["timestamp"]).dt.dayofweek,
                                  "alloc": b["postRebalance_current_allocation"],
                                  "fc": b["forecast"]})
                rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    # drift per coin and horizon: non-overlapping grid of all windows
    A["grid"] = (A["pos"] % A["h"]) == 0
    drift = A[A.grid].groupby(["coin", "h"])["fwd"].mean().rename("drift")
    A = A.join(drift, on=["coin", "h"])
    A["ex"] = A["fwd"] - A["drift"]
    G = A[A.grid].dropna(subset=["ex", "z"])

    def stat(g):
        s = g.groupby("day")["ex"].apply(lambda x: (x - g["ex"].mean()).sum())
        D = len(s)
        se = np.sqrt((s ** 2).sum() * D / max(D - 1, 1)) / len(g) if D > 1 else np.nan
        return pd.Series({"n": len(g), "days": D, "mean_ex": g["ex"].mean(), "t": g["ex"].mean() / se if se else np.nan})

    G["zb"] = pd.cut(G["z"], [-np.inf, -2, -1, -0.3, 0.3, 1, 2, np.inf])
    G["fall"] = np.where(G["tr60"] < -0.10, "fall", np.where(G["tr60"] > 0.10, "rise", np.where(G["tr60"].notna(), "chop", "na")))
    out = {}
    for h in (1, 3, 5):
        out[f"z_bin_by_trend_h{h}"] = G[(G.h == h) & (G.fall != "na")].groupby(["fall", "zb"], observed=True).apply(stat)
    Fh1 = G[(G.h == 1) & (G.fall == "fall")]
    out["fall_h1_weekday"] = Fh1.groupby("wd").apply(stat)
    Fup = Fh1[Fh1.z > 0].copy()
    Fup["clb"] = pd.cut(Fup["clpos"], [0, 0.33, 0.66, 1.0001])
    out["fall_up_h1_closepos"] = Fup.groupby("clb", observed=True).apply(stat)
    Fdn = Fh1[Fh1.z < 0].copy()
    Fdn["clb"] = pd.cut(Fdn["clpos"], [0, 0.33, 0.66, 1.0001])
    out["fall_down_h1_closepos"] = Fdn.groupby("clb", observed=True).apply(stat)
    G["tr30b"] = pd.cut(G["tr30"], [-np.inf, -0.3, -0.15, -0.05, 0.05, 0.15, 0.3, np.inf])
    out["tr30_bin_h5"] = G[G.h == 5].dropna(subset=["tr30"]).groupby("tr30b", observed=True).apply(stat)
    # book days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            x = d.copy(); x["coin"] = coin; x["win"] = w
            dd.append(x)
    D = pd.concat(dd, ignore_index=True)
    D["wd"] = pd.to_datetime(D["day"]).dt.dayofweek
    D["year"] = pd.to_datetime(D["day"]).dt.year
    out["book_by_year"] = D.groupby("year")[["book_return", "coin_return"]].mean()
    out["book_by_coin"] = D.groupby("coin")[["book_return", "coin_return"]].agg(["mean", "count"])
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()], ignore_index=True)
    out["trades"] = T.groupby("coin")[["profit_loss_percent", "net_profit_loss_percent"]].agg(["mean", "count"])
    return out
