# CloseLocationTimesPriorDeclineComponent: night20261203_r04_run | 081-03_falling-calm-depth-times-high-close-fade_1d | CloseLocationTimesPriorDecline

## attempt 1

answer: built
class: CloseLocationTimesPriorDeclineComponent
settings: {"decline_period": 60}
reason: No component multiplies the close's location from the day's low by the depth of a multi-bar decline. `CloseLocationInRangeComponent` ("low") gives the first factor and `PriceEvolutionOnPeriodComponent` the second, but no config step multiplies two components. `FallCloseLocationComponent` uses the day's fall and the "high" reference, so it is not this measure. One new class computes the product.

table: Directional components
row: | `CloseLocationTimesPriorDeclineComponent` | `decline_period` (60) | (close[t] − low[t]) / (high[t] − low[t]) x max(0, −(close[t] / close[t-`decline_period`] − 1)) x 100; the location factor is 0.5 when high[t] = low[t] | 0 to below 100, never negative; no sign. It is 0 when the `decline_period`-bar return is 0 or positive, and 0 with the close at the day's low. It grows as the close nears the day's high (location 0 to 1 on real bars) and as the decline deepens (0 to below 100) | graded | share of the bar's range x percent | `decline_period` + 1 (61) | close (bars t and t-`decline_period`), high and low (bar t). A NaN in any value read gives NaN, whatever the sign of the return. A close[t-`decline_period`] not above 0 gives NaN (never on real bars). A zero range gives a location of 0.5. These settings raise when the component is built: `decline_period` not an integer >= 1 | stateless. Equals `CloseLocationInRangeComponent` (`reference` "low") x max(0, −`PriceEvolutionOnPeriodComponent` (`comparison_period` = `decline_period`)); no config step multiplies two components. Continuous in the prices while the range is above 0, and exactly 0 whenever the window did not fall. Ignores the open and the volume. On 1d bars the default gives how near the day's close is to its high, times the 60-day fall in percent. No `scaling_factor`: scale it with transforms |

```python class
class CloseLocationTimesPriorDeclineComponent(SubStrategyComponent):
    """
    The close's location in bar t's range, times the decline over the last decline_period bars:

        loc = (close[t] - low[t]) / (high[t] - low[t])      (0.5 when high[t] == low[t])
        dec = max(0, -(close[t] / close[t - decline_period] - 1)) x 100
        raw_value = loc x dec

    Range: 0 to below 100, never negative, no sign. It is 0 when the decline_period-bar return is 0 or positive,
    and 0 with the close at the bar's low. It grows as the close nears the bar's high and as the decline deepens.
    Warm-up: decline_period + 1 rows, bar t included.
    NaN: a NaN in close[t], close[t - decline_period], high[t] or low[t] gives NaN. A close[t - decline_period]
    not above 0 gives NaN (never on real bars).
    Building the component raises for a decline_period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads close[t], close[t - decline_period], high[t] and low[t] only. All of them are
    rows up to and including bar t, the last row of data.
    """

    def __init__(self, name="CloseLocationTimesPriorDecline", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("decline_period", 60)
        if isinstance(p, bool):
            raise ValueError(f"CloseLocationTimesPriorDeclineComponent: decline_period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"CloseLocationTimesPriorDeclineComponent: decline_period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"CloseLocationTimesPriorDeclineComponent: decline_period must be an integer >= 1, got {p!r}")
        self.decline_period = p_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float)
        c_t = float(close.iloc[-1])
        c_b = float(close.iloc[-1 - self.decline_period])
        h = float(data['high'].astype(float).iloc[-1])
        l = float(data['low'].astype(float).iloc[-1])
        if np.isnan(c_t) or np.isnan(c_b) or np.isnan(h) or np.isnan(l) or not c_b > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rng = h - l
        loc = 0.5 if rng == 0 else (c_t - l) / rng
        dec = max(0.0, -(c_t / c_b - 1.0)) * 100.0
        self._raw_value = float(loc * dec)
        self.confidence = 1.0
        self.debug_info = {'location': loc, 'decline_pct': dec}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.decline_period + 1
```

```python hand
def hand(df, params):
    p = int(params.get("decline_period", 60))
    closes = [float(x) for x in list(df["close"])]
    highs = [float(x) for x in list(df["high"])]
    lows = [float(x) for x in list(df["low"])]
    t = len(closes) - 1
    c_now = closes[t]
    c_then = closes[t - p]
    h = highs[t]
    l = lows[t]
    for x in (c_now, c_then, h, l):
        if x != x:
            return float("nan")
    if not c_then > 0:
        return float("nan")
    if h == l:
        location = 0.5
    else:
        location = (c_now - l) / (h - l)
    ret = c_now / c_then - 1.0
    fall = -ret if ret < 0 else 0.0
    return location * fall * 100.0
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "several rules combined", "why": "the close's location from the bar's low times the 60-bar percent decline, 0 unless the window fell"}

checks:
CloseLocationTimesPriorDeclineComponent: every check passed
the bot's suite: = 1697 passed, 16 skipped, 75 deselected, 95636 warnings in 138.89s (0:02:18) ==
