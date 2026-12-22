"""Test 1's two checks that need no backtest (common/path_to_live.md): could the live bot trade this strategy?
- its data: the bot's own rule (trading-bot/live/portfolio.py, `load`): it reads its coin's candles and the other coins of its list, no other feed;
- its history: the days it loads before its first decision (2 x required_bars of its config, live_preparation/02_warm_up.md) are at most the unbroken history of
  the youngest live coin in the price series the bot reads (dates only): with the setting PRICE_SERIES=joined, the joined daily file (spot, then Kraken
  Futures: trading-bot/local_data/joined/kraken_<COIN>_1d.csv); without it, Kraken Futures' (krakenfutures_<COIN>_analytics_1d.csv).
Why this cannot leak: it reads a config and dates, no price and no result.
"""
import contextlib, csv, datetime as dt, functools, io, json, os, re, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[3]
BOT = STEPS.parents[1] / "trading-bot"
LIVE = BOT / "portfolios" / "v8_24coins" / "portfolio.json"        # the live setting's coins (read only)
SECONDS = {"1h": 3600, "4h": 14400, "1d": 86400}


def live_coins(live=LIVE):
    return json.loads(Path(live).read_text())["coins"]


def first_day(coin, data=None):
    """The first day of the coin's unbroken history in the price series the bot reads: the day after its last hole (a missing day), else its first day."""
    f = Path(data or BOT / "local_data") / f"krakenfutures_{coin}_analytics_1d.csv"
    if os.environ.get("PRICE_SERIES") == "joined":
        f = f.parent / "joined" / f"kraken_{coin}_1d.csv"
    with open(f) as h:
        next(h); days = [dt.date.fromisoformat(r[0][:10]) for r in csv.reader(h) if r and r[0][:1].isdigit()]
    return max([b for a, b in zip(days, days[1:]) if (b - a).days > 1], default=days[0])


def history(coins, today=None, data=None):
    """(the days of the youngest coin, its name) on `today`."""
    today = today or dt.datetime.now(dt.timezone.utc).date()
    return min(((today - first_day(c, data)).days, c) for c in coins)


@functools.lru_cache(maxsize=None)
def config_needs(config, bar):
    """(the days loaded before the first decision, the feeds the live bot does not fetch) of a strategy's config."""
    if str(BOT) not in sys.path:
        sys.path.append(str(BOT))
    with contextlib.redirect_stdout(io.StringIO()):
        from data.feed_registry import FEED_FAMILIES
        from strategies.main_strategy import AdvancedStrategy
        s = AdvancedStrategy(config_path=str(config), candle_interval_seconds=SECONDS[bar], ignore_max_bars=None)
    return -(-2 * s.required_bars * SECONDS[bar] // 86400), tuple(sorted(set(s.required_feeds) - set(FEED_FAMILIES)))


def needs(row):
    """`config_needs` of a register book, its config found as step 9 finds its plan (common_record.find_plan)."""
    sys.path.insert(0, str(STEPS / "orchestration" / "common_record" / "helper"))
    import common_record as cr
    plan = cr.find_plan(row["run"], row["id"])[0]
    bar = re.search(r"(?m)^data-bar:\s*(\S+)", plan.read_text(encoding="utf-8")).group(1)
    return config_needs(str(plan.with_name(row["id"] + "_config.json")), bar)


def refused(days, feeds, available, youngest):
    """Why the live bot could not trade a strategy ("" when it could)."""
    why = [f"data the bot does not fetch: {', '.join(feeds)}"] if feeds else []
    if days > available:
        why.append(f"needs {days} days of history, {youngest} has {available}")
    return "; ".join(why)


def tradable(keys, rows, coins=None, today=None, data=None, needs=needs):
    """(the keys the live bot could trade, {key: why} for the others)."""
    available, youngest = history(coins or live_coins(), today, data)
    out = {k: why for k in keys if (why := refused(*needs(rows[k]), available, youngest))}
    return [k for k in keys if k not in out], out
