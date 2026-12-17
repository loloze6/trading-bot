import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"

    def _get_comp_raw(df):
        """Raw value (last_history_value) of the scaled_fall component, per row; NaN where not recorded."""
        n = len(df)
        out = np.full(n, np.nan)
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            out = pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
            return out
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, v in enumerate(vals):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, str):
                        try:
                            c = json.loads(c)
                        except Exception:
                            c = None
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            out[i] = float(x) if x is not None else np.nan
                        except Exception:
                            out[i] = np.nan
        return out

    # ---------- collect per-bar data ----------
    rows = []
    coin_rets = {}
    for coin in sorted(bars.keys()):
        allr = []
        for win in sorted(bars[coin].keys(), key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            ret_prev = close / close.shift(1) - 1.0
            ret_next = close.shift(-1) / close - 1.0
            allr.append(ret_next.dropna().to_numpy())
            raw = _get_comp_raw(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).to_numpy()
            pos = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").astype(float).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            day = ts.dt.floor("D").astype(str).to_numpy()
            rt = df["regime_trend"].astype(str).str.lower().to_numpy()
            ra = df["regime_agitation"].astype(str).str.lower().to_numpy()
            for i in range(len(df)):
                rows.append({
                    "coin": coin, "win": str(win), "day": day[i],
                    "forecast": fc[i], "raw": raw[i], "ret_prev": ret_prev.iloc[i],
                    "ret_next": ret_next.iloc[i], "pos": pos[i],
                    "in_regime": (rt[i] == "choppy") and (ra[i] == "agitated"),
                })
        coin_rets[coin] = float(np.mean(np.concatenate(allr))) if allr and sum(len(a) for a in allr) > 0 else np.nan

    reading = ("Situation check: a bar is a down day when the recorded raw scaled fall is > 0 (else, where not recorded, "
               "when the close-to-close return inside the window is < 0), expected side long; the main measure's t is the "
               "mean over a standard error with case deviations summed per UTC day; thirds are the first and last "
               "floor(n/3) cases after a stable sort by forecast.")

    data = pd.DataFrame(rows)
    if data.empty:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean of (next-day excess return x position) on in-regime positive-forecast bars",
                             "value": None, "statistic": None, "threshold": "mean > 0 with t >= 2 to confirm; mean < 0 with t <= -2 to reject"},
            "supporting_check": None,
            "counts": {"positive-forecast cases": 0, "distinct days with a case": 0},
            "decided_by": "No bars in the record, so the minimum counts are not reached.",
            "reading": reading,
        }

    # ---------- situation check ----------
    active = data[data["forecast"].notna() & (data["forecast"] != 0)]
    raw = active["raw"]
    down = np.where(raw.notna(), raw > 0, active["ret_prev"] < 0)
    down = pd.Series(down, index=active.index).fillna(False).astype(bool)
    ok = down & (active["forecast"] > 0)
    n_active = len(active)
    agreement = float(ok.mean()) if n_active > 0 else 1.0
    passed = bool(agreement >= 0.9)

    main_name = "mean of (next-day return minus coin mean daily return) x position, in-regime positive-forecast bars"
    threshold = "confirm: mean > 0 with t >= 2 (and top third above bottom third); reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} bars with a non-zero forecast are long on a down day, "
                           "while the plan's Fidelity says the forecast is positive on down days only and 0 on up days."),
            "reading": reading,
        }

    # ---------- criterion ----------
    cases = data[data["in_regime"] & (data["forecast"] > 0)].copy()
    cases["mu"] = cases["coin"].map(coin_rets)
    cases = cases[cases["ret_next"].notna() & cases["pos"].notna() & cases["mu"].notna()].copy()
    cases["excess"] = cases["ret_next"] - cases["mu"]
    cases["prod"] = cases["excess"] * cases["pos"]

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"positive-forecast cases": n_cases, "distinct days with a case": n_days}

    mean = float(cases["prod"].mean()) if n_cases else None
    t = None
    if n_cases > 1 and n_days > 1:
        dev = cases["prod"] - mean
        per_day = dev.groupby(cases["day"]).sum().to_numpy()
        g = len(per_day)
        var = (g / (g - 1)) * float(np.sum(per_day ** 2)) / (n_cases ** 2)
        se = np.sqrt(var)
        t = float(mean / se) if se > 0 else None

    sup = None
    sup_pass = None
    if n_cases >= 3:
        srt = cases.sort_values("forecast", kind="mergesort")
        k = n_cases // 3
        bottom = float(srt["excess"].iloc[:k].mean())
        top = float(srt["excess"].iloc[-k:].mean())
        sup = top - bottom
        sup_pass = bool(top > bottom)

    main = {"name": main_name, "value": mean,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t} if t is not None else None),
            "threshold": threshold}
    supporting = {"name": "top-third minus bottom-third mean excess next-day return (by forecast)",
                  "value": sup, "passed": sup_pass}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} positive-forecast cases (need 100) and "
                   f"{n_days} distinct days with a case (need 60).")
    elif t is None:
        status = "inconclusive"
        decided = "The t of the main measure could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The main measure's mean is positive with t >= 2 and the top third's mean excess return is above the bottom third's."
        else:
            status = "inconclusive"
            decided = "t >= 2 but the supporting check fails (the top third is not above the bottom third), which the plan calls inconclusive."
    elif mean < 0 and t <= -2:
        status = "rejected"
        decided = "The main measure's mean is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
