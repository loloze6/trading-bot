"""ideas_similarities_check: add a book to the register and compare it with the held books (the paying books and the
portfolio's, register/held.json) and with holding
(card: orchestration/ideas_similarities_check/card.md; definitions: common/measures.md, "A paying book, and what it shares with the
books we have"). Code only, no model call. It records; it decides nothing.

  VENV_PYTHON orchestration/ideas_similarities_check/helper/ideas_similarities_check.py RECORD --run NAME_run [--no-compare]
  VENV_PYTHON orchestration/ideas_similarities_check/helper/ideas_similarities_check.py --all

Why this can't leak: it reads finished records after the fact; it changes no decision of any step.
"""
import argparse, json, math, re, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
FUNC = HERE.parent
STEPS = FUNC.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(STEPS / "common"))
from book_returns import bar_of, book_returns, timeframes_from, HOURS  # noqa: E402
from lib import idea_code, write_atomic, utc_now  # noqa: E402
import record_files as rf  # noqa: E402  (a record's per-period files, loose or packed: common/record_files.py)
from regime import regime_name, REGIMES, built_for, per_day, record_plan  # noqa: E402

REGISTER = FUNC / "register"
BAR_RE = re.compile(r"_(1d|1h|4h)$")                 # a record's bar suffix
MIN_DAYS = 365                     # the window in common: under one year, "not comparable" (operator, 2026-11-21)
READINGS = (("same period", 0), ("new one period ahead", 1), ("new one period behind", -1))   # new[t] with other[t+k]


def paying(run, rid, steps=STEPS):
    """Step 5 confirmed and step 6 profitable enough, read from their own result files."""
    v = steps / "05_verification" / run / "verdicts" / rid / "result.json"
    c = steps / "06_profitability" / run / "checks" / rid / "result.json"
    if not (v.exists() and c.exists()):
        return False
    return json.loads(v.read_text()).get("status") == "confirmed" and json.loads(c.read_text()).get("status", "").startswith("profitable")


def of_regime_in_force(run, rid, steps=STEPS):
    """Whether a result is of the regime in force (common/regime.md, "A result of the regime in force"; operator,
    2026-12-01): the plan its record was made from names no regime, or the config its backtest ran on acts in that
    regime as the method in force builds it. The plan: the one the record's run.md links (else the run's own); the
    config: the record's copy (else the plan's). An idea naming a regime with neither config on disk cannot be shown of
    the regime in force: False."""
    record = steps / "04_backtest" / run / "backtests" / rid
    plan = record_plan(record) or steps / "03_test_plan" / run / "plans" / f"{rid}.md"
    m = re.search(r"^Regime:\s*([a-z ]+?)\s*\(", plan.read_text(), re.M) if plan.exists() else None
    name = regime_name(m.group(1)) if m else None
    if not name:
        return True
    cfg = next((f for f in (record / "config.json", plan.with_name(f"{plan.stem}_config.json")) if f.exists()), None)
    bar = BAR_RE.search(rid)
    return bool(cfg) and built_for(json.loads(cfg.read_text()), name, per_day(bar.group(1) if bar else "1d"))


def kind_of(run, rid, steps=STEPS):
    """The kind of book (operator, 2026-11-22): "paying" (step 5 confirmed, step 6 profitable enough), "confirmed" (step 5
    confirmed, step 6 not profitable enough: a real idea whose book does not pay), or None (not a book of the register:
    not confirmed, or a result of another regime than the one in force, operator 2026-12-01)."""
    v = steps / "05_verification" / run / "verdicts" / rid / "result.json"
    c = steps / "06_profitability" / run / "checks" / rid / "result.json"
    if not (v.exists() and c.exists()) or json.loads(v.read_text()).get("status") != "confirmed":
        return None
    if not of_regime_in_force(run, rid, steps):
        return None
    return "paying" if json.loads(c.read_text()).get("status", "").startswith("profitable") else "confirmed"


def parent_of(rid):
    """The idea a repair was written from (line 7.d), as its lineage code and the bar, or None: '<...>.d<n>_<name>_<bar>'
    -> ('<lineage code of ...>', bar), in either id convention (topic 46)."""
    m = re.fullmatch(r"(.+\.d\d+_[a-z0-9-]+)_(1h|4h|1d)", rid)
    if not m:
        return None
    code = idea_code(m.group(1))
    return code.rsplit(".", 1)[0], m.group(2)


def is_parent(o, me):
    """Whether the register's book o is the idea book me repairs: the same run, the same bar, the parent's lineage code."""
    p = parent_of(me["id"])
    return bool(p) and o["run"] == me["run"] and o["bar"] == p[1] and idea_code(re.sub(r"_(1h|4h|1d)$", "", o["id"])) == p[0]


def key(run, rid):
    return f"{run}__{rid}"


def larger(bar_a, bar_b):
    return bar_a if HOURS[bar_a] >= HOURS[bar_b] else bar_b


def reading(new, other, k, hours):
    """One reading: the new book's return of each period against the other's return k periods later (k +1: the new
    book one period ahead, the other follows; k -1: one period behind). Pairs are matched on the period's time, so no
    pair spans a gap between windows."""
    o = other.copy()
    o.index = o.index - pd.to_timedelta(hours * k, unit="h")
    pair = pd.concat([new.rename("n"), o.rename("o")], axis=1, join="inner").dropna()
    n = len(pair)
    out = {"periods": n}
    if n < 3 or pair["o"].std() == 0 or pair["n"].std() == 0:
        return {**out, "share_explained": None}
    x, y = pair["o"].to_numpy(), pair["n"].to_numpy()
    b, a = np.polyfit(x, y, 1)
    res = y - (a + b * x)
    se_a = math.sqrt((res @ res) / (n - 2) * (1 / n + x.mean() ** 2 / ((x - x.mean()) @ (x - x.mean()))))
    r = float(np.corrcoef(x, y)[0, 1])
    return {**out, "share_explained": r * r, "direction": "+" if b >= 0 else "-", "slope": float(b),
            "what_is_left": float(a), "what_is_left_t": float(a / se_a) if se_a > 0 else None}


def compare(new, other, hours):
    """The comparison of two period series on one timeframe (`hours` per period): the window in common, the three
    readings, the largest one's share explained, who leads, direction and what is left."""
    rs = {name: reading(new, other, k, hours) for name, k in READINGS}
    common = pd.concat([new, other], axis=1, join="inner").dropna()
    span_days = len(common) * hours / 24
    win = {"first": str(common.index.min()) if len(common) else None, "last": str(common.index.max()) if len(common) else None,
           "periods": len(common), "days": round(span_days, 1)}
    if span_days < MIN_DAYS:
        return {"window_in_common": win, "comparable": False, "readings": {k: v.get("share_explained") for k, v in rs.items()}}
    ok = {k: v for k, v in rs.items() if v.get("share_explained") is not None}
    if not ok:
        return {"window_in_common": win, "comparable": False, "readings": {}}
    best = max(ok, key=lambda k: ok[k]["share_explained"])
    b = ok[best]
    return {"window_in_common": win, "comparable": True, "share_explained": b["share_explained"], "who_leads": best,
            "direction": b["direction"], "what_is_left": b["what_is_left"], "what_is_left_t": b["what_is_left_t"],
            "readings": {k: v.get("share_explained") for k, v in rs.items()}}


def returns_file(k, root=REGISTER):
    """Every book's returns, whatever its kind (`returns/<key>.csv.gz`), committed when the book enters the register
    (operator, 2026-12-02, option A), so that any session, a fresh container included, compares every book from the
    clone alone. Rebuilt from its record only when missing (a book added before the rule, on a machine with its bars)."""
    return root / "returns" / f"{k}.csv.gz"


def series(k, timeframe, root=REGISTER, column="book"):
    if not returns_file(k, root).exists():
        r = next(r for r in books(root) if r["key"] == k)
        write_returns(STEPS / "04_backtest" / r["run"] / "backtests" / r["id"], r["bar"], returns_file(k, root))
    d = pd.read_csv(returns_file(k, root))
    d = d[d["timeframe"] == timeframe]
    return pd.Series(d[column].to_numpy(float), index=pd.to_datetime(d["period"], unit="s", utc=True)).sort_index().dropna()


def held_keys(root=REGISTER):
    """The portfolio's books (register/held.json; common/measures.md, "The held books"): with the paying books, the books we
    hold. Empty when the file is absent."""
    f = root / "held.json"
    return set(json.loads(f.read_text()).get("keys", [])) if f.exists() else set()


def is_held(r, held):
    return r["kind"] == "paying" or r["key"] in held


def books(root=REGISTER):
    f = root / "books.json"
    rows = json.loads(f.read_text()) if f.exists() else []
    return [{**r, "kind": r.get("kind", "paying")} for r in rows]


def utc_seconds(times):
    """Times as whole UTC seconds since 1970, whatever unit pandas stores them in (pandas 2: nanoseconds; pandas 3:
    microseconds; night 5: `astype("int64") // 10**9` assumed nanoseconds, and pandas 3 wrote periods 1000 times too
    small, so no book had a date in common with another run's)."""
    return (pd.to_datetime(times, utc=True) - pd.Timestamp(0, tz="UTC")) // pd.Timedelta(seconds=1)


def write_returns(record, bar, f):
    """The book's period returns on every timeframe it can be compared on (holding on its own bar size only)."""
    frames = []
    for tf in timeframes_from(bar):
        d = book_returns(record, tf); d.insert(0, "timeframe", tf)
        if tf != bar:
            d["hold"] = float("nan")          # holding is compared on the book's own bar size only
        frames.append(d)
    out = pd.concat(frames, ignore_index=True)
    out["period"] = utc_seconds(out["period"])
    f.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(f, index=False, float_format="%.7g", compression="gzip")   # 7 digits: far below what a share explained shows


def write_books(rows, root=REGISTER):
    root.mkdir(parents=True, exist_ok=True)
    rows = sorted(rows, key=lambda r: r["key"])
    write_atomic(root / "books.json", json.dumps(rows, indent=2) + "\n")
    lines = ["# The register of books", "",
             "One line per paying book (step 5 confirmed, step 6 profitable enough) and per confirmed book whose book does not pay",
             "(operator, 2026-11-22): definitions in `common/measures.md`; card: `orchestration/ideas_similarities_check/card.md`.",
             "An idea's latest record counts once.", "",
             "| Book | Kind | Run | Bar | Coins | Engine (git) | Made (UTC) |", "|---|---|---|---|---|---|---|"]
    lines += [f"| {r['id']} | {r.get('kind', 'paying')} | {r['run']} | {r['bar']} | {len(r['coins'])} | {r['git_sha'][:9]} | {r['made_utc']} |" for r in rows]
    write_atomic(root / "INDEX.md", "\n".join(lines) + "\n")


SIDE_SHARE = 0.9                   # common/regime.md, a strategy's side


def book_side(record):
    """A strategy's side (common/regime.md): "long" when at least 90 % of its coin-days in a position are long,
    "short" when at least 90 % are short, else "both"; None when the record has no positions on this machine. Read from
    the committed chart file, else the bars."""
    record = Path(record)
    chart = record / "chart_bars.csv.gz"
    if chart.exists():
        pos = pd.read_csv(chart, usecols=["position"])["position"]
    else:
        files = sorted(record.glob("*/w*/bars.csv.gz"))
        if not files:
            return None
        col = "postRebalance_current_allocation"
        frames = [pd.read_csv(f, usecols=lambda c: c == col) for f in files]
        if any(col not in d.columns for d in frames):
            return None
        pos = pd.concat(d[col] for d in frames)
    pos = pos.fillna(0.0); held = pos[pos.abs() > 1e-9]
    if held.empty:
        return None
    long = (held > 0).mean()
    return "long" if long >= SIDE_SHARE else "short" if long <= 1 - SIDE_SHARE else "both"


def fill_sides(root=REGISTER, steps=STEPS):
    """Each book without a side gets it from its record, when the record is on this machine (books added before 1t)."""
    rows = books(root); n = 0
    for r in rows:
        if not r.get("side"):
            side = book_side(steps / "04_backtest" / r["run"] / "backtests" / r["id"])
            if side:
                r["side"] = side; n += 1
    if n:
        write_books(rows, root)
    return n


def add(record, run, root=REGISTER, steps=STEPS):
    """Add a book of the register: a paying book, or a confirmed book whose book does not pay (operator, 2026-11-22): its
    period returns on every timeframe it can be compared on, and its line. An idea already in the register (the same
    record id, in another run) is replaced by the record made last."""
    record = Path(record); rid = record.name
    kind = kind_of(run, rid, steps)
    if kind is None:
        sys.exit(f"{rid}: not a book of the register in {run} (step 5 confirmed is needed, and a result of the regime in force)")
    bar = bar_of(record)
    m = rf.read_json(record, rf.first(record, "*/w*/manifest.json"))
    row = {"key": key(run, rid), "run": run, "id": rid, "bar": bar, "kind": kind,
           "coins": sorted(p.name for p in record.iterdir() if p.is_dir()), "side": book_side(record),
           "git_sha": m.get("git_sha", ""), "made_utc": m.get("created_utc", "")[:19], "added_utc": utc_now()}
    rows = [r for r in books(root) if r["id"] != rid or r["made_utc"] > row["made_utc"]]
    if any(r["id"] == rid for r in rows):
        print(f"{rid}: a later record of this idea is already in the register; not added")
        return None
    write_returns(record, bar, returns_file(row["key"], root))
    write_books(rows + [row], root)
    return row


def leave_by_rule(root=REGISTER, steps=STEPS):
    """The register reads one generation (operator, 2026-12-01): each book that is no longer a book of the register
    (`kind_of` None: today, a result made under another regime than the one in force) leaves it: its line, its
    comparison and its returns, the register's own files (the run's plans, records and verdicts are not touched). A book
    whose kind changed is not re-kinded here (`add` does it). Returns the keys that left."""
    rows = books(root)
    gone = [r for r in rows if kind_of(r["run"], r["id"], steps) is None]
    if gone:
        write_books([r for r in rows if r not in gone], root)
        for r in gone:
            for f in (root / "comparisons" / f"{r['key']}.json", root / "comparisons" / f"{r['key']}.md",
                      returns_file(r["key"], root)):
                f.unlink(missing_ok=True)
    return [r["key"] for r in gone]


def no_book_files(root=REGISTER):
    """The register's own files of a key that is no book of it (a comparison or returns left by a book that left
    before `leave_by_rule` existed): removed, since the register holds the files of its books only. Returns them."""
    keys = {r["key"] for r in books(root)}
    of = lambda f: f.name[:-len(".csv.gz")] if f.name.endswith(".csv.gz") else f.name.rsplit(".", 1)[0]   # its key
    files = [f for d in ("comparisons", "returns") for f in sorted((root / d).glob("*")) if f.is_file() and of(f) not in keys]
    for f in files:
        f.unlink()
    return files


def comparison(k, root=REGISTER):
    """The book's comparison with every other book of the register and with holding its own coins."""
    rows = {r["key"]: r for r in books(root)}
    held = held_keys(root)
    me = rows[k]
    out = {"book": me, "made_utc": utc_now(), "others": []}
    parent = parent_of(me["id"])
    for o in sorted(rows.values(), key=lambda r: r["key"]):
        if o["key"] == k or (not is_held(o, held) and not is_parent(o, me)):
            continue        # every book is compared with the held books (paying, and the portfolio's); a repair also with its parent
        tf = larger(me["bar"], o["bar"])
        c = compare(series(k, tf, root), series(o["key"], tf, root), HOURS[tf])
        out["others"].append({"other": {"key": o["key"], "id": o["id"], "run": o["run"], "bar": o["bar"], "kind": o["kind"], "coins": len(o["coins"])},
                              "comparison_timeframe": tf, **c})
    tf = me["bar"]
    out["against_holding"] = {"comparison_timeframe": tf, **compare(series(k, tf, root), series(k, tf, root, "hold"), HOURS[tf])}
    comp = [o for o in out["others"] if o.get("comparable") and rows[o["other"]["key"]]["kind"] == "paying"]
    out["nearest_relative"] = max(comp, key=lambda o: o["share_explained"]) if comp else None
    hc = [o for o in out["others"] if o.get("comparable") and is_held(rows[o["other"]["key"]], held)]
    out["nearest_held"] = max(hc, key=lambda o: o["share_explained"]) if hc else None
    par = [o for o in out["others"] if is_parent(rows[o["other"]["key"]], me)]
    out["parent"] = par[0] if par and parent else None
    return out


def fmt(c):
    if not c.get("comparable"):
        return f"not comparable ({c['window_in_common']['days']} days in common)"
    t = c["what_is_left_t"]
    return (f"share explained {c['share_explained']:.2f}, {c['who_leads']}, direction {c['direction']}, "
            f"what is left {100 * c['what_is_left']:+.4f} % per period (t {t:.2f}), on {c['comparison_timeframe']}, "
            f"{c['window_in_common']['days']:.0f} days in common")


def write_comparison(k, root=REGISTER):
    c = comparison(k, root)
    d = root / "comparisons"; d.mkdir(parents=True, exist_ok=True)
    write_atomic(d / f"{k}.json", json.dumps(c, indent=2, default=str) + "\n")
    n = c["nearest_relative"]
    lines = [f"# {c['book']['id']} ({c['book']['run']}, {c['book']['bar']}, {c['book']['kind']}): what it shares with the paying books", "",
             f"- Nearest relative: " + (f"{n['other']['id']} ({n['other']['run']}, {n['other']['bar']}): {fmt(n)}" if n else "none comparable"),
             f"- Nearest held book (paying, or in the portfolio): " + (f"{c['nearest_held']['other']['id']} ({c['nearest_held']['other']['run']}, {c['nearest_held']['other']['bar']}): {fmt(c['nearest_held'])}" if c.get("nearest_held") else "none comparable"),
             f"- Against holding its coins: {fmt(c['against_holding'])}",
             *([f"- Against its parent (the idea it repairs), {c['parent']['other']['id']}: {fmt(c['parent'])}"] if c.get("parent") else []), "",
             "| Other held book | Run | Bar | Timeframe | Days in common | Share explained | Who leads | Direction | What is left per period (t) |",
             "|---|---|---|---|---|---|---|---|---|"]
    for o in sorted(c["others"], key=lambda o: -(o.get("share_explained") or -1)):
        if o.get("comparable"):
            lines.append(f"| {o['other']['id']} | {o['other']['run']} | {o['other']['bar']} | {o['comparison_timeframe']} | "
                         f"{o['window_in_common']['days']:.0f} | {o['share_explained']:.2f} | {o['who_leads']} | {o['direction']} | "
                         f"{100 * o['what_is_left']:+.4f} % ({o['what_is_left_t']:.2f}) |")
        else:
            lines.append(f"| {o['other']['id']} | {o['other']['run']} | {o['other']['bar']} | {o['comparison_timeframe']} | "
                         f"{o['window_in_common']['days']:.0f} | not comparable | | | |")
    write_atomic(d / f"{k}.md", "\n".join(lines) + "\n")
    return c


def write_summary(root=REGISTER):
    def row_of(r):
        f = root / "comparisons" / f"{r['key']}.json"
        if not f.exists():
            return None
        c = json.loads(f.read_text()); n = c["nearest_relative"]; h = c["against_holding"]
        hs = f"{h['share_explained']:.2f}" if h.get("comparable") else "not comparable"
        if not n:
            return (9, f"| {r['id']} | {r['run']} | {r['bar']} | none comparable | | | | {hs} |")
        return (n["share_explained"], f"| {r['id']} | {r['run']} | {r['bar']} | {n['other']['id']} ({n['other']['bar']}) | {n['share_explained']:.2f} | "
                f"{n['who_leads']} | {100 * n['what_is_left']:+.4f} % ({n['what_is_left_t']:.2f}) | {hs} |")
    head = ["| Book | Run | Bar | Nearest paying book | Share explained | Who leads | What is left per period (t) | Against holding: share explained |",
            "|---|---|---|---|---|---|---|---|"]
    rs = books(root)
    pay = [x for x in (row_of(r) for r in sorted(rs, key=lambda r: r["key"]) if r["kind"] == "paying") if x]
    con = sorted(x for x in (row_of(r) for r in rs if r["kind"] == "confirmed") if x)
    lines = ["# Comparisons: each book's nearest paying book", "", "## Paying books", ""] + head + [l for _, l in pay]
    lines += ["", "## Confirmed books whose book does not pay, the least explained by the paying books first",
              "(real ideas that are not yet a profit; the least explained are the variations the research has found)", ""] + head + [l for _, l in con]
    write_atomic(root / "COMPARISONS.md", "\n".join(lines) + "\n")
    write_matrix(root)
    write_regime_map(root)




def book_regime(r, steps=STEPS):
    """The regime a book's idea names (its plan's `Regime:` line, written by step 3's code), or None."""
    plan = steps / "03_test_plan" / r["run"] / "plans" / f"{r['id']}.md"
    m = re.search(r"^Regime:\s*([a-z ]+?)\s*\(", plan.read_text(), re.M) if plan.exists() else None
    return regime_name(m.group(1)) if m else None


def write_regime_map(root=REGISTER, steps=STEPS):
    """`REGIME_MAP.md` (common/regime.md, "The regime map", as the research keeps it): per regime and
    side, the paying books specialised in it, each with its idea; and the paying books acting in every regime, by side.
    Read by lines 7.e and 7.g (next steps 1q and 1t, the operator 2026-11-25)."""
    sides = ("long", "short")
    cells = {(p, s): [] for p in REGIMES for s in sides}
    every = {"long": 0, "short": 0, "both": 0, "unknown": 0}
    for r in sorted((r for r in books(root) if r["kind"] == "paying"), key=lambda r: r["key"]):
        named, side = book_regime(r, steps), r.get("side")
        on = [side] if side in sides else list(sides) if side == "both" else []
        if not named:
            every[side if side in every else "unknown"] += 1
            continue
        what = f"{idea_code(BAR_RE.sub('', r['id']))} ({named}, {side or 'side unknown'}): {BAR_RE.sub('', r['id']).split('_', 1)[-1].replace('-', ' ')}"
        for p in REGIMES:
            if all(w in p.split() for w in named.split()):
                for s_ in on:
                    cells[(p, s_)].append(what)
    lines = ["# The regime map: the proven and profitable strategies, by regime and side",
             "(written by code with the similarity register; definitions: common/regime.md. A strategy counts in",
             "a regime when step 5 confirmed its idea, step 6 found its book profitable enough, and its idea names a",
             "regime holding that one; on a side when it holds that side: long, short, or both.)", "",
             "| Regime | Side | Strategies specialised in it | Their ideas |", "|---|---|---|---|"]
    lines += [f"| {p} | {s_} | {len(v)} | {'; '.join(v) if v else '-'} |" for (p, s_), v in cells.items()]
    lines += ["", "Proven and profitable strategies acting in every regime (their idea names none): "
              f"{every['long']} long, {every['short']} short, {every['both']} on both sides"
              + (f", {every['unknown']} of unknown side" if every["unknown"] else "") + "."]
    write_atomic(root / "REGIME_MAP.md", "\n".join(lines) + "\n")


def matrix(root=REGISTER):
    """The similarity matrix of the paying books (common/measures.md): the share explained of every pair, read from their
    comparisons; the books ordered so that similar books sit together (start from the first book, then always the book
    most explained by the last one placed). Returns (ordered books, {(key a, key b): comparison entry})."""
    pay = sorted((r for r in books(root) if r["kind"] == "paying"), key=lambda r: r["key"])
    cell = {}
    for r in pay:
        f = root / "comparisons" / f"{r['key']}.json"
        if f.exists():
            for o in json.loads(f.read_text())["others"]:
                cell[(r["key"], o["other"]["key"])] = o
    share = lambda a, b: (cell.get((a, b)) or {}).get("share_explained") or 0.0
    order, left = [], [r["key"] for r in pay]
    while left:
        nxt = left[0] if not order else max(left, key=lambda k: (share(order[-1], k), -left.index(k)))
        order.append(nxt); left.remove(nxt)
    rows = {r["key"]: r for r in pay}
    return [rows[k] for k in order], cell


def write_matrix(root=REGISTER):
    """`MATRIX.md` (readable: numbered books, the share explained in hundredths, "-" not comparable) and `matrix.csv` (for
    code: one line per pair, with the comparison timeframe, the share, the direction and who leads)."""
    order, cell = matrix(root)
    if not order:
        return
    n = {r["key"]: i + 1 for i, r in enumerate(order)}
    lines = ["# The similarity matrix of the paying books", "",
             "Each cell: the share (in hundredths) of the row book's ups and downs that the column book explains, at the larger",
             "of their two bar sizes (`common/measures.md`); 100 is a copy, 0 unrelated; \"-\": under one year in common. The books",
             "are ordered so that similar books sit together: blocks of high numbers are families. Written by",
             "`orchestration/ideas_similarities_check/` with every summary; `matrix.csv` holds the same for code.", "",
             "| # | Book | Run | Bar |", "|---|---|---|---|"]
    lines += [f"| {n[r['key']]} | {r['id']} | {r['run']} | {r['bar']} |" for r in order]
    lines += ["", "| # | " + " | ".join(str(n[r["key"]]) for r in order) + " |", "|---|" + "---|" * len(order)]
    for r in order:
        vals = []
        for c in order:
            if c["key"] == r["key"]:
                vals.append("·"); continue
            e = cell.get((r["key"], c["key"]))
            vals.append(f"{round(100 * e['share_explained'])}" if e and e.get("comparable") else "-")
        lines.append(f"| **{n[r['key']]}** | " + " | ".join(vals) + " |")
    write_atomic(root / "MATRIX.md", "\n".join(lines) + "\n")
    csv = ["book,other,comparison_timeframe,share_explained,direction,who_leads"]
    for r in order:
        for c in order:
            e = cell.get((r["key"], c["key"]))
            if c["key"] != r["key"] and e and e.get("comparable"):
                csv.append(f"{r['key']},{c['key']},{e['comparison_timeframe']},{e['share_explained']:.4f},{e['direction']},{e['who_leads']}")
    write_atomic(root / "matrix.csv", "\n".join(csv) + "\n")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("record", type=Path, nargs="?")
    a.add_argument("--run")
    a.add_argument("--all", action="store_true", help="compare every book of the register again")
    a.add_argument("--no-compare", action="store_true", help="add the book only (to fill the register first)")
    args = a.parse_args()
    if args.all:
        gone = leave_by_rule()
        if gone:
            print(f"ideas_similarities_check: {len(gone)} books left the register (not books of the register now: common/regime.md, a result of the regime in force)")
        stray = no_book_files()
        if stray:
            print(f"ideas_similarities_check: {len(stray)} files of no book removed")
        fill_sides()
        for r in books():
            write_comparison(r["key"])
        write_summary()
        print(f"ideas_similarities_check: {len(books())} books compared")
        return
    if not args.record or not args.run:
        sys.exit("give a record and its --run, or --all")
    row = add(args.record, args.run)
    if row and not args.no_compare:
        c = write_comparison(row["key"]); write_summary()
        n = c["nearest_relative"]
        print(f"{row['id']}: nearest relative " + (f"{n['other']['id']}: {fmt(n)}" if n else "none comparable"))
    elif row:
        print(f"{row['id']}: added to the register")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
