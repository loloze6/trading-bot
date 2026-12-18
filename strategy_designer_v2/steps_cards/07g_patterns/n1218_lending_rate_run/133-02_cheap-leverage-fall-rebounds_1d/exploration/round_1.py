import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        # drift per coin over all windows (non-overlapping grid)
        fw_all = []
        per = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            rate = b["bitfinex_usd_lending"].astype(float)
            b["rr"] = rate / rate.rolling(90, min_periods=30).mean()
            b["rz"] = (rate - rate.rolling(90, min_periods=30).mean()) / rate.rolling(90, min_periods=30).std()
            b["r3"] = c / c.shift(3) - 1
            b["r1"] = c / c.shift(1) - 1
            b["r10"] = c / c.shift(10) - 1
            lr = np.log(c).diff()
            b["vol20"] = lr.rolling(20).std()
            b["vol20s"] = b["r3"] / (b["vol20"] * np.sqrt(3))
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            g = b.iloc[::H].copy()
            g["coin"] = coin; g["win"] = w
            g["dow"] = pd.to_datetime(g["timestamp"]).dt.dayofweek
            g["yr"] = pd.to_datetime(g["timestamp"]).dt.year
            g["day"] = pd.to_datetime(g["timestamp"]).dt.floor("D")
            per.append(g)
        G = pd.concat(per)
        G = G.dropna(subset=["fwd"])
        G["drift"] = G["fwd"].mean()
        G["usd"] = G["fwd"].std()
        rows.append(G)
    D = pd.concat(rows, ignore_index=True)
    D["ex"] = D["fwd"] - D["drift"]
    D["exs"] = D["ex"] / D["usd"]

    def summ(df, key):
        out = []
        for k, g in df.groupby(key, observed=True):
            daysum = g.groupby("day")["ex"].sum()
            n = len(g); nd = len(daysum)
            t = daysum.mean() / (daysum.std(ddof=1) / np.sqrt(nd)) if nd > 2 else np.nan
            out.append({key if isinstance(key, str) else str(key): str(k), "n": n, "days": nd,
                        "mean_ex%": 100 * g["ex"].mean(), "strength": g["exs"].mean(), "t_day": t})
        return pd.DataFrame(out)

    res = {}
    E = D.dropna(subset=["rr", "r3"]).copy()
    E["rrq"] = pd.qcut(E["rr"], 5, labels=False)
    E["r3q"] = pd.qcut(E["vol20s"], 5, labels=False)
    E["fall"] = np.where(E["r3"] < 0, "fall", "rise")
    res["by rate quintile (all)"] = summ(E, "rrq")
    res["by r3 scaled quintile (all)"] = summ(E, "r3q")
    E["rr_fall"] = E["rrq"].astype(str) + "_" + E["fall"]
    res["rate quint x fall/rise"] = summ(E, "rr_fall")
    E["reg"] = E["regime_trend"].astype(str) + "_" + E["regime_agitation"].astype(str)
    res["by regime"] = summ(E, "reg")
    E["reg_r3"] = E["reg"] + "_" + E["r3q"].astype(str)
    res["regime x r3 quint"] = summ(E[E["r3q"].isin([0, 4])], "reg_r3")
    res["by weekday"] = summ(E, "dow")
    E["volq"] = pd.qcut(E["vol20"], 5, labels=False)
    res["by vol quint"] = summ(E, "volq")
    E["v_r3"] = E["volq"].astype(str) + "_" + E["r3q"].astype(str)
    res["vol x r3 extremes"] = summ(E[E["r3q"].isin([0, 4])], "v_r3")
    E["fq"] = np.where(E["forecast"] > 0, "fc>0", "fc0")
    res["by forecast on/off"] = summ(E, "fq")
    res["by coin"] = summ(E, "coin")
    # rate z (sensitivity) with fall
    E["rzq"] = pd.qcut(E["rz"], 5, labels=False, duplicates="drop")
    E["rz_fall"] = E["rzq"].astype(str) + "_" + E["fall"]
    res["rate z quint x fall"] = summ(E.dropna(subset=["rzq"]), "rz_fall")
    # rate level itself (absolute) quint
    E["rlq"] = pd.qcut(E["bitfinex_usd_lending"], 5, labels=False, duplicates="drop")
    res["by absolute rate quint"] = summ(E, "rlq")
    return res
