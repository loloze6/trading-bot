# MarketMoveComponent: night20261217_market_layer | the market layer (no plan: built with the layer) | MarketMoveComponent

## attempt 1 (written by hand with the layer, not by the step's model)

answer: built
class: MarketMoveComponent
settings: {"period": 20}
reason: No component reads the market: every one reads the coin's own bars. The market layer gives each bar the market's move (`market_return`); this class sums it over a window, the market's trend, the fewest component that opens "macro and other markets".

table: Feed-based components (non-OHLCV data)
row: | `MarketMoveComponent` | `period` (20) | sum of `market_return` over the last `period` rows, bar t included: the market's log move over the period. The market is the average move of the portfolio group's 25 coins, each counting equally, each from its 91st day (Feeds, below) | unbounded, signed; above 0 when the market rose, below 0 when it fell; trend of the market, not of the coin | graded | log return (0.10 is about +10.5 %) | `period` (20) | `market_return` (a feed: the strategy needs it, the engine adds it). A missing column or a NaN among the last `period` rows (no coin counted at that bar) gives NaN | reads the market, not the coin: the same value for every coin at a bar. Opens "macro and other markets" |

```python class
class MarketMoveComponent(SubStrategyComponent):
    """
    The market's move over the last `period` bars, on every bar:

        raw_value = sum of market_return over the last period rows (bar t included)

    market_return is the market's log move over one bar (data/market.py: the average of the portfolio group's coins'
    log moves, each counting equally), so raw_value is the market's log move over the period, as the coins moved
    together: above 0 when the market rose, below 0 when it fell. Units: log return (0.10 is about +10.5 %).
    Warm-up: period rows. NaN: a missing or NaN market_return among the last period rows gives NaN (no coin counted
    at that bar); the column missing altogether gives NaN.

    WHY THIS CANNOT LEAK: it reads only the market_return column of the last period rows, bar t included; the
    market_return of bar t is built from the coins' bars of bar t and earlier, all closed by bar t's close (the feed's
    window is one bar; DataManager's causality guard refuses a later one).
    """

    consumes_feeds = ("market_return",)

    def __init__(self, name="Market move", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _market_period("MarketMoveComponent", self.parameters.get("period", 20))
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
        r = data['market_return'].astype(float).iloc[-self.period:].to_numpy()
        self._raw_value = float(r.sum()) if not np.isnan(r).any() else float("nan")
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period
```

```python hand
def hand(df, params):
    n = int(params.get("period", 20))
    r = [float(x) for x in list(df["market_return"])]
    total = 0.0
    for k in range(n):
        x = r[len(r) - 1 - k]
        if x != x:
            return float("nan")
        total = total + x
    return total
```

classing: {"information": "macro and other markets", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "the market's log move over a window (the average move of the portfolio group's coins, equal weights): the market's trend, not the coin's"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 189 classes: passed
real data (component_harness.check_real_data, daily, the 25 market coins only, never a final coin, from each coin's first bar where the market has a coin): 63,386 bars, 0 without a finite value once warm, 3 settings
the bot's suite: see runs/NIGHT_20261217_MARKET_LAYER_RUN.md, stage 4
