def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    coin_mean = {}
    for c in bars:
        rr = [b["close"].pct_change().dropna() for b in bars[c].values()]
        coin_mean[c] = pd.concat(rr).mean()
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"])
            r1 = b["close"].pct_change()
            sd30 = r1.rolling(30).std()
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            grp = (rc != rc.shift()).cumsum()
            age = rc.groupby(grp).cumcount() + 1
            df = pd.DataFrame({"coin": c, "w": w, "day": ts.dt.floor("D"),
                               "rc": rc, "ra": ra, "pos": b["postRebalance_current_allocation"],
                               "nxt": b["close"].shift(-1) / b["close"] - 1,
                               "bret": b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1,
                               "f": b["forecast"], "i": np.arange(len(b)), "z1": r1 / sd30,
                               "sd30": sd30, "rv": b["sizing_realised_vol"], "age": age,
                               "z10": (b["close"] / b["close"].shift(10) - 1) / (sd30 * np.sqrt(10)),
                               "z30": (b["close"] / b["close"].shift(30) - 1) / (sd30 * np.sqrt(30))})
            for h in [5, 10]:
                df[f"fwd{h}"] = b["close"].shift(-h) / b["close"] - 1
            df["cm"] = coin_mean[c]
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    r = d[d.rc & d.bret.notna()].copy()
    def sh(x): return x.mean() / x.std() * np.sqrt(365)
    r["mk"] = r.pos * r.cm
    bd = r.groupby(["w", "day"]).agg(book=("bret", "mean"), hold=("nxt", "mean"), mkt=("mk", "mean"))
    out["book sharpe / hold sharpe / n days"] = f"{sh(bd.book):.3f} / {sh(bd.hold):.3f} / {len(bd)}"
    out["book mean bps / mkt part bps / hold bps"] = f"{bd.book.mean()*1e4:.1f} / {bd.mkt.mean()*1e4:.1f} / {bd.hold.mean()*1e4:.1f}"
    r["vt"] = (0.382099 / r.rv).clip(upper=2)
    r["vtret"] = r.vt * r.nxt
    vd = r.groupby(["w", "day"]).vtret.mean()
    out["vol-target always-long sharpe / mean bps"] = f"{sh(vd):.3f} / {vd.mean()*1e4:.1f}"
    out["corr pos vs vt"] = r[["pos", "vt"]].corr().iloc[0, 1]
    out["share pos>0.01"] = (r.pos > 0.01).mean()
    out["timing per coin-day bps"] = ((r.pos - r.pos.mean()) * (r.nxt - r.cm)).mean() * 1e4
    out["per window"] = r.groupby("w").agg(n=("bret", "size"), sum_book=("bret", "sum"), sum_hold=("nxt", "sum"))
    res = []
    for h in [5, 10]:
        for name, m in [("rising calm", d.rc), ("rising agitated", d.ra)]:
            s = d[m & (d.i % h == 0) & d[f"fwd{h}"].notna()]
            y = s[f"fwd{h}"] - s.cm * h
            for x in ["z1", "z10", "z30", "age", "sd30"]:
                ok = s[x].notna() & y.notna()
                if ok.sum() < 10:
                    continue
                sl = stats.linregress(s[x][ok], y[ok])
                res.append({"h": h, "set": name, "x": x, "n": int(ok.sum()), "slope": sl.slope, "t": sl.slope / sl.stderr})
    out["graded slopes (unusual move)"] = pd.DataFrame(res)
    def q(x, n): return pd.qcut(x.rank(method="first"), n, labels=False)
    ok = r.sd30.notna()
    rr = r[ok].copy(); rr["vq"] = q(rr.sd30, 3)
    out["rc by sd30 tercile"] = rr.groupby("vq").agg(n=("nxt", "size"), sd=("sd30", "mean"),
        nxt_bps=("nxt", lambda x: x.mean()*1e4), t=("nxt", lambda x: x.mean()/x.std()*np.sqrt(len(x))))
    r["aq"] = q(r.age, 4)
    out["rc by regime age quartile"] = r.groupby("aq").agg(n=("nxt", "size"), age=("age", "mean"),
        nxt_bps=("nxt", lambda x: x.mean()*1e4), t=("nxt", lambda x: x.mean()/x.std()*np.sqrt(len(x))))
    ok = r.z30.notna()
    rz = r[ok].copy(); rz["zq"] = q(rz.z30, 4)
    out["rc by z30 quartile"] = rz.groupby("zq").agg(n=("nxt", "size"), z30=("z30", "mean"),
        nxt_bps=("nxt", lambda x: x.mean()*1e4), t=("nxt", lambda x: x.mean()/x.std()*np.sqrt(len(x))))
    return out
