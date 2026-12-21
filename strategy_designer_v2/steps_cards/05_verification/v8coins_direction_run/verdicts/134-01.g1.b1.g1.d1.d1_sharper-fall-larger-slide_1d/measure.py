import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    BAND = 2.0
    TOL = 1e-9

    def comp_series(df, cid, field="last_history_value"):
        col = f"debug_info.components.{cid}.{field}"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").reset_index(drop=True)
        out = [np.nan] * len(df)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].tolist()):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(cid)
                    if isinstance(c, dict) and c.get(field) is not None:
                        try:
                            out[i] = float(c.get(field))
                        except Exception:
                            pass
        return pd.Series(out, dtype=float)

    def recompute_fall(close):
        r = close.pct_change()
        vol = r.rolling(20, min_periods=20).std()
        return (r / vol).shift(2)

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    n_undetermined = 0
    for coin, wins in bars.items():
        for w, df0 in wins.items():
            df = df0.reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            fall = comp_series(df, "fall_size")
            fall = fall.where(fall.notna(), recompute_fall(close))
            slide = close / close.shift(2) - 1
            for i in range(len(df)):
                f = fc.iloc[i]
                if f == 0:
                    continue
                fv, sv = fall.iloc[i], slide.iloc[i]
                if pd.isna(fv) or pd.isna(sv):
                    n_undetermined += 1
                    continue
                n_active += 1
                if fv <= -2.0 + TOL and sv < 0 and f < 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean short-side unusual 20-bar move of signal cases (vs coin's normal 20-bar drift)"
    thr = "confirm: mean > 0 with day-clustered t >= 2; reject: mean < 0 with t <= -2"
    reading = ("Situation computed from the recorded fall_size raw value (recomputed from closes when missing) and the "
               "2-bar close return, bars where it cannot be computed left out of the agreement; a case is the first "
               "short bet (forecast rise of >= 2 points on the short side) in falling calm per coin per 20-bar grid cell "
               "of its window, cases without a 20-bar forward close in the window dropped; the day-clustered t sums "
               "deviations per UTC day with a D/(D-1) correction; the sharper half is |fall_size| strictly above the "
               "median, the rest milder.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree),
                       "undetermined active bars": int(n_undetermined)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the fall two bars "
                           "back is <= -2 usual daily moves and the close is below the fall day's close."
                           if agreement is not None else "No active bar on which the situation could be computed."),
            "reading": reading,
        }

    # ---------- criterion ----------
    cases = []  # (coin, day, ret, |fall|)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        for w, df0 in wins.items():
            df = df0.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(df) - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a != 0:
                    grid_rets.append(b / a - 1)
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

        for w, df0 in wins.items():
            df = df0.reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            fall_rec = comp_series(df, "fall_size")
            fall_all = fall_rec.where(fall_rec.notna(), recompute_fall(pd.Series(close))).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).str.lower().values
            ra = df["regime_agitation"].astype(str).str.lower().values
            ref = 0.0
            taken_cells = set()
            for i in range(len(df)):
                f = fc[i]
                bet = False
                if f >= 0:
                    ref = 0.0
                else:
                    s = -f
                    if s - ref >= BAND - TOL:
                        bet = True
                        ref = s
                    else:
                        ref = min(ref, s)
                if not bet:
                    continue
                if not (rt[i] == "falling" and ra[i] == "calm"):
                    continue
                cell = i // H
                if cell in taken_cells:
                    continue
                taken_cells.add(cell)
                if i + H >= len(df):
                    continue
                a, b = close[i], close[i + H]
                if not (np.isfinite(a) and np.isfinite(b) and a != 0):
                    continue
                cases.append((coin, ts.iloc[i].strftime("%Y-%m-%d"), b / a - 1,
                              abs(fall_all[i]) if np.isfinite(fall_all[i]) else np.nan))

    rows = [(c, d, -(r - drift[c]), fz) for (c, d, r, fz) in cases if np.isfinite(drift.get(c, np.nan))]
    n_cases = len(rows)
    days = sorted(set(r[1] for r in rows))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_val = None
    tval = None
    if n_cases > 0:
        x = np.array([r[2] for r in rows], dtype=float)
        mean_val = float(x.mean())
        if n_days > 1:
            dev = pd.Series(x - x.mean()).groupby([r[1] for r in rows]).sum().values
            se = np.sqrt(n_days / (n_days - 1) * np.sum(dev ** 2)) / n_cases
            tval = float(mean_val / se) if se > 0 else None

    diff = None
    sup_passed = None
    fz = np.array([r[3] for r in rows], dtype=float) if n_cases else np.array([])
    ok = np.isfinite(fz)
    if ok.sum() >= 2:
        x = np.array([r[2] for r in rows], dtype=float)[ok]
        f = fz[ok]
        med = np.median(f)
        sh, mi = x[f > med], x[f <= med]
        if len(sh) > 0 and len(mi) > 0:
            diff = float(sh.mean() - mi.mean())
            sup_passed = bool(diff > 0)

    main = {"name": main_name, "value": mean_val,
            "statistic": {"name": "t of the mean, cases of one day grouped", "value": tval} if tval is not None else None,
            "threshold": thr}
    sup = {"name": "sharper-minus-milder short-side unusual move (median split of |fall_size|)",
           "value": diff, "passed": sup_passed}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = f"The minimum of 30 cases on 30 distinct days is not reached ({n_cases} cases, {n_days} days)."
    elif mean_val is not None and tval is not None and mean_val > 0 and tval >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "The mean short-side unusual move is above 0 with t >= 2 and the sharper-minus-milder difference is above 0."
        else:
            status = "inconclusive"
            decided = "A confirming main measure with a sharper-minus-milder difference at or below 0 (or not computable) is inconclusive."
    elif mean_val is not None and tval is not None and mean_val < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean short-side unusual move is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
