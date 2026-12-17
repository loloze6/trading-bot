# DvolLevelComponent: night20261217_data_map | crypto's own implied volatility made usable (no plan: built with the DVOL series) | DvolLevelComponent

## attempt 1 (written by hand with the data map, not by the step's model)

answer: built
class: DvolLevelComponent
settings: {"period": 5}
reason: No component reads crypto's own expected volatility. Deribit's DVOL of bitcoin (no key, from 2021-03-24) gives it, one value a day; this class is its mean over a window, as VixLevelComponent for the VIX.

table: Feed-based components (non-OHLCV data)
row: | `DvolLevelComponent` | `period` (1) | mean of `dvol` over the last `period` rows, bar t included: bitcoin's DVOL (Deribit: the options market's expected volatility of bitcoin over 30 days, percent a year; the value at each day's end) | measured on 5 coins, 2021-2026: 5th percentile 36, median 54, 95th 91; never negative; the same for every coin at a bar | graded | index points (percent a year) | `period` (1) | `dvol` (a feed: Deribit, from 2021-03-24, market-wide). A NaN among the rows read (before 2021-03-24), or a missing column, gives NaN. These settings raise when the component is built: `period` not an integer >= 1 | crypto's own fear (the crypto VIX) read for a coin. No `scaling_factor`: scale it with transforms (compare with its own past through a regime rule or `zscore`) |

```python class
class DvolLevelComponent(SubStrategyComponent):
    """
    Crypto's own implied volatility over the last `period` bars, on average:

        raw_value = mean of dvol over the last `period` rows, bar t included

    DVOL is Deribit's index of bitcoin's options-implied volatility over the next 30 days, in percent a year (the
    crypto counterpart of the VIX): low in calm markets (around 40), high in fear (80 and above). A market-wide reading,
    the same for every coin (bitcoin's options are the market's deepest). The value at each day's end is read from its
    stamp on, by the first bar that starts at or after it (on daily bars, day D reads the value at D's start); between
    two ends the last one is kept. Units: index points (percent a year). Warm-up: `period` rows.
    NaN: a NaN among the rows read (before the index's first day, 2021-03-24), or a missing column.

    WHY THIS CANNOT LEAK: it reads only the dvol column of the last `period` rows; a day's value is stamped at that
    day's end, the instant it is the index's value, and attached only to a bar closing at or after it.
    """

    consumes_feeds = ("dvol",)

    def __init__(self, name="DVOL level", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _market_period("DvolLevelComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "dvol" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'dvol_missing'}
            return
        v = pd.to_numeric(data["dvol"].iloc[-self.period:], errors="coerce").to_numpy(dtype=float)
        if np.isnan(v).any():
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'dvol_missing'}
            return
        self._raw_value = float(v.mean())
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
    v = [float(x) for x in list(df["dvol"])][-n:]
    if any(x != x for x in v):
        return float("nan")
    return sum(v) / n
```

classing: {"information": "derivatives", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "bitcoin's options-implied volatility (DVOL) over a window: crypto's own fear; against the fear at a positive sign (reversal)"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 197 classes: passed
real data (component_harness.check_real_data, daily, 41 coins, never a final coin, the feed as the engine attaches it): 77,473 bars; a finite value on every bar once warm at the 3 settings; on 5 coins at the default: 5th percentile 36.2, median 53.7, 95th 91.2
script: strategy_designer_v2/steps_cards/runs/night_20261217/data_map/component_real_checks_dvol.py
