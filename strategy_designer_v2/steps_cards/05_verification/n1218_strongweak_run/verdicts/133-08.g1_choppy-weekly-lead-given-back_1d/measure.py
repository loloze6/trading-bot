import json
import numpy as np
import pandas as pd


COMP_ID = "rel_gap_7d"
H = 7


def _to_dt(s):
    s = pd.Series(s)
    if pd.api.types.is_numeric_dtype(s):
        v = s.astype(float)
        med = np.nanmedian(np.abs(v.values)) if len(v) else 0
        unit = "ns" if med > 1e17 else ("us" if med > 1e14 else ("ms" if med > 1e11 else "s"))
        return pd.to_datetime(v, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True, errors="coerce")


def _parse_comp(cell, key):
    if cell is None:
        return np.nan
    if isinstance(cell, float) and np.isnan(cell):
        return np.nan
    d = cell
    if isinstance(d, str):
        try:
            d = json.loads(d)
        except Exception:
            return np.nan
    if not isinstance(d, dict):
        return np.nan
    c = d.get(COMP_ID)
    if c is None and "components" in d and isinstance(d["components"], dict):
        c = d["components"].get(COMP_ID)
    if not isinstance(c, dict):
        return np.nan
    v = c.get(key)
    try:
        return float(v)
    except Exception:
        return np.nan


def _raw_values(df):
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        raw = pd.to_numeric(df[flat], errors="coerce").values.astype(float)
    elif "debug_info.components" in df.columns:
        raw = np.array([_parse_comp(c, "last_history_value") for c in df["debug_info.components"]], dtype=float)
    else:
        raw = np.full(len(df), np.nan)
    # fallback: recompute from prices where not recorded
    close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
    others = [c for c in df.columns if c.startswith("other_close_")]
    n = len(df)
    rec = np.full(n, np.nan)
    with np.errstate(divide="ignore", invalid="ignore"):
        own = np.full(n, np.nan)
        own[H:] = np.log(close[H:] / close[:-H])
        moves = [own]
        for c in others:
            oc = pd.to_numeric(df[c], errors="coerce").values.astype(float)
            m = np.full(n, np.nan)
            m[H:] = np.log(oc[H:] / oc[:-H])
            moves.append(m)
        M = np.vstack(moves)
        avg = np.nanmean(M, axis=0) if M.shape[0] else np.full(n, np.nan)
        rec = own - avg
    raw = np.where(np.isnan(raw), rec, raw)
    return raw


def _sharpe(x):
    x = np.asarray(x, dtype=float)
    x = x[~np.isnan(x)]
    if len(x) < 2:
        return np.nan
    sd = np.std(x, ddof=1)
    if sd == 0 or np.isnan(sd):
        return np.nan
    return float(np.mean(x) / sd * np.sqrt(365))


def measure(bars):
    active_total = 0
    active_agree = 0
    cases = []          # (day, value)
    book_rows = []      # (day, book_ret, hold_ret)

    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys()):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            n = len(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            days = _to_dt(df["timestamp"]).dt.normalize().values
            raw = _raw_values(df)

            # situation check
            act = fc != 0
            active_total += int(act.sum())
            ok = act & ~np.isnan(raw) & (raw != 0) & (np.sign(fc) == -np.sign(raw))
            active_agree += int(ok.sum())

            # main measure on the grid 0, 7, 14, ...
            others = [c for c in df.columns if c.startswith("other_close_")]
            oc = {c: pd.to_numeric(df[c], errors="coerce").values.astype(float) for c in others}
            for t in range(0, n, H):
                if t + H >= n or fc[t] == 0:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                r = close[t + H] / close[t] - 1
                ors = []
                for c in others:
                    a, b = oc[c][t], oc[c][t + H]
                    if np.isfinite(a) and np.isfinite(b) and a > 0:
                        ors.append(b / a - 1)
                if not ors:
                    continue
                cases.append((days[t], (fc[t] / 10.0) * (r - float(np.mean(ors)))))

            # book on the days of its regime (choppy), before costs
            pos = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").values.astype(float)
            trend = df["regime_trend"].astype(str).values
            for t in range(n - 1):
                if trend[t] != "choppy":
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + 1]) and close[t] > 0):
                    continue
                cr = close[t + 1] / close[t] - 1
                p = pos[t] if np.isfinite(pos[t]) else 0.0
                book_rows.append((days[t], p * cr, cr))

    agreement = float(active_agree / active_total) if active_total > 0 else 0.0
    passed = active_total > 0 and agreement >= 0.9
    situation = {"agreement": agreement, "passed": bool(passed)}

    mm_name = "mean of (forecast/10) x (coin 7-bar return minus other coins' mean 7-bar return), grid bars, before costs"
    mm_threshold = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; over >= 100 cases on >= 30 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation,
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": mm_threshold},
            "supporting_check": None,
            "counts": {"active bars": int(active_total)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast have a recorded 7-day gap against the "
                           "run's coins whose sign is opposite to the forecast's (short the leader, long the laggard)."),
            "reading": "The situation check uses the component's raw value (recomputed from prices where not recorded) and ignores the regime, which code checks.",
        }

    # main measure and day-clustered t
    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "v"])
        mean = float(cdf["v"].mean())
        cdf["dev"] = cdf["v"] - mean
        dsum = cdf.groupby("day")["dev"].sum().values
        G = len(dsum)
        if G > 1:
            var = (G / (G - 1)) * float(np.sum(dsum ** 2)) / (n_cases ** 2)
            tstat = float(mean / np.sqrt(var)) if var > 0 else float("nan")
        else:
            tstat = float("nan")
    else:
        mean, tstat, G = float("nan"), float("nan"), 0

    # supporting check
    if book_rows:
        bdf = pd.DataFrame(book_rows, columns=["day", "b", "h"])
        daily = bdf.groupby("day")[["b", "h"]].mean().sort_index()
        sb, sh = _sharpe(daily["b"].values), _sharpe(daily["h"].values)
        sdiff = float(sb - sh) if np.isfinite(sb) and np.isfinite(sh) else None
    else:
        sdiff = None
    sup_pass = (sdiff is not None) and (sdiff > 0)
    supporting = {"name": "book Sharpe minus holding Sharpe on choppy coin-days, before costs",
                  "value": sdiff, "passed": bool(sup_pass) if sdiff is not None else None}

    counts = {"cases": int(n_cases), "distinct days": int(G)}

    if n_cases < 100 or G < 30:
        status = "not observable"
        decided = (f"The minimum count is not reached: {n_cases} cases (100 needed) on {G} distinct days (30 needed).")
    elif np.isfinite(tstat) and mean > 0 and tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean is above 0 with t >= 2 over at least 100 cases on at least 30 days, and the book's Sharpe beats holding's on its regime days."
    elif np.isfinite(tstat) and mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "The mean is below 0 with t <= -2 over at least 100 cases on at least 30 days: the lead carries on instead of being given back."
    elif np.isfinite(tstat) and mean > 0 and tstat >= 2:
        status = "inconclusive"
        decided = "A confirm-strength t with a failed supporting check is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": situation,
        "main_measure": {"name": mm_name,
                         "value": mean if np.isfinite(mean) else None,
                         "statistic": {"name": "t of the mean, cases of one day summed into one deviation",
                                       "value": tstat if np.isfinite(tstat) else None},
                         "threshold": mm_threshold},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are the grid bars 0,7,14,... of each window with a non-zero forecast and a bar 7 rows later in "
                    "the same window, the peers' mean uses the other coins with both closes present, the day-clustered "
                    "t uses a G/(G-1) correction, and the supporting check's book is position after the close x the "
                    "next close-to-close return on coin-days with regime_trend 'choppy', averaged over coins per day."),
    }
