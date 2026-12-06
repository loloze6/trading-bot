import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "fall_in_ranges"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _parse_comp(cell):
        # returns the recorded raw value of the component, or nan
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(cell, str):
            s = cell.strip()
            if not s:
                return np.nan
            try:
                d = json.loads(s)
            except Exception:
                try:
                    d = ast.literal_eval(s)
                except Exception:
                    return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, dict):
            v = c.get("last_history_value")
            try:
                return float(v) if v is not None else np.nan
            except Exception:
                return np.nan
        return np.nan

    def _raw_values(df):
        n = len(df)
        raw = pd.Series(np.nan, index=df.index, dtype=float)
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce").astype(float)
        if "debug_info.components" in df.columns:
            parsed = df["debug_info.components"].apply(_parse_comp).astype(float)
            raw = raw.where(raw.notna(), parsed)
        # recompute from prices where not recorded (inside the window only)
        close = df["close"].astype(float)
        rng = (df["high"].astype(float) - df["low"].astype(float))
        base = rng.rolling(30, min_periods=30).mean()
        fall = (close.shift(1) - close).clip(lower=0)
        recomputed = fall / base.replace(0, np.nan)
        raw = raw.where(raw.notna(), recomputed)
        return raw

    # ---------- collect per-bar data ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            nxt = close.shift(-1) / close - 1.0  # next row inside the window only
            raw = _raw_values(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            part = pd.DataFrame({
                "coin": coin,
                "window": w,
                "day": ts.dt.floor("D"),
                "forecast": fc.values,
                "raw": raw.values,
                "ret1": nxt.values,
                "trend": df["regime_trend"].astype(str).values,
                "agit": df["regime_agitation"].astype(str).values,
            })
            rows.append(part)

    if not rows:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean excess next-day return on forecast >= 10 bars in the regime",
                             "value": None, "statistic": None,
                             "threshold": "mean > 0 with t >= 2 (confirm) or mean < 0 with t <= -2 (reject), over at least 30 days"},
            "supporting_check": None,
            "counts": {"days with a forecast >= 10 case": 0},
            "decided_by": "The record holds no bars, so fewer than 30 days with a forecast >= 10 case.",
            "reading": "none",
        }
    allb = pd.concat(rows, ignore_index=True)

    # ---------- situation check ----------
    active = allb[allb["forecast"].notna() & (allb["forecast"] != 0)]
    n_active = int(len(active))
    if n_active > 0:
        ok = (active["raw"] > 0) & (active["forecast"] > 0)
        agreement = float(ok.mean())
    else:
        agreement = None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("The situation is a down day (the recorded raw fall-in-ranges value > 0, recomputed from prices only where "
               "not recorded) on the long side; the coin's mean daily return is the mean of every bar's next-row return over all "
               "its windows; 'in the regime' is regime_trend == 'falling' and regime_agitation == 'agitated'; the day-clustered t "
               "sums the cases' deviations per UTC day with a G/(G-1) correction; a missing small-fall group makes the supporting "
               "check fail.")

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean excess next-day return on forecast >= 10 bars in the regime",
                             "value": None, "statistic": None,
                             "threshold": "mean > 0 with t >= 2 (confirm) or mean < 0 with t <= -2 (reject), over at least 30 days"},
            "supporting_check": None,
            "counts": {"days with a forecast >= 10 case": 0},
            "decided_by": "The forecast is never active, so there are fewer than 30 days with a forecast >= 10 case.",
            "reading": reading,
        }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Only %.1f%% of the active bars are down days with a long forecast, below the 90%% the plan's "
                           "situation (a down day, bought) requires." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- criterion ----------
    # coin mean daily return over all its windows (non-overlapping 1-bar grid = every bar)
    coin_mean = allb.dropna(subset=["ret1"]).groupby("coin")["ret1"].mean()
    allb["excess"] = allb["ret1"] - allb["coin"].map(coin_mean)

    in_reg = (allb["trend"] == "falling") & (allb["agit"] == "agitated")
    valid = allb["excess"].notna() & allb["forecast"].notna()
    large = allb[in_reg & valid & (allb["forecast"] >= 10)]
    small = allb[in_reg & valid & (allb["forecast"] > 0) & (allb["forecast"] < 2)]

    n_large = int(len(large))
    n_small = int(len(small))
    days_large = int(large["day"].nunique()) if n_large else 0

    mean_large = float(large["excess"].mean()) if n_large else None
    t_large = None
    if n_large >= 2:
        dev = large["excess"] - mean_large
        S = dev.groupby(large["day"]).sum().values
        G = len(S)
        if G >= 2:
            var_mean = (G / (G - 1.0)) * float(np.sum(S ** 2)) / (n_large ** 2)
            if var_mean > 0:
                t_large = float(mean_large / np.sqrt(var_mean))

    mean_small = float(small["excess"].mean()) if n_small else None
    diff = (mean_large - mean_small) if (mean_large is not None and mean_small is not None) else None
    sup_passed = bool(diff is not None and diff > 0)

    counts = {
        "days with a forecast >= 10 case": days_large,
        "forecast >= 10 cases": n_large,
        "0 < forecast < 2 cases": n_small,
    }

    if days_large < 30:
        status = "not observable"
        decided_by = ("Only %d days carry a forecast >= 10 case in the regime, fewer than the plan's minimum of 30 days."
                      % days_large)
    elif t_large is None:
        status = "inconclusive"
        decided_by = "The main measure's t cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_large > 0 and t_large >= 2:
        if sup_passed:
            status = "confirmed"
            decided_by = ("The main mean is above 0 with t >= 2 over at least 30 days, and the large-minus-small "
                          "difference is above 0 (the confirm rule).")
        else:
            status = "inconclusive"
            decided_by = ("The main mean is above 0 with t >= 2, but the large-minus-small difference is not above 0 "
                          "(the inconclusive rule).")
    elif mean_large < 0 and t_large <= -2:
        status = "rejected"
        decided_by = "The main mean is below 0 with t <= -2 over at least 30 days (the reject rule)."
    else:
        status = "inconclusive"
        decided_by = "The main measure's t lies between -2 and 2 (the inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": "mean excess next-day return on forecast >= 10 bars in the falling agitated regime",
            "value": mean_large,
            "statistic": ({"name": "t of the mean, cases of one day taken together", "value": t_large}
                          if t_large is not None else None),
            "threshold": "mean > 0 with t >= 2 to confirm, mean < 0 with t <= -2 to reject, over at least 30 days",
        },
        "supporting_check": {
            "name": "mean excess next-day return, forecast >= 10 minus 0 < forecast < 2, in the regime",
            "value": diff,
            "passed": sup_passed,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
