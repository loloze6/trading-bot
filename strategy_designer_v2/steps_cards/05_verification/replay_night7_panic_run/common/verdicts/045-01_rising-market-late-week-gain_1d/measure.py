import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    reading = (
        "The situation is read as 'the coming bar (this bar's start + 1 day, UTC) is a Friday or Saturday', "
        "i.e. a Thursday or Friday close, with a long (positive) forecast. The rising regime is left to code, as the "
        "task says. Bars with a position are rows with a non-zero, non-missing postRebalance_current_allocation. "
        "The coin's mean daily return is the mean of all in-window close-to-close returns over all its windows. "
        "The main value and its t are the mean and ordinary t of the per-day sums of excess position gains across "
        "coins. The slope is an OLS fit of the per-case excess next-day return (unweighted) on the forecast."
    )

    def _num(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        return pd.Series(np.nan, index=df.index)

    # ---------- collect rows per coin, inside windows only ----------
    frames = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            close = _num(d, "close")
            out = pd.DataFrame({
                "coin": coin,
                "window": w,
                "timestamp": ts.values,
                "close": close.values,
                "forecast": _num(d, "forecast").values,
                "pos": _num(d, "postRebalance_current_allocation").values,
            })
            out["timestamp"] = pd.to_datetime(out["timestamp"], utc=True)
            out = out.sort_values("timestamp").reset_index(drop=True)
            out["next_ret"] = out["close"].shift(-1) / out["close"] - 1.0
            coin_rows.append(out)
        if not coin_rows:
            continue
        c = pd.concat(coin_rows, ignore_index=True)
        mean_daily = c["next_ret"].dropna().mean()
        c["coin_mean"] = mean_daily
        frames.append(c)

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": True},
            "main_measure": {"name": "mean excess position gain (day sums)", "value": None,
                             "statistic": None, "threshold": "mean > 0 with t >= 2 (confirm); mean < 0 with t <= -2 (reject)"},
            "supporting_check": {"name": "slope of excess next-day return on forecast", "value": None, "passed": None},
            "counts": {"distinct days with a position": 0},
            "decided_by": "At least 100 distinct days with a position are required; the record holds none.",
            "reading": reading,
        }

    allr = pd.concat(frames, ignore_index=True)

    # ---------- situation check ----------
    next_start = allr["timestamp"] + pd.Timedelta(days=1)
    in_situation = next_start.dt.weekday.isin([4, 5])
    fc = allr["forecast"]
    active = fc.notna() & (fc != 0)
    n_active = int(active.sum())
    if n_active > 0:
        agree = int((active & in_situation & (fc > 0)).sum())
        agreement = agree / n_active
    else:
        agreement = None
    passed = True if agreement is None else bool(agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean excess position gain (day sums)", "value": None,
                             "statistic": None, "threshold": "mean > 0 with t >= 2 (confirm); mean < 0 with t <= -2 (reject)"},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": (
                f"Only {agreement:.1%} of the bars with a non-zero forecast are long bars whose coming bar is a "
                "Friday or Saturday; the plan's Fidelity requires the forecast to be long only on those bars."
            ),
            "reading": reading,
        }

    # ---------- criterion ----------
    sel = allr[(allr["pos"].notna()) & (allr["pos"] != 0) & allr["next_ret"].notna()].copy()
    sel["excess"] = sel["next_ret"] - sel["coin_mean"]
    sel["gain"] = sel["pos"] * sel["excess"]
    sel["day"] = sel["timestamp"].dt.floor("D")

    day_sums = sel.groupby("day")["gain"].sum()
    n_days = int(len(day_sums))
    n_cases = int(len(sel))

    mean_gain = float(day_sums.mean()) if n_days > 0 else None
    t_stat = None
    if n_days > 1:
        sd = float(day_sums.std(ddof=1))
        if sd > 0:
            t_stat = float(mean_gain / (sd / np.sqrt(n_days)))

    slope = None
    sl = sel[sel["forecast"].notna()]
    if len(sl) >= 3 and sl["forecast"].nunique() > 1:
        slope = float(stats.linregress(sl["forecast"].values, sl["excess"].values).slope)
    slope_passed = None if slope is None else bool(slope > 0)

    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 100 distinct days with a position"
    counts = {"distinct days with a position": n_days, "position bars (coin-days)": n_cases}

    if n_days < 100:
        status = "not observable"
        decided_by = f"Only {n_days} distinct days with a position, below the plan's minimum of 100."
    elif t_stat is None:
        status = "inconclusive"
        decided_by = "The t of the mean excess position gain could not be computed (zero dispersion), so neither rule is met."
    elif mean_gain > 0 and t_stat >= 2:
        if slope_passed:
            status = "confirmed"
            decided_by = "The mean excess position gain is above 0 with t >= 2 and the slope on the forecast is above 0."
        else:
            status = "inconclusive"
            decided_by = "A significant positive mean with a slope at or below 0 (or not computable) is inconclusive."
    elif mean_gain < 0 and t_stat <= -2:
        status = "rejected"
        decided_by = "The mean excess position gain is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided_by = "The t of the mean excess position gain lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": {
            "name": "mean excess position gain per day (position x (next-day return - coin mean), summed across coins per day)",
            "value": mean_gain,
            "statistic": None if t_stat is None else {"name": "t of the mean (day sums)", "value": t_stat},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "slope of excess next-day return on forecast",
            "value": slope,
            "passed": slope_passed,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
