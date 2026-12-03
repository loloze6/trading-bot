import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    bars = data["bars"]; days = data["days"]
    rows = []      # coin-day rows on regime days
    grid = []      # non-overlapping grid cases
    for coin in bars:
        # coin mean daily return over all windows
        allr = pd.concat([days[coin][w]["coin_return"] for w in days[coin]]).dropna()
        mu = allr.mean()
        for w, b in bars[coin].items():
            b = b.reset_index(drop=True)
            d = days[coin][w].reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            nxt = np.r_[c[1:] / c[:-1] - 1, np.nan]
            bv = b["postRebalance_total_value"].values
            tv = b["total_portfolio_value"].values
            booknext = np.r_[tv[1:] / bv[:-1] - 1, np.nan]  # approx book return close t -> close t+1 incl. next fee approx
            dbook = d["book_return"].values
            bookn = np.r_[dbook[1:], np.nan] if len(d) == n else booknext
            inreg = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            alloc = b["postRebalance_current_allocation"].values
            r = pd.Series(c).pct_change()
            vol30 = r.rolling(30).std().values
            ret5 = np.r_[[np.nan]*5, c[5:] / c[:-5] - 1]
            raw = ret5 / (vol30 * np.sqrt(5))
            ret20 = np.r_[[np.nan]*20, c[20:] / c[:-20] - 1]
            ret1 = r.values
            for i in range(n):
                if inreg[i] and not np.isnan(nxt[i]):
                    rows.append((coin, w, int(w[1:]), i, alloc[i], nxt[i], bookn[i], mu, raw[i], ret1[i]/vol30[i] if vol30[i] else np.nan, ret20[i]))
            for h in (1, 3, 5, 10, 20):
                for i in range(0, n - h, h):
                    if inreg[i]:
                        grid.append((coin, w, h, c[i+h]/c[i]-1, raw[i], ret1[i]/vol30[i] if vol30[i] else np.nan, ret20[i], alloc[i], b["forecast"].values[i]))
    R = pd.DataFrame(rows, columns=["coin","w","wn","i","alloc","fwd","book","mu","raw","z1","ret20"])
    G = pd.DataFrame(grid, columns=["coin","w","h","fwd","raw","z1","ret20","alloc","fc"])
    # decomposition
    R["mkt"] = R["alloc"] * R["mu"]
    out["decomp"] = pd.Series({
        "regime coin-days": len(R), "share in position": (R.alloc.abs() > 0).mean(),
        "mean alloc": R.alloc.mean(),
        "book mean (bps, coin-day)": 1e4 * R.book.mean(),
        "position x nextret mean bps": 1e4 * (R.alloc * R.fwd).mean(),
        "market rise part bps": 1e4 * R.mkt.mean(),
        "holding mean nextret bps": 1e4 * R.fwd.mean(),
        "coin overall mean daily bps (avg)": 1e4 * R.mu.mean()})
    R["pnl"] = R.alloc * R.fwd
    out["by coin"] = R.groupby("coin").agg(days=("pnl","size"), pnl_bps=("pnl", lambda x: 1e4*x.mean()),
        pnl_sum=("pnl","sum"), hold_bps=("fwd", lambda x: 1e4*x.mean()), alloc=("alloc","mean"))
    out["by window"] = R.groupby("wn").agg(days=("pnl","size"), pnl_sum=("pnl","sum"),
        hold_sum=("fwd","sum"), alloc=("alloc","mean"))
    # alloc buckets: in vs out
    R["inpos"] = R.alloc > 0
    out["in vs out next ret"] = R.groupby("inpos").fwd.agg(["size", lambda x: 1e4*x.mean(), "std"])
    # grid: by horizon, raw tercile
    res = []
    for h, g in G.groupby("h"):
        g = g.dropna(subset=["raw"]).copy()
        g["dm"] = g.fwd - g.groupby("coin").fwd.transform("mean")
        g["q"] = pd.qcut(g.raw, 3, labels=["lo","mid","hi"])
        m = g.groupby("q").dm.mean()
        hi, lo = g[g.q=="hi"].dm, g[g.q=="lo"].dm
        t = stats.ttest_ind(hi, lo, equal_var=False).statistic
        sl = stats.linregress(g.raw, g.dm)
        g2 = g.dropna(subset=["ret20"])
        sl20 = stats.linregress(g2.ret20, g2.dm)
        res.append(dict(h=h, n=len(g), lo=m["lo"]*100, mid=m["mid"]*100, hi=m["hi"]*100, t_hi_lo=t,
                        slope_t_raw=sl.slope/sl.stderr, slope_t_ret20=sl20.slope/sl20.stderr,
                        raw_mean_fwd=g.fwd.mean()*100))
    out["grid by horizon (pct, demeaned in regime)"] = pd.DataFrame(res)
    return out
