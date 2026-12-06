import json
import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "scaled_fall"


def _component_raw(df):
    """Raw value of the scaled_fall component per bar (NaN where not recorded)."""
    n = len(df)
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(n, np.nan)
    if "debug_info.components" in df.columns:
        col = df["debug_info.components"].tolist()
        for i, v in enumerate(col):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP_ID)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    val = c.get("last_history_value")
                    try:
                        out[i] = float(val)
                    except (TypeError, ValueError):
                        pass
    return out


def _recompute_raw(close):
    """MeanAbsScaledReturnComponent(period=1, window=20, ratio): r_t / mean|r| over last 20 incl. t (inside the window)."""
    r = close.pct_change()
    base = r.abs().rolling(20, min_periods=20).mean()
    raw = r / base
    raw[base == 0] = np.nan
    return raw.to_numpy(dtype=float)


def measure(bars):
    # ---------- gather per coin ----------
    active_total = 0
    active_agree = 0
    rows = []  # (coin, timestamp, forecast, next_ret)
    coin_rets = {}

    for coin, wins in bars.items():
        all_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).to_numpy()

            # daily returns inside the window (for the coin's mean daily return)
            r = (close / close.shift(1) - 1).to_numpy()
            all_rets.append(r[1:])

            # next-day return inside the window
            nxt = (close.shift(-1) / close - 1).to_numpy()

            # situation check: a one-day fall (raw scaled return < 0), long side
            raw = _component_raw(df)
            rec = _recompute_raw(close)
            raw = np.where(np.isnan(raw), rec, raw)
            for i in range(len(df)):
                f = fc[i]
                if np.isnan(f) or f == 0:
                    continue
                active_total += 1
                if (not np.isnan(raw[i])) and raw[i] < 0 and f > 0:
                    active_agree += 1

            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(len(df)):
                if not np.isnan(fc[i]) and fc[i] > 0:
                    coin_rows.append((coin, ts.iloc[i], fc[i], nxt[i]))
        allr = np.concatenate(all_rets) if all_rets else np.array([])
        allr = allr[~np.isnan(allr)]
        coin_rets[coin] = float(np.mean(allr)) if allr.size else np.nan
        rows.extend(coin_rows)

    agreement = (active_agree / active_total) if active_total > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "t of the pooled OLS slope of next-day excess return on forecast (forecast > 0)"
    thr = "confirm: t >= 2 with top-fifth minus rest > 0; reject: t <= -2; else inconclusive"
    reading = ("The situation is a raw scaled one-day return below 0 with a positive forecast (recomputed from closes "
               "where the component is not recorded); the regression uses every bar with forecast above 0 and a next "
               "close in the same window, excess over the coin's mean daily close-to-close return over all its windows; "
               "the top fifth is the bars with forecast at or above the pooled 80th percentile of forecast; distinct days "
               "are UTC calendar dates; a minimum not reached gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"bars with forecast above 0": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are one-day falls taken long, "
                           "as the Fidelity's situation and side require (agreement %.3f)." % agreement),
            "reading": reading,
        }

    # ---------- criterion ----------
    if rows:
        d = pd.DataFrame(rows, columns=["coin", "ts", "f", "nxt"])
        d["mu"] = d["coin"].map(coin_rets)
        d["ex"] = d["nxt"] - d["mu"]
        d = d.dropna(subset=["f", "ex"])
    else:
        d = pd.DataFrame(columns=["coin", "ts", "f", "nxt", "mu", "ex"])

    n_bars = int(len(d))
    n_days = int(d["ts"].dt.floor("D").nunique()) if n_bars else 0
    counts = {"bars with forecast above 0": n_bars, "distinct days": n_days}

    slope = None
    tval = None
    if n_bars >= 3 and np.nanstd(d["f"].to_numpy(dtype=float)) > 0:
        lr = stats.linregress(d["f"].to_numpy(dtype=float), d["ex"].to_numpy(dtype=float))
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    diff = None
    if n_bars >= 2:
        q80 = float(np.quantile(d["f"].to_numpy(dtype=float), 0.8))
        top = d["ex"][d["f"] >= q80]
        rest = d["ex"][d["f"] < q80]
        if len(top) > 0 and len(rest) > 0:
            diff = float(top.mean() - rest.mean())
    check_pass = None if diff is None else bool(diff > 0)

    main = {"name": main_name, "value": tval,
            "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
            "threshold": thr}
    sup = {"name": "mean next-day excess return, top fifth by forecast minus other four fifths",
           "value": diff, "passed": check_pass}

    if n_bars < 150 or n_days < 60:
        status = "not observable"
        decided = ("The plan's minimum of 150 bars with forecast above 0 on at least 60 distinct days is not reached "
                   "(%d bars, %d days)." % (n_bars, n_days))
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and check_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-fifth minus rest difference is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-fifth minus rest difference is not above 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    main["value"] = tval
    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
