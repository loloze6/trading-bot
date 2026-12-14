import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "volume_ratio"
    H = 5
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _parse_comp(v):
        # Read the recorded raw value of the component from a nested debug_info.components cell.
        if v is None:
            return np.nan
        if isinstance(v, float) and np.isnan(v):
            return np.nan
        d = v
        if isinstance(v, str):
            try:
                d = json.loads(v)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        x = c.get("last_history_value")
        try:
            return float(x) if x is not None else np.nan
        except Exception:
            return np.nan

    def _vol_ratio(df):
        if FLAT_COL in df.columns:
            rec = pd.to_numeric(df[FLAT_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            rec = df["debug_info.components"].apply(_parse_comp).astype(float)
        else:
            rec = pd.Series(np.nan, index=df.index)
        # Fallback only where not recorded: volume / mean of the 30 prior volumes, inside the window.
        vol = pd.to_numeric(df["volume"], errors="coerce")
        prior = vol.shift(1).rolling(30, min_periods=30).mean()
        recomputed = vol / prior.replace(0, np.nan)
        return rec.where(rec.notna(), recomputed)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            day_move = close / close.shift(1) - 1.0
            active = fc != 0
            valid = day_move.notna()
            mask = active & valid
            situation = day_move > 0
            n_active += int(mask.sum())
            n_agree += int((mask & situation & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "Welch t of mean excess 5-bar return, top third minus bottom third of volume ratio (up days in rising regime)"
    threshold = "confirm: positive with Welch t >= 2 and top-third mean excess > 0; reject: Welch t <= -2; at least 100 cases per third"
    reading_base = ("Situation check uses only the up close (1-bar close change > 0 within the window, first bar of each window left out), "
                    "the rising regime being the plan's Regime line and so not part of it; side long; ")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of the %d bars with a non-zero forecast are up-close bars with a positive forecast, "
                           "below the 90%% needed: the config's forecast does not follow the plan's situation and side."
                           % (100 * agreement, n_active)),
            "reading": reading_base.rstrip("; ") + ".",
        }

    # ---------- 2. criterion ----------
    case_ret = []
    case_vr = []
    case_coin = []
    coin_mean = {}
    for coin, wins in bars.items():
        all_grid = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            vr = _vol_ratio(df).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_grid.append(r)
                if fc[i] > 0 and np.isfinite(vr[i]):
                    coin_cases.append((r, float(vr[i])))
        if len(all_grid) == 0:
            continue
        m = float(np.mean(all_grid))
        coin_mean[coin] = m
        for r, v in coin_cases:
            case_ret.append(r - m)
            case_vr.append(v)
            case_coin.append(coin)

    case_ret = np.asarray(case_ret, dtype=float)
    case_vr = np.asarray(case_vr, dtype=float)
    n_cases = len(case_ret)

    if n_cases > 0:
        order = np.argsort(case_vr, kind="mergesort")
        parts = np.array_split(order, 3)
        bottom = case_ret[parts[0]]
        middle = case_ret[parts[1]]
        top = case_ret[parts[2]]
    else:
        bottom = middle = top = np.array([])

    counts = {
        "cases in total": int(n_cases),
        "cases in the bottom third": int(len(bottom)),
        "cases in the middle third": int(len(middle)),
        "cases in the top third": int(len(top)),
    }
    reading = (reading_base +
               "cases pooled over all coins and split into three equal-size thirds by sorted recorded volume ratio "
               "(stable sort, extra cases to the lower thirds), the coin's mean 5-bar return taken on the same 5-bar grid "
               "of all its windows, and a third below 100 cases read as 'not observable'.")

    if min(len(bottom), len(middle), len(top)) < 100 or n_cases < 300:
        diff = float(np.mean(top) - np.mean(bottom)) if len(top) > 0 and len(bottom) > 0 else None
        top_mean = float(np.mean(top)) if len(top) > 0 else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": diff, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "top third mean excess 5-bar return > 0", "value": top_mean,
                                 "passed": (top_mean > 0) if top_mean is not None else None},
            "counts": counts,
            "decided_by": "The plan's minimum of 100 cases in each third (300 in total) is not reached.",
            "reading": reading,
        }

    diff = float(np.mean(top) - np.mean(bottom))
    t = stats.ttest_ind(top, bottom, equal_var=False).statistic
    t = float(t) if np.isfinite(t) else 0.0
    top_mean = float(np.mean(top))
    support = bool(top_mean > 0)

    if t >= 2 and diff > 0 and support:
        status = "confirmed"
        decided = "Top minus bottom third is positive with Welch t >= 2 and the top third's mean excess return is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "Top minus bottom third has Welch t <= -2: heavier-volume up days do worse (exhaustion)."
    elif t >= 2:
        status = "inconclusive"
        decided = "Welch t >= 2 but the top third's mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "Welch t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": diff,
                         "statistic": {"name": "Welch t", "value": t},
                         "threshold": threshold},
        "supporting_check": {"name": "top third mean excess 5-bar return > 0", "value": top_mean, "passed": support},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
