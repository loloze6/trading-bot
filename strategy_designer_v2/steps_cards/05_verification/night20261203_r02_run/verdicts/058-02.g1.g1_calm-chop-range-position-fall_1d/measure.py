import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    MIN_DAYS = 30
    RAW = "debug_info.components.range_pos.last_history_value"

    def _recompute_position(df):
        # Close's place in its 20-day high-low range, current bar included: -1 at low, 0 mid, +1 at high
        hi = df["high"].astype(float).rolling(20, min_periods=20).max()
        lo = df["low"].astype(float).rolling(20, min_periods=20).min()
        half = (hi - lo) / 2.0
        mid = (hi + lo) / 2.0
        pos = (df["close"].astype(float) - mid) / half.replace(0.0, np.nan)
        return pos

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            rec = _recompute_position(df)
            raw = raw.where(raw.notna(), rec)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "weighted mean 5-bar short gain net of normal drift"
    threshold = "confirm: > 0 with t >= 2 (and check passes); reject: < 0 with t <= -2"
    reading = ("Situation is the raw range position below the middle (< 0) with a short forecast; cases are bars on "
               "each window's non-overlapping 5-bar grid (positions 0,5,10,...) with a non-zero forecast, a full 5-bar "
               "return inside the window and a choppy calm regime per the record's regime columns; drift is the coin's "
               "mean 5-bar return on that grid over all its windows; t uses per-day summed weighted deviations; "
               "'deeper' is |forecast| strictly above the cases' median; fewer than 30 days gives not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"days with cases": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with the close below "
                           "the middle of its 20-day range, as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f != 0 and rt[i] == "choppy" and ra[i] == "calm":
                    coin_cases.append((ts.iloc[i].normalize(), f, r))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for day, f, r in coin_cases:
            side = np.sign(f)
            gain = side * (r - drift)
            rows.append({"day": day, "w": abs(f), "gain": gain})

    cases = pd.DataFrame(rows, columns=["day", "w", "gain"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"days with cases": n_days, "cases": n_cases}

    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "deeper minus shallower weighted short gain > 0", "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_days} separate days with cases, below the plan's minimum of 30.",
            "reading": reading,
        }

    W = cases["w"].sum()
    m = float((cases["w"] * cases["gain"]).sum() / W)
    dev = cases["w"] * (cases["gain"] - m)
    D = dev.groupby(cases["day"]).sum().values
    k = len(D)
    se = np.sqrt((D ** 2).sum() * k / (k - 1)) / W if k > 1 else np.nan
    t = float(m / se) if (np.isfinite(se) and se > 0) else float("nan")

    med = cases["w"].median()
    deep = cases[cases["w"] > med]
    shal = cases[cases["w"] <= med]
    if len(deep) and len(shal) and deep["w"].sum() > 0 and shal["w"].sum() > 0:
        md = (deep["w"] * deep["gain"]).sum() / deep["w"].sum()
        ms = (shal["w"] * shal["gain"]).sum() / shal["w"].sum()
        diff = float(md - ms)
        chk = bool(diff > 0)
    else:
        diff = None
        chk = False

    if np.isfinite(t) and m > 0 and t >= 2:
        if chk:
            status = "confirmed"
            decided = "The weighted mean short gain net of drift is above 0 with t >= 2 and the deeper-minus-shallower check passes."
        else:
            status = "inconclusive"
            decided = "The weighted mean short gain net of drift meets the confirm rule (t >= 2) but the supporting check fails."
    elif np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean short gain net of drift is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the weighted mean short gain net of drift lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": {
            "name": main_name,
            "value": m,
            "statistic": {"name": "t of weighted mean, cases summed per day",
                          "value": (t if np.isfinite(t) else None)},
            "threshold": threshold,
        },
        "supporting_check": {"name": "deeper minus shallower weighted short gain > 0", "value": diff, "passed": chk},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
