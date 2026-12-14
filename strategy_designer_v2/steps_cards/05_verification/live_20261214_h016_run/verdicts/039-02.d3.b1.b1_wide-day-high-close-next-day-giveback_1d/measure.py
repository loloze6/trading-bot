import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "close_above_mid"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _parse_comp(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(cell, str):
            try:
                d = json.loads(cell)
            except Exception:
                try:
                    d = ast.literal_eval(cell)
                except Exception:
                    return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    # ---------- gather per coin ----------
    frames = []
    for coin, wins in bars.items():
        coin_parts = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            if "timestamp" in d.columns:
                d = d.sort_values("timestamp")
            d = d.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            high = pd.to_numeric(d["high"], errors="coerce")
            low = pd.to_numeric(d["low"], errors="coerce")
            # raw component value: recorded if present, else recomputed from prices
            if FLAT_COL in d.columns:
                raw = pd.to_numeric(d[FLAT_COL], errors="coerce")
            elif "debug_info.components" in d.columns:
                raw = d["debug_info.components"].apply(_parse_comp).astype(float)
            else:
                raw = pd.Series(np.nan, index=d.index)
            recomputed = (close - (high + low) / 2.0) / close * 100.0
            raw = raw.where(raw.notna(), recomputed)
            out = pd.DataFrame({
                "coin": coin,
                "window": w,
                "timestamp": pd.to_datetime(d["timestamp"], utc=True),
                "forecast": pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0),
                "raw": raw,
                # next-day return inside the window only
                "r_next": close.shift(-1) / close - 1.0,
            })
            coin_parts.append(out)
        if not coin_parts:
            continue
        cdf = pd.concat(coin_parts, ignore_index=True)
        # coin's mean daily return over all its windows together
        cdf["mu"] = cdf["r_next"].dropna().mean()
        frames.append(cdf)

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": None, "supporting_check": None,
            "counts": {"bars with a forecast below 0": 0},
            "decided_by": "No bars in the record.",
            "reading": "none",
        }
    allb = pd.concat(frames, ignore_index=True)

    # ---------- situation check ----------
    active = allb[allb["forecast"] != 0]
    n_active = len(active)
    if n_active > 0:
        ok = (active["raw"] > 0) & (active["forecast"] < 0)
        agreement = float(ok.mean())
    else:
        agreement = 0.0
    passed = n_active > 0 and agreement >= 0.90

    main_name = "t of mean of (-forecast/10) x (coin mean daily return - next-day return), cases summed per day"
    threshold = "t >= 2 confirms (with the check passing); t <= -2 rejects"
    reading = ("Situation = raw close-minus-mid-range in percent of close > 0 with forecast < 0; "
               "the 100-bar minimum counts every forecast-below-0 bar across coins and windows (the measures use those with a next bar in the same window); "
               "cases are grouped by UTC day of the bar's timestamp; the larger half is |forecast| above the median, the smaller half at or below it.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of the active bars are short bars with the close above its day's mid-range, "
                           "below the 90%% the plan's situation requires." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- criterion ----------
    neg = allb[allb["forecast"] < 0]
    n_neg = int(len(neg))
    cases = neg.dropna(subset=["r_next", "mu"]).copy()
    cases["day"] = cases["timestamp"].dt.floor("D")
    cases["val"] = (-cases["forecast"] / 10.0) * (cases["mu"] - cases["r_next"])
    daily = cases.groupby("day")["val"].sum()
    n_days = int(len(daily))
    mean_val = float(daily.mean()) if n_days > 0 else None
    t_val = None
    if n_days > 1:
        sd = float(daily.std(ddof=1))
        if sd > 0:
            t_val = float(mean_val / (sd / np.sqrt(n_days)))

    # supporting check
    sup_val = None
    sup_pass = None
    if len(cases) >= 2:
        a = cases["forecast"].abs()
        med = float(a.median())
        ex = cases["r_next"] - cases["mu"]
        big = ex[a > med]
        small = ex[a <= med]
        if len(big) > 0 and len(small) > 0:
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val < 0)

    counts = {
        "bars with a forecast below 0": n_neg,
        "cases with a next-day return": int(len(cases)),
        "days": n_days,
    }
    main = {
        "name": main_name,
        "value": mean_val,
        "statistic": {"name": "t of the mean (daily sums)", "value": t_val} if t_val is not None else None,
        "threshold": threshold,
    }
    support = {
        "name": "mean excess next-day return, larger |forecast| half minus smaller half",
        "value": sup_val,
        "passed": sup_pass,
    }

    if n_neg < 100:
        status = "not observable"
        decided = "Fewer than 100 bars with a forecast below 0 across all coins and windows (%d)." % n_neg
    elif t_val is None:
        status = "inconclusive"
        decided = "The main measure's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The main measure's t is 2 or more and the supporting check passes."
    elif t_val <= -2:
        status = "rejected"
        decided = "The main measure's t is -2 or less."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The main measure's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The main measure's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
