import json
import numpy as np
import pandas as pd


def _extract_raw(df, comp_id="gap7"):
    """Raw value of the component (last_history_value), NaN where not recorded."""
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    for i, v in enumerate(df["debug_info.components"].to_numpy()):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(comp_id)
            if isinstance(c, dict):
                val = c.get("last_history_value")
                try:
                    out[i] = float(val)
                except (TypeError, ValueError):
                    pass
    return out


def _other_close_cols(df):
    cols = [c for c in df.columns if c.startswith("other_close_")]
    return sorted(cols, key=lambda c: int(c.split("_")[-1]))


def measure(bars):
    H = 7
    MIN_DAYS = 30

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _extract_raw(df)
            # fallback: recompute the 7-day log gap vs the other coins from prices
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            with np.errstate(divide="ignore", invalid="ignore"):
                own = np.log(close / pd.Series(close).shift(H).to_numpy())
                ocols = _other_close_cols(df)
                if ocols:
                    oth = np.column_stack([
                        np.log(pd.to_numeric(df[c], errors="coerce").to_numpy(dtype=float)
                               / pd.to_numeric(df[c], errors="coerce").shift(H).to_numpy(dtype=float))
                        for c in ocols])
                    oth[~np.isfinite(oth)] = np.nan
                    cnt = np.sum(~np.isnan(oth), axis=1)
                    om = np.where(cnt > 0, np.nansum(oth, axis=1) / np.maximum(cnt, 1), np.nan)
                else:
                    om = np.full(len(df), np.nan)
                recomputed = own - om
            gap = np.where(np.isfinite(raw), raw, recomputed)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            ok = active & np.isfinite(gap) & (gap != 0) & (np.sign(fc) == -np.sign(gap))
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    situation = {"agreement": agreement, "passed": passed}

    main_name = "mean per-grid-day sum of forecast x (coin next 7d log return - mean other coins' next 7d log return)"
    threshold = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 30 grid days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid days": None},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast have a non-zero 7-day gap against the "
                           "other coins with the forecast on the opposite side of the gap (short the leader, long the laggard)."
                           if n_active > 0 else "No bar has a non-zero forecast, so the situation is never traded."),
            "reading": "The gap is the recorded gap7 raw value, recomputed from closes vs the other coins where not recorded.",
        }

    # ---------- 2. criterion ----------
    per_day = {}
    n_cases = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            df = df.reset_index(drop=True)
            n = len(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            trend = df["regime_trend"].astype(str).to_numpy()
            ocols = _other_close_cols(df)
            oc = [pd.to_numeric(df[c], errors="coerce").to_numpy(dtype=float) for c in ocols]
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for t in range(0, n - H, H):
                if trend[t] != "choppy":
                    continue
                f = fc[t]
                if not np.isfinite(f) or f == 0:
                    continue
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0 and c1 > 0):
                    continue
                own = np.log(c1 / c0)
                orets = []
                for arr in oc:
                    a0, a1 = arr[t], arr[t + H]
                    if np.isfinite(a0) and np.isfinite(a1) and a0 > 0 and a1 > 0:
                        orets.append(np.log(a1 / a0))
                if not orets:
                    continue
                val = f * (own - float(np.mean(orets)))
                key = ts.iloc[t].isoformat()
                per_day[key] = per_day.get(key, 0.0) + val
                n_cases += 1

    vals = np.array(list(per_day.values()), dtype=float)
    n_days = int(len(vals))
    mean = float(vals.mean()) if n_days > 0 else None
    tstat = None
    if n_days >= 2:
        sd = float(vals.std(ddof=1))
        if sd > 0:
            tstat = float(mean / (sd / np.sqrt(n_days)))

    counts = {"grid days": n_days, "cases": int(n_cases)}
    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} grid days with cases, below the plan's minimum of 30."
    elif tstat is not None and mean > 0 and tstat >= 2:
        status = "confirmed"
        decided = "The mean forecast-weighted relative return is positive with t >= 2 over at least 30 grid days."
    elif tstat is not None and mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "The mean forecast-weighted relative return is negative with t <= -2 over at least 30 grid days."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (neither confirm nor reject) with at least 30 grid days."

    return {
        "status": status,
        "situation_check": situation,
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": ({"name": "t of the mean over grid days", "value": tstat}
                                       if tstat is not None else None),
                         "threshold": threshold},
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": ("Grid is positions 0,7,14,... of each window keeping only those with a full 7 bars ahead, "
                    "a grid day is the bar's timestamp, the others' mean uses the other coins with both closes present, "
                    "and choppy means regime_trend == 'choppy' on the grid bar."),
    }
