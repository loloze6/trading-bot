import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    LHV = "debug_info.components.vol_burst.last_history_value"

    def _num(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        return pd.Series(np.nan, index=df.index)

    # ---------- coin mean daily return over all its windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            c = _num(d, "close")
            r = (c.shift(-1) / c - 1.0).iloc[:-1]
            rets.append(r.dropna())
        allr = pd.concat(rets) if rets else pd.Series(dtype=float)
        coin_mean[coin] = float(allr.mean()) if len(allr) else np.nan

    # ---------- situation check and case collection ----------
    n_active = 0
    n_agree = 0
    case_f, case_x = [], []

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = _num(d, "close")
            vol = _num(d, "volume")
            fc = _num(d, "forecast")
            prev_close = close.shift(1)

            # raw volume ratio component (centred: ratio - 1), recomputed where not recorded
            raw = _num(d, LHV)
            prior_mean = vol.shift(1).rolling(30, min_periods=30).mean()
            recomputed = vol / prior_mean - 1.0
            raw = raw.where(raw.notna(), recomputed)

            up = close > prev_close
            known = prev_close.notna() & raw.notna()
            active = fc.notna() & (fc != 0) & known
            situ = up & (raw > 0) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())

            # cases: detector's 'trending' (= up day, not chop) inside rising calm
            reg = d["regime"].astype(str) if "regime" in d.columns else pd.Series("", index=d.index)
            rt = d["regime_trend"].astype(str) if "regime_trend" in d.columns else pd.Series("", index=d.index)
            ra = d["regime_agitation"].astype(str) if "regime_agitation" in d.columns else pd.Series("", index=d.index)
            nxt = close.shift(-1) / close - 1.0  # inside the window only
            mu = coin_mean.get(coin, np.nan)
            is_case = (reg == "trending") & (rt == "rising") & (ra == "calm") & fc.notna() & nxt.notna()
            if not np.isfinite(mu):
                continue
            for i in np.where(is_case.values)[0]:
                case_f.append(float(fc.iloc[i]))
                case_x.append(float(nxt.iloc[i]) - mu)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    main_name = "OLS slope of next-day excess return on forecast, rising calm up days"
    threshold = "confirm: slope > 0 with t >= 2 and top-third minus zero > 0; reject: slope < 0 with t <= -2"
    reading = ("Up days for the check are close above the prior close inside the window (first bar of each window left out) "
               "with the raw volume ratio above 0 and forecast > 0; cases are bars with regime 'trending' and "
               "regime_trend 'rising' and regime_agitation 'calm', pooled over coins, every bar (1-bar grid); the top third "
               "is the round(n/3) cases with the largest forecast among all cases.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"up-day cases in the regime": len(case_f),
                       "cases with forecast above 0": int(sum(1 for f in case_f if f > 0))},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long on up days with volume above its "
                           "30-day average, so the config does not do what the plan's situation says."),
            "reading": reading,
        }

    f = np.array(case_f, dtype=float)
    x = np.array(case_x, dtype=float)
    n_cases = int(len(f))
    n_pos = int((f > 0).sum())
    counts = {"up-day cases in the regime": n_cases, "cases with forecast above 0": n_pos}

    slope = None
    t = None
    if n_cases >= 3 and np.std(f) > 0:
        lr = stats.linregress(f, x)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    diff = None
    if n_cases > 0:
        k = int(round(n_cases / 3.0))
        order = np.argsort(-f, kind="mergesort")
        top = x[order[:k]] if k > 0 else np.array([])
        zero = x[f == 0]
        if len(top) > 0 and len(zero) > 0:
            diff = float(top.mean() - zero.mean())
    sup_pass = (diff > 0) if diff is not None else None

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
            "threshold": threshold}
    support = {"name": "mean excess next-day return, top-third forecast minus zero forecast",
               "value": diff, "passed": sup_pass}

    if n_cases < 150 or n_pos < 50:
        status = "not observable"
        decided = ("Minimum counts not reached: the plan needs at least 150 up-day cases in the regime with at least "
                   "50 having a forecast above 0 (got %d and %d)." % (n_cases, n_pos))
    elif slope is None or t is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule: the slope is positive with t >= 2 and the top-third minus zero-forecast difference is above 0."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "Reject rule: the slope is negative with t <= -2."
    elif slope > 0 and t >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: a positive slope with t >= 2 but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope has |t| < 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
