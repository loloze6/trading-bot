import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 2
    LH_VOL = "debug_info.components.light_vol.last_history_value"

    act_total = 0
    act_agree = 0
    a_ret, a_fc, a_days = [], [], []
    b_ret = []

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(float)
            high = pd.to_numeric(d["high"], errors="coerce").to_numpy(float)
            low = pd.to_numeric(d["low"], errors="coerce").to_numpy(float)
            vol = pd.to_numeric(d["volume"], errors="coerce").to_numpy(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(float)
            n = len(d)

            # --- situation from raw values and prices ---
            rng = high - low
            with np.errstate(divide="ignore", invalid="ignore"):
                loc = np.where(rng > 0, (close - low) / rng, np.nan)
            # volume ratio vs prior 20-bar mean: recorded raw log ratio where present, else rebuilt inside the window
            prior_mean = pd.Series(vol).shift(1).rolling(20, min_periods=20).mean().to_numpy()
            with np.errstate(divide="ignore", invalid="ignore"):
                ratio_px = np.where(prior_mean > 0, vol / prior_mean, np.nan)
            if LH_VOL in d.columns:
                lhv = pd.to_numeric(d[LH_VOL], errors="coerce").to_numpy(float)
                ratio = np.where(np.isfinite(lhv), np.exp(lhv), ratio_px)
            else:
                ratio = ratio_px
            situ = (loc >= 0.75 - 1e-9) & (ratio < 1.0)
            situ = np.where(np.isfinite(loc) & np.isfinite(ratio), situ, False)

            active = np.isfinite(fc) & (fc != 0)
            act_total += int(active.sum())
            act_agree += int((active & situ & (fc < 0)).sum())

            # --- criterion on the non-overlapping 2-bar grid ---
            trend = d["regime_trend"].astype(str).to_numpy()
            agit = d["regime_agitation"].astype(str).to_numpy()
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            for t in range(0, n - H, H):
                c0, c2 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c2) and c0 > 0):
                    continue
                if not np.isfinite(fc[t]):
                    continue
                r = c2 / c0 - 1.0
                if fc[t] < 0:
                    a_ret.append(r)
                    a_fc.append(fc[t])
                    a_days.append(str(ts.iloc[t].date()) if pd.notna(ts.iloc[t]) else None)
                elif fc[t] == 0 and trend[t] == "rising" and agit[t] == "calm":
                    b_ret.append(r)

    agreement = (act_agree / act_total) if act_total > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "2-bar forward return after forecast<0 minus after rising-calm forecast-0 bars (non-overlapping grid)"
    thr = "confirm: difference <= 0 with Welch t <= -2 (and slope > 0); reject: difference >= 0 with Welch t >= +2"
    reading = ("Situation = close location (close-low)/(high-low) >= 0.75 from prices and volume ratio < 1 from the recorded "
               "light_vol log ratio (rebuilt from prices where not recorded), expected short; the situation group is every grid "
               "bar with forecast < 0 (not further filtered by regime), the comparison is grid bars with regime_trend 'rising', "
               "regime_agitation 'calm' and forecast 0, and the plan's 'fewer than 30' minimums are applied as not observable.")

    n_a = len(a_ret)
    n_days = len(set(x for x in a_days if x is not None))
    counts = {"situation cases on the grid": n_a,
              "distinct days of situation cases": n_days,
              "comparison cases (rising calm, forecast 0) on the grid": len(b_ret),
              "active bars": act_total}

    if act_total == 0 or not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": ("No active bars in the record." if act_total == 0 else
                           f"Only {agreement:.1%} of active bars are short bars with close in the top quarter of the range "
                           f"and volume below its prior 20-day mean, under the 90 % required."),
            "reading": reading,
        }

    a = np.array(a_ret, float)
    b = np.array(b_ret, float)
    diff = float(a.mean() - b.mean()) if (n_a > 0 and len(b) > 0) else None
    tval = None
    if n_a >= 2 and len(b) >= 2:
        tt = stats.ttest_ind(a, b, equal_var=False)
        tval = float(tt.statistic) if np.isfinite(tt.statistic) else None

    slope = None
    if n_a >= 3 and np.std(a_fc) > 0:
        slope = float(stats.linregress(np.array(a_fc, float), a).slope)
    slope_pass = None if slope is None else bool(slope > 0)

    main = {"name": main_name, "value": diff,
            "statistic": ({"name": "Welch t", "value": tval} if tval is not None else None),
            "threshold": thr}
    supp = {"name": "OLS slope of 2-bar return on forecast among situation cases, > 0",
            "value": slope, "passed": slope_pass}
    sc = {"agreement": agreement, "passed": True}

    if n_a < 30:
        status, dec = "not observable", f"Fewer than 30 situation cases on the grid ({n_a})."
    elif n_days < 30:
        status, dec = "not observable", f"Situation cases fall on fewer than 30 distinct days ({n_days})."
    elif tval is None or diff is None:
        status, dec = "not observable", "Too few rising calm flat comparison cases on the grid to compute a Welch t."
    elif diff <= 0 and tval <= -2:
        if slope_pass:
            status, dec = "confirmed", "The difference is <= 0 with Welch t <= -2 and the supporting slope is above 0."
        else:
            status, dec = "inconclusive", "A confirming Welch t <= -2 but the supporting slope is not above 0."
    elif diff >= 0 and tval >= 2:
        status, dec = "rejected", "The difference is >= 0 with Welch t >= +2."
    else:
        status, dec = "inconclusive", "The Welch t lies between -2 and +2, meeting neither the confirm nor the reject rule."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": supp, "counts": counts, "decided_by": dec, "reading": reading}
