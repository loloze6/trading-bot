def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = 48
    rows = []
    bookdays = []
    trades_rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            fwd = np.full(n, np.nan)
            fwd[:n-H] = c[H:] / c[:n-H] - 1
            fwd1 = np.full(n, np.nan)
            fwd1[:n-1] = c[1:] / c[:-1] - 1
            ret24 = pd.Series(c).pct_change(24).values
            vol = b["volume"].values
            v24 = pd.Series(vol).rolling(24).mean()
            vbase = v24.shift(24).rolling(720).mean() if False else pd.Series(vol).shift(24).rolling(720).mean()
            vr = (v24 / vbase).values
            absm = pd.Series(np.abs(pd.Series(c).pct_change(24).values)).rolling(720).mean().values
            fz = ret24 / absm
            ts = pd.to_datetime(b["timestamp"])
            inreg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(n), "fwd": fwd, "fwd1": fwd1,
                               "fc": b["forecast"].values, "alloc": b["postRebalance_current_allocation"].values,
                               "inreg": inreg, "ret24": ret24, "vr": vr, "fz": fz,
                               "hour": ts.dt.hour.values, "year": ts.dt.year.values,
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                               "day": ts.dt.floor("D").values})
            rows.append(df)
        for w, t in data["trades"][coin].items():
            if len(t):
                tt = t.copy(); tt["coin"] = coin; trades_rows.append(tt)
    A = pd.concat(rows, ignore_index=True)
    # holding mean per coin on grid (all windows)
    grid = A[A["pos"] % H == 0].dropna(subset=["fwd"])
    hold = grid.groupby("coin")["fwd"].mean()
    std = grid.groupby("coin")["fwd"].std()
    A["ex"] = A["fwd"] - A["coin"].map(hold)
    A["exz"] = A["ex"] / A["coin"].map(std)
    G = A[(A["pos"] % H == 0)].dropna(subset=["fwd"])
    Gr = G[G["inreg"]]
    out["regime grid: by forecast>0"] = Gr.groupby(Gr["fc"] > 0).agg(n=("ex", "size"), ex=("ex", "mean"), tot=("fwd", "mean"))
    pos = Gr[Gr["fc"] > 0].copy()
    pos["q"] = pd.qcut(pos["fc"].rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["regime fc>0 by forecast quartile"] = pos.groupby("q").agg(n=("ex", "size"), fc=("fc", "mean"), ex=("ex", "mean"), tot=("fwd", "mean"), win=("fwd", lambda s: (s > 0).mean()))
    # fall size vs volume components within regime falls
    f = Gr[Gr["ret24"] < 0].dropna(subset=["fz", "vr"]).copy()
    f["fzq"] = pd.qcut(f["fz"], 3, labels=["deep", "mid", "small"])
    f["vrq"] = pd.qcut(f["vr"], 3, labels=["vlo", "vmid", "vhi"])
    out["regime falls: fall x volume tercile mean ex"] = f.pivot_table(index="fzq", columns="vrq", values="ex", aggfunc="mean")
    out["regime falls: counts"] = f.pivot_table(index="fzq", columns="vrq", values="ex", aggfunc="size")
    # outside regime: same signal (falls) everywhere, by regime
    allf = G[G["ret24"] < 0].dropna(subset=["fz", "vr"]).copy()
    allf["deepheavy"] = (allf["fz"] < allf["fz"].quantile(0.33)) & (allf["vr"] > allf["vr"].quantile(0.67))
    allf["reg"] = allf["trend"].astype(str) + "_" + allf["agit"].astype(str)
    out["all falls by regime and deep-heavy: mean ex"] = allf.pivot_table(index="reg", columns="deepheavy", values="ex", aggfunc=["mean", "size"])
    # book days in regime: book vs holding
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            ts = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby(ts.values).last()
            reg = ((last["regime_trend"] == "falling") & (last["regime_agitation"] == "agitated"))
            al = last["postRebalance_current_allocation"]
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.set_index("day")
            dd["reg_prev"] = reg.reindex(dd.index).shift(1)
            dd["al_prev"] = al.reindex(dd.index).shift(1)
            dd["coin"] = coin; dd["w"] = w
            dl.append(dd.reset_index())
    D = pd.concat(dl, ignore_index=True)
    Dr = D[D["reg_prev"] == True].dropna(subset=["book_return", "coin_return"])
    out["regime days: book vs coin"] = pd.Series({"n": len(Dr), "book_mean": Dr["book_return"].mean(), "coin_mean": Dr["coin_return"].mean(),
        "book_sd": Dr["book_return"].std(), "coin_sd": Dr["coin_return"].std(), "mean_alloc": Dr["al_prev"].mean(),
        "corr": Dr[["book_return", "coin_return"]].corr().iloc[0, 1]})
    Dr = Dr.copy(); Dr["aq"] = pd.qcut(Dr["al_prev"].rank(method="first"), 4, labels=["a1", "a2", "a3", "a4"])
    out["regime days by prev alloc quartile"] = Dr.groupby("aq").agg(al=("al_prev", "mean"), coin=("coin_return", "mean"), book=("book_return", "mean"), n=("coin_return", "size"))
    out["regime days by coin"] = Dr.groupby("coin").agg(n=("coin_return", "size"), book=("book_return", "mean"), coin=("coin_return", "mean"), al=("al_prev", "mean"))
    out["regime days by window"] = Dr.groupby("w").agg(n=("coin_return", "size"), book=("book_return", "mean"), coin=("coin_return", "mean"))
    T = pd.concat(trades_rows, ignore_index=True)
    out["trades"] = pd.Series({"n": len(T), "mean_pl": T["profit_loss_percent"].mean(), "mean_net": T["net_profit_loss_percent"].mean(),
                               "median_dur_h": T["duration_minutes"].median() / 60, "share_dur_le_48h": (T["duration_minutes"] <= 48 * 60).mean()})
    return out
