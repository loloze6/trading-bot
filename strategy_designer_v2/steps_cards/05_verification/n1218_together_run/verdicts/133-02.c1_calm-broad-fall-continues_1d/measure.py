import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "broad_fall_share"

    def _comp_series(df, cid, field="last_history_value"):
        flat = "debug_info.components.%s.%s" % (cid, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" not in df.columns:
            return out
        vals = []
        for cell in df["debug_info.components"].values:
            v = np.nan
            d = cell
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(cid)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict) and field in c:
                    try:
                        v = float(c[field])
                    except Exception:
                        v = np.nan
            vals.append(v)
        return pd.Series(vals, index=df.index, dtype=float)

    def _breadth_recomputed(df):
        cols = sorted([c for c in df.columns if c.startswith("other_close_")],
                      key=lambda s: int(s.split("_")[-1]))
        if not cols:
            return pd.Series(np.nan, index=df.index, dtype=float)
        oc = df[cols].apply(pd.to_numeric, errors="coerce").reset_index(drop=True)
        prev = oc.shift(3)
        valid = oc.notna() & prev.notna()
        down = (oc < prev) & valid
        n = valid.sum(axis=1)
        share = down.sum(axis=1) / n.replace(0, np.nan)
        share.index = df.index
        return share.astype(float)

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    n_undetermined = 0
    for coin in bars:
        for w in bars[coin]:
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            coin_ret3 = close / close.shift(3) - 1.0
            rec = _comp_series(df, COMP)
            br = rec.copy()
            miss = br.isna()
            if miss.any():
                br[miss] = _breadth_recomputed(df)[miss]
            active = fc.notna() & (fc != 0)
            determined = coin_ret3.notna() & br.notna()
            n_undetermined += int((active & ~determined).sum())
            act_det = active & determined
            n_active += int(act_det.sum())
            sit = (br > 0.5) & (coin_ret3 < 0)
            n_agree += int((act_det & sit & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Situation bars are those where the coin's 3-bar close return (within the window) is below 0 and the share "
               "of other coins closing below their close 3 bars earlier exceeds 0.5 (recorded broad_fall_share raw value "
               "where present, else recomputed from other_close columns over coins with both closes), with active bars "
               "whose situation cannot be computed (first 3 rows of a window) left out of the agreement; cases are "
               "grid bars (positions 0,5,10,... of each window) with forecast < 0 and a close 5 bars later in the same "
               "window, the drift is the coin's mean 5-bar return over the same grid on all its windows, the day-clustered "
               "t sums deviations per UTC day with a G/(G-1) correction, the |forecast| split puts cases above the median "
               "in the larger half and the rest in the smaller half, and the plan's 'fewer than 30 cases or 20 days' rule "
               "is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars undetermined": n_undetermined},
            "decided_by": ("Fewer than 90% of the active bars are bars where the coin fell over 3 bars while more than half "
                           "of the other coins fell, with a short forecast; the config's forecast does not follow the "
                           "plan's situation and side." if n_active > 0 else
                           "No active bar could be checked against the plan's situation."),
            "reading": reading,
        }

    # ---------- criterion ----------
    cases = []  # (coin, day, ret, |forecast|)
    drift = {}
    for coin in bars:
        all_rets = []
        for w in bars[coin]:
            df = bars[coin][w].reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    cases.append((coin, ts.iloc[i].strftime("%Y-%m-%d"), r, abs(float(fc[i]))))
        drift[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    vals = []
    days = []
    absf = []
    for coin, day, r, af in cases:
        d = drift.get(coin, np.nan)
        if not np.isfinite(d):
            continue
        vals.append(-(r - d))
        days.append(day)
        absf.append(af)
    vals = np.array(vals, dtype=float)
    absf = np.array(absf, dtype=float)
    n_cases = int(len(vals))
    n_days = int(len(set(days)))

    mean_val = float(np.mean(vals)) if n_cases > 0 else None
    t_val = None
    if n_cases > 1:
        dev = pd.Series(vals - vals.mean()).groupby(pd.Series(days)).sum().values
        G = len(dev)
        if G > 1:
            se = np.sqrt(np.sum(dev ** 2) * G / (G - 1)) / n_cases
            if se > 0:
                t_val = float(mean_val / se)

    diff = None
    if n_cases > 1:
        med = np.median(absf)
        big = vals[absf > med]
        small = vals[absf <= med]
        if len(big) > 0 and len(small) > 0:
            diff = float(np.mean(big) - np.mean(small))
    sup_pass = None if diff is None else bool(diff > 0)

    main = {
        "name": "mean short-signed 5-bar unusual move (return minus coin drift)",
        "value": mean_val,
        "statistic": None if t_val is None else {"name": "t clustered by day", "value": t_val},
        "threshold": "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2",
    }
    support = {"name": "larger |forecast| half minus smaller half, mean short-signed unusual move",
               "value": diff, "passed": sup_pass}
    counts = {"cases": n_cases, "distinct days": n_days}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = "The plan's minimum of at least 30 cases on at least 20 distinct days is not reached."
    elif t_val is None:
        status = "inconclusive"
        decided = "The day-clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and mean_val > 0 and sup_pass:
        status = "confirmed"
        decided = "The mean short-signed unusual move is positive with t >= 2 and the larger-share half beats the smaller half."
    elif t_val >= 2 and mean_val > 0:
        status = "inconclusive"
        decided = "t >= 2 but the larger-share half does not beat the smaller-share half."
    elif t_val <= -2 and mean_val < 0:
        status = "rejected"
        decided = "The mean short-signed unusual move is negative with t <= -2: the coin rebounds beyond its drift."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
