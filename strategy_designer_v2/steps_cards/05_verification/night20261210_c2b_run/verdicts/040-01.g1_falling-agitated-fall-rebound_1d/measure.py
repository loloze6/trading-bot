import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "scaled_fall"
    LHV_COL = "debug_info.components.%s.last_history_value" % COMP

    def _parse_comp(cell):
        # Read the raw value of the component from a debug_info.components cell
        # (a dict or a JSON string). Return NaN when it is not recorded.
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(cell, str):
            try:
                d = json.loads(cell)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_values(df):
        # Use the recorded raw value where it exists. Where it is missing,
        # rebuild it from the prices inside the window.
        if LHV_COL in df.columns:
            raw = pd.to_numeric(df[LHV_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_parse_comp).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        close = df["close"].astype(float)
        r = close / close.shift(1) - 1.0
        sd = r.rolling(20, min_periods=20).std()
        rebuilt = np.maximum(0.0, -r) / sd
        rebuilt = rebuilt.where(sd > 0)
        raw = raw.where(raw.notna(), rebuilt)
        return raw

    # ---- Step 1: check that the test matches its plan's situation and side ----
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_values(df)
            active = fc.notna() & (fc != 0)
            # The situation is a one-day fall (raw scaled fall > 0).
            # The expected side is long.
            situ = raw.notna() & (raw > 0)
            agree = active & situ & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean daily sum across coins of long position x (next-day return - coin mean daily return)"
    threshold = "confirm t >= 2 over >= 30 days with slope > 0; reject t <= -2 over >= 30 days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are one-day falls "
                          "(raw scaled fall > 0) with a positive (long) forecast, "
                          "as the plan's Fidelity requires.",
            "reading": "The situation was taken as a raw scaled-fall component above 0 with "
                       "a long forecast; the regime was not part of this check.",
        }

    # ---- Step 2: apply the criterion ----
    rows = []
    for coin, wins in bars.items():
        # The coin's mean daily return over all its windows together.
        rets_all = []
        frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            nxt = close.shift(-1) / close - 1.0
            rets_all.append(nxt.dropna().values)
            frames.append((df, nxt))
        if not frames:
            continue
        allr = np.concatenate(rets_all) if rets_all else np.array([])
        if allr.size == 0:
            continue
        mu = float(np.mean(allr))
        for df, nxt in frames:
            pos = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            ts = pd.to_datetime(df["timestamp"], utc=True)
            m = (pos > 0) & nxt.notna()
            for i in np.where(m.values)[0]:
                ex = float(nxt.iloc[i]) - mu
                rows.append({
                    "day": ts.iloc[i].floor("D"),
                    "pnl": float(pos.iloc[i]) * ex,
                    "ex": ex,
                    "fc": float(fc.iloc[i]) if pd.notna(fc.iloc[i]) else np.nan,
                })

    long_bars = len(rows)
    if long_bars > 0:
        R = pd.DataFrame(rows)
        day_sums = R.groupby("day")["pnl"].sum()
    else:
        R = pd.DataFrame(columns=["day", "pnl", "ex", "fc"])
        day_sums = pd.Series(dtype=float)
    n_days = int(len(day_sums))

    mean_v = float(day_sums.mean()) if n_days > 0 else None
    t_v = None
    if n_days >= 2:
        sd = float(day_sums.std(ddof=1))
        if sd > 0:
            t_v = mean_v / (sd / np.sqrt(n_days))

    slope = None
    S = R.dropna(subset=["ex", "fc"]) if long_bars > 0 else R
    if len(S) >= 2 and float(np.var(S["fc"].values)) > 0:
        slope = float(stats.linregress(S["fc"].values.astype(float),
                                       S["ex"].values.astype(float)).slope)
    slope_pass = None if slope is None else bool(slope > 0)

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 distinct days with a long position (%d), all coins and windows together." % n_days
    elif t_v is not None and t_v >= 2 and slope_pass:
        status = "confirmed"
        decided = "The main measure's t is 2 or more over at least 30 days, and the supporting slope is above 0."
    elif t_v is not None and t_v <= -2:
        status = "rejected"
        decided = "The main measure's t is -2 or less over at least 30 days."
    elif t_v is not None and t_v >= 2:
        status = "inconclusive"
        decided = "The main t is 2 or more, but the supporting slope is at or below 0 (or cannot be computed)."
    else:
        status = "inconclusive"
        decided = "The main t is between -2 and 2 (or cannot be computed) over at least 30 days."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_v,
            "statistic": None if t_v is None else {"name": "t of the mean of day sums", "value": float(t_v)},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "slope of next-day excess return on forecast, long bars",
            "value": slope,
            "passed": slope_pass,
        },
        "counts": {"distinct days with a position": n_days, "bars with a long position": long_bars},
        "decided_by": decided,
        "reading": "Bars with a long position are those where postRebalance_current_allocation > 0, "
                   "with no extra regime filter. Days are UTC calendar days of the bar's timestamp. "
                   "The slope is an OLS of the per-bar excess return on that bar's forecast.",
    }
