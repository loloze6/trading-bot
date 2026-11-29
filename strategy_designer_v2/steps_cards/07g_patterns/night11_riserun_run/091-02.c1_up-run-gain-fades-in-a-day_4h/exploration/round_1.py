import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [6, 18]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            if n < 50: continue
            r1 = np.r_[np.nan, c[1:]/c[:-1]-1]
            up = r1 > 0; dn = r1 < 0
            ul = np.zeros(n, int); dl = np.zeros(n, int)
            for i in range(1, n):
                ul[i] = ul[i-1]+1 if up[i] else 0
                dl[i] = dl[i-1]+1 if dn[i] else 0
            s = pd.Series(r1)
            usual = s.abs().rolling(180, min_periods=45).mean().values
            rg = np.full(n, np.nan); dg = np.full(n, np.nan)
            for i in range(n):
                if ul[i] > 0: rg[i] = (c[i]/c[i-ul[i]]-1)/usual[i] if usual[i] > 0 else np.nan
                if dl[i] > 0: dg[i] = (c[i]/c[i-dl[i]]-1)/usual[i] if usual[i] > 0 else np.nan
            z1 = r1/usual
            vol = s.rolling(180, min_periods=45).std().values
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(n), "ul": ul, "dl": dl,
                              "rg": rg, "dg": dg, "z1": z1, "vol": vol,
                              "falling": (b["regime"] == "unknown").values,
                              "hour": ts.dt.hour.values, "wd": ts.dt.weekday.values,
                              "day": ts.dt.floor("D").values, "r1": r1})
            for h in H:
                f = np.full(n, np.nan); f[:n-h] = c[h:]/c[:n-h]-1
                d[f"f{h}"] = f
                d[f"g{h}"] = (d["pos"] % h == 0)
            f1 = np.full(n, np.nan); f1[:-1] = c[1:]/c[:-1]-1
            d["f1"] = f1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in H:
        g = D[D[f"g{h}"] & D[f"f{h}"].notna()]
        drift = g.groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(drift)
    D["vq"] = D.groupby("coin")["vol"].transform(lambda v: pd.qcut(v.rank(method="first"), 3, labels=False))

    def summ(df, col, by):
        def f(x):
            v = x[col].dropna()
            if len(v) < 5: return pd.Series({"n": len(v), "mean%": np.nan, "t": np.nan})
            return pd.Series({"n": len(v), "mean%": 100*v.mean(), "t": v.mean()/(v.std()/np.sqrt(len(v)))})
        return df.groupby(by).apply(f)

    out = {}
    D["ulb"] = D["ul"].clip(upper=6)
    D["dlb"] = D["dl"].clip(upper=6)
    for h in H:
        g = D[D[f"g{h}"]]
        out[f"uprun len -> x{h} by falling"] = summ(g, f"x{h}", ["falling", "ulb"])
        out[f"downrun len -> x{h} by falling"] = summ(g, f"x{h}", ["falling", "dlb"])
    g = D[D["g6"]].copy()
    g["zb"] = pd.cut(g["z1"], [-99, -3, -2, -1, 0, 1, 2, 3, 99])
    out["last bar z -> x6 by falling"] = summ(g, "x6", ["falling", "zb"])
    g18 = D[D["g18"]].copy()
    g18["zb"] = pd.cut(g18["z1"], [-99, -3, -2, -1, 0, 1, 2, 3, 99])
    out["last bar z -> x18 by falling"] = summ(g18, "x18", ["falling", "zb"])
    out["hour -> next bar r by falling"] = summ(D, "f1", ["falling", "hour"])
    out["vol tercile -> x6 by falling"] = summ(D[D["g6"]], "x6", ["falling", "vq"])
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; dd.append(x)
    Dy = pd.concat(dd)
    Dy["wd"] = pd.to_datetime(Dy["day"]).dt.weekday
    out["book daily ret by weekday"] = summ(Dy, "book_return", "wd")
    out["coin daily ret by weekday"] = summ(Dy, "coin_return", "wd")
    return out
