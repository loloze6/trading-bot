# UpDayVolumeShareComponent: v8_risingcalmlong_run | 133-03_up-volume-share-shift-rise_1d | UpDayVolumeShareChange

## attempt 1

answer: built
class: UpDayVolumeShareComponent
settings: {"period": 10, "form": "change", "base": "window", "base_period": 20}
reason: No component computes the change in the up-day volume share between two adjacent windows, so `UpDayVolumeShareComponent` is rewritten with a new `form` value, "change", which uses `base_period` as the length of the prior window; every earlier setting keeps its output. The class gives the signed change, and a config `clip` with `min` 0 then gives the wished max(0, …) exactly, so the clip is not a setting.

table: Regime measures
row: | `UpDayVolumeShareComponent` | `period` (20), `form` ("share"), `base` ("window"), `base_period` (60) | U(e, n) / D, where U(e, n) = sum of volume[i] over i = e-n+1 .. e with close[i] > close[i-1]. `base` "window": D = sum of volume[e-n+1 .. e]. `form` "share": U(t, `period`) / D. `form` "centred": that share − 0.5. `form` "change": S(t, `period`) − S(t-`period`, `base_period`), where S(e, n) = U(e, n) / (sum of volume[e-n+1 .. e]): the up-day share of bars t-`period`+1 .. t minus that of the `base_period` bars just before them, t-`period`-`base_period`+1 .. t-`period`. `base` "mean_volume": D = mean(volume[t-`base_period`+1 .. t]), bar t included, and the output is U(t, `period`) / D. With `period` 10, "change", `base_period` 20: U10/V10 over bars t-9 .. t minus U20/V20 over bars t-29 .. t-10 | "window", "share": 0 to 1, never negative, no direction; 0 when no bar of the window closed up, 1 when every bar did. "window", "centred": −0.5 to +0.5, signed. "change": −1 to +1, signed; 0 when the recent up-day share equals the prior window's share, growing linearly as the recent share rises above it, negative as it falls (`clip` `min` 0 keeps only the growth). "mean_volume": 0 and up, never negative, no direction, at most `base_period` when `base_period` >= `period` | regime measure | "window": share of the window's volume ("centred": minus 0.5; "change": difference of two shares). "mean_volume": mean bar volumes | `period` + 1 (21) with "window" and "share" or "centred"; `period` + `base_period` + 1 with "change" (31 at the wished settings); max(`period` + 1, `base_period`) with "mean_volume" | "share", "centred": close (last `period` + 1 rows), volume (last `period` rows). "change": close (last `period` + `base_period` + 1 rows), volume (last `period` + `base_period` rows). "mean_volume": close (last `period` + 1 rows), volume (last max(`period`, `base_period`) rows). A NaN close or NaN volume among the rows read gives NaN. A D (or a window's volume sum) not above 0 gives NaN (never on real bars). These settings raise when the component is built: `period` < 1, `form` other than "share", "centred" or "change", `base` other than "window" or "mean_volume", `base_period` < 1, `form` "centred" or "change" with `base` "mean_volume" | stateless. `form` "share" and "centred" and `base` "mean_volume" are the original outputs, unchanged. `base_period` is read by "mean_volume" (the length of the mean-volume base) and by "change" (the length of the prior window). "change" sets the recent up-day share against the share of the window just before it. The two windows are adjacent and do not overlap. No config step subtracts one component's reading at another window from another, hence the setting. A flat bar (equal close) counts as not up. The value is continuous in the volumes. It steps when a bar's close crosses its prior close. Not `UpBarShareOfRiseComponent` with `long_period`, which counts bars, not volume, over nested windows. On 1d bars the wished settings give the last 10 days' up-day volume share minus that of the 20 days before them. No `scaling_factor`: scale it with transforms |

```python class
class UpDayVolumeShareComponent(SubStrategyComponent):
    """
    The volume traded on up-close bars, on every bar:

        U(e, n) = sum of volume[i] over i = e-n+1 .. e with close[i] > close[i-1]
        S(e, n) = U(e, n) / sum(volume[e-n+1 .. e])
        base = "window" (default):
            form = "share" (default): raw_value = S(t, period)
            form = "centred":         raw_value = S(t, period) - 0.5
            form = "change":          raw_value = S(t, period) - S(t - period, base_period)
                                      (bars t-period+1 .. t against the base_period bars
                                       t-period-base_period+1 .. t-period just before them)
        base = "mean_volume": raw_value = U(t, period) / mean(volume[t-base_period+1 .. t])

    Range: "share" 0 to 1; "centred" -0.5 to +0.5; "change" -1 to +1, signed, 0 when the recent
    up-day share equals the prior window's share and growing linearly as it rises above it;
    "mean_volume" 0 and up. A flat bar (equal close) is not up.
    Warm-up: period + 1 ("share", "centred"); period + base_period + 1 ("change");
    max(period + 1, base_period) ("mean_volume").
    NaN: a NaN close or volume among the rows read gives NaN; a volume sum or mean not above 0
    gives NaN (never on real bars).
    Building raises for period < 1, base_period < 1, an unknown form or base, and form "centred"
    or "change" with base "mean_volume".

    WHY THIS CANNOT LEAK: it reads only the close and volume columns of the last
    get_required_periods() rows of data, the last row being bar t; no later row exists in data.
    """

    def __init__(self, name="UpDayVolumeShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"UpDayVolumeShareComponent: period must be >= 1, got {self.period}")
        self.form = self.parameters.get("form", "share")
        if self.form not in ("share", "centred", "change"):
            raise ValueError(
                f"UpDayVolumeShareComponent: form must be 'share', 'centred' or 'change', got {self.form!r}")
        self.base = self.parameters.get("base", "window")
        if self.base not in ("window", "mean_volume"):
            raise ValueError(
                f"UpDayVolumeShareComponent: base must be 'window' or 'mean_volume', got {self.base!r}")
        self.base_period = int(self.parameters.get("base_period", 60))
        if self.base_period < 1:
            raise ValueError(
                f"UpDayVolumeShareComponent: base_period must be >= 1, got {self.base_period}")
        if self.base == "mean_volume" and self.form in ("centred", "change"):
            raise ValueError(
                f"UpDayVolumeShareComponent: form {self.form!r} cannot be used with base 'mean_volume'")
        self._raw_value = 0.0

    @staticmethod
    def _up_volume(c, v, e, n):
        """(U, total volume) over bars e-n+1 .. e; NaN if a value read is NaN."""
        up = 0.0
        tot = 0.0
        for i in range(e - n + 1, e + 1):
            ci, cp, vi = c[i], c[i - 1], v[i]
            if np.isnan(ci) or np.isnan(cp) or np.isnan(vi):
                return float("nan"), float("nan")
            tot += vi
            if ci > cp:
                up += vi
        return up, tot

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data["close"].astype(float).to_numpy()
        v = data["volume"].astype(float).to_numpy()
        t = len(c) - 1
        p = self.period
        up, tot = self._up_volume(c, v, t, p)
        if np.isnan(up):
            self._raw_value = float("nan")
        elif self.base == "mean_volume":
            w = v[t - self.base_period + 1: t + 1]
            if np.isnan(w).any():
                self._raw_value = float("nan")
            else:
                d = float(w.mean())
                self._raw_value = float(up / d) if d > 0 else float("nan")
        elif not tot > 0:
            self._raw_value = float("nan")
        else:
            share = up / tot
            if self.form == "share":
                self._raw_value = float(share)
            elif self.form == "centred":
                self._raw_value = float(share - 0.5)
            else:
                up_p, tot_p = self._up_volume(c, v, t - p, self.base_period)
                if np.isnan(up_p) or not tot_p > 0:
                    self._raw_value = float("nan")
                else:
                    prior = up_p / tot_p
                    self._raw_value = float(share - prior)
                    self.debug_info["prior_share"] = float(prior)
            self.debug_info["share"] = float(share)
        self.confidence = 1.0
        self.debug_info.update({"up_volume": float(up), "form": self.form, "base": self.base})

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.form == "change":
            return self.period + self.base_period + 1
        if self.base == "mean_volume":
            return max(self.period + 1, self.base_period)
        return self.period + 1
```

```python hand
def hand(df, params):
    p = int(params.get("period", 20))
    form = params.get("form", "share")
    base = params.get("base", "window")
    bp = int(params.get("base_period", 60))
    c = [float(x) for x in list(df["close"])]
    v = [float(x) for x in list(df["volume"])]
    t = len(c) - 1

    def window(end, n):
        # up-close volume and total volume over bars end-n+1 .. end
        up = 0.0
        tot = 0.0
        for k in range(n):
            i = end - k
            if c[i] != c[i] or c[i - 1] != c[i - 1] or v[i] != v[i]:
                return None
            tot = tot + v[i]
            if c[i] > c[i - 1]:
                up = up + v[i]
        return up, tot

    cur = window(t, p)
    if cur is None:
        return float("nan")
    up, tot = cur
    if base == "mean_volume":
        s = 0.0
        for k in range(bp):
            x = v[t - k]
            if x != x:
                return float("nan")
            s = s + x
        d = s / bp
        if not d > 0:
            return float("nan")
        return up / d
    if not tot > 0:
        return float("nan")
    share = up / tot
    if form == "centred":
        return share - 0.5
    if form == "change":
        pr = window(t - p, bp)
        if pr is None:
            return float("nan")
        up_p, tot_p = pr
        if not tot_p > 0:
            return float("nan")
        return share - up_p / tot_p
    return share
```

classing: {"information": "price + volume", "reading": "flow", "source_of_return": "flow and liquidity", "direction": 1, "signal_form": "", "method": "one rule", "why": "the up-close bars' share of the window's volume, or with form change its rise over the share of the window just before"}

checks:
UpDayVolumeShareComponent: every check passed
the bot's suite: = 1841 passed, 16 skipped, 76 deselected, 97237 warnings in 522.71s (0:08:42) ==
