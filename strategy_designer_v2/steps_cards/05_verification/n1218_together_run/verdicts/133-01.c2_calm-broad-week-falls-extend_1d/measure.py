import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    COMP = "broad_fall"

    def _parse_components(v):
        if isinstance(v, dict):
            return v
        if v is None:
            return None
        if isinstance(v, float) and np.isnan(v):
            return None
        if isinstance(v, str):
            s = v.strip()
            if not s:
                return None
            try:
                return json.loads(s)
            except Exception:
                try:
                    return ast.literal_eval(s)
                except Exception:
                    return None
        return None

    def _recorded_centred(df):
        # raw value (last_history_value) of the strategy component broad_fall, NaN where not recorded
        flat = "debug_info.components.%s.last_history_value" % COMP
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if flat in df.columns:
            out = pd.to_numeric(df[flat], errors="coerce").astype(float)
        if "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse_components(v)
                x = np.nan
                if isinstance(d, dict) and COMP in d:
                    c = d[COMP]
                    if isinstance(c, dict):
                        lv = c.get("last_history_value")
                        try:
                            x = float(lv) if lv is not None else np.nan
                        except Exception:
                            x = np.nan
                vals.append(x)
            alt = pd.Series(vals, index=df.index, dtype=float)
            out = out.where(out.notna(), alt)
        return out

    def _computed_share(df, p=5):
        downs = []
        avail = []
        for k in range(1, 12):
            col = "other_close_%d" % k
            if col not in df.columns:
                continue
            c = pd.to_numeric(df[col], errors="coerce").astype(float)
            prev = c.shift(p)
            ok = c.notna() & prev.notna()
            downs.append(((c < prev) & ok).astype(float))
            avail.append(ok.astype(float))
        if not downs:
            return pd.Series(np.nan, index=df.index, dtype=float)
        d = pd.concat(downs, axis=1).sum(axis=1)
        a = pd.concat(avail, axis=1).sum(axis=1)
        return (d / a.replace(0, np.nan)).astype(float)

    # ---------- per window preparation ----------
    prepared = []  # (coin, window, df with helper cols)
    drift_samples = {}
    for coin, wins in bars.items():
        drift_samples.setdefault(coin, [])
        for w, df0 in wins.items():
            if df0 is None or len(df0) == 0:
                continue
            df = df0.reset_index(drop=True).copy()
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            move5 = close / close.shift(5) - 1.0
            rec = _recorded_centred(df)
            comp_share = _computed_share(df, 5)
            share = (rec + 0.5).where(rec.notna(), comp_share)
            fwd = close.shift(-H) / close - 1.0
            df["_close"] = close
            df["_fc"] = fc
            df["_move5"] = move5
            df["_share"] = share
            df["_fwd"] = fwd
            df["_day"] = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            prepared.append((coin, w, df))
            # non-overlapping 10-bar returns for the coin's normal drift
            n = len(df)
            for i in range(0, n, H):
                if i + H < n:
                    r = fwd.iloc[i]
                    if np.isfinite(r):
                        drift_samples[coin].append(float(r))

    # ---------- situation check ----------
    n_active = 0
    n_determinable = 0
    n_agree = 0
    for coin, w, df in prepared:
        active = df["_fc"].notna() & (df["_fc"] != 0)
        for i in np.where(active.values)[0]:
            n_active += 1
            m5 = df["_move5"].iloc[i]
            sh = df["_share"].iloc[i]
            if not (np.isfinite(m5) and np.isfinite(sh)):
                continue
            n_determinable += 1
            if (m5 < 0) and (sh > 0.5) and (df["_fc"].iloc[i] < 0):
                n_agree += 1

    agreement = (n_agree / n_determinable) if n_determinable > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean sign-flipped excess 10-bar return after short bets (coin falls further than its drift)"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and positive slope; reject: t <= -2"
    reading_base = (
        "Situation from the coin's 5-bar close return inside the window and the recorded broad_fall raw value "
        "(centred share + 0.5, recomputed from other_close columns where not recorded), bars whose 5-bar return "
        "cannot be computed inside the window left out of the agreement; a case is the first short bet (forecast "
        "magnitude up >= 2 from its lowest level since the last bet, reset at 0) in each 10-bar grid cell of a window; "
        "drift is the coin's mean of non-overlapping 10-bar returns over all its windows; the t clusters deviations "
        "summed per UTC day with a D/(D-1) correction; the minimum of 30 is read as distinct case-days and a "
        "shortfall gives 'not observable'."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "independent case-days": None},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars where the coin's 5-day "
                          "return is below 0 and over half the other coins fell over 5 days.",
            "reading": reading_base,
        }

    # ---------- cases ----------
    drift = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in drift_samples.items()}
    case_vals, case_shares, case_days = [], [], []
    for coin, w, df in prepared:
        fc = df["_fc"].values
        n = len(df)
        ref = 0.0
        bets = np.zeros(n, dtype=bool)
        for i in range(n):
            f = fc[i]
            if not np.isfinite(f) or f >= 0:
                ref = 0.0
                continue
            mag = -f
            if mag - ref >= BAND:
                bets[i] = True
                ref = mag
            else:
                ref = min(ref, mag)
        for start in range(0, n, H):
            idx = np.where(bets[start:start + H])[0]
            if len(idx) == 0:
                continue
            i = start + idx[0]
            r = df["_fwd"].iloc[i]
            d = drift.get(coin, np.nan)
            if not (np.isfinite(r) and np.isfinite(d)):
                continue
            case_vals.append(-(float(r) - d))
            case_shares.append(float(df["_share"].iloc[i]) if np.isfinite(df["_share"].iloc[i]) else np.nan)
            case_days.append(df["_day"].iloc[i])

    vals = np.array(case_vals, dtype=float)
    n_cases = int(len(vals))
    days = pd.Series(case_days) if n_cases else pd.Series([], dtype="datetime64[ns, UTC]")
    n_days = int(days.nunique()) if n_cases else 0

    mean = float(np.mean(vals)) if n_cases else None
    t = None
    if n_cases and n_days >= 2:
        dev = vals - mean
        s = pd.Series(dev).groupby(days.values).sum().values
        var = (n_days / (n_days - 1.0)) * float(np.sum(s ** 2))
        se = np.sqrt(var) / n_cases
        if se > 0:
            t = float(mean / se)

    slope = None
    sh = np.array(case_shares, dtype=float)
    ok = np.isfinite(sh) & np.isfinite(vals)
    if ok.sum() >= 2 and np.var(sh[ok]) > 0:
        x = sh[ok]
        y = vals[ok]
        slope = float(np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean()) ** 2))
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"independent case-days": n_days, "cases": n_cases, "active bars": int(n_active)}

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than the plan's 30 independent case-days (%d) were observed." % n_days
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean excess fall could not be computed, so neither confirm nor reject is met."
    elif mean > 0 and t >= 2 and slope_pass is True:
        status = "confirmed"
        decided = "The mean excess fall is positive with t >= 2 and the slope on the fall share is positive."
    elif t <= -2:
        status = "rejected"
        decided = "The mean excess fall has t <= -2: the coin rebounds relative to its drift after broad falls."
    elif mean > 0 and t >= 2:
        status = "inconclusive"
        decided = "The main result is positive with t >= 2 but the slope on the fall share is 0 or below."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess fall lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": ({"name": "t of the mean, cases of one day together", "value": t} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "OLS slope of sign-flipped excess 10-bar return on share of other coins that fell",
            "value": slope,
            "passed": slope_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
