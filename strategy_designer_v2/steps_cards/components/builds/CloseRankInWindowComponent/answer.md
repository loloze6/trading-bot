# CloseRankInWindowComponent: loop20261203b_r07_run | 109-02_chop-few-closes-above-rises_1d | CloseRankInWindowComponent

## attempt 1

answer: built
class: CloseRankInWindowComponent
settings: {"period": 30}
reason: No component of the catalogue ranks the current close among its own prior closes. The rank-based components rank a volatility or a mean move, and the distance and position components (`DistanceFromHighComponent`, `DonchianBreakoutComponent`) measure a price distance, not how many past closes sit above today's. One new class computes 1 minus the share of the `period` prior closes strictly above close[t].

table: Regime measures
row: | `CloseRankInWindowComponent` | `period` (30) | 1 − (number of i in t-`period` .. t-1 with close[i] > close[t]) / `period`, which equals (number of those closes <= close[t]) / `period`; bar t is excluded from the window | 0 to 1 in steps of 1/`period`, never negative. It is 0 when every prior close of the window was higher and 1 when none was (close[t] at or above all of them). It grows with a rise | regime measure | dimensionless (share of the window's prior closes) | `period` + 1 (31) | closes only (last `period` + 1 rows). A NaN close among them gives NaN. These settings raise when the component is built: `period` not an integer >= 1 | stateless. Ties (a prior close equal to close[t]) count as not above. It steps by 1/`period` as close[t] crosses a prior close or as closes enter or leave the window. Not `DonchianBreakoutComponent` (position in the price range) and not `DistanceFromHighComponent` (percent from the extreme): this counts closes and ignores distances. No `scaling_factor`: scale it with transforms |

```python class
class CloseRankInWindowComponent(SubStrategyComponent):
    """
    Where today's close ranks among the closes before it, on every bar:

        W = close[t - period .. t - 1]                (bar t excluded, period closes)
        A = number of i in W with close[i] > close[t] (strictly above; ties are not above)
        raw_value = 1 - A / period

    Range: 0 to 1 in steps of 1/period, never negative. It is 0 when every prior close of the window was higher
    and 1 when none was (close[t] at or above all of them). It grows with a rise. It carries no sign of its own;
    it reads a level (the close's rank in its recent past).
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN close among the last period + 1 rows gives NaN. A missing `close` column raises.
    Building the component raises for a period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data, bar t (the last
    row) included; every close is known at its bar's close.
    """

    def __init__(self, name="Close rank in window", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 30)
        if isinstance(p, bool):
            raise ValueError(f"CloseRankInWindowComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"CloseRankInWindowComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"CloseRankInWindowComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        closes = data['close'].astype(float).iloc[-(self.period + 1):].to_numpy()
        if np.isnan(closes).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        current = closes[-1]
        prior = closes[:-1]
        above = int(np.sum(prior > current))
        self._raw_value = float(1.0 - above / self.period)
        self.confidence = 1.0
        self.debug_info = {'closes_above': above, 'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
```

```python hand
def hand(df, params):
    n = int(params.get("period", 30))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    if c[t] != c[t]:
        return float("nan")
    above = 0
    for k in range(1, n + 1):
        x = c[t - k]
        if x != x:
            return float("nan")
        if x > c[t]:
            above = above + 1
    return 1.0 - above / n
```

classing: {"information": "price", "reading": "level", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "1 minus the share of the prior period closes lying strictly above today's close: the close's rank in its recent past"}

checks:
CloseRankInWindowComponent: every check passed
the bot's suite: = 1708 passed, 16 skipped, 75 deselected, 95636 warnings in 162.39s (0:02:42) ==
