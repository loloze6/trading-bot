"""The portfolio a run trades, and its arithmetic (stage 2: live_preparation/02_portfolio_config.md,
02_target_per_coin.md, 02_execution.md).

What a portfolio is: the coins (their number N gives each coin's slice, the account's total / N) and the strategies,
each with its config (the research's strategy config, unchanged), its bar size and its weight (its fixed part of each
coin's slice). Every strategy trades every coin. The size (03_size.md) multiplies every strategy's real money: 1 as in
the research (and when absent), 0.5 half, 2 double. The stop fall (03_safety_stop.md), when given: the account's fall
from its highest value at which the bot closes everything and the run stops.

The arithmetic, three pure functions:
  scale  = size x weight x (total / N) / the record's value   set once a day, at 00:00 UTC
  target = sum over the coin's strategies of scale x the coins its record holds
  order  = target - the account's position, rounded to the nearest exchange step (0 = no order)

Why this cannot leak: it reads only what has already happened (the records after their last decided bar, the
account's total and positions); nothing here decides a position.
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path

BARS = {"1h": 3600, "4h": 14400, "1d": 86400}


class PortfolioError(ValueError):
    """The portfolio cannot be run as given: every cause is listed."""


@dataclass(frozen=True)
class Strategy:
    name: str          # the config file's name without .json
    config: Path       # the research's strategy config, unchanged
    bar: str           # 1h, 4h or 1d
    weight: float      # its part of each coin's slice

    @property
    def interval(self) -> int:
        return BARS[self.bar]


@dataclass(frozen=True)
class Portfolio:
    folder: Path
    coins: tuple
    strategies: tuple
    size: float = 1.0  # multiplies every strategy's real money (03_size.md); 1 when absent from the file
    stop_fall: float | None = None  # the safety stop (03_safety_stop.md); None when absent: no safety stop

    @property
    def n_coins(self) -> int:
        return len(self.coins)


def load(path) -> Portfolio:
    """Read portfolio.json; refuse, listing every cause, what cannot run (02_portfolio_config.md, "Refused at start"):
    a coin not named <COIN>USD or given twice, a strategy twice, a bar not 1h/4h/1d, a weight not above 0, a config
    that is missing, does not load, or needs an aux feed (not supported live); a size not a number above 0; a stop fall not a number between 0 and 1."""
    from strategies.main_strategy import AdvancedStrategy
    path = Path(path)
    doc = json.loads(path.read_text(encoding="utf-8"))
    errors = []
    size = doc.get("size", 1.0)
    if not isinstance(size, (int, float)) or isinstance(size, bool) or not size > 0:
        errors.append(f"size {size!r} is not a number above 0")
    stop_fall = doc.get("stop_fall")
    if "stop_fall" in doc and (not isinstance(stop_fall, (int, float)) or isinstance(stop_fall, bool)
                               or not 0 < stop_fall < 1):
        errors.append(f"stop_fall {stop_fall!r} is not a number between 0 and 1 (0.2 = a 20 % fall)")
    coins = doc.get("coins") or []
    if not coins:
        errors.append("no coins")
    for c in coins:
        if not (isinstance(c, str) and c.endswith("USD") and len(c) > 3):
            errors.append(f"coin {c!r}: not <COIN>USD")
    if len(set(coins)) != len(coins):
        errors.append("a coin is given twice")
    strategies = []
    for i, s in enumerate(doc.get("strategies") or []):
        cfg = path.parent / str(s.get("config", ""))
        name = cfg.stem
        bar, weight = s.get("bar"), s.get("weight")
        if bar not in BARS:
            errors.append(f"{name}: bar {bar!r} is not one of {sorted(BARS)}")
        if not isinstance(weight, (int, float)) or isinstance(weight, bool) or not weight > 0:
            errors.append(f"{name}: weight {weight!r} is not above 0")
        if not cfg.is_file():
            errors.append(f"strategy {i + 1}: config {cfg} not found")
        else:
            try:
                feeds = AdvancedStrategy(config_path=str(cfg)).required_feeds
                if feeds:
                    errors.append(f"{name}: needs aux feeds {sorted(feeds)} (not supported by the portfolio run)")
            except Exception as e:  # the strategy's own validation refused it
                errors.append(f"{name}: config does not load ({e})")
        strategies.append(Strategy(name=name, config=cfg, bar=bar, weight=float(weight or 0)))
    if not strategies:
        errors.append("no strategies")
    if len({s.name for s in strategies}) != len(strategies):
        errors.append("a strategy is given twice")
    if errors:
        raise PortfolioError("portfolio refused:\n  " + "\n  ".join(errors))
    return Portfolio(folder=path.parent, coins=tuple(coins), strategies=tuple(strategies), size=float(size),
                     stop_fall=float(stop_fall) if "stop_fall" in doc else None)


def scale(weight: float, total: float, n_coins: int, record_value: float, size: float = 1.0) -> float:
    """How many real coins per coin of the record: the strategy's real money (size x weight x the coin's slice) over
    its record's value (02_target_per_coin.md, 03_size.md). A record worth nothing holds nothing: scale 0."""
    if not record_value > 0:
        return 0.0
    return size * weight * (total / n_coins) / record_value


def target(holdings) -> float:
    """The coin's target, in coins: the sum of scale x the coins each record holds (bought +, sold short -)."""
    return float(sum(s * units for s, units in holdings))


def order(target_qty: float, position: float, step: float) -> float:
    """The order for a coin: target - position, rounded to the nearest exchange step; 0 means no order
    (02_execution.md). The result is written with the step's own decimals, so 0.0007 stays 0.0007."""
    steps = round((target_qty - position) / step)
    if steps == 0:
        return 0.0
    decimals = max(0, -math.floor(math.log10(step)))
    return round(steps * step, decimals)
