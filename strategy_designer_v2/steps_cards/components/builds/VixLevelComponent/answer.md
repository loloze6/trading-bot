# VixLevelComponent: night20261217_data_map | traditional markets made usable (no plan: built with the macro series) | VixLevelComponent

## attempt 1 (written by hand with the data map's macro series, not by the step's model)

answer: built
class: VixLevelComponent
settings: {"period": 5}
reason: No component reads the equity market's fear. The VIX's daily close (FRED) gives it; this class is its mean over a window.

table: Feed-based components (non-OHLCV data)
row: | `VixLevelComponent` | `period` (1) | mean of `vix` over the last `period` rows, bar t included: the VIX (the options market's expected volatility of the S&P 500 over 30 days, percent a year; read once FRED publishes it) | about 9 to 80, never negative; 12 to 15 calm, 30 and above fear; the same for every coin at a bar | graded | index points | `period` (1) | `vix` (a feed: FRED, from 1990, market-wide). A NaN among the rows read, or a missing column, gives NaN. These settings raise when the component is built: `period` not an integer >= 1 | the equity market's fear read for a coin. No `scaling_factor`: scale it with transforms (`standardise` centres nothing; compare with its own past through a regime rule or `zscore`) |

```python class
class VixLevelComponent(SubStrategyComponent):
    """
    The VIX over the last `period` bars, on average:

        raw_value = mean of vix over the last `period` rows, bar t included

    The VIX is the options market's expected volatility of the S&P 500 over the next 30 days, in percent a year: low in
    calm markets (12 to 15), high in fear (30 and above). A market-wide reading, the same for every coin. The close of
    day D is read once FRED publishes it (the next trading day, 23:00 UTC); weekends keep the last close. Units: index points. Warm-up:
    `period` rows. NaN: a NaN among the rows read (before the file's first row), or a missing column.

    WHY THIS CANNOT LEAK: it reads only the vix column of the last `period` rows; a close is stamped when FRED
    publishes it and attached only to a bar closing after that time.
    """

    consumes_feeds = ("vix",)

    def __init__(self, name="VIX level", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _market_period("VixLevelComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "vix" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'vix_missing'}
            return
        v = pd.to_numeric(data["vix"].iloc[-self.period:], errors="coerce").to_numpy(dtype=float)
        if np.isnan(v).any():
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'vix_missing'}
            return
        self._raw_value = float(v.mean())
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period


# ============================================================================
# COMPONENT: AVERAGE TRADE SIZE (2026-12-17, the data map: the trade count made readable, feed trade_count)
# ============================================================================
```

```python hand
def hand(df, params):
    n = int(params.get("period", 1))
    x = [float(v) for v in list(df["vix"])]
    total = 0.0
    for k in range(n):
        v = x[len(x) - 1 - k]
        if v != v:
            return float("nan")
        total = total + v
    return total / n
```

classing: {"information": "macro and other markets", "reading": "level", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "the VIX (US equities' expected volatility) over a window: it rises as equities fall; against the fear at a positive sign (reversal)"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 194 classes: passed
real data (as above): 97,433 bars, 0 without a value once warm, 3 settings; on 5 coins at the default: median 17.9, 95th percentile 30.5
script: strategy_designer_v2/steps_cards/runs/night_20261217/data_map/component_real_checks_macro.py
