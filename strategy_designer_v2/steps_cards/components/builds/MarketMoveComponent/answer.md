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

## attempt 2 (rebuilt by hand 2026-12-18 with the raw layer, not by the step's model; runs/NIGHT_20261218_MARKET_RAW_RUN.md)

answer: built
class: MarketMoveComponent
settings: {"period": 20}
reason: Rebuilt on the run's other coins, raw (operator, 2026-12-17: the component aggregates the raw data itself): the market's move is now computed in the component from each coin's closes (the traded coin and the other coins of the run's list), no longer read from a ready-made column.

table: Feed-based components (non-OHLCV data)
row: | `MarketMoveComponent` | `period` (20) | sum over the last `period` rows (bar t included) of the market's move at the row: the average log move of the coins counted there, the traded coin and the other coins of the run's list, each counting equally; a coin's move = log(close at the row / its close at the row before), both present (a coin with no close at either row does not count) | unbounded, signed; above 0 when the run's coins rose on average, below 0 when they fell; the trend of the run's market, not of the coin. Measured (2026-12-18, the 25 portfolio coins as the list, each as the traded coin): `period` 20 on 1d bars, 98 % of values between −0.460 and +0.484 (80 % between −0.205 and +0.247); `period` 24 on 1h bars, −0.109 to +0.088 (80 %: −0.042 to +0.040) | graded | log return (0.10 is about +10.5 %) | `period` + 1 (21) | `close` and the feed family `other_coins` (the other coins of the run's list, raw: the strategy needs it, the engine adds it, `common/run_coins.md`). A row among the last `period` where no coin counts gives NaN | the market is the run's own coins: another list gives other values (12 drawn coins in a research run, 25 in a common record). Opens "macro and other markets" |

```python class
class MarketMoveComponent(SubStrategyComponent):
    """
    The market's move over the last `period` bars, on every bar:

        raw_value = sum over the last period rows of the market's move at the row

    The market is the coins of the run's list (the traded coin and the other coins), each counting equally; its move at
    a row is the average log move of the coins counted there (the section's measures). Above 0 when the coins rose on
    average, below 0 when they fell. Units: log return (0.10 is about +10.5 %).
    Warm-up: period + 1 rows. NaN: a row among the last period where no coin counts.

    WHY THIS CANNOT LEAK: it reads the closes of the traded coin and of the other coins of the last period + 1 rows,
    bar t included; the other coins' row t holds their bar t, closed by bar t's close (the feed's window is one bar;
    DataManager's causality guard refuses a later one).
    """

    consumes_feeds = ("other_coins",)

    def __init__(self, name="Market move", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("MarketMoveComponent", self.parameters.get("period", 20))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        value, info = self._measure(data)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = dict(info, period=self.period)

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1

    def _measure(self, data):
        own, others = coin_moves(data, self.period)
        m = market_moves(own, others)
        return (float(m.sum()) if not np.isnan(m).any() else float("nan")), {"coins": 1 + others.shape[1]}
```

```python hand
def _closes(df, t):
    """The traded coin's close and the other coins' closes at row t (the columns other_close_<k>, k in order)."""
    ks = sorted(int(c[len("other_close_"):]) for c in df.columns if c.startswith("other_close_"))
    row = df.iloc[t]
    return float(row["close"]), [float(row[f"other_close_{k}"]) for k in ks]


def _move(now, then):
    if now == now and then == then and now > 0 and then > 0:
        return math.log(now) - math.log(then)
    return float("nan")


def _moves(df, t):
    """(the traded coin's move at row t, the other coins' moves at row t): log(close t / close t - 1), NaN when a close
    is missing or not above 0."""
    o1, others1 = _closes(df, t)
    o0, others0 = _closes(df, t - 1)
    return _move(o1, o0), [_move(a, b) for a, b in zip(others1, others0)]


def _market(df, t):
    own, others = _moves(df, t)
    counted = [x for x in [own] + others if x == x]
    return sum(counted) / len(counted) if counted else float("nan")


def hand(df, params):
    n = int(params.get("period", 20))
    t = len(df) - 1
    total = 0.0
    for k in range(n):
        m = _market(df, t - k)
        if m != m:
            return float("nan")
        total = total + m
    return total
```

classing: {"information": "macro and other markets", "reading": "move", "source_of_return": "by sign", "direction": "+1", "signal_form": "", "method": "one rule", "why": "the market's log move over a window (the average move of the run's coins, equal weights, from their raw bars): the market's trend, not the coin's"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 191 classes: passed
real data (component_harness.check_real_data, daily, every cached Kraken coin as the list, each as the traded coin, from its first bar where another coin has a close): every check passed (a finite value on every bar once warm, every coin, 3 settings)
measured spread (the 25 portfolio coins as the list): in the catalogue row
the bot's suite: see runs/NIGHT_20261218_MARKET_RAW_RUN.md, stage 4
