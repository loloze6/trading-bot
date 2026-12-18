# LendingRateLevelComponent: night20261218_data_on_market_raw | the price of leverage made readable (no plan: built with its feed, the merge of 2026-12-18) | LendingRateLevelComponent

## attempt 1 (written by hand with the merge of the data mechanism's line on session B's, not by the step's model)

answer: built
class: LendingRateLevelComponent
settings: {"period": 5}
reason: No component reads the price of leverage. Bitfinex's 30-day dollar loan rate (no key, from 2016-07-31) gives it, one value a day, market-wide; this class is its mean over a window in percent a year, as DvolLevelComponent for DVOL.

table: Feed-based components (non-OHLCV data)
row: | `LendingRateLevelComponent` | `period` (1) | mean of `bitfinex_usd_lending` over the last `period` rows, bar t included, x 365 x 100: the rate traders pay on Bitfinex to borrow dollars for 30 days for margin (the day's last loan), in percent a year | measured 2016-2026: 5th percentile 3.6, median 11.0, 95th 31.4; never negative; the same for every coin at a bar | graded | percent a year | `period` (1) | `bitfinex_usd_lending` (a feed: Bitfinex, from 2016-07-31, market-wide). A NaN among the rows read, or a missing column, gives NaN. These settings raise when the component is built: `period` not an integer >= 1 | the price of leverage (crowded longs before a cascade) read for a coin. No `scaling_factor`: scale it with transforms (compare with its own past) |

```python class
class LendingRateLevelComponent(SubStrategyComponent):
    """
    The price of leverage over the last `period` bars, on average, in percent a year:

        raw_value = mean of bitfinex_usd_lending over the last `period` rows, bar t included, x 365 x 100

    The rate traders pay on Bitfinex to borrow dollars for 30 days to trade on margin (the day's last loan): high when
    many want leverage (crowded longs, the ground of a liquidation cascade), low when few do. A market-wide reading,
    the same for every coin. Measured (2026-12-18): its weekly mean moves with the 19 portfolio coins' mean funding at
    0.29; median by year 26 % (2017), 7 % (2018, 2021), 17 % (2023), 9 % since. The value of each day is read from its
    end on (on daily bars, day D reads the value of D - 1); between two ends the last one is kept. Units: percent a
    year. Warm-up: `period` rows. NaN: a NaN among the rows read (before 2016-07-31), or a missing column.

    WHY THIS CANNOT LEAK: it reads only the bitfinex_usd_lending column of the last `period` rows; a day's value is
    the last loan traded that day, stamped at the day's end, and attached only to a bar closing at or after it.
    """

    consumes_feeds = ("bitfinex_usd_lending",)

    def __init__(self, name="Lending rate level", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("LendingRateLevelComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "bitfinex_usd_lending" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'lending_rate_missing'}
            return
        v = pd.to_numeric(data["bitfinex_usd_lending"].iloc[-self.period:], errors="coerce").to_numpy(dtype=float)
        if np.isnan(v).any():
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'lending_rate_missing'}
            return
        self._raw_value = float(v.mean() * 365.0 * 100.0)
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period
```

```python hand
def hand(df, params):
    n = int(params.get("period", 1))
    v = [float(x) for x in list(df["bitfinex_usd_lending"])][-n:]
    if any(x != x for x in v):
        return float("nan")
    return sum(v) / n * 365.0 * 100.0
```

classing: {"information": "derivatives", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "the price of leverage (Bitfinex's 30-day dollar loan rate) over a window: crowded longs; against the crowd at a positive sign"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 201 classes
real data: the feed's file measured directly (5th percentile 3.6, median 11.0, 95th 31.4 (percent a year, the file 2016-2026)); the feed as the engine attaches it: tests/test_extra_series_review.py (the cut test and the known-at test on real rows)
