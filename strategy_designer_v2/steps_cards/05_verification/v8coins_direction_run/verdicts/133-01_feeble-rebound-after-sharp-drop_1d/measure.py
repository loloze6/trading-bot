import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_DAYS = 30
    FALL_COL = "debug_info.components.fall_depth.last_history_value"
    SHARE_COL = "debug_info.components.rebound_share.last_history_value"

    def fall_from_prices(close):
        # VolatilityScaledReturnComponent(period=1, vol_period=20, lag=2):
        # the 1-day return of bar t-2 over the std of the 20 one-day returns ending at t-2
        r = close.pct_change()
        vol = r.rolling(20, min_periods=20).std()
        return (r / vol).shift(2)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            fc = df["forecast"].astype(float).fillna(0.0)
            recomputed = fall_from_prices(close)
            if FALL_COL in df.columns:
                fall = df[FALL_COL].astype(float)
                fall = fall.where(fall.notna(), recomputed)
            else:
                fall = recomputed
            active = fc != 0
            n_active += int(active.sum())
            agree = active & (fall <= -2.0) & (fc < 0)
            n_agree += int(agree.sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {
                "name": "forecast-weighted mean short-signed excess 5-bar return",
                "value": None, "statistic": None,
                "threshold": "confirm: > 0 with t >= 2; reject: < 0 with t <= -2",
            },
            "supporting_check": None,
            "counts": {"cases (case days)": 0, "cases": 0},
            "decided_by": "No bar has a non-zero forecast, so there are no cases; fewer than 30 case days.",
            "reading": "none",
        }

    agreement = n_agree / n_active
    passed_sit = agreement >= 0.9
    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {},
            "decided_by": (
                "Fewer than 90 % of the active bars are short bars whose bar two days earlier fell by "
                "at least 2 usual moves (fall <= -2), as the Fidelity's situation and short side require."
            ),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    # coin's normal drift: mean 5-bar return on the non-overlapping grid of all its windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = df["forecast"].astype(float).fillna(0.0).values
            c = df["close"].astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            share_raw = (df[SHARE_COL].astype(float).values if SHARE_COL in df.columns
                         else np.full(len(df), np.nan))
            ref = 0.0
            prev_short = False
            taken_cells = set()
            for i in range(len(df)):
                f = fc[i]
                if f >= 0:
                    ref = 0.0
                    prev_short = False
                    continue
                mag = -f
                if not prev_short:
                    ref = 0.0
                prev_short = True
                if mag - ref >= BAND:
                    ref = mag
                    cell = i // H
                    if cell in taken_cells:
                        continue
                    taken_cells.add(cell)
                    if i + H >= len(df):
                        continue
                    if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0):
                        continue
                    if not np.isfinite(drift.get(coin, np.nan)):
                        continue
                    r = c[i + H] / c[i] - 1.0
                    x = -(r - drift[coin])
                    sr = share_raw[i]
                    rows.append({
                        "day": ts.iloc[i].floor("D"),
                        "x": x,
                        "w": mag,
                        "share": (sr / 20.0 + 1.0) / 2.0 if np.isfinite(sr) else np.nan,
                    })
                else:
                    ref = min(ref, mag)

    cases = pd.DataFrame(rows, columns=["day", "x", "w", "share"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    main = {
        "name": "forecast-weighted mean short-signed excess 5-bar return",
        "value": None,
        "statistic": None,
        "threshold": "confirm: > 0 with t >= 2 (and the check passes); reject: < 0 with t <= -2",
    }
    m = np.nan
    t = np.nan
    if n_cases > 0 and cases["w"].sum() > 0:
        W = cases["w"].sum()
        m = float((cases["w"] * cases["x"]).sum() / W)
        main["value"] = m
        if n_days > 1:
            d = cases["w"] * (cases["x"] - m)
            D = d.groupby(cases["day"]).sum().values
            var = (D ** 2).sum() * n_days / (n_days - 1) / W ** 2
            se = np.sqrt(var)
            t = float(m / se) if se > 0 else np.nan
            main["statistic"] = {"name": "t of the weighted mean, same-day cases clustered",
                                 "value": t if np.isfinite(t) else None}

    sup = {"name": "slope of short-signed excess return on recovered share (t <= -1.5)",
           "value": None, "passed": None}
    reg = cases.dropna(subset=["x", "share"])
    if len(reg) >= 3 and reg["share"].nunique() > 1:
        lr = stats.linregress(reg["share"].values, reg["x"].values)
        slope = float(lr.slope)
        st = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else np.nan
        sup["value"] = slope
        sup["slope_t"] = st if np.isfinite(st) else None
        sup["passed"] = bool(slope < 0 and np.isfinite(st) and st <= -1.5)
    else:
        sup["passed"] = False

    counts = {"cases (case days)": n_days, "cases": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than 30 cases (case days) across all coins and windows: {n_days}."
    elif np.isfinite(m) and np.isfinite(t) and m > 0 and t >= 2:
        if sup["passed"]:
            status = "confirmed"
            decided = "The forecast-weighted mean short-signed excess return is above 0 with t >= 2 and the supporting slope is negative with t <= -1.5."
        else:
            status = "inconclusive"
            decided = "Main t >= 2 but the supporting check (negative slope with t <= -1.5) fails."
    elif np.isfinite(m) and np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean short-signed excess return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2 (or cannot be computed)."

    reading = (
        "A case is a short bet (forecast falling at least 2 points below its least-short level since the last bet, "
        "from 0 after a flat or side change), taken once per 5-bar grid cell of each window, weighted by |forecast|; "
        "drift is the coin's mean non-overlapping 5-bar return over all its windows; the main t sums weighted "
        "deviations per UTC day; the supporting slope's t is the ordinary OLS t; the 30-case minimum counts distinct case days."
    )

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": bool(passed_sit)},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
