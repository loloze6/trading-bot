# ThinVolumeUpDayCountComponent: v8_risingcalmshort_run | 129-02_calm-uptrend-repeated-thin-up-days_1d | ThinVolumeUpDayCount

## attempt 1

answer: built
class: ThinVolumeUpDayCountComponent
settings: {"window": 5, "base_period": 30}
reason: No component counts the bars of a window that closed up and also traded below their own prior mean volume. `UpDayVolumeShareComponent` is a volume share, `UpBarShareOfRiseComponent` counts up bars without reading volume, and `VolumeBelowAverageStreakComponent` is a consecutive run of quiet bars that ignores direction. So one new class computes this measure.

table: Regime measures
row: | `ThinVolumeUpDayCountComponent` | `window` (5), `base_period` (30) | the number of bars i in t-`window`+1 .. t (bar t included) with close[i] > close[i-1] and volume[i] < mean(volume[i-`base_period`] .. volume[i-1]) (bar i excluded from its own base) | 0 to `window` (0 to 5), integers, never negative; grows by one for each further up bar of the window that traded under its prior mean volume; grows with a rise | regime measure | bars | `window` + `base_period` (35) | close (bars t-`window` .. t), volume (bars t-`window`-`base_period`+1 .. t). A NaN close or NaN volume among the values read gives NaN, whatever the gates. These settings raise when the component is built: `window` not an integer >= 1, `base_period` not an integer >= 1 | stateless. A flat bar (equal close) is not an up bar. A tie (volume equal to its prior mean) is not thin. The value counts the qualifying bars of the window, not a consecutive run. It steps by whole bars as bars enter or leave the window, and where a bar's close crosses its prior close or its volume crosses its base mean. Each base excludes its own bar, so a bar's volume cannot raise its own base. On 1d bars the defaults give how many of the last 5 days closed up on volume below the prior 30 days' mean. No `scaling_factor`: scale it with transforms |

```python class
class ThinVolumeUpDayCountComponent(SubStrategyComponent):
    """
    The number of up bars traded on thin volume in the last `window` bars:

        count = #{ i in t-window+1 .. t :
                   close[i] > close[i-1]  and  volume[i] < mean(volume[i-base_period] .. volume[i-1]) }

    Bar t is included in the window. Each bar's volume base is the base_period bars before it, so that bar is
    excluded from its own base.
    Range and sign: 0 to `window`, integers, never negative. It grows by one for each further up bar of the window
    that traded under its prior mean volume, so it grows with a rise. A flat bar is not an up bar. A volume equal
    to its base mean is not thin.
    Warm-up: window + base_period rows, bar t included (35 at the defaults).
    NaN: a NaN close among bars t-window .. t, or a NaN volume among bars t-window-base_period+1 .. t, gives NaN,
    whatever the gates.
    Building the component raises for a window or base_period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of rows t-window .. t and the `volume` column of rows
    t-window-base_period+1 .. t, all at or before bar t (the last row of data).
    """

    def __init__(self, name="ThinVolumeUpDayCount", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_param(key, default):
            val = self.parameters.get(key, default)
            if isinstance(val, bool):
                raise ValueError(f"ThinVolumeUpDayCountComponent: {key} must be an integer >= 1, got {val!r}")
            try:
                iv = int(val)
            except (TypeError, ValueError):
                raise ValueError(f"ThinVolumeUpDayCountComponent: {key} must be an integer >= 1, got {val!r}")
            if iv != val or iv < 1:
                raise ValueError(f"ThinVolumeUpDayCountComponent: {key} must be an integer >= 1, got {val!r}")
            return iv

        self.window = _int_param("window", 5)
        self.base_period = _int_param("base_period", 30)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float).to_numpy()
        vol = data['volume'].astype(float).to_numpy()
        n = len(close)
        t = n - 1
        w = self.window
        p = self.base_period
        closes_read = close[t - w: t + 1]
        vols_read = vol[t - w - p + 1: t + 1]
        if np.isnan(closes_read).any() or np.isnan(vols_read).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {'window': w, 'base_period': p, 'nan': True}
            return
        count = 0
        for i in range(t - w + 1, t + 1):
            base_mean = float(np.mean(vol[i - p: i]))
            if close[i] > close[i - 1] and vol[i] < base_mean:
                count += 1
        self._raw_value = float(count)
        self.confidence = 1.0
        self.debug_info = {'window': w, 'base_period': p, 'count': count}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self.base_period
```

```python hand
def hand(df, params):
    w = int(params.get("window", 5))
    p = int(params.get("base_period", 30))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1
    # values read: closes t-w .. t, volumes t-w-p+1 .. t
    for k in range(t - w, t + 1):
        if c[k] != c[k]:
            return float("nan")
    for k in range(t - w - p + 1, t + 1):
        if v[k] != v[k]:
            return float("nan")
    count = 0
    for i in range(t - w + 1, t + 1):
        total = 0.0
        for j in range(i - p, i):
            total = total + v[j]
        mean = total / p
        up = c[i] > c[i - 1]
        thin = v[i] < mean
        if up and thin:
            count = count + 1
    return float(count)
```

classing: {"information": "price + volume", "reading": "move", "source_of_return": "by sign", "direction": 1, "signal_form": "", "method": "several rules combined", "why": "counts the up-close bars of the last window bars whose volume was below the mean of the prior base_period bars"}

checks:
ThinVolumeUpDayCountComponent: every check passed
the bot's suite: = 1842 passed, 16 skipped, 76 deselected, 97237 warnings in 428.25s (0:07:08) ==
