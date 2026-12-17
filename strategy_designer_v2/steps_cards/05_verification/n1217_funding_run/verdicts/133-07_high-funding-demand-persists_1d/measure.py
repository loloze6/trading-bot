import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    RAW = "debug_info.components.funding_gap.last_history_value"
    MIN_CASES = 300
    MIN_DAYS = 100

    def to_day(ts):
        s = pd.Series(ts)
        if np.issubdtype(s.dtype, np.number):
            v = s.astype(float)
            mx = np.nanmax(np.abs(v.values)) if len(v) else 0
            unit = "ms" if mx > 1e11 else "s"
            d = pd.to_datetime(v, unit=unit, utc=True)
        else:
            d = pd.to_datetime(s, utc=True)
        return d.dt.floor("D").astype(str).values

    # ---------- 1. situation check ----------
    # Fidelity: today's funding above its 90 prior days' mean -> long, graded by the gap.
    # Raw value = prior 90-day mean minus today's funding, so the expected side is sign(-raw).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values.astype(float)
            else:
                raw = np.full(len(df), np.nan)
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            exp_side = np.sign(-raw)
            ok = active & np.isfinite(raw) & (raw != 0) & (np.sign(f) == exp_side)
            n_agree += int(ok.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "pooled slope of 7-bar excess return on forecast"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive"
    reading = ("Raw value read as prior 90-day mean minus today's funding (situation side = sign of -raw, every nonzero gap); "
               "grid at positions 0,7,14,... of each window with t+7 inside it, coin mean 7-bar return over that grid in all its windows, "
               "OLS with intercept on all grid cases, t from day-clustered (summed per day) standard errors with G/(G-1) correction, "
               "and the minimums counted on grid cases with nonzero forecast and their distinct days.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are bars where the forecast's sign equals the side "
                           "the Fidelity expects (long when today's funding is above its 90-day prior mean, short when below)."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            f = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            days = to_day(df["timestamp"].values)
            for i in range(0, len(df) - H, H):
                r = c[i + H] / c[i] - 1.0 if (np.isfinite(c[i]) and c[i] != 0 and np.isfinite(c[i + H])) else np.nan
                coin_rows.append((coin, days[i], f[i], r))
        if not coin_rows:
            continue
        rets = np.array([x[3] for x in coin_rows], dtype=float)
        valid = np.isfinite(rets)
        if not valid.any():
            continue
        mu = float(np.mean(rets[valid]))
        for (cn, d, fc, r) in coin_rows:
            if np.isfinite(r) and np.isfinite(fc):
                rows.append((cn, d, fc, r - mu))

    if rows:
        data = pd.DataFrame(rows, columns=["coin", "day", "f", "y"])
    else:
        data = pd.DataFrame(columns=["coin", "day", "f", "y"])

    nz = data[data["f"] != 0]
    n_cases = int(len(nz))
    n_days = int(nz["day"].nunique()) if n_cases else 0
    counts = {"non-overlapping cases with a nonzero forecast": n_cases, "distinct days": n_days,
              "grid cases in regression": int(len(data))}

    slope = None
    tval = None
    if len(data) >= 3 and np.var(data["f"].values) > 0:
        x = data["f"].values.astype(float)
        y = data["y"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        b = float(np.sum(xc * (y - y.mean())) / sxx)
        a = y.mean() - b * x.mean()
        e = y - a - b * x
        sc = pd.Series(xc * e).groupby(data["day"].values).sum().values
        G = len(sc)
        if G > 1:
            var_b = (G / (G - 1.0)) * float(np.sum(sc ** 2)) / sxx ** 2
            se = np.sqrt(var_b)
            slope = b
            tval = float(b / se) if se > 0 else None
        else:
            slope = b

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "day-clustered OLS t", "value": tval} if tval is not None else None),
            "threshold": threshold}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Fewer than {MIN_CASES} non-overlapping cases with a nonzero forecast ({n_cases})."
    elif n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than {MIN_DAYS} distinct days ({n_days})."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "The slope is positive with t >= 2: excess 7-day returns grow with the funding-above-average forecast."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: the higher funding sits above its average, the worse the coin does."
    else:
        status = "inconclusive"
        decided = "The slope has |t| < 2, which is neither a confirm nor a reject."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
