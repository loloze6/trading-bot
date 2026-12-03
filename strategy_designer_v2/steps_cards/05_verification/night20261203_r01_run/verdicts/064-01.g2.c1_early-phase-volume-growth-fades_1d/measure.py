import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "vol_growth"
    MIN_DAYS = 30

    def _get_raw(df):
        """Raw value of vol_growth (last_history_value), from the record; recomputed from volume where missing."""
        n = len(df)
        raw = pd.Series(np.nan, index=df.index, dtype=float)
        flat_col = "debug_info.components.%s.last_history_value" % COMP
        if flat_col in df.columns:
            raw = pd.to_numeric(df[flat_col], errors="coerce")
        elif "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                x = np.nan
                try:
                    if isinstance(v, str):
                        import json
                        v = json.loads(v)
                    if isinstance(v, dict) and COMP in v and isinstance(v[COMP], dict):
                        y = v[COMP].get("last_history_value", np.nan)
                        x = float(y) if y is not None else np.nan
                except Exception:
                    x = np.nan
                vals.append(x)
            raw = pd.Series(vals, index=df.index, dtype=float)
        # fallback: log(mean volume of the last 30 bars / mean volume of the 30 bars before)
        vol = pd.to_numeric(df["volume"], errors="coerce").astype(float)
        recent = vol.rolling(30, min_periods=30).mean()
        before = vol.shift(30).rolling(30, min_periods=30).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            rec = np.log(recent / before)
        rec = rec.replace([np.inf, -np.inf], np.nan)
        raw = raw.where(raw.notna(), rec)
        return raw

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _get_raw(df)
            reg = df["regime"].astype(str) if "regime" in df.columns else pd.Series("", index=df.index)
            active = fc != 0
            n_active += int(active.sum())
            expected_sign = -np.sign(raw)  # grown -> short, shrunk -> long (graded comparison)
            ok = active & (reg == "trending") & raw.notna() & (raw != 0) & (np.sign(fc) == expected_sign)
            n_agree += int(ok.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("The situation is read as the plan's graded comparison: on bars the detector set to 'trending' "
               "(its fresh-regime rule), the forecast must be short where 30-bar volume grew against the 30 bars "
               "before (raw log ratio > 0) and long where it shrank; the case t is the t of the per-day sums of the "
               "cases' values, and fewer than 30 independent days is reported as not observable.")

    main_name = "mean of forecast/10 x (5-bar return minus the coin's mean 5-bar return), grid cases"
    threshold = "confirm: mean > 0 with t >= 2 on >= 30 days; reject: mean < 0 with t <= -2 on >= 30 days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are trending-regime bars whose "
                           "forecast sign is the negated sign of the 30-day volume growth, as the plan's "
                           "Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin mean 5-bar return over all its windows (non-overlapping grid)
    coin_mu = {}
    grid_data = {}
    for coin, wins in bars.items():
        rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                rets.append(r)
                if fc[i] != 0 and pd.notna(ts.iloc[i]):
                    cases.append((ts.iloc[i].floor("D"), float(fc[i]), r))
        coin_mu[coin] = float(np.mean(rets)) if rets else np.nan
        grid_data[coin] = cases

    rows = []
    for coin, cases in grid_data.items():
        mu = coin_mu.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        for day, f, r in cases:
            rows.append((day, f / 10.0 * (r - mu)))

    n_cases = len(rows)
    if n_cases > 0:
        cdf = pd.DataFrame(rows, columns=["day", "v"])
        mean_v = float(cdf["v"].mean())
        daily = cdf.groupby("day")["v"].sum()
        n_days = int(len(daily))
        if n_days >= 2 and daily.std(ddof=1) > 0:
            t = float(daily.mean() / (daily.std(ddof=1) / np.sqrt(n_days)))
        else:
            t = None
    else:
        mean_v, n_days, t = None, 0, None

    counts = {"independent days with a nonzero forecast on the grid": int(n_days), "cases": int(n_cases)}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 independent days with a nonzero forecast on the 5-bar grid (%d)." % n_days
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed (no spread across days), so neither confirm nor reject is met."
    elif mean_v > 0 and t >= 2:
        status = "confirmed"
        decided = "The mean is positive with t >= 2 on at least 30 independent days (confirm rule)."
    elif mean_v < 0 and t <= -2:
        status = "rejected"
        decided = "The mean is negative with t <= -2 on at least 30 independent days (reject rule)."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_v,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": t} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
