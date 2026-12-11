def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            d = pd.DataFrame(index=b.index)
            d["coin"] = coin; d["win"] = w
            d["pos"] = np.arange(len(b))
            d["ret1"] = c.pct_change()
            rng = (h - l) / c.shift(1)
            d["width"] = rng / rng.shift(1).rolling(20, min_periods=10).mean()
            d["clv"] = (c - l) / (h - l).replace(0, np.nan)
            d["body"] = (c - o) / (h - l).replace(0, np.nan)
            d["ret5"] = c / c.shift(5) - 1
            d["ret20"] = c / c.shift(20) - 1
            d["dd20"] = c / h.rolling(20, min_periods=10).max() - 1
            d["vrel"] = b["volume"].astype(float) / b["volume"].astype(float).shift(1).rolling(20, min_periods=10).mean()
            d["vol20"] = d["ret1"].rolling(20, min_periods=10).std()
            d["z1"] = d["ret1"] / d["vol20"].shift(1)
            neg = (d["ret1"] < 0).astype(int)
            d["downrun"] = neg.groupby((neg == 0).cumsum()).cumsum()
            for k in (1, 3, 5, 10):
                d[f"f{k}"] = c.shift(-k) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            d["wd"] = ts.dt.weekday.values
            d["yr"] = ts.dt.year.values
            d["day"] = ts.dt.floor("D").values
            d["fa"] = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            d["alloc"] = b["postRebalance_current_allocation"].astype(float).values
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    for k in (1, 3, 5, 10):
        g = A[A.pos % k == 0]
        m = g.groupby("coin")[f"f{k}"].mean()
        A[f"x{k}"] = A[f"f{k}"] - A["coin"].map(m)
    F = A[A.fa].copy()

    def dct(s, days):
        df = pd.DataFrame({"v": s.values, "d": days.values}).dropna()
        if len(df) < 3: return (np.nan, np.nan, 0, 0)
        dev = df.v - df.v.mean()
        ds = dev.groupby(df.d).sum()
        se = np.sqrt((ds ** 2).sum()) / len(df)
        return (round(df.v.mean(), 5), round(df.v.mean() / se, 2), len(df), ds.size)

    def tab(df, col, k=1, q=5, only=None):
        g = df[df.pos % k == 0].dropna(subset=[col, f"x{k}"]).copy()
        if only is not None: g = g[only(g)]
        if len(g) < q * 5: return "too few"
        g["b"] = pd.qcut(g[col].rank(method="first"), q, labels=False)
        res = []
        for bb, gg in g.groupby("b"):
            mu, t, n, nd = dct(gg[f"x{k}"], gg["day"])
            res.append({"b": bb, "lo": round(gg[col].min(), 4), "hi": round(gg[col].max(), 4), "n": n, "days": nd, "mean": mu, "t": t})
        return pd.DataFrame(res).set_index("b")

    out = {}
    def safe(name, f):
        try: out[name] = f()
        except Exception as e: out[name] = "err " + str(e)[:80]
    safe("fa share", lambda: round(F.shape[0] / A.shape[0], 4))
    safe("fa all x1", lambda: str(dct(F.x1, F.day)))
    safe("fa all x5 grid", lambda: str(dct(F[F.pos % 5 == 0].x5, F[F.pos % 5 == 0].day)))
    safe("ret1 -> x1", lambda: tab(F, "ret1"))
    safe("ret1 -> x3", lambda: tab(F, "ret1", 3))
    safe("z1 down -> x1", lambda: tab(F, "z1", 1, 4, lambda g: g.ret1 < 0))
    safe("width down -> x1", lambda: tab(F, "width", 1, 4, lambda g: g.ret1 < 0))
    safe("clv down -> x1", lambda: tab(F, "clv", 1, 4, lambda g: g.ret1 < 0))
    safe("clv all -> x1", lambda: tab(F, "clv", 1, 5))
    safe("body all -> x1", lambda: tab(F, "body", 1, 5))
    safe("ret5 -> x5", lambda: tab(F, "ret5", 5))
    safe("ret20 -> x5", lambda: tab(F, "ret20", 5))
    safe("ret20 -> x10", lambda: tab(F, "ret20", 10, 4))
    safe("dd20 -> x5", lambda: tab(F, "dd20", 5))
    safe("dd20 -> x10", lambda: tab(F, "dd20", 10, 4))
    safe("vrel -> x3", lambda: tab(F, "vrel", 3))
    safe("vol20 -> x5", lambda: tab(F, "vol20", 5))
    safe("downrun -> x1", lambda: pd.DataFrame({k: dct(g.x1, g.day) for k, g in F.groupby(F.downrun.clip(upper=5))}, index=["mean", "t", "n", "days"]).T)
    safe("weekday -> x1", lambda: pd.DataFrame({k: dct(g.x1, g.day) for k, g in F.groupby("wd")}, index=["mean", "t", "n", "days"]).T)
    safe("year -> x1", lambda: pd.DataFrame({k: dct(g.x1, g.day) for k, g in F.groupby("yr")}, index=["mean", "t", "n", "days"]).T)
    safe("coin -> x1", lambda: pd.DataFrame({k: dct(g.x1, g.day) for k, g in F.groupby("coin")}, index=["mean", "t", "n", "days"]).T)
    # book: position held vs next-day return inside regime
    def book():
        g = F.dropna(subset=["f1"]).copy()
        g["held"] = g.alloc.abs() > 1e-6
        return pd.DataFrame({k: dct(gg.x1, gg.day) for k, gg in g.groupby("held")}, index=["mean", "t", "n", "days"]).T
    safe("held vs not x1", book)
    def big():
        g = F.dropna(subset=["f1"]).copy()
        g["gain"] = g.alloc * g.f1
        g = g[g.alloc.abs() > 1e-6]
        q = g.gain.quantile([0.05, 0.95])
        lo = g[g.gain <= q.iloc[0]]; hi = g[g.gain >= q.iloc[1]]
        cols = ["ret1", "width", "clv", "ret20", "dd20", "vrel", "z1"]
        return pd.DataFrame({"worst5%": lo[cols].median(), "best5%": hi[cols].median(), "all held": g[cols].median()}).round(4)
    safe("book extremes profile", big)
    return out
