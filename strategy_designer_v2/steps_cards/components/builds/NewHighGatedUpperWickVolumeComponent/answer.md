# NewHighGatedUpperWickVolumeComponent: night20261203_r01_run | 096-03_rejection-times-volume-decline_1d | NewHighGatedUpperWickVolumeComponent

## attempt 1

answer: built
class: NewHighGatedUpperWickVolumeComponent
settings: {"period": 20, "base_period": 20, "volume_period": 20}
reason: Parts of this measure exist separately: `UpperWickComponent` ("mean_range", `exclude_current` 1) gives the shadow and `VolumeRatioComponent` (`exclude_current` 1) gives the volume. No component multiplies them, and none gates the product on a bar whose high exceeds the prior 20 highs. One new class computes the gated product.

table: Directional components
row: | `NewHighGatedUpperWickVolumeComponent` | `period` (20), `base_period` (20), `volume_period` (20) | G x (high[t] − max(open[t], close[t])) / mean(high[i] − low[i], i = t-`base_period` .. t-1) x volume[t] / mean(volume[t-`volume_period` .. t-1]); G = 1 when high[t] > max(high[t-`period` .. t-1]), else 0; the range factor is 0.0 when that mean is 0 | 0 and up, unbounded above, never negative on real bars; no direction. It is 0 on any bar whose high does not exceed the prior `period` highs, and 0 when that bar has no upper shadow. It grows linearly with the shadow in prior mean bar ranges and with the day's volume against its prior mean (both bases exclude bar t, so both ratios are unbounded) | graded | mean bar ranges x volume ratio | max(`period`, `base_period`, `volume_period`) + 1 (21) | open, close of bar t; high (bars t-max(`period`, `base_period`) .. t); low (bars t-`base_period` .. t-1); volume (bars t-`volume_period` .. t). A NaN in any value read gives NaN, whatever the gate. A mean prior volume not above 0 gives NaN (never on real bars). A mean prior range of 0 gives 0.0 (never on real bars). These settings raise when the component is built: `period` < 1, `base_period` < 1, `volume_period` < 1 | stateless. A new high needs a strictly higher high; a tie is not one. Bar t's own range and volume cannot raise their bases. It equals G x `UpperWickComponent` (`relative_to` "mean_range", `base_period`, `exclude_current` 1) x `VolumeRatioComponent` (`period` = `volume_period`, `exclude_current` 1). It is continuous in the prices and volumes on new-high bars, and it jumps between 0 and its reading where high[t] crosses the prior highest high. On 1d bars the defaults give the upper shadow of a new 20-day-high day in prior 20-day mean daily ranges, times its volume over the prior 20 days' mean. One-sided, a rejection-at-a-new-high (short-side) reading. No `scaling_factor`: scale it with transforms |

```python class
class NewHighGatedUpperWickVolumeComponent(SubStrategyComponent):
    """
    The upper shadow of a new-high bar, in prior mean bar ranges, times the bar's relative volume:

        G = 1 when high[t] > max(high[t-period .. t-1]), else 0       (strict: a tie is not a new high)
        W = high[t] - max(open[t], close[t])                           (the upper shadow)
        B = mean(high[i] - low[i]), i = t-base_period .. t-1           (bar t excluded)
        V = mean(volume[t-volume_period .. t-1])                       (bar t excluded)
        raw_value = G x W / B x volume[t] / V
        The range factor W / B is 0.0 when B = 0.

    Range & sign: 0 and up, unbounded above, never negative on real bars; no direction. It is 0 on every bar that
    does not make a new `period`-bar high, and 0 when that bar has no upper shadow. It grows linearly with the
    shadow in usual bar ranges and with the day's volume against its prior mean.
    Warm-up: max(period, base_period, volume_period) + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads open[t] and close[t], high over bars t-max(period, base_period) .. t, low over
    bars t-base_period .. t-1, and volume over bars t-volume_period .. t. All of these are rows up to and including
    bar t, the last row of data, and every value is known at bar t's close.

    NaN: a NaN in any value read gives NaN, whatever the gate. A prior mean volume not above 0 gives NaN (never on
    real bars). A prior mean range of 0 gives 0.0 (never on real bars).
    Building the component raises for a period, base_period or volume_period below 1.
    """

    def __init__(self, name="NewHighUpperWickVolume", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        self.base_period = int(self.parameters.get("base_period", 20))
        self.volume_period = int(self.parameters.get("volume_period", 20))
        if self.period < 1:
            raise ValueError(f"NewHighGatedUpperWickVolumeComponent: period must be >= 1, got {self.period}")
        if self.base_period < 1:
            raise ValueError(
                f"NewHighGatedUpperWickVolumeComponent: base_period must be >= 1, got {self.base_period}")
        if self.volume_period < 1:
            raise ValueError(
                f"NewHighGatedUpperWickVolumeComponent: volume_period must be >= 1, got {self.volume_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        high = data['high'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        vol = data['volume'].astype(float).to_numpy()
        o_t = float(data['open'].iloc[-1])
        c_t = float(data['close'].iloc[-1])
        n = len(high)
        t = n - 1
        p, bp, vp = self.period, self.base_period, self.volume_period

        prior_highs = high[t - p:t]
        base_hi = high[t - bp:t]
        base_lo = low[t - bp:t]
        vol_base = vol[t - vp:t]
        h_t = high[t]
        v_t = vol[t]

        vals = np.concatenate([prior_highs, base_hi, base_lo, vol_base, np.array([h_t, v_t, o_t, c_t])])
        if np.isnan(vals).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return

        vbar = float(np.mean(vol_base))
        if not vbar > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return

        gate = 1.0 if h_t > float(np.max(prior_highs)) else 0.0
        wick = h_t - max(o_t, c_t)
        b = float(np.mean(base_hi - base_lo))
        range_factor = wick / b if b > 0 else 0.0
        vol_ratio = v_t / vbar
        self._raw_value = float(gate * range_factor * vol_ratio)
        self.confidence = 1.0
        self.debug_info = {'gate': gate, 'wick': wick, 'mean_range': b, 'volume_ratio': vol_ratio}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.period, self.base_period, self.volume_period) + 1
```

```python hand
def hand(df, params):
    p = int(params.get("period", 20))
    bp = int(params.get("base_period", 20))
    vp = int(params.get("volume_period", 20))
    o = [float(x) for x in list(df["open"])]
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1

    read = [h[t], o[t], c[t], v[t]]
    for k in range(1, p + 1):
        read.append(h[t - k])
    for k in range(1, bp + 1):
        read.append(h[t - k])
        read.append(l[t - k])
    for k in range(1, vp + 1):
        read.append(v[t - k])
    for x in read:
        if x != x:
            return float("nan")

    # prior mean volume (bars t-vp .. t-1)
    vsum = 0.0
    for k in range(1, vp + 1):
        vsum += v[t - k]
    vmean = vsum / vp
    if not vmean > 0:
        return float("nan")

    # new high gate: strictly above every prior high of bars t-p .. t-1
    prior_max = h[t - 1]
    for k in range(1, p + 1):
        if h[t - k] > prior_max:
            prior_max = h[t - k]
    if not h[t] > prior_max:
        return 0.0

    shadow = h[t] - (o[t] if o[t] > c[t] else c[t])

    # prior mean bar range (bars t-bp .. t-1)
    rsum = 0.0
    for k in range(1, bp + 1):
        rsum += h[t - k] - l[t - k]
    rmean = rsum / bp
    if not rmean > 0:
        return 0.0

    return (shadow / rmean) * (v[t] / vmean)
```

classing: {"information": "price + volume", "reading": "failed_break", "source_of_return": "reversal", "direction": 0, "signal_form": "failed breakout", "method": "several rules combined", "why": "the upper shadow of a new 20-bar-high bar in prior mean bar ranges, times its volume over the prior mean volume"}

checks:
NewHighGatedUpperWickVolumeComponent: every check passed
the bot's suite: = 1695 passed, 16 skipped, 75 deselected, 95636 warnings in 122.64s (0:02:02) ==
