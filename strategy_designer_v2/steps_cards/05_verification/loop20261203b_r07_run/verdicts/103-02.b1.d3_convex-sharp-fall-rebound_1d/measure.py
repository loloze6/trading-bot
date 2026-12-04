import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"
    BAND = 2.0
    MIN_TOTAL = 90
    MIN_TOP = 30

    def _parse_cell(cell):
        if cell is None:
            return None
        if isinstance(cell, float) and np.isnan(cell):
            return None
        if isinstance(cell, dict):
            return cell
        if isinstance(cell, str):
            try:
                return json.loads(cell)
            except Exception:
                try:
                    return json.loads(cell.replace("'", '"').replace("None", "null")
                                      .replace("True", "true").replace("False", "false")
                                      .replace("nan", "NaN"))
                except Exception:
                    return None
        return None

    def _raw_series(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, cell in enumerate(df["debug_info.components"].tolist()):
                d = _parse_cell(cell)
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        v = c.get("last_history_value")
                        try:
                            out[i] = float(v)
                        except Exception:
                            pass
        return out

    # ---- pass 1: coin mean daily return over all windows, situation check, cases ----
    coin_rets = {}
    n_active = 0
    n_agree = 0
    cases = []  # (coin, day, forecast, next_ret)

    for coin in sorted(bars.keys()):
        rets_all = []
        for win in sorted(bars[coin].keys(), key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_series(df)
            n = len(df)

            nxt = np.full(n, np.nan)
            if n > 1:
                nxt[:-1] = close[1:] / close[:-1] - 1.0
            rets_all.extend([r for r in nxt[:-1] if np.isfinite(r)])

            prev_ret = np.full(n, np.nan)
            if n > 1:
                prev_ret[1:] = close[1:] / close[:-1] - 1.0

            trend = df["regime_trend"].astype(str).str.lower().to_numpy()
            agit = df["regime_agitation"].astype(str).str.lower().to_numpy()
            in_regime = (trend == "choppy") & (agit == "agitated")

            days = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").astype(str).to_numpy()

            # situation check: active bars must be down days (scaled fall present) on the long side
            for i in range(n):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                if np.isfinite(prev_ret[i]):
                    down = prev_ret[i] < 0
                    if np.isfinite(raw[i]):
                        down = down and raw[i] != 0
                else:
                    down = bool(np.isfinite(raw[i]) and raw[i] != 0)
                if down and f > 0:
                    n_agree += 1

            # cases: rise of the long forecast of at least the band, from its lowest level since the last bet
            base = 0.0
            for i in range(n):
                f = fc[i]
                if not np.isfinite(f) or f <= 0:
                    base = 0.0
                    continue
                if f - base >= BAND:
                    if in_regime[i] and np.isfinite(nxt[i]):
                        cases.append((coin, days[i], float(f), float(nxt[i])))
                    base = f
                else:
                    base = min(base, f)
        coin_rets[coin] = float(np.mean(rets_all)) if len(rets_all) else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    main_name = "top-third mean excess next-day return (cases: forecast rises >= 2 in choppy agitated regime)"
    thr = "confirm: mean > 0 with t >= 2 and top minus bottom > 0; reject: mean < 0 with t <= -2; else inconclusive"
    reading = ("Situation = close below the previous close (and a non-zero raw scaled fall where recorded), long side; "
               "cases = bets per the holding-period rule with regime_trend choppy and regime_agitation agitated on the "
               "case bar; top/bottom thirds = the floor(n/3) largest/smallest forecasts at the case bar (stable sort); "
               "day-clustered t sums deviations per UTC day; fewer than the plan's minimum counts gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases in total": len(cases), "cases in the top third": None},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long positions on down days "
                          "(a scaled fall), as the Fidelity's situation requires.",
            "reading": reading,
        }

    n_cases = len(cases)
    k = n_cases // 3
    order = sorted(range(n_cases), key=lambda j: cases[j][2])  # stable ascending
    bottom = [cases[j] for j in order[:k]]
    top = [cases[j] for j in order[n_cases - k:]] if k > 0 else []

    def excess(lst):
        return np.array([c[3] - coin_rets[c[0]] for c in lst], dtype=float), [c[1] for c in lst]

    counts = {"cases in total": int(n_cases), "cases in the top third": int(len(top))}

    if n_cases < MIN_TOTAL or len(top) < MIN_TOP:
        top_mean = float(np.mean(excess(top)[0])) if len(top) else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": top_mean, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum counts (at least 90 cases in total and 30 in the top third) are not reached.",
            "reading": reading,
        }

    xt, dt = excess(top)
    xb, _ = excess(bottom)
    m = float(np.mean(xt))
    dev = pd.Series(xt - m).groupby(pd.Series(dt)).sum()
    D = len(dev)
    if D > 1:
        var_mean = float((dev ** 2).sum()) / (len(xt) ** 2) * D / (D - 1)
        se = np.sqrt(var_mean)
        t = float(m / se) if se > 0 else (float("inf") if m > 0 else float("-inf") if m < 0 else 0.0)
    else:
        t = 0.0
    diff = float(m - np.mean(xb))
    sup_pass = bool(diff > 0)
    counts["days of the top-third cases"] = int(D)

    if m > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The top-third mean excess return is positive with t >= 2 and above the bottom third's mean."
    elif m < 0 and t <= -2:
        status = "rejected"
        decided = "The top-third mean excess return is negative with t <= -2."
    else:
        status = "inconclusive"
        if m > 0 and t >= 2 and not sup_pass:
            decided = "The top third has a positive mean with t >= 2 but its mean is not above the bottom third's."
        else:
            decided = "The top-third t lies between -2 and 2 (or its sign disagrees with its mean): any other result."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of the mean, cases of one day as one", "value": t},
                         "threshold": thr},
        "supporting_check": {"name": "top-third minus bottom-third mean excess next-day return",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
