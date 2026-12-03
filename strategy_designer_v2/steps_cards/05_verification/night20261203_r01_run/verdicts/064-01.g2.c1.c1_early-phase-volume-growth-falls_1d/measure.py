import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    MAX_RUN = 42      # later confirmation within the last 42 bars (age 20..61)
    COMP = "vol_growth"

    def _parse(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str) and x.strip():
            try:
                return json.loads(x)
            except Exception:
                try:
                    return ast.literal_eval(x)
                except Exception:
                    return None
        return None

    def _raw_component(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse(v)
                if isinstance(d, dict) and COMP in d:
                    c = d[COMP]
                    if isinstance(c, str):
                        c = _parse(c)
                    if isinstance(c, dict) and "last_history_value" in c:
                        try:
                            out[i] = float(c["last_history_value"])
                        except Exception:
                            pass
        return out

    def _recompute_ratio(vol):
        v = pd.Series(vol, dtype=float)
        recent = v.rolling(30, min_periods=30).mean()
        before = v.shift(30).rolling(30, min_periods=30).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            r = np.log(recent / before)
        return r.to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            rt = df["regime_trend"].astype(str).str.lower().to_numpy()
            ra = df["regime_agitation"].astype(str).str.lower().to_numpy()
            in_reg = (rt == "rising") & (ra == "agitated")
            run = np.zeros(len(df), dtype=int)
            for i in range(len(df)):
                if in_reg[i]:
                    run[i] = (run[i - 1] + 1) if i > 0 else 1
            situation = in_reg & (run <= MAX_RUN)
            raw = _raw_component(df)
            rec = _recompute_ratio(pd.to_numeric(df["volume"], errors="coerce").to_numpy(dtype=float))
            raw = np.where(np.isfinite(raw), raw, rec)
            for i in range(len(df)):
                if f[i] == 0:
                    continue
                n_active += 1
                if not situation[i]:
                    continue
                if np.isfinite(raw[i]) and raw[i] != 0 and np.sign(f[i]) == -np.sign(raw[i]):
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = (agreement is not None) and (agreement >= 0.90)

    main_name = "mean of forecast/10 x (10-bar return minus coin's mean 10-bar return)"
    threshold = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2"
    reading = ("The situation is the rising-agitated state (read from regime_trend/regime_agitation) on its first 42 bars "
               "counted inside each window (a run already present at a window's first row counts as early while its counted "
               "length is at most 42), the expected side is opposite to the sign of the raw volume log ratio (recomputed from "
               "volume where not recorded); the coin's mean 10-bar return is over the same non-overlapping grid of all its "
               "windows; the day-clustered t uses per-day summed deviations with a D/(D-1) correction; the plan's minimum "
               "counts (30 cases, 20 days) give 'not observable' when not reached.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are early rising-agitated bars with a sign "
                           "opposite to volume growth, as the Fidelity's situation and outcome require."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (day, forecast, ret, coin)
    coin_rets = {}
    for coin, wins in bars.items():
        rets_all = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                rets_all.append(r)
                if np.isfinite(f[i]) and f[i] != 0:
                    cases.append((ts.iloc[i].strftime("%Y-%m-%d"), f[i], r, coin))
        coin_rets[coin] = float(np.mean(rets_all)) if rets_all else np.nan

    prods = []
    days = []
    for day, fc, r, coin in cases:
        mu = coin_rets.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        prods.append(fc / 10.0 * (r - mu))
        days.append(day)
    prods = np.array(prods, dtype=float)
    n_cases = int(len(prods))
    n_days = int(len(set(days)))

    mean_p = float(np.mean(prods)) if n_cases > 0 else None
    t_val = None
    if n_cases > 0 and n_days > 1:
        dev = pd.Series(prods - mean_p).groupby(pd.Series(days)).sum().to_numpy()
        D = len(dev)
        var = (D / (D - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        t_val = float(mean_p / se) if se > 0 else None

    counts = {"cases": n_cases, "distinct days": n_days}
    stat = {"name": "t of the mean, cases of one day summed", "value": t_val} if t_val is not None else None

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = ("The plan's minimum counts are not reached: %d cases (minimum 30) and %d distinct days (minimum 20)."
                   % (n_cases, n_days))
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed (zero dispersion), so neither the confirm nor the reject rule is met."
    elif mean_p > 0 and t_val >= 2:
        status = "confirmed"
        decided = "Confirm rule met: the mean product is above 0 with t >= 2."
    elif mean_p < 0 and t_val <= -2:
        status = "rejected"
        decided = "Reject rule met: the mean product is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule met: t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_p, "statistic": stat, "threshold": threshold},
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
