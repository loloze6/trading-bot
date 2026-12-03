import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "close_loc"

    def _parse_components(val):
        if isinstance(val, dict):
            return val
        if isinstance(val, str):
            try:
                d = json.loads(val)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def _raw_close_loc(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        raw = pd.Series(np.nan, index=df.index, dtype=float)
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse_components(v)
                x = np.nan
                if d is not None:
                    c = d.get(COMP)
                    if isinstance(c, dict) and c.get("last_history_value") is not None:
                        try:
                            x = float(c.get("last_history_value"))
                        except Exception:
                            x = np.nan
                vals.append(x)
            raw = pd.Series(vals, index=df.index, dtype=float)
        # Where the component is not recorded, recompute it from prices:
        # position of the close in the bar's own high-low range, -1 at low, +1 at high.
        h = pd.to_numeric(df["high"], errors="coerce")
        l = pd.to_numeric(df["low"], errors="coerce")
        c = pd.to_numeric(df["close"], errors="coerce")
        rng = (h - l)
        price_pos = pd.Series(np.where(rng > 0, 2.0 * (c - l) / rng.where(rng > 0) - 1.0, 0.0), index=df.index)
        raw = raw.where(raw.notna(), price_pos)
        return raw

    # ---------- collect rows ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            nxt = close.shift(-1) / close - 1.0  # inside this window only
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_close_loc(df)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            rows.append(pd.DataFrame({
                "coin": coin,
                "window": w,
                "day": ts.dt.floor("D"),
                "forecast": fc.values,
                "raw": raw.values,
                "ret1": nxt.values,
                "trend": df["regime_trend"].astype(str).values if "regime_trend" in df.columns else "unknown",
                "agit": df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns else "unknown",
            }))
    if not rows:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": True},
            "main_measure": {"name": "t of mean daily summed timing gain (forecast/10 x next-day excess return)",
                             "value": None, "statistic": None, "threshold": "t >= 2 confirm, t <= -2 reject"},
            "supporting_check": None,
            "counts": {"distinct in-regime days with a nonzero forecast": 0},
            "decided_by": "No bars in the record, so fewer than 100 distinct in-regime days with a nonzero forecast.",
            "reading": "none",
        }
    allb = pd.concat(rows, ignore_index=True)

    # ---------- situation check ----------
    # Situation: close within the day's range; side: long when close in lower half (raw < 0),
    # short when in upper half (raw > 0): expected forecast sign = -sign(raw).
    active = allb[allb["forecast"].notna() & (allb["forecast"] != 0)]
    n_active = len(active)
    if n_active > 0:
        exp_sign = -np.sign(active["raw"].values)
        ok = (exp_sign != 0) & (np.sign(active["forecast"].values) == exp_sign) & np.isfinite(active["raw"].values)
        agreement = float(ok.mean())
    else:
        agreement = None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "t of the mean over calendar days of the summed timing gain forecast/10 x (next-day return - coin mean daily return)"
    main_thr = "confirm if t >= 2 (with supporting check passed); reject if t <= -2; else inconclusive"
    reading = ("Timing-gain days are the calendar days holding at least one falling-agitated bar with a recorded forecast "
               "and a next-day return (zero forecasts add 0); the coin's mean daily return is the mean of all its 1-bar "
               "returns inside windows across all windows; thirds of the forecast are equal-size rank thirds of the "
               "in-regime bars sorted by forecast (stable order); the minimum count is the distinct UTC days with an "
               "in-regime bar whose forecast is nonzero; the situation check expects the forecast sign opposite to the "
               "sign of close_loc's raw range position (recomputed from prices where not recorded).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of the active bars have a forecast whose sign is opposite to the close's position "
                           "in its day's range (long in the lower half, short in the upper half), below 90%%."
                           % (100.0 * agreement)),
            "reading": reading,
        }

    # ---------- coin mean daily return over all windows ----------
    coin_mean = allb.dropna(subset=["ret1"]).groupby("coin")["ret1"].mean()
    allb["excess"] = allb["ret1"] - allb["coin"].map(coin_mean)

    inreg = allb[(allb["trend"] == "falling") & (allb["agit"] == "agitated") & allb["forecast"].notna()]

    # ---------- minimum count ----------
    n_days_nonzero = int(inreg.loc[inreg["forecast"] != 0, "day"].dropna().nunique())

    # ---------- main measure ----------
    m = inreg.dropna(subset=["excess", "day"]).copy()
    m["gain"] = m["forecast"] / 10.0 * m["excess"]
    daily = m.groupby("day")["gain"].sum()
    n_days = int(len(daily))
    if n_days >= 2 and daily.std(ddof=1) > 0:
        main_mean = float(daily.mean())
        main_t = float(main_mean / (daily.std(ddof=1) / np.sqrt(n_days)))
    else:
        main_mean = float(daily.mean()) if n_days > 0 else None
        main_t = None

    # ---------- supporting check ----------
    s = m.sort_values("forecast", kind="mergesort")
    sup_diff, sup_t, sup_pass = None, None, None
    n_top = n_bot = 0
    if len(s) >= 3:
        parts = np.array_split(np.arange(len(s)), 3)
        bot = s["excess"].values[parts[0]]
        top = s["excess"].values[parts[2]]
        n_top, n_bot = int(len(top)), int(len(bot))
        if n_top >= 2 and n_bot >= 2:
            sup_diff = float(np.mean(top) - np.mean(bot))
            tt = stats.ttest_ind(top, bot, equal_var=False)
            sup_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sup_pass = bool(sup_diff > 0 and sup_t is not None and sup_t >= 1.0)
        else:
            sup_pass = False
    else:
        sup_pass = False

    counts = {
        "distinct in-regime days with a nonzero forecast": n_days_nonzero,
        "days in the main measure": n_days,
        "in-regime bars in the main measure": int(len(m)),
        "top third bars": n_top,
        "bottom third bars": n_bot,
    }

    # ---------- decision ----------
    if n_days_nonzero < 100:
        status = "not observable"
        decided = "Fewer than 100 distinct in-regime days with a nonzero forecast (%d), too few to judge either way." % n_days_nonzero
    elif main_t is None:
        status = "inconclusive"
        decided = "The main measure's t could not be computed, so it meets neither the confirm nor the reject rule."
    elif main_t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The main measure's t is 2 or more and the supporting check passes (top third beats bottom third with Welch t >= 1)."
        else:
            status = "inconclusive"
            decided = "The main measure's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    elif main_t <= -2:
        status = "rejected"
        decided = "The main measure's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": main_mean,
            "statistic": ({"name": "t of the mean over days", "value": main_t} if main_t is not None else None),
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "top-third minus bottom-third mean next-day excess return (Welch t >= 1, positive)",
            "value": sup_diff,
            "passed": sup_pass,
            "welch_t": sup_t,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
