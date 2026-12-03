# VwapBelowProximityComponent: night20261203_r04_run | 096-03_close-near-holders-cost_1d | VwapBelowProximityComponent

## attempt 1

answer: built
class: VwapBelowProximityComponent
settings: {"period": 200}
reason: No component of the catalogue computes a volume-weighted average price. MovingAverageDistanceComponent and DonchianBreakoutComponent "below_proximity" measure against an unweighted mean or a range middle, so a new class computes the proximity of a close below its `period`-bar VWAP.

table: Regime measures
row: | `VwapBelowProximityComponent` | `period` (200) | VWAP = sum(close[i] x volume[i]) / sum(volume[i]) over i = t-`period`+1 .. t, bar t included. D = (VWAP − close[t]) / VWAP x 100. The output is 1 / (1 + D) when close[t] < VWAP, and 0 when close[t] >= VWAP | 0 to below 1, never negative, no direction. It is 0 at or above the VWAP. Below it, it is above 0 and rises toward 1 as the close nears the VWAP from below. It jumps from near 1 to 0 where the close crosses the VWAP | graded | dimensionless (proximity, 0 to 1) | `period` (200) | close, volume (last `period` rows). A NaN close or volume among them gives NaN. A volume sum not above 0, or a VWAP not above 0, gives NaN (never on real bars). These settings raise when the component is built: `period` not an integer >= 2 | Stateless. The VWAP is built on closes (a close-weighted average, not a typical-price VWAP), and it includes bar t. Continuous in the closes and volumes while the close is below the VWAP. Not `MovingAverageDistanceComponent`, whose average is unweighted. On 1d bars the default gives the nearness of a close under its 200-day volume-weighted average close, a holders'-cost proxy. No `scaling_factor`: scale it with transforms |

```python class
class VwapBelowProximityComponent(SubStrategyComponent):
    """
    Proximity of a close below its volume-weighted average close, on every bar:

        VWAP = sum(close[i] x volume[i]) / sum(volume[i]),  i = t-period+1 .. t  (bar t included)
        D    = (VWAP - close[t]) / VWAP x 100
        raw_value = 1 / (1 + D)   when close[t] < VWAP
        raw_value = 0.0           when close[t] >= VWAP

    Range: 0 to below 1, never negative, no direction. It is 0 at or above the VWAP. Below it, the value rises
    toward 1 as the close nears the VWAP from below. It jumps from near 1 to 0 where the close crosses the VWAP.
    Warm-up: period rows (200 at the default), bar t included.

    NaN: a NaN close or NaN volume among the last period rows gives NaN. A volume sum not above 0, or a VWAP not
    above 0, gives NaN (never on real bars).
    Building the component raises for a period that is not an integer >= 2.

    WHY THIS CANNOT LEAK: it reads only the `close` and `volume` columns of the last period rows of data, the last
    one being bar t; no row after bar t is read.
    """

    def __init__(self, name="VwapBelowProximity", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 200)
        if isinstance(p, bool):
            raise ValueError(f"VwapBelowProximityComponent: period must be an integer >= 2, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"VwapBelowProximityComponent: period must be an integer >= 2, got {p!r}")
        if p_int != p or p_int < 2:
            raise ValueError(f"VwapBelowProximityComponent: period must be an integer >= 2, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float).iloc[-self.period:].to_numpy()
        vol = data['volume'].astype(float).iloc[-self.period:].to_numpy()
        if np.isnan(close).any() or np.isnan(vol).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        den = float(vol.sum())
        if not den > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        vwap = float((close * vol).sum()) / den
        if not vwap > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        c = float(close[-1])
        if c < vwap:
            d = (vwap - c) / vwap * 100.0
            self._raw_value = float(1.0 / (1.0 + d))
        else:
            self._raw_value = 0.0
        self.confidence = 1.0
        self.debug_info = {'vwap': vwap, 'close': c}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period
```

```python hand
def hand(df, params):
    n = int(params.get("period", 200))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    num = 0.0
    den = 0.0
    for k in range(n):
        ci = c[t - k]
        vi = v[t - k]
        if ci != ci or vi != vi:
            return float("nan")
        num = num + ci * vi
        den = den + vi
    if not den > 0:
        return float("nan")
    vwap = num / den
    if not vwap > 0:
        return float("nan")
    close_t = c[t]
    if close_t >= vwap:
        return 0.0
    dist = (vwap - close_t) / vwap * 100.0
    return 1.0 / (1.0 + dist)
```

classing: {"information": "price + volume", "reading": "level", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "one rule", "why": "the nearness, 0 to 1, of a close below its period-bar volume-weighted average close; 0 at or above it"}

checks:
VwapBelowProximityComponent: every check passed
the bot's suite: = 1696 passed, 16 skipped, 75 deselected, 95636 warnings in 133.58s (0:02:13) ==
