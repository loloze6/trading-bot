import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    MIN_DAYS = 30
    RAW = "debug_info.components.down_up_skew.last_history_value"

    def to_dt(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            med = np.nanmedian(v.values) if len(v) else 0
            unit = "ms" if med > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def recompute_skew(df):
        # ln(mean volume on down-close days / mean volume on up-close days), last 20 bars, inside the window
        c = df["close"].astype(float)
        v = df["volume"].astype(float)
        d = c.diff()
        down = (d < 0).astype(float)
        up = (d > 0).astype(float)
        valid = d.notna().astype(float)
        dv = (v * down).rolling(20, min_periods=20).sum()
        dn = down.rolling(20, min_periods=20).sum()
        uv = (v * up).rolling(20, min_periods=20).sum()
        un = up.rolling(20, min_periods=20).sum()
        nv = valid.rolling(20, min_periods=20).sum()
        md = dv / dn.replace(0, np.nan)
        mu = uv / un.replace(0, np.nan)
        out = np.log(md / mu)
        out[nv < 20] = np.nan
        return out

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            if raw.isna().any():
                rc = recompute_skew(df)
                raw = raw.fillna(rc)
            active = f.notna() & (f != 0)
            agree = active & (raw > 0) & (f < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "|forecast|-weighted mean 5-bar excess return (return minus coin's normal 5-bar drift) of in-regime short grid cells"
    threshold = "confirm: negative with t <= -2 (and supporting difference < 0); reject: positive with t >= +2"
    supp_name = "mean excess 5-bar return of in-regime short cells minus that of in-regime forecast = 0 cells"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the 20-day "
                           "down/up mean-volume log skew is positive, as the plan's situation requires"
                           if n_active > 0 else
                           "The record has no bar with a non-zero forecast, so the plan's short situation is never traded"),
            "reading": "The situation is read as a raw down/up log skew above 0 with a negative forecast; the regime is left to the regime columns.",
        }

    # ---------- grid cells ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = to_dt(df["timestamp"])
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                day = ts.iloc[i]
                day = day.strftime("%Y-%m-%d") if pd.notna(day) else None
                rows.append({
                    "coin": coin, "ret": r, "f": f[i], "day": day,
                    "inreg": (tr[i] == "falling") and (ag[i] == "calm"),
                })
    cells = pd.DataFrame(rows, columns=["coin", "ret", "f", "day", "inreg"])
    if len(cells):
        drift = cells.groupby("coin")["ret"].mean()
        cells["exc"] = cells["ret"] - cells["coin"].map(drift)
    else:
        cells["exc"] = []

    reg = cells[cells["inreg"] & cells["f"].notna()]
    shorts = reg[(reg["f"] < 0) & reg["day"].notna()].copy()
    flats = reg[reg["f"] == 0]
    n_short = int(len(shorts))
    n_days = int(shorts["day"].nunique()) if n_short else 0

    m = None
    t = None
    if n_short > 0:
        wts = shorts["f"].abs().values
        x = shorts["exc"].values
        sw = wts.sum()
        if sw > 0:
            m = float((wts * x).sum() / sw)
            shorts["dev"] = wts * (x - m)
            per_day = shorts.groupby("day")["dev"].sum().values
            G = len(per_day)
            if G > 1:
                var = (G / (G - 1)) * float((per_day ** 2).sum()) / sw ** 2
                se = np.sqrt(var)
                if se > 0:
                    t = float(m / se)

    supp_val = None
    supp_pass = None
    if n_short > 0 and len(flats) > 0:
        supp_val = float(shorts["exc"].mean() - flats["exc"].mean())
        supp_pass = bool(supp_val < 0)
    elif n_short > 0:
        supp_pass = False

    counts = {
        "short cases on distinct days": n_days,
        "short grid cells": n_short,
        "in-regime forecast = 0 grid cells": int(len(flats)),
    }

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than {MIN_DAYS} short cases on distinct days ({n_days}), the plan's minimum count."
    elif m is None or t is None or not np.isfinite(t):
        status = "inconclusive"
        decided = "The weighted mean excess return or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif m < 0 and t <= -2:
        if supp_pass:
            status = "confirmed"
            decided = "Confirm: the weighted mean excess return is negative with t <= -2 and the supporting difference is below 0."
        else:
            status = "inconclusive"
            decided = "Inconclusive: a confirm-level main measure whose supporting difference is not below 0."
    elif m > 0 and t >= 2:
        status = "rejected"
        decided = "Reject: the weighted mean excess return is positive with t >= +2."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the t of the weighted mean excess return is between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": m,
            "statistic": ({"name": "t of the weighted mean, one day's cases summed together", "value": t}
                          if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": supp_name, "value": supp_val, "passed": supp_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Several choices are fixed here. In-regime means regime_trend 'falling' and regime_agitation 'calm' on the cell's bar. "
                    "The normal drift is the coin's mean 5-bar return over all grid cells of all its windows. "
                    "The supporting means are unweighted. "
                    "The t clusters the weighted deviations by UTC day with a G/(G-1) correction. "
                    "The plan's 'fewer than 30 short cases on distinct days' is applied as the minimum count, giving not observable."),
    }
