# ScaledFallTimesPriorDeclineComponent: loop20261203b_r01_run | 103-01.d2_sharp-drop-extending-decline-rebound_1d | ScaledFallTimesPriorDeclineComponent

## attempt 1

answer: built
class: ScaledFallTimesPriorDeclineComponent
settings: {"window": 20, "decline_period": 5}
reason: No catalogue component computes this measure. `FallVolumeTimesPriorDeclineComponent` scales the fall by a std, weights it by volume and takes the prior decline in percent as a factor, not as 1 + the decline in usual 5-bar moves. `VolatilityRankedFallComponent` and the other fall readings carry no prior-decline amplifier. The measure is one product computed from closes only, so one new class computes it.

table: Directional components
row: | `ScaledFallTimesPriorDeclineComponent` | `window` (20), `decline_period` (5) | max(0, −(close[t] / close[t-1] − 1) / m) x (1 + max(0, −(close[t-1] / close[t-1-`decline_period`] − 1)) / u). m = mean of abs(close[j] / close[j-1] − 1) over j = t-`window`+1 .. t, bar t's return included. u = mean of abs(close[i] / close[i-`decline_period`] − 1) over i = t-`window` .. t-1, the overlapping `decline_period`-bar returns ending at each of the `window` bars up to t-1. The first factor is 0 when m = 0. The amplifier term is 0 when u = 0 | 0 and up, unbounded above in practice, never negative; no direction. It is 0 on up and flat bars. The first factor is at most `window`, because today's return is one of those averaged in m. The amplifier runs from 1 to 1 + `window`, being 1 when close[t-1] is not below close[t-1-`decline_period`]. It grows with the day's fall in usual daily moves and with the prior fall in usual `decline_period`-bar moves | graded | usual one-bar moves x (1 + prior fall in usual `decline_period`-bar moves) | `window` + `decline_period` + 1 (26) | Closes only (last `window` + `decline_period` + 1 rows). A NaN close among them gives NaN, and so does a close not above 0 there (never on real bars). m = 0 gives 0, because the fall is then 0 too. u = 0 gives an amplifier of 1, because the prior fall is then 0 too. These settings raise when the component is built: `window` < 1, `decline_period` < 1 | Stateless. The prior decline ends at bar t-1, so the falling day cannot deepen it. It is continuous in the closes and exactly 0 on every bar that did not close down. Not `FallVolumeTimesPriorDeclineComponent`, which reads volume, divides by a std and multiplies by the decline in percent. One-sided, a sharp-drop-in-a-decline (rebound) reading. On 1d bars the defaults give the day's fall in usual 20-day daily moves, times 1 + the 5-day fall into yesterday in usual 5-day moves. No `scaling_factor`: scale it with transforms |

```python class
class ScaledFallTimesPriorDeclineComponent(SubStrategyComponent):
    """
    The day's fall in usual one-bar moves, amplified by the prior decline in usual multi-bar moves:

        m = mean(abs(close[j] / close[j-1] - 1), j = t-window+1 .. t)                  (bar t's return included)
        u = mean(abs(close[i] / close[i-decline_period] - 1), i = t-window .. t-1)      (ending at t-1)
        F = max(0, -(close[t] / close[t-1] - 1)) / m      (0 when m = 0)
        P = max(0, -(close[t-1] / close[t-1-decline_period] - 1)) / u   (0 when u = 0)
        raw_value = F x (1 + P)

    Range: 0 and up, never negative, no direction. It is 0 on up and flat bars. F is at most window, and
    1 + P runs from 1 to 1 + window. The value grows with the day's fall in usual daily moves and with the
    prior decline in usual decline_period-bar moves. Graded and continuous in the closes.
    Warm-up: window + decline_period + 1 rows, bar t included.
    NaN: a NaN close, or a close not above 0, among those rows gives NaN.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last window + decline_period + 1 rows of
    data, ending at bar t (the last row). The prior decline and u end at bar t-1.

    Building the component raises for window < 1 or decline_period < 1.
    """

    def __init__(self, name="ScaledFallTimesPriorDecline", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 20))
        if self.window < 1:
            raise ValueError(f"ScaledFallTimesPriorDeclineComponent: window must be >= 1, got {self.window}")
        self.decline_period = int(self.parameters.get("decline_period", 5))
        if self.decline_period < 1:
            raise ValueError(
                f"ScaledFallTimesPriorDeclineComponent: decline_period must be >= 1, got {self.decline_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or (c <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        w = self.window
        d = self.decline_period
        t = len(c) - 1
        r1 = c[t - w + 1:t + 1] / c[t - w:t] - 1.0
        m = float(np.mean(np.abs(r1)))
        rd = c[t - w:t] / c[t - w - d:t - d] - 1.0
        u = float(np.mean(np.abs(rd)))
        ret = c[t] / c[t - 1] - 1.0
        f = max(0.0, -ret) / m if m > 0 else 0.0
        prior = max(0.0, -(c[t - 1] / c[t - 1 - d] - 1.0))
        p = prior / u if u > 0 else 0.0
        self._raw_value = float(f * (1.0 + p))
        self.confidence = 1.0
        self.debug_info = {"fall_in_usual_moves": f, "prior_decline_in_usual_moves": p, "m": m, "u": u}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.window + self.decline_period + 1
```

```python hand
def hand(df, params):
    w = int(params.get("window", 20))
    d = int(params.get("decline_period", 5))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = w + d + 1
    for k in range(need):
        x = c[t - k]
        if x != x or not x > 0:
            return float("nan")
    # usual one-bar move: returns ending at t-w+1 .. t
    s1 = 0.0
    for j in range(t - w + 1, t + 1):
        s1 = s1 + abs(c[j] / c[j - 1] - 1.0)
    m = s1 / w
    # usual d-bar move: returns ending at t-w .. t-1
    sd = 0.0
    for i in range(t - w, t):
        sd = sd + abs(c[i] / c[i - d] - 1.0)
    u = sd / w
    day = c[t] / c[t - 1] - 1.0
    fall = -day if day < 0 else 0.0
    f = fall / m if m > 0 else 0.0
    pr = c[t - 1] / c[t - 1 - d] - 1.0
    prior = -pr if pr < 0 else 0.0
    p = prior / u if u > 0 else 0.0
    return f * (1.0 + p)
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "several rules combined", "why": "the day's fall in usual one-bar moves times (1 + the prior decline_period-bar fall into t-1 in usual decline_period-bar moves)"}

checks:
ScaledFallTimesPriorDeclineComponent: every check passed
the bot's suite: = 1700 passed, 16 skipped, 75 deselected, 95636 warnings in 132.61s (0:02:12) ==
