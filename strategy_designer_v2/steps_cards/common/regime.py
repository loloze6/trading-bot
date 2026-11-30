"""The regime of a coin at each bar (common/regime.md): one shared calculation, read by step 3 (the vetoes it builds),
the regime map, the boxes, and step 4's regime measures.

The rule (daily bars): a state counts once it has held 20 days in a row.
- The trend: the close above its 200-day mean for the last 20 days in a row = rising; below = falling; else choppy.
- The agitation: the 90-day swing (the standard deviation of one-day returns) above its past year's median for the
  last 20 days in a row = agitated; at or under it = calm; else unknown.
- Unknown when the history is short: 220 days for the trend, 475 for the agitation.
Lengths are in days; on another bar size they are multiplied by the bars per day (carried over from the legacy
market profile; the operator decides other bar sizes later).

Why this cannot leak: a bar's states use closes up to that bar's close only (rolling windows ending at the bar; the
past year's median is that of the year ending at the bar).
"""
import re

import numpy as np
import pandas as pd

TREND_DAYS = {"mean": 200, "hold": 20}                   # the 200-day mean; a side held 20 days
AGITATION_DAYS = {"swing": 90, "year": 365, "hold": 20}  # the 90-day swing against the past year's; held 20 days
TRENDS = ("rising", "choppy", "falling")
AGITATIONS = ("calm", "agitated")
REGIMES = tuple(f"{t} {a}" for t in TRENDS for a in AGITATIONS)   # the six combined regimes
UNKNOWN = "unknown"


def regime_name(text):
    """An idea's regime from a line such as "falling, agitated", "Choppy market" or "calm": its trend, its agitation,
    or both (trend first); None when the line names none ("none", empty) or names two trends or two agitations."""
    words = re.findall(r"[a-z]+", (text or "").lower())
    t = [w for w in words if w in TRENDS]
    a = [w for w in words if w in AGITATIONS]
    if len(t) > 1 or len(a) > 1 or not (t or a):
        return None
    return " ".join(t + a)


def side_age(side, known, hold):
    """The signed number of bars in a row the side (True: above, False: under) has held, bar t included, capped at
    `hold`: +n above, -n under. NaN until `hold` bars in a row are known (the run counts known bars only)."""
    side = side.where(known)
    run = side.groupby((side != side.shift()).cumsum()).cumcount() + 1
    age = np.minimum(run, hold) * np.where(side == True, 1, -1)   # noqa: E712  (side holds True, False or NaN)
    known_run = known.astype(int).groupby((~known).cumsum()).cumsum()
    return pd.Series(age, index=side.index, dtype=float).where(known & (known_run >= hold))


def trend_age(close, per_day=1):
    """The close's age above (+) or under (-) its 200-day mean, capped at 20 days (in bars): the twin of the bot's
    MovingAverageAgeComponent (period 200 days, max_bars 20 days)."""
    n, hold = TREND_DAYS["mean"] * per_day, TREND_DAYS["hold"] * per_day
    mean = close.rolling(n).mean()
    age = side_age(close > mean, mean.notna(), hold)
    return age.where(np.arange(len(close)) >= n + hold - 1)    # known from bar 220, as the bot's component


def swing_rank(close, per_day=1):
    """The share of the past year's swings (the 90-day swing at the bar and the 365 days before it) at or under the
    swing at the bar; above 0.5 = above the past year's median. One-day returns as the bot reads them: the close's
    change divided by the current close."""
    ret = close.diff() / close
    swing = ret.rolling(AGITATION_DAYS["swing"] * per_day).std()
    return swing.rolling(AGITATION_DAYS["year"] * per_day + 1).apply(lambda w: (w <= w[-1]).mean(), raw=True)


def agitation_age(close, per_day=1):
    """The swing's age above (+) or at-or-under (-) its past year's median, capped at 20 days (in bars): the twin of
    the bot's VolatilityMedianAgeComponent (vol_period 90 days, lookback_period 365 days, max_bars 20 days)."""
    rank = swing_rank(close, per_day)
    return side_age(rank > 0.5, rank.notna(), AGITATION_DAYS["hold"] * per_day)


def state(age, hold, up, down, between):
    """A state from an age: `up` at +hold, `down` at -hold, `between` otherwise, unknown when the age is."""
    s = pd.Series(between, index=age.index, dtype=object)
    s[age >= hold] = up
    s[age <= -hold] = down
    return s.where(age.notna(), UNKNOWN)


def coin_regime(close, per_day=1):
    """Each bar's regime of one coin from its closes: a DataFrame of `trend` (rising, falling, choppy, unknown),
    `agitation` (agitated, calm, unknown) and `regime` (one of the six combined regimes, or unknown when either
    element is unknown)."""
    close = close.astype(float)
    trend = state(trend_age(close, per_day), TREND_DAYS["hold"] * per_day, "rising", "falling", "choppy")
    agit = state(agitation_age(close, per_day), AGITATION_DAYS["hold"] * per_day, "agitated", "calm", UNKNOWN)
    both = (trend + " " + agit).where((trend != UNKNOWN) & (agit != UNKNOWN), UNKNOWN)
    return pd.DataFrame({"trend": trend, "agitation": agit, "regime": both})


def in_regime(states, name):
    """Whether each bar is in an idea's regime `name` (its trend, its agitation, or both), from coin_regime's frame;
    every bar when the idea names none."""
    name = regime_name(name)
    if not name:
        return pd.Series(True, index=states.index)
    ok = pd.Series(True, index=states.index)
    for w in name.split():
        ok &= states["trend" if w in TRENDS else "agitation"] == w
    return ok


def vetoes(name, per_day=1):
    """The conditions a bar must meet to be in an idea's regime, on the two ages (in bars), as step 3 writes them:
    [(component id, [(op, value), ...])]. The trend on `regime_trend` (MovingAverageAgeComponent), the agitation on
    `regime_agitation` (VolatilityMedianAgeComponent)."""
    th, ah = TREND_DAYS["hold"] * per_day, AGITATION_DAYS["hold"] * per_day
    trend = {"rising": [("gte", th)], "falling": [("lte", -th)], "choppy": [("gt", -th), ("lt", th)]}
    agit = {"agitated": [("gte", ah)], "calm": [("lte", -ah)]}
    name = regime_name(name) or ""
    return [("regime_trend", trend[w]) for w in name.split() if w in trend] \
        + [("regime_agitation", agit[w]) for w in name.split() if w in agit]


def components(per_day=1):
    """The regime detector's two components (bot classes and settings in bars), by id."""
    pre = "strategies.strategy_components."
    return {"regime_trend": {"id": "regime_trend", "class": pre + "MovingAverageAgeComponent",
                             "params": {"period": TREND_DAYS["mean"] * per_day, "max_bars": TREND_DAYS["hold"] * per_day}},
            "regime_agitation": {"id": "regime_agitation", "class": pre + "VolatilityMedianAgeComponent",
                                 "params": {"vol_period": AGITATION_DAYS["swing"] * per_day,
                                            "lookback_period": AGITATION_DAYS["year"] * per_day,
                                            "max_bars": AGITATION_DAYS["hold"] * per_day}}}


def history_bars(name, per_day=1):
    """The bars of history the regime an idea names needs before it is known (0 for none)."""
    name = regime_name(name) or ""
    need = [0]
    if any(w in TRENDS for w in name.split()):
        need.append((TREND_DAYS["mean"] + TREND_DAYS["hold"]) * per_day)
    if any(w in AGITATIONS for w in name.split()):
        need.append((AGITATION_DAYS["swing"] + 1 + AGITATION_DAYS["year"] + AGITATION_DAYS["hold"] - 1) * per_day)
    return max(need)


# A regime's measures after a backtest (common/regime.md, "A regime's measures"): one shared calculation, written by
# step 4 into each backtest's summary (run.md, and regime_measures.json beside it). Read on the record's coin-days (the
# position at each day's close, as the boxes read them) and each coin's daily regime that day; no gate, no verdict.
# Why this cannot leak: it reads a finished record after the fact; each day's regime uses closes up to that day.
ELEMENTS = {"trend": TRENDS + (UNKNOWN,), "agitation": AGITATIONS + (UNKNOWN,), "regime": REGIMES + (UNKNOWN,)}


def daily_regime(coin, data):
    """A coin's daily regime (coin_regime on its daily closes), by day; `coin` as a record names it (e.g. ETHUSD)."""
    from pathlib import Path
    d = pd.read_csv(Path(data) / f"kraken_{coin}_1d.csv", usecols=["timestamp", "close"])
    d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    return coin_regime(d.drop_duplicates("day").set_index("day").close)


def record_measures(record, data):
    """The regime's measures of one backtest record, or None when it holds no bars: per element (the trend, the
    agitation, the combined regime) and state, the share of coin-days, the periods (number, median and mean length in
    days, cut at the windows' edges), and the strategy's days in a position and mean return a day there; per element,
    the false changes (a change followed by a change back within the rule's 20 days)."""
    from lib import coin_days
    b = coin_days(record)
    if b is None or b.empty:
        return None
    for el in ELEMENTS:
        b[el] = UNKNOWN
    for coin, g in b.groupby("coin"):
        st = daily_regime(coin, data).reindex(g.day.values)
        for el in ELEMENTS:
            b.loc[g.index, el] = st[el].fillna(UNKNOWN).values
    b = b.sort_values(["coin", "window", "day"]).reset_index(drop=True)
    b["next_return"] = b.groupby(["coin", "window"]).value.shift(-1) / b.value - 1
    held = b.position.abs() > 1e-9
    out = {"coin_days": len(b), "days_in_position": int(held.sum()), "elements": {}}
    hold = TREND_DAYS["hold"]
    for el, states in ELEMENTS.items():
        spells = []
        for _, g in b.groupby(["coin", "window"]):
            run = (g[el] != g[el].shift()).cumsum()
            sp = g.groupby(run)[el].agg(["first", "size"]).rename(columns={"first": "state", "size": "days"})
            spells.append(sp.reset_index(drop=True))
        changes = false = 0
        for sp in spells:
            changes += max(len(sp) - 1, 0)
            for i in range(len(sp) - 2):
                false += sp.days[i + 1] <= hold and sp.state[i + 2] == sp.state[i]
        sp = pd.concat(spells, ignore_index=True)
        rows = {}
        for s in states:
            x, h = sp[sp.state == s].days, held & (b[el] == s)
            rows[s] = {"share": round(float((b[el] == s).mean()), 4), "periods": int(len(x)),
                       "median_days": float(x.median()) if len(x) else None, "mean_days": round(float(x.mean()), 1) if len(x) else None,
                       "days_in_position": int(h.sum()),
                       "mean_return_a_day": round(float(b.next_return[h].mean()), 6) if h.any() and b.next_return[h].notna().any() else None}
        out["elements"][el] = {"states": rows, "changes": int(changes), "false_changes": int(false),
                               "false_change_share": round(false / changes, 4) if changes else None}
    return out


def pct(x, digits=1):
    return "-" if x is None else f"{100 * x:.{digits}f} %"


def measures_md(m):
    """The measures as run.md's section."""
    parts = ["## The regime (common/regime.md, A regime's measures)\n\n"
             f"{m['coin_days']} coin-days, {m['days_in_position']} in a position. Periods are cut at the windows' edges.\n"]
    for el, e in m["elements"].items():
        fc = f"{e['false_changes']} of {e['changes']} changes ({pct(e['false_change_share'], 0)})"
        parts.append(f"\n**{el.capitalize()}**: false changes {fc}.\n\n| state | share of coin-days | periods | median days "
                     "| mean days | days in a position | mean return a day |\n|---|---|---|---|---|---|---|\n")
        for s, r in e["states"].items():
            parts.append(f"| {s} | {pct(r['share'])} | {r['periods']} | {r['median_days'] if r['median_days'] is not None else '-'} "
                         f"| {r['mean_days'] if r['mean_days'] is not None else '-'} | {r['days_in_position']} "
                         f"| {pct(r['mean_return_a_day'], 3)} |\n")
    return "".join(parts)
