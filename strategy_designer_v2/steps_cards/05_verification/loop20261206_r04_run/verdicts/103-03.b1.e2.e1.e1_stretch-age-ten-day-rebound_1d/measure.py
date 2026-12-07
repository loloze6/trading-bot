import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def _parse_obj(x):
    if isinstance(x, dict):
        return x
    if isinstance(x, str):
        s = x.strip()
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


def _to_float(v):
    if v is None:
        return np.nan
    if isinstance(v, (list, tuple, np.ndarray)):
        if len(v) == 0:
            return np.nan
        v = v[-1]
    try:
        f = float(v)
    except Exception:
        return np.nan
    return f if np.isfinite(f) else np.nan


def _component_series(df, comp_id, field):
    flat = f"debug_info.components.{comp_id}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").astype(float).reset_index(drop=True)
    if "debug_info.components" in df.columns:
        out = []
        for x in df["debug_info.components"].tolist():
            d = _parse_obj(x)
            v = np.nan
            if isinstance(d, dict):
                c = d.get(comp_id)
                if isinstance(c, str):
                    c = _parse_obj(c)
                if isinstance(c, dict):
                    v = _to_float(c.get(field))
            out.append(v)
        return pd.Series(out, dtype=float)
    if "debug_info" in df.columns:
        out = []
        for x in df["debug_info"].tolist():
            d = _parse_obj(x)
            v = np.nan
            if isinstance(d, dict):
                comps = d.get("components")
                if isinstance(comps, str):
                    comps = _parse_obj(comps)
                if isinstance(comps, dict):
                    c = comps.get(comp_id)
                    if isinstance(c, dict):
                        v = _to_float(c.get(field))
            out.append(v)
        return pd.Series(out, dtype=float)
    return pd.Series([np.nan] * len(df), dtype=float)


def measure(bars):
    H = 10
    T_CONF = 2.0
    T_REJ = -2.0
    MIN_N = 30
    main_name = "Welch t of old-stretch (age>=21) minus young-stretch (age<=10) mean 10-bar return above drift"
    threshold = "confirm if t >= 2 with old mean above drift; reject if t <= -2; at least 30 old and 30 young cases"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys()):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).fillna(0.0).reset_index(drop=True)
            age = _component_series(df, "age", "last_history_value")
            trend = df["regime_trend"].astype(str).str.strip().str.lower().reset_index(drop=True)
            agit = df["regime_agitation"].astype(str).str.strip().str.lower().reset_index(drop=True)
            prepared[(coin, win)] = (close, fc, age, trend, agit)

            active = fc != 0
            situation = age.notna() & (age > 0)   # the component's own falling agitated stretch, age >= 1
            on_side = fc > 0                      # long expected (a rise)
            n_active += int(active.sum())
            n_agree += int((active & situation & on_side).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are long bars inside a "
                           f"falling agitated stretch (raw age >= 1), below the 90% required: the config does not "
                           f"trade the plan's situation on its side."),
            "reading": "The situation is read as the component's raw age being 1 or more, on the long side.",
        }

    # ---------- 2. Criterion ----------
    # Drift per coin: mean 10-bar return over the non-overlapping grid of all its windows
    coin_rets = {}
    grid_rows = []
    for (coin, win), (close, fc, age, trend, agit) in prepared.items():
        n = len(close)
        for i in range(0, n, H):
            if i + H >= n:
                break
            c0, c1 = close.iloc[i], close.iloc[i + H]
            if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                continue
            r = c1 / c0 - 1.0
            coin_rets.setdefault(coin, []).append(r)
            grid_rows.append((coin, r, trend.iloc[i], agit.iloc[i], age.iloc[i]))

    drift = {c: float(np.mean(v)) for c, v in coin_rets.items() if len(v) > 0}

    old, young = [], []
    for coin, r, tr, ag, a in grid_rows:
        if tr != "falling" or ag != "agitated":
            continue
        if not np.isfinite(a):
            continue
        score = r - drift[coin]
        if a >= 21:
            old.append(score)
        elif a <= 10:
            young.append(score)

    n_old, n_young = len(old), len(young)
    counts = {"old cases": int(n_old), "young cases": int(n_young)}
    reading = ("Cases are grid bars (0, 10, 20, ... of each window, with the bar 10 ahead in the same window) "
               "where regime_trend is 'falling' and regime_agitation is 'agitated' and the age is recorded; young "
               "means a raw age of 10 or less as written; drift is the coin's mean 10-bar return on the same grid "
               "over all its windows; the plan's 30-case minimum, when unmet, gives 'not observable'"
               + ("; with no active bar the situation check is passed by default." if agreement is None else "."))

    sit = {"agreement": (None if agreement is None else float(agreement)), "passed": True}

    old_mean = float(np.mean(old)) if n_old > 0 else None
    young_mean = float(np.mean(young)) if n_young > 0 else None
    diff = (old_mean - young_mean) if (old_mean is not None and young_mean is not None) else None

    if n_old < MIN_N or n_young < MIN_N:
        missing = []
        if n_old < MIN_N:
            missing.append(f"{n_old} old cases")
        if n_young < MIN_N:
            missing.append(f"{n_young} young cases")
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": diff, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "old cases' mean 10-bar return minus drift above 0",
                                 "value": old_mean,
                                 "passed": (None if old_mean is None else bool(old_mean > 0))},
            "counts": counts,
            "decided_by": f"The plan needs at least 30 cases in each group; there are only {' and '.join(missing)}.",
            "reading": reading,
        }

    t_stat, _ = stats.ttest_ind(np.asarray(old), np.asarray(young), equal_var=False)
    t_stat = float(t_stat) if np.isfinite(t_stat) else 0.0
    supp = bool(old_mean > 0)

    if t_stat >= T_CONF and supp:
        status = "confirmed"
        decided = f"Welch t of old minus young is {t_stat:.2f} (>= 2) and the old cases' mean is above drift."
    elif t_stat <= T_REJ:
        status = "rejected"
        decided = f"Welch t of old minus young is {t_stat:.2f} (<= -2)."
    elif t_stat >= T_CONF:
        status = "inconclusive"
        decided = f"Welch t of old minus young is {t_stat:.2f} (>= 2) but the old cases' mean is not above drift."
    else:
        status = "inconclusive"
        decided = f"Welch t of old minus young is {t_stat:.2f}, between -2 and 2."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {"name": main_name, "value": float(diff),
                         "statistic": {"name": "Welch t", "value": t_stat},
                         "threshold": threshold},
        "supporting_check": {"name": "old cases' mean 10-bar return minus drift above 0",
                             "value": old_mean, "passed": supp},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
