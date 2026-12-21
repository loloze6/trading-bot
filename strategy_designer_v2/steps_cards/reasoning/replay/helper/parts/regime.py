"""replay, the part `regime` (card: ../../card.md; definition: common/replay.md): the regime label (common/regime.py)
with other lengths, then the admission it feeds: the portfolio's rules 1, 2, 4 and 5 (combine's own `update.select`:
`boxes.table`, `combine.choose`, `combine.related_on`), side by side with today's.

    replay(spec, settings) -> the frame's shape (../replay.py's docstring)

**The setting** is what regime.py's functions take: the regime method's lengths, in days, flat (any not given:
today's): `trend_mean` (200), `trend_hold` (20), `agitation_swing` (90), `agitation_year` (365), `agitation_hold` (20).
The history a label needs before it names a period (220 and 475 days, `regime.history_bars`) is not a setting of
regime.py: it follows from those lengths (each rolling window needs its full length). A setting regime.py does not take
(`history`, or a rule that would change only the days without a label) is refused with the reason: the part says so
and stops (rule 1 of the card; a change to regime.py is the operator's).

**What runs:** for each input book, its common record's coin-days as the box reader reads them (`lib.coin_days`), cut
to `chosen_on` (the decision reads those days only), relabelled by regime.py's own functions (`bar_states` at the
record's bar size with the method, `states_at` at each coin-day's last bar), and written in a scratch folder laid out
as a run (`<run>/common/backtests/<id>/chart_bars.csv.gz`, its `run.md`, and step 5's answer `<run>/<id>.json`); the
book's row then points at that run, and combine's `update.select` runs on it unchanged. The relabelled chart holds the
columns the readers read (coin, window, timestamp, position, value, regime_trend, regime_agitation); a record without
regime columns is read today through `regime.with_columns` (the standard method, the same functions): at today's
lengths the part's labels are those, checked (`check`).

**The inputs:** the candidates combine read for the live file's research version
(`orchestration/combine/portfolios/<version>/portfolio.json`, `candidates`) when each has a common record on disk
("built from"); else the held strategies ("held only").

Why this cannot leak: a coin-day's label uses closes up to its bar's close (regime.py: rolling windows ending at the
bar; the past year's median is the year ending at the bar), whatever the lengths; the admission reads only the
coin-days inside `chosen_on` (the record is cut before the step reads it: the last chosen day's next return is not
read), and the judge part starts the day after (the frame's `judge_from`).
"""
import copy, json, shutil, sys, tempfile
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[3]
COMBINE = STEPS / "orchestration" / "combine" / "helper"
for _p in (STEPS / "common", COMBINE):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import regime as R  # noqa: E402
import lib  # noqa: E402
import boxes as bx  # noqa: E402
import combine as cb  # noqa: E402
import update as up  # noqa: E402

KEYS = {"trend_mean": ("trend", "mean"), "trend_hold": ("trend", "hold"), "agitation_swing": ("agitation", "swing"),
        "agitation_year": ("agitation", "year"), "agitation_hold": ("agitation", "hold")}
SETTINGS = {"trend_mean": "the trend's mean, in days (today 200); days; its kind: length",
            "trend_hold": "the days a trend's side must hold to count, in days (today 20); days; its kind: length",
            "agitation_swing": "the agitation's swing (std of one-day returns), in days (today 90); days; its kind: length",
            "agitation_year": "the past swings the swing is ranked against, in days (today 365); days; its kind: length",
            "agitation_hold": "the days the agitation's side must hold to count, in days (today 20); days; its kind: length"}
assert set(SETTINGS) == set(KEYS)
READ = ["coin", "window", "timestamp", "position", "value"]     # what the readers read of a chart file (lib.coin_days)
REFUSAL = ("replay part regime: the setting {keys} is not one regime.py takes, so it cannot be replayed with the "
           "step's own code. regime.py's functions (coin_regime, bar_states) take a method's lengths in days "
           "(" + ", ".join(SETTINGS) + "); the history a label needs (220 days for the trend, 475 for the agitation, "
           "history_bars) follows from them: every rolling window needs its full length before it gives a value. "
           "A shorter history alone (labelled days kept, the windows capped on a coin's first days) is a rule "
           "regime.py does not hold; it would take an argument such as a minimum history passed to the rolling "
           "windows of trend_age and swing_rank (min_periods), threaded through coin_regime and bar_states: a change "
           "to regime.py, the operator's (CLAUDE.md, shared code). Stopped.")


def method_of(setting):
    """The regime method with the setting's lengths (regime.py's own form: `standard_method` with its settings
    changed); refuses any key regime.py does not take."""
    other = sorted(set(setting or {}) - set(SETTINGS))
    if other:
        raise SystemExit(REFUSAL.format(keys=", ".join(map(repr, other))))
    m = R.standard_method()
    for k, v in (setting or {}).items():
        el, n = KEYS[k]
        m["settings"][el][n] = int(v)
    return m


def inputs(portfolio):
    """(\"built from\" | \"held only\", the input keys, the register's rows by key, the live file's held keys, its
    research version's weights as the live file holds them)."""
    live = json.loads(Path(portfolio).read_text())
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    held = {s["research"]["key"]: s["weight"] for s in live["strategies"]}
    f = COMBINE.parent / "portfolios" / live["research_version"] / "portfolio.json"
    cand = json.loads(f.read_text()).get("candidates") if f.exists() else None
    if cand and all(k in rows and up.has_common_record(rows[k]) for k in cand):
        return "built from", list(cand), rows, held
    return "held only", [k for k in held if k in rows and up.has_common_record(rows[k])], rows, held


class Records:
    """The input books' common records, read once (`lib.coin_days`), relabelled and written as runs on demand."""

    def __init__(self, rows, keys, data=bx.DATA, parts=None):
        self.rows, self.keys, self.data, self._days = rows, keys, data, {}
        self.parts = parts            # the rules of the version replayed (update.parts_of): never a rule of its own
        self.tmp = Path(tempfile.mkdtemp(prefix="replay_regime_"))

    def days(self, k):
        if k not in self._days:
            src = up.record_dir(self.rows[k])
            b = lib.coin_days(src)
            self._days[k] = (b[READ + ["day"]].copy(), R.record_bar(src))
        return self._days[k]

    def write(self, name, method, span=None):
        """The records relabelled by `method`, cut to `span` (first day, last day; None: every day), written under
        <tmp>/<name>/<run>/; returns (the rows pointing at them, the coin-days without a label by key, the labels)."""
        rows, unlabelled, labels = copy.deepcopy(self.rows), {}, {}
        for k in self.keys:
            r = self.rows[k]
            b, bar = self.days(k)
            if span:
                b = b[(b.day >= pd.Timestamp(span[0])) & (b.day <= pd.Timestamp(span[1]))]
            b = b.copy()
            for c in R.COLUMNS.values():
                b[c] = R.UNKNOWN
            for coin, g in b.groupby("coin"):
                v = R.states_at(R.bar_states(coin, bar, method, self.data), g.timestamp)
                for c in R.COLUMNS.values():
                    b.loc[g.index, c] = v[c].to_numpy()
            run = self.tmp / name / Path(r["run"]).name
            dest = run / up.COMMON / "backtests" / r["id"]
            dest.mkdir(parents=True, exist_ok=True)
            b[READ + list(R.COLUMNS.values())].to_csv(dest / "chart_bars.csv.gz", index=False)
            src = up.record_dir(r)
            shutil.copy(src / "run.md", dest / "run.md")
            shutil.copy(cb.STEPS / "orchestration" / "common_record" / r["run"] / f"{r['id']}.json", run / f"{r['id']}.json")
            rows[k] = {**r, "run": str(run)}     # combine reads 04_backtest/<run>/...: an absolute run is that folder
            t, a = b[R.COLUMNS["trend"]], b[R.COLUMNS["agitation"]]
            unlabelled[k] = int(((t == R.UNKNOWN) | (a == R.UNKNOWN)).sum())
            labels[k] = b
        return rows, unlabelled, labels

    def admission(self, name, method, span=None):
        """Combine's rules 1, 2, 4, 5 (`update.select`, unchanged) on the records relabelled by `method`."""
        rows, unlabelled, labels = self.write(name, method, span)
        c, w, boxes, crowd, log = up.select(self.keys, rows, self.data, parts=self.parts)
        shutil.rmtree(self.tmp / name, ignore_errors=True)
        return {"weights": w, "boxes": boxes, "left_out": log, "unlabelled": unlabelled, "labels": labels}

    def close(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


def decision(w, k):
    return {"in": k in w, "weight": round(w[k], 4) if k in w else 0.0}


def labels_differing(rec, labels):
    """Coin-days whose relabelled regime (today's lengths) differs from what the box reader reads on the record as it
    is (`boxes.day_regimes`: the record's columns, else regime.with_columns)."""
    n = 0
    for k, b in labels.items():
        src = up.record_dir(rec.rows[k])
        today = bx.day_regimes(b[READ + ["day"]].copy(), src, rec.data)
        t, a = b[R.COLUMNS["trend"]], b[R.COLUMNS["agitation"]]
        mine = pd.Series([f"{x} {y}" if R.UNKNOWN not in (x, y) else None for x, y in zip(t, a)], index=b.index)
        n += int((today.fillna("-") != mine.fillna("-")).sum())
    return n


def replay(spec, settings):
    import portfolio_book as pb
    base = dict(spec.get("setting") or {})
    method_of(base)                                                # refuses a setting regime.py does not take
    kind, keys, rows, held = inputs(spec.get("portfolio") or pb.LIVE)
    version = json.loads(Path(spec.get("portfolio") or pb.LIVE).read_text())["research_version"]
    rec = Records(rows, keys, parts=up.parts_of(version))
    try:
        today_m = R.standard_method()
        # the check: today's lengths, every day, against today's code on the records as they are and the live file
        now = rec.admission("today_full", today_m)
        _, w_ref, _, _, log_ref = up.select(keys, rows, rec.data, parts=rec.parts)
        live_w = {k: round(v, 4) for k, v in held.items()}
        mine = {k: round(v, 4) for k, v in now["weights"].items()}
        check = {"labels_differing": labels_differing(rec, now["labels"]),
                 "admission_equals_todays_code": now["weights"] == w_ref and now["left_out"] == log_ref,
                 "live_file": {"equal": mine == live_w,
                               "entering": sorted(set(mine) - set(live_w)), "leaving": sorted(set(live_w) - set(mine)),
                               "weights_differing": {k: [live_w[k], mine[k]] for k in sorted(set(mine) & set(live_w))
                                                     if mine[k] != live_w[k]}},
                 "unlabelled_coin_days_all_days": sum(now["unlabelled"].values())}
        check["today_reproduced"] = check["labels_differing"] == 0 and check["admission_equals_todays_code"]
        span = spec["chosen_on"]
        today = rec.admission("today", today_m, span)
        by = {}
        for s in settings:
            st = dict(base) if s is None else {**base, spec["band_on"]: s}
            m = method_of(st)
            got = today if m == today_m else rec.admission(f"s{s}", m, span)
            by[str(s)] = {"setting": st, "method": R.method_text(m), "is_today": m == today_m,
                          "history_days": {"trend": R.history_bars("rising", 1, m), "agitation": R.history_bars("calm", 1, m)},
                          "decisions": [{"strategy": k, "today": decision(today["weights"], k),
                                         "replayed": decision(got["weights"], k)} for k in keys],
                          "weights": got["weights"], "left_out": got["left_out"],
                          "unlabelled_coin_days": {"today": sum(today["unlabelled"].values()),
                                                   "replayed": sum(got["unlabelled"].values()),
                                                   "held_today": sum(today["unlabelled"].get(k, 0) for k in held),
                                                   "held_replayed": sum(got["unlabelled"].get(k, 0) for k in held)}}
        return {"inputs": kind, "check": check, "by_setting": by,
                "today": {"weights": today["weights"]}}          # the judge's base: today's setting on chosen_on
    finally:
        rec.close()
