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
            # days in regime run
            grp = (rc != rc.shift()).cumsum()
            age = rc.groupby(grp).cumcount() + 1
            ma200 = b["close"].rolling(200, min_periods=200).mean()
            df = pd.DataFrame({"coin": c, "w": w, "day": ts.dt.floor("D"), "year": ts.dt.year,
                               "rc": rc, "pos": b["postRebalance_current_allocation"],
                               "nxt": b["close"].shift(-1) / b["close"] - 1,
                               "bret": b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1,
                               "f": b["forecast"], "i": np.arange(len(b)), "z1": r1 / sd30,
                               "sd30": sd30, "rv": b["sizing_realised_vol"], "age": age,
                               "z10": (b["close"] / b["close"].shift(10) - 1) / (sd30 * np.sqrt(10)),
                               "dist200": b["close"] / ma200 - 1})
            for h in [5, 10]:
                df[f"fwd{h}"] = b["close"].shift(-h) / b["close"] - 1
            df["cm"] = coin_mean[c]
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    r = d[d.rc & d.bret.notna()].copy()
    # book by day
    def sh(x): return x.mean() / x.std() * np.sqrt(365)
    bd = r.groupby(["w", "day"]).agg(book=("bret", "mean"), hold=("nxt", "mean"),
                                      mkt=("pos", lambda p: (p * r.loc[p.index, "cm"]).mean()))
    out["book sharpe / hold sharpe / n days"] = f"{sh(bd.book):.3f} / {sh(bd.hold):.3f} / {len(bd)}"
    out["book mean bps / mkt part bps / hold bps"] = f"{bd.book.mean()*1e4:.1f} / {bd.mkt.mean()*1e4:.1f} / {bd.hold.mean()*1e4:.1f}"
    # vol-scaled holding: pos = target/rv capped 2
    r["vt"] = (0.382099 / r.rv).clip(upper=2)
    r["vtret"] = r.vt * r.nxt
    vd = r.groupby(["w", "day"]).vtret.mean()
    out["vol-target always-long sharpe / mean bps"] = f"{sh(vd):.3f} / {vd.mean()*1e4:.1f}"
    out["corr pos vs vt"] = r[["pos", "vt"]].corr().iloc[0, 1]
    out["share pos>0"] = (r.pos > 0.01).mean()
    # timing: demeaned pos x next ret
    out["timing per coin-day bps"] = ((r.pos - r.pos.mean()) * (r.nxt - r.cm)).mean() * 1e4
    # per window
    pw = r.groupby("w").agg(n=("bret", "size"), sum_book=("bret", "sum"), sum_hold=("nxt", "sum"))
    out["per window"] = pw
    # signed z1 graded, 10-bar grid, rc
    res = []
    for h in [5, 10]:
        for name, m in [("rising calm", d.rc), ("rising agitated", (d.dist200.notna()) & ~d.rc)]:
            s = d[m & (d.i % h == 0) & d[f"fwd{h}"].notna() & d.z1.notna()]
            y = s[f"fwd{h}"] - s.cm * h
            for x in ["z1", "z10", "dist200", "age", "sd30"]:
                ok = s[x].notna()
                sl = stats.linregress(s[x][ok], y[ok])
                res.append({"h": h, "set": name, "x": x, "n": ok.sum(), "slope": sl.slope, "t": sl.slope / sl.stderr})
    out["graded slopes (unusual move)"] = pd.DataFrame(res)
    # rc: realised vol tercile -> next-day ret per unit and absolute
    r["vq"] = pd.qcut(r.sd30, 3, labels=False)
    out["rc by sd30 tercile"] = r.groupby("vq").agg(n=("nxt", "size"), sd=("sd30", "mean"),
        nxt_bps=("nxt", lambda x: x.mean()*1e4), ratio=("nxt", lambda x: x.mean()/x.std()))
    r["aq"] = pd.qcut(r.age, 4, labels=False, duplicates="drop")
    out["rc by regime age quartile"] = r.groupby("aq").agg(n=("nxt", "size"), age=("age", "mean"),
        nxt_bps=("nxt", lambda x: x.mean()*1e4), t=("nxt", lambda x: x.mean()/x.std()*np.sqrt(len(x))))
    r["dq"] = pd.qcut(r.dist200, 4, labels=False)
    out["rc by dist200 quartile"] = r.groupby("dq").agg(n=("nxt", "size"), dist=("dist200", "mean"),
        nxt_bps=("nxt", lambda x: x.mean()*1e4), t=("nxt", lambda x: x.mean()/x.std()*np.sqrt(len(x))))
    return out
