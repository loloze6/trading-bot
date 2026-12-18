def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            closes = [b["close"].astype(float)]
            for k in range(1, 12):
                c = f"other_close_{k}"
                if c in b.columns:
                    closes.append(pd.to_numeric(b[c], errors="coerce"))
            C = pd.concat(closes, axis=1)
            L = np.log(C)
            r3 = L - L.shift(3)
            own3 = r3.iloc[:, 0]
            others = r3.iloc[:, 1:]
            mkt = r3.mean(axis=1, skipna=True)
            n = r3.notna().sum(axis=1)
            breadth = ((r3 > 0).sum(axis=1) - (r3 < 0).sum(axis=1)) / n.replace(0, np.nan)
            oth = others.mean(axis=1, skipna=True)
            r1 = L.iloc[:, 0].diff()
            vol20 = r1.rolling(20).std()
            mktabs = mkt.abs().rolling(60, min_periods=20).mean()
            fwd = b["close"].shift(-3) / b["close"] - 1
            d = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "own3": own3, "oth3": oth, "mkt3": mkt, "breadth": breadth, "n": n,
                "mktz": mkt / mktabs, "vol20": vol20, "fwd": fwd,
                "fc": b["forecast"], "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D[(D["pos"] % 3 == 0) & D["fwd"].notna()]
    D["excess"] = D["fwd"] - D.groupby("coin")["fwd"].transform("mean")
    D = D.dropna(subset=["own3", "oth3", "mkt3"])
    D = D[D["n"] >= 4]
    D["day"] = D["ts"].dt.floor("D")

    def daytstat(x, y):
        # mean of y and day-clustered t
        dd = pd.DataFrame({"d": x, "y": y}).dropna()
        m = dd["y"].mean()
        s = (dd["y"] - m).groupby(dd["d"]).sum()
        se = np.sqrt((s ** 2).sum()) / len(dd)
        return m, m / se if se > 0 else np.nan, len(dd), dd["d"].nunique()

    out = {}
    # gap: others minus own, signed in market direction
    D["sgn"] = np.sign(D["oth3"])
    D["gap"] = (D["oth3"] - D["own3"]) * D["sgn"]  # positive = coin lagged the market's direction
    D["dirx"] = D["excess"] * D["sgn"]  # excess return in the market's direction
    D["broad"] = D["breadth"].abs()

    def tab(df, col, q=5, y="dirx"):
        df = df.dropna(subset=[col, y]).copy()
        df["q"] = pd.qcut(df[col], q, labels=False, duplicates="drop")
        res = []
        for g, s in df.groupby("q"):
            m, t, nn, nd = daytstat(s["day"], s[y])
            res.append({"q": g, "mid": s[col].median(), "mean": m, "t": t, "n": nn, "days": nd})
        return pd.DataFrame(res)

    out["gap quintiles, all, excess in mkt dir"] = tab(D, "gap")
    B = D[D["broad"] >= 0.5]
    out["gap quintiles, broad moves"] = tab(B, "gap")
    out["gap quintiles, broad up"] = tab(B[B["sgn"] > 0], "gap", y="excess")
    Bd = B[B["sgn"] < 0].copy()
    Bd["negx"] = -Bd["excess"]
    out["gap quintiles, broad down (excess*-1)"] = tab(Bd, "gap", y="negx")
    out["own3 quintiles, raw excess"] = tab(D, "own3", y="excess")
    out["mkt3 quintiles, raw excess"] = tab(D, "mkt3", y="excess")
    D["rel"] = D["own3"] - D["oth3"]
    out["own minus others quintiles, raw excess"] = tab(D, "rel", y="excess")
    # by regime
    res = []
    for (tr, ag), s in D.groupby(["trend", "agit"]):
        m, t, nn, nd = daytstat(s["day"], s["excess"])
        sl = s.dropna(subset=["rel"])
        c = stats.spearmanr(sl["rel"], sl["excess"]).correlation if len(sl) > 30 else np.nan
        res.append({"trend": tr, "agit": ag, "mean_excess": m, "t": t, "n": nn, "spearman_rel": c})
    out["by regime"] = pd.DataFrame(res)
    res = []
    for wd, s in D.groupby(D["ts"].dt.weekday):
        m, t, nn, nd = daytstat(s["day"], s["excess"])
        res.append({"wd": wd, "mean": m, "t": t, "n": nn})
    out["weekday"] = pd.DataFrame(res)
    # book days
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x.assign(coin=coin, w=w))
    Dy = pd.concat(dd)
    Dy["book_return"] = pd.to_numeric(Dy["book_return"], errors="coerce")
    out["book by year"] = Dy.groupby(pd.to_datetime(Dy["day"]).dt.year)[["book_return", "coin_return"]].mean()
    return out
