"""The regime of a coin at each bar (common/regime.md): one shared calculation. Step 3 builds the vetoes and declares
the method with it; step 4 computes each bar's states with it and writes them in the record (`write_columns`); every
later reader reads the record's columns (`with_columns`), never its own calculation (the regime's contract).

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
import json, re
from pathlib import Path

import numpy as np
import pandas as pd

TREND_DAYS = {"mean": 200, "hold": 20}                   # the 200-day mean; a side held 20 days
AGITATION_DAYS = {"swing": 90, "year": 365, "hold": 20}  # the 90-day swing against the past year's; held 20 days
TRENDS = ("rising", "choppy", "falling")
AGITATIONS = ("calm", "agitated")
REGIMES = tuple(f"{t} {a}" for t in TRENDS for a in AGITATIONS)   # the six combined regimes
UNKNOWN = "unknown"

# How a regime travels through the steps (common/regime.md, "The regime's contract"): declared once (step 3 writes the
# method in the plan's header), computed once (step 4 writes each bar's states in the record: two columns of every
# bars.csv.gz, and the method in run.md), read everywhere (steps 5, 6, 7, the regime's measures read the columns).
STANDARD = "standard"                                     # the one method today: the rule above
METHODS = (STANDARD,)
OLD_STATE = "old-state"                                   # a retired rule: the market profile's changing state (before
RETIRED = (OLD_STATE,)                                    # 2026-11-30); a plan made under it says so (common/regime.md)
OLD_STATE_LINE = f"{OLD_STATE} (the market profile's changing state, before 2026-11-30)"
COLUMNS = {"trend": "regime_trend", "agitation": "regime_agitation"}   # the record's two columns, by element
METHOD_FIELD = "regime-method"                            # the plan's header field
METHOD_LINE = "- Regime method: "                         # run.md's header line


def standard_method():
    """The standard method's declaration: its name and its settings (the rule's numbers, in days)."""
    return {"name": STANDARD, "settings": {"trend": dict(TREND_DAYS), "agitation": dict(AGITATION_DAYS)}}


def method_text(method=None):
    """A declaration on one line, as the plan's header and run.md write it: `standard {"trend": {...}, ...}`."""
    m = method or standard_method()
    return f"{m['name']} {json.dumps(m['settings'], separators=(', ', ': '))}"


def declared_method(text):
    """The declaration a line holds (`method_text`'s form). A plan or a record that declares none (made before the
    contract, 2026-11-30) is read as declaring the standard method: the only one there has been since B23. A plan that
    declares a retired rule (`RETIRED`) is read the same way: the line says how its strategy was confined, not how the
    coin's regime is read."""
    text = (text or "").strip()
    if not text:
        return standard_method()
    name, _, rest = text.partition(" ")
    if name in RETIRED:           # a plan made under a retired rule: its strategy was confined by that rule (its config);
        return standard_method()  # the coin's regime on its bars is read by the method in force, as for a record made
                                  # before the contract (common/regime.md, "A plan made under the old state")
    return {"name": name, "settings": json.loads(rest) if rest.strip() else standard_method()["settings"]}


def settings(method=None):
    """The settings of a declared method (none: the standard one). Only the standard method is built: any other name
    is refused (a method cannot be computed before it is built)."""
    m = method or standard_method()
    if m["name"] not in METHODS:
        raise ValueError(f"unknown regime method {m['name']!r}: built: {', '.join(METHODS)}")
    return m["settings"]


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


def trend_age(close, per_day=1, days=TREND_DAYS):
    """The close's age above (+) or under (-) its 200-day mean, capped at 20 days (in bars): the twin of the bot's
    MovingAverageAgeComponent (period 200 days, max_bars 20 days). `days`: the method's trend settings."""
    n, hold = days["mean"] * per_day, days["hold"] * per_day
    mean = close.rolling(n).mean()
    age = side_age(close > mean, mean.notna(), hold)
    return age.where(np.arange(len(close)) >= n + hold - 1)    # known from bar 220, as the bot's component


def swing_rank(close, per_day=1, days=AGITATION_DAYS):
    """The share of the past year's swings (the 90-day swing at the bar and the 365 days before it) at or under the
    swing at the bar; above 0.5 = above the past year's median. One-day returns as the bot reads them: the close's
    change divided by the current close."""
    ret = close.diff() / close
    swing = ret.rolling(days["swing"] * per_day).std()
    return swing.rolling(days["year"] * per_day + 1).apply(lambda w: (w <= w[-1]).mean(), raw=True)


def agitation_age(close, per_day=1, days=AGITATION_DAYS):
    """The swing's age above (+) or at-or-under (-) its past year's median, capped at 20 days (in bars): the twin of
    the bot's VolatilityMedianAgeComponent (vol_period 90 days, lookback_period 365 days, max_bars 20 days)."""
    rank = swing_rank(close, per_day, days)
    return side_age(rank > 0.5, rank.notna(), days["hold"] * per_day)


def state(age, hold, up, down, between):
    """A state from an age: `up` at +hold, `down` at -hold, `between` otherwise, unknown when the age is."""
    s = pd.Series(between, index=age.index, dtype=object)
    s[age >= hold] = up
    s[age <= -hold] = down
    return s.where(age.notna(), UNKNOWN)


def coin_regime(close, per_day=1, method=None):
    """Each bar's regime of one coin from its closes: a DataFrame of `trend` (rising, falling, choppy, unknown),
    `agitation` (agitated, calm, unknown) and `regime` (one of the six combined regimes, or unknown when either
    element is unknown). `method`: a declared method (`declared_method`); none: the standard one."""
    s = settings(method)
    close = close.astype(float)
    trend = state(trend_age(close, per_day, s["trend"]), s["trend"]["hold"] * per_day, "rising", "falling", "choppy")
    agit = state(agitation_age(close, per_day, s["agitation"]), s["agitation"]["hold"] * per_day, "agitated", "calm", UNKNOWN)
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
        el = "trend" if w in TRENDS else "agitation"
        ok &= states[el if el in states else COLUMNS[el]] == w      # coin_regime's frame, or a record's columns
    return ok


def vetoes(name, per_day=1, method=None):
    """The conditions a bar must meet to be in an idea's regime, on the two ages (in bars), as step 3 writes them:
    [(component id, [(op, value), ...])]. The trend on `regime_trend` (MovingAverageAgeComponent), the agitation on
    `regime_agitation` (VolatilityMedianAgeComponent)."""
    s = settings(method)
    th, ah = s["trend"]["hold"] * per_day, s["agitation"]["hold"] * per_day
    trend = {"rising": [("gte", th)], "falling": [("lte", -th)], "choppy": [("gt", -th), ("lt", th)]}
    agit = {"agitated": [("gte", ah)], "calm": [("lte", -ah)]}
    name = regime_name(name) or ""
    return [("regime_trend", trend[w]) for w in name.split() if w in trend] \
        + [("regime_agitation", agit[w]) for w in name.split() if w in agit]


def components(per_day=1, method=None):
    """The regime detector's two components (bot classes and settings in bars), by id."""
    pre, s = "strategies.strategy_components.", settings(method)
    t, a = s["trend"], s["agitation"]
    return {"regime_trend": {"id": "regime_trend", "class": pre + "MovingAverageAgeComponent",
                             "params": {"period": t["mean"] * per_day, "max_bars": t["hold"] * per_day}},
            "regime_agitation": {"id": "regime_agitation", "class": pre + "VolatilityMedianAgeComponent",
                                 "params": {"vol_period": a["swing"] * per_day, "lookback_period": a["year"] * per_day,
                                            "max_bars": a["hold"] * per_day}}}


VETO_OP = {"gt": "lte", "gte": "lt", "lt": "gte", "lte": "gt"}   # a condition's veto: the bar fails the condition


def veto_rules(name, per_day=1, method=None):
    """The regime detector's vetoes step 3 writes for an idea's regime, without their flat slot: [(component id, op,
    value)], one per condition, each the opposite of the condition (a bar that fails it is sent out of the regime)."""
    return [(cid, VETO_OP[op], v) for cid, conds in vetoes(name, per_day, method) for op, v in conds]


def built_for(config, name, per_day=1, method=None):
    """Whether a backtest's config acts in the regime `name` as `method` builds it (none: the method in force): its
    regime detector holds each component and each veto step 3 adds for that regime (common/regime.md, "A result of the
    regime in force"). A config confined by another rule (the market profile's `profile_*` components, or another
    method's settings) does not."""
    rd = (config or {}).get("regime_detector") or {}
    comps, built = rd.get("components") or [], components(per_day, method)
    held = [(v.get("id"), v.get("rules")) for v in rd.get("vetoes") or []]
    return all(built[cid] in comps for cid, _ in vetoes(name, per_day, method)) \
        and all((cid, [{"op": op, "value": v}]) in held for cid, op, v in veto_rules(name, per_day, method))


def history_bars(name, per_day=1, method=None):
    """The bars of history the regime an idea names needs before it is known (0 for none)."""
    name, s = regime_name(name) or "", settings(method)
    t, a = s["trend"], s["agitation"]
    need = [0]
    if any(w in TRENDS for w in name.split()):
        need.append((t["mean"] + t["hold"]) * per_day)
    if any(w in AGITATIONS for w in name.split()):
        need.append((a["swing"] + 1 + a["year"] + a["hold"] - 1) * per_day)
    return max(need)


# The record's columns (common/regime.md, "The regime's contract", rule 2): step 4 computes each bar's states once, by
# the declared method, from the coin's price file with the history before the window, and writes them in the record.
# Why this cannot leak: a bar's states use closes up to that bar's close (rolling windows ending at the bar); the price
# file's later bars are never read into an earlier bar's state.
def per_day(bar):
    """Bars in a day for a bar size ('1d' 1, '4h' 6, '1h' 24)."""
    return int(pd.Timedelta(days=1) // pd.Timedelta(bar))


def default_data():
    from coins import DATA        # the price files (common/coins.py)
    return DATA


def bar_closes(coin, bar, data=None):
    """A coin's closes at a bar size, by bar start (UTC, no zone), from its price file with all its history: the bar's
    own file (kraken_<coin>_<bar>.csv), else the hourly file's last close in each bar. A repeated bar keeps its first
    row. `coin` as a record names it (e.g. ETHUSD)."""
    data = Path(data or default_data())
    own = data / f"kraken_{coin}_{bar}.csv"
    src = own if own.exists() else data / f"kraken_{coin}_1h.csv"
    d = pd.read_csv(src, usecols=["timestamp", "close"])
    t = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.floor(pd.Timedelta(bar if own.exists() else "1h"))
    c = pd.Series(d.close.to_numpy(float), index=t.to_numpy())
    c = c[~c.index.duplicated()].sort_index()
    return c if own.exists() else c.resample(pd.Timedelta(bar)).last().dropna()


_STATES = {}


def bar_states(coin, bar, method=None, data=None):
    """Each bar's states of one coin by a declared method (none: the standard one), from its price file: a DataFrame
    by bar start with the record's two columns. Kept in memory for the process (one coin is read once)."""
    key = (coin, bar, method_text(method), str(data))
    if key not in _STATES:
        st = coin_regime(bar_closes(coin, bar, data), per_day(bar), method)
        _STATES[key] = st[["trend", "agitation"]].rename(columns=COLUMNS)
    return _STATES[key]


def states_at(states, timestamps):
    """The states at these bar timestamps (the record's `timestamp`); unknown where the price file has no such bar."""
    t = pd.to_datetime(pd.Series(timestamps), format="ISO8601", utc=True).dt.tz_localize(None)
    return states.reindex(t.to_numpy()).fillna(UNKNOWN).reset_index(drop=True)


def write_columns(record, bar, method=None, data=None):
    """Step 4: each bar's states by the declared method, written in the record: the two columns appended to every
    window's bars.csv.gz, after the engine's own columns, which stay as the engine wrote them. Returns (bars written,
    bars the price file has no row for: unknown)."""
    import gzip
    from lib import write_atomic_bytes
    n = lacking = 0
    for coin in sorted(p for p in Path(record).iterdir() if p.is_dir()):
        for f in sorted(coin.glob("w*/bars.csv.gz")):
            text = gzip.decompress(f.read_bytes()).decode()
            lines = text.splitlines()
            if set(COLUMNS.values()) <= set(lines[0].split(",")):
                continue                                          # already written
            ts = pd.read_csv(f, usecols=["timestamp"]).timestamp
            if len(ts) != len(lines) - 1:
                raise ValueError(f"{f}: {len(lines) - 1} lines for {len(ts)} bars: the columns cannot be appended")
            st = bar_states(coin.name, bar, method, data)
            v = states_at(st, ts)
            lacking += int((~ts.reset_index(drop=True).pipe(pd.to_datetime, format="ISO8601", utc=True)
                            .dt.tz_localize(None).isin(st.index)).sum())
            out = [lines[0] + "," + ",".join(COLUMNS.values())]
            out += [f"{l},{t},{a}" for l, t, a in zip(lines[1:], v[COLUMNS["trend"]], v[COLUMNS["agitation"]])]
            write_atomic_bytes(f, gzip.compress(("\n".join(out) + "\n").encode(), mtime=0))
            n += len(ts)
    return n, lacking


def method_line(method=None):
    """run.md's header line that names the record's method."""
    return METHOD_LINE + method_text(method) + "\n"


def record_plan(record):
    """The plan a backtest record was made from (run.md's `- Plan:` link, relative to the record), or None when run.md
    names none. A record rerun in another run (paying_rerun_run) links the plan of the run that wrote it."""
    run = Path(record) / "run.md"
    rel = next((l.split("`")[1] for l in run.read_text().splitlines() if l.startswith("- Plan: `")), None) \
        if run.exists() else None
    return Path(record) / rel if rel else None


def plan_method(record):
    """The method the record's plan declares (its `regime-method:` header line; run.md links the plan); the standard
    one when the plan declares none or is not on disk."""
    plan = record_plan(record)
    field = None
    if plan and plan.exists():
        m = re.search(rf"^{METHOD_FIELD}:\s*(.+)$", plan.read_text().split("---", 2)[1] if plan.read_text().startswith("---") else "", re.M)
        field = m.group(1) if m else None
    return declared_method(field)


def write_record(record, bar=None, method=None, data=None):
    """Rule 2 of the contract, the one writer (step 4 calls it for a new record; `04_backtest/helper/write_regime.py`
    for a record already on disk): each bar's states by the method (none: the plan's), written as the two columns of
    every bars.csv.gz (`write_columns`), and, when run.md exists and does not yet name it, the method line put after
    its data line. `bar`: none: the record's own (run.md). Returns (bars written, bars the price file lacks)."""
    record = Path(record)
    method = method or plan_method(record)
    out = write_columns(record, bar or record_bar(record), method, data)
    run = record / "run.md"
    if run.exists() and METHOD_LINE not in run.read_text():
        lines = run.read_text().splitlines(keepends=True)
        k = next((i + 1 for i, l in enumerate(lines) if l.startswith("- Data: ")), len(lines))
        run.write_text("".join(lines[:k]) + method_line(method) + "".join(lines[k:]))
    return out


def record_bar(record):
    """A record's bar size, from its run.md's data line (`; 1d bars;`); 1d when it says none."""
    run = Path(record) / "run.md"
    m = re.search(r"; (\w+) bars;", run.read_text()) if run.exists() else None
    return m.group(1) if m else "1d"


def record_method(record):
    """The method a record declares (its run.md's `- Regime method:` line); None for a record made before the
    contract."""
    run = Path(record) / "run.md"
    line = next((l for l in run.read_text().splitlines() if l.startswith(METHOD_LINE)), None) if run.exists() else None
    return declared_method(line[len(METHOD_LINE):]) if line else None


def with_columns(bars, coin, record, data=None):
    """One window's bars (with their `timestamp`) with the record's two columns. A record made before the contract has
    none: a reader then gets them from step 4's own calculation (`bar_states`: the standard method, the record's bar
    size), in memory, never written back (common/regime.md, "A record made before the contract")."""
    if all(c in bars for c in COLUMNS.values()):
        return bars
    v = states_at(bar_states(coin, record_bar(record), None, data), bars["timestamp"])
    return bars.assign(**{c: v[c].to_numpy() for c in COLUMNS.values()})


# A regime's measures after a backtest (common/regime.md, "A regime's measures"): one shared calculation, written by
# step 4 into each backtest's summary (run.md, and regime_measures.json beside it). Read on the record's coin-days (the
# position at each day's close, as the boxes read them) and the record's regime columns at that bar; no gate, no
# verdict. Why this cannot leak: it reads a finished record after the fact; each bar's regime uses closes up to it.
ELEMENTS = {"trend": TRENDS + (UNKNOWN,), "agitation": AGITATIONS + (UNKNOWN,), "regime": REGIMES + (UNKNOWN,)}


def record_measures(record, data=None):
    """The regime's measures of one backtest record, or None when it holds no bars: per element (the trend, the
    agitation, the combined regime) and state, the share of coin-days, the periods (number, median and mean length in
    days, cut at the windows' edges), and the strategy's days in a position and mean return a day there; per element,
    the false changes (a change followed by a change back within the rule's 20 days). A coin-day's states are the
    record's columns at the day's last bar (`with_columns`: a record made before the contract gets them in memory)."""
    from lib import coin_days
    b = coin_days(record)
    if b is None or b.empty:
        return None
    b = pd.concat([with_columns(g.reset_index(drop=True), coin, record, data) for coin, g in b.groupby("coin")],
                  ignore_index=True)
    b["trend"], b["agitation"] = b[COLUMNS["trend"]], b[COLUMNS["agitation"]]
    b["regime"] = (b.trend + " " + b.agitation).where((b.trend != UNKNOWN) & (b.agitation != UNKNOWN), UNKNOWN)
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


# A label's later verdict (common/regime.md, "A label's later verdict"): the DIAGNOSTIC of "regime or strategy".
# WHY THIS CANNOT LEAK, AND WHY IT MUST NEVER FEED A DECISION: a bar's later verdict reads the closes AFTER the bar, on
# purpose (the rule's confirmation length that follows it): it judges a label after the fact. It is read after a
# result is finished, by the readers the contract names (the portfolio's analysis, `regime_or_strategy.py`, step 7's
# reading), never by steps 3 to 6, step 3's config builder, the engine or its wrapper (a test, `test_regime.py`, fails
# if their code names it). Every name it gives starts with `hindsight_`, so that no step can take it for the regime in
# force (`regime_trend`, `regime_agitation`). It reads no close after the last bar it is given (`hindsight_at`: the
# record's own last bar): a verdict that would need a later close is undetermined.
HINDSIGHT = {"trend": "hindsight_trend", "agitation": "hindsight_agitation", "regime": "hindsight_regime"}
HELD, LATE, UNDETERMINED = "held", "late", "undetermined"
VERDICTS = (HELD, LATE, UNDETERMINED)


def hindsight_verdicts(states, per_day=1, method=None):
    """Each bar's label judged by the rule's own later verdict, per element: `held` when the same rule gives the same
    state at the end of its confirmation length counted from the bar (the state `hold` bars later, minus one: the
    `hold` closes from the bar on), `late` when it gives another state (an agitation still unsettled then is another
    state), `undetermined` when the bar's label is unknown or the frame holds no bar that far. `states`: a frame of
    the two elements by bar, ending at the last bar the reading may read (coin_regime's `trend`/`agitation`, or the
    record's columns). The combined label (`hindsight_regime`): late when either element is late, else undetermined
    when either is, else held. Returns a frame of HINDSIGHT's three columns, on the same index."""
    s = settings(method)
    out = {}
    for el in ("trend", "agitation"):
        lab = (states[el] if el in states else states[COLUMNS[el]]).astype(object)
        later = lab.shift(-(s[el]["hold"] * per_day - 1))
        v = np.where((lab == UNKNOWN) | lab.isna() | later.isna(), UNDETERMINED, np.where(later == lab, HELD, LATE))
        out[HINDSIGHT[el]] = v
    t, a = out[HINDSIGHT["trend"]], out[HINDSIGHT["agitation"]]
    out[HINDSIGHT["regime"]] = np.where((t == LATE) | (a == LATE), LATE,
                                        np.where((t == UNDETERMINED) | (a == UNDETERMINED), UNDETERMINED, HELD))
    return pd.DataFrame(out, index=states.index)


def hindsight_at(bars, coin, record, end, data=None):
    """The later verdicts of one coin's bars in a record (`bars`: with their `timestamp`), read on the states the
    record's method gives at the record's bar size (`bar_states`: the same series the record's columns come from),
    cut at `end` (the record's last bar): no close after it is read. A bar the price file lacks: undetermined."""
    bar = record_bar(record)
    st = bar_states(coin, bar, record_method(record), data)
    st = st[st.index <= pd.Timestamp(end)]
    v = hindsight_verdicts(st, per_day(bar), record_method(record))
    t = pd.to_datetime(pd.Series(bars["timestamp"]), format="ISO8601", utc=True).dt.tz_localize(None)
    return v.reindex(t.to_numpy()).fillna(UNDETERMINED).reset_index(drop=True)
