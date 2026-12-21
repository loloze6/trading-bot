import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            if len(b) < 70:
                pass
            c = b["close"].astype(float)
            fr = b["funding_rate"].astype(float) if "funding_rate" in b else pd.Series(np.nan, index=b.index)
            m60 = fr.rolling(60, min_periods=20).mean()
            s60 = fr.rolling(60, min_periods=20).std()
            z = (fr - m60) / s60
            fr5 = fr.rolling(5, min_periods=3).mean()
            z5 = (fr5 - m60) / s60
            r1 = c.pct_change()
            vol20 = r1.rolling(20, min_periods=10).std()
            vol90 = r1.rolling(90, min_periods=40).std()
            ret5p = c / c.shift(5) - 1
            ret20p = c / c.shift(20) - 1
            fwd = c.shift(-H) / c - 1
            fc = b["debug_info.components.funding_low.post_pipeline_value"] if "debug_info.components.funding_low.post_pipeline_value" in b else b["forecast"]
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b) - H, H):
                rows.append(dict(coin=coin, win=w, day=ts.iloc[i].floor("D"), year=ts.iloc[i].year,
                                 wd=ts.iloc[i].weekday(), fr=fr.iloc[i], z=z.iloc[i], z5=z5.iloc[i],
                                 fc=fc.iloc[i], ret5p=ret5p.iloc[i], ret20p=ret20p.iloc[i],
                                 vratio=vol20.iloc[i] / vol90.iloc[i] if vol90.iloc[i] else np.nan,
                                 vol20=vol20.iloc[i], fwd=fwd.iloc[i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    g = pd.DataFrame(rows).dropna(subset=["fwd"])
    drift = g.groupby("coin")["fwd"].transform("mean")
    g["ex"] = g["fwd"] - drift
    usual = g.groupby("coin")["fwd"].transform("std")
    g["exn"] = g["ex"] / usual

    def tday(df, col="ex"):
        d = df.groupby("day")[col].sum()
        n = df.groupby("day")[col].size()
        m = df[col].mean()
        # day-clustered t of mean
        dev = (df[col] - m).groupby(df["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(df)
        return m / se if se > 0 else np.nan

    def table(df, key):
        out = []
        for k, s in df.groupby(key):
            out.append(dict(key=str(k), n=len(s), days=s["day"].nunique(), mean_ex=s["ex"].mean(),
                            mean_exn=s["exn"].mean(), t=tday(s), mean_fwd=s["fwd"].mean()))
        return pd.DataFrame(out)

    res = {}
    gz = g.dropna(subset=["z"]).copy()
    gz["zq"] = pd.qcut(gz["z"], 8, labels=False, duplicates="drop")
    res["by funding z octile"] = table(gz, "zq")
    gz["z5q"] = pd.qcut(gz["z5"], 8, labels=False, duplicates="drop")
    res["by 5d funding z octile"] = table(gz.dropna(subset=["z5"]), "z5q")
    gf = g.dropna(subset=["fr"]).copy()
    gf["frq"] = pd.qcut(gf["fr"].rank(method="first"), 8, labels=False)
    res["by raw funding octile"] = table(gf, "frq")
    gf["neg"] = np.sign(gf["fr"])
    res["by funding sign"] = table(gf, "neg")
    g["reg"] = g["trend"].astype(str) + " " + g["agit"].astype(str)
    res["by regime"] = table(g, "reg")
    gz["zhi"] = np.where(gz["z"] > 1, "hi", np.where(gz["z"] < -1, "lo", "mid"))
    gz["reg"] = gz["trend"].astype(str) + "_" + gz["zhi"]
    res["trend x z band"] = table(gz, "reg")
    gp = g.dropna(subset=["ret5p"]).copy()
    gp["pq"] = pd.qcut(gp["ret5p"], 8, labels=False)
    res["by past 5d return octile"] = table(gp, "pq")
    gp2 = g.dropna(subset=["ret20p"]).copy()
    gp2["pq"] = pd.qcut(gp2["ret20p"], 8, labels=False)
    res["by past 20d return octile"] = table(gp2, "pq")
    gv = g.dropna(subset=["vratio"]).copy()
    gv["vq"] = pd.qcut(gv["vratio"], 6, labels=False)
    res["by vol ratio 20/90 sextile"] = table(gv, "vq")
    res["by weekday"] = table(g, "wd")
    res["by year"] = table(g, "year")
    # interaction: past 5d return x funding z
    gi = gz.dropna(subset=["ret5p"]).copy()
    gi["pdir"] = np.where(gi["ret5p"] > 0, "up", "down")
    gi["k"] = gi["pdir"] + "_" + gi["zhi"]
    res["past5 dir x z band"] = table(gi, "k")
    # funding z versus past return correlation
    res["corr z vs past5"] = float(gi[["z", "ret5p"]].corr().iloc[0, 1])
    res["coins"] = table(g, "coin")
    return res
