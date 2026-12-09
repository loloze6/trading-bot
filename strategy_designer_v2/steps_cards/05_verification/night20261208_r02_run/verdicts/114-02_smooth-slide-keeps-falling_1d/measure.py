import numpy as np
import pandas as pd


def measure(bars):
    H = 14
    RAW = "debug_info.components.smooth_fall.last_history_value"
    PERIOD = 28

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): the 28-day return is negative (graded fall); expected side: short (outcome = keeps falling).
    # Raw component = 28-day return x efficiency ratio (ER >= 0), so its sign is the sign of the 28-day return.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            ret28 = close / close.shift(PERIOD) - 1.0
            # fall: raw value negative; where the raw value is not recorded, the 28-day return from prices
            fall = np.where(raw.notna(), raw < 0, np.where(ret28.notna(), ret28 < 0, False))
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & pd.Series(fall, index=df.index) & (fc < 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {
                "name": "mean of drift-removed 14-bar short-side return x |forecast|/10",
                "value": None,
                "statistic": None,
                "threshold": "t >= 2 confirms (with supporting check), t <= -2 rejects",
            },
            "supporting_check": None,
            "counts": {"negative-forecast grid cells": None, "distinct days": None},
            "decided_by": (
                "Fewer than 90% of the non-zero-forecast bars are short bars after a negative 28-day return"
                + ("" if n_active > 0 else " (no active bars at all)")
                + ", so the forecast does not do what the Fidelity's situation and side say."
            ),
            "reading": "Situation taken as a negative raw component value (sign of the 28-day return), side short, active bars = forecast not zero.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    drift = {}
    for coin, wins in bars.items():
        all_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                f = fc[p]
                if np.isfinite(f) and f < 0:
                    coin_rows.append((coin, ts.iloc[p].strftime("%Y-%m-%d"), float(f), float(r)))
        drift[coin] = float(np.mean(all_rets)) if all_rets else np.nan
        rows.extend(coin_rows)

    cells = pd.DataFrame(rows, columns=["coin", "day", "forecast", "ret"])
    if len(cells):
        cells["drift"] = cells["coin"].map(drift)
        cells = cells[np.isfinite(cells["drift"])]
        # short-side excess return (drift removed), weighted by -forecast/10
        cells["short_excess"] = -(cells["ret"] - cells["drift"])
        cells["prod"] = cells["short_excess"] * (-cells["forecast"] / 10.0)

    n_cells = int(len(cells))
    n_days = int(cells["day"].nunique()) if n_cells else 0
    counts = {"negative-forecast grid cells": n_cells, "distinct days": n_days}

    mean = None
    t = None
    if n_cells >= 2:
        x = cells["prod"].values
        m = float(np.mean(x))
        dev = pd.Series(x - m, index=cells.index).groupby(cells["day"]).sum().values
        se = float(np.sqrt(np.sum(dev ** 2)) / n_cells)
        mean = m
        t = float(m / se) if se > 0 else None
    elif n_cells == 1:
        mean = float(cells["prod"].iloc[0])

    sup_val = None
    sup_pass = None
    if n_cells >= 2:
        a = cells["forecast"].abs()
        med = float(np.median(a))
        big = cells[a > med]
        small = cells[a <= med]
        if len(big) and len(small):
            sup_val = float(big["short_excess"].mean() - small["short_excess"].mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {
        "name": "mean of drift-removed 14-bar short-side return x |forecast|/10 on negative-forecast grid cells",
        "value": mean,
        "statistic": {"name": "t of the mean, cases of one day summed", "value": t} if t is not None else None,
        "threshold": "t >= 2 with supporting check confirms; t <= -2 rejects; otherwise inconclusive",
    }
    support = {
        "name": "short-side excess return, larger |forecast| half minus smaller half",
        "value": sup_val,
        "passed": sup_pass,
    }
    reading = (
        "The cell's drift-removed return is taken in the forecast's (short) direction before multiplying by "
        "-forecast/10, so that a positive t means continuation as the confirm rule states; the drift is the coin's "
        "mean over all its 14-bar grid cells in all windows; the larger half is |forecast| strictly above the median, "
        "ties at the median go to the smaller half; a cell needs its close 14 bars later inside the window."
    )

    if n_cells < 100 or n_days < 60:
        status = "not observable"
        decided = (
            f"Minimum count not reached: {n_cells} negative-forecast grid cells (need 100) "
            f"on {n_days} distinct days (need 60)."
        )
    elif t is None:
        status = "inconclusive"
        decided = "The main measure's t could not be computed (zero standard error), which meets neither rule."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main measure's t is 2 or more and the larger-forecast half earns more on the short side than the smaller half."
    elif t >= 2:
        status = "inconclusive"
        decided = "The main measure's t is 2 or more but the supporting check fails, which decides nothing."
    elif t <= -2:
        status = "rejected"
        decided = "The main measure's t is -2 or less: smooth slides reverse in proportion to the forecast."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2, which decides nothing."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
