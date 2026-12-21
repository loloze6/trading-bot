def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in range(1, 12) if f"other_close_{k}" in b.columns]
            O = pd.concat([pd.to_numeric(b[f"other_close_{k}"], errors="coerce") for k in oc], axis=1)
            r3o = O / O.shift(3) - 1
            valid = r3o.notna().sum(axis=1)
            down = (r3o < 0).sum(axis=1) / valid.replace(0, np.nan)
            up = (r3o > 0).sum(axis=1) / valid.replace(0, np.nan)
            mkt3 = r3o.mean(axis=1)
            own3 = c / c.shift(3) - 1
            vol = c.pct_change().rolling(30).std()
            for h in (3, 10):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({
                    "coin": coin, "w": w, "h": h, "pos": idx,
                    "fwd": fwd.iloc[idx].values, "own3": own3.iloc[idx].values,
                    "down": down.iloc[idx].values, "up": up.iloc[idx].values,
                    "mkt3": mkt3.iloc[idx].values, "vol": vol.iloc[idx].values,
                    "trend": b["regime_trend"].iloc[idx].values,
                    "agit": b["regime_agitation"].iloc[idx].values,
                    "wd": pd.to_datetime(b["timestamp"]).iloc[idx].dt.weekday.values})
                rows.append(d)
    D = pd.concat(rows).dropna(subset=["fwd", "own3", "down"])
    drift = D.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    D = D.join(drift, on=["coin", "h"])
    D["ab"] = D["fwd"] - D["drift"]
    D["sgn"] = np.sign(D["own3"])
    D["cont"] = D["ab"] * D["sgn"]          # continuation of own 3-day move
    D["agree"] = np.where(D["sgn"] > 0, D["up"], D["down"])
    D["abg"] = pd.cut(D["agree"], [-0.01, 0.34, 0.66, 1.01], labels=["lone", "split", "broad"])
    D["reg"] = D["trend"].astype(str) + " " + D["agit"].astype(str)
    D["side"] = np.where(D["sgn"] > 0, "up", "down")
    D["resid"] = D["own3"] - D["mkt3"]       # idiosyncratic 3-day move
    D["rsg"] = np.sign(D["resid"])
    D["rcont"] = D["ab"] * D["rsg"]
    def agg(g, col="cont"):
        x = g[col].dropna()
        n = len(x)
        return pd.Series({"n": n, "mean%": 100 * x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
    out = {}
    for h in (3, 10):
        Dh = D[D["h"] == h]
        out[f"h{h} cont by side x breadth"] = Dh.groupby(["side", "abg"]).apply(agg)
        out[f"h{h} cont by regime x breadth"] = Dh.groupby(["reg", "abg"]).apply(agg)
        out[f"h{h} idio-resid cont by regime"] = Dh.groupby("reg").apply(lambda g: agg(g, "rcont"))
        out[f"h{h} idio-resid cont by side x breadth"] = Dh.assign(rside=np.where(Dh["rsg"] > 0, "up", "down")).groupby(["rside", "abg"]).apply(lambda g: agg(g, "rcont"))
        # raw market 3d move quintile -> abnormal forward (all coins), by trend
        Dh = Dh.copy()
        Dh["mq"] = pd.qcut(Dh["mkt3"], 5, labels=False, duplicates="drop")
        out[f"h{h} ab fwd by market3d quintile x trend"] = Dh.groupby(["trend", "mq"]).apply(lambda g: agg(g, "ab"))
    # book: daily returns by regime
    br = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            dd = d.copy()
            br.append(pd.DataFrame({"coin": coin, "w": w, "ret": dd["book_return"].values,
                                    "cret": dd["coin_return"].values}))
    B = pd.concat(br).dropna()
    out["book daily by window"] = B.groupby("w").apply(lambda g: pd.Series({"n": len(g), "book bps": 1e4 * g["ret"].mean(), "coin bps": 1e4 * g["cret"].mean()}))
    return out
