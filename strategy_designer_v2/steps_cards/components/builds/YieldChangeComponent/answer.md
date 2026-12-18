# YieldChangeComponent: night20261218_data_on_market_raw | US yields made readable (no plan: built with their feeds, the merge of 2026-12-18) | YieldChangeComponent

## attempt 1 (written by hand with the merge of the data mechanism's line on session B's, not by the step's model)

answer: built
class: YieldChangeComponent
settings: {"period": 20, "maturity": "2y"}
reason: No component reads US interest rates. FRED's 10-year and 2-year yields (no key, not revised) give them, one value a US trading day, market-wide; this class is the change of one of them, or of the curve, over a window, one rule with a `maturity` setting.

table: Feed-based components (non-OHLCV data)
row: | `YieldChangeComponent` | `period` (20), `maturity` (`2y`; `10y`, `10y-2y`) | y[t] − y[t − `period`], y = `us_2y_yield`, `us_10y_yield` or their difference (10-year minus 2-year, the curve) by `maturity`: a US Treasury yield's change over `period` bars, in percentage points (each close read once FRED publishes it; weekends keep the last close) | measured on the file's trading days, 2016-2026, over 20 rows: 2-year 5th percentile −0.32, median 0.02, 95th 0.46; 10-year −0.37, 0.02, 0.44; the curve −0.24, −0.01, 0.25; the same for every coin at a bar | graded | percentage points | `period` + 1 (21) | `us_10y_yield`, `us_2y_yield` (feeds: FRED, from 2016-01, market-wide; not revised). A NaN among the two rows read, or a missing column, gives NaN. These settings raise when the component is built: `period` not an integer >= 1; `maturity` not one of `2y`, `10y`, `10y-2y` | tightening or easing (money getting dearer or cheaper) read for a coin. No `scaling_factor`: scale it with transforms |

```python class
class YieldChangeComponent(SubStrategyComponent):
    """
    The change of a US Treasury yield over the last `period` bars, in percentage points:

        y(t)      = us_2y_yield, us_10y_yield, or us_10y_yield - us_2y_yield (the curve), by `maturity`
        raw_value = y(t) - y(t - period)

    A rising 2-year yield marks tightening (money getting dearer), when risk assets tend to fall together; the curve
    (10-year minus 2-year) steepening or flattening reads the same cycle from another side. A market-wide reading, the
    same for every coin. Each close is read once FRED publishes it (stamped 23:00 UTC of the next US trading day);
    weekends and holidays keep the last close. Units: percentage points (0.25 = a quarter point). Warm-up: `period` + 1
    rows. NaN: a NaN among the two rows read (before 2016-01), or a missing column.

    WHY THIS CANNOT LEAK: it reads only the yield columns of rows t and t - period; each close is stamped when FRED
    publishes it and attached only to a bar closing at or after that time. FRED does not revise these two series
    (2016-2021 as published on 2022-01-03 equal today's on 1,501 of 1,501 days each).
    """

    consumes_feeds = ("us_10y_yield", "us_2y_yield")

    def __init__(self, name="Yield change", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("YieldChangeComponent", self.parameters.get("period", 20))
        self.maturity = self.parameters.get("maturity", "2y")
        if self.maturity not in _YIELD_MATURITIES:
            raise ValueError(f"YieldChangeComponent: maturity must be one of {_YIELD_MATURITIES}, got {self.maturity!r}")
        self._raw_value = 0.0

    def _y(self, data, i):
        ten = pd.to_numeric(data["us_10y_yield"].iloc[i], errors="coerce")
        two = pd.to_numeric(data["us_2y_yield"].iloc[i], errors="coerce")
        return {"2y": two, "10y": ten, "10y-2y": ten - two}[self.maturity]

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if not all(c in data.columns for c in self.consumes_feeds):
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'yield_missing'}
            return
        now, then = float(self._y(data, -1)), float(self._y(data, -(self.period + 1)))
        if now != now or then != then:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'yield_missing'}
            return
        self._raw_value = now - then
        self.confidence = 1.0
        self.debug_info = {'period': self.period, 'maturity': self.maturity}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
```

```python hand
def hand(df, params):
    n = int(params.get("period", 20))
    m = params.get("maturity", "2y")
    ten = [float(x) for x in list(df["us_10y_yield"])]
    two = [float(x) for x in list(df["us_2y_yield"])]
    y = {"2y": two, "10y": ten, "10y-2y": [a - b for a, b in zip(ten, two)]}[m]
    now, then = y[-1], y[-(n + 1)]
    if now != now or then != then:
        return float("nan")
    return now - then
```

classing: {"information": "macro and other markets", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "a US Treasury yield's change over a window (2-year, 10-year or the curve): tightening, when risk assets fall together"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 201 classes
real data: the feed's file measured directly (over 20 trading days: 2-year 5th percentile -0.32, median 0.02, 95th 0.46 points; 10-year -0.37, 0.02, 0.44; the curve -0.24, -0.01, 0.25); the feed as the engine attaches it: tests/test_extra_series_review.py (the cut test and the known-at test on real rows)
