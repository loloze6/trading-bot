import json
import numpy as np
import pandas as pd
from scipy import stats

COMP_ID = "below_prior_low"
HORIZON = 3
PERIOD = 30
MIN_CASES = 30


def _raw_from_debug(df):
    """Recorded raw value (last_history_value) of the component, NaN where not recorded."""
    n = len(df)
    out = np.full(n, np.nan)
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        out = pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        return out
    if "debug_info.components" not in df.columns:
        return out
    col = df["debug_info.components"].tolist()
    for i, v in enumerate(col):
        try:
            if isinstance(v, str):
                v = json.loads(v)
            if isinstance(v, dict):
                c = v.get(COMP_ID)
                if isinstance(c, str):
                    c = json.loads(c)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    if x is not None:
                        out[i] = float(x)
        except Exception:
            pass
    return out


def _raw_from_prices(close):
    """Percent distance of close from the lowest close of the previous 30 bars (bar t excluded)."""
    c = pd.Series(close, dtype=float)
    prior_low = c.shift(1).rolling(PERIOD, min_periods=PERIOD).min()
    return ((c / prior_low - 1.0) * 100.0).to_numpy(dtype=float)


def measure(bars):
    # ---------- 1. situation check ----------
    active = 0
    agree = 0
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_from_debug(df)
            raw_p = _raw_from_prices(close)
            raw = np.where(np.isnan(raw), raw_p, raw)
            act = (~np.isnan(fc)) & (fc != 0)
            active += int(act.sum())
            sit = (~np.isnan(raw)) & (raw < 0) & (fc > 0)
            agree += int((act & sit).sum())
    agreement = (agree / active) if active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    if active == 0:
        passed = False

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": active},
            "decided_by": ("no active bars: the forecast never takes the plan's long position on breaks of the prior 30-day closing low"
                           if active == 0 else
                           "fewer than 90 % of active bars are long bars where the close is below the prior 30-day closing low"),
            "reading": "situation = raw percent distance from the prior 30-bar closing low below 0 (recorded value, recomputed from closes where not recorded), side = long (forecast > 0).",
        }

    # ---------- 2. criterion ----------
    case_ret, case_fc, other_ret = [], [], []
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            n = len(df)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            trend = df["regime_trend"].astype(str).str.lower().to_numpy()
            agit = df["regime_agitation"].astype(str).str.lower().to_numpy()
            for t in range(0, n, HORIZON):
                if t + HORIZON >= n:
                    continue
                if trend[t] != "falling" or agit[t] != "agitated":
                    continue
                c0, c1, f = close[t], close[t + HORIZON], fc[t]
                if np.isnan(c0) or np.isnan(c1) or np.isnan(f) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                if f > 0:
                    case_ret.append(r)
                    case_fc.append(f)
                elif f == 0:
                    other_ret.append(r)

    n_cases = len(case_ret)
    n_others = len(other_ret)
    counts = {"cases on the grid across all coins and windows": n_cases,
              "other falling agitated grid bars": n_others}

    mean_c = float(np.mean(case_ret)) if n_cases else None
    mean_o = float(np.mean(other_ret)) if n_others else None
    diff = (mean_c - mean_o) if (mean_c is not None and mean_o is not None) else None

    t_val = None
    if n_cases >= 2 and n_others >= 2:
        tt = stats.ttest_ind(np.array(case_ret), np.array(other_ret), equal_var=False)
        if np.isfinite(tt.statistic):
            t_val = float(tt.statistic)

    rho = None
    if n_cases >= 3 and np.std(case_fc) > 0 and np.std(case_ret) > 0:
        r_ = stats.spearmanr(case_fc, case_ret).correlation
        if np.isfinite(r_):
            rho = float(r_)
    sup_passed = None if rho is None else bool(rho > 0)

    main = {
        "name": "3-bar forward return, cases (forecast > 0) minus other falling agitated grid bars (forecast = 0), before costs",
        "value": diff,
        "statistic": {"name": "Welch t", "value": t_val} if t_val is not None else None,
        "threshold": "confirm: Welch t >= 2 with cases' mean above others' and Spearman > 0; reject: Welch t <= -2",
    }
    support = {"name": "Spearman correlation of forecast and 3-bar forward return among cases",
               "value": rho, "passed": sup_passed}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"fewer than {MIN_CASES} cases on the grid across all coins and windows ({n_cases})."
    elif t_val is None:
        status = "inconclusive"
        decided = "Welch t could not be computed (too few other falling agitated grid bars), so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and diff is not None and diff > 0 and sup_passed is True:
        status = "confirmed"
        decided = "Welch t >= 2 with the cases' mean forward return above the others' and the Spearman correlation above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "Welch t <= -2: cases are followed by lower 3-bar returns than other falling agitated days."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "Welch t >= 2 but the Spearman correlation among cases is not above 0 (or the mean difference is not positive): inconclusive."
    else:
        status = "inconclusive"
        decided = "Welch t is between -2 and 2: inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": "Grid bars are positions 0, 3, 6, ... of each window with a full 3-bar forward return inside the window, the regime is read on the grid bar itself, and the plan's 'fewer than 30 cases' rule is applied as the minimum count giving 'not observable'.",
    }
