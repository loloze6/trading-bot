import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.depth.last_history_value"
    PP = "debug_info.components.depth.post_pipeline_value"

    # ---------- helpers ----------
    def _num(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").astype(float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    def _raw_from_prices(close):
        hi = close.rolling(20, min_periods=20).max()
        sd = close.pct_change().rolling(20, min_periods=20).std(ddof=1)
        val = (close - hi) / hi / sd
        return val.replace([np.inf, -np.inf], np.nan)

    # ---------- collect per-window frames ----------
    frames = []
    for coin, wins in bars.items():
        for win, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True).copy()
            close = _num(d, "close")
            out = pd.DataFrame(index=d.index)
            out["coin"] = coin
            out["window"] = win
            out["pos"] = np.arange(len(d))
            out["day"] = pd.to_datetime(d["timestamp"], utc=True).dt.normalize()
            out["close"] = close
            out["forecast"] = _num(d, "forecast")
            raw = _num(d, RAW)
            raw = raw.where(raw.notna(), _raw_from_prices(close))
            out["raw"] = raw
            out["pp"] = _num(d, PP)
            out["post_val"] = _num(d, "postRebalance_total_value")
            tr = d["regime_trend"].astype(str).str.lower() if "regime_trend" in d.columns else pd.Series("", index=d.index)
            ag = d["regime_agitation"].astype(str).str.lower() if "regime_agitation" in d.columns else pd.Series("", index=d.index)
            out["in_regime"] = (tr == "choppy") & (ag == "calm")
            out["fwd"] = close.shift(-H) / close - 1.0
            out["ret1"] = close.shift(-1) / close - 1.0
            out["book1"] = out["post_val"].shift(-1) / out["post_val"] - 1.0
            out["grid"] = (out["pos"] % H) == 0
            frames.append(out)

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "slope of 3-day excess return on depth forecast", "value": None,
                             "statistic": None, "threshold": "slope > 0 with t >= 2 (confirm); slope < 0 with t <= -2 (reject)"},
            "supporting_check": None,
            "counts": {"non-overlapping regime cases": 0, "distinct days": 0},
            "decided_by": "No bars in the record.",
            "reading": "none",
        }
    allb = pd.concat(frames, ignore_index=True)

    # ---------- situation check ----------
    active = allb["forecast"].notna() & (allb["forecast"] != 0)
    n_active = int(active.sum())
    agree_mask = active & (allb["raw"] < 0) & (allb["forecast"] < 0)
    agreement = float(agree_mask.sum() / n_active) if n_active > 0 else None
    passed_sit = True if n_active == 0 else bool(agreement >= 0.90)

    threshold_txt = ("confirm: slope > 0 with t >= 2 and supporting check passes; "
                     "reject: slope < 0 with t <= -2; at least 100 cases on at least 60 days")
    reading = ("Situation = raw depth (last_history_value, recomputed from closes where missing) below 0 with a short "
               "forecast; cases = choppy/calm bars on each window's 0,3,6,... grid with a 3-bar forward return and a "
               "recorded post_pipeline_value; normal drift = coin's mean non-overlapping 3-bar return over all its "
               "windows; t = OLS slope with day-clustered (summed per day) standard error, G/(G-1) corrected; book "
               "regime-day return = postRebalance_total_value next close / this close - 1, holding = close-to-close, "
               "averaged over coins in regime per date; plan's 'fewer cases -> inconclusive' applied as 'not observable'.")

    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "slope of 3-day excess return on depth forecast", "value": None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"non-overlapping regime cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of active (non-zero forecast) bars are short bars with the close below its "
                           "20-day high, as the plan's situation and short side require."),
            "reading": reading,
        }

    # ---------- normal drift per coin (all windows, non-overlapping grid) ----------
    grid_all = allb[allb["grid"] & allb["fwd"].notna()]
    drift = grid_all.groupby("coin")["fwd"].mean()

    # ---------- cases ----------
    cases = allb[allb["grid"] & allb["in_regime"] & allb["fwd"].notna() & allb["pp"].notna()].copy()
    cases["drift"] = cases["coin"].map(drift)
    cases = cases[cases["drift"].notna()]
    cases["excess"] = cases["fwd"] - cases["drift"]
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique())
    counts = {"non-overlapping regime cases": n_cases, "distinct days": n_days}

    slope = None
    tval = None
    if n_cases >= 3:
        x = cases["pp"].values.astype(float)
        y = cases["excess"].values.astype(float)
        xm = x - x.mean()
        sxx = float(np.sum(xm ** 2))
        if sxx > 0:
            b = float(np.sum(xm * (y - y.mean())) / sxx)
            a = float(y.mean() - b * x.mean())
            e = y - a - b * x
            sc = pd.Series(xm * e).groupby(cases["day"].values).sum().values
            G = len(sc)
            if G > 1:
                var_b = (G / (G - 1.0)) * float(np.sum(sc ** 2)) / (sxx ** 2)
                if var_b > 0:
                    tval = float(b / np.sqrt(var_b))
            slope = b

    # ---------- supporting check: book Sharpe - holding Sharpe on regime days ----------
    rd = allb[allb["in_regime"] & allb["book1"].notna() & allb["ret1"].notna()]
    sup_val = None
    sup_pass = None
    if len(rd) > 0:
        daily = rd.groupby("day")[["book1", "ret1"]].mean()
        if len(daily) >= 2:
            def _sh(s):
                sd = s.std(ddof=1)
                return float(s.mean() / sd * np.sqrt(365)) if sd and sd > 0 else None
            sb, sh = _sh(daily["book1"]), _sh(daily["ret1"])
            if sb is not None and sh is not None:
                sup_val = float(sb - sh)
                sup_pass = bool(sup_val > 0)
    if sup_pass is None:
        sup_pass = False

    main = {
        "name": "slope of 3-day excess return (minus normal drift) on depth forecast, choppy calm bars",
        "value": slope,
        "statistic": ({"name": "t of OLS slope, day-clustered", "value": tval} if tval is not None else None),
        "threshold": threshold_txt,
    }
    supporting = {"name": "book Sharpe minus holding Sharpe on regime days", "value": sup_val, "passed": sup_pass}

    # ---------- decision ----------
    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} non-overlapping regime cases (need 100) on "
                   f"{n_days} distinct days (need 60).")
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no variation in the forecast or no dispersion), so neither rule is met."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Slope positive with t >= 2 and book Sharpe minus holding Sharpe above 0 on regime days: confirm rule met."
        else:
            status = "inconclusive"
            decided = "Slope positive with t >= 2 but the supporting check fails: inconclusive rule."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "Slope negative with t <= -2: reject rule met."
    else:
        status = "inconclusive"
        decided = "|t| < 2 for the slope: inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed_sit},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
