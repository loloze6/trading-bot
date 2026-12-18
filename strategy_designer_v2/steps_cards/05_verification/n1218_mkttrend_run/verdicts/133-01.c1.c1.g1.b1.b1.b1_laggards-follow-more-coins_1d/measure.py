import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                try:
                    import ast
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def component(df, cid, field="last_history_value"):
        flat = "debug_info.components.%s.%s" % (cid, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse(v)
                if isinstance(d, dict) and isinstance(d.get(cid), dict):
                    x = d[cid].get(field)
                    try:
                        out[i] = float(x)
                    except Exception:
                        pass
        return out

    def other_closes(df):
        cols = [c for c in df.columns if c.startswith("other_close_")]
        if not cols:
            return np.empty((len(df), 0))
        return np.column_stack([pd.to_numeric(df[c], errors="coerce").to_numpy(dtype=float) for c in cols])

    agree_n = 0
    active_n = 0
    case_rows = []   # coin, day, fwd_ret, sign, supp_raw

    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            n = len(df)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").astype(str).to_numpy()
            oc = other_closes(df)

            # market 3-bar move: recorded raw value where present, else recomputed from other coins
            with np.errstate(divide="ignore", invalid="ignore"):
                if oc.shape[1] > 0:
                    olr = np.full_like(oc, np.nan)
                    olr[1:] = np.log(oc[1:] / oc[:-1])
                    cnt = np.sum(~np.isnan(olr), axis=1)
                    mean_lr = np.where(cnt > 0, np.nansum(olr, axis=1) / np.maximum(cnt, 1), np.nan)
                else:
                    mean_lr = np.full(n, np.nan)
            mkt_re = pd.Series(mean_lr).rolling(H, min_periods=H).sum().to_numpy()
            mkt_rec = component(df, "market_move", "last_history_value")
            mkt = np.where(np.isfinite(mkt_rec), mkt_rec, mkt_re)

            coin_lr3 = np.full(n, np.nan)
            with np.errstate(divide="ignore", invalid="ignore"):
                coin_lr3[H:] = np.log(close[H:] / close[:-H])
            gap = coin_lr3 - mkt

            # situation check
            for i in range(n):
                if fc[i] == 0 or not np.isfinite(fc[i]):
                    continue
                if not (np.isfinite(mkt[i]) and np.isfinite(gap[i])):
                    continue
                active_n += 1
                if (mkt[i] > 0 and gap[i] < 0 and fc[i] > 0) or (mkt[i] < 0 and gap[i] > 0 and fc[i] < 0):
                    agree_n += 1

            # non-overlapping grid
            for i in range(0, n - H, H):
                j = i + H
                if not (np.isfinite(close[i]) and np.isfinite(close[j]) and close[i] > 0):
                    continue
                r = close[j] / close[i] - 1.0
                coin_grid_rets.append(r)
                if fc[i] != 0 and np.isfinite(fc[i]):
                    s = float(np.sign(fc[i]))
                    supp = np.nan
                    if oc.shape[1] > 0 and close[j] > 0:
                        with np.errstate(divide="ignore", invalid="ignore"):
                            olm = np.log(oc[j] / oc[i])
                        olm = olm[np.isfinite(olm)]
                        if olm.size > 0:
                            supp = (np.log(close[j] / close[i]) - olm.mean()) * s
                    coin_cases.append((days[i], r, s, supp))
        if coin_grid_rets:
            drift = float(np.mean(coin_grid_rets))
            for d, r, s, supp in coin_cases:
                case_rows.append((coin, d, (r - drift) * s, supp))

    agreement = (agree_n / active_n) if active_n > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean signed 3-bar forward return minus coin's holding mean, on nonzero-forecast grid bars"
    thr = "confirm: mean > 0 with t >= 2 (and supporting mean > 0); reject: mean < 0 with t <= -2"
    reading = ("Coins' 3-bar moves are log moves within a window (bars without 3 prior bars in the window are left out of "
               "the situation check), the market move is the recorded market_move raw value (else the summed mean log move "
               "of the other_close coins), the t clusters cases by UTC day (day sums of deviations, D/(D-1) correction), "
               "and the plan's 'fewer than 100 cases or 50 days' is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(active_n)},
            "decided_by": ("Only %.1f%% of active bars have the market's 3-day move and the coin's gap of opposite signs "
                           "with the forecast on the market's side, below the 90%% the plan's situation needs."
                           % (100 * agreement)),
            "reading": reading,
        }

    vals = np.array([c[2] for c in case_rows], dtype=float)
    dayk = np.array([c[1] for c in case_rows], dtype=object)
    ok = np.isfinite(vals)
    vals, dayk = vals[ok], dayk[ok]
    n_cases = int(vals.size)
    n_days = int(len(set(dayk.tolist()))) if n_cases else 0

    mean = float(vals.mean()) if n_cases else None
    tstat = None
    if n_cases >= 2 and n_days >= 2:
        dev = pd.Series(vals - mean).groupby(pd.Series(dayk)).sum().to_numpy()
        var = (n_days / (n_days - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            tstat = float(mean / se)

    supp = np.array([c[3] for c in case_rows], dtype=float)
    supp = supp[np.isfinite(supp)]
    supp_mean = float(supp.mean()) if supp.size else None
    supp_pass = (supp_mean > 0) if supp_mean is not None else None

    counts = {"cases": n_cases, "distinct days": n_days}
    main = {"name": main_name, "value": mean,
            "statistic": ({"name": "t of the mean, same-day cases summed", "value": tstat} if tstat is not None else None),
            "threshold": thr}
    sc = {"name": "mean signed 3-bar log move of coin minus other coins' average", "value": supp_mean,
          "passed": supp_pass}

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = "The plan's minimum of 100 cases on at least 50 distinct days is not reached (%d cases, %d days)." % (n_cases, n_days)
    elif tstat is None:
        status = "inconclusive"
        decided = "The main t cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and tstat >= 2:
        if supp_pass:
            status = "confirmed"
            decided = "The main mean is above 0 with t >= 2 and the supporting check's mean is above 0."
        else:
            status = "inconclusive"
            decided = "The main t is >= 2 but the supporting check's mean is 0 or below (or missing)."
    elif mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "The main mean is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The main t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": sc,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
