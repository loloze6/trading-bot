import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    COMP = "sharp_fall"
    BAND = 2.0

    def _parse_components(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                try:
                    import ast
                    d = ast.literal_eval(v)
                    return d if isinstance(d, dict) else None
                except Exception:
                    return None
        return None

    def _raw_series(df):
        n = len(df)
        out = np.full(n, np.nan)
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            out = pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        elif "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, v in enumerate(vals):
                d = _parse_components(v)
                if not d:
                    continue
                c = d.get(COMP)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x)
                    except Exception:
                        pass
        # fallback: recompute from prices where not recorded (1-bar return, lag 2, / 20-bar std of 1-bar returns)
        close = df["close"].astype(float).to_numpy()
        r = pd.Series(close).pct_change()
        sd = r.rolling(20, min_periods=20).std(ddof=1)
        rec = (r / sd).shift(2).to_numpy(dtype=float)
        miss = np.isnan(out)
        out[miss] = rec[miss]
        return out

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = _raw_series(df)
            prev2 = pd.Series(close).shift(2).to_numpy(dtype=float)
            prepared[(coin, w)] = (df, close, fc, raw)
            for i in range(len(df)):
                if fc[i] == 0:
                    continue
                if np.isnan(raw[i]) or np.isnan(prev2[i]):
                    continue  # situation cannot be computed on this bar: left out
                n_active += 1
                sit = (raw[i] <= -2.0) and (close[i] < prev2[i])
                if sit and fc[i] < 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess short 20-bar return per case"
    main_thr = "confirm: mean > 0 with t >= 2 (cases of a day summed); reject: t <= -2"
    sup_name = "OLS slope of excess 20-bar return on fall depth (raw usual moves)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": "Fewer than 90% of the non-zero forecast bars are short bars where the fall two bars back is at or below -2 usual daily moves and the close is below the close two bars back"
                          + ("" if agreement is not None else " (no active bar could be checked)") + ".",
            "reading": "Active bars whose situation could not be computed (missing raw value or close two bars back) were left out of the agreement share.",
        }

    # ---------- coin drift: mean 20-bar return on the non-overlapping grid of all windows ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).to_numpy()
            for i in range(0, len(c) - H, H):
                if c[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + H]):
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    cases = []  # (day, excess_return, raw)
    for (coin, w), (df, close, fc, raw) in prepared.items():
        n = len(df)
        side = 0
        ref = 0.0
        bet = np.zeros(n, dtype=bool)
        for i in range(n):
            f = fc[i]
            s = int(np.sign(f))
            if s == 0:
                side, ref = 0, 0.0
                continue
            if s != side:
                side, ref = s, 0.0
            mag = abs(f)
            if mag - ref >= BAND:
                if s < 0:
                    bet[i] = True
                ref = mag
            else:
                ref = min(ref, mag)
        ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
        for start in range(0, n, H):
            idx = np.where(bet[start:min(start + H, n)])[0]
            if len(idx) == 0:
                continue
            t = start + int(idx[0])
            if t + H >= n:
                continue
            if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                continue
            d = drift.get(coin, np.nan)
            if not np.isfinite(d):
                continue
            ex = close[t + H] / close[t] - 1.0 - d
            day = ts.iloc[t].strftime("%Y-%m-%d") if pd.notna(ts.iloc[t]) else None
            if day is None:
                continue
            cases.append((day, ex, raw[t]))

    n_cases = len(cases)
    n_days = len(set(c[0] for c in cases))
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    # main measure
    short_ex = np.array([-c[1] for c in cases], dtype=float)
    mean_v = float(np.mean(short_ex)) if n_cases > 0 else None
    t_main = None
    if n_cases > 1 and n_days > 1:
        dev = short_ex - short_ex.mean()
        per_day = pd.Series(dev).groupby([c[0] for c in cases]).sum().to_numpy()
        m = len(per_day)
        var_mean = (per_day ** 2).sum() / (n_cases ** 2) * (m / (m - 1.0))
        if var_mean > 0:
            t_main = float(short_ex.mean() / np.sqrt(var_mean))

    # supporting check: OLS slope of excess return on raw depth
    slope = None
    t_slope = None
    xs = np.array([c[2] for c in cases], dtype=float)
    ys = np.array([c[1] for c in cases], dtype=float)
    ok = np.isfinite(xs) & np.isfinite(ys)
    if ok.sum() >= 3 and np.std(xs[ok]) > 0:
        lr = stats.linregress(xs[ok], ys[ok])
        slope = float(lr.slope)
        if lr.stderr and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)
    # deeper fall = more negative raw value -> lower return means positive slope
    sup_pass = None if t_slope is None else bool(t_slope >= 2.0)

    reading = ("A case is the first short bet (forecast at least 2 points deeper than its lowest short level since the last bet) "
               "in each 20-bar grid cell counted from each window's first row, kept only if close[t+20] is in the same window, "
               "with no extra regime filter; the main t sums deviations per UTC day; the slope is ordinary OLS of the un-negated "
               "excess return on the recorded raw value (recomputed from prices if missing), a positive slope meaning a deeper fall gives a lower return; "
               "the plan's 30 cases on 30 days minimum is applied as 'not observable'.")

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = "The plan's minimum of at least 30 cases on at least 30 distinct days is not reached."
    elif (t_main is not None and t_main <= -2.0) or (t_slope is not None and t_slope <= -2.0):
        status = "rejected"
        if t_main is not None and t_main <= -2.0:
            decided = "Reject: the mean excess short return has t <= -2 (the coin rises against its drift after the cases)."
        else:
            decided = "Reject: the slope's t is >= 2 in the opposite direction (a deeper fall gives a higher return)."
    elif mean_v is not None and mean_v > 0 and t_main is not None and t_main >= 2.0:
        if sup_pass:
            status = "confirmed"
            decided = "Confirm: the mean excess short return is positive with t >= 2 and the slope's t is >= 2 with a deeper fall giving a lower return."
        else:
            status = "inconclusive"
            decided = "Inconclusive: the main measure meets the confirm rule but the slope's |t| < 2."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the main measure's t is between -2 and 2 (or not computable) and no reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_v,
            "statistic": None if t_main is None else {"name": "t of the mean, cases of a day summed", "value": t_main},
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name + (" (slope=%s)" % (None if slope is None else round(slope, 6))),
                             "value": t_slope, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
