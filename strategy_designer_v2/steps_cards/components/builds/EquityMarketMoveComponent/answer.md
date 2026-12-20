# EquityMarketMoveComponent: night20261217_data_map | traditional markets made usable (no plan: built with the macro series) | EquityMarketMoveComponent

## attempt 1 (written by hand with the data map's macro series, not by the step's model)

answer: built
class: EquityMarketMoveComponent
settings: {"period": 20}
reason: No component reads a traditional market. The S&P 500's daily close (FRED, from 2016-12) gives it; this class is its log move over a window.

table: Feed-based components (non-OHLCV data)
row: | `EquityMarketMoveComponent` | `period` (20) | log(`sp500`[t] / `sp500`[t − `period`]): the S&P 500's move over `period` bars (the close of a US trading day D is read once FRED publishes it, stamped 23:00 UTC of the next trading day; weekends keep the last close) | unbounded, signed; above 0 when US equities rose; the same value for every coin at a bar | graded | log return (0.05 is about +5.1 %) | `period` + 1 (21) | `sp500` (a feed: FRED, from 2016-12-16, market-wide). Either value missing or not above 0, or a missing column, gives NaN. These settings raise when the component is built: `period` not an integer >= 1 | the equity market's trend read for a coin (risk appetite). Opens "macro and other markets". No `scaling_factor`: scale it with transforms |

```python class
class EquityMarketMoveComponent(SubStrategyComponent):
    """
    The S&P 500's move over the last `period` bars, in log terms:

        raw_value = log(sp500[t] / sp500[t - period])

    The US equity market's trend, read for a coin: crypto has moved with equities' risk appetite since 2020. The same
    value for every coin at a bar. The close of a US trading day D is read once FRED publishes it (stamped 23:00 UTC of
    the next trading day: on daily bars, the bar of that next trading day); weekends and holidays keep the last close. Units: log return (0.05 is about
    +5.1 %). Warm-up: `period` + 1 rows. NaN: either value missing (before 2016-12-16, FRED's first S&P 500 day on
    file) or not above 0, or a missing column.

    WHY THIS CANNOT LEAK: it reads only the sp500 column of rows t and t - period; a close is stamped when FRED
    publishes it (data/fetchers/macro_fetcher.py) and attached only to a bar closing after that time.
    """

    consumes_feeds = ("sp500",)

    def __init__(self, name="Equity market move", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _market_period("EquityMarketMoveComponent", self.parameters.get("period", 20))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "sp500" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'sp500_missing'}
            return
        now = pd.to_numeric(data["sp500"].iloc[-1], errors="coerce")
        then = pd.to_numeric(data["sp500"].iloc[-1 - self.period], errors="coerce")
        if not (now > 0 and then > 0):
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'sp500_missing'}
            return
        self._raw_value = float(np.log(now / then))
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
```

```python hand
def hand(df, params):
    n = int(params.get("period", 20))
    x = [float(v) for v in list(df["sp500"])]
    now, then = x[len(x) - 1], x[len(x) - 1 - n]
    if not (now > 0 and then > 0):
        return float("nan")
    return math.log(now / then)
```

classing: {"information": "macro and other markets", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "the S&P 500's log move over a window (read two days after each close): US equities' trend, read for a coin"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 194 classes: passed
real data (component_harness.check_real_data, daily, 41 coins, never a final coin, each close stamped when FRED publishes it, as the engine reads it): 0 without a value once warm, 3 settings; on 5 coins at the default: median 0.012, 95th percentile 0.059. On real rows: the bar of Monday 2021-01-04 reads the close of Thursday 2020-12-31 (published Monday)
script: strategy_designer_v2/steps_cards/runs/night_20261217/data_map/component_real_checks_macro.py
