# UpDownMeanVolumeRatioComponent: v8_risingcalmlong_run | 133-03.e2.e2.e1_twenty-day-volume-lean_1d | UpDownVolumeLeanVsUsual

## attempt 1

answer: built
class: UpDownMeanVolumeRatioComponent
settings: {"period": 20, "form": "log_excess", "usual_period": 60}
reason: `UpDownMeanVolumeRatioComponent` with `form` "log" already gives ln(mean up-close volume / mean down-close volume) over 20 bars, but no config step subtracts that value's own mean over the 60 bars before t. `standardise` only divides, and `zscore` also divides by the std. So the class is written again with a new `form` value "log_excess" and a new `usual_period` setting; the defaults keep today's output unchanged.

table: Regime measures
row: | `UpDownMeanVolumeRatioComponent` | `period` (20), `form` ("ratio"), `usual_period` (60) | r(i) = mean(volume[k] : close[k] > close[k-1]) / mean(volume[k] : close[k] < close[k-1]), over k = i-`period`+1 .. i, bar i included. `form` "ratio": r(t). `form` "log": ln(r(t)). `form` "centred": r(t) − 1. `form` "log_excess": ln(r(t)) − mean(ln(r(t-`usual_period`)) .. ln(r(t-1))), the usual lean taken over the `usual_period` bars before t, bar t excluded. With `period` 20, "log_excess", `usual_period` 60: ln(r20(t)) − mean of ln(r20(i)), i = t-60 .. t-1 | "ratio": above 0, unbounded above, never negative; no direction; 1 when up bars and down bars trade the same mean volume, above 1 as up bars trade heavier per bar. "log": signed, unbounded, 0 at equality. "centred": −1 and up, signed, 0 at equality. "log_excess": signed, unbounded; 0 at the usual lean, growing as up-close volume outweighs down-close volume more than it usually does, negative as it outweighs it less | graded | "ratio": ratio of mean volumes (up over down). "log": natural log of that ratio. "centred": that ratio minus 1. "log_excess": natural log of that ratio minus its prior mean | `period` + 1 (21); `period` + `usual_period` + 1 with "log_excess" (81 at the wished settings) | close (last warmup rows), volume (last warmup − 1 rows). A NaN close or NaN volume among them gives NaN. A window with no up bar or no down bar gives NaN (never on real 1d bars at `period` 20), and with "log_excess" this applies to every window read. A mean volume not above 0 also gives NaN (never on real bars). These settings raise when the component is built: `period` < 2, `form` other than "ratio", "log", "centred" or "log_excess", `usual_period` not an integer >= 1 | stateless. `form` "ratio", "log" and "centred" are the original outputs, unchanged; `usual_period` is read only by "log_excess". A flat bar (equal close) is in neither mean. The value is continuous in the volumes. It steps when a bar's close crosses its prior close. "log_excess" sets the current lean against its own mean over the 60 bars before t. No config step centres a value on its past mean (`standardise` does not centre, and `zscore` also divides), hence the setting. On 1d bars the wished settings give the 20-day log up/down mean-volume ratio minus its mean over the prior 60 days. No `scaling_factor`: scale it with transforms |

```python class
class UpDownMeanVolumeRatioComponent(SubStrategyComponent):
    """
    Mean volume of up-close bars against mean volume of down-close bars:

        r(i) = mean(volume[k] : close[k] > close[k-1]) / mean(volume[k] : close[k] < close[k-1]),
               k = i - period + 1 .. i (bar i included)
        form = "ratio" (default): raw_value = r(t)
        form = "log":             raw_value = ln(r(t))
        form = "centred":         raw_value = r(t) - 1
        form = "log_excess":      raw_value = ln(r(t)) - mean(ln(r(t - usual_period)) .. ln(r(t - 1)))

    "ratio", "log" and "centred" are the original outputs, unchanged. "log_excess" is the lean of volume toward up
    closes against its usual lean over the usual_period bars before t (bar t excluded).
    Range: "ratio" above 0, unbounded; "log" signed, 0 at equality; "centred" -1 and up; "log_excess" signed,
    unbounded, 0 at the usual lean and positive as up-close volume outweighs down-close volume more than usual.
    A flat bar (equal close) is in neither mean.
    Warm-up: period + 1 rows; period + usual_period + 1 rows with "log_excess".
    NaN: a NaN close or NaN volume among the rows read gives NaN. So does a window with no up bar or no down bar
    (never on real 1d bars at period 20), and so does a mean volume not above 0 (never on real bars).
    Raises for period < 2, an unknown form, or a usual_period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the close and volume columns of the last get_required_periods() rows of
    data, ending at bar t (the last row); every r(i) uses bars up to i <= t.
    """

    def __init__(self, name="UpDownMeanVolumeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 2:
            raise ValueError(f"UpDownMeanVolumeRatioComponent: period must be >= 2, got {self.period}")
        self.form = self.parameters.get("form", "ratio")
        if self.form not in ("ratio", "log", "centred", "log_excess"):
            raise ValueError(
                f"UpDownMeanVolumeRatioComponent: form must be 'ratio', 'log', 'centred' or 'log_excess', "
                f"got {self.form!r}")
        up_ = self.parameters.get("usual_period", 60)
        if isinstance(up_, bool):
            raise ValueError(f"UpDownMeanVolumeRatioComponent: usual_period must be an integer >= 1, got {up_!r}")
        try:
            up_int = int(up_)
        except (TypeError, ValueError):
            raise ValueError(f"UpDownMeanVolumeRatioComponent: usual_period must be an integer >= 1, got {up_!r}")
        if up_int != up_ or up_int < 1:
            raise ValueError(f"UpDownMeanVolumeRatioComponent: usual_period must be an integer >= 1, got {up_!r}")
        self.usual_period = up_int
        self._raw_value = 0.0

    def _ratio(self, c, v, end):
        p = self.period
        cw = c[end - p:end + 1]
        vw = v[end - p + 1:end + 1]
        if np.isnan(cw).any() or np.isnan(vw).any():
            return float("nan")
        up = cw[1:] > cw[:-1]
        dn = cw[1:] < cw[:-1]
        if not up.any() or not dn.any():
            return float("nan")
        mu = float(vw[up].mean())
        md = float(vw[dn].mean())
        if not mu > 0 or not md > 0:
            return float("nan")
        return mu / md

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].to_numpy(dtype=float)
        v = data['volume'].to_numpy(dtype=float)
        t = len(c) - 1
        r = self._ratio(c, v, t)
        if self.form == "ratio":
            out = r
        elif self.form == "centred":
            out = r - 1.0
        elif self.form == "log":
            out = float(np.log(r)) if r == r else float("nan")
        else:
            xs = []
            for k in range(1, self.usual_period + 1):
                xs.append(self._ratio(c, v, t - k))
            if r != r or any(x != x for x in xs):
                out = float("nan")
            else:
                usual = float(np.mean(np.log(np.array(xs))))
                out = float(np.log(r)) - usual
                self.debug_info['usual_log_ratio'] = usual
        self._raw_value = float(out)
        self.confidence = 1.0
        self.debug_info['ratio'] = r

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.form == "log_excess":
            return self.period + self.usual_period + 1
        return self.period + 1
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 20))
    form = params.get("form", "ratio")
    u = int(params.get("usual_period", 60))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1

    def ratio(i):
        upv = []
        dnv = []
        if c[i - p] != c[i - p]:
            return float("nan")
        for k in range(i - p + 1, i + 1):
            if c[k] != c[k] or v[k] != v[k]:
                return float("nan")
            if c[k] > c[k - 1]:
                upv.append(v[k])
            elif c[k] < c[k - 1]:
                dnv.append(v[k])
        if len(upv) == 0 or len(dnv) == 0:
            return float("nan")
        mu = sum(upv) / len(upv)
        md = sum(dnv) / len(dnv)
        if not mu > 0 or not md > 0:
            return float("nan")
        return mu / md

    r = ratio(t)
    if form == "ratio":
        return r
    if form == "centred":
        return r - 1.0
    if r != r:
        return float("nan")
    if form == "log":
        return math.log(r)
    total = 0.0
    for k in range(1, u + 1):
        x = ratio(t - k)
        if x != x:
            return float("nan")
        total = total + math.log(x)
    return math.log(r) - total / u
```

classing: {"information": "price + volume", "reading": "flow", "source_of_return": "flow and liquidity", "direction": 1, "signal_form": "", "method": "one rule", "why": "log of up-close over down-close mean volume over 20 bars, minus its mean over the 60 bars before t"}

checks:
the standard checks:
Traceback (most recent call last):
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 275, in <module>
    main()
    ~~~~^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 265, in main
    fails += check_new_setting(old, cls, spec.SETTINGS[-1], old_params(old_text, spec.CLASS))
             ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 210, in check_new_setting
    a, b = values_on(old_cls, base, d), values_on(new_cls, params, d)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/home/user/trading-bot/trading-bot/tests/component_harness.py", line 166, in values_on
    c = cls(parameters=dict(params))
  File "old_strategy_components.py", line 10940, in __init__
ValueError: UpDownMeanVolumeRatioComponent: form must be 'ratio', 'log' or 'centred', got 'log_excess'

## attempt 2

answer: built
class: UpDownMeanVolumeRatioComponent
settings: {"period": 20, "form": "log", "usual_period": 60}
reason: `UpDownMeanVolumeRatioComponent` with `form` "log" computes the lean, ln(mean up-close volume / mean down-close volume) over 20 bars, but nothing subtracts its mean over the 60 bars before t. Measuring against its own usual level is a new purpose, not a new form, so it is a new setting `usual_period` (0, off, by default), which keeps today's output.

table: Regime measures
row: | `UpDownMeanVolumeRatioComponent` | `period` (20), `form` ("ratio"), `usual_period` (0) | f(i) is computed over the bars j = i-`period`+1 .. i. r(i) = mean(volume[j] : close[j] > close[j-1]) / mean(volume[j] : close[j] < close[j-1]). `form` "ratio": f = r. "log": f = ln(r). "centred": f = r − 1. `usual_period` 0: f(t). `usual_period` u > 0: f(t) − mean(f(t-u) .. f(t-1)), with bar t excluded from the usual level. With `period` 20, "log", `usual_period` 60: ln(r(t)) − mean(ln(r(i)), i = t-60 .. t-1) | `usual_period` 0: "ratio" is above 0 and unbounded above, with no direction, and 1 at equal mean volumes. "log" is signed, unbounded, and 0 at equality. "centred" is −1 and up, signed. `usual_period` > 0: unbounded and signed. It is 0 when the lean equals its mean over the prior u bars, grows as up bars trade heavier than they usually do, and is negative as they trade lighter | graded | "ratio": ratio of mean volumes (up over down). "log": natural log of that ratio. "centred": that ratio minus 1. With `usual_period`: the same units minus their prior mean | `period` + 1 + `usual_period` (21; 81 at the wished settings) | Reads close (last `period` + 1 + `usual_period` rows) and volume (last `period` + `usual_period` rows). A NaN close or volume among them gives NaN. So does a window with no up bar or no down bar, which never happens on real 1d bars at `period` 20. A mean volume not above 0 also gives NaN (never on real bars). These settings raise when the component is built: `period` < 2, `form` other than "ratio", "log" or "centred", `usual_period` not an integer >= 0 | Stateless. `usual_period` 0 (default) is the original output, unchanged. With `usual_period` > 0 it is the form's value minus its own mean over the u bars before t. No config step subtracts a component's own past mean (`standardise` does not centre), hence the setting. A flat bar is in neither mean. The value is continuous in the volumes and steps where a close crosses its prior close. On 1d bars the wished settings give the 20-day up/down volume lean in log against its mean over the prior 60 days. No `scaling_factor`: scale it with transforms |

```python class
class UpDownMeanVolumeRatioComponent(SubStrategyComponent):
    """
    Mean volume of up closes against mean volume of down closes, optionally against its own usual level.

        f(i) is computed over the bars j = i - period + 1 .. i:
            r(i) = mean(volume[j] : close[j] > close[j-1]) / mean(volume[j] : close[j] < close[j-1])
            form "ratio" (default): f = r;  "log": f = ln(r);  "centred": f = r - 1
        usual_period = 0 (default): raw_value = f(t)                  (the original output, unchanged)
        usual_period = u > 0:       raw_value = f(t) - mean(f(t-u) .. f(t-1))   (bar t excluded from the usual level)

    With period 20, form "log" and usual_period 60 the value is the 20-bar log lean minus its mean over the
    60 bars before t.
    Range: with usual_period 0, "ratio" is above 0 and unbounded, "log" is signed, and "centred" is -1 and up.
    With usual_period > 0 the value is unbounded and signed: 0 at the usual lean, positive as up bars trade
    heavier than usual. Graded.
    Warm-up: period + 1 + usual_period rows, bar t included.
    NaN: a NaN close or volume among the rows read, a window with no up bar or no down bar, or a mean volume
    not above 0 gives NaN. A flat bar (equal close) is in neither mean.

    WHY THIS CANNOT LEAK: it reads only the close and volume of the last period + 1 + usual_period rows of data,
    the last being bar t; every f(i) uses bars up to i <= t.
    """

    def __init__(self, name="UpDownMeanVolumeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 2:
            raise ValueError(f"UpDownMeanVolumeRatioComponent: period must be >= 2, got {self.period}")
        self.form = self.parameters.get("form", "ratio")
        if self.form not in ("ratio", "log", "centred"):
            raise ValueError(
                f"UpDownMeanVolumeRatioComponent: form must be 'ratio', 'log' or 'centred', got {self.form!r}")
        u = self.parameters.get("usual_period", 0)
        if isinstance(u, bool):
            u = int(u)
        try:
            u_int = int(u)
        except (TypeError, ValueError):
            raise ValueError(f"UpDownMeanVolumeRatioComponent: usual_period must be an integer >= 0, got {u!r}")
        if u_int != u or u_int < 0:
            raise ValueError(f"UpDownMeanVolumeRatioComponent: usual_period must be an integer >= 0, got {u!r}")
        self.usual_period = u_int
        self._raw_value = 0.0

    def _value_at(self, close, vol, e):
        ups = []
        downs = []
        for i in range(e - self.period + 1, e + 1):
            c0 = close[i - 1]
            c1 = close[i]
            v = vol[i]
            if np.isnan(c0) or np.isnan(c1) or np.isnan(v):
                return float("nan")
            if c1 > c0:
                ups.append(v)
            elif c1 < c0:
                downs.append(v)
        if not ups or not downs:
            return float("nan")
        mu = float(np.mean(ups))
        md = float(np.mean(downs))
        if not mu > 0 or not md > 0:
            return float("nan")
        r = mu / md
        if self.form == "log":
            return float(np.log(r))
        if self.form == "centred":
            return r - 1.0
        return r

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float).to_numpy()
        vol = data["volume"].astype(float).to_numpy()
        t = len(close) - 1
        cur = self._value_at(close, vol, t)
        if self.usual_period == 0:
            value = cur
            usual = None
        else:
            prior = [self._value_at(close, vol, e) for e in range(t - self.usual_period, t)]
            if np.isnan(cur) or any(np.isnan(x) for x in prior):
                value = float("nan")
                usual = float("nan")
            else:
                usual = float(np.mean(prior))
                value = cur - usual
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"current": cur, "usual": usual, "form": self.form, "usual_period": self.usual_period}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1 + self.usual_period
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 20))
    form = params.get("form", "ratio")
    u = int(params.get("usual_period", 0))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1

    def lean(e):
        up_sum, up_n, dn_sum, dn_n = 0.0, 0, 0.0, 0
        for j in range(e - p + 1, e + 1):
            a, b, w = c[j - 1], c[j], v[j]
            if a != a or b != b or w != w:
                return float("nan")
            if b > a:
                up_sum += w
                up_n += 1
            elif b < a:
                dn_sum += w
                dn_n += 1
        if up_n == 0 or dn_n == 0:
            return float("nan")
        mu = up_sum / up_n
        md = dn_sum / dn_n
        if not mu > 0 or not md > 0:
            return float("nan")
        r = mu / md
        if form == "log":
            return math.log(r)
        if form == "centred":
            return r - 1.0
        return r

    cur = lean(t)
    if u == 0:
        return cur
    vals = [lean(e) for e in range(t - u, t)]
    if cur != cur:
        return float("nan")
    total = 0.0
    for x in vals:
        if x != x:
            return float("nan")
        total += x
    return cur - total / u
```

classing: {"information": "price + volume", "reading": "flow", "source_of_return": "flow and liquidity", "direction": +1, "signal_form": "", "method": "one rule", "why": "the log ratio of up-close to down-close mean volume over 20 bars, minus its mean over the 60 bars before t"}

refused: the classing line must be a JSON object

## attempt 3

answer: built
class: UpDownMeanVolumeRatioComponent
settings: {"period": 20, "form": "log", "base": "usual", "base_period": 60}
reason: `UpDownMeanVolumeRatioComponent` with `form` "log" already computes ln(mean up-close volume / mean down-close volume) over the last 20 bars. Nothing subtracts that reading's own mean over the 60 bars before bar t: no config step does it, since `standardise` does not centre. The whole class is rewritten with a `base` setting ("none" by default, which keeps today's output) and its `base_period`.

table: Regime measures
row: | `UpDownMeanVolumeRatioComponent` | `period` (20), `form` ("ratio"), `base` ("none"), `base_period` (60) | x(i) = the form's reading on the window ending at bar i. r(i) = mean(volume[k] : close[k] > close[k-1]) / mean(volume[k] : close[k] < close[k-1]) over k = i-`period`+1 .. i. `form` "ratio": x = r. `form` "log": x = ln(r). `form` "centred": x = r − 1. `base` "none": x(t). `base` "usual": x(t) − mean(x(t-`base_period`) .. x(t-1)), bar t excluded from the mean. With `period` 20, "log", "usual", `base_period` 60: ln r(t) − mean(ln r(i), i = t-60 .. t-1) | `base` "none": "ratio" is above 0 and unbounded above, never negative, no direction, 1 when up bars and down bars trade the same mean volume. "log" is signed, unbounded, 0 at equality. "centred" is −1 and up, signed, 0 at equality. `base` "usual": signed and unbounded; 0 when the reading equals its mean over the prior `base_period` bars, positive and growing as up-close volume outweighs down-close volume more than usual, negative as it does so less | graded | "ratio": ratio of mean volumes (up over down). "log": natural log of that ratio. "centred": that ratio minus 1. With `base` "usual": the same units minus their prior mean | `period` + 1 (21) with "none"; `period` + `base_period` + 1 with "usual" (81 at the wished settings) | close (last warmup rows), volume (last warmup − 1 rows). A NaN close or NaN volume among the rows read gives NaN. A window with no up bar or no down bar gives NaN (never on real 1d bars at `period` 20), and so does a mean volume not above 0 (never on real bars). With "usual", any such window among the `base_period` + 1 windows read gives NaN. These settings raise when the component is built: `period` < 2, `form` other than "ratio", "log" or "centred", `base` other than "none" or "usual", `base_period` not an integer >= 1 | stateless. `base` "none" (default) is the original output, unchanged. "usual" sets the reading against its own mean over the `base_period` windows ending at bars t-`base_period` .. t-1, so bar t's reading cannot raise its own base. No config step subtracts a reading's past mean (`standardise` does not centre), hence the setting. A flat bar (equal close) is in neither mean. The value is continuous in the volumes. It steps when a bar's close crosses its prior close. On 1d bars the wished settings give the 20-day log up/down mean-volume lean against its mean over the 60 days before today. No `scaling_factor`: scale it with transforms |

```python class
class UpDownMeanVolumeRatioComponent(SubStrategyComponent):
    """
    Mean volume of up closes against mean volume of down closes, optionally against its own usual level.

        r(i) = mean(volume[k] : close[k] > close[k-1]) / mean(volume[k] : close[k] < close[k-1]),
               k = i-period+1 .. i (bar i included)
        form = "ratio" (default): x(i) = r(i)
        form = "log":             x(i) = ln(r(i))
        form = "centred":         x(i) = r(i) - 1
        base = "none" (default):  raw_value = x(t)                       (the original output, unchanged)
        base = "usual":           raw_value = x(t) - mean(x(t-base_period) .. x(t-1))   (bar t excluded from the mean)

    With period 20, form "log", base "usual", base_period 60:
        ln r(t) - mean(ln r(i), i = t-60 .. t-1).

    Range & sign: base "none": "ratio" > 0, unbounded, 1 at equality; "log" signed, 0 at equality;
    "centred" >= -1, 0 at equality. base "usual": signed and unbounded, 0 at the usual lean, positive
    as up-close volume outweighs down-close volume more than usual. Graded.
    A flat bar (equal close) is in neither mean.
    Warm-up: period + 1 rows ("none"); period + base_period + 1 rows ("usual").

    NaN: a NaN close or volume among the rows read gives NaN; a window with no up bar or no down bar
    gives NaN; a mean volume not above 0 gives NaN (never on real bars). With "usual", any such window
    among the base_period + 1 windows read gives NaN.

    WHY THIS CANNOT LEAK: it reads only the `close` and `volume` columns of the rows up to and including
    bar t (the last row of data), at most the last period + base_period + 1 rows; every window ends at or
    before bar t.
    """

    def __init__(self, name="UpDownMeanVolumeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 2:
            raise ValueError(f"UpDownMeanVolumeRatioComponent: period must be >= 2, got {self.period}")
        self.form = self.parameters.get("form", "ratio")
        if self.form not in ("ratio", "log", "centred"):
            raise ValueError(f"UpDownMeanVolumeRatioComponent: form must be 'ratio', 'log' or 'centred', got {self.form!r}")
        self.base = self.parameters.get("base", "none")
        if self.base not in ("none", "usual"):
            raise ValueError(f"UpDownMeanVolumeRatioComponent: base must be 'none' or 'usual', got {self.base!r}")
        bp = self.parameters.get("base_period", 60)
        if isinstance(bp, bool):
            raise ValueError(f"UpDownMeanVolumeRatioComponent: base_period must be an integer >= 1, got {bp!r}")
        try:
            bp_int = int(bp)
        except (TypeError, ValueError):
            raise ValueError(f"UpDownMeanVolumeRatioComponent: base_period must be an integer >= 1, got {bp!r}")
        if bp_int != bp or bp_int < 1:
            raise ValueError(f"UpDownMeanVolumeRatioComponent: base_period must be an integer >= 1, got {bp!r}")
        self.base_period = bp_int
        self._raw_value = 0.0

    def _reading(self, c, v, e):
        up, dn = [], []
        for k in range(e - self.period + 1, e + 1):
            ck, cp, vk = c[k], c[k - 1], v[k]
            if np.isnan(ck) or np.isnan(cp) or np.isnan(vk):
                return float("nan")
            if ck > cp:
                up.append(vk)
            elif ck < cp:
                dn.append(vk)
        if not up or not dn:
            return float("nan")
        mu = float(np.mean(up))
        md = float(np.mean(dn))
        if not mu > 0 or not md > 0:
            return float("nan")
        r = mu / md
        if self.form == "log":
            return float(np.log(r))
        if self.form == "centred":
            return float(r - 1.0)
        return float(r)

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data["close"].astype(float).to_numpy()
        v = data["volume"].astype(float).to_numpy()
        t = len(c) - 1
        x = self._reading(c, v, t)
        usual = float("nan")
        if self.base == "usual":
            past = [self._reading(c, v, t - k) for k in range(1, self.base_period + 1)]
            if np.isnan(x) or any(np.isnan(p) for p in past):
                value = float("nan")
            else:
                usual = float(np.mean(past))
                value = float(x - usual)
        else:
            value = x
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"reading": x, "usual": usual, "form": self.form, "base": self.base}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        if self.base == "usual":
            return self.period + self.base_period + 1
        return self.period + 1
```

```python hand
def hand(df, params):
    import math
    p = int(params.get("period", 20))
    form = params.get("form", "ratio")
    base = params.get("base", "none")
    bp = int(params.get("base_period", 60))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1

    def lean(i):
        up_sum, up_n, dn_sum, dn_n = 0.0, 0, 0.0, 0
        k = i - p + 1
        while k <= i:
            if c[k] != c[k] or c[k - 1] != c[k - 1] or v[k] != v[k]:
                return float("nan")
            if c[k] > c[k - 1]:
                up_sum += v[k]
                up_n += 1
            elif c[k] < c[k - 1]:
                dn_sum += v[k]
                dn_n += 1
            k += 1
        if up_n == 0 or dn_n == 0:
            return float("nan")
        mu = up_sum / up_n
        md = dn_sum / dn_n
        if not (mu > 0 and md > 0):
            return float("nan")
        r = mu / md
        if form == "log":
            return math.log(r)
        if form == "centred":
            return r - 1.0
        return r

    now = lean(t)
    if base == "none":
        return now
    total = 0.0
    for j in range(1, bp + 1):
        x = lean(t - j)
        if x != x:
            return float("nan")
        total += x
    if now != now:
        return float("nan")
    return now - total / bp
```

classing: {"information": "price + volume", "reading": "flow", "source_of_return": "flow and liquidity", "direction": 1, "signal_form": "", "method": "one rule", "why": "the 20-bar log ratio of up-close to down-close mean volume, minus its mean over the 60 prior bars: buying volume's lean against its usual lean"}

checks:
UpDownMeanVolumeRatioComponent: every check passed
the bot's suite: = 1841 passed, 16 skipped, 76 deselected, 97237 warnings in 559.22s (0:09:19) ==
