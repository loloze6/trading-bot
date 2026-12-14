import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "wide_high_close"
    BAND = 2.0
    MIN_DAYS = 30

    def _parse_cell(cell):
        if cell is None:
            return None
        if isinstance(cell, float) and np.isnan(cell):
            return None
        if isinstance(cell, dict):
            return cell
        if isinstance(cell, str):
            for loader in (json.loads, ast.literal_eval):
                try:
                    v = loader(cell)
                    if isinstance(v, dict):
                        return v
                except Exception:
                    pass
        return None

    def _raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        n = len(df)
        out = np.full(n, np.nan)
        if flat in df.columns:
            out = pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        elif "debug_info.components" in df.columns:
            cells = df["debug_info.components"].tolist()
            for i, c in enumerate(cells):
                d = _parse_cell(c)
                if d is None:
                    continue
                comp = d.get(COMP)
                if isinstance(comp, dict):
                    v = comp.get("last_history_value")
                    try:
                        out[i] = float(v)
                    except Exception:
                        pass
        # Fallback where the component was not recorded: recompute from prices.
        # The sign is the sign of (close - mid-range), the 30-day std being positive.
        close = df["close"].astype(float).to_numpy()
        high = df["high"].astype(float).to_numpy()
        low = df["low"].astype(float).to_numpy()
        num = 2.0 * (close - (high + low) / 2.0) / close
        rets = pd.Series(close).pct_change()
        sd = rets.rolling(30, min_periods=30).std().to_numpy()
        recomputed = np.where(np.isfinite(sd) & (sd > 0), num / np.where(sd > 0, sd, 1.0), num)
        miss = ~np.isfinite(out)
        out[miss] = recomputed[miss]
        return out

    # ---------- coin mean daily return over all windows ----------
    coin_mu = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = df["close"].astype(float).to_numpy()
            r = c[1:] / c[:-1] - 1.0
            allr.append(r[np.isfinite(r)])
        coin_mu[coin] = float(np.mean(np.concatenate(allr))) if allr and sum(len(a) for a in allr) else np.nan

    # ---------- situation check + cases ----------
    n_active = 0
    n_agree = 0
    cases = []  # (day, forecast, unusual)
    for coin, wins in bars.items():
        mu = coin_mu.get(coin, np.nan)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = _raw_values(df)
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & (raw > 0) & (f < 0)).sum())

            close = df["close"].astype(float).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array([""] * len(df))
            ra = df["regime_agitation"].astype(str).to_numpy() if "regime_agitation" in df.columns else np.array([""] * len(df))

            side = 0
            ref = 0.0
            for i in range(len(df)):
                fi = f[i]
                s = 1 if fi > 0 else (-1 if fi < 0 else 0)
                if s == 0:
                    side = 0
                    ref = 0.0
                    continue
                if s != side:
                    side = s
                    ref = 0.0
                mag = abs(fi)
                is_bet = (mag - ref) >= BAND
                if is_bet:
                    ref = mag
                else:
                    ref = min(ref, mag)
                if not (is_bet and s == -1):
                    continue
                if not (rt[i] == "choppy" and ra[i] == "agitated"):
                    continue
                if i + 1 >= len(df) or not np.isfinite(mu):
                    continue
                r = close[i + 1] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                unusual = -(r - mu)
                cases.append((ts.iloc[i].normalize(), fi, unusual))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual move in the short direction over 1 bar (fraction)"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    sup_name = "mean unusual move of most-negative-forecast third minus least-negative third > 0"

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": {"independent case-days": 0, "cases": 0},
            "decided_by": "The forecast is never non-zero, so no case exists and fewer than 30 independent case-days are available.",
            "reading": "With no active bar the situation check cannot be computed.",
        }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are upper-half closes (raw component > 0) with a short forecast, as the plan's situation and side require.",
            "reading": "The situation is read as a close above the day's mid-range (raw component > 0) on the short side, regime excluded from this check.",
        }

    n = len(cases)
    days = sorted(set(c[0] for c in cases))
    D = len(days)
    counts = {"independent case-days": int(D), "cases": int(n)}

    mean = None
    tval = None
    if n > 0:
        x = np.array([c[2] for c in cases], dtype=float)
        mean = float(x.mean())
        if D >= 2:
            dev = pd.Series(x - mean, index=[c[0] for c in cases]).groupby(level=0).sum().to_numpy()
            var_mean = float(np.sum(dev ** 2)) / (n ** 2) * D / (D - 1)
            tval = float(mean / np.sqrt(var_mean)) if var_mean > 0 else None

    sup_val = None
    sup_pass = None
    if n >= 3:
        order = sorted(range(n), key=lambda k: (cases[k][1], cases[k][0]))
        k3 = n // 3
        most_neg = np.array([cases[k][2] for k in order[:k3]])
        least_neg = np.array([cases[k][2] for k in order[n - k3:]])
        sup_val = float(most_neg.mean() - least_neg.mean())
        sup_pass = bool(sup_val > 0)

    reading = ("Cases are short bets (forecast magnitude rising >= 2 points from its lowest short level since the last bet) "
               "on bars with regime_trend 'choppy' and regime_agitation 'agitated'; the t is cluster-by-day; the thirds use "
               "floor(n/3) cases each sorted by forecast; and a shortfall of the plan's 30 case-days is reported as 'not observable'.")

    main = {"name": main_name, "value": mean,
            "statistic": ({"name": "t with cases of one day summed", "value": tval} if tval is not None else None),
            "threshold": threshold}
    sup = {"name": sup_name, "value": sup_val, "passed": sup_pass}
    sc = {"agreement": float(agreement), "passed": True}

    if D < MIN_DAYS:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": "Fewer than the 30 independent case-days the plan requires (%d)." % D,
                "reading": reading}

    if tval is not None and mean > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            dec = "The mean unusual move is above 0 with a t of 2 or more and the supporting check passes."
        else:
            status = "inconclusive"
            dec = "The mean unusual move is above 0 with a t of 2 or more but the supporting check fails."
    elif tval is not None and mean < 0 and tval <= -2:
        status = "rejected"
        dec = "The mean unusual move is below 0 with a t of -2 or less."
    else:
        status = "inconclusive"
        dec = "The t lies between -2 and 2."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": dec, "reading": reading}
