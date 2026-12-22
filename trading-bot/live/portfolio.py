"""The portfolio a run trades, and its arithmetic (stage 2: live_preparation/02_portfolio_config.md,
02_target_per_coin.md, 02_execution.md).

What a portfolio is: the coins (their number N gives each coin's slice, the account's total / N) and the strategies,
each with its config (the research's strategy config, unchanged), its bar size and its weight (its fixed part of each
coin's slice). Every strategy trades every coin. The size (03_size.md) multiplies every strategy's real money: 1 as in
the research (and when absent), 0.5 half, 2 double. Coin scaling (03_coin_scaling.md), when its block is given and on:
each coin's money is also multiplied by that coin's scalar (its money moves a set daily volatility) and by one
correlation factor (the portfolio back to the same target); off or absent, nothing changes. The stop fall (03_safety_stop.md), when given: the account's fall
from its highest value at which the bot closes everything and the run stops. The cap (topic 70), when `max_leverage` is
given: the open positions' total value is kept at most max_leverage x the account's total, every coin scaled alike.
The price series (`price_series`, topic 09), when given: the bars every mode decides on (live/candles.py).

The arithmetic, three pure functions:
  scale  = multiplier(coin) x weight x (total / N) / the record's value   set once a day, at 00:00 UTC
           multiplier(coin) = size, or size x coin_scalar[coin] x correlation_factor when coin scaling is on
  target = sum over the coin's strategies of scale x the coins its record holds
  cap    = when sum over coins of |target| x price > max_leverage x total: every target x (max_leverage x total / that sum)
  order  = target - the account's position, rounded to the nearest exchange step (0 = no order)

Why this cannot leak: it reads only what has already happened (the records after their last decided bar, the
account's total and positions); nothing here decides a position.
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path

from data.price_series import JOINED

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
class CoinScaling:
    """The block `coin_scaling` of portfolio.json (03_coin_scaling.md): each coin's scalar (its money moves the daily
    target volatility), one correlation factor (the portfolio back to the same target), the scalar of a coin not
    listed (`default_scalar`, None when not given); `on` switches it; `daily_target` and `measured_on` (the
    definition the numbers were measured with, optional text) are recorded, not used."""
    on: bool
    daily_target: float
    correlation_factor: float
    coin_scalar: tuple          # ((coin, scalar), ...) as given
    default_scalar: float | None = None
    measured_on: str | None = None  # which measure the numbers are (e.g. "active days"): recorded, not used

    def scalar(self, coin: str) -> float:
        return dict(self.coin_scalar).get(coin, self.default_scalar)

    def record(self) -> dict:
        """What a run records (session.json): the block as read."""
        return {"on": self.on, "daily_target": self.daily_target, "correlation_factor": self.correlation_factor,
                "coin_scalar": dict(self.coin_scalar), "default_scalar": self.default_scalar,
                "measured_on": self.measured_on}


@dataclass(frozen=True)
class Portfolio:
    folder: Path
    coins: tuple
    strategies: tuple
    size: float = 1.0  # multiplies every strategy's real money (03_size.md); 1 when absent from the file
    stop_fall: float | None = None  # the safety stop (03_safety_stop.md); None when absent: no safety stop
    coin_scaling: CoinScaling | None = None  # 03_coin_scaling.md; None when absent: today's logic
    max_leverage: float | None = None  # the cap (topic 70); None when absent: no cap
    price_series: str | None = None  # "joined": the bars are the joined series' (live/candles.py); None when absent: Kraken Futures'

    @property
    def n_coins(self) -> int:
        return len(self.coins)

    def multiplier(self, coin: str) -> float:
        """What multiplies a strategy's money on this coin: the size; and, when coin scaling is on, the coin's
        scalar and the correlation factor (03_coin_scaling.md). The one place where both are applied."""
        cs = self.coin_scaling
        if cs is None or not cs.on:
            return self.size
        return self.size * cs.scalar(coin) * cs.correlation_factor

    def sizing_line(self) -> str:
        """The portfolio's sizing, for a run's summary.md: the size; coin scaling only when its block is given."""
        line = f"size {self.size:g}"
        cs = self.coin_scaling
        if cs is not None:
            line += (f"; coin scaling {'on' if cs.on else 'off'} (measured on {cs.measured_on or 'not given'}, correlation factor {cs.correlation_factor:g}, daily "
                     f"target {cs.daily_target:g}, {len(cs.coin_scalar)} coin scalars, default "
                     f"{'none' if cs.default_scalar is None else format(cs.default_scalar, 'g')})")
        if self.max_leverage is not None:
            line += f"; max leverage {self.max_leverage:g}"
        if self.price_series is not None:
            line += f"; {self.price_series} prices"
        return line

    def sizing_record(self) -> dict:
        """The keys a run adds to session.json: none when the block is absent (the file as today)."""
        out = {} if self.coin_scaling is None else {"coin_scaling": self.coin_scaling.record()}
        if self.max_leverage is not None:
            out["max_leverage"] = self.max_leverage
        if self.price_series is not None:
            out["price_series"] = self.price_series
        return out


def load(path) -> Portfolio:
    """Read portfolio.json; refuse, listing every cause, what cannot run (02_portfolio_config.md, "Refused at start"):
    a coin not named <COIN>USD or given twice, a strategy twice, a bar not 1h/4h/1d, a weight not above 0, a config
    that is missing, does not load, or needs an aux feed other than the run's other coins (not supported live); a size not a number above 0; a stop fall not a number between 0 and 1;
    a coin_scaling block that is not valid (_coin_scaling); a max_leverage not a number above 0;
    a price_series other than "joined"."""
    from data.feed_registry import FEED_FAMILIES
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
    max_leverage = doc.get("max_leverage")
    if "max_leverage" in doc and not _number_above_0(max_leverage):
        errors.append(f"max_leverage {max_leverage!r} is not a number above 0 (3 = positions at most 3 times the account)")
    price_series = doc.get("price_series")
    if "price_series" in doc and price_series != JOINED:
        errors.append(f"price_series {price_series!r}: {JOINED!r}, or absent (Kraken Futures' own candles)")
    coins = doc.get("coins") or []
    coin_scaling = _coin_scaling(doc["coin_scaling"], coins, errors) if "coin_scaling" in doc else None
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
                feeds = set(AdvancedStrategy(config_path=str(cfg)).required_feeds) - set(FEED_FAMILIES)
                if feeds:   # the other coins of the list are built by the run from its own coins' candles; no other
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
                     stop_fall=float(stop_fall) if "stop_fall" in doc else None, coin_scaling=coin_scaling,
                     max_leverage=float(max_leverage) if "max_leverage" in doc else None, price_series=price_series)


def _number_above_0(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and x > 0


def _coin_scaling(block, coins, errors):
    """Read the block `coin_scaling` (03_coin_scaling.md), on or off; add every cause of refusal to `errors`:
    not an object; `on` not true/false; measured_on (when given) not a text; daily_target, correlation_factor, a coin's scalar or default_scalar (when
    given) not a number above 0; a coin of the portfolio with no scalar and no default_scalar (named)."""
    if not isinstance(block, dict):
        errors.append(f"coin_scaling {block!r} is not an object")
        return None
    bad = len(errors)
    on = block.get("on")
    if not isinstance(on, bool):
        errors.append(f"coin_scaling.on {on!r} is not true or false")
    for key in ("daily_target", "correlation_factor"):
        if not _number_above_0(block.get(key)):
            errors.append(f"coin_scaling.{key} {block.get(key)!r} is not a number above 0")
    default = block.get("default_scalar")
    if "default_scalar" in block and not _number_above_0(default):
        errors.append(f"coin_scaling.default_scalar {default!r} is not a number above 0")
    measured_on = block.get("measured_on")
    if "measured_on" in block and not (isinstance(measured_on, str) and measured_on):
        errors.append(f"coin_scaling.measured_on {measured_on!r} is not a text")
    scalars = block.get("coin_scalar", {})
    if not isinstance(scalars, dict):
        errors.append(f"coin_scaling.coin_scalar {scalars!r} is not an object (coin: number)")
        scalars = {}
    for c, v in scalars.items():
        if not _number_above_0(v):
            errors.append(f"coin_scaling.coin_scalar {c}: {v!r} is not a number above 0")
    if "default_scalar" not in block:
        for c in coins:
            if c not in scalars:
                errors.append(f"coin_scaling: coin {c} has no scalar and there is no default_scalar")
    if len(errors) > bad:
        return None
    return CoinScaling(on=on, daily_target=float(block["daily_target"]),
                       correlation_factor=float(block["correlation_factor"]),
                       coin_scalar=tuple((c, float(v)) for c, v in scalars.items()),
                       default_scalar=float(default) if "default_scalar" in block else None,
                       measured_on=measured_on)


def scale(weight: float, total: float, n_coins: int, record_value: float, size: float = 1.0) -> float:
    """How many real coins per coin of the record: the strategy's real money (size x weight x the coin's slice) over
    its record's value (02_target_per_coin.md, 03_size.md). `size` is the portfolio's multiplier for the coin
    (Portfolio.multiplier: the size, times the coin's scalar and the factor when coin scaling is on,
    03_coin_scaling.md). A record worth nothing holds nothing: scale 0."""
    if not record_value > 0:
        return 0.0
    return size * weight * (total / n_coins) / record_value


def target(holdings) -> float:
    """The coin's target, in coins: the sum of scale x the coins each record holds (bought +, sold short -)."""
    return float(sum(s * units for s, units in holdings))


def cap(targets: dict, prices: dict, total: float, max_leverage):
    """The cap (topic 70): the coins' targets (coin: quantity) kept so that their total value, long and short alike, is
    at most max_leverage x the account's total, every coin scaled by the same factor (the strategies' mix kept).
    Returns (targets, leverage before, factor): the targets unchanged and factor 1 when there is no cap or it is not
    reached; a coin with no price is left out of the sum. Why this cannot leak: it reads the hour's targets, prices and
    total, already decided; it only scales them down."""
    if max_leverage is None or not total > 0:
        return targets, None, 1.0
    leverage = sum(abs(t) * prices[c] for c, t in targets.items() if prices.get(c)) / total
    if leverage <= max_leverage:
        return targets, leverage, 1.0
    factor = max_leverage / leverage
    return {c: t * factor for c, t in targets.items()}, leverage, factor


def order(target_qty: float, position: float, step: float, price: float | None = None,
          min_value: float = 0.0) -> float:
    """The order for a coin: target - position, rounded to the nearest exchange step; 0 means no order
    (02_execution.md). The result is written with the step's own decimals, so 0.0007 stays 0.0007.
    With a price: an order worth less than `min_value` (quantity x price) is no order either: the exchange refuses
    it (Kraken: 0.01 USD, its "small order threshold"; live_preparation/06_live.md, found live 2026-12-18). No price
    (or 0): the order is computed as without a minimum, and the exchange refuses it at worst."""
    steps = round((target_qty - position) / step)
    if steps == 0 or (price and abs(steps * step) * price < min_value):
        return 0.0
    decimals = max(0, -math.floor(math.log10(step)))
    return round(steps * step, decimals)
