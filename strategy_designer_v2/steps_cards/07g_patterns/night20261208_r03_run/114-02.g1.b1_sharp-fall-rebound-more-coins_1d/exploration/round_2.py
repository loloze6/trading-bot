def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            nxt = c.shift(-1) / c - 1
            nxt3 = c.shift(-3) / c - 1
            sd = r.rolling(20, min_periods=15).std()
            vol = b["volume"].astype(float)
            df = pd.DataFrame({
                "coin": coin, "w": w, "ts": ts, "r": r, "nxt": nxt, "nxt3": nxt3,
                "z": r / sd, "z5": (c / c.shift(5) - 1) / (sd * np.sqrt(5)),
                "z20": (c / c.shift(20) - 1) / (sd * np.sqrt(20)), "sd": sd,
                "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                "vol": vol, "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "pos3": (np.arange(len(b)) % 3 == 0)})
            df["dom"] = ts.dt.day
            df["dim"] = ts.dt.days_in_month
            df["wd"] = ts.dt.weekday
            df["yr"] = ts.dt.year
            df["vrel"] = np.log(vol / vol.rolling(28, min_periods=14).median())
            df["sdrel"] = sd / sd.rolling(120, min_periods=60).median()
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["day"] = d["ts"].dt.floor("D")
    d["ex"] = d["nxt"] - d.groupby("coin")["nxt"].transform("mean")
    d["rex"] = d["r"] - d.groupby("coin")["r"].transform("mean")
    d3 = d[d["pos3"]].copy()
    d3["ex3"] = d3["nxt3"] - d3.groupby("coin")["nxt3"].transform("mean")
    d["reg"] = d["trend"] + " " + d["agit"]
    d3["reg"] = d3["trend"] + " " + d3["agit"]

    def stat(sub, col):
        s = sub.dropna(subset=[col]).groupby("day")[col].mean()
        n = int(sub[col].notna().sum())
        if len(s) < 3:
            return {"mean_bps": np.nan, "t": np.nan, "days": len(s), "n": n}
        return {"mean_bps": s.mean() * 1e4, "t": s.mean() / (s.std(ddof=1) / np.sqrt(len(s))), "days": len(s), "n": n}

    def tab(df, keys, col):
        out = []
        for k, g in df.groupby(keys, observed=True):
            st = stat(g, col)
            kk = k if isinstance(k, tuple) else (k,)
            out.append(dict(zip(keys if isinstance(keys, list) else [keys], kk), **st))
        return pd.DataFrame(out)

    res = {}
    def safe(name, f):
        try:
            res[name] = f()
        except Exception as e:
            res[name] = "err: " + repr(e)[:150]

    zbins = [-np.inf, -2, -1, -0.3, 0.3, 1, 2, np.inf]
    d["zb"] = pd.cut(d["z"], zbins).astype(str)
    d3["zb"] = pd.cut(d3["z"], zbins).astype(str)
    safe("next1_by_z_all", lambda: tab(d, ["zb"], "ex"))
    safe("next1_by_reg", lambda: tab(d, ["reg"], "ex"))
    safe("next1_by_reg_z_t", lambda: tab(d, ["reg", "zb"], "ex").pivot(index="reg", columns="zb", values="t").round(2))
    safe("next1_by_reg_z_bps", lambda: tab(d, ["reg", "zb"], "ex").pivot(index="reg", columns="zb", values="mean_bps").round(0))
    safe("next3_by_reg_z_t", lambda: tab(d3, ["reg", "zb"], "ex3").pivot(index="reg", columns="zb", values="t").round(2))
    d["z5b"] = pd.cut(d["z5"], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf]).astype(str)
    safe("next1_by_reg_z5_t", lambda: tab(d, ["reg", "z5b"], "ex").pivot(index="reg", columns="z5b", values="t").round(2))
    d3["z20b"] = pd.cut(d3["z20"], [-np.inf, -1, -0.3, 0.3, 1, np.inf]).astype(str)
    safe("next3_by_reg_z20_t", lambda: tab(d3, ["reg", "z20b"], "ex3").pivot(index="reg", columns="z20b", values="t").round(2))
    d["tom"] = np.where(d["dom"] == d["dim"], "a_last", np.where(d["dom"] <= 3, "b_first3", np.where(d["dom"] <= 7, "c_d4_7", "d_other")))
    safe("dayret_by_tom", lambda: tab(d, ["tom"], "rex"))
    safe("vrel_by_tom", lambda: tab(d, ["tom"], "vrel"))
    safe("dayret_by_reg_tom_t", lambda: tab(d, ["reg", "tom"], "rex").pivot(index="reg", columns="tom", values="t").round(2))
    safe("dayret_by_weekday", lambda: tab(d, ["wd"], "rex"))
    safe("dayret_by_reg_weekday_t", lambda: tab(d, ["reg", "wd"], "rex").pivot(index="reg", columns="wd", values="t").round(2))
    d["vb"] = pd.qcut(d["vrel"], 5, labels=False)
    safe("next1_by_volrel_q", lambda: tab(d, ["vb"], "ex"))
    safe("next1_by_down_and_volrel", lambda: tab(d[d["z"] < -1], ["vb"], "ex"))
    d["sdb"] = pd.qcut(d["sdrel"], 4, labels=False)
    safe("next1_by_sdrel_q", lambda: tab(d, ["sdb"], "ex"))
    ra = d[d["reg"] == "rising agitated"].copy()
    ra["gain"] = ra["alloc"] * ra["nxt"]
    safe("ra_gain_by_z", lambda: tab(ra, ["zb"], "gain"))
    safe("ra_down_next1_by_year", lambda: tab(ra[ra["z"] < -1], ["yr"], "ex"))
    safe("ra_down_next1_by_coin", lambda: tab(ra[ra["z"] < -1], ["coin"], "ex"))
    # book days: before/after largest gains/losses
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy()
            x["prev_coin"] = x["coin_return"].shift(1)
            x["next_coin"] = x["coin_return"].shift(-1)
            dd.append(x)
    dd = pd.concat(dd, ignore_index=True).dropna(subset=["book_return"])
    dd = dd[dd["book_return"] != 0]
    if len(dd) > 50:
        dd["bq"] = pd.qcut(dd["book_return"], 10, labels=False, duplicates="drop")
        safe("book_deciles_prev_next_coin_bps", lambda: (dd.groupby("bq")[["book_return", "prev_coin", "next_coin"]].mean() * 1e4).round(0).assign(n=dd.groupby("bq").size()))
    return res
