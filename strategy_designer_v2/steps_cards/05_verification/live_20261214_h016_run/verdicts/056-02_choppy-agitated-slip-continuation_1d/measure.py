import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    COMP = "fall20"
    flat_col = "debug_info.components.%s.last_history_value" % COMP

    def _ts(s):
        if pd.api.types.is_numeric_dtype(s):
            m = np.nanmax(np.abs(s.values.astype(float))) if len(s) else 0
            unit = "ns" if m > 1e17 else ("us" if m > 1e14 else ("ms" if m > 1e11 else "s"))
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def _extract(v):
        if v is None:
            return np.nan
        if isinstance(v, float) and np.isnan(v):
            return np.nan
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return np.nan
        if isinstance(v, dict):
            c = v.get(COMP)
            if isinstance(c, dict):
                x = c.get("last_history_value")
                try:
                    return float(x) if x is not None else np.nan
                except Exception:
                    return np.nan
        return np.nan

    def _raw(df):
        if flat_col in df.columns:
            raw = pd.to_numeric(df[flat_col], errors="coerce").values.astype(float)
        elif "debug_info.components" in df.columns:
            raw = np.array([_extract(v) for v in df["debug_info.components"].values], dtype=float)
        else:
            raw = np.full(len(df), np.nan)
        # fallback where not recorded: the 20-day percent return from the record's closes, inside the window
        c = df["close"].astype(float).values
        rec = np.full(len(df), np.nan)
        if len(c) > H:
            rec[H:] = c[H:] / c[:-H] - 1.0
        return np.where(np.isnan(raw), rec, raw)

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    grid_rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            raw = _raw(df)
            active = (~np.isnan(fc)) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (raw < 0) & (fc < 0)).sum())

            close = df["close"].astype(float).values
            ts = _ts(df["timestamp"])
            rt = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else np.array([""] * len(df))
            ra = df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns else np.array([""] * len(df))
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    break
                fwd = close[i + H] / close[i] - 1.0
                if not np.isfinite(fwd):
                    continue
                grid_rows.append({
                    "coin": coin, "day": ts.iloc[i].normalize(), "fc": fc[i], "fwd": fwd,
                    "regime": (rt[i] == "choppy") and (ra[i] == "agitated"),
                })

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    mm_name = "mean drift-removed 20-day return, signed short, on grid bars with forecast < 0"
    mm_thr = "confirm: mean > 0 with t >= 2 (and rank correlation > 0); reject: mean < 0 with t <= -2"
    sc_name = "Spearman(forecast, drift-removed forward 20-day return) on grid bars in regime with forecast <= 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": mm_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars where the coin's 20-day return is negative, as the plan's situation requires.",
            "reading": "Situation taken as raw fall20 (20-day percent return) below 0 with a negative forecast; the regime is not part of this check.",
        }

    g = pd.DataFrame(grid_rows, columns=["coin", "day", "fc", "fwd", "regime"])
    drift = g.groupby("coin")["fwd"].mean() if len(g) else pd.Series(dtype=float)
    if len(g):
        g["drift"] = g["coin"].map(drift)
        g["dr"] = g["fwd"] - g["drift"]
        g["short_val"] = g["drift"] - g["fwd"]

    cases = g[(g["fc"] < 0)].dropna(subset=["short_val"]) if len(g) else g
    n = int(len(cases))
    n_days = int(cases["day"].nunique()) if n else 0

    mean_v = float(cases["short_val"].mean()) if n else None
    t_v = None
    if n >= 2 and n_days >= 2:
        dev = cases["short_val"] - mean_v
        s = dev.groupby(cases["day"]).sum().values
        var = (n_days / (n_days - 1.0)) * float(np.sum(s ** 2)) / (n ** 2)
        if var > 0:
            t_v = float(mean_v / np.sqrt(var))

    sup = g[(g["regime"]) & (g["fc"] <= 0)].dropna(subset=["fc", "dr"]) if len(g) else g
    rho = None
    if len(sup) >= 3 and sup["fc"].nunique() > 1 and sup["dr"].nunique() > 1:
        r = stats.spearmanr(sup["fc"].values, sup["dr"].values).correlation
        rho = float(r) if np.isfinite(r) else None
    sup_pass = (rho is not None and rho > 0)

    counts = {"cases": n, "distinct days": n_days, "grid bars in regime with forecast <= 0": int(len(sup))}

    if n < 30 or n_days < 20:
        status = "not observable"
        decided = "Fewer than 30 cases or fewer than 20 distinct days (%d cases, %d days): the plan's minimum counts are not reached." % (n, n_days)
    elif t_v is None:
        status = "inconclusive"
        decided = "The t of the main measure could not be computed (zero spread), so neither the confirm nor the reject rule is met."
    elif mean_v > 0 and t_v >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean above 0 with t >= 2 and rank correlation above 0: the plan's confirm rule."
    elif mean_v < 0 and t_v <= -2:
        status = "rejected"
        decided = "Mean below 0 with t <= -2: fallen coins in the regime did better than their usual drift (the plan's reject rule)."
    elif mean_v > 0 and t_v >= 2:
        status = "inconclusive"
        decided = "A confirming t with a rank correlation at or below 0 (or not computable) is inconclusive by the plan."
    else:
        status = "inconclusive"
        decided = "t between -2 and 2: inconclusive by the plan."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": mm_name,
            "value": mean_v,
            "statistic": None if t_v is None else {"name": "t of the mean, cases of one day summed", "value": t_v},
            "threshold": mm_thr,
        },
        "supporting_check": {"name": sc_name, "value": rho, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": "The coin's mean 20-day return is the mean of its non-overlapping grid returns (positions 0, 20, 40... of each window) over all its windows; 'in the regime' is read as regime_trend == 'choppy' and regime_agitation == 'agitated'; the day-clustered t uses a D/(D-1) correction so it equals the ordinary t with one case per day; the minimum of 30 cases and 20 days is applied to the main measure's cases.",
    }
