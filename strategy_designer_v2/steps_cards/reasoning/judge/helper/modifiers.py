"""The modifiers of a `modify` change (`common/change.md`): one function per modifier, a function of what is known at a
day's previous close that scales a strategy's position on a coin; its setting; its band.

Every modifier has the same signature: `fn(book, closes, setting, keys) -> K`, K a scale per (coin-day, strategy) on
`book.R`'s index and columns, 1 outside `keys` (the targeted strategies). `book` needs `R` (the record's return of the
day, NaN where the strategy has no record) and `P` (the position at the previous close), both indexed (day, coin) with
coins as "XXXUSD"; `closes` the coins' daily closes on calendar days, coins without "USD" (`portfolio_book.closes`).

Ported from the measures of 2026-12-09, their rule unchanged (each function names its source). Why none can leak, in
one sentence each, in its docstring; proven by `test_judge.py` (data from day d on changed: every scale to day d
unchanged). A daily-close simulation: approximate for the intraday strategies (their entries and exits inside the day
are not seen), as the sources said.
"""
from fractions import Fraction

import numpy as np
import pandas as pd

HALF = 0.5          # the scale a protection gives (every source: a half)
VOL_DAYS = 20       # keep_gain: the coin's daily volatility window (its source)
SLOW = 60           # fast_vol: the slow swing (its source)
Z_DAYS = 20         # stretch: the Bollinger window (its source)
SHARES = [Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)]   # change.md: the scale of a share


def _blank(book):
    return pd.DataFrame(1.0, index=book.R.index, columns=book.R.columns)


def _on_index(book, frame):
    """A (calendar day x coin without USD) frame as a vector on book.R's index (missing -> NaN)."""
    s = frame.stack(future_stack=True)
    s.index = pd.MultiIndex.from_arrays([s.index.get_level_values(0), s.index.get_level_values(1) + "USD"], names=["day", "coin"])
    return s.reindex(book.R.index).to_numpy()


# ---- keep_gain ------------------------------------------------------------------------------------------------------
def _halved_states(pos_close, C, vol, give_back):
    """Per day t (rows) and coin: True when the position held at close t is halved after that close
    (`runs/protect_keep_gain/protect_keep_gain.py`, `halved_states`, unchanged)."""
    days, coins = pos_close.index, pos_close.columns
    S = np.sign(pos_close.to_numpy())
    Cv = C.reindex(index=days, columns=coins).to_numpy()
    Vv = vol.reindex(index=days, columns=coins).to_numpy()
    n = len(coins)
    out = np.zeros(S.shape, dtype=bool)
    prev_s = np.zeros(n)
    entry = np.full(n, np.nan)
    best = np.full(n, np.nan)
    halved = np.zeros(n, dtype=bool)
    with np.errstate(invalid="ignore", divide="ignore"):
        for i in range(len(days)):
            s, c, v = S[i], Cv[i], Vv[i]
            held = s != 0
            opened = held & (s != prev_s)
            cont = held & ~opened
            entry = np.where(opened, c, np.where(held, entry, np.nan))
            gain = s * (c / entry - 1)
            known = cont & np.isfinite(gain)
            new_best = known & (gain > best)
            best = np.where(opened, 0.0, np.where(known, np.fmax(best, gain), np.where(held, best, np.nan)))
            trig = known & (best >= v) & (gain <= (1 - give_back) * best)
            halved = np.where(held, trig | (cont & halved & ~new_best), False)
            out[i] = halved
            prev_s = s
    return pd.DataFrame(out, index=days, columns=coins)


def keep_gain(book, closes, setting, keys):
    """Halve a strategy's position on a coin once it has given back `setting` (a share) of its best gain, the best gain
    being at least the coin's 20-day daily volatility; until the position ends, changes sign or makes a new best close.
    Source: `runs/protect_keep_gain/protect_keep_gain.py` (branch protect-keep-gain), `scale_frame`.
    Why it cannot leak: the state after close t reads closes to t and the position held at close t (the record's
    `prev_pos` of day t+1, decided from data to t); the scale of day d is the state after close d-1."""
    vol = closes.pct_change(fill_method=None).rolling(VOL_DAYS, min_periods=VOL_DAYS).std()
    K = _blank(book)
    for key in keys:
        Pw = book.P[key].unstack("coin").asfreq("D").fillna(0.0)
        Pw.columns = Pw.columns.str[:-3]
        pos_close = Pw.shift(-1).fillna(0.0)           # the position held at close t = prev_pos of day t+1
        h = _halved_states(pos_close, closes, vol, float(setting))
        k = pd.DataFrame(np.where(h.shift(1, fill_value=False), HALF, 1.0), index=h.index, columns=h.columns)
        v = _on_index(book, k)
        K[key] = np.where(np.isnan(v), 1.0, v)
    return K


# ---- own_results ----------------------------------------------------------------------------------------------------
def own_results(book, closes, setting, keys):
    """Halve every position of a strategy while its own result over its last `setting` days (the sum of its daily
    record returns, all its coins) is below 0; not defined (scale 1) before its `setting`-th day.
    Source: `runs/protect_own_results_strategy/protect_own_results_strategy.py` (branch protect-own-results-strategy).
    Why it cannot leak: the result of day d sums the record returns of days d-N to d-1, each realised at a close at or
    before day d-1's close."""
    n = int(setting)
    K = _blank(book)
    day_ix = book.R.index.get_level_values("day")
    for key in keys:
        r = book.R[key]
        first = r.dropna().index.get_level_values("day").min()
        daily = r.fillna(0.0).groupby(level="day").sum()
        daily = daily[daily.index >= first].asfreq("D").fillna(0.0)
        recent = daily.rolling(n, min_periods=n).sum().shift(1)          # days d-N .. d-1
        halved = (recent < 0).where(recent.notna())
        K[key] = np.where((halved.reindex(day_ix) == 1).to_numpy(), HALF, 1.0)
    return K


# ---- fast_vol -------------------------------------------------------------------------------------------------------
def fast_vol(book, closes, setting, keys):
    """Scale every position on a coin by swing 60 ÷ max(swing N, swing 60), the swings being the standard deviations of
    the coin's daily returns over the last N (the setting) and 60 days; 1 when either is missing.
    Source: `runs/protect_fast_vol/protect_fast_vol.py` (branch protect-fast-vol), `factor` and `as_K`.
    Why it cannot leak: both swings are computed on returns to day d-1's close (shifted one day)."""
    n = int(setting)
    r1 = closes.pct_change(fill_method=None)
    sf = r1.rolling(n, min_periods=n).std().shift(1)
    ss = r1.rolling(SLOW, min_periods=SLOW).std().shift(1)
    f = (ss / np.maximum(sf, ss)).where(sf.notna() & ss.notna()).fillna(1.0).clip(upper=1.0)
    v = _on_index(book, f)
    v = np.where(np.isnan(v), 1.0, v)
    K = _blank(book)
    for key in keys:
        K[key] = v
    return K


# ---- stretch --------------------------------------------------------------------------------------------------------
def stretch(book, closes, setting, keys):
    """Halve a position while its coin is stretched in the position's direction: long and z above +setting, short and
    z below -setting, z = (close - mean of the last 20 closes) ÷ their population standard deviation.
    Source: `runs/protect_stretch/protect_stretch.py` (branch protect-stretch), `stretch` and `scale_frame`.
    Why it cannot leak: z of day d is computed on closes to day d-1 (shifted one day); the position read is the one
    held at that close (`prev_pos` of day d)."""
    level = float(setting)
    mean = closes.rolling(Z_DAYS, min_periods=Z_DAYS).mean()
    std = closes.rolling(Z_DAYS, min_periods=Z_DAYS).std(ddof=0)
    z = _on_index(book, ((closes - mean) / std.replace(0, np.nan)).shift(1))
    up, down = (z > level)[:, None], (z < -level)[:, None]
    acts = ((book.P > 0) & up) | ((book.P < 0) & down)
    acts &= book.R.notna()
    K = _blank(book)
    for key in keys:
        K[key] = np.where(acts[key].to_numpy(), HALF, 1.0)
    return K


# ---- the registry and the band --------------------------------------------------------------------------------------
MODIFIERS = {
    "keep_gain": {"fn": keep_gain, "setting": 0.5, "kind": "share"},
    "own_results": {"fn": own_results, "setting": 60, "kind": "length"},
    "fast_vol": {"fn": fast_vol, "setting": 10, "kind": "length"},
    "stretch": {"fn": stretch, "setting": 2.0, "kind": "threshold"},
}

RULES = {
    "length": "a length: 2/3, 1 and 3/2 of the setting, rounded to whole days (change.md)",
    "share": "a share: the setting and one step either side on the scale 1/3, 1/2, 2/3 (change.md)",
    "threshold": "a threshold on a standardized measure: the setting and a quarter of a standard deviation either side (change.md)",
}


def band(kind, setting):
    """The settings judged for a setting of this kind (fixed before any reading)."""
    if kind == "length":
        return sorted({int(round(setting * 2 / 3)), int(round(setting)), int(round(setting * 3 / 2))})
    if kind == "share":
        f = Fraction(setting).limit_denominator(12)
        if f not in SHARES:
            raise ValueError(f"a share's setting must be on the scale 1/3, 1/2, 2/3: {setting}")
        i = SHARES.index(f)
        return [float(x) for x in SHARES[max(i - 1, 0): i + 2]]
    if kind == "threshold":
        return [round(setting - 0.25, 4), float(setting), round(setting + 0.25, 4)]
    raise ValueError(kind)
