"""replay, the part `admission` (card: ../../card.md; definition: common/replay.md): what decides that a strategy
enters, stays in or leaves the portfolio, run again with one setting changed: step 6's bar
(`06_profitability/helper/check_profitability.py`, `rule.yaml`) and the portfolio's rules 1 to 5
(`orchestration/combine/helper/combine.py`, `choose`, fed by `update.select`: `update.cells`, `combine.related_on`).

The settings (one per spec, `spec["setting"]`; the frame passes the band's values of `band_on`):
- `{"LOSING_T": x}` or `{"RELATED": x}`: a rule's threshold (rule 2, rule 4), set on combine's module, then
  `update.select` runs as it is.
- `{"step6_on": [start, end]}`: step 6's bar applied again to each input on its results of that period: step 6's own
  `check` on the input's record cut to the period (an input filter); an input that fails leaves the inputs before
  `update.select` runs.
- `{"added_bar": "up_windows_vs_holding", "before": day}`: an added bar: the input's chained return on the days of its
  regime in the up windows before `before` at least holding's on the same days (step 6's own `load`, on the record cut
  to before that day); an input that fails leaves the inputs before `update.select` runs. A window is up when holding
  the input's own coins (step 6's holding, equal weight, every day of the window before `before`) chains above 0. An
  input with no such day keeps today's decision, counted apart.
- `{"added_bar": "box_peers_gain", "before": day}`: an added bar (E1, runs/BOX_PEERS_CALMAR_RUN.md): in each box it
  is placed in (rule 1, as today), the input's return in the box (combine's own `boxes.table`, "its return in a box":
  the mean return of its positions on its days in a position there) read on its record cut to the days before
  `before`, at least the mean of the same measure over the box's **peers**: the strategies today's rules choose from
  the same inputs that are placed in that box, the input itself left out, each counted once. The peers are fixed once,
  before the bar runs (a weak pool cannot lower the bar; the order of reading decides nothing). A box with no peer
  having days there before `before` sets no bar (nothing to compare with; rule 2's own test still applies), and a box
  where the input has no day before `before` is not read; both counted. An input below the bar in any box leaves the
  inputs before `update.select` runs.
- `{"added_bar": "box_holding_gain", "before": day}`: an added bar (the run BOX_PEERS_CALMAR_RUN.md, change E2): in
  each of its boxes (rule 1's, as today), the input's return per day held there (combine's "return in a box",
  `boxes.read_book`'s measure: the position held at a day's close earns the next day's return, the regime at that
  close) at least holding the coin in that box: on the same record's coin-days whose regime is the box's (every such
  day, whether the input holds a position or not: buy when the coin enters the regime, hold while it stays), the
  coin's next-day return from the record's closes at the same bars; on the long side holding's return, on the short
  side minus it. Read on the coin-days whose next day is before `before`. An input that fails in one box leaves the
  inputs before `update.select` runs; a box with no day held before `before` is not read; an input with no box read
  keeps today's decision, counted apart.
- `{"rule4_days": "deepest_falls", "falls": n, "falls_on": [start, end]}`: rule 4's correlation measured on the days
  of the live portfolio's n deepest falls inside `falls_on` (`portfolio_book.falls`, the days from the day after each
  peak to its trough) instead of the days of the shared boxes: `combine.choose` takes the rule 4 test as its
  `related` argument; the test is combine's own measure (`coin_day_regimes`, `shared_days_correlation`) on each book's
  coin-days kept on those days, with combine's own bars (MIN_DAYS, RELATED).

Step 6's record. Step 6 reads a record's bars (`*/w*/bars.csv.gz`); research records keep only their summaries on this
machine. Step 6 runs here on the input's common record (the record the portfolio's rules read): its chart files
(`chart_bars.csv.gz`, `chart_trades.csv.gz`, one row per coin, window and day) written in step 6's layout in a
temporary folder (the value as `postRebalance_total_value`, the position as `postRebalance_current_allocation`, the
regime columns by `regime.with_columns` on the common record, the trades' `exit_time`), then `check_profitability.check`
runs as it is, with the idea's regime (`idea_regime` of the common record).

The inputs (common/replay.md): with `"inputs": "built from"` in the spec, the candidates of the live portfolio's
research version, whether or not today's rules rebuild the live file from them; the base is then today's rules on
those candidates (`today`, the frame's base), never the live file. Otherwise: the candidates combine read when the live portfolio's research version was built
(`orchestration/combine/portfolios/<version>/portfolio.json`, `candidates`), "built from", when the rules at today's
setting give the live file's strategies and weights from them; else the held strategies, "held only", and the result
says why (`check.built_from`).

Why this cannot leak: it reads finished records and daily closes. A replayed rule decides only on the days of the
setting (`step6_on`, `before`, `falls_on`), which the spec's `chosen_on` names; the frame judges from the day after.
Each day's regime uses closes up to that day's close (regime.md); a window is called up from its own days before
`before` only.
"""
import gzip, json, shutil, sys, tempfile
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[3]
for _p in (STEPS / "common", STEPS / "orchestration/combine/helper", STEPS / "06_profitability/helper"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import combine as cb  # noqa: E402
import update as up  # noqa: E402
import check_profitability as cp  # noqa: E402
import regime as R  # noqa: E402

RULE = STEPS / "06_profitability/helper/rule.yaml"
THRESHOLDS = ("LOSING_T", "RELATED")
# The settings this part takes (one rule per spec; plan_test reads this literal): name -> what it is; its unit; its kind.
SETTINGS = {
    "LOSING_T": "rule 2's t at or below which a box is losing (combine.LOSING_T, today -2); read on the whole common "
                "record, so chosen_on must reach the last day; a t value; its kind: threshold",
    "RELATED": "rule 4's correlation in size at or above which two books are the same bet (combine.RELATED, today 0.6); "
               "read on the whole common record unless rule4_days names other days; a correlation; its kind: threshold",
    "step6_on": "step 6's bar applied again to each input on its results of this period only; [start, end] dates, "
                "inside chosen_on; its kind: none",
    "added_bar": "an added bar filtering the inputs before the rules run; one name: up_windows_vs_holding (the input's "
                 "chained return on its regime's days in up windows at least holding's) or box_peers_gain (in each of "
                 "its boxes, its return in the box at least the mean of the box's peers chosen by today's rules) or "
                 "box_holding_gain (in each of its boxes, its return per day held at least holding the coin in that "
                 "box); with before; its kind: none",
    "before": "the added bar reads the days before this date only; a date, at most the day after chosen_on ends; "
              "its kind: none",
    "rule4_days": "the days rule 4's correlation is measured on, instead of the shared boxes' days; one name: "
                  "deepest_falls (the live portfolio's deepest falls), with falls and falls_on; its kind: none",
    "falls": "how many of the live portfolio's deepest falls rule4_days reads; a count; its kind: none",
    "falls_on": "the days the falls are chosen on; [start, end] dates, inside chosen_on; its kind: none",
}


def check_spec(spec):
    """Refuses a setting this part does not take, and a setting that reads past chosen_on's end (the frame judges from
    the day after it). A threshold of rules 2 and 4 reads the whole common record: chosen_on must reach the last day
    (the frame then says "chosen on the judge part")."""
    s = spec.get("setting") or {}
    bad = sorted(set(s) - set(SETTINGS))
    if bad:
        raise SystemExit(f"admission: setting {bad} not taken; the settings: {', '.join(SETTINGS)}")
    end = pd.Timestamp(spec["chosen_on"][1])
    past = []
    if "step6_on" in s and pd.Timestamp(s["step6_on"][1]) > end:
        past.append("step6_on")
    if "before" in s and pd.Timestamp(s["before"]) - pd.Timedelta("1D") > end:
        past.append("before")
    if "falls_on" in s and pd.Timestamp(s["falls_on"][1]) > end:
        past.append("falls_on")
    if any(k in s for k in THRESHOLDS) and "rule4_days" not in s and end < pd.Timestamp.today().normalize():
        past.append(" and ".join(k for k in THRESHOLDS if k in s) + " (read on the whole common record)")
    if past:
        raise SystemExit(f"admission: {', '.join(past)} reads past chosen_on's end {end.date()}")


# ---- the inputs ----------------------------------------------------------------------------------------------------
def live_file(spec):
    import portfolio_book as pb
    return Path(spec.get("portfolio") or pb.LIVE)


def live_weights(spec):
    """The live file's strategies and weights, by register key."""
    p = json.loads(live_file(spec).read_text())
    return {s["research"]["key"]: s["weight"] for s in p["strategies"]}, p["research_version"]


def same(w, live):
    """The chosen strategies and their weights (rounded as a file shows them) equal the live file's."""
    return set(w) == set(live) and all(round(w[k], 4) == round(live[k], 4) for k in live)


def differences(w, live):
    return [{"strategy": k, "today_rules": round(w.get(k, 0.0), 4), "live_file": live.get(k, 0.0)}
            for k in sorted(set(w) | set(live)) if round(w.get(k, 0.0), 4) != round(live.get(k, 0.0), 4)]


# ---- rules 1 to 5 as update.select runs them -----------------------------------------------------------------------
class constants:
    """combine's thresholds set for one call, then given back (the step's code reads its module's constants)."""

    def __init__(self, **kw):
        self.kw = {k: v for k, v in kw.items() if k in THRESHOLDS}

    def __enter__(self):
        self.old = {k: getattr(cb, k) for k in self.kw}
        for k, v in self.kw.items():
            setattr(cb, k, float(v))

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(cb, k, v)


def select(keys, rows, cells, related=None, parts=None):
    """update.select (rules 2, 4, 5 on the common records), or combine.choose with another rule 4 test (`related`),
    fed the same way, by the rules of the version replayed (`parts`, update.parts_of; 2026-12-21: never a rule of its
    own). Returns (weights, left out)."""
    if related is None:
        _, w, _, _, log = up.select(keys, rows, c=cells, parts=parts)
        return w, log
    c = cells[cells.key.isin(set(keys))]
    w, _, _, log = cb.choose([rows[k] for k in keys], c[c.regime.notna()], related=related, parts=parts,
                             alone=up.alone_on(rows))
    return w, log


# ---- step 6 on a record cut to a period ----------------------------------------------------------------------------
def step6_record(r, dest, start=None, end=None):
    """The input's common record in step 6's layout (see the module's note), its days and trades cut to [start, end]
    (an input filter: step 6's own code then runs on it). Returns the idea's regime, or False when nothing is left."""
    rec = up.record_dir(r)
    bars = pd.read_csv(rec / "chart_bars.csv.gz")
    trades = pd.read_csv(rec / "chart_trades.csv.gz") if (rec / "chart_trades.csv.gz").exists() else None
    day = pd.to_datetime(bars.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    keep = pd.Series(True, index=bars.index)
    if start is not None:
        keep &= day >= pd.Timestamp(start)
    if end is not None:
        keep &= day <= pd.Timestamp(end)
    bars = bars[keep]
    if bars.empty:
        return False
    if trades is not None:
        ex = pd.to_datetime(trades.exit_time, format="ISO8601", utc=True).dt.tz_localize(None)
        tk = pd.Series(True, index=trades.index)
        if start is not None:
            tk &= ex >= pd.Timestamp(start)
        if end is not None:
            tk &= ex < pd.Timestamp(end) + pd.Timedelta("1D")
        trades = trades[tk]
    for coin, g in bars.groupby("coin"):
        g = R.with_columns(g.reset_index(drop=True), coin, rec)
        for w, x in g.groupby("window"):
            d = dest / coin / w
            d.mkdir(parents=True, exist_ok=True)
            x.rename(columns={"value": "postRebalance_total_value", "position": "postRebalance_current_allocation"})[
                ["timestamp", "close", "postRebalance_total_value", "postRebalance_current_allocation", *R.COLUMNS.values()]
            ].to_csv(d / "bars.csv.gz", index=False)
            t = [] if trades is None else [{"exit_time": e} for e in trades[(trades.coin == coin) & (trades.window == w)].exit_time]
            with gzip.open(d / "trades.json.gz", "wt") as f:
                json.dump(t, f)
    return cp.idea_regime(rec)


def step6(r, start=None, end=None, rule=None):
    """Step 6's verdict (check_profitability.check, rule.yaml) on the input's common record cut to [start, end]:
    {"passed", "failed": [labels], "measures": {key: value}}; None when no day is left."""
    rule = rule or yaml.safe_load(RULE.read_text())
    tmp = Path(tempfile.mkdtemp(prefix="replay_step6_"))
    try:
        reg = step6_record(r, tmp, start, end)
        if reg is False:
            return None
        rows, facts = cp.check(tmp, rule, reg)
    except ValueError:              # no day of the regime left in the period: judge has nothing to read
        return None
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return {"passed": all(x["passed"] for x in rows), "failed": [x["label"] for x in rows if not x["passed"]],
            "measures": {x["measure"]: round(float(x["value"]), 4) for x in rows}, "regime": reg, "days": facts["days"]}


def up_windows_bar(r, before):
    """The added bar (H015): on the record cut to before `before`, the input's chained return on the days of its regime
    in up windows against holding's on the same days (step 6's `load`). None when it has no such day."""
    tmp = Path(tempfile.mkdtemp(prefix="replay_upbar_"))
    try:
        reg = step6_record(r, tmp, None, pd.Timestamp(before) - pd.Timedelta(days=1))
        if reg is False:
            return None
        _, hold_all, *_ = cp.load(tmp, None)                     # every day: the window's holding return
        book, hold, *_ = cp.load(tmp, reg)                        # the days of the idea's regime
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    upw = [w for w, h in hold_all.items() if float(np.prod(1 + h.to_numpy()) - 1) > 0]
    b, h = [], []
    for w in upw:
        if w in book:
            j = pd.concat([book[w].rename("b"), hold[w].rename("h")], axis=1, join="inner").dropna()
            b.append(j.b); h.append(j.h)
    if not b or not len(pd.concat(b)):
        return {"passed": None, "up_windows": len(upw), "days": 0}
    br, hr = float(np.prod(1 + pd.concat(b).to_numpy()) - 1), float(np.prod(1 + pd.concat(h).to_numpy()) - 1)
    return {"passed": br >= hr, "return": round(br, 4), "holding": round(hr, 4), "up_windows": len(upw),
            "windows": len(hold_all), "days": int(len(pd.concat(b))), "regime": reg}


# ---- the box peers' bar (E1) ---------------------------------------------------------------------------------------
class days_before:
    """combine's box reader (`boxes.read_book`) fed each record's coin-days before `before` only (an input filter: the
    reader's own code runs on it), then given back. The last day kept has no next day: its return is not read."""

    def __init__(self, before):
        self.before = pd.Timestamp(before)

    def __enter__(self):
        self.old = cb.bx.coin_days
        cb.bx.coin_days = lambda record: (lambda b: b if b is None else b[b.day < self.before].reset_index(drop=True))(
            self.old(record))

    def __exit__(self, *a):
        cb.bx.coin_days = self.old


def box_peers_bar(keys, cells, today, rows, before, cache):
    """E1's bar on the inputs `keys`: {key: {"passed": True|False|None, "boxes": [...]}} (None: no box read). `cells`:
    rule 1's rows on the whole record (the boxes, as today); `today`: the strategies today's rules choose from the same
    inputs (the peers' pool, fixed once). The measure: combine's return in a box, on the days before `before`."""
    key = ("box_gain", before, tuple(sorted(keys)))
    if key not in cache:
        with days_before(before):
            cache[key] = up.cells(rows, keys)
    g = cache[key]
    g = g[g.regime.notna()] if "regime" in g.columns else g
    gain = {(k, p, s): (None if x != x or x is None else float(x), int(n))
            for k, p, s, x, n in zip(g.key, g.regime, g.box_side, g["return"], g["days"])}
    placed = cells[cells.in_boxes]
    boxes = {k: list(zip(x.regime, x.box_side)) for k, x in placed.groupby("key")}
    res = {}
    for k in keys:
        read = []
        for p, s in boxes.get(k, []):
            x, n = gain.get((k, p, s), (None, 0))
            peers = [q for q in today if q != k and (p, s) in boxes.get(q, [])]
            pv = [gain[(q, p, s)][0] for q in peers if gain.get((q, p, s), (None,))[0] is not None]
            bar = float(np.mean(pv)) if pv else None
            read.append({"box": f"{p} {s}", "gain_bp": None if x is None else round(x * 1e4, 3), "days": n,
                         "peers": len(pv), "peers_mean_bp": None if bar is None else round(bar * 1e4, 3),
                         "passed": None if x is None or bar is None else bool(x >= bar)})
        judged = [b["passed"] for b in read if b["passed"] is not None]
        res[k] = {"passed": (all(judged) if judged else None), "boxes": read}
    return res


def box_frame(rec, data=None):
    """The record's coin-days as the box reader reads them (`boxes.read_book`: lib.coin_days, the regime at the day's
    close by boxes.day_regimes, the next day's return of the value within a coin and window), with the coin's close at
    the same bar and its next-day return (`next_hold`), and the next coin-day's date (`next_day`)."""
    from lib import coin_days
    b = coin_days(rec)
    if b is None or b.empty:
        return None
    ch = pd.read_csv(rec / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close"])
    b = b.merge(ch.drop_duplicates(["coin", "window", "timestamp"], keep="last"), on=["coin", "window", "timestamp"], how="left")
    b["regime"] = cb.bx.day_regimes(b, rec, cb.bx.DATA if data is None else data)
    g = b.groupby(["coin", "window"])
    b["next_return"] = g.value.shift(-1) / b.value - 1
    b["next_hold"] = g.close.shift(-1) / b.close - 1
    b["next_day"] = g.day.shift(-1)
    return b


def box_holding_bar(r, boxes, before, data=None, frame=None):
    """The added bar E2 (see the module's note): per box of `boxes` [(regime, side)], the input's return per day held
    there and holding's per day in that box, on the coin-days whose next day is before `before`. Also, shown (no
    decision reads them): holding on the input's own days held in the box, its mean position there, and the t of the
    difference (Welch). None when it has no record."""
    b = box_frame(up.record_dir(r), data) if frame is None else frame
    if b is None:
        return None
    b = b[b.next_day.notna() & (b.next_day < pd.Timestamp(before))]
    known = b[b.regime.notna()]
    held = known[known.position.abs() > 1e-9]
    side = held.position.gt(0).map({True: "long", False: "short"})
    out, read = {}, []
    for p, s in boxes:
        sign = 1.0 if s == "long" else -1.0
        inbox = held[(held.regime == p) & (side == s)]
        mkt = known[known.regime == p].next_hold.dropna() * sign
        x = inbox.next_return.dropna()
        if not len(x) or not len(mkt):
            out[f"{p} {s}"] = {"days_held": int(len(x)), "passed": None}
            continue
        ms, mh = float(x.mean()), float(mkt.mean())
        se = (x.var() / len(x) + mkt.var() / len(mkt)) ** 0.5 if len(x) > 1 and len(mkt) > 1 else float("nan")
        out[f"{p} {s}"] = {"return": ms, "holding": mh, "passed": bool(ms >= mh), "days_held": int(len(x)),
                           "market_days": int(len(mkt)), "holding_same_days": float((inbox.next_hold * sign).mean()),
                           "mean_position": float(inbox.position.abs().mean()),
                           "t_difference": float((ms - mh) / se) if se and se == se else None}
        read.append(ms >= mh)
    return {"passed": (all(read) if read else None), "boxes": out}


# ---- rule 4 on other days ------------------------------------------------------------------------------------------
def fall_days(spec, n, on):
    """The days of the live portfolio's n deepest falls inside `on` (portfolio_book: its daily return after measured
    costs; each fall from the day after its peak to its trough), and the falls."""
    import portfolio_book as pb
    day = pb.Book(538.0, live_file(spec)).daily()
    day = day[(day.index >= pd.Timestamp(on[0])) & (day.index <= pd.Timestamp(on[1]))]
    fl = pb.falls(day.sort_index(), n)
    days = set()
    for f in fl:
        days |= set(pd.date_range(pd.Timestamp(f["peak"]) + pd.Timedelta("1D"), pd.Timestamp(f["trough"])))
    return pd.DatetimeIndex(sorted(days)), fl


def related_on_days(rows, days, pairs):
    """Rule 4's test with the correlation on `days` instead of the shared boxes' days: combine's own measure on each
    book's common-record coin-days kept on `days` (every regime kept), combine's bars. Each pair's numbers in `pairs`."""
    seen = {}

    def of(k):
        if k not in seen:
            f = cb.coin_day_regimes(rows[k], up.COMMON)
            seen[k] = None if f is None else f[f.index.get_level_values("day").isin(days)]
        return seen[k]

    def related(a, b, regimes):
        fa, fb = of(a), of(b)
        if fa is None or fb is None:
            return False
        allr = set(fa.regime.dropna()) | set(fb.regime.dropna())
        n, c = cb.shared_days_correlation(fa, fb, allr)
        pairs.append({"a": a, "b": b, "days": int(n), "correlation": None if c != c else round(float(c), 4),
                      "related": bool(n >= cb.MIN_DAYS and c >= cb.RELATED)})
        return n >= cb.MIN_DAYS and c >= cb.RELATED
    return related


def related_today(rows, pairs):
    """Today's rule 4 (combine.related_on on the common records), each pair's numbers in `pairs`."""
    seen = {}

    def of(k):
        if k not in seen:
            seen[k] = cb.coin_day_regimes(rows[k], up.COMMON)
        return seen[k]

    def related(a, b, regimes):
        fa, fb = of(a), of(b)
        if fa is None or fb is None:
            return False
        n, c = cb.shared_days_correlation(fa, fb, regimes)
        pairs.append({"a": a, "b": b, "regimes": sorted(regimes), "days": int(n),
                      "correlation": None if c != c else round(float(c), 4), "related": bool(n >= cb.MIN_DAYS and c >= cb.RELATED)})
        return n >= cb.MIN_DAYS and c >= cb.RELATED
    return related


# ---- one setting ---------------------------------------------------------------------------------------------------
def decide(spec, setting, keys, rows, cells, cache):
    """The portfolio the rules give at `setting` from the inputs `keys`: (weights, why each input is out, facts)."""
    parts = up.parts_of(live_weights(spec)[1])        # the rules of the version replayed
    out, facts = {}, {}
    if not setting or set(setting) <= set(THRESHOLDS):
        with constants(**(setting or {})):
            w, log = select(keys, rows, cells, parts=parts)
        return w, log, facts
    if "step6_on" in setting:
        a, b = setting["step6_on"]
        res = {k: cache.setdefault(("step6", k, a, b), step6(rows[k], a, b)) for k in keys}
        facts["step6"] = {k: v for k, v in res.items()}
        out = {k: f"step 6 on {a} to {b}: " + ("no day of its regime" if v is None else "failed " + "; ".join(v["failed"]))
               for k, v in res.items() if v is None or not v["passed"]}
    elif setting.get("added_bar") == "up_windows_vs_holding":
        res = {k: cache.setdefault(("upbar", k, setting["before"]), up_windows_bar(rows[k], setting["before"])) for k in keys}
        facts["added_bar"] = res
        facts["kept_without_up_window_days"] = sorted(k for k, v in res.items() if v is None or v["passed"] is None)
        out = {k: f"its return in up windows before {setting['before']} {v['return']} under holding's {v['holding']}"
               for k, v in res.items() if v is not None and v["passed"] is False}
    elif setting.get("added_bar") == "box_peers_gain":
        today, _ = select(keys, rows, cells, parts=parts)
        res = box_peers_bar(keys, cells, list(today), rows, setting["before"], cache)
        facts["added_bar"] = res
        facts["peers_pool"] = sorted(today)
        facts["kept_without_a_bar"] = sorted(k for k, v in res.items() if v["passed"] is None)
        out = {k: "its return in " + "; ".join(f"{b['box']} {b['gain_bp']} bp under its peers' {b['peers_mean_bp']} bp"
                                               for b in v["boxes"] if b["passed"] is False) + f" (before {setting['before']})"
               for k, v in res.items() if v["passed"] is False}
    elif setting.get("added_bar") == "box_holding_gain":
        inbox = cells[cells.in_boxes]
        bxs = {k: list(zip(g.regime, g.box_side)) for k, g in inbox.groupby("key")}
        res = {k: cache.setdefault(("boxbar", k, setting["before"]), box_holding_bar(rows[k], bxs.get(k, []), setting["before"]))
               for k in keys}
        facts["added_bar"] = res
        facts["kept_without_box_days"] = sorted(k for k, v in res.items() if v is None or v["passed"] is None)
        out = {k: "its return per day held below holding's before " + setting["before"] + " in " + "; ".join(
                   f"{b} ({x['return'] * 1e4:.1f} bp against {x['holding'] * 1e4:.1f} bp)"
                   for b, x in v["boxes"].items() if x["passed"] is False)
               for k, v in res.items() if v is not None and v["passed"] is False}
    elif setting.get("rule4_days") == "deepest_falls":
        days, fl = cache.setdefault(("falls", setting["falls"], tuple(setting["falls_on"])),
                                    fall_days(spec, setting["falls"], setting["falls_on"]))
        pairs, today_pairs = [], []
        w, log = select(keys, rows, cells, related_on_days(rows, days, pairs), parts=parts)
        select(keys, rows, cells, related_today(rows, today_pairs), parts=parts)      # today's rule 4, its pairs' numbers shown
        facts.update({"falls": fl, "fall_days": len(days), "pairs_tested": pairs, "pairs_tested_today": today_pairs})
        return w, log, facts
    else:
        raise SystemExit(f"admission: unknown setting {setting}")
    w, log = select([k for k in keys if k not in out], rows, cells, parts=parts)
    return w, [f"{why}: {k}" for k, why in out.items()] + log, facts


def reason(log, k):
    return next((l.rsplit(": " + k, 1)[0] for l in log if l.endswith(": " + k)), None)


def replay(spec, settings):
    """The part's function for the frame (`replay.py`): see its docstring for the return shape."""
    import portfolio_book as pb
    check_spec(spec)
    live, version = live_weights(spec)
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    built = json.loads((up.PORTFOLIOS / version / "portfolio.json").read_text()).get("candidates")
    check, cache = {}, {}
    keys, inputs = None, "held only"
    if built and all(k in rows and up.has_common_record(rows[k]) for k in built):
        cells = up.cells(rows, built)
        w, _ = select(built, rows, cells, parts=up.parts_of(version))
        check["built_from"] = {"version": version, "candidates": len(built), "today_reproduced": same(w, live),
                               "differences": differences(w, live)}
        if same(w, live) or spec.get("inputs") == "built from":
            keys, inputs = built, "built from"
    else:
        check["built_from"] = {"version": version, "on_disk": False}
    if keys is None:
        keys = list(live)
        cells = up.cells(rows, keys)
    today, today_log, _ = decide(spec, {}, keys, rows, cells, cache)
    check["today_reproduced"] = same(today, live)
    check["today_differences"] = differences(today, live)
    base = dict(spec["setting"])
    if base.get("step6_on"):         # step 6 at today's setting: the whole record (what admitted each input)
        whole = {k: cache.setdefault(("step6", k, None, None), step6(rows[k])) for k in keys}
        check["step6_whole_record"] = {pb.short(k): (None if v is None else {"passed": v["passed"], "failed": v["failed"]})
                                       for k, v in whole.items()}
        check["step6_whole_record_all_pass"] = all(v is not None and v["passed"] for v in whole.values())
    by = {}
    for s in settings:
        setting = dict(base)
        if s is not None:
            setting[spec["band_on"]] = s
        w, log, facts = decide(spec, setting, keys, rows, cells, cache)
        dec = []
        for k in keys:
            t, r = ("in" if k in today else "out"), ("in" if k in w else "out")
            d = {"strategy": pb.short(k), "key": k, "today": t, "replayed": r}
            if t == "out":
                d["today_why"] = reason(today_log, k)
            if r == "out":
                d["replayed_why"] = reason(log, k)
            dec.append(d)
        by[str(s)] = {"setting": setting, "decisions": dec, "weights": w,
                      "entered": [pb.short(k) for k in w if k not in today],
                      "left": [pb.short(k) for k in today if k not in w], "facts": short_facts(facts, pb.short)}
    res = {"inputs": inputs, "check": check, "by_setting": by}
    if spec.get("inputs") == "built from" and inputs == "built from":
        res["today"] = {"weights": today}          # the base: today's rules on the same inputs (common/replay.md)
    return res


def short_facts(facts, short):
    """The facts with strategies by their short names, for a reader."""
    out = {}
    for k, v in facts.items():
        if isinstance(v, dict) and all(isinstance(x, str) and "__" in x for x in v):
            out[k] = {short(x): y for x, y in v.items()}
        elif k in ("pairs_tested", "pairs_tested_today"):
            out[k] = [{**p, "a": short(p["a"]), "b": short(p["b"])} for p in v]
        elif isinstance(v, list) and v and isinstance(v[0], str) and "__" in v[0]:
            out[k] = [short(x) for x in v]
        else:
            out[k] = v
    return out
