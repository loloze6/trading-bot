import json
import ast
import numpy as np
import pandas as pd
from scipy import stats

H = 20
BAND = 2.0
MIN_CASES = 30
MIN_DAYS = 25


def _parse_cell(c):
    if isinstance(c, dict):
        return c
    if isinstance(c, str) and c.strip():
        try:
            return json.loads(c)
        except Exception:
            try:
                return ast.literal_eval(c)
            except Exception:
                return None
    return None


def _recorded_component(df, cid, field="last_history_value"):
    col = f"debug_info.components.{cid}.{field}"
    if col in df.columns:
        return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, c in enumerate(df["debug_info.components"].to_numpy()):
            d = _parse_cell(c)
            if isinstance(d, dict):
                comp = d.get(cid)
                if isinstance(comp, dict):
                    v = comp.get(field)
                    try:
                        out[i] = float(v)
                    except (TypeError, ValueError):
                        pass
    return out


def _clustered_t(values, days):
    v = np.asarray(values, dtype=float)
    n = len(v)
    if n < 2:
        return None
    m = v.mean()
    s = pd.Series(v - m).groupby(np.asarray(days)).sum().to_numpy()
    g = len(s)
    if g < 2:
        return None
    var = (g / (g - 1.0)) * np.sum(s ** 2) / (n ** 2)
    if var <= 0:
        return None
    return float(m / np.sqrt(var))


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df0 in wins.items():
            df = df0.reset_index(drop=True).copy()
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            high = pd.to_numeric(df["high"], errors="coerce").to_numpy(dtype=float)
            low = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)

            # shock: recorded raw value of the identical strategy component 'fall', else recomputed from prices
            rec = _recorded_component(df, "fall")
            ret = pd.Series(close).pct_change()
            vol = ret.rolling(30, min_periods=30).std(ddof=1)
            recomputed = (ret / vol.replace(0, np.nan)).to_numpy(dtype=float)
            shock = np.where(np.isnan(rec), recomputed, rec)

            # close location from the high: (high - close) / (high - low)
            rng = high - low
            with np.errstate(divide="ignore", invalid="ignore"):
                loc = np.where(rng > 0, (high - close) / rng, np.nan)

            situ = (shock <= -2.0 + 1e-9) & (loc >= 0.75 - 1e-9)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

            ts = pd.to_datetime(df["timestamp"], utc=True)
            prepared[(coin, w)] = (close, fc, ts)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else agreement >= 0.90

    main_name = "mean unusual 20-bar move after short cases, short direction"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and supporting difference > 0; reject: mean < 0 with t <= -2, or mean > 0 with supporting Welch t <= -2"
    sup_name = "unusual move, |forecast| above median minus below median"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are short forecasts on shock days "
                          "(1-day return <= -2 usual moves over 30 days with the close in the lowest quarter of the day's range).",
            "reading": "Situation taken as scaled 1-day return <= -2 (recorded 'fall' raw value, recomputed from closes when missing) "
                       "and (high - close)/(high - low) >= 0.75, side short.",
        }

    # ---------- 2. drift per coin: mean non-overlapping 20-bar return over all windows ----------
    drift = {}
    for coin, wins in bars.items():
        rs = []
        for w in wins:
            close = prepared[(coin, w)][0]
            for p in range(0, len(close) - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rs.append(b / a - 1.0)
        drift[coin] = float(np.mean(rs)) if rs else np.nan

    # ---------- 3. cases ----------
    vals, absf, days = [], [], []
    for (coin, w), (close, fc, ts) in prepared.items():
        n = len(close)
        lowest = 0.0  # lowest |forecast| on short side since last bet
        bet = np.zeros(n, dtype=bool)
        for i in range(n):
            f = fc[i]
            if f < 0:
                a = -f
                if a - lowest >= BAND - 1e-12:
                    bet[i] = True
                    lowest = a
                else:
                    lowest = min(lowest, a)
            else:
                lowest = 0.0
        seen_cells = set()
        for i in np.where(bet)[0]:
            cell = i // H
            if cell in seen_cells:
                continue
            seen_cells.add(cell)
            if i + H >= n:
                continue
            a, b = close[i], close[i + H]
            if not (np.isfinite(a) and np.isfinite(b) and a > 0) or not np.isfinite(drift[coin]):
                continue
            r = b / a - 1.0
            vals.append(-(r - drift[coin]))
            absf.append(abs(fc[i]))
            days.append(ts.iloc[i].floor("D").isoformat())

    n_cases = len(vals)
    n_days = len(set(days))
    counts = {"cases": n_cases, "distinct days": n_days}
    reading = ("A case is a forecast fall of at least 2 points from its least-short level since the last bet (from 0 after flat), "
               "the first such case in each 20-bar grid cell (counted from each window's first row) is kept and measured from its own close "
               "to 20 bars later within the window, drift is each coin's mean non-overlapping 20-bar return pooled over its windows, "
               "the day-clustered t uses a G/(G-1) correction, cases exactly at the median |forecast| are left out of the supporting split, "
               "and the plan's 'fewer than 30 cases or fewer than 25 days' is treated as a minimum count (not observable).")

    if n_cases == 0:
        mean = None
        t_main = None
    else:
        v = np.asarray(vals)
        mean = float(v.mean())
        t_main = _clustered_t(v, days)

    # supporting check
    diff = None
    welch_t = None
    if n_cases >= 2:
        v = np.asarray(vals)
        fa = np.asarray(absf)
        med = np.median(fa)
        hi = v[fa > med]
        lo = v[fa < med]
        if len(hi) >= 1 and len(lo) >= 1:
            diff = float(hi.mean() - lo.mean())
            if len(hi) >= 2 and len(lo) >= 2:
                tt = stats.ttest_ind(hi, lo, equal_var=False)
                welch_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
    sup_passed = None if diff is None else bool(diff > 0)

    main = {"name": main_name, "value": mean,
            "statistic": None if t_main is None else {"name": "t of the mean, cases of one day together", "value": t_main},
            "threshold": threshold}
    supporting = {"name": sup_name, "value": diff, "passed": sup_passed,
                  "welch_t": welch_t}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Minimum counts not reached: {n_cases} cases (need 30) on {n_days} distinct days (need 25)."
    elif t_main is None or mean is None:
        status = "inconclusive"
        decided = "The main t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean < 0 and t_main <= -2:
        status = "rejected"
        decided = "Reject: the mean unusual move is negative (a rebound) with t <= -2."
    elif mean > 0 and welch_t is not None and welch_t <= -2:
        status = "rejected"
        decided = "Reject: the main measure is positive but the larger-minus-smaller difference has Welch t <= -2."
    elif mean > 0 and t_main >= 2 and diff is not None and diff > 0:
        status = "confirmed"
        decided = "Confirm: the mean unusual move is positive with t >= 2 and the supporting difference is above 0."
    elif mean > 0 and t_main >= 2:
        status = "inconclusive"
        decided = "Inconclusive: the main measure confirms but the supporting difference is at or below 0 (or missing) with Welch t above -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the main t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
