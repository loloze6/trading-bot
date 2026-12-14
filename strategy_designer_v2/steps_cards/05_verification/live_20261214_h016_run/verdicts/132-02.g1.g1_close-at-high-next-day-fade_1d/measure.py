import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "close_loc"

    def _parse_comp(v):
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return np.nan
        if isinstance(v, dict):
            c = v.get(COMP)
            if isinstance(c, dict):
                x = c.get("last_history_value")
                try:
                    return float(x) if x is not None else np.nan
                except Exception:
                    return np.nan
        return np.nan

    def _raw_close_loc(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_parse_comp).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        hi = df["high"].astype(float)
        lo = df["low"].astype(float)
        cl = df["close"].astype(float)
        rng = hi - lo
        recomputed = ((cl - lo) / rng).where(rng > 0)
        return raw.where(raw.notna(), recomputed)

    # ---------- coin mean daily return over all windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = df["close"].astype(float).reset_index(drop=True)
            r = (c.shift(-1) / c - 1.0).iloc[:-1]
            rets.append(r.dropna())
        coin_mean[coin] = float(pd.concat(rets).mean()) if rets else np.nan

    # ---------- situation check + collect cases ----------
    n_active = 0
    n_agree = 0
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            cl_loc = _raw_close_loc(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (cl_loc > 0) & (fc < 0)
            n_agree += int(agree.sum())

            close = df["close"].astype(float)
            nxt = close.shift(-1) / close - 1.0
            in_reg = (df["regime_trend"].astype(str) == "choppy") & \
                     (df["regime_agitation"].astype(str) == "agitated")
            sel = in_reg & (fc < 0) & nxt.notna() & cl_loc.notna()
            cm = coin_mean.get(coin, np.nan)
            if np.isnan(cm):
                continue
            for i in np.where(sel.values)[0]:
                rows.append((float(cl_loc.iloc[i]), float(nxt.iloc[i]) - cm))

    main_name = "top-minus-bottom tercile (by close location) mean next-day excess return"
    threshold = "Welch t <= -2 with top-third mean < 0 confirms; t >= +2 rejects; otherwise inconclusive; >= 100 coin-days per tercile"
    reading = ("Terciles are cut on the raw close location (the plan's ranked quantity, equivalent to |forecast| ranking) "
               "pooled over all coins' in-regime coin-days with forecast < 0, by sorted rank with n//3 cases in each of the "
               "top and bottom thirds; the situation is a close above the day's low (close location > 0) on the short side; "
               "the plan's 'at least 100 per tercile' minimum is applied as 'not observable'.")

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "top-third mean excess return below 0", "value": None, "passed": None},
            "counts": {"top tercile coin-days": 0, "bottom tercile coin-days": 0},
            "decided_by": "No active bars in the record, so fewer than 100 coin-days per tercile.",
            "reading": reading,
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of active bars are short bars on days closing above their low: "
                           "the forecast's sign/activity disagrees with the plan's close-location fade."),
            "reading": reading,
        }

    n = len(rows)
    k = n // 3
    if n > 0:
        arr = np.array(rows, dtype=float)
        order = np.argsort(arr[:, 0], kind="mergesort")
        bottom = arr[order[:k], 1]
        top = arr[order[n - k:], 1] if k > 0 else np.array([])
    else:
        bottom = np.array([])
        top = np.array([])

    counts = {"top tercile coin-days": int(len(top)), "bottom tercile coin-days": int(len(bottom))}

    if len(top) < 100 or len(bottom) < 100:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "top-third mean excess return below 0", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "Fewer than the plan's minimum of 100 coin-days in each tercile.",
            "reading": reading,
        }

    top_mean = float(np.mean(top))
    bot_mean = float(np.mean(bottom))
    diff = top_mean - bot_mean
    t = float(stats.ttest_ind(top, bottom, equal_var=False).statistic)
    support_pass = bool(top_mean < 0)

    if t <= -2 and support_pass:
        status = "confirmed"
        decided = "Top-minus-bottom Welch t <= -2 and the top-third mean excess return is below 0 (confirm rule)."
    elif t >= 2:
        status = "rejected"
        decided = "Top-minus-bottom Welch t >= +2: high-close days rise more the next day (reject rule)."
    elif t <= -2:
        status = "inconclusive"
        decided = "Welch t <= -2 but the top-third mean excess return is not below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "Welch t lies between -2 and +2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": float(diff),
                         "statistic": {"name": "Welch t", "value": t},
                         "threshold": threshold},
        "supporting_check": {"name": "top-third mean next-day excess return below 0",
                             "value": top_mean, "passed": support_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
