import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    FC = "forecast"
    RAW_R = "debug_info.components.rise10.last_history_value"
    RAW_A = "debug_info.components.fall_age.last_history_value"
    RAW_O = "debug_info.components.offset.last_history_value"
    PP_R = "debug_info.components.rise10.post_pipeline_value"
    PP_A = "debug_info.components.fall_age.post_pipeline_value"
    PP_O = "debug_info.components.offset.post_pipeline_value"
    ALLOC = "postRebalance_current_allocation"

    def col(df, c):
        if c in df.columns:
            return pd.to_numeric(df[c], errors="coerce").to_numpy(dtype=float)
        return np.full(len(df), np.nan)

    # ---------------- 1. Situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            f = col(df, FC)
            raw_r = col(df, RAW_R)
            raw_a = col(df, RAW_A)
            raw_o = col(df, RAW_O)
            pr = col(df, PP_R)
            pa = col(df, PP_A)
            po = col(df, PP_O)
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            # situation: a falling state (close below its 200-day mean: age < 0),
            # with the 10-day rise measured, and the constant offset positive
            in_sit = (np.isfinite(raw_r) & np.isfinite(raw_a) & (raw_a < 0)
                      & np.isfinite(raw_o) & (raw_o > 0))
            # expected side: sign of (2 x rise + age + offset) / 4 on the
            # forecast scale (signed forecast: larger rise / younger decline -> long)
            combo = (2.0 * pr + pa + po) / 4.0
            ok = in_sit & np.isfinite(combo) & (np.sign(combo) == np.sign(f))
            n_agree += int((active & ok).sum())

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "OLS slope t of drift-removed 10-bar forward return on forecast"
    threshold = "confirm: t >= 2 with supporting check passing; reject: t <= -2; at least 100 grid cases"
    sup_name = "regime-day book Sharpe before costs minus holding Sharpe on same coin-days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are falling-state bars (close below its "
                           "200-day mean) whose forecast sign matches the signed combination "
                           "(2 x rise + age + offset) / 4 the Fidelity describes."),
            "reading": ("Situation taken as fall_age raw value below 0 with components recorded; side taken "
                        "as the sign of the weighted mean of the components' post-pipeline values."),
        }

    # ---------------- 2. Criterion ----------------
    # coin's mean 10-bar return over all windows (non-overlapping grid of all bars)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = col(df, "close")
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ys = [], []
    book_rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = col(df, "close")
            f = col(df, FC)
            a = col(df, ALLOC)
            rt = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns \
                else np.array([""] * len(df))
            falling = rt == "falling"
            # grid cases
            for i in range(0, len(c) - H, H):
                if not falling[i]:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0 and np.isfinite(f[i])):
                    continue
                if not np.isfinite(coin_mean[coin]):
                    continue
                ys.append(c[i + H] / c[i] - 1.0 - coin_mean[coin])
                xs.append(f[i])
            # book on regime days (before costs)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(len(c) - 1):
                if not falling[i]:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + 1]) and c[i] > 0):
                    continue
                r = c[i + 1] / c[i] - 1.0
                pos = a[i] if np.isfinite(a[i]) else 0.0
                book_rows.append((ts.iloc[i].floor("D"), pos * r, r))

    n_cases = len(xs)
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    slope, t_val = None, None
    if n_cases >= 3 and np.std(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        t_val = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    # supporting check
    sup_val, sup_pass = None, None
    if book_rows:
        bdf = pd.DataFrame(book_rows, columns=["day", "book", "hold"])
        daily = bdf.groupby("day")[["book", "hold"]].mean().sort_index()
        if len(daily) >= 2:
            sb = daily["book"].std(ddof=1)
            sh = daily["hold"].std(ddof=1)
            shb = daily["book"].mean() / sb * np.sqrt(365) if sb > 0 else np.nan
            shh = daily["hold"].mean() / sh * np.sqrt(365) if sh > 0 else np.nan
            if np.isfinite(shb) and np.isfinite(shh):
                sup_val = float(shb - shh)
                sup_pass = bool(shb > shh)
            elif np.isfinite(shb) or np.isfinite(shh):
                sup_pass = False

    counts = {"grid cases": int(n_cases)}
    reading = ("Cases are all falling-regime bars (regime_trend) at positions 0, 10, 20, ... of each window "
               "with a 10-bar forward return in the window, forecast 0 included; the slope t is the pooled OLS "
               "slope over its standard error with an intercept; the coin mean is over the non-overlapping "
               "10-bar grid of all its windows; the book's daily return before costs is the held allocation "
               "times the next close-to-close return on falling days, averaged over coins per day; the plan's "
               "minimum of 100 grid cases maps to 'not observable'.")

    def out(status, decided):
        return {
            "status": status,
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name,
                             "value": slope,
                             "statistic": ({"name": "OLS slope t", "value": t_val}
                                           if t_val is not None else None),
                             "threshold": threshold},
            "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
            "counts": counts,
            "decided_by": decided,
            "reading": reading,
        }

    if n_cases < 100:
        return out("not observable", f"Only {n_cases} grid cases, below the plan's minimum of 100.")
    if t_val is None:
        return out("inconclusive", "The slope t could not be computed (no spread in the forecast).")
    if t_val >= 2:
        if sup_pass:
            return out("confirmed", "The slope t is 2 or more and the book's regime-day Sharpe beats holding.")
        return out("inconclusive", "The slope t is 2 or more but the supporting check fails.")
    if t_val <= -2:
        return out("rejected", "The slope t is -2 or less: the returns are given back.")
    return out("inconclusive", "The slope t lies between -2 and 2.")
