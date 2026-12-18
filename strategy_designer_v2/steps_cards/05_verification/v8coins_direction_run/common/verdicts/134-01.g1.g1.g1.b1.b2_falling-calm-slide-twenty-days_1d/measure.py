import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    TOL = 1e-9

    def _comp_value(cell, comp_id, key):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        if isinstance(cell, str):
            try:
                cell = json.loads(cell)
            except Exception:
                return np.nan
        if not isinstance(cell, dict):
            return np.nan
        c = cell.get(comp_id)
        if not isinstance(c, dict):
            return np.nan
        v = c.get(key)
        try:
            return float(v)
        except Exception:
            return np.nan

    def _slide_raw(df):
        flat = "debug_info.components.slide.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            return np.array(
                [_comp_value(c, "slide", "last_history_value") for c in df["debug_info.components"]],
                dtype=float,
            )
        return np.full(len(df), np.nan)

    total_active = 0
    agree_active = 0
    cases = []
    coin_means = {}

    for coin, wins in bars.items():
        grid_rets = []
        for wname, df0 in wins.items():
            if df0 is None or len(df0) == 0:
                continue
            df = df0.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(df) - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)
        coin_means[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    for coin, wins in bars.items():
        for wname, df0 in wins.items():
            if df0 is None or len(df0) == 0:
                continue
            df = df0.reset_index(drop=True)
            n = len(df)
            close_s = pd.to_numeric(df["close"], errors="coerce")
            close = close_s.to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").astype(str).to_numpy()

            r = close_s.pct_change()
            vol = r.rolling(20).std()
            r2 = r.shift(2)
            za = (r2 / vol.shift(2)).to_numpy(dtype=float)
            zb = (r2 / vol).to_numpy(dtype=float)
            zc = (r2 / vol.shift(3)).to_numpy(dtype=float)
            zs = np.vstack([za, zb, zc])
            zs[~np.isfinite(zs)] = np.nan
            all_nan = np.all(np.isnan(zs), axis=0)
            zmin = np.full(n, np.nan)
            if (~all_nan).any():
                zmin[~all_nan] = np.nanmin(zs[:, ~all_nan], axis=0)

            slide_rec = _slide_raw(df)
            slide_px = ((close_s / close_s.shift(2) - 1.0) / vol).to_numpy(dtype=float)
            slide = np.where(np.isfinite(slide_rec), slide_rec, slide_px)

            # situation check
            for t in range(n):
                if fc[t] == 0:
                    continue
                if not np.isfinite(zmin[t]):
                    continue  # fall not computable from the window's bars
                total_active += 1
                fall_ok = zmin[t] <= -2.0 + TOL
                side_ok = fc[t] < 0 and np.isfinite(slide[t]) and slide[t] < 0
                if fall_ok and side_ok:
                    agree_active += 1

            # cases: first short bet per grid cell of the horizon
            mu = coin_means.get(coin, np.nan)
            for p in range(0, n, H):
                idx = [t for t in range(p, min(p + H, n)) if fc[t] < 0]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                if not np.isfinite(mu):
                    continue
                ret = close[t + H] / close[t] - 1.0
                x = -(ret - mu)
                cases.append({
                    "day": days[t],
                    "w": abs(fc[t]),
                    "x": x,
                    "slide": slide[t],
                })

    agreement = (agree_active / total_active) if total_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("Cases are the first bar with forecast < 0 in each 20-bar grid cell of each coin-window (one case per "
               "cell, as the workflow reads cases), the coin's mean 20-bar return is taken on the same non-overlapping "
               "grid over all its windows, the day-clustered t uses per-day sums of |forecast|-weighted deviations, the "
               "supporting check splits cases by the raw slide value (deeper = more negative, middle case dropped when "
               "odd) and compares unweighted means, and the situation check recomputes the lag-2 fall from closes "
               "accepting a 20-day vol ending on the fall day or the signal day, skipping active bars where it cannot "
               "be computed; the regime is not filtered here.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(total_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars two days after a fall of "
                           "2 or more usual daily moves with a negative 2-bar slide, as the Fidelity's situation states."),
            "reading": reading,
        }

    n_cases = len(cases)
    n_days = len(set(c["day"] for c in cases))
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}
    main = {
        "name": "|forecast|-weighted mean short-side 20-bar excess move",
        "value": None,
        "statistic": None,
        "threshold": "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2",
    }
    sup = {"name": "deep-half minus shallow-half mean short-side excess move > 0", "value": None, "passed": None}

    m = None
    tstat = None
    if n_cases > 0:
        w = np.array([c["w"] for c in cases], dtype=float)
        x = np.array([c["x"] for c in cases], dtype=float)
        if w.sum() > 0:
            m = float(np.sum(w * x) / np.sum(w))
            dev = pd.Series(w * (x - m)).groupby([c["day"] for c in cases]).sum().to_numpy()
            G = len(dev)
            if G > 1:
                se = np.sqrt(np.sum(dev ** 2) * G / (G - 1)) / np.sum(w)
                tstat = float(m / se) if se > 0 else None
            main["value"] = m
            if tstat is not None:
                main["statistic"] = {"name": "t of weighted mean, cases of a day summed", "value": tstat}

        sl = np.array([c["slide"] for c in cases], dtype=float)
        ok = np.isfinite(sl)
        if ok.sum() >= 2:
            xs = x[ok]
            ss = sl[ok]
            order = np.argsort(ss, kind="mergesort")
            k = len(order) // 2
            deep = xs[order[:k]]
            shallow = xs[order[len(order) - k:]]
            diff = float(np.mean(deep) - np.mean(shallow))
            sup["value"] = diff
            sup["passed"] = bool(diff > 0)

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = (f"The plan's minimum of 30 cases over at least 20 distinct days is not reached "
                   f"({n_cases} cases over {n_days} days).")
    elif m is None or tstat is None:
        status = "inconclusive"
        decided = "The t of the weighted mean could not be computed, so neither the confirm nor the reject rule is met."
    elif m > 0 and tstat >= 2:
        if sup["passed"]:
            status = "confirmed"
            decided = "The weighted mean short-side excess move is above 0 with t >= 2 and the deep-minus-shallow check is > 0."
        else:
            status = "inconclusive"
            decided = "The main measure confirms (mean > 0, t >= 2) but the supporting deep-minus-shallow check fails."
    elif m < 0 and tstat <= -2:
        status = "rejected"
        decided = "The weighted mean short-side excess move is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the weighted mean short-side excess move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
