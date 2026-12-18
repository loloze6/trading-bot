import json
import ast
import numpy as np
import pandas as pd


def _parse_components(val):
    if val is None:
        return None
    if isinstance(val, float) and np.isnan(val):
        return None
    if isinstance(val, dict):
        return val
    if isinstance(val, str):
        s = val.strip()
        if not s:
            return None
        try:
            return json.loads(s)
        except Exception:
            try:
                return ast.literal_eval(s)
            except Exception:
                return None
    return None


def _raw_market_move(df):
    """Raw value of the component `market_move` (last_history_value) per bar, NaN where not recorded."""
    n = len(df)
    col = "debug_info.components.market_move.last_history_value"
    if col in df.columns:
        return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
    out = np.full(n, np.nan)
    if "debug_info.components" in df.columns:
        vals = df["debug_info.components"].tolist()
        for i, v in enumerate(vals):
            d = _parse_components(v)
            if not isinstance(d, dict):
                continue
            comp = d.get("market_move")
            if isinstance(comp, str):
                comp = _parse_components(comp)
            if isinstance(comp, dict):
                x = comp.get("last_history_value")
                try:
                    out[i] = float(x)
                except Exception:
                    pass
    return out


def _recomputed_market_move(df, period=3):
    """Fallback from prices: sum of the last `period` daily average log moves of the run's coins (coin included)."""
    cols = ["close"] + [c for c in df.columns if c.startswith("other_close_")]
    lr = []
    for c in cols:
        p = pd.to_numeric(df[c], errors="coerce").astype(float)
        p = p.where(p > 0)
        lr.append(np.log(p / p.shift(1)))
    m = pd.concat(lr, axis=1).mean(axis=1, skipna=True)
    return m.rolling(period, min_periods=period).sum().to_numpy(dtype=float)


def measure(bars):
    H = 3
    reading = ("Situation check: an active bar agrees when the recorded raw market_move (recomputed from the "
               "closes where not recorded) is nonzero with the forecast's sign; cases are bars at grid positions "
               "0,3,6,... of each window with regime_trend 'rising', nonzero forecast and a forward 3-bar return "
               "inside the window; the coin's mean 3-bar return is over its non-overlapping grid returns in all "
               "windows; grid days are UTC dates of the case bars; thirds are floor(n/3) cases at each end of the "
               "|forecast| ordering (ties broken by time then coin); fewer than 30 days with cases is 'not observable'.")

    total_active = 0
    agree = 0
    case_rows = []

    for coin in sorted(bars.keys()):
        wins = bars[coin]
        # coin's mean 3-bar return over all its windows (non-overlapping grid)
        grid_rets = []
        prepared = {}
        for w in sorted(wins.keys(), key=lambda k: (len(str(k)), str(k))):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            fwd = np.full(n, np.nan)
            if n > H:
                fwd[: n - H] = close[H:] / close[: n - H] - 1.0
            grid = np.arange(0, n, H)
            g = fwd[grid]
            grid_rets.extend(g[np.isfinite(g)].tolist())
            prepared[w] = (df, fwd, grid)
        mu = float(np.mean(grid_rets)) if len(grid_rets) > 0 else np.nan

        for w, (df, fwd, grid) in prepared.items():
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_market_move(df)
            if np.any(~np.isfinite(raw)):
                rec = _recomputed_market_move(df, 3)
                raw = np.where(np.isfinite(raw), raw, rec)
            active = np.isfinite(fc) & (fc != 0)
            total_active += int(active.sum())
            ok = active & np.isfinite(raw) & (raw != 0) & (np.sign(raw) == np.sign(fc))
            agree += int(ok.sum())

            trend = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array([""] * len(df))
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in grid:
                f = fc[i]
                r = fwd[i]
                if not (np.isfinite(f) and f != 0 and np.isfinite(r) and np.isfinite(mu)):
                    continue
                if trend[i] != "rising":
                    continue
                ex = r - mu
                case_rows.append({
                    "coin": coin,
                    "ts": ts.iloc[i],
                    "day": ts.iloc[i].normalize(),
                    "f": float(f),
                    "ex": float(ex),
                    "contrib": float(f / 10.0 * ex),
                    "signed_ex": float(np.sign(f) * ex),
                })

    if total_active > 0:
        agreement = agree / total_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True

    threshold_txt = "confirm: t >= 2 over at least 30 independent days with the supporting check passed; reject: t <= -2 over at least 30 days"
    mm_name = "t of the mean of per-day sums of (forecast/10) x (3-bar forward return minus coin's mean 3-bar return)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"independent days": None, "cases": None},
            "decided_by": ("Fewer than 90% of the active bars have a forecast whose sign follows the sign of the "
                           "market's 3-day move (market_move), as the Fidelity's situation and side require."),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows)
    n_cases = int(len(cases))
    if n_cases > 0:
        day_sums = cases.groupby("day")["contrib"].sum()
        n_days = int(len(day_sums))
        mean_ds = float(day_sums.mean())
        if n_days >= 2:
            sd = float(day_sums.std(ddof=1))
            t = float(mean_ds / (sd / np.sqrt(n_days))) if sd > 0 else None
        else:
            t = None
    else:
        n_days = 0
        mean_ds = None
        t = None

    # supporting check
    sc_val = None
    sc_pass = None
    if n_cases >= 3:
        c = cases.assign(absf=cases["f"].abs()).sort_values(
            ["absf", "ts", "coin"], kind="mergesort").reset_index(drop=True)
        k = n_cases // 3
        small = float(c["signed_ex"].iloc[:k].mean())
        large = float(c["signed_ex"].iloc[n_cases - k:].mean())
        sc_val = large - small
        sc_pass = bool(large > small)

    counts = {"independent days": n_days, "cases": n_cases}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} independent grid days with cases, below the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed (no spread in the day sums), so it meets neither the confirm nor the reject rule."
    elif t >= 2 and sc_pass:
        status = "confirmed"
        decided = "The main measure's t is 2 or more over at least 30 independent days and the supporting check passes."
    elif t <= -2:
        status = "rejected"
        decided = "The main measure's t is -2 or less over at least 30 independent days."
    elif t >= 2:
        status = "inconclusive"
        decided = "The t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": mm_name,
            "value": mean_ds,
            "statistic": None if t is None else {"name": "t of the mean of day sums", "value": t},
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "largest third by |forecast| minus smallest third, mean forecast-signed excess 3-bar return",
            "value": sc_val,
            "passed": sc_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
