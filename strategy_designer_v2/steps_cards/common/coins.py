"""The coin groups of `coins.md` and the data rules of `data_use.md`, in one place for every helper.

Why this cannot leak: it reads each coin's daily file only for its dates (its first day, its holes); no price enters a
decision here, and a window is left out or kept before the engine reads any of its bars.
"""
import bisect, csv, datetime as dt, importlib.util, json, math, random, subprocess, sys, tempfile
from pathlib import Path

STEPS = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("price_series", STEPS.parents[1] / "trading-bot" / "data" / "price_series.py")
_series = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_series)
PRICE_SERIES = _series.name()      # the run's price series: "spot" (default) or "joined", from the environment (that file's text)
SERIES_SAID = "" if PRICE_SERIES == _series.SPOT else f"; {PRICE_SERIES} prices"       # how a record's data line names it
DATA = _series.folder(STEPS.parents[1] / "trading-bot" / "local_data")
WINDOWS = STEPS / "04_backtest" / "windows" / "research_2016.json"
BT = STEPS.parents[1] / "trading-bot" / "backtest"   # the backtest wrapper (read only: its warm-up is asked, never changed)

# coins.md, the universe and the categories at the draw of 2026-12-18 (the 32 coins of 2026-11-26 and the 7 that
# entered by the rule of 2026-11-28: APT, ICP, CVX, JASMY, QNT, BAT, MANA): categories in the table's order
CATEGORIES = {
    "payments": ["BTC", "LTC", "XRP", "XLM", "BCH"],
    "platforms": ["ETH", "ADA", "ATOM", "ALGO", "TRX", "DOT", "SOL", "AVAX", "NEAR", "SUI", "APT", "ICP"],
    "privacy": ["ZEC", "XMR", "DASH"],
    "finance": ["CRV", "UNI", "AAVE", "INJ", "LDO", "ONDO", "CVX"],
    "infrastructure": ["LINK", "FIL", "GRT", "JASMY", "QNT"],
    "ai": ["FET", "TAO"],
    "meme": ["DOGE", "SHIB", "PEPE"],
    "applications": ["BAT", "MANA"],
}
# coins.md, the draw of 2026-12-18 (seed 20261218), in the categories' order. The draw of 2026-11-26 (seed 20261126:
# XLM, SOL, DASH, UNI, LINK, FET, SHIB), used by v8's final test (2026-12-02), joined the portfolio group.
FINAL = ["ICP", "CVX", "QNT", "MANA"]
DRAWS = {   # coins.md, "The final draw": each draw's seed and the coins eligible in each category (sorted by name)
    20261126: {"payments": ["BCH", "BTC", "LTC", "XLM", "XRP"],
               "platforms": ["ADA", "ALGO", "ATOM", "AVAX", "DOT", "ETH", "NEAR", "SOL", "TRX"],
               "privacy": ["DASH", "XMR", "ZEC"], "finance": ["AAVE", "CRV", "INJ", "LDO", "UNI"],
               "infrastructure": ["FIL", "GRT", "LINK"], "ai": ["FET"], "meme": ["DOGE", "SHIB"]},
    20261218: {"payments": [], "platforms": ["APT", "ICP"], "privacy": [], "finance": ["CVX"],
               "infrastructure": ["JASMY", "QNT"], "ai": [], "meme": [], "applications": ["BAT", "MANA"]},
}
LISTING_DAYS = 90          # data_use.md: a coin's first 90 days are never used
RESEARCH_SIZE = 12         # data_use.md, 1.2: coins per research run (8 until 2026-11-28; runs/B15_RUN.md)
DRAW_SHARE = 0.5           # data_use.md, 1.3: a research coin can be tested on at least this share of the check half's windows


def final_draw(seed, eligible):
    """coins.md, "The final draw": one coin per category that has an eligible coin, random.Random(seed), the categories
    in the table's order, each category's eligible coins sorted by name, one choice each (a category with no eligible
    coin is skipped: no draw is made for it)."""
    rng = random.Random(seed)
    return [rng.choice(sorted(v)) for v in eligible.values() if v]


def portfolio_group():
    """Every universe coin not in the final group, in the categories' order."""
    return [c for v in CATEGORIES.values() for c in v if c not in FINAL]


# The coins every candidate's common record covers (step 9, data_use.md): the portfolio group of the draw of 2026-11-26.
# The 10 coins that joined the portfolio group at the draw of 2026-12-18 (XLM, SOL, DASH, UNI, LINK, FET, SHIB, APT,
# JASMY, BAT) enter it when every candidate's record is extended to them (coins.md, Open 3: the operator's choice);
# until then step 9, the forward record and the readers of the common records keep these 25, so a new candidate's
# record and the earlier ones cover the same coins.
RECORDED = ["BTC", "LTC", "XRP", "BCH", "ETH", "ADA", "ATOM", "ALGO", "TRX", "DOT", "AVAX", "NEAR", "SUI", "ZEC", "XMR",
            "CRV", "AAVE", "INJ", "LDO", "ONDO", "FIL", "GRT", "TAO", "DOGE", "PEPE"]


def common_record_coins():
    """The coins of the common records (RECORDED), in the categories' order; never a final coin."""
    return [c for v in CATEGORIES.values() for c in v if c in RECORDED and c not in FINAL]


def research_draw(run_name, drawable):
    """The run's research coins (RESEARCH_SIZE) among the drawable portfolio coins (data_use.md, 1.3): one per category that has a
    drawable coin (the categories in the table's order, coins sorted by name), then the rest drawn among all the
    remaining drawable coins; random.Random(run_name), so the same run always draws the same coins."""
    rng, pool = random.Random(run_name), set(drawable) & set(portfolio_group())
    picked = [rng.choice(sorted(c for c in v if c in pool)) for v in CATEGORIES.values() if any(c in pool for c in v)]
    rest = sorted(pool - set(picked))
    picked += rng.sample(rest, RESEARCH_SIZE - len(picked))
    return picked


def first_day(coin, data=DATA):
    with open(Path(data) / f"kraken_{coin}USD_1d.csv") as f:
        next(f)
        return dt.date.fromisoformat(next(csv.reader(f))[0][:10])


def first_usable_day(coin, data=DATA):
    """The coin's 91st day (data_use.md, rule on listings)."""
    return first_day(coin, data) + dt.timedelta(days=LISTING_DAYS)


def usable(coin, start, end=None, data=DATA):
    """Whether a period starting on `start` (a date or 'YYYY-MM-DD') is after the coin's first 90 days."""
    start = dt.date.fromisoformat(start) if isinstance(start, str) else start
    return start >= first_usable_day(coin, data)


# The data use of a run (data_use.md, build plan part 3). A run in the new data use holds this file, written once when
# the run starts (run_brief --data-use 2); other helpers read it. Without it, the run is in the old data use (the
# brief's coins, folds A to D).
DATA_USE_VERSION = 2
CHECK_FROM = "2022-01-01"  # data_use.md, section 2: the explore half ends before it, the check half starts on it
KEPT_MONTHS = 12           # common/path_to_live.md: the latest 12 months are kept for a version's final test, read by no research
LAST_READ = "2026-08-31"   # the last day the research had read when the rule was agreed (2026-12-22)
HOLE_DAYS = 1              # data_use.md, section 3: a hole of one day is ignored; a longer one leaves the window out


def research_may_read(end, today=None):
    """Whether a window ending on `end` (YYYY-MM-DD) may be read by the research: already read when the 12 months were set aside, or
    KEPT_MONTHS whole months have passed since its end (common/path_to_live.md, "The days kept aside")."""
    today = today or dt.date.today()
    e = dt.date.fromisoformat(str(end)) + dt.timedelta(days=1)          # the first day after the window
    y, m = divmod(e.year * 12 + e.month - 1 + KEPT_MONTHS, 12)
    return str(end) <= LAST_READ or today >= dt.date(y, m + 1, e.day)


def data_use_file(run):
    return STEPS / "orchestration" / "loop" / run / "data_use.json"


def new_data_use(run, python):
    """What a run in the new data use is backtested on: its research coins, drawn among the drawable portfolio coins
    (data_use.md, 1.3), and the research windows (the file's path relative to steps_cards/). The draw's count is kept
    beside them: the warm-up it was counted with and each portfolio coin's testable windows of the check half."""
    seconds = detector_warmup(python)
    windows = json.loads(WINDOWS.read_text(encoding="utf-8"))
    counts = testable_counts(seconds, windows)
    need = draw_need(windows)
    return {"version": DATA_USE_VERSION, "research_coins": research_draw(run, drawable(counts, need)),
            "windows": str(WINDOWS.relative_to(STEPS)),
            "draw": {"warmup_days": seconds // 86400, "check_windows": len(check_half(windows)), "needed": need,
                     "testable": counts}}


def data_use(run):
    """The run's data use (data_use.json), or None for a run in the old data use."""
    p = data_use_file(run)
    return json.loads(p.read_text()) if p.exists() else None


def dates(coin, data=DATA):
    """The days of the coin's daily file (dates only, no price)."""
    with open(Path(data) / f"kraken_{coin}USD_1d.csv") as f:
        next(f)
        return [dt.date.fromisoformat(r[0][:10]) for r in csv.reader(f) if r and r[0][:1].isdigit()]


def longest_hole(days, start, end):
    """The longest run of days in [start, end] missing from `days` (a sorted list of dates), the window's edges
    included: a coin that stopped trading before the window's end has a hole up to it."""
    start = dt.date.fromisoformat(start) if isinstance(start, str) else start
    end = dt.date.fromisoformat(end) if isinstance(end, str) else end
    inside = [d for d in days if start <= d <= end]
    edges = [start - dt.timedelta(days=1)] + inside + [end + dt.timedelta(days=1)]
    return max((b - a).days - 1 for a, b in zip(edges, edges[1:]))


FIRST_DAYS = "the coin's first 90 days"


def warmup_start(start, warmup_seconds):
    """The first day the wrapper loads for a window starting on `start` when the coin has no hole before it: its start
    minus the warm-up, as the bot computes it (trading-bot/core/launcher.py, _warmup_fetch_start: the start's midnight
    minus the warm-up's seconds, read as a day; a hole moves it back by the bars it leaves missing)."""
    start = dt.date.fromisoformat(start) if isinstance(start, str) else start
    return (dt.datetime.combine(start, dt.time()) - dt.timedelta(seconds=warmup_seconds)).date()


def left_out(coin, start, end, data=DATA, days=None, warmup_seconds=None, bar=None, bars=None):
    """data_use.md, section 3: why the coin is left out of the window [start, end], or None when it is used. In order:
    the coin's first 90 days (the window starts before its 91st day); a history shorter than the plan's warm-up (the
    coin's file holds fewer days before the window than the warm-up's bars, in days: the wrapper loads that many bars,
    reaching back past a hole, trading-bot/core/launcher.py _warmup_fetch_start; `warmup_seconds`: what the wrapper
    loads for this plan, `plan_warmup`); a hole of more than one day in the window. The daily file decides these for
    every plan; for a plan on a shorter bar (`bar`, e.g. "1h"), the file the engine reads for it (`bar_file`) must also
    hold the warm-up's bars before the window and have no hole of more than one day in it (the same two rules, on that
    file; `bars`: its bar periods, `bar_periods`, read once by the caller)."""
    days = dates(coin, data) if days is None else days
    first = dt.date.fromisoformat(start) if isinstance(start, str) else start
    if first < days[0] + dt.timedelta(days=LISTING_DAYS):
        return FIRST_DAYS
    if warmup_seconds and bisect.bisect_left(days, first) < warmup_days(warmup_seconds):
        return f"the coin's history is shorter than the plan's warm-up: {warmup_days(warmup_seconds)} days asked"
    hole = longest_hole(days, start, end)
    if hole > HOLE_DAYS:
        return f"a hole of {hole} days"
    if not bar or bar_seconds(bar) >= 86400:
        return None
    bars = bar_periods(coin, bar, data) if bars is None else bars
    if bars is None:
        return f"no file for its {bar} bars"
    t0 = dt.datetime.combine(first, dt.time())
    if warmup_seconds:
        need = -(-warmup_seconds // bar_seconds(bar))
        have = bisect.bisect_left(bars, t0)
        if have < need:
            return f"the coin's {bar} history is shorter than the plan's warm-up: {need} bars asked, {have} before the window"
    bdays = sorted({b.date() for b in bars})
    hole = longest_hole(bdays, start, end)
    return f"a hole of {hole} days in its {bar} file" if hole > HOLE_DAYS else None


def bar_seconds(bar):
    """'1h' -> 3600, '4h' -> 14400, '1d' -> 86400."""
    return int(bar[:-1]) * {"m": 60, "h": 3600, "d": 86400}[bar[-1]]


def bar_file(coin, bar, data=DATA):
    """The file the engine reads for a plan on `bar` bars: the coin's own file of that bar, else the file of the largest
    bar that divides it (trading-bot/data/coverage.py, data_bar: the engine builds its bars from it); None without one."""
    own = Path(data) / f"kraken_{coin}USD_{bar}.csv"
    if own.exists():
        return own
    fits = sorted((bar_seconds(f.name.split("_")[-1][:-4]), f) for f in Path(data).glob(f"kraken_{coin}USD_*.csv")
                  if f.name.split("_")[-1][:-4][:-1].isdigit() and f.name.split("_")[-1][-5] in "mhd")
    fits = [f for s, f in fits if s <= bar_seconds(bar) and bar_seconds(bar) % s == 0]
    return fits[-1] if fits else None


def bar_periods(coin, bar, data=DATA):
    """The plan's bar periods the coin's file holds (sorted starts, UTC, naive): each row's time floored to the bar,
    counted once, as the engine counts its warm-up bars (launcher._warmup_fetch_start); None without a file."""
    f = bar_file(coin, bar, data)
    if f is None:
        return None
    step = bar_seconds(bar)
    with open(f) as fh:
        next(fh)
        out = set()
        for r in csv.reader(fh):
            if r and r[0][:1].isdigit():
                t = dt.datetime.fromisoformat(r[0][:19])
                out.add(dt.datetime.fromtimestamp(int(t.replace(tzinfo=dt.timezone.utc).timestamp()) // step * step,
                                                  dt.timezone.utc).replace(tzinfo=None))
    return sorted(out)


# The warm-up a plan asks (data_use.md, section 3): what the wrapper loads before each window. The bot's own rule
# (trading-bot/core/launcher.py, run_backtest with warmup_prefetch, which run_protocol.py always sets): the strategy's
# stable bars (AdvancedStrategy.stable_bars: the bars after which every value is final; topic 62, 2026-12-04), asked
# from the bot's own classes in the venv; for the regime detector alone, its required periods (the detector's values
# are final at them: runs/TOPIC62_STEP1_FIRST_READY_BAR_RUN.md).
_ASK = ("import json, sys; sys.path.insert(0, '..'); sys.path.insert(0, '.');"
        "import timeframe;"
        "from strategies.main_strategy import AdvancedStrategy;"
        "from strategies.regime_engine import ConfigDrivenRegimeEngine;"
        "path, bar, what = sys.argv[1:4]; i = timeframe.timeframe_seconds(bar);"
        "n = (AdvancedStrategy(config_path=path, candle_interval_seconds=i).stable_bars if what == 'plan' else "
        "ConfigDrivenRegimeEngine(json.load(open(path))['regime_detector']).get_required_periods());"
        "print('WARMUP ' + json.dumps({'bars': n, 'bar_seconds': i}))")


def _ask(python, config_path, bar, what):
    r = subprocess.run([str(python), "-c", _ASK, str(Path(config_path).resolve()), bar, what], cwd=BT,
                       capture_output=True, text=True)
    line = next((l for l in reversed(r.stdout.splitlines()) if l.startswith("WARMUP ")), None)
    if r.returncode or line is None:
        sys.exit(f"could not read the warm-up of {Path(config_path).name}: {(r.stderr or r.stdout)[-500:]}")
    a = json.loads(line[len("WARMUP "):])
    return a["bars"] * a["bar_seconds"]


def plan_warmup(python, config_path, bar):
    """The seconds of data the wrapper loads before each window of this plan: its strategy's stable bars (the bot's
    AdvancedStrategy on the plan's config, asked in the venv)."""
    return _ask(python, config_path, bar, "plan")


def detector_warmup(python, bar="1d"):
    """The seconds the wrapper loads for the regime detector alone (common/regime.md: the trend on
    its 200-day mean held 20 days, the agitation on the 90-day swing against a year held 20 days), built by step 3's own code and asked from the bot's regime
    engine: the least any plan naming a full regime asks."""
    sys.path.insert(0, str(STEPS / "03_test_plan" / "helper"))
    import make_test_plan
    config = make_test_plan.add_regime({"strategies": {"regimes": {}}}, "falling calm", bar)
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "detector.json"
        f.write_text(json.dumps(config))
        return _ask(python, f, bar, "detector")


def warmup_days(warmup_seconds):
    """The warm-up in days, rounded up (what a reason line names)."""
    return -(-warmup_seconds // 86400)


# The draw's rule (data_use.md, 1.3): a portfolio coin is drawable when it can be tested on at least half of the check
# half's windows, counted with the regime detector's warm-up.
def check_half(windows):
    """The check half's windows (data_use.md, section 2): those starting on or after CHECK_FROM."""
    return [w for w in windows if w["test"]["start"] >= CHECK_FROM]


def testable(coin, warmup_seconds, windows, data=DATA):
    """The numbers K (w1 = the file's first window) of the windows the coin is used in, with this warm-up."""
    days = dates(coin, data)
    return [k for k, w in enumerate(windows, 1)
            if left_out(coin, w["test"]["start"], w["test"]["end"], data, days, warmup_seconds) is None]


def testable_counts(warmup_seconds, windows, coin_list=None, data=DATA):
    """{coin: how many of the check half's windows it can be tested on}, for the portfolio coins."""
    first = len(windows) - len(check_half(windows))
    return {c: sum(k > first for k in testable(c, warmup_seconds, windows, data))
            for c in (coin_list or portfolio_group())}


def draw_need(windows):
    """How many check-half windows a drawable coin needs: at least half of them."""
    return math.ceil(len(check_half(windows)) * DRAW_SHARE)


def drawable(counts, need):
    """The drawable coins, in the portfolio group's order."""
    return [c for c, n in counts.items() if n >= need]
