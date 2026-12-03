import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    LH = "debug_info.components.wide_day.last_history_value"

    def _day_key(ts):
        t = pd.to_datetime(ts, utc=True, errors="coerce")
        return t.dt.strftime("%Y-%m-%d")

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            high = pd.to_numeric(df["high"], errors="coerce")
            low = pd.to_numeric(df["low"], errors="coerce")
            rng = (high - low).abs()
            # recomputation only where the component is not recorded (within the window)
            recomputed = rng / rng.rolling(20, min_periods=20).mean() - 1.0
            if LH in df.columns:
                raw = pd.to_numeric(df[LH], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # situation: day's range wider than its 20-day mean range (raw > 0); side: long (forecast > 0)
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "OLS slope of 2-bar excess forward return on forecast (choppy-calm, non-overlapping grid)"
    threshold = "confirm: t >= 2 with supporting difference > 0; reject: t <= -2"
    support_name = "mean excess 2-bar return, forecast > 0 minus forecast = 0"
    reading_base = (
        "Each coin's mean 2-bar return is taken over the non-overlapping 2-bar grid of all its windows (all regimes); "
        "the slope's t uses day-clustered standard errors (scores summed per UTC day, with G/(G-1) correction); "
        "the 30-distinct-days minimum is read as applying to the cases with forecast above 0, as the sentence attaches it to them; "
        "per the workflow, unmet minimum counts give 'not observable'."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the day's range "
                           "exceeds its 20-day mean range (raw wide_day > 0), as the Fidelity situation requires."),
            "reading": "Situation taken as raw wide_day value > 0 (recomputed from high-low where not recorded), expected side long.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_all_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            days = _day_key(df["timestamp"]).to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_all_rets.append(r)
                if tr[i] == "choppy" and ag[i] == "calm" and np.isfinite(fc[i]):
                    coin_rows.append((coin, days[i], fc[i], r))
        if coin_all_rets:
            mu = float(np.mean(coin_all_rets))
            for (c, d, f, r) in coin_rows:
                rows.append((c, d, f, r - mu))

    data = pd.DataFrame(rows, columns=["coin", "day", "forecast", "excess"])
    data = data.dropna(subset=["day", "forecast", "excess"])

    n_cases = int(len(data))
    pos = data[data["forecast"] > 0]
    zero = data[data["forecast"] == 0]
    n_pos = int(len(pos))
    n_pos_days = int(pos["day"].nunique()) if n_pos else 0
    n_days_all = int(data["day"].nunique()) if n_cases else 0

    counts = {
        "in-regime grid cases": n_cases,
        "cases with forecast above 0": n_pos,
        "distinct days of cases with forecast above 0": n_pos_days,
        "distinct days of all in-regime grid cases": n_days_all,
        "cases with forecast 0": int(len(zero)),
    }

    # slope and clustered t
    slope = None
    t_val = None
    if n_cases >= 3:
        x = data["forecast"].to_numpy(dtype=float)
        y = data["excess"].to_numpy(dtype=float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = float(y.mean() - b * x.mean())
            e = y - a - b * x
            score = pd.Series(xc * e).groupby(data["day"].to_numpy()).sum().to_numpy()
            G = len(score)
            if G > 1:
                var = float(np.sum(score ** 2)) / sxx ** 2 * (G / (G - 1))
                if var > 0:
                    t_val = b / np.sqrt(var)
            slope = b

    diff = None
    if len(pos) > 0 and len(zero) > 0:
        diff = float(pos["excess"].mean() - zero["excess"].mean())
    support_passed = None if diff is None else bool(diff > 0)

    main = {
        "name": main_name,
        "value": None if slope is None else float(slope),
        "statistic": None if t_val is None else {"name": "slope t, day-clustered", "value": float(t_val)},
        "threshold": threshold,
    }
    supporting = {"name": support_name, "value": diff, "passed": support_passed}
    sc = {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)}

    # minimum counts first
    missing = []
    if n_cases < 100:
        missing.append(f"in-regime grid cases {n_cases} < 100")
    if n_pos < 30:
        missing.append(f"cases with forecast above 0 {n_pos} < 30")
    if n_pos_days < 30:
        missing.append(f"distinct days of positive-forecast cases {n_pos_days} < 30")
    if missing:
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": main,
            "supporting_check": supporting,
            "counts": counts,
            "decided_by": "Minimum count not reached: " + "; ".join(missing) + ".",
            "reading": reading_base,
        }

    if t_val is None or not np.isfinite(t_val):
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in forecast or residuals), so neither rule is met."
    elif t_val >= 2 and support_passed is True:
        status = "confirmed"
        decided = "Confirm rule: the slope's t is 2 or more and the supporting difference is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "Reject rule: the slope's t is -2 or less."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: a confirming slope whose supporting difference is not above 0 (or not computable)."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
