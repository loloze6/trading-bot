import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5          # plan's horizon, in bars
    LOOK = 20      # lowest low of bars t-20..t-1
    BAND = 2.0     # a bet: a rise of the forecast on its side of at least 2 points
    MIN_CASES = 30

    def _quiet_post(df):
        # |post_pipeline_value| of component "quiet" per row (NaN where not recorded)
        flat = "debug_info.components.quiet.post_pipeline_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].tolist()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                q = d.get("quiet")
                if isinstance(q, dict):
                    pv = q.get("post_pipeline_value")
                    try:
                        out[i] = float(pv)
                    except (TypeError, ValueError):
                        pass
        return out

    n_active = 0
    n_agree = 0
    case_ret, case_size, other_ret = [], [], []

    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys(), key=lambda w: int(str(w).lstrip("w")) if str(w).lstrip("w").isdigit() else str(w)):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            low = pd.to_numeric(df["low"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            n = len(df)

            # ---- situation check: close below lowest low of the prior 20 bars, short side
            prior_min = low.shift(1).rolling(LOOK, min_periods=LOOK).min().to_numpy(dtype=float)
            computable = ~np.isnan(prior_min) & ~np.isnan(close)
            brk = computable & (close < prior_min)
            active = (fc != 0) & computable
            n_active += int(active.sum())
            n_agree += int((active & brk & (fc < 0)).sum())

            # ---- short bets (forecast.md 7)
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                if fc[i] >= 0:
                    ref = 0.0
                    continue
                s = -fc[i]
                if s - ref >= BAND:
                    bet[i] = True
                    ref = s
                else:
                    ref = min(ref, s)

            size = np.abs(_quiet_post(df))
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            rc = (rt == "rising") & (ra == "calm")

            # ---- non-overlapping grid 0, 5, 10, ... of the window
            for g in range(0, n, H):
                cell = range(g, min(g + H, n))
                bets_in = [i for i in cell if bet[i]]
                if bets_in:
                    b = bets_in[0]
                    if rc[b] and b + H < n and close[b] > 0 and not np.isnan(close[b + H]):
                        case_ret.append(close[b + H] / close[b] - 1.0)
                        case_size.append(size[b])
                else:
                    if rc[g] and g + H < n and close[g] > 0 and not np.isnan(close[g + H]):
                        other_ret.append(close[g + H] / close[g] - 1.0)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else agreement >= 0.90

    reading = ("A break case is a grid cell (non-overlapping 5-bar grid from each window's first row) holding a short bet "
               "(a rise of the short forecast of at least 2 points), its return taken from the first bet bar's close over 5 bars "
               "with that bar in rising calm, the other group is the rising-calm grid bars whose cell holds no bet, and the "
               "situation check leaves out each window's first 20 bars where the prior 20-bar low cannot be computed from the record; "
               "the plan's 'fewer than 30 break cases' minimum is applied as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"break cases": len(case_ret), "other rising calm grid bars": len(other_ret),
                       "active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars whose close is below the "
                           "lowest low of the prior 20 bars, so the config does not trade the plan's situation on its side."),
            "reading": reading,
        }

    n_cases = len(case_ret)
    n_other = len(other_ret)
    cr = np.array(case_ret, dtype=float)
    orr = np.array(other_ret, dtype=float)

    diff = float(cr.mean() - orr.mean()) if (n_cases > 0 and n_other > 0) else None
    t = None
    if n_cases >= 2 and n_other >= 2:
        tt = stats.ttest_ind(cr, orr, equal_var=False).statistic
        t = float(tt) if np.isfinite(tt) else None

    slope = None
    cs = np.array(case_size, dtype=float)
    ok = ~np.isnan(cs) & ~np.isnan(cr) if n_cases > 0 else np.array([], dtype=bool)
    if ok.sum() >= 3 and np.std(cs[ok]) > 0:
        slope = float(stats.linregress(cs[ok], cr[ok]).slope)
    sup_passed = None if slope is None else bool(slope < 0)

    main = {
        "name": "mean 5-day return, break cases minus other rising calm grid bars (before costs)",
        "value": diff,
        "statistic": {"name": "Welch t", "value": t} if t is not None else None,
        "threshold": "confirm at Welch t <= -2 with slope < 0; reject at Welch t >= +2; otherwise inconclusive",
    }
    support = {"name": "slope of 5-day return on |post_pipeline_value| across break cases",
               "value": slope, "passed": sup_passed}
    counts = {"break cases": n_cases, "other rising calm grid bars": n_other}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} break cases across all coins and windows, below the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The Welch t could not be computed, so neither the confirm nor the reject rule is met."
    elif t <= -2 and sup_passed is True:
        status = "confirmed"
        decided = "The Welch t is -2 or less and the supporting slope is below 0 (plan's confirm rule)."
    elif t >= 2:
        status = "rejected"
        decided = "The Welch t is +2 or more: after breaks the coin rises more than on other rising calm days (plan's reject rule)."
    elif t <= -2:
        status = "inconclusive"
        decided = "The Welch t is -2 or less but the supporting slope is at or above 0 (or not computable) (plan's inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The Welch t lies between -2 and +2 (plan's inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
