# FallCloseLocationComponent: night20261203_r03_run | 098-01_big-rise-high-close-giveback_1d | RiseCloseLocationComponent

## attempt 1

answer: built
class: FallCloseLocationComponent
settings: {"vol_period": 30, "base": "std", "exclude_current": 0, "side": "up"}
reason: The wished measure is the rise-side mirror of `FallCloseLocationComponent`: the day's move in usual moves, clipped at 0, times the close's location in the bar's range, read from the side the move points to. `negate` cannot give it, because the clip sits inside the product and the location factor flips from (high − close) to (close − low). So the same class gets a `side` setting, and its default "down" keeps today's output exactly.

table: Directional components
row: | `FallCloseLocationComponent` | `vol_period` (60), `base` ("std"), `exclude_current` (0), `side` ("down") | F x loc. Side "down": loc = (high[t] − close[t]) / (high[t] − low[t]). Side "up": loc = (close[t] − low[t]) / (high[t] − low[t]). loc is 0.5 when high[t] = low[t]. The move M is max(0, −(close[t] / close[t-1] − 1)) for "down" and max(0, close[t] / close[t-1] − 1) for "up". With `base` "std": F = M / s, where s is the std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = t-`exclude_current`-`vol_period`+1 .. t-`exclude_current`; F = 0 when s = 0. With `base` "mean_bar_range": F = max(0, ±(close[t] − close[t-1])) / B, where B = mean(high[i] − low[i]) over i = t-`exclude_current`-`vol_period`+1 .. t-`exclude_current`; F = 0 when B = 0. With `vol_period` 30, "std", `exclude_current` 0 and "up": max(0, (close[t] / close[t-1] − 1) / s30) x (close[t] − low[t]) / (high[t] − low[t]) | 0 and up, unbounded above, never negative; no direction. "down" is 0 on up and flat bars, and grows with the fall and as the close nears the low. "up" is 0 on down and flat bars, and grows with the rise and as the close nears the high. With "mean_bar_range" and `exclude_current` 0, the move factor is at most `vol_period` on real bars | graded | "std": usual moves x share of the bar's range. "mean_bar_range": mean bar ranges x share of the bar's range | "std": `vol_period` + 1 + `exclude_current` (61; 31 at the wished settings). "mean_bar_range": max(`vol_period` + `exclude_current`, 2) | "std": reads the `vol_period` + 1 closes ending at bar t-`exclude_current`, plus close[t-1] and close[t], and the high and low of bar t. "mean_bar_range": reads close[t] and close[t-1], and the high and low of bar t and of the base rows. A NaN in any value read gives NaN. With "std", a close not above 0 among the return bases or at close[t-1] gives NaN (never on real bars). s = 0 or B = 0 gives 0 (never on real bars). These settings raise when the component is built: `vol_period` < 2 with "std", `vol_period` < 1, `base` other than "std" or "mean_bar_range", `exclude_current` not 0 or 1, `side` other than "down" or "up" | Stateless. `side` "down" (the default), with every `base` and `exclude_current`, is the original output, unchanged. "up" is the rise-side mirror: the day's rise times how near the close is to the day's high. `negate` on "down" is not it, and no config step gives it, hence the setting. With "up", the location factor is `CloseLocationInRangeComponent` (`reference` "low"). Continuous in the prices while the range is above 0, and exactly 0 on every bar that did not close to the counted side. On 1d bars the wished settings give the day's rise in usual 30-day moves times how near the close is to the day's high. One-sided for each side. No `scaling_factor`: scale it with transforms |

```python class
class FallCloseLocationComponent(SubStrategyComponent):
    """
    A one-day move to one side, scaled by a usual size, times where bar t closed in its range:

        side = "down" (default): move = max(0, -(close[t] / close[t-1] - 1))   ("std")
                                 move = max(0, close[t-1] - close[t])           ("mean_bar_range")
                                 loc  = (high[t] - close[t]) / (high[t] - low[t])
        side = "up":             move = max(0, close[t] / close[t-1] - 1)       ("std")
                                 move = max(0, close[t] - close[t-1])           ("mean_bar_range")
                                 loc  = (close[t] - low[t]) / (high[t] - low[t])
        loc = 0.5 when high[t] = low[t] (either side)

        base = "std" (default):     F = move / s, where s = std (ddof 1) of the vol_period one-bar returns
                                    close[j] / close[j-1] - 1, j = t-exclude_current-vol_period+1 .. t-exclude_current.
                                    F = 0 when s = 0.
        base = "mean_bar_range":    F = move / B, where B = mean(high[i] - low[i]) over
                                    i = t-exclude_current-vol_period+1 .. t-exclude_current.
                                    F = 0 when B = 0.
        raw_value = F x loc

    side "down", with every base and exclude_current, is the original output, unchanged. side "up" is the
    rise-side mirror: with vol_period 30, base "std", exclude_current 0 the output is
    max(0, (close[t] / close[t-1] - 1) / s30) x (close[t] - low[t]) / (high[t] - low[t]).

    Range: 0 and up, unbounded above, never negative, no direction. The value is 0 on bars that did not close to
    the counted side, and it grows with the move and as the close nears the extreme on that side.

    Warm-up: vol_period + 1 + exclude_current rows with "std"; max(vol_period + exclude_current, 2) rows with
    "mean_bar_range"; bar t included.

    NaN: a NaN in any value read gives NaN. With "std", a close not above 0 among the return bases or at
    close[t-1] gives NaN (never on real bars). s = 0 or B = 0 gives 0.0.
    Building the component raises for a vol_period below 1 (below 2 with "std"), a base other than "std" or
    "mean_bar_range", an exclude_current other than 0 or 1, or a side other than "down" or "up".

    WHY THIS CANNOT LEAK: it reads only the close, high and low of the rows up to and including bar t (the last
    row of data): close[t], close[t-1], high[t], low[t], and the base rows ending at bar t-exclude_current. Every
    one of these values is known at bar t's close.
    """

    def __init__(self, name="FallCloseLocation", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 60))
        self.base = self.parameters.get("base", "std")
        if self.base not in ("std", "mean_bar_range"):
            raise ValueError(f"FallCloseLocationComponent: base must be 'std' or 'mean_bar_range', got {self.base!r}")
        if self.vol_period < 1:
            raise ValueError(f"FallCloseLocationComponent: vol_period must be >= 1, got {self.vol_period}")
        if self.base == "std" and self.vol_period < 2:
            raise ValueError(f"FallCloseLocationComponent: vol_period must be >= 2 with base 'std', got {self.vol_period}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool) or ex not in (0, 1):
            raise ValueError(f"FallCloseLocationComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self.side = self.parameters.get("side", "down")
        if self.side not in ("down", "up"):
            raise ValueError(f"FallCloseLocationComponent: side must be 'down' or 'up', got {self.side!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float).to_numpy()
        high = data['high'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        n = len(close)
        vp = self.vol_period
        ex = self.exclude_current
        c_t = close[n - 1]
        c_p = close[n - 2]
        h_t = high[n - 1]
        l_t = low[n - 1]
        if np.isnan(c_t) or np.isnan(c_p) or np.isnan(h_t) or np.isnan(l_t):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if self.base == "std":
            cw = close[n - 1 - ex - vp: n - ex]
            if np.isnan(cw).any() or not (cw[:-1] > 0).all() or not c_p > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            rets = cw[1:] / cw[:-1] - 1.0
            s = float(np.std(rets, ddof=1))
            r_t = c_t / c_p - 1.0
            move = max(0.0, r_t) if self.side == "up" else max(0.0, -r_t)
            factor = move / s if s > 0 else 0.0
            scale = s
        else:
            hw = high[n - ex - vp: n - ex]
            lw = low[n - ex - vp: n - ex]
            if np.isnan(hw).any() or np.isnan(lw).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            b = float(np.mean(hw - lw))
            d = c_t - c_p
            move = max(0.0, d) if self.side == "up" else max(0.0, -d)
            factor = move / b if b > 0 else 0.0
            scale = b
        rng = h_t - l_t
        if rng == 0:
            loc = 0.5
        elif self.side == "up":
            loc = (c_t - l_t) / rng
        else:
            loc = (h_t - c_t) / rng
        self._raw_value = float(factor * loc)
        self.confidence = 1.0
        self.debug_info = {'move_factor': factor, 'location': loc, 'scale': scale,
                           'base': self.base, 'side': self.side, 'exclude_current': ex}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        if self.base == "std":
            return self.vol_period + 1 + self.exclude_current
        return max(self.vol_period + self.exclude_current, 2)
```

```python hand
def hand(df, params):
    import math
    vp = int(params.get("vol_period", 60))
    base = params.get("base", "std")
    ex = int(params.get("exclude_current", 0))
    side = params.get("side", "down")
    c = [float(x) for x in list(df["close"])]
    h = [float(x) for x in list(df["high"])]
    lo = [float(x) for x in list(df["low"])]
    t = len(c) - 1

    def isnan(x):
        return x != x

    # Values of bar t and the prior close
    if isnan(c[t]) or isnan(c[t - 1]) or isnan(h[t]) or isnan(lo[t]):
        return float("nan")

    if base == "std":
        # One-bar returns ending at bars t-ex-vp+1 .. t-ex
        rets = []
        for j in range(t - ex - vp + 1, t - ex + 1):
            a = c[j - 1]
            b = c[j]
            if isnan(a) or isnan(b):
                return float("nan")
            if not a > 0:
                return float("nan")
            rets.append(b / a - 1.0)
        if not c[t - 1] > 0:
            return float("nan")
        mean_r = sum(rets) / len(rets)
        var = 0.0
        for r in rets:
            var += (r - mean_r) ** 2
        s = math.sqrt(var / (len(rets) - 1))
        day = c[t] / c[t - 1] - 1.0
        if side == "up":
            move = day if day > 0 else 0.0
        else:
            move = -day if day < 0 else 0.0
        f = move / s if s > 0 else 0.0
    else:
        # Mean bar range over bars t-ex-vp+1 .. t-ex
        total = 0.0
        for i in range(t - ex - vp + 1, t - ex + 1):
            if isnan(h[i]) or isnan(lo[i]):
                return float("nan")
            total += h[i] - lo[i]
        bmean = total / vp
        diff = c[t] - c[t - 1]
        if side == "up":
            move = diff if diff > 0 else 0.0
        else:
            move = -diff if diff < 0 else 0.0
        f = move / bmean if bmean > 0 else 0.0

    # Where bar t closed in its range, read from the counted side
    width = h[t] - lo[t]
    if width == 0:
        loc = 0.5
    elif side == "up":
        loc = (c[t] - lo[t]) / width
    else:
        loc = (h[t] - c[t]) / width
    return f * loc
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "several rules combined", "why": "the day's rise in usual one-bar moves (clipped at 0) times how near the close is to the day's high"}

checks:
FallCloseLocationComponent: every check passed
the bot's suite: = 1694 passed, 16 skipped, 75 deselected, 95636 warnings in 134.93s (0:02:14) ==

---

# The same setting built by night20261203_r02_run (kept by the merge; the class kept is the one above: runs/NIGHT_MERGE_FIXES_RUN.md)

# FallCloseLocationComponent: night20261203_r02_run | 097-03_rise-times-close-height-fade_1d | RiseCloseLocationInMeanRanges

## attempt 1

answer: built
class: FallCloseLocationComponent
settings: {"vol_period": 30, "base": "mean_bar_range", "exclude_current": 1, "side": "up"}
reason: `FallCloseLocationComponent` with "mean_bar_range" and `exclude_current` 1 computes this measure on the fall side only, and the wish is its rise-side mirror. `negate` does not give that mirror, because the clip at 0 is inside the product and the location factor changes reference, and no other config step gives it either. So the class is written again with a `side` setting whose default "down" keeps today's output exactly.

table: Directional components
row: | `FallCloseLocationComponent` | `vol_period` (60), `base` ("std"), `exclude_current` (0), `side` ("down") | F x loc. `side` "down": loc = (high[t] − close[t]) / (high[t] − low[t]); `side` "up": loc = (close[t] − low[t]) / (high[t] − low[t]); loc = 0.5 when high[t] = low[t]. With m = close[t] − close[t-1] ("up") or close[t-1] − close[t] ("down"): `base` "std": F = max(0, m / close[t-1]) / s, s = std (ddof 1) of the `vol_period` one-bar returns close[j] / close[j-1] − 1, j = t-`exclude_current`-`vol_period`+1 .. t-`exclude_current`, F = 0 when s = 0. `base` "mean_bar_range": F = max(0, m) / B, B = mean(high[i] − low[i]) over the same i, F = 0 when B = 0. With `vol_period` 30, "mean_bar_range", `exclude_current` 1, "up": max(0, close[t] − close[t-1]) / mean(high[i] − low[i], i = t-30 .. t-1) x (close[t] − low[t]) / (high[t] − low[t]) | 0 and up, unbounded above, never negative; no direction. "down" is 0 on up and flat bars and grows with the fall and as the close nears the bar's low. "up" is 0 on down and flat bars and grows with the rise and as the close nears the bar's high. With "mean_bar_range" and `exclude_current` 0 the move factor is at most `vol_period` on real bars | graded | "std": usual moves x share of the bar's range. "mean_bar_range": mean bar ranges x share of the bar's range | "std": `vol_period` + 1 + `exclude_current` (61). "mean_bar_range": max(`vol_period` + `exclude_current`, 2) (31 at the wished settings) | "std": the `vol_period` + 1 closes ending at bar t-`exclude_current`, close[t-1], close[t], and the high and low of bar t. "mean_bar_range": close[t], close[t-1], and the high and low of bar t and of the base rows. A NaN in any value read gives NaN. With "std", a close not above 0 among the return bases or at close[t-1] gives NaN (never on real bars). s = 0 or B = 0 gives 0 (never on real bars). These settings raise when the component is built: `vol_period` < 1; `vol_period` < 2 with "std"; `base` other than "std" or "mean_bar_range"; `exclude_current` not 0 or 1; `side` other than "down" or "up" | Stateless. `side` "down" (the default), with every `base` and `exclude_current`, is the original output, unchanged. "up" is the rise-side mirror, with the close's location measured from the low; `negate` on "down" is not it, hence the setting. At the wished settings "up" equals `BreakoutInMeanRangesComponent` (`period` 1, `side` "above", `high_current` 0, `source` "close", `base_period` 30, `base_exclude_current` 1) x `CloseLocationInRangeComponent` (`reference` "low"). On 1d bars that is the day's rise in prior 30-day mean daily ranges, times how near the close is to the day's high. The value is continuous in the prices while the range is above 0, and exactly 0 on every bar that did not move to the counted side. It is one-sided. No `scaling_factor`: scale it with transforms |

```python class
class FallCloseLocationComponent(SubStrategyComponent):
    """
    A one-bar move to the counted side, in usual moves, times where the close sits in the bar's range:

        side = "down" (default): m = close[t-1] - close[t],  loc = (high[t] - close[t]) / (high[t] - low[t])
        side = "up":             m = close[t] - close[t-1],  loc = (close[t] - low[t]) / (high[t] - low[t])
        loc = 0.5 when high[t] = low[t]
        base window: i = t-exclude_current-vol_period+1 .. t-exclude_current
            (exclude_current 0: bar t included; 1: bars t-vol_period .. t-1)
        base = "std" (default):      F = max(0, m / close[t-1]) / s,  s = std (ddof 1) of close[i]/close[i-1] - 1
                                     over the base window; F = 0 when s = 0
        base = "mean_bar_range":     F = max(0, m) / B,  B = mean(high[i] - low[i]) over the base window;
                                     F = 0 when B = 0
        raw_value = F x loc

    side "down" (the default), with every base and exclude_current, is the original output, unchanged.
    side "up" is its rise-side mirror. With vol_period 30, base "mean_bar_range", exclude_current 1 and side "up":
    max(0, close[t] - close[t-1]) / mean(high[i] - low[i], i = t-30 .. t-1) x (close[t] - low[t]) / (high[t] - low[t]).
    Range: 0 and up, unbounded above, never negative; no direction. It is 0 on bars not moving to the counted side.
    Warm-up: "std": vol_period + 1 + exclude_current rows; "mean_bar_range": max(vol_period + exclude_current, 2).

    NaN: a NaN in any value read gives NaN. With "std", a close not above 0 among the return bases or at close[t-1]
    gives NaN. s = 0 or B = 0 gives 0.

    WHY THIS CANNOT LEAK: it reads the close, high and low of bar t (the last row of data), close[t-1], and the
    base rows t-exclude_current-vol_period .. t-exclude_current, all at or before bar t.
    """

    def __init__(self, name="FallCloseLocation", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 60))
        self.base = self.parameters.get("base", "std")
        if self.base not in ("std", "mean_bar_range"):
            raise ValueError(f"FallCloseLocationComponent: base must be 'std' or 'mean_bar_range', got {self.base!r}")
        if self.vol_period < 1:
            raise ValueError(f"FallCloseLocationComponent: vol_period must be >= 1, got {self.vol_period}")
        if self.base == "std" and self.vol_period < 2:
            raise ValueError(f"FallCloseLocationComponent: vol_period must be >= 2 with base 'std', got {self.vol_period}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(f"FallCloseLocationComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self.side = self.parameters.get("side", "down")
        if self.side not in ("down", "up"):
            raise ValueError(f"FallCloseLocationComponent: side must be 'down' or 'up', got {self.side!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].astype(float).to_numpy()
        h = data['high'].astype(float).to_numpy()
        lo = data['low'].astype(float).to_numpy()
        t = len(c) - 1
        ex = self.exclude_current
        vp = self.vol_period
        hi_t, lo_t, c_t, c_p = h[t], lo[t], c[t], c[t - 1]
        m = (c_t - c_p) if self.side == "up" else (c_p - c_t)
        if self.base == "std":
            closes = c[t - ex - vp: t - ex + 1]
            vals = np.concatenate([closes, [hi_t, lo_t, c_t, c_p]])
            if np.isnan(vals).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            if (closes[:-1] <= 0).any() or not c_p > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            rets = closes[1:] / closes[:-1] - 1.0
            s = float(np.std(rets, ddof=1))
            f = max(0.0, m / c_p) / s if s > 0 else 0.0
            scale = s
        else:
            hb = h[t - ex - vp + 1: t - ex + 1]
            lb = lo[t - ex - vp + 1: t - ex + 1]
            vals = np.concatenate([hb, lb, [hi_t, lo_t, c_t, c_p]])
            if np.isnan(vals).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            b = float(np.mean(hb - lb))
            f = max(0.0, m) / b if b > 0 else 0.0
            scale = b
        rng = hi_t - lo_t
        if rng == 0:
            loc = 0.5
        elif self.side == "up":
            loc = (c_t - lo_t) / rng
        else:
            loc = (hi_t - c_t) / rng
        self._raw_value = float(f * loc)
        self.confidence = 1.0
        self.debug_info = {'move_factor': f, 'location': loc, 'scale': scale, 'side': self.side, 'base': self.base}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "std":
            return self.vol_period + 1 + self.exclude_current
        return max(self.vol_period + self.exclude_current, 2)
```

```python hand
def hand(df, params):
    import math
    vp = int(params.get("vol_period", 60))
    base = params.get("base", "std")
    ex = int(params.get("exclude_current", 0))
    side = params.get("side", "down")
    c = [float(x) for x in list(df["close"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    t = len(c) - 1
    if side == "up":
        move = c[t] - c[t - 1]
    else:
        move = c[t - 1] - c[t]
    read = [h[t], l[t], c[t], c[t - 1]]
    if base == "std":
        # returns j = t-ex-vp+1 .. t-ex, each needs close[j-1] and close[j]
        js = [t - ex - k for k in range(vp)]
        for j in js:
            read.append(c[j])
            read.append(c[j - 1])
        for x in read:
            if x != x:
                return float("nan")
        for j in js:
            if not c[j - 1] > 0:
                return float("nan")
        if not c[t - 1] > 0:
            return float("nan")
        rets = [c[j] / c[j - 1] - 1.0 for j in js]
        mu = sum(rets) / len(rets)
        var = sum((r - mu) ** 2 for r in rets) / (len(rets) - 1)
        s = math.sqrt(var)
        f = max(0.0, move / c[t - 1]) / s if s > 0 else 0.0
    else:
        idx = [t - ex - k for k in range(vp)]
        for i in idx:
            read.append(h[i])
            read.append(l[i])
        for x in read:
            if x != x:
                return float("nan")
        b = sum(h[i] - l[i] for i in idx) / len(idx)
        f = max(0.0, move) / b if b > 0 else 0.0
    rng = h[t] - l[t]
    if rng == 0:
        loc = 0.5
    elif side == "up":
        loc = (c[t] - l[t]) / rng
    else:
        loc = (h[t] - c[t]) / rng
    return f * loc
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "several rules combined", "why": "the day's rise in prior 30-day mean daily ranges times how near the close is to the day's high (side 'up'; side 'down' is the fall mirror)"}

checks:
FallCloseLocationComponent: every check passed
the bot's suite: = 1695 passed, 16 skipped, 75 deselected, 95636 warnings in 143.89s (0:02:23) ==
