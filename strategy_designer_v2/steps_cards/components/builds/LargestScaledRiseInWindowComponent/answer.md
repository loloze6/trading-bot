# LargestScaledRiseInWindowComponent: loop20261203b_r07_run | 106-01.b2.d3_recent-deep-fall-holding_1d | LargestFallInWindowComponent

## attempt 1

answer: built
class: LargestScaledRiseInWindowComponent
settings: {"period": 10, "side": "down", "base": "percent"}
reason: No component gives the window's largest one-bar fall in percent. `LargestScaledRiseInWindowComponent` computes the same measure, the largest one-bar move of the window, but only for rises and only in usual swings. `negate` cannot give the fall side, because the clip at 0 and the max are inside, so the class is written again with a `side` setting and a `base` setting ("percent" drops the division by s). Their defaults keep today's output.

table: Directional components
row: | `LargestScaledRiseInWindowComponent` | `period` (5), `vol_period` (20), `side` ("up"), `base` ("std") | M = max over i = t-`period`+1 .. t of max(0, x_i), with x_i = close[i] / close[i-1] − 1 (`side` "up") or x_i = −(close[i] / close[i-1] − 1) (`side` "down"). `base` "std": M / s, where s = std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = t-`vol_period`+1 .. t, bar t's included; 0.0 when s = 0. `base` "percent": M x 100. With `period` 10, "down", "percent": max over i = t-9 .. t of max(0, −(close[i] / close[i-1] − 1)) x 100 | 0 and up, never negative. "up" grows with a rise and "down" grows with a fall. It is 0 when no bar of the window moved to the counted side, and it grows linearly with the window's biggest such bar. "std" is unbounded above. "down" with "percent" is 0 to below 100 | graded | "std": usual one-bar moves. "percent": percent of the prior close | max(`period`, `vol_period`) + 1 with "std" (21). `period` + 1 with "percent" (11 at the wished settings) | Closes only: the last (warmup) rows. A NaN close among them gives NaN. A close not above 0 among the return bases gives NaN (never on real bars). s = 0 (a flat return window, never on real bars) gives 0.0. These settings raise when the component is built: `period` < 1, `vol_period` < 2, `side` other than "up" or "down", `base` other than "std" or "percent" | stateless. `side` "up" with `base` "std" (the defaults) is the original output, unchanged. "down" is the fall-side mirror. `negate` on "up" is not it, because the clip and the max are inside, and no config step gives it, hence the setting. "percent" does not divide by s, and `vol_period` is not read with it. No config step undoes a division by a window's std, hence that setting. With `period` 1 and "std" it equals `VolatilityScaledReturnComponent` (`period` 1, `vol_period`) clipped at 0 ("up"), or negated and clipped at 0 ("down"). It is continuous in the closes, and it steps down when the biggest bar leaves the window. A flat bar adds 0. On 1d bars the wished settings give the deepest daily fall of the last 10 days in percent. No `scaling_factor`: scale it with transforms |

```python class
class LargestScaledRiseInWindowComponent(SubStrategyComponent):
    """
    The largest one-bar move to one side within the last `period` bars:

        x_i = close[i] / close[i-1] - 1          (side = "up", default)
        x_i = -(close[i] / close[i-1] - 1)       (side = "down")
        M   = max over i = t-period+1 .. t of max(0, x_i)
        base = "std" (default): raw_value = M / s, where s = std (ddof 1) of the vol_period one-bar returns
              close[j] / close[j-1] - 1, j = t-vol_period+1 .. t (bar t's included); 0.0 when s = 0
        base = "percent":       raw_value = M x 100   (vol_period not read)

    side "up" with base "std" (the defaults) is the original output, unchanged.
    With period 10, side "down" and base "percent" the output is the deepest daily fall of the last 10 bars, in percent.

    Range: 0 and up, never negative, with no sign of its own. "up" grows with a rise and "down" grows with a fall.
    It is 0 when no bar of the window moved to the counted side. "down" with "percent" is below 100.

    Warm-up: max(period, vol_period) + 1 rows with "std", and period + 1 rows with "percent", bar t included.

    NaN: a NaN close among the rows read gives NaN, and so does a close not above 0 among the return bases (never on
    real bars). s = 0 (a flat return window, never on real bars) gives 0.0.

    Building the component raises for: period < 1, vol_period < 2, a side other than "up" or "down", or a base
    other than "std" or "percent".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last get_required_periods() rows of data, the
    rows up to and including bar t (the last row); a close is known at its bar's close.
    """

    def __init__(self, name="LargestScaledRiseInWindow", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 5))
        if self.period < 1:
            raise ValueError(f"LargestScaledRiseInWindowComponent: period must be >= 1, got {self.period}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"LargestScaledRiseInWindowComponent: vol_period must be >= 2, got {self.vol_period}")
        self.side = self.parameters.get("side", "up")
        if self.side not in ("up", "down"):
            raise ValueError(f"LargestScaledRiseInWindowComponent: side must be 'up' or 'down', got {self.side!r}")
        self.base = self.parameters.get("base", "std")
        if self.base not in ("std", "percent"):
            raise ValueError(f"LargestScaledRiseInWindowComponent: base must be 'std' or 'percent', got {self.base!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        p = self.period
        prev = c[-(p + 1):-1]
        cur = c[-p:]
        if not (prev > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = cur / prev - 1.0
        moves = r if self.side == "up" else -r
        top = max(0.0, float(np.max(moves)))
        if self.base == "percent":
            value = top * 100.0
            s = None
        else:
            cv = c[-(self.vol_period + 1):]
            if not (cv[:-1] > 0).all():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            rv = cv[1:] / cv[:-1] - 1.0
            s = float(np.std(rv, ddof=1))
            value = 0.0 if not s > 0 else top / s
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"largest_move": top, "std": s, "side": self.side, "base": self.base}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "percent":
            return self.period + 1
        return max(self.period, self.vol_period) + 1
```

```python hand
def hand(df, params):
    import math
    period = int(params.get("period", 5))
    vol_period = int(params.get("vol_period", 20))
    side = params.get("side", "up")
    base = params.get("base", "std")
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    if base == "percent":
        need = period + 1
    else:
        need = max(period, vol_period) + 1
    for k in range(need):
        if c[t - k] != c[t - k]:
            return float("nan")
    # largest one-bar move to the counted side, bars t-period+1 .. t
    best = 0.0
    for i in range(t - period + 1, t + 1):
        if not c[i - 1] > 0:
            return float("nan")
        ret = c[i] / c[i - 1] - 1.0
        move = ret if side == "up" else -ret
        if move > best:
            best = move
    if base == "percent":
        return best * 100.0
    rets = []
    for j in range(t - vol_period + 1, t + 1):
        if not c[j - 1] > 0:
            return float("nan")
        rets.append(c[j] / c[j - 1] - 1.0)
    mean = 0.0
    for x in rets:
        mean += x
    mean /= len(rets)
    ss = 0.0
    for x in rets:
        ss += (x - mean) * (x - mean)
    s = math.sqrt(ss / (len(rets) - 1))
    if not s > 0:
        return 0.0
    return best / s
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "one rule", "why": "the largest one-bar fall (side=down:-1; side=up:+1) of the last period bars, in percent of the prior close (base=std: in usual one-bar swings)"}

checks:
LargestScaledRiseInWindowComponent: every check passed
the bot's suite: = 1707 passed, 16 skipped, 75 deselected, 95636 warnings in 151.95s (0:02:31) ==
