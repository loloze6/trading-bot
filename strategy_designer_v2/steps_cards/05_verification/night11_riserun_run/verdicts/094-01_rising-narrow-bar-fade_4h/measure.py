import numpy as np
import pandas as pd


def measure(bars):
    H = 6
    RAW = "debug_info.components.narrow.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            reg = df["regime"].astype(str) if "regime" in df.columns else pd.Series("", index=df.index)
            # Rising profile: the veto (360-bar price evolution <= 10 -> chop) did not fire, so regime is the
            # strategy regime "unknown", where `narrow` is recorded.
            in_profile = (reg == "unknown") & raw.notna()
            # Narrower than usual: compression raw value > 0. Expected side: short.
            situation = in_profile & (raw > 0)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed_sit = True if n_active == 0 else (agreement >= 0.90)

    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are in-profile bars narrower than "
                           "their 84-bar mean range (compression > 0) with a short forecast, as the Fidelity requires."),
            "reading": "Rising profile taken as regime 'unknown' with `narrow` recorded; narrow bar as raw compression > 0; side short.",
        }

    # ---------- 2. Criterion ----------
    # Drift: coin's mean non-overlapping 6-bar return over all its windows.
    rows = []
    drift = {}
    for coin, wins in bars.items():
        all_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            grid = np.arange(0, n - H, H)
            fwd = close[grid + H] / close[grid] - 1.0
            all_rets.extend([r for r in fwd if np.isfinite(r)])
            per_win.append((d, grid, fwd))
        if len(all_rets) == 0:
            continue
        drift[coin] = float(np.mean(all_rets))
        for d, grid, fwd in per_win:
            if RAW not in d.columns:
                continue
            raw = pd.to_numeric(d[RAW], errors="coerce").values[grid]
            fc = pd.to_numeric(d["forecast"], errors="coerce").values[grid]
            ts = pd.to_datetime(d["timestamp"], utc=True).values[grid]
            for i in range(len(grid)):
                if np.isfinite(raw[i]) and np.isfinite(fc[i]) and np.isfinite(fwd[i]):
                    rows.append((coin, pd.Timestamp(ts[i]).floor("D"), fc[i], fwd[i] - drift[coin]))

    data = pd.DataFrame(rows, columns=["coin", "day", "forecast", "excess"])
    neg = data[data["forecast"] < 0]
    n_neg = int(len(neg))
    n_neg_coins = int(neg["coin"].nunique()) if n_neg else 0
    n_grid = int(len(data))

    # Slope with day-clustered t
    slope, t_slope = None, None
    if n_grid >= 3 and data["forecast"].nunique() > 1:
        X = np.column_stack([np.ones(n_grid), data["forecast"].values])
        y = data["excess"].values
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        resid = y - X @ beta
        meat = np.zeros((2, 2))
        groups = data["day"].values
        codes = pd.factorize(groups)[0]
        G = codes.max() + 1
        for g in range(G):
            m = codes == g
            s = X[m].T @ resid[m]
            meat += np.outer(s, s)
        k = 2
        corr = (G / (G - 1)) * ((n_grid - 1) / (n_grid - k)) if G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t_slope = float(beta[1] / se) if np.isfinite(se) and se > 0 else None

    mean_neg, t_neg = None, None
    if n_neg >= 1:
        mean_neg = float(neg["excess"].mean())
        if n_neg >= 2:
            sd = neg["excess"].std(ddof=1)
            t_neg = float(mean_neg / (sd / np.sqrt(n_neg))) if sd > 0 else None
    support_pass = (mean_neg < 0) if mean_neg is not None else None

    counts = {"grid bars with forecast < 0": n_neg,
              "coins with grid bars with forecast < 0": n_neg_coins,
              "in-profile grid bars": n_grid,
              "days clustered": int(data["day"].nunique()) if n_grid else 0}

    if n_neg < 100 or n_neg_coins < 5:
        status = "not observable"
        decided = (f"The plan's minimum of 100 grid bars with forecast < 0 on at least 5 coins is not reached "
                   f"({n_neg} bars on {n_neg_coins} coins).")
    elif t_slope is not None and t_slope <= -2:
        status = "rejected"
        decided = "Reject: the slope's day-clustered t is -2 or less."
    elif mean_neg is not None and t_neg is not None and mean_neg > 0 and t_neg >= 2:
        status = "rejected"
        decided = "Reject: the mean excess 6-bar return on forecast < 0 grid bars is above 0 with a t of 2 or more."
    elif t_slope is not None and t_slope >= 2 and support_pass:
        status = "confirmed"
        decided = "Confirm: the slope's t is 2 or more and the mean excess return on forecast < 0 grid bars is below 0."
    else:
        status = "inconclusive"
        if t_slope is not None and t_slope >= 2:
            decided = "Inconclusive: the slope's t is 2 or more but the supporting check fails."
        else:
            decided = "Inconclusive: the slope's t is between -2 and 2 and no reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": "pooled OLS slope of 6-bar excess return on forecast (in-profile grid bars)",
            "value": slope,
            "statistic": ({"name": "day-clustered t", "value": t_slope} if t_slope is not None else None),
            "threshold": "confirm if t >= 2 (with supporting check); reject if t <= -2",
        },
        "supporting_check": {
            "name": "mean excess 6-bar return on forecast < 0 grid bars below 0",
            "value": mean_neg,
            "passed": (bool(support_pass) if support_pass is not None else None),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("Rising profile read as regime 'unknown' with `narrow` recorded and narrowness as raw compression > 0; "
                    "drift is the coin's mean 6-bar return on the 0,6,12,... grid of all its windows; the minimum is read as "
                    "at least 100 forecast < 0 grid bars in total spread over at least 5 distinct coins; the reject's t is the "
                    "ordinary t of the mean over those bars."),
    }
