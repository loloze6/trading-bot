import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "heavy_rally"

    def _ts(s):
        if np.issubdtype(s.dtype, np.number):
            unit = "ms" if s.abs().max() > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def _comp_raw(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"]:
                val = np.nan
                try:
                    d = v
                    if isinstance(d, str):
                        d = json.loads(d)
                    if isinstance(d, dict) and COMP in d and isinstance(d[COMP], dict):
                        x = d[COMP].get("last_history_value")
                        if x is not None:
                            val = float(x)
                except Exception:
                    val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    n_active = 0
    n_agree = 0
    case_rows = []  # (coin, day, short_ret, vol_ratio)
    coin_mu = {}

    for coin, wins in bars.items():
        all_next = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            nxt = close.shift(-1) / close - 1.0
            all_next.append(nxt.dropna().values)
        allr = np.concatenate(all_next) if all_next else np.array([])
        coin_mu[coin] = float(np.mean(allr)) if allr.size else np.nan

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            volume = pd.to_numeric(df["volume"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            ts = _ts(df["timestamp"])
            day = ts.dt.floor("D")

            # situation: day's return >= 2 standard deviations of the last 20 daily returns
            ret = close / close.shift(1) - 1.0
            s1 = ret.rolling(20, min_periods=20).std(ddof=1)
            s0 = ret.rolling(20, min_periods=20).std(ddof=0)
            sp = ret.shift(1).rolling(20, min_periods=20).std(ddof=1)
            variants = [ret / s1, ret / s0, ret / sp]
            spike = pd.concat(variants, axis=1).replace([np.inf, -np.inf], np.nan)
            computable = spike.notna().any(axis=1)
            sit = (spike >= 2.0 - 1e-9).any(axis=1)
            raw = _comp_raw(df)
            reg = df["regime"].astype(str) if "regime" in df.columns else pd.Series("", index=df.index)
            fallback = raw.notna() & (raw > 0) & (reg == "mean_reversion")
            sit = sit.where(computable, fallback)

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc < 0)).sum())

            vr = volume / volume.rolling(20, min_periods=20).mean()
            nxt = close.shift(-1) / close - 1.0
            for i in np.where((fc < 0).values)[0]:
                r = nxt.iloc[i]
                if pd.isna(r):
                    continue
                case_rows.append((coin, day.iloc[i], -float(r), float(vr.iloc[i]) if pd.notna(vr.iloc[i]) else np.nan))

    reading = ("Spike recomputed in-window as the day's close-to-close return over the 20-day std of daily returns "
               "(accepted if >= 2 under ddof 1, ddof 0 or the previous 20 returns; on a window's first 20 bars, where "
               "it cannot be computed, the recorded heavy_rally raw value > 0 under regime mean_reversion stands in); "
               "the main mean is over cases with a t whose standard error clusters (sums) case deviations per UTC day; "
               "the minimum of 30 case days is treated as a minimum count (not observable); the median split puts "
               "ratio above the median in heavy, at or below in light, on case rows with a 20-bar volume ratio, "
               "and its Welch t uses case rows; a reject rule is checked before the confirm rule.")

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else bool(agreement >= 0.9)

    main_name = "mean next-day short return in excess of the short of the coin's mean daily return"
    thr = "confirm: mean > 0 with t >= 2 and heavy minus light > 0; reject: t <= -2 or heavy-minus-light Welch t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"case days": None, "active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of the active bars are short on days whose return is >= 2 standard deviations "
                           "of the last 20 daily returns, under the 90%% needed." % (100 * agreement)),
            "reading": reading,
        }

    cdf = pd.DataFrame(case_rows, columns=["coin", "day", "sr", "vr"])
    if len(cdf):
        cdf["mu"] = cdf["coin"].map(coin_mu)
        cdf["x"] = cdf["sr"] + cdf["mu"]  # short return minus short of mean = sr - (-mu)
        cdf = cdf[cdf["x"].notna()]
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    mean = t = None
    if n_cases:
        mean = float(cdf["x"].mean())
        dev = cdf["x"] - mean
        e = dev.groupby(cdf["day"]).sum().values
        D = len(e)
        if D >= 2:
            var = (e ** 2).sum() / (n_cases ** 2) * D / (D - 1)
            t = float(mean / np.sqrt(var)) if var > 0 else None

    diff = wt = None
    n_heavy = n_light = 0
    if n_cases:
        sub = cdf[cdf["vr"].notna()]
        if len(sub):
            med = sub["vr"].median()
            h = sub.loc[sub["vr"] > med, "x"].values
            l = sub.loc[sub["vr"] <= med, "x"].values
            n_heavy, n_light = len(h), len(l)
            if n_heavy and n_light:
                diff = float(h.mean() - l.mean())
            if n_heavy >= 2 and n_light >= 2:
                r = stats.ttest_ind(h, l, equal_var=False)
                wt = float(r.statistic) if np.isfinite(r.statistic) else None

    sup_pass = None if diff is None else bool(diff > 0)
    counts = {"case days": n_days, "cases": n_cases, "heavy cases": int(n_heavy), "light cases": int(n_light)}

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 case days (%d): the plan's minimum is not reached." % n_days
    elif (t is not None and t <= -2) or (wt is not None and wt <= -2):
        status = "rejected"
        if t is not None and t <= -2:
            decided = "The mean excess short return has t <= -2: rallies are followed by further rises."
        else:
            decided = "Heavy minus light has a Welch t <= -2."
    elif mean is not None and t is not None and mean > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean excess short return is above 0 with t >= 2, and heavy minus light is above 0."
    else:
        status = "inconclusive"
        if t is not None and t >= 2:
            decided = "Main t >= 2 but heavy minus light is at or below 0 (or not measurable) with its t above -2."
        else:
            decided = "The main t is between -2 and 2 (or not measurable)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": None if t is None else {"name": "t of the mean, cases summed per day", "value": t},
                         "threshold": thr},
        "supporting_check": {"name": "heavy minus light mean excess short return (Welch t %s)" %
                                     ("n/a" if wt is None else "%.3f" % wt),
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
