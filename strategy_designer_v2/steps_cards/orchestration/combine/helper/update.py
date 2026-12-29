"""combine, steps 10 and 11 of common/data_use.md (card: ../card.md, "Versions by rule"): a new portfolio version when
the list of candidates or the rules in force change (RULES), built by the card's rules 1 to 5 (rule 3 dropped,
2026-12-01; rule 2 on the common record's step 5 and per box, 2026-12-02) on each candidate's common record, then measured on
the portfolio coins against holding the same coins (equal weight, the same days); ready for the final test when its
Sharpe is above holding's. Since 2026-12-05 (the operator's go) also when a candidate's common record changed: what
the rules and the measures read from it (its daily chart file and step 5's answer), one sha256 per candidate kept in
each version's `portfolio.json` (`records_sha256`); a version without them counts as changed.

  VENV_PYTHON orchestration/combine/helper/update.py
  VENV_PYTHON orchestration/combine/helper/update.py --measure-again VERSION [VERSION ...]

A candidate: a register book of kind `paying` (books.json) with a common record (data_use.md, step 9): its chart file
`04_backtest/<run>/common/backtests/<plan id>/chart_bars.csv.gz` and its result
`orchestration/common_record/<run>/<plan id>.json`. The list, the rules in force (RULES) and the candidates' records
are compared with the last version built by this helper (`../portfolios/INDEX.md`, each version's `portfolio.json`, its
`candidates`, `rules` and `records_sha256`; a version without `rules` was built by RULES_BEFORE); when any differs (and
the list is not empty), the next
version `v<n+1>` is written: `boxes.csv`, `portfolio.json`, `measures.json`, its INDEX line. Otherwise nothing is
written. Prints one line: what it did.
`--measure-again`: a version already built, its strategies and weights as stored, measured by the current measures;
writes `measured_again.json` beside its untouched `measures.json` and its INDEX line.
Since 2026-12-22 (common/path_to_live.md, the operator): a candidate the live bot could not trade does not enter (`enter`), and a list, rules or records that changed
but give the same strategies and weights as the last version build nothing (`portfolios/unchanged.json` keeps what was looked at).
Holding (step 11's bar) is read from the coins' daily data files on the portfolio's coin-days (the card, "Holding is
one number"). Why this cannot leak: the closes are read after the fact, for a comparison; no decision uses them.
Why this cannot leak: it reads finished records after the fact; each day's regime uses closes up to that day; no
rule reads a result beyond step 6's answer (the book's kind), step 5's answer on the common record and the sign of a
book's return in each of its boxes.
"""
import argparse, gzip, hashlib, json, re, subprocess, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import boxes as bx  # noqa: E402
import sizing as sz  # noqa: E402
import combine as cb  # noqa: E402
import completeness  # noqa: E402  (is a record complete and up to date: common/completeness.py)
sys.path.insert(0, str(HERE.parents[1] / "path_to_live" / "helper"))
from tradable import tradable  # noqa: E402  (test 1's two checks: could the live bot trade it, common/path_to_live.md)

COMMON = "common"                                   # the common record's folder under 04_backtest/<run>/
PORTFOLIOS = cb.FUNC / "portfolios"
SECTION = "## Versions by rule, on the common records (common/data_use.md, steps 10 to 12)"
HEADER = ["| Version | Commit | Candidates | Books | Portfolio coins: Sharpe (holding) | In sample: yearly at a 20 % worst fall (scale) | Honest: 2018-2026 at a 20 % worst fall (Sharpe) | Ready | Final test |",
          "|---|---|---|---|---|---|---|---|---|"]
JUDGE = cb.STEPS / "orchestration" / "portfolio_rule_judge" / "helper" / "judge_rule.py"
UNCORRECTED = ["step 5's verdict on the common record (all 32 windows)", "step 5's verdict on the research record (which books exist)",
               "the ideas (step 7 explored 2018-2021)", "the rules' own design (chosen after reading these years)"]
HOLDING = "holding the same coins, equal weight, the same days"
VERSION_LINE = re.compile(r"^\| (v\d+\w*) \|")
# The rules by version (the card, "The rules, by version"; 2026-12-18, the operator 2026-12-17: "Ok for change"): each
# set names its text (written in each version's portfolio.json, `rules`) and its parts (combine.choose). IN_FORCE is
# the set step 10 builds by; a version is built when the rules in force differ from the last version's (a parameter's
# change changes them). Another set builds a version only when asked by name (--rules), under a name that cannot be
# taken for a version of the set in force (it does not start with "v" and a number).
RULES_BRIEF_ORDER = {"1 place": f"every box holding at least {bx.PLACE:.0%} of its days in a position",
                     "2 admit": f"paying on its own run; step 5 confirmed on its common record; not shown to lose in any of its boxes (t above {cb.LOSING_T:g}, step 5's level)",
                     "3 one per family": "dropped",
                     "4 unrelated": f"brief order; correlation under {cb.RELATED} on the days of the boxes it shares, or under {cb.MIN_DAYS} such days",
                     "5 weights": "1 / the number of strategies in its most crowded box, fixed"}      # v18 to v24
# The rules of a version built before `rules` was recorded (v1 to v7; 2026-12-01, COMBINE_RULES_BUILD_RUN.md)
RULES_BEFORE = {**RULES_BRIEF_ORDER, "2 admit": "paying on its own run; its return above 0 on the pool of its boxes"}
RULE_SETS = {
    "brief_order": RULES_BRIEF_ORDER,
    "distinct_bets": {"1 place": RULES_BRIEF_ORDER["1 place"],
                      "2 admit": f"paying on its own run, or step 5 confirmed with step 6 failed on its Calmar alone; step 5 confirmed on its common record; not shown to lose in any of its boxes (t above {cb.LOSING_T:g}, step 5's level)",
                      "3 one per family": "dropped",
                      "4 unrelated": f"the largest set of distinct bets (common/distinct_bets.md): no two the same bet (correlation at or above {cb.RELATED} on at least {cb.MIN_DAYS} days of the boxes they share); among the largest, the one whose strategies move together least",
                      "5 weights": "equal risk contribution: each held strategy the same share of the portfolio's variance, on the records known"}}
PARTS = {"brief_order": cb.PARTS_TODAY, "distinct_bets": {"admit": "paying_or_calmar_only", "choose": "largest", "weights": "erc"}}
IN_FORCE = "distinct_bets"     # the operator, 2026-12-20 ("yes" to adopting it; runs/A1220_NEXT_VERSION_RUN.md)
RULES = RULE_SETS[IN_FORCE]    # the rules in force, as written in each version (read at the call: a test may change them)
OWN_NAME = re.compile(r"^v\d")                    # the names of the set in force's versions
RESEARCH_WINDOWS = HERE.parents[2] / "04_backtest" / "windows" / "research_2016.json"     # its last day: where a version's unused days start
UNCHANGED = "unchanged.json"                        # portfolios/: the last look that gave the same version again
FALL = 0.20                                         # the worst fall the operator accepts (2026-11-27); informative
AT_FALL = "at_worst_fall_20pct"


def record_dir(r, records=COMMON):
    return cb.STEPS / "04_backtest" / r["run"] / records / "backtests" / r["id"]


def has_common_record(r):
    """A result without rows is a record being made again (refused: completeness.Incomplete), or a plan that no coin can
    run (complete, and no candidate)."""
    if not (cb.STEPS / "orchestration" / "common_record" / r["run"] / f"{r['id']}.json").exists():
        return False
    if (record_dir(r) / "chart_bars.csv.gz").exists():
        return True
    completeness.require(record_dir(r))
    return False


def record_sha256(r):
    """What the rules and the measures read from a candidate's common record, as one sha256: its daily chart file
    (uncompressed: gzip's header holds a time) and step 5's answer on it. A rerun that gives the same days and the same
    answer gives the same sha256."""
    h = hashlib.sha256(gzip.decompress((record_dir(r) / "chart_bars.csv.gz").read_bytes()))
    res = json.loads((cb.STEPS / "orchestration" / "common_record" / r["run"] / f"{r['id']}.json").read_text())
    h.update(json.dumps((res.get("step5") or {}).get("status")).encode())
    return h.hexdigest()


def candidates(books, parts=None):
    """Step 10's list: the paying books with a common record, by key; with the admission "paying_or_calmar_only", also
    the confirmed books whose step 6 failed on the Calmar alone (combine.calmar_only). `parts`: a set's parts (default:
    the rules in force, IN_FORCE: a tool building a new portfolio reads them, never a rule of its own; 2026-12-21)."""
    wide = (parts or PARTS[IN_FORCE]).get("admit") == "paying_or_calmar_only"
    return sorted(r["key"] for r in books if (r.get("kind") == "paying" or (wide and cb.calmar_only(r))) and has_common_record(r))


def enter(keys, rows):
    """(the candidates the live bot could trade, {key: why} for the others): asked before the build (the operator, 2026-12-22)."""
    return tradable(keys, rows)


def versions():
    """Every version listed in INDEX.md, in its order."""
    idx = PORTFOLIOS / "INDEX.md"
    return [m.group(1) for l in (idx.read_text().splitlines() if idx.exists() else []) if (m := VERSION_LINE.match(l))]


def last_list():
    """(the last version built on the common records, its candidates, its rules: RULES_BEFORE when it has none), or
    (None, None, None)."""
    for v in reversed(versions()):
        f = PORTFOLIOS / v / "portfolio.json"
        p = json.loads(f.read_text()) if f.exists() else {}
        if "candidates" in p:
            return v, p["candidates"], p.get("rules", RULES_BEFORE)
    return None, None, None


def next_name():
    return f"v{max([int(m.group(1)) for v in versions() if (m := re.match(r'v(\d+)', v))] or [0]) + 1}"


def cells(rows, keys, data=bx.DATA):
    """Rule 1 on each candidate's common record: the rows of boxes.csv, unrounded (boxes.table: what rules 1 and 2
    read). Written rounded (boxes.for_file)."""
    return bx.table([rows[k] for k in keys], record_dir, data)


def coin_days(weights, rows, records=COMMON):
    """The portfolio's coin-days: every (day, coin) for which at least one of its books has a return; None if none."""
    used = None
    for k in weights:
        cr = cb.coin_returns(rows[k], records)
        if cr is None:
            continue
        idx = cr.ret.dropna().index.unique()
        used = idx if used is None else used.union(idx)
    return used


def close_to_close(coin, data=None):
    """A coin's daily return from its data file: the previous day's close to the day's close; none when the previous
    day is missing from the file."""
    d = pd.read_csv(Path(bx.DATA if data is None else data) / f"kraken_{coin}_1d.csv", usecols=["timestamp", "close"])
    d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    c = d.drop_duplicates("day").set_index("day").close.sort_index()
    return c.asfreq("D").pct_change(fill_method=None).dropna()


def holding_coin_days(weights, rows, records=COMMON, data=None):
    """Each coin's close-to-close return (its data file) on each of the portfolio's coin-days; None with no record."""
    used = coin_days(weights, rows, records)
    if used is None:
        return None
    ret = {c: close_to_close(c, data) for c in sorted(set(used.get_level_values("coin")))}
    return pd.concat(ret, names=["coin", "day"]).swaplevel().reindex(used)


def holding(weights, rows, records=COMMON, data=None):
    """Holding the coins the portfolio trades, equal weight, on its coin-days: each coin's close-to-close return (read
    from the coins' daily data files, so the same whatever the order of the books), the mean over the coins of that
    day. Why this cannot leak: closes read after the fact, for a comparison; no decision uses them."""
    hold = holding_coin_days(weights, rows, records, data)
    return None if hold is None else hold.groupby(level="day").mean().dropna()


def worst_fall(r):
    c = (1 + r).cumprod()
    return float((1 - c / c.cummax()).max())


def at_fall(r, fall=FALL):
    """The card's "return at the risk the operator accepts": the scale k for which the worst fall of k times the daily
    returns is `fall`, and the yearly return of those scaled returns (before any cost of leverage; in no rule). k is
    found by halving an interval: an upper bound doubled until its fall reaches `fall`, then 60 halvings. None when the
    returns never fall."""
    r = r.fillna(0.0)
    if len(r) == 0 or worst_fall(r) <= 0:
        return None
    fall_at = lambda k: 1.0 if (1 + k * r).min() <= 0 else worst_fall(k * r)
    lo, hi = 0.0, 1.0
    while fall_at(hi) < fall:
        lo, hi = hi, hi * 2
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if fall_at(mid) < fall else (lo, mid)
    return {"scale": round(hi, 3), "yearly": round(float((1 + hi * r).prod() ** (365 / len(r)) - 1), 4)}


def measure(weights, rows, records=COMMON, data=None):
    """Step 11 (and step 12 on the final records): the version against holding the same coins; ready when its Sharpe
    is above holding's (`ready`, and `above_0`: its Sharpe above 0, read by step 12's bar; both on the unrounded
    Sharpes, and taken out by the caller before the file is written, as `ready` always was). Also, informative, its scale and yearly return at a worst fall of 20 % (at_fall)."""
    if not weights:
        return {"this version": None, HOLDING: None, "ready": False, "above_0": False, "why": "no book admitted"}
    day, over = cb.portfolio(weights, rows, records)
    by_coin = holding_coin_days(weights, rows, records, data)
    hold = by_coin.groupby(level="day").mean().dropna()
    same = day.index.intersection(hold.index)                 # the same days for both
    day, hold = day.loc[same], hold.loc[same]
    coins = sorted({c for k in weights if (cr := cb.coin_returns(rows[k], records)) is not None
                    for c in cr.index.get_level_values("coin")})
    sv, sh = cb.sharpe(day), cb.sharpe(hold)                  # what the verdicts read: unrounded
    v, h = cb.stats(day), cb.stats(hold)                       # what the file shows: rounded
    return {"this version": {**v, AT_FALL: at_fall(day), "overlap_share": round(over, 4), "coins": coins,
                             "years": f"{day.index.min():%Y}-{day.index.max():%Y}"},
            HOLDING: {**h, "read_from": "the coins' daily data files, on the version's coin-days",
                      "coin_days": len(by_coin), "coin_days_without_a_close_to_close": int(by_coin.isna().sum())},
            "ready": bool(sv > sh), "above_0": bool(sv > 0)}


def honest_cell(name):
    """The version's honest figure (its honest.json, the judge's), as the INDEX shows it; "not judged" without one."""
    f = PORTFOLIOS / name / "honest.json"
    if not f.exists():
        return "not judged"
    h = json.loads(f.read_text())
    if "rules" not in h:
        return f"not judged: {h.get('why', '')}"
    r = next(iter(h["rules"].values()))["figures"]["2018-2026"]
    return f"{r['at_20pct_own_scale']:+.1%} ({r['sharpe']})"


def index_line(name, sha, n_cand, n_books, m, final="not made"):
    v, h = m["this version"], m[HOLDING]
    sharpe = f"{v['sharpe']} ({h['sharpe']})" if v else "-"
    a = v.get(AT_FALL) if v else None
    at = f"{a['yearly']:+.1%} (x {a['scale']})" if a else "-"
    return (f"| {name} | {sha[:10]} | {n_cand} | {n_books} | {sharpe} | {at} | {honest_cell(name)} | "
            f"{'ready' if m['ready'] else 'not ready'} | {final} |")


def judge_rule_of(p):
    """The portfolio rule judge's name for a version's rules (its portfolio.json), or None with the reason."""
    if p.get("rule_set") == "distinct_bets" or p.get("rules") == RULE_SETS["distinct_bets"]:
        return "distinct_bets", None
    r = p.get("rules")
    if not r or "brief order" not in r.get("4 unrelated", "") or "1 / the number" not in r.get("5 weights", ""):
        return None, "built before its rules were recorded, or by rules the judge does not name"
    if "not shown to lose" in r["2 admit"]:
        return "today", None
    if "its return above 0 in each of its boxes" in r["2 admit"]:
        return "today_sign", None
    return None, "its admission is not one the judge names"


def honest(name, python=sys.executable, judge=True):
    """Two figures per version (the operator, 2026-12-17): the portfolio rule judge on the version's own rules, on the
    books made before the version (a register book with a common record and a research chart), step 6 read only on the
    past; written in the version's honest.json, beside the in-sample figure in its measures.json (`figures`), and its
    INDEX line."""
    folder = PORTFOLIOS / name
    p = json.loads((folder / "portfolio.json").read_text())
    rule, why = judge_rule_of(p)
    if not judge and (folder / "honest.json").exists():
        pass                                              # the judgement made, only the figures written again
    elif rule is None:
        cb.write_atomic(folder / "honest.json", json.dumps({"version": name, "why": why}, indent=1) + "\n")
    else:
        r = subprocess.run([python, str(JUDGE), "--rule", rule, "--made-before", p["made_utc"], "--out", str(folder / "honest.json")],
                           capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(f"the judge failed on {name}: {(r.stderr or r.stdout)[-400:]}")
    m = json.loads((folder / "measures.json").read_text())
    again = folder / "measured_again.json"            # the figure the INDEX shows when the version was measured again
    v = ((json.loads(again.read_text()) if again.exists() else m).get("portfolio_coins") or {}).get("this version") or {}
    h = json.loads((folder / "honest.json").read_text())
    m["figures"] = {"in_sample": {"yearly_at_a_20pct_worst_fall": (v.get(AT_FALL) or {}).get("yearly"), "sharpe": v.get("sharpe"),
                                  "read_from": "measured_again.json" if again.exists() else "measures.json (as built)",
                                  "what": "the version's books and weights, on every window of its records: its admission read step 6 on the years judged"},
                    "honest": ({"rule": rule, **{k: x for k, x in next(iter(h["rules"].values()))["figures"].items() if k != "scale"},
                                "universe": h["universe"], "made_before": h["made_before"],
                                "what": "the judge (orchestration/portfolio_rule_judge): the version's rules rebuilt at each window's end on what was known then (step 6 read only on the past), run on the next window, 2018-2026 at one scale"}
                               if rule else {"why": why}),
                    "uncorrected": UNCORRECTED}
    cb.write_atomic(folder / "measures.json", json.dumps(m, indent=1))
    old = next((l for l in (PORTFOLIOS / "INDEX.md").read_text().splitlines() if l.startswith(f"| {name} |")), None)
    cells = [c.strip() for c in old.strip().strip("|").split("|")] if old else None
    if cells:
        cells = cells[:6] + [honest_cell(name)] + cells[-2:]
        write_index_line(name, "| " + " | ".join(cells) + " |")
    return m["figures"]


def add_honest_column():
    """Once: the INDEX's section of versions by rule gets the honest column ("not judged" until judged)."""
    idx = PORTFOLIOS / "INDEX.md"
    lines = idx.read_text().splitlines()
    if HEADER[0] in lines:
        return
    out = []
    for l in lines:
        if l.startswith("| Version | Commit | Candidates |"):
            out += HEADER; continue
        if l.startswith("|---|---|---|---|---|---|---|---|"):
            continue
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if l.startswith("| ") and len(cells) == 8 and not l.startswith("| Version"):
            l = "| " + " | ".join(cells[:6] + ["not judged"] + cells[6:]) + " |"
        out.append(l)
    cb.write_atomic(idx, "\n".join(out) + "\n")


def write_index_line(name, line):
    """The version's line in INDEX.md's section of versions by rule (the section added after the older table)."""
    idx = PORTFOLIOS / "INDEX.md"
    if idx.exists() and SECTION in idx.read_text():
        add_honest_column()
    lines = idx.read_text().splitlines() if idx.exists() else ["# Portfolio versions (every version tried stays listed)"]
    if SECTION not in lines:
        lines += ["", SECTION, ""] + HEADER
    if any(l.startswith(f"| {name} |") for l in lines):
        lines = [line if l.startswith(f"| {name} |") else l for l in lines]
    else:
        lines.append(line)
    cb.write_atomic(idx, "\n".join(lines) + "\n")


def parts_of(version):
    """The rule parts a version was built by (2026-12-21: a tool that replays or re-weights a given version reads its
    rules, never a rule of its own): its portfolio.json's `rule_set`, else the set whose text its `rules` are; a version
    with no such text was built by brief order and rule 5 (every version before 2026-12-20)."""
    p = json.loads((PORTFOLIOS / version / "portfolio.json").read_text())
    name = p.get("rule_set") or next((n for n, r in RULE_SETS.items() if p.get("rules") == r), "brief_order")
    return PARTS[name]


def weigh(parts, keys, rows, cells):
    """The weights of the strategies `keys` by a set's weight rule: rule 5 (1 / the strategies in its most crowded box,
    from rule 1's rows `cells`; a strategy with no box gets none) or equal risk contribution (their common records).
    The one place a tool re-weights a set of strategies (the judge's add and remove, the replays)."""
    if parts["weights"] == "erc":
        return cb.erc_weights(list(keys), alone_on(rows))
    boxes = cb.boxes_of(cells[cells.key.isin(set(keys))])
    return cb.rule5({k: boxes[k] for k in keys if k in boxes})[0]


def alone_on(rows, records=COMMON):
    """Each book's daily return on its own, on a record (rule 6 on it alone): what equal risk contribution reads."""
    return lambda keys: pd.concat({k: cb.portfolio({k: 1.0}, rows, records)[0] for k in keys}, axis=1)


def select(keys, rows, data=bx.DATA, c=None, parts=None):
    """Rules 1, 2, 4 and 5 (rule 3 dropped, 2026-12-01) on the common records of the candidates `keys`: (the rows of boxes.csv, the weights, each book's
    boxes, the box counts, who was left out and why). `c`: rows of boxes.csv already read, for these keys or more.
    `parts`: the rules' parts (PARTS; default the rules in force, IN_FORCE; a tool replaying a given version passes
    that version's, `parts_of`)."""
    parts = parts or PARTS[IN_FORCE]
    c = cells(rows, keys, data) if c is None else c[c.key.isin(set(keys))]
    known = c[c.regime.notna()] if "regime" in c.columns else c.iloc[0:0]
    if known.empty:
        return c, {}, {}, {}, [f"not admitted (no record on this machine): {k}" for k in keys]
    return (c, *cb.choose([rows[k] for k in keys], known, related=cb.related_on(rows, COMMON, data), parts=parts,
                          alone=alone_on(rows)))


def books_of(weights):
    """The strategies held and their weights as a version writes them: what makes two versions the same."""
    return {k: round(w, 4) for k, w in weights.items()}


def build(name, keys, rows, data=bx.DATA, sha256=None, why=None, rule_set=None, selected=None, not_tradable=None):
    """Step 10's version from the candidates `keys`, then step 11's measures; writes the version's folder and line.
    `sha256`: each candidate's record_sha256; `why`: what changed since the last version; `rule_set`: a name of
    RULE_SETS (default the set in force); `selected`: `select`'s answer when already made; `not_tradable`: {key: why} of the
    candidates the live bot could not trade, listed in the version."""
    rule_set = rule_set or IN_FORCE
    rules = RULES if rule_set == IN_FORCE else RULE_SETS[rule_set]          # the set in force: RULES, read at the call
    c, weights, boxes, crowd, log = selected or select(keys, rows, data, parts=PARTS[rule_set])
    log = list(log) + [f"not tradable live ({w}): {k}" for k, w in sorted((not_tradable or {}).items())]
    out = PORTFOLIOS / name; out.mkdir(parents=True, exist_ok=True)
    sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=cb.STEPS).stdout.strip()
    bx.for_file(c).to_csv(out / "boxes.csv", index=False)       # rounded for a reader; the rules read `c`
    cb.write_atomic(out / "portfolio.json", json.dumps({"version": name, "made_utc": cb.utc_now(), "commit": sha,
        "records": "common", "research_to": json.loads(RESEARCH_WINDOWS.read_text())[-1]["test"]["end"], "candidates": list(keys), "rules": rules, **({} if rule_set == "brief_order" else {"rule_set": rule_set}),
        "records_sha256": sha256 if sha256 is not None else {k: record_sha256(rows[k]) for k in keys}, "built_because": why or [],
        "books": [{"key": k, "weight": round(w, 4), "boxes": [f"{p} {s}" for p, s in boxes[k]]}
                  for k, w in sorted(weights.items(), key=lambda x: (-x[1], x[0]))],
        "box_counts": {f"{p} {s}": n for (p, s), n in sorted(crowd.items())}, "left_out": log}, indent=1))
    m = {"portfolio_coins": measure(weights, rows, data=data),
         "ready_rule": f"ready when this version's Sharpe after costs is above {HOLDING} (common/data_use.md, step 11)"}
    m["ready"] = m["portfolio_coins"].pop("ready")
    m["portfolio_coins"].pop("above_0")
    cb.write_atomic(out / "measures.json", json.dumps(m, indent=1))
    if weights:                                          # the sizing factors (common/sizing.md, topic 66), on the version's coins
        cb.write_atomic(out / "sizing.json", json.dumps({"version": name, "commit": sha, "made_utc": cb.utc_now(),
                                                         **sz.factors(*sz.frames(weights, rows))}, indent=1) + "\n")
    write_index_line(name, index_line(name, sha, len(keys), len(weights), {**m["portfolio_coins"], "ready": m["ready"]}))
    return weights, m


def update(data=bx.DATA):
    """Step 10: the next version when the list of candidates, the rules or a candidate's record changed; (its name, its
    measures) or (None, why)."""
    books = json.loads((cb.REG / "books.json").read_text())
    rows = {r["key"]: r for r in books}
    keys, out = enter(candidates(books, PARTS[IN_FORCE]), rows)
    if not keys:
        return None, "no candidate has a common record and can be traded live: no version"
    last, before, rules = last_list()
    sha256 = {k: record_sha256(rows[k]) for k in keys}
    p = json.loads((PORTFOLIOS / last / "portfolio.json").read_text()) if last else {}
    seen = PORTFOLIOS / UNCHANGED                        # what was last looked at and gave the same version again
    seen = json.loads(seen.read_text()) if seen.exists() else {}
    if last and seen.get("same_as") == last:
        before, rules, p = seen["candidates"], seen["rules"], {**p, "records_sha256": seen["records_sha256"]}
    old = p.get("records_sha256") if last else None
    why = ([] if before == keys else ["the list of candidates"]) + ([] if rules == RULES else ["the rules"])
    if old is None:
        why.append("the records (the last version kept none)")
    else:
        changed = [k for k in keys if k in old and old[k] != sha256[k]]
        if changed:
            why.append(f"the records of {len(changed)} candidates: " + ", ".join(changed))
    if not why:
        return None, f"the list of candidates ({len(keys)}), the rules and the records are those of {last}: no new version"
    selected = select(keys, rows, data, parts=PARTS[IN_FORCE])
    if last and books_of(selected[1]) == {b["key"]: b["weight"] for b in p["books"]}:      # the build gives nothing new (path_to_live.md)
        cb.write_atomic(PORTFOLIOS / UNCHANGED, json.dumps({"same_as": last, "looked_utc": cb.utc_now(), "because": why, "candidates": keys,
                                                            "rules": RULES, "records_sha256": sha256}, indent=1) + "\n")
        return None, f"{'; '.join(why)} changed; the same strategies and weights as {last}: nothing new"
    name = next_name()
    _, m = build(name, keys, rows, data, sha256, why, selected=selected, not_tradable=out)
    return name, m


def measure_again(name, data=None):
    """A version already built, its books and weights as stored, measured by the current measures: writes
    `measured_again.json` beside its `measures.json` (untouched) and rewrites its INDEX line (its final-test cell kept)."""
    folder = PORTFOLIOS / name
    p = json.loads((folder / "portfolio.json").read_text())
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    weights = {b["key"]: b["weight"] for b in p["books"]}
    pc = measure(weights, rows, data=data)
    pc.pop("above_0")
    sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=cb.STEPS).stdout.strip()
    m = {"version": name, "measured_utc": cb.utc_now(), "commit": sha,
         "what": "the version's books and weights as stored in portfolio.json, measured by the measures of this commit",
         "ready": pc.pop("ready"), "portfolio_coins": pc}
    cb.write_atomic(folder / "measured_again.json", json.dumps(m, indent=1))
    old = next((l for l in (PORTFOLIOS / "INDEX.md").read_text().splitlines() if l.startswith(f"| {name} |")), None)
    final = old.rsplit("|", 2)[1].strip() if old else "not made"
    write_index_line(name, index_line(name, p["commit"], len(p["candidates"]), len(weights), {**pc, "ready": m["ready"]}, final))
    return m


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--measure-again", nargs="+", metavar="VERSION", default=[])
    a.add_argument("--rules", choices=sorted(RULE_SETS), help="build one version by this rule set, on its candidates")
    a.add_argument("--honest", nargs="+", metavar="VERSION", default=[], help="the honest figure of these versions (the judge)")
    a.add_argument("--name", help="with --rules: the version's name (not 'v' and a number: those are the set in force's)")
    args = a.parse_args()
    if args.honest:
        add_honest_column()
        for v in args.honest:
            f = honest(v)
            h = f["honest"]
            print(f"update: {v}: in sample {f['in_sample']['yearly_at_a_20pct_worst_fall']}; honest "
                  + (f"{h['2018-2026']['at_20pct_own_scale']} (Sharpe {h['2018-2026']['sharpe']})" if "2018-2026" in h else h.get("why", "")), flush=True)
        return
    if args.rules:
        if not args.name or OWN_NAME.match(args.name):
            sys.exit("update: --rules needs --name, not starting with 'v' and a number (the set in force's versions)")
        books = json.loads((cb.REG / "books.json").read_text())
        rows = {r["key"]: r for r in books}
        keys, out = enter(candidates(books, PARTS[args.rules]), rows)
        weights, m = build(args.name, keys, rows, rule_set=args.rules, why=[f"asked by name: the rules {args.rules!r}"], not_tradable=out)
        v = m["portfolio_coins"]["this version"]
        print(f"update: {args.name} built by the rules {args.rules!r}: {len(keys)} candidates, {len(weights)} books; "
              f"Sharpe {v['sharpe'] if v else '-'}; at a 20 % worst fall {v[AT_FALL] if v else '-'}")
        return
    for v in args.measure_again:
        m = measure_again(v)
        pc = m["portfolio_coins"]
        print(f"update: {v} measured again; {'ready' if m['ready'] else 'not ready'} (Sharpe {pc['this version']['sharpe']}, "
              f"holding {pc[HOLDING]['sharpe']}; at a 20 % worst fall {pc['this version'][AT_FALL]})")
    if args.measure_again:
        return
    name, m = update()
    if name is None:
        print(f"update: {m}")
    else:
        v = m["portfolio_coins"]["this version"]
        why = json.loads((PORTFOLIOS / name / "portfolio.json").read_text())["built_because"]
        try:                                               # two figures per version (the operator, 2026-12-17)
            f = honest(name)["honest"]
            print(f"update: {name}'s honest figure: " + (f"{f['2018-2026']['at_20pct_own_scale']} at a 20 % worst fall, 2018-2026"
                                                          if "2018-2026" in f else f.get("why", "")))
        except Exception as e:                             # recorded, not a gate: the version stands without it
            print(f"update: {name}'s honest figure not made: {e}")
        print(f"update: {name} built; {'ready' if m['ready'] else 'not ready'} for the final test"
              + (f" (Sharpe {v['sharpe']}, holding {m['portfolio_coins'][HOLDING]['sharpe']})" if v else "")
              + f"; changed: {'; '.join(w.split(':')[0] for w in why)}")
        # the version's analysis (orchestration/portfolio_analysis/card.md): by period, box and category, and the
        # next run's direction; it decides nothing for step 11
        r = subprocess.run([sys.executable, str(cb.STEPS / "orchestration" / "portfolio_analysis" / "helper" / "analyse_portfolio.py"),
                            name], capture_output=True, text=True)
        print(f"update: analysis of {name}: exit {r.returncode}; {((r.stdout + r.stderr).strip().splitlines() or [''])[-1][:200]}")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
