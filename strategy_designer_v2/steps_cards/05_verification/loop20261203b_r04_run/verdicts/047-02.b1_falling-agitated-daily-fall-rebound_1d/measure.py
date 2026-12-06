import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "day_fall"

    def _raw_component(df):
        # Recorded raw value of the component, flattened or nested in debug_info.components.
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                x = np.nan
                try:
                    d = v
                    if isinstance(d, str):
                        d = json.loads(d)
                    if isinstance(d, dict) and COMP in d:
                        c = d[COMP]
                        if isinstance(c, str):
                            c = json.loads(c)
                        if isinstance(c, dict) and c.get("last_history_value") is not None:
                            x = float(c["last_history_value"])
                except Exception:
                    x = np.nan
                vals.append(x)
            out = pd.Series(vals, index=df.index, dtype=float)
        return out

    frames = []
    coin_means = {}
    for coin, wins in bars.items():
        all_daily = []
        coin_frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["ts"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("ts").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            d["fc"] = pd.to_numeric(d["forecast"], errors="coerce")
            d["next_ret"] = close.shift(-1) / close - 1.0          # inside the window only
            prev_ret = close / close.shift(1) - 1.0
            raw = _raw_component(d)
            d["raw"] = raw.where(raw.notna(), prev_ret)          # recompute from prices where not recorded
            d["coin"] = coin
            d["window"] = w
            d["day"] = d["ts"].dt.floor("D")
            all_daily.append(d["next_ret"].dropna())
            coin_frames.append(d)
        if not coin_frames:
            continue
        allr = pd.concat(all_daily) if all_daily else pd.Series(dtype=float)
        coin_means[coin] = float(allr.mean()) if len(allr) else np.nan
        for d in coin_frames:
            d["coin_mean"] = coin_means[coin]
            frames.append(d)

    if not frames:
        return {"status": "not observable",
                "situation_check": {"agreement": None, "passed": False},
                "main_measure": None, "supporting_check": None,
                "counts": {"positive-forecast bars": 0, "distinct days": 0},
                "decided_by": "No bars in the record.", "reading": "none"}

    allb = pd.concat(frames, ignore_index=True)

    # ---- Situation check: a one-day fall (raw 1-day return < 0), long side (forecast > 0)
    active = allb[allb["fc"].notna() & (allb["fc"] != 0)]
    n_active = len(active)
    if n_active > 0:
        ok = (active["raw"] < 0) & (active["fc"] > 0)
        agreement = float(ok.sum()) / n_active
    else:
        agreement = None
    passed = agreement is not None and agreement >= 0.9

    reading = ("The situation is a raw one-day return below 0 with a positive forecast (regime left to its own check); "
               "the main measure uses bars with regime_trend 'falling' and regime_agitation 'agitated', forecast > 0 and a "
               "next close in the same window, the coin's mean being its mean next-day return over all its windows; thirds "
               "are taken by rank of the pooled positive forecasts (ties broken by coin then time); the plan's minimum "
               "counts, counted on those bars, give 'not observable' when not reached.")

    if not passed:
        return {"status": "mismatch",
                "situation_check": {"agreement": agreement, "passed": False},
                "main_measure": None, "supporting_check": None, "counts": {},
                "decided_by": ("Fewer than 90 % of the active bars are one-day falls with a long forecast "
                               "(agreement %s)." % (None if agreement is None else round(agreement, 4))),
                "reading": reading}

    # ---- Main measure
    sel = allb[(allb["regime_trend"] == "falling") & (allb["regime_agitation"] == "agitated")
               & (allb["fc"] > 0) & allb["next_ret"].notna() & allb["coin_mean"].notna()].copy()
    sel["excess"] = sel["next_ret"] - sel["coin_mean"]
    sel["pnl"] = sel["excess"] * sel["fc"]
    n_bars = int(len(sel))
    daily = sel.groupby("day")["pnl"].sum()
    n_days = int(len(daily))

    main_mean = float(daily.mean()) if n_days > 0 else None
    if n_days > 1 and daily.std(ddof=1) > 0:
        main_t = float(daily.mean() / (daily.std(ddof=1) / np.sqrt(n_days)))
    else:
        main_t = None

    # ---- Supporting check: top third minus bottom third of positive forecasts
    diff, welch_t = None, None
    if n_bars >= 3:
        srt = sel.sort_values(["fc", "coin", "ts"], kind="mergesort").reset_index(drop=True)
        k = n_bars // 3
        bottom = srt.iloc[:k]["excess"]
        top = srt.iloc[n_bars - k:]["excess"]
        if k >= 1:
            diff = float(top.mean() - bottom.mean())
            if k >= 2:
                tt = stats.ttest_ind(top.values, bottom.values, equal_var=False)
                welch_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
    sup_pass = None if diff is None else bool(diff > 0)

    counts = {"positive-forecast bars": n_bars, "distinct days": n_days}
    main = {"name": "t of the mean daily sum of forecast x next-day excess return",
            "value": main_mean,
            "statistic": None if main_t is None else {"name": "t of the mean (per day)", "value": main_t},
            "threshold": "confirm if t >= 2 (with top-minus-bottom > 0); reject if t <= -2"}
    sup = {"name": "top-third minus bottom-third mean next-day excess return (Welch t %s)"
                   % (None if welch_t is None else round(welch_t, 3)),
           "value": diff, "passed": sup_pass}

    if n_bars < 100 or n_days < 60:
        status = "not observable"
        decided = ("The minimum of 100 positive-forecast bars on 60 distinct days is not reached "
                   "(%d bars, %d days)." % (n_bars, n_days))
    elif main_t is None:
        status = "inconclusive"
        decided = "The main t could not be computed, so neither the confirm nor the reject rule is met."
    elif main_t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main t is at least 2 and the top-minus-bottom-third difference is above 0."
    elif main_t <= -2:
        status = "rejected"
        decided = "The main t is -2 or less."
    elif main_t >= 2:
        status = "inconclusive"
        decided = "The main t is at least 2 but the top-minus-bottom-third difference is at or below 0."
    else:
        status = "inconclusive"
        decided = "The main t is between -2 and 2."

    return {"status": status,
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main,
            "supporting_check": sup,
            "counts": counts,
            "decided_by": decided,
            "reading": reading}
