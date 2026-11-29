import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    F_RAW = "debug_info.components.fall.last_history_value"
    F_POST = "debug_info.components.fall.post_pipeline_value"

    def raw_depth(df):
        # VolatilityScaledReturnComponent(period=30, vol_period=20) recomputed from prices, inside the window
        c = df["close"].astype(float).reset_index(drop=True)
        ret30 = c / c.shift(30) - 1.0
        sd20 = c.pct_change().rolling(20).std()
        calc = ret30 / (sd20 * np.sqrt(30.0))
        rec = pd.to_numeric(df[F_RAW], errors="coerce").reset_index(drop=True) if F_RAW in df.columns else pd.Series(np.nan, index=c.index)
        return rec.where(rec.notna(), calc)

    # ---------- situation check and drift ----------
    n_active = 0
    n_agree = 0
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            depth = raw_depth(df)
            act = fc != 0
            n_active += int(act.sum())
            n_agree += int((act & (depth < 0) & (fc < 0)).sum())
            c = df["close"].astype(float).values
            for i in range(0, len(df) - H, H):
                grid_rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    agreement = n_agree / n_active if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)
    main_name = "forecast-weighted mean drift-adjusted 3-day return in the short direction"
    main_thr = "confirm: > 0 with t >= 2; reject: t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars with the 30-day volatility-scaled return below 0, the plan's situation and side.",
            "reading": "The situation is the raw 30-day volatility-scaled return below 0 (recorded value, recomputed from prices where missing), side short.",
        }

    # ---------- collect cases on the grid ----------
    main_rows = []  # (day, weight, value)
    mod, ext = [], []
    for coin, wins in bars.items():
        d = drift[coin]
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            c = df["close"].astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            post = pd.to_numeric(df[F_POST], errors="coerce") if F_POST in df.columns else pd.Series(np.nan, index=df.index)
            reg = df["regime"].astype(str)
            for i in range(0, len(df) - H, H):
                r = c[i + H] / c[i] - 1.0
                if not np.isfinite(r) or not np.isfinite(d):
                    continue
                v = -(r - d)
                f = fc.iloc[i]
                if pd.notna(f) and f < 0:
                    day = ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None
                    main_rows.append((str(day), float(-f), v))
                if reg.iloc[i] == "trending":
                    p = post.iloc[i]
                    if pd.notna(p):
                        if -15 < p <= -5:
                            mod.append(v)
                        elif p <= -15:
                            ext.append(v)

    # ---------- main measure ----------
    m_val, m_t = None, None
    n_days = 0
    if main_rows:
        mr = pd.DataFrame(main_rows, columns=["day", "w", "v"])
        sw = mr["w"].sum()
        n_days = int(mr["day"].nunique())
        if sw > 0:
            m = float((mr["w"] * mr["v"]).sum() / sw)
            m_val = m
            mr["e"] = mr["w"] * (mr["v"] - m)
            E = mr.groupby("day")["e"].sum().values
            D = len(E)
            if D > 1:
                var = (E ** 2).sum() / sw ** 2 * D / (D - 1)
                se = np.sqrt(var)
                m_t = float(m / se) if se > 0 else None

    # ---------- supporting check ----------
    c_val, c_t = None, None
    if len(mod) >= 2 and len(ext) >= 2:
        c_val = float(np.mean(mod) - np.mean(ext))
        tt = stats.ttest_ind(mod, ext, equal_var=False)
        c_t = float(tt.statistic) if np.isfinite(tt.statistic) else None

    counts = {"days with short cases": n_days,
              "short cases": len(main_rows),
              "moderate cases": len(mod),
              "extreme cases": len(ext)}

    check_passed = None
    if c_t is not None:
        check_passed = bool(c_val > 0 and c_t >= 2)

    if n_days < 30 or len(mod) < 20 or len(ext) < 20:
        status = "not observable"
        miss = []
        if n_days < 30: miss.append("at least 30 days with short cases")
        if len(mod) < 20: miss.append("at least 20 moderate cases")
        if len(ext) < 20: miss.append("at least 20 extreme cases")
        decided = "The plan's minimum count is not reached: " + ", ".join(miss) + "."
    elif (m_t is not None and m_t <= -2) or (c_t is not None and c_t <= -2):
        status = "rejected"
        decided = ("Reject: the main measure has t <= -2 (moderate slides rebound)." if (m_t is not None and m_t <= -2)
                   else "Reject: the moderate-minus-extreme check has t <= -2 (extreme collapses continue more).")
    elif m_t is not None and m_val > 0 and m_t >= 2 and check_passed:
        status = "confirmed"
        decided = "Confirm: the main measure is above 0 with t >= 2 and moderate depths fall more than extreme ones with t >= 2."
    else:
        status = "inconclusive"
        decided = "Inconclusive: neither the confirm rule (both t >= 2 on the right side) nor a reject rule (a t <= -2) is met."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": m_val,
                         "statistic": ({"name": "t of the weighted mean, cases of one day taken together", "value": m_t} if m_t is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": "Welch t, drift-adjusted 3-day fall, moderate minus extreme depth",
                             "value": c_t, "passed": check_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Weights are |forecast| on grid bars with forecast < 0; the day-clustered t sums the weighted deviations per UTC day; "
                    "moderate is -15 < fall post_pipeline_value <= -5 and extreme <= -15 among grid bars in the 'trending' regime; "
                    "the normal drift is each coin's mean 3-day grid return over all its windows; a reject rule is checked before the confirm rule."),
    }
