# AverageTradeSizeComponent: night20261217_data_map | the trade count made readable (the designer's lead from session 5) | AverageTradeSizeComponent

## attempt 1 (written by hand with the data map, not by the step's model)

answer: built
class: AverageTradeSizeComponent
settings: {"period": 3, "base_period": 30}
reason: Session 5's brief 133 ("trade size separates informed from crowd": volume split into trade count x average trade size) was refused by step 2: no component reads the trade count, and the bars handed to a component do not carry it (the engine's candles are OHLCV only). The feed `trade_count` (the price file's own count, added up over the run's bar) gives it; this class is the average trade size lately against its usual size.

table: Feed-based components (non-OHLCV data)
row: | `AverageTradeSizeComponent` | `period` (1), `base_period` (30) | size(n) = sum of `volume` / sum of `trade_count` over the last n rows; size(`period`) / size(`base_period`) − 1, bar t included: the average size of a trade lately against its usual size | above −1, unbounded above, signed around 0; above 0 when the volume came in fewer, larger trades than usual, below 0 in many small ones | graded | ratio minus 1 (0.25: trades a quarter larger than usual) | `base_period` (30) | `volume` (the bars) and `trade_count` (a feed: Kraken's own count of the bar's trades on the coin's market, any bar size; Feeds below). A NaN among the rows read (APT has no count; a bar without trades), a zero total, or a missing column gives NaN. These settings raise when the component is built: `period` or `base_period` not an integer >= 1, `period` >= `base_period` | volume split into the number of trades and their size: large trades are often taken as informed, many small ones as the crowd. No `scaling_factor`: scale it with transforms |

```python class
class AverageTradeSizeComponent(SubStrategyComponent):
    """
    The average size of a trade over the last `period` bars against its average over the last `base_period` bars,
    minus 1:

        size(n)   = sum(volume over the last n rows) / sum(trade_count over the last n rows)
        raw_value = size(period) / size(base_period) - 1

    Volume is the number of trades times their average size: the same volume made of fewer, larger trades (above 0)
    or of many small ones (below 0). Large trades are often taken as informed or institutional, many small ones as the
    crowd. The bar's volume and its trade count are the coin's own market's (Kraken spot: the bars' volume and the
    feed `trade_count`, Kraken's own count, data/fetchers/trade_count_fetcher.py). Units: ratio minus 1 (0.25: trades
    a quarter larger than usual). Warm-up: `base_period` rows. NaN: a NaN volume or trade count among the rows read (a
    bar without a count: APT, or an hour without a trade), a zero total, or a missing column.

    WHY THIS CANNOT LEAK: it reads the volume and trade_count of the last `base_period` rows, bar t included; a bar's
    count holds the trades of that bar, done by its close (the feed's window is one bar).
    """

    consumes_feeds = ("trade_count",)

    def __init__(self, name="Average trade size", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _market_period("AverageTradeSizeComponent", self.parameters.get("period", 1))
        self.base_period = _market_period("AverageTradeSizeComponent", self.parameters.get("base_period", 30))
        if self.period >= self.base_period:
            raise ValueError(f"AverageTradeSizeComponent: period ({self.period}) must be below base_period "
                             f"({self.base_period})")
        self._raw_value = 0.0

    def _size(self, data, n):
        v = pd.to_numeric(data["volume"].iloc[-n:], errors="coerce").to_numpy(dtype=float)
        c = pd.to_numeric(data["trade_count"].iloc[-n:], errors="coerce").to_numpy(dtype=float)
        if np.isnan(v).any() or np.isnan(c).any() or c.sum() <= 0:
            return float("nan")
        return v.sum() / c.sum()

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "trade_count" not in data.columns or "volume" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'trade_count_missing'}
            return
        short, base = self._size(data, self.period), self._size(data, self.base_period)
        if not (short == short and base == base) or base <= 0:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'trade_count_missing'}
            return
        self._raw_value = float(short / base - 1.0)
        self.confidence = 1.0
        self.debug_info = {'period': self.period, 'base_period': self.base_period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.base_period
```

```python hand
def _size(df, n):
    v = [float(x) for x in list(df["volume"])][-n:]
    c = [float(x) for x in list(df["trade_count"])][-n:]
    if any(x != x for x in v + c) or sum(c) <= 0:
        return float("nan")
    return sum(v) / sum(c)


def hand(df, params):
    short, base = _size(df, int(params.get("period", 1))), _size(df, int(params.get("base_period", 30)))
    if short != short or base != base or base <= 0:
        return float("nan")
    return short / base - 1.0
```

classing: {"information": "volume", "reading": "level", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "one rule", "why": "the average size of a trade lately against its usual size (volume over the trade count), minus 1: fewer, larger trades or many small ones; says how, not which way"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 195 classes: passed
real data (component_harness.check_real_data, daily, 40 coins (APT has no count), never a final coin, the feed computed by its own fetcher at the bar): 97,506 bars, 0 without a value once warm, 3 settings; on 5 coins at the default: median -0.066, 95th percentile 0.66
end to end (`reads_trade_count.json`, ETH, 2021-01 and 2023-01, daily and hourly bars): a count on every bar; the daily bar of 2021-01-01 reads 15,536 and the hourly bar of 2021-01-01 00:00 reads 1,774, the files' own counts
script: strategy_designer_v2/steps_cards/runs/night_20261217/data_map/component_real_checks_trades.py
