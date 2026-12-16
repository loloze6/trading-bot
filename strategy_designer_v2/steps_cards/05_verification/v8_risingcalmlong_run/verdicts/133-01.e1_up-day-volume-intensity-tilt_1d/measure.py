import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.updown_vol.last_history_value"
    PERIOD = 20

    def _recompute_raw(df):
        # ln(mean volume of up days / mean volume of down days) over the last 20 bars, inside the window
        close = df["close"].astype(float).values
        vol = df["volume"].astype(float).values
        n = len(df)
        out = np.full(n, np.nan)
        for t in range(PERIOD, n):
            c = close[t - PERIOD: t + 1]
            v = vol[t - PERIOD + 1: t + 1]
            d = np.diff(c)
            up = v[d > 0]
            dn = v[d < 0]
            if len(up) == 0 or len(dn) == 0:
                continue
            mu, md = np.mean(up), np.mean(dn)
            if mu > 0 and md > 0:
                out[t] = np.log(mu / md)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values.astype(float)
            else:
                raw = np.full(len(df), np.nan)
            if np.isnan(raw[(~np.isnan(fc)) & (fc != 0)]).any():
                rec = _recompute_raw(df)
                raw = np.where(np.isnan(raw), rec, raw)
            active = (~np.isnan(fc)) & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc > 0) & (~np.isnan(raw)) & (raw > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    threshold_txt = ("confirm: slope t >= 2 with the supporting check passing; reject: slope t <= -2; "
                     "at least 100 grid cases in rising calm across at least 4 coins")
    main_name = "OLS slope of 10-bar excess forward return on forecast, rising-calm grid bars"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in the situation on the long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the 20-day "
                           "log ratio of up-day to down-day mean volume is above 0, as the Fidelity's situation requires."),
            "reading": "The situation is read as a raw up/down log volume ratio above 0 with a positive forecast; the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    coin_means = {}
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H])) or close[t] == 0:
                    continue
                r = close[t + H] / close[t] - 1.0
                all_rets.append(r)
                trend = df["regime_trend"].iloc[t]
                agit = df["regime_agitation"].iloc[t]
                if trend == "rising" and agit == "calm" and np.isfinite(fc[t]):
                    rows.append((coin, w, t, r, fc[t]))
        coin_means[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    samp = pd.DataFrame(rows, columns=["coin", "window", "pos", "ret", "forecast"])
    if len(samp):
        samp["excess"] = samp["ret"] - samp["coin"].map(coin_means)
        samp = samp.dropna(subset=["excess", "forecast"])

    n_cases = int(len(samp))
    n_coins = int(samp["coin"].nunique()) if n_cases else 0
    n_pos = int((samp["forecast"] > 0).sum()) if n_cases else 0
    n_zero = int((samp["forecast"] == 0).sum()) if n_cases else 0

    # slope and t
    slope = None
    tval = None
    if n_cases >= 3 and samp["forecast"].nunique() > 1:
        x = samp["forecast"].values.astype(float)
        y = samp["excess"].values.astype(float)
        res = stats.linregress(x, y)
        slope = float(res.slope)
        if res.stderr is not None and np.isfinite(res.stderr) and res.stderr > 0:
            tval = float(res.slope / res.stderr)

    # supporting check
    sup_val = None
    sup_pass = None
    if n_pos > 0 and n_zero > 0:
        sup_val = float(samp.loc[samp["forecast"] > 0, "excess"].mean()
                        - samp.loc[samp["forecast"] == 0, "excess"].mean())
        sup_pass = bool(sup_val > 0)
    elif n_cases > 0:
        sup_pass = False

    counts = {
        "grid cases in the regime": n_cases,
        "coins": n_coins,
        "grid cases with forecast above 0": n_pos,
        "grid cases with forecast 0": n_zero,
    }

    if n_cases < 100 or n_coins < 4:
        status = "not observable"
        decided = (f"The plan's minimum of 100 rising-calm grid cases across at least 4 coins is not reached "
                   f"({n_cases} cases, {n_coins} coins).")
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no variation of the forecast), so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting check passes."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if tval is None else {"name": "OLS slope t", "value": tval},
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "mean excess return, forecast > 0 minus forecast 0",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("The coin's mean 10-bar return is the mean over the non-overlapping grid of all its windows (all regimes), "
                    "a grid case needs its forward close inside the window, the plan's 'fewer cases' rule is reported as "
                    "not observable, and a supporting check with an empty group counts as failed."),
    }
