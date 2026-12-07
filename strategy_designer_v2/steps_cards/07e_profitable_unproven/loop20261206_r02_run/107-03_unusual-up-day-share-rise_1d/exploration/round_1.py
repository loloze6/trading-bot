def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    rows = []
    for coin in bars:
        for w, b in bars[coin].items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            last = b.groupby("day").tail(1).set_index("day")
            d = days[coin][w].copy()
            d["day"] = pd.to_datetime(d["day"])
            d = d.set_index("day")
            d["rt"] = last["regime_trend"]; d["ra"] = last["regime_agitation"]
            d["alloc"] = last["postRebalance_current_allocation"]
            d["next_book"] = d["book_return"].shift(-1)
            d["next_coin"] = d["coin_return"].shift(-1)
            d["coin"] = coin; d["win"] = w; d["year"] = d.index.year
            rows.append(d.reset_index())
    D = pd.concat(rows, ignore_index=True)
    coinmean = D.groupby("coin")["coin_return"].mean()
    D["cm"] = D["coin"].map(coinmean)
    R = D[(D.rt == "rising") & (D.ra == "calm")].dropna(subset=["next_book"])
    R = R.copy()
    R["market"] = R["alloc"] * R["cm"]
    R["timing"] = R["next_book"] - R["market"]
    bd = R.groupby("day")[["next_book", "next_coin", "market", "timing"]].mean()
    out["book on regime days"] = pd.Series({
        "days": len(bd), "mean_bps": bd.next_book.mean()*1e4,
        "sharpe": bd.next_book.mean()/bd.next_book.std()*np.sqrt(365),
        "hold_mean_bps": bd.next_coin.mean()*1e4,
        "hold_sharpe": bd.next_coin.mean()/bd.next_coin.std()*np.sqrt(365),
        "market_part_bps": bd.market.mean()*1e4, "timing_bps": bd.timing.mean()*1e4,
        "timing_t": bd.timing.mean()/bd.timing.std()*np.sqrt(len(bd))})
    g = R.groupby("coin").agg(coindays=("next_book", "size"), sum_book=("next_book", "sum"),
                              mean_book_bps=("next_book", lambda x: x.mean()*1e4),
                              mean_coin_bps=("next_coin", lambda x: x.mean()*1e4),
                              mean_alloc=("alloc", "mean"), timing_bps=("timing", lambda x: x.mean()*1e4))
    g["share_of_sum"] = g.sum_book / g.sum_book.sum()
    out["by coin"] = g
    gw = R.groupby("win").agg(coindays=("next_book", "size"), sum_book=("next_book", "sum"),
                              mean_coin_bps=("next_coin", lambda x: x.mean()*1e4),
                              timing_bps=("timing", lambda x: x.mean()*1e4))
    gw["share_of_sum"] = gw.sum_book / gw.sum_book.sum()
    out["by window"] = gw
    # in position vs not
    R["inpos"] = R["alloc"].abs() > 1e-6
    out["in position vs flat: next coin return bps"] = R.groupby("inpos")["next_coin"].agg(["size", "mean", "std"]).assign(mean=lambda x: x["mean"]*1e4)
    # grid tests on rising calm: forecast and other features vs fwd returns at several horizons
    res = []
    feats = []
    for coin in bars:
        for w, b in bars[coin].items():
            b = b.reset_index(drop=True)
            c = b["close"].values; n = len(c)
            up = (b["close"].diff() > 0).astype(float)
            sh20 = up.rolling(20).mean(); sh90 = up.rolling(90).mean()
            ret20 = b["close"] / b["close"].shift(20) - 1
            vol20 = b["close"].pct_change().rolling(20).std()
            for h in [1, 3, 5, 10, 20]:
                for i in range(0, n - h, h):
                    if b.regime_trend[i] == "rising" and b.regime_agitation[i] == "calm":
                        feats.append(dict(coin=coin, h=h, fwd=c[i+h]/c[i]-1, fc=b.forecast[i],
                                          sh20=sh20[i], ex=sh20[i]-sh90[i], ret20=ret20[i],
                                          eff=ret20[i]/(vol20[i]*np.sqrt(20)) if vol20[i] > 0 else np.nan))
    F = pd.DataFrame(feats)
    # coin mean fwd return all windows per horizon (grid)
    allf = []
    for coin in bars:
        for w, b in bars[coin].items():
            c = b["close"].values
            for h in [1, 3, 5, 10, 20]:
                for i in range(0, len(c)-h, h):
                    allf.append((coin, h, c[i+h]/c[i]-1))
    A = pd.DataFrame(allf, columns=["coin", "h", "r"]).groupby(["coin", "h"])["r"].mean()
    F["ex_ret"] = F.fwd - [A[(a, h)] for a, h in zip(F.coin, F.h)]
    for h in [1, 3, 5, 10, 20]:
        sub = F[F.h == h]
        for f in ["fc", "sh20", "ex", "ret20", "eff"]:
            s = sub.dropna(subset=[f, "ex_ret"])
            if len(s) > 10:
                r = stats.linregress(s[f], s.ex_ret)
                res.append(dict(h=h, feat=f, n=len(s), slope=r.slope, t=r.slope/r.stderr,
                                corr=r.rvalue))
    out["grid regressions rising calm (excess fwd)"] = pd.DataFrame(res)
    s10 = F[F.h == 10].dropna(subset=["ret20", "sh20"]).copy()
    s10["q_ret20"] = pd.qcut(s10.ret20, 4, labels=False)
    out["h10 by past 20d return quartile"] = s10.groupby("q_ret20")["ex_ret"].agg(["size", "mean", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    s10["q_sh20"] = pd.qcut(s10.sh20.rank(method="first"), 4, labels=False)
    out["h10 by 20d up share quartile"] = s10.groupby("q_sh20")["ex_ret"].agg(["size", "mean", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    return out
