# CoinAgainstMarketComponent: night20261217_market_layer | the market layer (no plan: built with the layer) | CoinAgainstMarketComponent

## attempt 1 (written by hand with the layer, not by the step's model)

answer: built
class: CoinAgainstMarketComponent
settings: {"period": 20}
reason: No component compares the coin with the market. This class takes the coin's log move over a window minus the market's (`market_return`): relative strength against the market, the fewest component that opens "relative value between assets".

table: Feed-based components (non-OHLCV data)
row: | `CoinAgainstMarketComponent` | `period` (20) | log(close[t] / close[t-`period`]) − sum of `market_return` over the last `period` rows: the coin's move minus the market's over the period | unbounded, signed; above 0 when the coin did better than the market (rose more or fell less), below 0 when worse | graded | log return | `period` + 1 (21) | `close` and `market_return`. A non-positive or NaN close among the two, a missing column or a NaN market value in the window gives NaN | relative strength against the market. After a hole in the coin's bars its own move spans the hole, the market's only the coin's bars. Opens "relative value between assets" |

```python class
class CoinAgainstMarketComponent(SubStrategyComponent):
    """
    The coin's move against the market's over the last `period` bars, on every bar:

        raw_value = log(close[t] / close[t - period]) - sum of market_return over the last period rows

    Above 0 when the coin rose more (or fell less) than the market, below 0 when it did worse: relative strength
    against the market. Units: log return. Measured over the coin's own last period bars (after a hole in the coin's
    bars its move spans the hole, the market's only the bars the coin has).
    Warm-up: period + 1 rows. NaN: a NaN or non-positive close among the two closes, or a missing or NaN
    market_return among the last period rows, gives NaN.

    WHY THIS CANNOT LEAK: it reads the close of bar t and of period bars before, and the market_return of the last
    period rows, bar t included; each is known at bar t's close (market_return: see MarketMoveComponent).
    """

    consumes_feeds = ("market_return",)

    def __init__(self, name="Coin against market", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _market_period("CoinAgainstMarketComponent", self.parameters.get("period", 20))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "market_return" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'market_return_missing'}
            return
        c = data['close'].astype(float).to_numpy()
        now, then = c[-1], c[-(self.period + 1)]
        r = data['market_return'].astype(float).iloc[-self.period:].to_numpy()
        if not (now > 0 and then > 0) or np.isnan(r).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        coin = float(np.log(now / then))
        market = float(r.sum())
        self._raw_value = coin - market
        self.confidence = 1.0
        self.debug_info = {'coin_move': coin, 'market_move': market, 'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
```

```python hand
import math


def hand(df, params):
    n = int(params.get("period", 20))
    c = [float(x) for x in list(df["close"])]
    r = [float(x) for x in list(df["market_return"])]
    t = len(c) - 1
    if not (c[t] > 0 and c[t - n] > 0):
        return float("nan")
    market = 0.0
    for k in range(n):
        x = r[t - k]
        if x != x:
            return float("nan")
        market = market + x
    return math.log(c[t] / c[t - n]) - market
```

classing: {"information": "price + macro and other markets", "reading": "move", "source_of_return": "relative value between assets", "direction": 0, "signal_form": "", "method": "one rule", "why": "the coin's log move minus the market's over a window: stronger or weaker than the market"}

checks:
standard checks (tests/test_built_components.py): passed
catalogue: passed
real data (daily, the 25 market coins): 63,386 bars, 0 without a finite value once warm, 3 settings
the bot's suite: see runs/NIGHT_20261217_MARKET_LAYER_RUN.md, stage 4
