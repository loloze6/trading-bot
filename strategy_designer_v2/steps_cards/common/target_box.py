"""A run's target box (common/target_box.md): the rule that chooses it, the run's file, the theme note that carries it
into the prompts, the check of a boxed run's brief, and whether an idea acts in it (visibility only).

  VENV_PYTHON common/target_box.py            the rule on today's map: the twelve boxes' counts, shares and scores

Why this cannot leak: the choice reads finished records (the register, the last portfolio's box reading) before a run
starts; the note, the brief's check and the field read header lines. No bar of a run's data is read.
"""
import functools, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parent
sys.path.insert(0, str(HERE))
from lib import header_fields, side_name, write_atomic, utc_now  # noqa: E402
from regime import regime_name, REGIMES  # noqa: E402

SIDES = ("long", "short")
BOXES = [(p, s) for p in REGIMES for s in SIDES]          # the twelve boxes, in the map's order
BRIEF_SIDE = {"long only": ("long",), "short only": ("short",), "long and short": SIDES}


def box_file(run, steps=STEPS):
    return steps / "orchestration" / "loop" / run / "target_box.json"


def run_direction(run, steps=STEPS):
    """The run's direction (common/direction.md): its file as written, with its box (`regime`, `side`) and its kinds
    of idea (`kinds`), each optional; None for a run given neither."""
    p = box_file(run, steps)
    return json.loads(p.read_text()) if p.exists() else None


def run_box(run, steps=STEPS):
    """The run's target box {regime, side, ...}, or None (a run without one, or given the kinds of idea only)."""
    d = run_direction(run, steps)
    return d if d and d.get("regime") else None


def parse_box(text):
    """'rising agitated, long' -> ('rising agitated', 'long'); None when it is not one of the twelve boxes."""
    words = re.findall(r"[a-z]+", (text or "").lower())
    sides = [w for w in words if w in SIDES]
    prof = regime_name(" ".join(w for w in words if w not in SIDES))
    return (prof, sides[0]) if len(sides) == 1 and prof in REGIMES else None


def box_name(box):
    return f"{box['regime']}, {box['side']}"


def holds(regime, box_regime):
    """Whether a named regime holds the box's regime: it is that regime or a wider one ('rising' and 'agitated' hold
    'rising agitated'; 'rising calm' does not). No regime: no."""
    return bool(regime) and all(w in box_regime.split() for w in regime.split())


# --- the theme note: the box in every prompt that writes ideas --------------------------------------------------

def theme_note(run, steps=STEPS):
    """The run's direction as part of the brief's theme (common/theme.md, common/direction.md), pasted after the brief
    wherever a prompt is given one (step 1 for a run, step 2, every step 7 line): the box, then the kinds the portfolio
    lacks (a variety run), then the kinds of idea, each when the run was given it. Empty for a run given none: the
    prompt as before."""
    d = run_direction(run, steps) or {}
    return box_note(d) + lacking_note(d.get("lacking")) + kinds_note(d.get("kinds"))


# The questions a direction may name, in the order of common/idea_category.md, and the section that defines each.
KIND_QUESTIONS = {"source_of_return": ("source", "Question 2.", "why the idea should earn (its source of return)"),
                  "horizon": ("horizon", "Question 4.", "how long a position is held (its horizon)")}


# The questions the kinds the portfolio lacks are read on (common/direction.md, "The kinds the portfolio lacks"): what
# an idea watches and why it should earn, each value of the standard's fixed list.
LACKING_QUESTIONS = {"information": ("information", "Question 1.", "what information the idea uses"),
                     "source_of_return": ("source", "Question 2.", "why the idea should earn (its source of return)")}


def category_words(question, steps=STEPS):
    """{value: its business definition}, read from the question's table in common/idea_category.md (the definition
    column only: the prompts get the standard's words, no example)."""
    text = (HERE / "idea_category.md").read_text()          # the definition in force, beside this file
    sec = text.split("## " + {**KIND_QUESTIONS, **LACKING_QUESTIONS}[question][1], 1)[1].split("\n## ", 1)[0]
    rows = re.findall(r"^\| \*\*(.+?)\*\* \| (.+?) \|", sec, re.M)
    return {v: d.strip() for v, d in rows}


def kinds_note(kinds, steps=STEPS):
    """The kinds of idea a run is given (common/direction.md), each with its standard definition; empty without."""
    kinds = {q: v for q, v in (kinds or {}).items() if v}
    if not kinds:
        return ""
    lines = []
    for q, vals in kinds.items():
        words = category_words(q, steps)
        lines.append(f"- {KIND_QUESTIONS[q][2]}: " + "; ".join(f"{v} ({words.get(v, '')})" for v in vals))
    return ("\n[THE KINDS OF IDEA THIS RESEARCH LOOKS FOR: PART OF THE BRIEF'S THEME]\n"
            "The ideas tested so far leave these kinds of idea empty where this research looks. They are part of the "
            "brief's theme: every idea you write is of these kinds, for each question named here:\n"
            + "\n".join(lines) + "\n")


def lacking_note(lacking, steps=STEPS):
    """A variety run's part of the theme note (common/direction.md, "A variety run"): the kinds the portfolio lacks,
    each with its standard definition; empty when the run was given none (a normal run: the note as before)."""
    lacking = {q: v for q, v in (lacking or {}).items() if v}
    if not lacking:
        return ""
    lines = []
    for q, vals in lacking.items():
        words = category_words(q, steps)
        lines.append(f"- {LACKING_QUESTIONS[q][2]}: " + "; ".join(f"{v} ({words.get(v, '')})" for v in vals))
    return ("\n[THE KINDS OF IDEA THIS RESEARCH LOOKS FOR: PART OF THE BRIEF'S THEME]\n"
            "This research looks for ideas of these kinds, which none of the portfolio's strategies has:\n"
            + "\n".join(lines) + "\n"
            "They are part of the brief's theme: every idea you write uses one of the information named here, or earns "
            "for one of the reasons named here.\n")


def lacking_kinds(v, steps=STEPS):
    """The kinds portfolio version `v` lacks (common/direction.md): for questions 1 and 2 of common/idea_category.md,
    the values of the standard's list that none of its strategies has (a strategy's category, as the portfolio's
    analysis reads it; a combination such as "price + volume" holds each of its values). {question: [values]}, in the
    standard's order; a question with none lacking has an empty list."""
    sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
    import analyse_portfolio as ap
    import idea_category as IC
    _, rows, weights = ap.version(str(v), steps)
    cats = [ap.category_of(rows[k], steps) for k in weights]
    standard = {"information": IC.INFORMATION, "source_of_return": IC.SOURCES}
    held = {q: {x for c in cats for x in ap.values(c, q)} for q in standard}
    return {q: [x for x in vals if x not in held[q]] for q, vals in standard.items()}


DATA = STEPS.parents[1] / "trading-bot" / "local_data"


def md_table(path, heading):
    """The rows of the first table under `heading` in a card: [[cell, ...], ...], bold marks removed (the card is the
    one place the rule's table lives; the code reads it, as category_words reads idea_category.md)."""
    sec = path.read_text().split(heading, 1)[1]
    start = next(i for i, l in enumerate(sec.splitlines()) if l.strip().startswith("|"))
    block = []
    for l in sec.splitlines()[start:]:
        if not l.strip().startswith("|"):
            break
        block.append([c.strip().strip("*").strip() for c in l.strip().strip("|").split("|")])
    return block[2:]                                      # without the header and its rule


def available_information(data=DATA):
    """The information the workflow's data provides to a strategy (common/data_available.md, "The information the data
    provides"): what a strategy is HANDED (2026-12-17): the columns of a bar the engine gives a strategy
    (handed_bar_columns) that hold a value in the Kraken bar files, and the feeds the bot builds for the workflow's
    coins that hold a value (feed_columns, a family by its name), each classed by the card's table. A column the files hold but the engine
    does not hand a strategy (number_of_trades, close_time...) is not provided.
    (the question 1 values, in the standard's order; the columns with values the table does not class)."""
    import pandas as pd
    import idea_category as IC
    classed = {r[0]: r[1] for r in md_table(HERE / "data_available.md", "## The information the data provides")}
    handed = handed_bar_columns()
    have, unclassed = set(), set()
    for f in sorted(Path(data).glob("kraken_*.csv")):
        d = pd.read_csv(f)
        for c in d.columns:
            if d[c].notna().any() and not (d[c] == 0).all():
                if c not in classed:
                    unclassed.add(c)                     # shown, never guessed
                elif c in handed:
                    have.add(classed[c])
    for c, v in feed_columns(data).items():
        if v:
            (have.add(classed[c]) if c in classed else unclassed.add(c))
    return [x for x in IC.INFORMATION if x in have], sorted(unclassed)


def _bot():
    bot = str(STEPS.parents[1] / "trading-bot")
    if bot not in sys.path:
        sys.path.insert(0, bot)


def handed_bar_columns():
    """The columns of a bar the engine hands a strategy, asked from the engine itself (CandleBuilder, the one candle
    engine of backtest and live: a strategy's bars are its completed candles), never written here."""
    _bot()
    import datetime
    import pandas as pd
    from data.data_manager import CandleBuilder
    b = CandleBuilder(interval_seconds=3600)
    for h in (0, 1):
        b.add_row(pd.Series({"timestamp": datetime.datetime(2020, 1, 1, h), "open": 1.0, "high": 1.0, "low": 1.0,
                             "close": 1.0, "volume": 1.0}), "X")
    return list(b.get_candle_history("X", 1).columns)


def feed_columns(data=DATA):
    """Whether each feed the bot can register (trading-bot/data/feed_registry.py, FEED_REGISTRY) holds a value for the
    workflow's coins (feed name -> bool): built as a backtest builds it, from the local files only (no exchange call),
    for the first portfolio coin (coins.py) over the last 90 days of its daily file; a feed family (the other coins of
    the run's list) with the portfolio group as the list, holding a value when one of its columns does; a feed that
    cannot be built there holds none. Empty when `data` is not the folder the bot reads.
    Why this cannot leak: it reads whether the columns hold values, never a value used by a decision."""
    if Path(data).resolve() != DATA.resolve():
        return {}
    _bot()
    import logging
    import pandas as pd
    import coins
    from data.feed_registry import BAR, FEED_FAMILIES, FEED_REGISTRY, FEED_WINDOW_SECONDS
    logging.getLogger("trading_bot").setLevel(logging.ERROR)
    coin_list = [f"{c}USD" for c in coins.portfolio_group()]
    symbol = coin_list[0]
    last = pd.read_csv(Path(data) / f"kraken_{symbol}_1d.csv", usecols=["timestamp"])["timestamp"].iloc[-1]
    end = pd.Timestamp(last).normalize()
    start = end - pd.Timedelta(days=90)
    out = {}
    for name, factory in FEED_REGISTRY.items():
        try:
            kw = {"bar_seconds": 86400} if FEED_WINDOW_SECONDS[name] == BAR else {}
            if name in FEED_FAMILIES:
                kw["coin_list"] = coin_list
            fetcher = factory([symbol], str(start.date()), str(end.date()), str(DATA), exchange="kraken", **kw)
            fetcher.remote = False                       # the local files only, as a backtest reads them
            frame = fetcher.get_data(symbol)
            if frame.empty:                              # a market-wide feed (fear_greed, sp500...) is stored under
                every = fetcher.get_data()               # its own name: read as the engine does (DataManager)
                frame = next(iter(every.values()), pd.DataFrame()) if isinstance(every, dict) else every
            cols = fetcher.columns if name in FEED_FAMILIES else [name]
            out[name] = bool(any(c in frame.columns and frame[c].notna().any() for c in cols))
        except Exception:                                # not buildable from the files: it holds no value here
            out[name] = False
    return out


def workflow_venue():
    """The workflow's (exchange, the feeds it drops): 04_backtest's VENUE, resolved by the engine's own resolver
    (moved here from reasoning/information/helper/catalogue.py on 2026-12-17, so that the catalogue and `feed_files`
    read one definition)."""
    import ast
    import importlib.util
    tree = ast.parse((STEPS / "04_backtest" / "helper" / "run_backtest.py").read_text())
    venue = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                 and any(getattr(t, "id", None) == "VENUE" for t in n.targets))
    # The engine's resolver, loaded from its file: another helper's `backtest` module (live_preparation/coin_choice)
    # can hold the name in the same process (common/portfolio_book.py), so the package is not imported by name.
    spec = importlib.util.spec_from_file_location("engine_venue_resolver",
                                                  STEPS.parents[1] / "trading-bot" / "backtest" / "venue_resolver.py")
    venue_resolver = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(venue_resolver)
    r = venue_resolver.resolve(*venue) or {}
    return r.get("exchange", venue[0]), r.get("drop_feeds", [])


def feed_files(data=DATA):
    """The files the engine reads for each feed it fetches from outside and stores (trading-bot/data/feed_registry.py:
    a fetcher with `outside_source`), on the workflow's venue, one per coin with Kraken daily bars, existing or not
    ({feed: [path, ...]}): the names the engine's own fetcher gives for that venue (the funding of Kraken is read from
    krakenfutures_<SYMBOL>_funding_1h.csv). A feed the venue drops, or one computed from the bars (BAR), is left out."""
    _bot()
    import logging
    from data.feed_registry import FEED_REGISTRY, FEED_WINDOW_SECONDS
    logging.getLogger("trading_bot").setLevel(logging.ERROR)
    exchange, dropped = workflow_venue()
    symbols = sorted(p.name[len(exchange) + 1:-len("_1d.csv")] for p in Path(data).glob(f"{exchange}_*_1d.csv"))
    out = {}
    for name, factory in FEED_REGISTRY.items():
        if name in dropped or isinstance(FEED_WINDOW_SECONDS.get(name), str) or not symbols:  # BAR: computed
            continue
        fetcher = factory(symbols[:1], "2020-01-01", "2020-01-02", data_dir=str(data), exchange=exchange)
        if getattr(fetcher, "outside_source", True):
            out[name] = sorted({Path(fetcher._csv_path(sym)) for sym in symbols})
    return out


def data_text(provided=None):
    """The steps' picture of the data (common/data_available.md, "What a strategy can read, per information"), rendered
    from the rows of the information provided (`provided`: question 1 values; None: available_information()):
    {"DATA_PROVIDED": the data block of steps 1 and 2, "DATA_RULE": idea_definition.md's rule}. One rendering for
    every step: what becomes provided reaches them with no other edit."""
    rows = md_table(HERE / "data_available.md", "## What a strategy can read, per information")
    provided = available_information()[0] if provided is None else list(provided)
    reads = [(info, can) for info, can, _ in rows if info in provided]
    cannot = [can for info, can, _ in rows if info not in provided] + [no for _, _, no in rows if no]
    read_text = "; ".join(f"{info}: {can}" for info, can in reads)
    cannot_text = "; ".join(cannot)
    block = (f"The theory will be researched by testing it on historical bars of crypto coins traded on spot exchanges. "
             f"At each bar's close, a strategy on a coin reads only this: {read_text}. Each coin is tested on what it "
             f"reads, one coin at a time, so the theory must be about what one coin's reading shows; it may name "
             f"several coins, as long as it holds for each of them separately. A strategy cannot read, so a theory "
             f"cannot rest on: {cannot_text}.")
    rule = (f"is about one coin at a time: what we would see in what a strategy reads of that coin "
            f"({', '.join(info for info, _ in reads)}); never in what it cannot read: {cannot_text};")
    return {"DATA_PROVIDED": block, "DATA_RULE": rule}


def kept_kinds(lacked, available):
    """The kinds kept for a variety run (common/direction.md, "Only what the workflow's data can provide"): the lacked
    information the data provides, and the lacked sources one of whose needed information it provides."""
    needs = {r[0]: [x.strip() for x in r[1].split(",")] for r in
             md_table(HERE / "direction.md", "- **Only what the workflow's data can provide**")}
    return {"information": [x for x in lacked.get("information", []) if x in available],
            "source_of_return": [x for x in lacked.get("source_of_return", []) if set(needs.get(x, [])) & set(available)]}


def lacking_part(lacking):
    """The kinds lacked as `--target-box` parts ("lacking information: a, b; lacking source: c"); "" when none."""
    return "; ".join(f"lacking {LACKING_QUESTIONS[q][0]}: {', '.join(v)}" for q, v in (lacking or {}).items() if v)


def box_note(box):
    """The box's part of the theme note (target_box.md); empty when the run was given no box."""
    if not box or not box.get("regime"):
        return ""
    p, s = box["regime"], box["side"]
    return (f"\n[THE MARKET AND SIDE OF THIS RESEARCH: PART OF THE BRIEF'S THEME]\n"
            f"This research is about one regime and one side: {p} markets, {s} positions. The regime is where the "
            f"coin has been (its trend and swing over past months), not a forecast: a {s} position in a {p} market "
            f"earns only when the idea's own signal says the next move goes its way; the regime's name does not say "
            f"it. The regime and the side are part of the "
            f"brief's theme. Every idea you write keeps to them: its situation is in a {p} market, and it says so in a "
            f"`regime: {p}` line; its position is {s} only, and it says so in a `side: {s}` line. A pattern off the "
            f"brief's theme is looked for in {p} markets, "
            f"for {s} positions, only. A brief written for this research has both in its header: `regime: {p}` and "
            f"`side: {s} only`.\n")


# --- the check of a boxed run's brief ---------------------------------------------------------------------------

def brief_sides(text):
    """The sides a brief names (its `side:` header line): ('long',), ('short',), both, or () when it names none."""
    return BRIEF_SIDE.get(header_fields(text).get("side", "").strip().lower(), ())


def brief_refusal(text, box):
    """Why a boxed run cannot start from this brief (common/target_box.md), or None: its header must name a regime
    (`regime:`) holding the box's, and a side (`side:`) including the box's."""
    prof, sides = regime_name(header_fields(text).get("regime")), brief_sides(text)
    why = []
    if not holds(prof, box["regime"]):
        why.append(f"its regime line names {prof or 'no regime'}, which does not hold {box['regime']}")
    if box["side"] not in sides:
        why.append(f"its side line names {' and '.join(sides) or 'no side'}, not {box['side']}")
    return "; ".join(why) or None


# --- the idea's side, and whether an idea acts in the box (visibility) ---------------------------------------------

def brief_file(brief_id, run, steps=STEPS):
    """An idea's brief: the run's copy, else step 1's lists (the first by name); None when it is not found."""
    hits = [steps / "01_brief" / run / "briefs" / f"{brief_id}.md"] + sorted(steps.glob(f"01_brief/*/briefs/{brief_id}.md"))
    return next((h for h in hits if h.exists()), None)


def earlier_sides(steps=STEPS):
    """The earlier ideas' sides file (common/earlier_idea_sides.json): {idea id: its record}; empty when there is none."""
    f = steps / "common" / "earlier_idea_sides.json"
    return _read_sides(f, f.stat().st_mtime_ns) if f.exists() else {}


@functools.lru_cache(maxsize=4)
def _read_sides(path, mtime):
    return json.loads(path.read_text())["ideas"]


def idea_side(text, run, steps=STEPS, idea_id=None, use_file=True):
    """What an idea (its file's text) bets (common/target_box.md, "The idea's side"), read in this order: (1) its own
    `side:` line (long, short or both); (2) for an idea written before that line existed, its brief's "long only" or
    "short only"; (3) the earlier ideas' sides file, by the idea's id; else None (unknown, and `unknown` in the file stays
    unknown). A brief's "long and short", or no side line, tells nothing of one idea's bet."""
    h = header_fields(text)
    own = side_name(h.get("side"))
    if own:
        return own
    f = brief_file(h.get("brief", ""), run, steps)
    sides = brief_sides(f.read_text()) if f else ()
    if len(sides) == 1:
        return sides[0]
    if use_file and idea_id:
        return side_name(earlier_sides(steps).get(idea_id, {}).get("side"))
    return None


def in_box(text, run, box, steps=STEPS, idea_id=None):
    """Whether an idea (its file's text) acts in the box: its `regime:` line holds the box's regime, and its own side
    is the box's side. Recorded, never used to refuse or filter (the operator, 2026-11-27)."""
    return (holds(regime_name(header_fields(text).get("regime")), box["regime"])
            and idea_side(text, run, steps, idea_id) == box["side"])


# --- the ideas already written in the box (next steps B13) ------------------------------------------------------

def answered(steps=STEPS):
    """The ideas with a step 5 answer in some run (every run's `orchestration/run_idea/*/table.json`)."""
    out = set()
    for f in steps.glob("orchestration/run_idea/*_run/table.json"):
        out |= {r["idea"] for r in json.loads(f.read_text()) if r.get("step5")}
    return out


def box_ideas(run, box, steps=STEPS):
    """The untested ideas of every other run that name the box exactly and whose side is known and is the box's
    (common/target_box.md, B13 and "The idea's side"): [(their run, the idea file)], one per id (the first run by
    name), none already written in `run`."""
    sys.path.insert(0, str(steps / "orchestration" / "select_next" / "helper"))
    from select_next import written_in
    done, have, out = answered(steps), {f.stem for f in written_in(run, steps)}, {}
    runs = sorted({p.parent.name for p in steps.glob("02_ideation/*_run/ideas")}
                  | {p.parents[1].name for p in steps.glob("07?_*/*_run/*/ideas")})
    for r in runs:
        if r == run:
            continue
        for f in written_in(r, steps):
            if f.stem in done or f.stem in have or f.stem in out:
                continue
            text = f.read_text()
            if regime_name(header_fields(text).get("regime")) == box["regime"] and idea_side(text, r, steps, f.stem) == box["side"]:
                out[f.stem] = (r, f)
    return list(out.values())


# --- the rule that chooses it -----------------------------------------------------------------------------------

def map_strategies(steps=STEPS):
    """The regime map's strategies: the register's paying books, each with the regime its idea names and its side."""
    sys.path.insert(0, str(steps / "orchestration" / "ideas_similarities_check" / "helper"))
    import ideas_similarities_check as isc
    reg = steps / "orchestration" / "ideas_similarities_check" / "register"
    return [{**r, "named": isc.book_regime(r, steps)} for r in isc.books(reg) if r["kind"] == "paying"]


def market_shares(steps=STEPS):
    """The market's share of each regime on the portfolio's coins and days: the last portfolio version built on the
    common records (common/data_use.md, steps 9 and 10: the 25 portfolio coins, 2016-2026), its `boxes.csv` (the box
    reader on each candidate's common record), each candidate counted once. ({regime: share}, version, candidates)."""
    import pandas as pd
    sys.path.insert(0, str(steps / "orchestration" / "combine" / "helper"))
    import update
    v = update.last_list()[0]
    if v is None:
        sys.exit("no portfolio version built on the common records: the rule has no share of market days")
    rows = pd.read_csv(update.PORTFOLIOS / v / "boxes.csv")
    rows = rows[(rows.box_side == "long") & rows.market.notna()]
    per = rows.groupby("regime").market.mean()
    return {p: float(per.get(p, 0.0)) for p in REGIMES}, v, rows.key.nunique()


def choose(steps=STEPS, strategies=None, shares=None):
    """The rule (common/target_box.md): {'box': (regime, side), 'table': [one row per box, the winner first], ...}."""
    strategies = map_strategies(steps) if strategies is None else strategies
    version = read = None
    if shares is None:
        shares, version, read = market_shares(steps)
    table = []
    for p, s in BOXES:
        on = [r for r in strategies if r.get("side") in (s, "both")]
        n = sum(1 for r in on if r.get("named") == p)
        table.append({"regime": p, "side": s, "named_exactly": n, "in_map": sum(1 for r in on if holds(r.get("named"), p)),
                      "share": round(shares[p], 4), "score": round(shares[p] / (1 + n), 4)})
    table.sort(key=lambda r: (-r["score"], -r["share"], r["in_map"]))
    return {"box": (table[0]["regime"], table[0]["side"]), "table": table, "strategies": len(strategies),
            "shares_from": version, "candidates_read": read}


def by_money(need, supply):
    """The direction's rule (common/direction.md, since 2026-12-02): for each box, score = need - supply, the money left
    (points). need: what a full position on the box's side made on the portfolio's coin-days in the box; supply: what the
    portfolio took there. {'box': (regime, side) or None, 'table': [one row per box, the winner first]}. The highest
    score wins; ties (equal to the hundredth of a point, as recorded) go to the larger need, then the map's order. No
    box is recommended when the highest score is 0 or less: the portfolio already takes all the money there was."""
    table = []
    for i, (p, s) in enumerate(BOXES):
        n, t = round(float(need.get((p, s), 0.0)), 2), round(float(supply.get((p, s), 0.0)), 2)
        table.append({"regime": p, "side": s, "need": n, "supply": t, "score": round(n - t, 2), "_order": i})
    table.sort(key=lambda r: (-r["score"], -r["need"], r["_order"]))
    for r in table:
        del r["_order"]
    best = table[0]
    return {"box": (best["regime"], best["side"]) if best["score"] > 0 else None, "table": table}


def money_table_md(table):
    """The twelve boxes by the money (common/direction.md), the winner first."""
    lines = ["| Rank | Box | Need: a full position there (points) | Supply: the portfolio took (points) | Score = need - supply, the money left |",
             "|---|---|---|---|---|"]
    lines += [f"| {i} | {r['regime']}, {r['side']} | {r['need']:+.2f} | {r['supply']:+.2f} | {r['score']:+.2f} |"
              for i, r in enumerate(table, 1)]
    return "\n".join(lines)


# --- the failed tries (common/direction.md, "The failed tries"; topic 60, the operator, 2026-12-02) -----------------

def last_candidates():
    """The candidates of the last portfolio version built on the common records (its `portfolio.json`), as keys."""
    sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
    import update
    return set(update.last_list()[1] or [])


def failed_tries(steps=STEPS, tried=None, candidates=None):
    """{(regime, side): the ideas tried in the box whose book is not a candidate} (common/direction.md). An idea is
    tried and placed as the direction's visibility table places it (`portfolio_analysis`, `tried_ideas`: a step 5
    verdict and a config; its plan names the box's regime exactly; its side is the box's or both); it became a
    candidate when its book's key (`<run>__<plan id>`) is in the last version's candidates. Read when a box is chosen,
    not when the version was analysed: a run that adds no candidate makes no version, and its tries must still count."""
    if tried is None:
        sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
        import analyse_portfolio
        tried = analyse_portfolio.tried_ideas(steps)
    candidates = last_candidates() if candidates is None else set(candidates)
    out = {b: 0 for b in BOXES}
    for x in tried:
        if x.get("regime") in REGIMES and f"{x['run']}__{x['id']}" not in candidates:
            for s in SIDES:
                if x.get("side") in (s, "both"):
                    out[(x["regime"], s)] += 1
    return out


def ranking(table, failed):
    """The direction's ranking (common/direction.md): the analysis's twelve boxes (need, supply, score = the money
    left), each with its failed tries and `ranked` = score / (1 + failed tries), to the hundredth; highest first, ties
    to the larger need, then the map's order (by_money's ties). With no failed try anywhere, by_money's order."""
    order = {b: i for i, b in enumerate(BOXES)}
    rows = [{**r, "failed": int(failed.get((r["regime"], r["side"]), 0)),
             "ranked": round(r["score"] / (1 + int(failed.get((r["regime"], r["side"]), 0))), 2)} for r in table]
    return sorted(rows, key=lambda r: (-r["ranked"], -r["need"], order[(r["regime"], r["side"])]))


def ranked_boxes(steps=STEPS):
    """The last version's analysis's boxes by the direction's ranking, read now: (rows, the version), or (None, the
    version) when that version has no analysis."""
    d, v = direction_file(steps)
    return (ranking(d["table"], failed_tries(steps)) if d else None), v


def direction_file(steps=STEPS):
    """The last portfolio version's analysis's direction (orchestration/portfolio_analysis/<v>/direction.json): (its
    content, the version), or (None, the version) when that version has no analysis."""
    sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))      # the code; the files under `steps`
    import update
    v = update.last_list()[0]
    f = steps / "orchestration" / "portfolio_analysis" / str(v) / "direction.json"
    return (json.loads(f.read_text()) if v and f.exists() else None), v


def parse_direction(value):
    """--target-box's value (common/direction.md), parts separated by ';', each optional: 'auto' (the box and the
    kinds the analysis recommends), 'auto box', 'auto kinds', a box ('falling calm, long'), 'source: a, b',
    'horizon: a, b'. {'box': (regime, side) | 'auto' | None, 'kinds': {question: [values]} | 'auto' | None}, or None
    when a part is not one of these."""
    sys.path.insert(0, str(HERE))
    import idea_category as IC
    allowed = {"source_of_return": IC.SOURCES, "horizon": IC.HORIZONS}
    lacked = {"information": IC.INFORMATION, "source_of_return": IC.SOURCES}
    out = {"box": None, "kinds": None}
    for part in filter(None, (x.strip().lower() for x in (value or "").split(";"))):
        if part.startswith("lacking ") and ":" in part:       # a variety run's kinds (direction.md, "A variety run")
            head = part.split(":", 1)[0][len("lacking "):].strip()
            q = next((k for k, (word, _, _) in LACKING_QUESTIONS.items() if head == word), None)
            vals = [v.strip() for v in part.split(":", 1)[1].split(",") if v.strip()]
            if not q or not vals or set(vals) - set(lacked[q]):
                return None
            out["lacking"] = {**out.get("lacking", {}), q: vals}
            continue
        if part in ("auto", "auto box", "auto kinds"):
            if part != "auto kinds":
                out["box"] = "auto"
            if part != "auto box":
                out["kinds"] = "auto"
            continue
        head = part.split(":", 1)[0].strip()
        q = next((k for k, (word, _, _) in KIND_QUESTIONS.items() if head == word), None)
        if q and ":" in part:
            vals = [v.strip() for v in part.split(":", 1)[1].split(",") if v.strip()]
            if not vals or set(vals) - set(allowed[q]):
                return None
            out["kinds"] = {**(out["kinds"] if isinstance(out["kinds"], dict) else {}), q: vals}
            continue
        box = parse_box(part)
        if box is None:
            return None
        out["box"] = box
    return out


def start(run, value, steps=STEPS):
    """run_brief's --target-box: the run's box written once (auto: the rule; else the operator's box), kept when
    resumed; refused when the run already has another box. Returns the run's box, or None (no option, no file)."""
    have = run_direction(run, steps)
    if value is None:
        return run_box(run, steps)
    want = parse_direction(value)
    if want is None:
        sys.exit(f"--target-box: '{value}' is not a direction: 'auto', 'auto box', 'auto kinds', one of the twelve "
                 f"boxes (a regime then a side: 'rising agitated, long'), 'source: <values>', 'horizon: <values>', "
                 f"'lacking information: <values>', 'lacking source: <values>', parts separated by ';' "
                 f"(common/direction.md)")
    if have is not None:
        box = want["box"] if isinstance(want["box"], tuple) else None
        if box and box != (have.get("regime"), have.get("side")):
            sys.exit(f"{run}: the run's direction is {box_name(have) if have.get('regime') else 'without a box'}, "
                     f"not {box[0]}, {box[1]}")
        return run_box(run, steps)
    d, v = (direction_file(steps) if "auto" in (want["box"], want["kinds"]) else (None, None))
    out = {}
    top = None
    if d and "auto" in (want["box"], want["kinds"]):
        rank = ranking(d["table"], failed_tries(steps))
        top = next(((r["regime"], r["side"]) for r in rank if r["ranked"] > 0), None)
    if want["box"] == "auto" and d:
        out = {"regime": top[0] if top else None, "side": top[1] if top else None,
               "chosen_by": "the rule (common/direction.md)", "need_from": d["need_from"], "table": rank,
               "failed_from": f"the tried ideas read at {utc_now()}; the candidates of portfolio {v}"}
        if not top:
            out["box_from"] = f"none: the analysis of portfolio {v} recommends no box ({d.get('none', '')})"
    elif want["box"] == "auto":
        c = choose(steps)
        out = {"regime": c["box"][0], "side": c["box"][1], "chosen_by": "the rule (common/target_box.md)",
               "strategies_in_map": c["strategies"], "shares_from": f"portfolio {c['shares_from']}, "
               f"{c['candidates_read']} common records", "table": c["table"]}
    elif want["box"]:
        out = {"regime": want["box"][0], "side": want["box"][1], "chosen_by": "the operator"}
    if want["kinds"] == "auto":
        if d and top != (d["regime"], d["side"]) and d.get("regime"):
            out["kinds"] = {}
            out["kinds_from"] = (f"none: the analysis of portfolio {v} names kinds for its box {d['regime']}, "
                                 f"{d['side']}; the failed tries rank {top[0] + ', ' + top[1] if top else 'no box'} first")
        elif d:
            out["kinds"] = {q: k["values"] for q, k in (d.get("kinds") or {}).items()}
            out["kinds_from"] = f"the analysis of portfolio {v} (common/direction.md)"
        else:
            out["kinds_from"] = f"none: portfolio {v} has no analysis (orchestration/portfolio_analysis)"
    elif want["kinds"]:
        out["kinds"], out["kinds_from"] = want["kinds"], "the operator"
    if want.get("lacking"):
        out["lacking"] = want["lacking"]
        out["lacking_from"] = "given at the run's launch (the kinds the portfolio lacks, common/direction.md)"
    out = {**out, "at": utc_now()}
    f = box_file(run, steps)
    f.parent.mkdir(parents=True, exist_ok=True)
    write_atomic(f, json.dumps(out, indent=1) + "\n")
    return run_box(run, steps)


def in_kinds(category, kinds):
    """Whether an idea's category (its record) is of the run's kinds: for each question named, one of its values is
    named (a "trend + seasonality" idea is of the kind "trend"). Recorded, never used to refuse or filter."""
    if not category:
        return None
    for q, vals in (kinds or {}).items():
        if not set(category.get(q, "").split(" + ")) & set(vals):
            return False
    return True


def table_md(c):
    lines = [f"The map's strategies: {c['strategies']}; the shares from portfolio {c['shares_from']} "
             f"({c['candidates_read']} common records: the 25 portfolio coins, 2016-2026).", "",
             "| Rank | Box | Strategies naming it exactly | Strategies acting in it (the map) | Share of market days | Score = share / (1 + exact) |",
             "|---|---|---|---|---|---|"]
    lines += [f"| {i} | {r['regime']}, {r['side']} | {r['named_exactly']} | {r['in_map']} | {100 * r['share']:.1f} % | {r['score']:.4f} |"
              for i, r in enumerate(c["table"], 1)]
    return "\n".join(lines)


if __name__ == "__main__":
    import pinned  # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    c = choose()
    print(f"The box chosen: {c['box'][0]}, {c['box'][1]}\n")
    print(table_md(c))
