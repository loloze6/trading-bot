# BreakoutInMeanRangesVolumeRatioComponent: n1217_fast4h_run | 137-01_deep-heavy-breakout-joint-continuation_4h | HeavyBreakoutDepthComponent

## attempt 1

answer: built
class: BreakoutInMeanRangesVolumeRatioComponent
settings: {"period": 6, "base_period": 30, "volume_period": 30}
reason: The first factor is `BreakoutInMeanRangesComponent` (`period` 6, `base_period` 30, `side` "above", `high_current` 0, `base_exclude_current` 1, `source` "high", `extreme` "high"), and the second is `VolumeRatioComponent` (`period` 30, `exclude_current` 1). No component and no config step multiplies the two, so one new class computes their product.

table: Directional components
row: | `BreakoutInMeanRangesVolumeRatioComponent` | `period` (6), `base_period` (30), `volume_period` (30) | max(0, close[t] − H) / B x volume[t] / V. H = max(high[t-`period`] .. high[t-1]), bar t excluded. B = mean(high[i] − low[i]) over i = t-`base_period` .. t-1, bar t excluded. V = mean(volume[t-`volume_period`] .. volume[t-1]), bar t excluded. The break factor is 0.0 when B = 0. At the defaults: max(0, close[t] − max(high[t-6..t-1])) / mean(high[i] − low[i], i = t-30..t-1) x volume[t] / mean(volume[t-30..t-1]) | 0 and up, unbounded above (both bases exclude bar t), never negative; no sign of its own. It is 0 when the close is at or below the prior `period`-bar high. It grows linearly with the depth of the clear in prior mean bar ranges, and with bar t's volume against its prior mean | graded | mean bar ranges x volume ratio | max(`period`, `base_period`, `volume_period`) + 1 (31) | high (bars t-max(`period`, `base_period`) .. t-1), low (bars t-`base_period` .. t-1), close[t], volume (bars t-`volume_period` .. t). A NaN in any value read gives NaN. A prior mean volume not above 0 gives NaN (never on real bars). B = 0 gives 0.0 (`base_period` zero-range bars in a row, never on real bars). These settings raise when the component is built: `period`, `base_period` or `volume_period` not an integer >= 1 | Stateless. Equals `BreakoutInMeanRangesComponent` (`period`, `base_period`, `side` "above", `high_current` 0, `base_exclude_current` 1, `source` "high", `extreme` "high") x `VolumeRatioComponent` (`period` = `volume_period`, `exclude_current` 1). No config step multiplies two components, hence the class. Bar t's own high, range and volume cannot raise their bases. A tie close = H is not a break. It is continuous in the prices and volumes, and exactly 0 on bars that do not clear the prior high. On 4h bars the defaults give the clear above the prior 24h high, in prior 5-day mean bar ranges, times the bar's volume over its prior 5-day mean. One-sided, a heavy-breakout (continuation) reading. No `scaling_factor`: scale it with transforms |

```python class
class BreakoutInMeanRangesVolumeRatioComponent(SubStrategyComponent):
    """
    Depth of a close above the prior high, in prior mean bar ranges, times the bar's volume ratio:

        H = max(high[t-period] .. high[t-1])                      (bar t excluded)
        B = mean(high[i] - low[i]), i = t-base_period .. t-1      (bar t excluded)
        V = mean(volume[t-volume_period] .. volume[t-1])          (bar t excluded)
        raw_value = max(0, close[t] - H) / B * volume[t] / V      (break factor 0.0 when B = 0)

    Defaults (period 6, base_period 30, volume_period 30): max(0, close[t] - max(high[t-6..t-1]))
    / mean(high[i] - low[i], i = t-30..t-1) * volume[t] / mean(volume[t-30..t-1]).

    Range and sign: 0 and up, unbounded above, never negative. The value is 0 when close[t] is at or
    below H (a tie is not a break). It grows linearly with the clear's depth in mean bar ranges and
    with the volume ratio. Graded, one-sided.
    Warm-up: max(period, base_period, volume_period) + 1 rows, bar t included.
    NaN: a NaN in any value read gives NaN. A prior mean volume not above 0 gives NaN (never on real
    bars). B = 0 gives 0.0 (never on real bars).
    Building the component raises for period, base_period or volume_period not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads close[t] and volume[t] of the last row, and the high, low and
    volume of rows t-max(period, base_period, volume_period) .. t-1 only. Every one of those is known
    at bar t's close.
    """

    def __init__(self, name="BreakoutInMeanRangesVolumeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = self._read_int("period", 6)
        self.base_period = self._read_int("base_period", 30)
        self.volume_period = self._read_int("volume_period", 30)
        self._raw_value = 0.0

    def _read_int(self, key, default):
        v = self.parameters.get(key, default)
        if isinstance(v, bool):
            raise ValueError(f"BreakoutInMeanRangesVolumeRatioComponent: {key} must be an integer >= 1, got {v!r}")
        try:
            iv = int(v)
        except (TypeError, ValueError):
            raise ValueError(f"BreakoutInMeanRangesVolumeRatioComponent: {key} must be an integer >= 1, got {v!r}")
        if iv != v or iv < 1:
            raise ValueError(f"BreakoutInMeanRangesVolumeRatioComponent: {key} must be an integer >= 1, got {v!r}")
        return iv

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        high = data['high'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        close = data['close'].astype(float).to_numpy()
        vol = data['volume'].astype(float).to_numpy()
        t = len(data) - 1
        p, b, vp = self.period, self.base_period, self.volume_period
        prior_high = high[t - p:t]
        base_h = high[t - b:t]
        base_l = low[t - b:t]
        vol_base = vol[t - vp:t]
        ct = close[t]
        vt = vol[t]
        vals = np.concatenate([prior_high, base_h, base_l, vol_base, np.array([ct, vt])])
        if np.isnan(vals).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        H = float(prior_high.max())
        B = float((base_h - base_l).mean())
        V = float(vol_base.mean())
        if not V > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        ratio = vt / V
        depth = max(0.0, ct - H) / B if B > 0 else 0.0
        self._raw_value = float(depth * ratio)
        self.confidence = 1.0
        self.debug_info = {'prior_high': H, 'mean_range': B, 'volume_ratio': ratio, 'depth': depth}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.base_period, self.volume_period) + 1
```

```python hand
def hand(df, params):
    p = int(params.get("period", 6))
    b = int(params.get("base_period", 30))
    vp = int(params.get("volume_period", 30))
    h = [float(x) for x in list(df["high"])]
    l = [float(x) for x in list(df["low"])]
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    # prior high over bars t-p .. t-1
    hs = [h[t - k] for k in range(1, p + 1)]
    # bar ranges over bars t-b .. t-1
    rs = []
    for k in range(1, b + 1):
        rs.append((h[t - k], l[t - k]))
    # volumes over bars t-vp .. t-1
    vs = [v[t - k] for k in range(1, vp + 1)]
    for x in hs + vs + [c[t], v[t]]:
        if x != x:
            return float("nan")
    for hi, lo in rs:
        if hi != hi or lo != lo:
            return float("nan")
    H = hs[0]
    for x in hs:
        if x > H:
            H = x
    total_r = 0.0
    for hi, lo in rs:
        total_r += hi - lo
    B = total_r / b
    total_v = 0.0
    for x in vs:
        total_v += x
    V = total_v / vp
    if not V > 0:
        return float("nan")
    gap = c[t] - H
    if gap < 0:
        gap = 0.0
    depth = gap / B if B > 0 else 0.0
    return depth * (v[t] / V)
```

classing: {"information": "price + volume", "reading": "break", "source_of_return": "by sign", "direction": 1, "signal_form": "breakout", "method": "several rules combined", "why": "the close's clear above the prior period-bar high in prior mean bar ranges, times the bar's volume over its prior mean"}

checks:
BreakoutInMeanRangesVolumeRatioComponent: every check passed
the bot's suite: = 1842 passed, 16 skipped, 76 deselected, 97237 warnings in 495.09s (0:08:15) ==
