# VolumeWeightedMinusMeanReturnComponent: v8_risingcalmlong_run | 133-03.e2.e1.e2_volume-weighted-up-day-lean_1d | VolumeWeightedMinusMeanReturnComponent

## attempt 1

answer: built
class: VolumeWeightedMinusMeanReturnComponent
settings: {"period": 10}
reason: No catalogue component weights one-bar returns by their own bar's volume. The closest ones are `UpDayVolumeShareComponent`, `UpDownMeanVolumeRatioComponent` and `VolumeWeightedScaledReturnComponent`: the first two split volume by the sign of the close only, and the third weights bar t's return alone. So this measure, the volume-weighted mean return minus the plain mean return over the window, needs a new class.

table: Directional components
row: | `VolumeWeightedMinusMeanReturnComponent` | `period` (10) | sum(r_i x volume[i]) / sum(volume[i]) − mean(r_i), with r_i = close[i] / close[i-1] − 1 and i = t-`period`+1 .. t (bar t included). It equals sum((volume[i] − mean volume) x r_i) / sum(volume[i]) | unbounded in principle, signed; on real bars its size is below max(r_i) − min(r_i). It is 0 when volume is equal on every bar of the window (and when every return is equal). It is positive and grows as the heavier-volume bars are the larger up moves, and negative as they are the larger down moves | graded | simple return (fraction, not percent) | `period` + 1 (11) | close (last `period` + 1 rows), volume (last `period` rows). A NaN close or NaN volume among them gives NaN. A close not above 0 there gives NaN, and so does a volume sum not above 0 (neither is seen on real bars). These settings raise when the component is built: `period` not an integer >= 2 | stateless. Continuous in the closes and volumes. It is the covariance-like lean of volume toward the window's up moves: the volume-weighted mean return minus the equal-weighted one. No config step multiplies returns by volumes bar by bar, hence the class. Ignores open, high and low. `negate` gives the fade reading. On 1d bars the default gives the 10-day volume-weighted mean daily return minus the plain mean daily return. No `scaling_factor`: scale it with transforms |

```python class
class VolumeWeightedMinusMeanReturnComponent(SubStrategyComponent):
    """
    Volume-weighted mean one-bar return minus the plain mean one-bar return, on every bar:

        r_i = close[i] / close[i-1] - 1,  i = t - period + 1 .. t   (bar t's return included)
        raw_value = sum(r_i x volume[i]) / sum(volume[i]) - mean(r_i)
                  = sum((volume[i] - mean volume) x r_i) / sum(volume[i])

    Range & sign: signed. On real bars its size is below max(r_i) - min(r_i), because both means lie between the
    window's smallest and largest return. It is 0 when every bar of the window trades the same volume. It is positive
    and grows as the heaviest-volume bars are the larger up moves, and negative as they are the larger down moves.
    Graded and continuous in the closes and volumes. Units: simple return (fraction).
    Warm-up: period + 1 rows (period returns need period + 1 closes), bar t included.
    NaN: a NaN close in the last period + 1 rows or a NaN volume in the last period rows gives NaN. A close not
    above 0 there gives NaN, and so does a volume sum not above 0 (never on real bars).
    Building the component raises for a period that is not an integer >= 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows and the `volume` column of
    the last period rows of data, whose last row is bar t; every value read is known at bar t's close.
    """

    def __init__(self, name="VolumeWeightedMinusMeanReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 10)
        if isinstance(p, bool):
            raise ValueError(f"VolumeWeightedMinusMeanReturnComponent: period must be an integer >= 2, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"VolumeWeightedMinusMeanReturnComponent: period must be an integer >= 2, got {p!r}")
        if p_int != p or p_int < 2:
            raise ValueError(f"VolumeWeightedMinusMeanReturnComponent: period must be an integer >= 2, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        p = self.period
        close = data['close'].astype(float).to_numpy()[-(p + 1):]
        vol = data['volume'].astype(float).to_numpy()[-p:]
        if np.isnan(close).any() or np.isnan(vol).any() or not (close > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = close[1:] / close[:-1] - 1.0
        vsum = float(vol.sum())
        if not vsum > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        vw = float((r * vol).sum() / vsum)
        mr = float(r.mean())
        self._raw_value = float(vw - mr)
        self.confidence = 1.0
        self.debug_info = {'volume_weighted_mean_return': vw, 'mean_return': mr, 'volume_sum': vsum}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1
```

```python hand
def hand(df, params):
    n = int(params.get("period", 10))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    rets = []
    vols = []
    for i in range(t - n + 1, t + 1):
        a = c[i - 1]
        b = c[i]
        w = v[i]
        if a != a or b != b or w != w:
            return float("nan")
        if not a > 0 or not b > 0:
            return float("nan")
        rets.append(b / a - 1.0)
        vols.append(w)
    total_v = 0.0
    weighted = 0.0
    plain = 0.0
    for k in range(n):
        total_v = total_v + vols[k]
        weighted = weighted + rets[k] * vols[k]
        plain = plain + rets[k]
    if not total_v > 0:
        return float("nan")
    return weighted / total_v - plain / n
```

classing: {"information": "price + volume", "reading": "flow", "source_of_return": "flow and liquidity", "direction": 1, "signal_form": "", "method": "one rule", "why": "volume-weighted mean one-bar return minus the plain mean over the window: how far volume leans toward the larger up moves"}

checks:
VolumeWeightedMinusMeanReturnComponent: every check passed
the bot's suite: = 1842 passed, 16 skipped, 76 deselected, 97237 warnings in 580.91s (0:09:40) ==
