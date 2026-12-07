# ClimaxVolumeNormalisationSpeedComponent: loop20261206_r04_run | 107-02_climax-volume-quick-normalisation_1d | ClimaxNormalisationSpeedGraded

## attempt 1

answer: built
class: ClimaxVolumeNormalisationSpeedComponent
settings: {"window": 4, "base_period": 20, "multiple": 2.0, "form": "log_slope", "hold": 1}
reason: `ClimaxVolumeNormalisationSpeedComponent` already measures how fast volume returns to its usual level after the climax bar chosen as in `ClimaxVolumeFadeComponent`. It lacks two things the wish needs. The first is a graded statistic of that speed: the fall of the log volume ratio per bar from j to the return bar, instead of the stepped 1 / (1 + d). The second is the gate that closes since j stay at or above low[j]. Both change the output on real bars, so they are added as two settings, `form` and `hold`, whose defaults keep today's output unchanged.

table: Regime measures
row: | `ClimaxVolumeNormalisationSpeedComponent` | `window` (4), `base_period` (20), `multiple` (2.0), `form` ("inverse_bars"), `hold` (0) | r(i) = volume[i] / mean(volume[i-`base_period`] .. volume[i-1]) for i = t-`window` .. t; each base excludes its own bar. j = the bar c in t-`window` .. t-1 with the largest r(c), the most recent one on a tie. The output is 0 when r(j) < `multiple`. With `hold` 1 it is also 0 when min(close[j+1 .. t]) < low[j]. Otherwise k = the first bar in j+1 .. t with volume[k] <= mean(volume[k-`base_period`] .. volume[k-1]), and d = k − j. The output is 0 when no such k exists yet. `form` "inverse_bars": 1 / (1 + d). `form` "log_slope": (ln r(j) − ln r(k)) / d, the minus slope of the log volume ratio from j to k. With the wished settings: (ln r(j) − ln r(k)) / (k − j) on a climax of at least 2x whose low has held on closes since | "inverse_bars": 0, or one of 1/(1+`window`) .. 1/2, never negative. "log_slope": 0, or above 0 when `multiple` >= 1 (ln r(j) >= ln `multiple` >= 0 >= ln r(k)), unbounded above. It is larger the faster volume falls back to its average. No direction. Both forms are 0 while volume has not returned, when no window bar reached `multiple`, and (with `hold` 1) when a close since j fell under low[j] | regime measure | "inverse_bars": dimensionless (1 / (1 + bars to normalise)). "log_slope": natural log of a volume ratio per bar | `window` + `base_period` + 1 (25) | volume (bars t-`window`-`base_period` .. t). With `hold` 1 also close (bars t-`window`+1 .. t) and low (bars t-`window` .. t-1). A NaN in any value read gives NaN, whatever the gates. A base mean not above 0 gives NaN, and with "log_slope" so does a volume[j] or volume[k] not above 0 (never on real bars). These settings raise when the component is built: `window` < 1, `base_period` < 1, `multiple` not a finite number above 0, `form` other than "inverse_bars" or "log_slope", `hold` not 0 or 1 | stateless. `form` "inverse_bars" with `hold` 0 (the defaults) is the original output, unchanged. "log_slope" is continuous in the volumes while j and k stay the same. It jumps from 0 to its reading on the bar volume returns, and it jumps when j or k changes. `hold` 1 applies the low-hold gate of `ClimaxVolumeFadeComponent`, a tie close = low[j] holds. No config step gives either setting. For regime rules, or as a forecast source after transforms with `form` "log_slope". No `scaling_factor` |

```python class
class ClimaxVolumeNormalisationSpeedComponent(SubStrategyComponent):
    """
    How fast volume returns to its usual level after a recent climax bar:

        r(i) = volume[i] / mean(volume[i-base_period] .. volume[i-1])   (each base excludes bar i), i = t-window .. t
        j = the bar c in t-window .. t-1 with the largest r(c) (the most recent one on a tie; never bar t)
        r(j) < multiple                                     -> 0
        hold = 1 and min(close[j+1 .. t]) < low[j]          -> 0
        k = the first bar in j+1 .. t with volume[k] <= mean(volume[k-base_period] .. volume[k-1]); none -> 0
        d = k - j
        form = "inverse_bars" (default): raw_value = 1 / (1 + d)
        form = "log_slope":              raw_value = (ln r(j) - ln r(k)) / d

    The defaults (form "inverse_bars", hold 0) are the original output, unchanged.
    Range: "inverse_bars" is 0 or 1/(1+window) .. 1/2. "log_slope" is 0, or above 0 when multiple >= 1,
    unbounded above. Neither form has a direction or a negative value (with multiple >= 1).
    Warm-up: window + base_period + 1 rows, bar t included.
    NaN: a NaN volume in bars t-window-base_period .. t gives NaN. With hold 1, a NaN close in bars
    t-window+1 .. t or a NaN low in bars t-window .. t-1 also gives NaN, whatever the gates. A base mean not
    above 0 gives NaN, and with "log_slope" so does a volume[j] or volume[k] not above 0 (never on real bars).

    WHY THIS CANNOT LEAK: it reads only volume[t-window-base_period .. t], close[t-window+1 .. t] and
    low[t-window .. t-1], all rows up to and including bar t (the last row of data).
    """

    def __init__(self, name="ClimaxVolumeNormalisationSpeed", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 4))
        if self.window < 1:
            raise ValueError(f"ClimaxVolumeNormalisationSpeedComponent: window must be >= 1, got {self.window}")
        self.base_period = int(self.parameters.get("base_period", 20))
        if self.base_period < 1:
            raise ValueError(
                f"ClimaxVolumeNormalisationSpeedComponent: base_period must be >= 1, got {self.base_period}")
        mult = self.parameters.get("multiple", 2.0)
        try:
            mult = float(mult)
        except (TypeError, ValueError):
            raise ValueError(f"ClimaxVolumeNormalisationSpeedComponent: multiple must be a number, got {mult!r}")
        if not np.isfinite(mult) or not mult > 0:
            raise ValueError(
                f"ClimaxVolumeNormalisationSpeedComponent: multiple must be finite and above 0, got {mult!r}")
        self.multiple = mult
        self.form = self.parameters.get("form", "inverse_bars")
        if self.form not in ("inverse_bars", "log_slope"):
            raise ValueError(
                f"ClimaxVolumeNormalisationSpeedComponent: form must be 'inverse_bars' or 'log_slope', "
                f"got {self.form!r}")
        hold = self.parameters.get("hold", 0)
        if isinstance(hold, bool):
            hold = int(hold)
        if hold not in (0, 1):
            raise ValueError(f"ClimaxVolumeNormalisationSpeedComponent: hold must be 0 or 1, got {hold!r}")
        self.hold = int(hold)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        w = self.window
        b = self.base_period
        vol = data["volume"].astype(float).to_numpy()
        n = len(vol)
        t = n - 1
        self.confidence = 1.0
        if np.isnan(vol[n - (w + b + 1):]).any():
            self._raw_value = float("nan")
            return
        means = {}
        ratios = {}
        for i in range(t - w, t + 1):
            m = float(np.mean(vol[i - b:i]))
            if not m > 0:
                self._raw_value = float("nan")
                return
            means[i] = m
            ratios[i] = vol[i] / m
        if self.hold == 1:
            close = data["close"].astype(float).to_numpy()
            low = data["low"].astype(float).to_numpy()
            if np.isnan(close[t - w + 1:t + 1]).any() or np.isnan(low[t - w:t]).any():
                self._raw_value = float("nan")
                return
        j = None
        best = -np.inf
        for c in range(t - w, t):
            if ratios[c] >= best:
                best = ratios[c]
                j = c
        if ratios[j] < self.multiple:
            self.debug_info = {"climax_bar_ago": t - j, "climax_ratio": float(ratios[j]), "gate": "multiple"}
            return
        if self.hold == 1 and float(np.min(close[j + 1:t + 1])) < low[j]:
            self.debug_info = {"climax_bar_ago": t - j, "climax_ratio": float(ratios[j]), "gate": "hold"}
            return
        k = None
        for kk in range(j + 1, t + 1):
            if vol[kk] <= means[kk]:
                k = kk
                break
        if k is None:
            self.debug_info = {"climax_bar_ago": t - j, "climax_ratio": float(ratios[j]), "gate": "not_returned"}
            return
        d = k - j
        if self.form == "log_slope":
            if not vol[j] > 0 or not vol[k] > 0:
                self._raw_value = float("nan")
                return
            self._raw_value = float((np.log(ratios[j]) - np.log(ratios[k])) / d)
        else:
            self._raw_value = float(1.0 / (1.0 + d))
        self.debug_info = {"climax_bar_ago": t - j, "climax_ratio": float(ratios[j]),
                           "return_ratio": float(ratios[k]), "bars_to_normalise": d}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self.base_period + 1
```

```python hand
def hand(df, params):
    import math
    w = int(params.get("window", 4))
    b = int(params.get("base_period", 20))
    mult = float(params.get("multiple", 2.0))
    form = params.get("form", "inverse_bars")
    hold = int(params.get("hold", 0))
    v = [float(x) for x in list(df["volume"])]
    t = len(v) - 1
    for i in range(t - w - b, t + 1):
        if v[i] != v[i]:
            return float("nan")

    def prior_mean(i):
        s = 0.0
        for q in range(i - b, i):
            s = s + v[q]
        return s / b

    base = {}
    for i in range(t - w, t + 1):
        m = prior_mean(i)
        if not m > 0:
            return float("nan")
        base[i] = m
    if hold == 1:
        c = [float(x) for x in list(df["close"])]
        lo = [float(x) for x in list(df["low"])]
        for i in range(t - w + 1, t + 1):
            if c[i] != c[i]:
                return float("nan")
        for i in range(t - w, t):
            if lo[i] != lo[i]:
                return float("nan")
    # climax: largest ratio among t-w .. t-1, the most recent on a tie
    j = t - 1
    for cand in range(t - 1, t - w - 1, -1):
        if v[cand] / base[cand] > v[j] / base[j]:
            j = cand
    rj = v[j] / base[j]
    if rj < mult:
        return 0.0
    if hold == 1:
        lowest = c[j + 1]
        for i in range(j + 1, t + 1):
            if c[i] < lowest:
                lowest = c[i]
        if lowest < lo[j]:
            return 0.0
    k = -1
    for i in range(j + 1, t + 1):
        if v[i] <= base[i]:
            k = i
            break
    if k < 0:
        return 0.0
    d = k - j
    if form == "log_slope":
        if not v[j] > 0 or not v[k] > 0:
            return float("nan")
        return (math.log(rj) - math.log(v[k] / base[k])) / d
    return 1.0 / (1.0 + d)
```

classing: {"information": "price + volume", "reading": "volume", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "several rules combined", "why": "how fast, in log volume ratio per bar, volume falls back to its prior 20-bar mean after a 2x climax bar of the last 4 bars whose low has held on closes since; 0 before it returns"}

checks:
ClimaxVolumeNormalisationSpeedComponent: every check passed
the bot's suite: = 1721 passed, 16 skipped, 75 deselected, 95636 warnings in 174.67s (0:02:54) ==
