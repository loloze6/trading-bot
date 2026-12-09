import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = range(1, 8)
    rows = []      # month-end cases
    dayrows = []   # every day, for turn-of-month vs other days
    drift = {}
    for coin, wins in bars.items():
        # normal drift per horizon: non-overlapping grid pooled over windows
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].values
            v = b["volume"].values.astype(float)
            n = len(b)
            nxt = ts + pd.Timedelta(days=1)
            is_me = (nxt.dt.day == 1).values
            # in-window same-weekday volume ratio (at least 4 prior weeks)
            vr = np.full(n, np.nan)
            for i in range(n):
                prev = [v[i - 7 * k] for k in range(1, 13) if i - 7 * k >= 0]
                if len(prev) >= 4 and np.mean(prev) > 0:
                    vr[i] = v[i] / np.mean(prev)
            r1 = np.full(n, np.nan)
            r1[1:] = c[1:] / c[:-1] - 1
            dom = ts.dt.day.values
            # turn-of-month: last day of month or days 1-3
            tom = is_me | (dom <= 3)
            for i in range(n):
                dayrows.append((coin, w, i, r1[i], vr[i], bool(tom[i]), bool(is_me[i]), int(dom[i]) if not is_me[i] else 0,
                                b["regime_trend"].iat[i], b["regime_agitation"].iat[i]))
            lh = b.get("debug_info.components.wkday_vol.last_history_value")
            for i in np.where(is_me)[0]:
                rec = dict(coin=coin, w=w, day=str(ts.iat[i].date()), year=ts.iat[i].year,
                           month=ts.iat[i].month, fc=b["forecast"].iat[i],
                           lhv=lh.iat[i] if lh is not None else np.nan, vr=vr[i],
                           trend=b["regime_trend"].iat[i], agit=b["regime_agitation"].iat[i])
                for h in H:
                    rec[f"x{h}"] = (c[i + h] / c[i] - 1 - drift[(coin, h)]) if i + h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    dd = pd.DataFrame(dayrows, columns=["coin","w","i","r1","vr","tom","me","dom","trend","agit"])

    def dct(sub, col):
        s = sub.dropna(subset=[col])
        g = s.groupby("day")[col].mean()
        if len(g) < 3: return (len(s), len(g), np.nan, np.nan)
        return (len(s), len(g), s[col].mean(), g.mean() / (g.std(ddof=1) / np.sqrt(len(g))))

    out = {}
    out["horizon"] = pd.DataFrame([(h,) + dct(df, f"x{h}") for h in H],
                                  columns=["h", "cases", "days", "mean_excess", "t_days"])
    d4 = df.dropna(subset=["x4"]).copy()
    d4["fcq"] = pd.qcut(d4["fc"].rank(method="first"), 5, labels=False)
    out["by_forecast_quintile_x4"] = d4.groupby("fcq").agg(n=("x4","size"), fc=("fc","mean"), vr=("vr","mean"),
                                                         lhv=("lhv","mean"), mean=("x4","mean"), x1=("x1","mean"), x2=("x2","mean"))
    out["corr_fc_lhv_vr"] = d4[["fc","lhv","vr","x4","x2"]].corr(method="spearman")
    out["by_coin_x4"] = d4.groupby("coin")["x4"].agg(["size","mean"])
    out["by_window_x4"] = d4.groupby("w")["x4"].agg(["size","mean"])
    out["by_regime_x4"] = d4.groupby(["trend","agit"])["x4"].agg(["size","mean","std"])
    out["by_monthnum_x4"] = d4.groupby("month")["x4"].agg(["size","mean"])
    # basic theme: turn-of-month daily returns vs other days, by day-of-month code
    dd["drift1"] = dd.groupby("coin")["r1"].transform("mean")
    dd["ex1"] = dd["r1"] - dd["drift1"]
    out["daily_by_dom_turn"] = dd[(dd["me"]) | (dd["dom"] <= 5)].assign(
        code=lambda x: np.where(x["me"], "last", x["dom"].astype(str))).groupby("code").agg(
        n=("ex1","size"), mean_ex1=("ex1","mean"), med_vr=("vr","median"), mean_vr=("vr","mean"))
    other = dd[~dd["tom"]]
    t_ = dd[dd["tom"]]
    out["tom_vs_other"] = pd.DataFrame({
        "n": [len(t_), len(other)],
        "mean_r1": [t_["r1"].mean(), other["r1"].mean()],
        "median_vr": [t_["vr"].median(), other["vr"].median()],
        "mean_log_vr": [np.log(t_["vr"]).mean(), np.log(other["vr"]).mean()]}, index=["turn", "other"])
    out["welch_t_r1_turn_minus_other"] = float(stats.ttest_ind(t_["r1"].dropna(), other["r1"].dropna(), equal_var=False).statistic)
    return out
