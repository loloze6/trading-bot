import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    COMP = "fall"  # strategy component: 3-day return, the same as the detector's fall3

    def _parse_components(val):
        if isinstance(val, dict):
            return val
        if isinstance(val, str):
            try:
                d = json.loads(val)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def _recorded_fall(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse_components(v)
                if not d or COMP not in d:
                    continue
                c = d[COMP]
                if isinstance(c, dict) and "last_history_value" in c:
                    try:
                        out[i] = float(c["last_history_value"])
                    except Exception:
                        pass
        return out

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars):
        for win in sorted(bars[coin]):
            df = bars[coin][win].reset_index(drop=True)
            if len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            rec = _recorded_fall(df)
            ret3 = np.full(len(df), np.nan)
            if len(df) > 3:
                ret3[3:] = close[3:] / close[:-3] - 1.0
            # use the recorded raw value; recompute from prices only where it is missing
            fall = np.where(np.isnan(rec), ret3, rec)
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            agree = active & np.isfinite(fall) & (fall < 0) & (f < 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "|forecast|-weighted mean short-side 7-bar excess return over the coin's mean 7-bar return"
    threshold = ("confirm: > 0 with t >= 2 on >= 30 independent cases and supporting check passes; "
                 "reject: < 0 with t <= -2 on >= 30 independent cases")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with a 3-day return "
                           "below 0, the plan's situation and side." if n_active > 0 else
                           "The record has no bar with a non-zero forecast, so the plan's situation cannot be matched."),
            "reading": "The situation is checked on the 3-day return (recorded 'fall' raw value, recomputed from closes "
                       "where missing) and a negative forecast; the regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin in sorted(bars):
        grid_rets = []
        coin_cases = []
        for win in sorted(bars[coin]):
            df = bars[coin][win].reset_index(drop=True)
            n = len(df)
            if n <= H:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for p in range(0, n - H, H):
                r = close[p + H] / close[p] - 1.0
                if not np.isfinite(r):
                    continue
                grid_rets.append(r)
                if np.isfinite(f[p]) and f[p] < 0 and not pd.isna(ts.iloc[p]):
                    coin_cases.append((ts.iloc[p].floor("D"), r, abs(f[p])))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for day, r, w in coin_cases:
            rows.append({"coin": coin, "day": day, "excess": -(r - mu), "w": w})

    cases = pd.DataFrame(rows, columns=["coin", "day", "excess", "w"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"independent cases (days)": n_days, "cases (coin grid bars)": n_cases}

    value = None
    tval = None
    if n_cases > 0 and cases["w"].sum() > 0:
        W = float(cases["w"].sum())
        value = float((cases["w"] * cases["excess"]).sum() / W)
        cases["dev"] = cases["w"] * (cases["excess"] - value)
        D = cases.groupby("day")["dev"].sum().to_numpy()
        G = len(D)
        if G > 1:
            var = (G / (G - 1.0)) * float(np.sum(D ** 2)) / (W ** 2)
            if var > 0:
                tval = float(value / np.sqrt(var))

    # supporting check: top third vs bottom third of |forecast|
    sup_val = None
    sup_pass = None
    if n_cases >= 3:
        k = n_cases // 3
        srt = cases.sort_values("w", kind="mergesort").reset_index(drop=True)
        bottom = srt["excess"].iloc[:k].mean()
        top = srt["excess"].iloc[n_cases - k:].mean()
        sup_val = float(top - bottom)
        sup_pass = bool(top > bottom)

    main = {
        "name": main_name,
        "value": value,
        "statistic": {"name": "t of the weighted mean, deviations summed per day", "value": tval} if tval is not None else None,
        "threshold": threshold,
    }
    supporting = {"name": "mean short-side excess, top third minus bottom third of |forecast|",
                  "value": sup_val, "passed": sup_pass}

    if n_days < 30 or value is None or tval is None:
        status = "not observable"
        decided = "Fewer than 30 independent cases (distinct days with a short grid case): %d." % n_days
    elif value > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The weighted mean short-side excess is above 0 with t >= 2 on at least 30 independent cases, and the top third beats the bottom third."
    elif value < 0 and tval <= -2:
        status = "rejected"
        decided = "The weighted mean short-side excess is below 0 with t <= -2 on at least 30 independent cases."
    elif value > 0 and tval >= 2:
        status = "inconclusive"
        decided = "The t confirms but the supporting check fails (top third not above bottom third)."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": ("Grid bars are positions 0,7,14,... of each window with the 7-bar return inside the window, the coin's "
                    "mean is over all its grid returns in all windows, independent cases are the distinct days of the cases "
                    "(the t uses per-day summed weighted deviations with a G/(G-1) factor), and the thirds are the "
                    "floor(n/3) smallest and largest |forecast| cases, compared on unweighted means."),
    }
