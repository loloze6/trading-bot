# BelowAverageAgitatedAgeComponent: v8_risingcalmshort_run | 130-02_aged-calm-uptrend-gives-back_1d | AboveAverageCalmAgeComponent

## attempt 1

answer: built
class: BelowAverageAgitatedAgeComponent
settings: {"period": 200, "vol_period": 90, "lookback_period": 365, "max_bars": 365, "offset": 0, "trend_side": "above", "swing_side": "calm"}
reason: `BelowAverageAgitatedAgeComponent` already computes this measure, the joint age of an average side and a swing side, but only for "below the SMA" with "swing above its median". The wished state is the opposite pair (above the SMA, swing at or under its median), and no config step gives that, so I added two settings, `trend_side` and `swing_side`; their defaults ("below", "agitated") keep today's output exactly.

table: Regime measures
row: | `BelowAverageAgitatedAgeComponent` | `period` (200), `vol_period` (90), `lookback_period` (365), `max_bars` (365), `offset` (0), `trend_side` ("below"), `swing_side` ("agitated") | min(n_trend, n_swing) − `offset` when bar t is on the trend side and on the swing side, else 0. `trend_side` "below": close[i] < mean(close[i-`period`+1 .. i]). `trend_side` "above": close[i] > that mean. r[j] = (close[j] − close[j-1]) / close[j]. s[i] = std (ddof 1) of r over the `vol_period` bars ending at i. share[i] = the share of s[i-`lookback_period`] .. s[i] that is at or under s[i]. `swing_side` "agitated": share[i] > 0.5. `swing_side` "calm": share[i] <= 0.5 (as in `VolatilityMedianAgeComponent`). n_trend and n_swing are the numbers of consecutive bars ending at t (bar t included) on each side, each capped at `max_bars`. With "above", "calm": min(n_trend, n_calm) above the SMA200 in a calm swing | 0 outside the state. Inside it the value runs 1 − `offset` .. `max_bars` − `offset` in integers (1 to 365 at the wished settings). Its size grows by one with each further bar in the state; it has no sign of its own | regime measure | bars | max(`period` + `max_bars` − 1, `vol_period` + `lookback_period` + `max_bars`) (820) | closes only (last (warmup) rows). A NaN close among them gives NaN, and so does a close not above 0 (never on real bars). These settings raise when the component is built: `period` < 2, `vol_period` < 2, `lookback_period` < 1, `max_bars` < 1, `offset` not a finite number, `trend_side` other than "below" or "above", `swing_side` other than "agitated" or "calm" | stateless. `trend_side` "below" with `swing_side` "agitated" (the defaults) is the original output, unchanged. A tie close = SMA is on neither side. "calm" is the complement of "agitated" on each bar, and no config step gives the age of the other side, hence the settings. The value jumps at entry into the state and drops to 0 at exit, so it belongs in regime rules. On 1d bars the wished settings give how many days the coin has been both above its 200-day SMA and in a calm 90-day swing against its past year. |

```python class
class BelowAverageAgitatedAgeComponent(SubStrategyComponent):
    """
    Joint age of a side of the SMA and a side of the swing's past-year median, on bar t:

        trend side on bar i:
            trend_side "below" (default): close[i] <  mean(close[i-period+1 .. i])
            trend_side "above":           close[i] >  mean(close[i-period+1 .. i])
        r[j] = (close[j] - close[j-1]) / close[j]
        s[i] = std (ddof 1) of r[i-vol_period+1 .. i]
        share[i] = (number of u in i-lookback_period .. i with s[u] <= s[i]) / (lookback_period + 1)
        swing side on bar i:
            swing_side "agitated" (default): share[i] >  0.5
            swing_side "calm":               share[i] <= 0.5
        n_trend = consecutive bars ending at t on the trend side, capped at max_bars
        n_swing = consecutive bars ending at t on the swing side, capped at max_bars
        raw_value = min(n_trend, n_swing) - offset   when bar t is on both sides
                    0.0                               otherwise

    The defaults (trend_side "below", swing_side "agitated") give the original output, unchanged.
    Range: 0 outside the state; inside it 1 - offset .. max_bars - offset, in integers. No sign of its own.
    Warm-up: max(period + max_bars - 1, vol_period + lookback_period + max_bars) rows (820 at the defaults).
    NaN: a NaN close among the rows read gives NaN, and so does a close not above 0 (never on real bars).

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last (warm-up) rows of data, ending at bar t (the
    last row). Every SMA, return and std it uses ends at or before bar t.
    """

    def __init__(self, name="BelowAverageAgitatedAge", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 200))
        self.vol_period = int(self.parameters.get("vol_period", 90))
        self.lookback_period = int(self.parameters.get("lookback_period", 365))
        self.max_bars = int(self.parameters.get("max_bars", 365))
        off = self.parameters.get("offset", 0)
        try:
            off = float(off)
        except (TypeError, ValueError):
            raise ValueError(f"BelowAverageAgitatedAgeComponent: offset must be a finite number, got {off!r}")
        if not np.isfinite(off):
            raise ValueError(f"BelowAverageAgitatedAgeComponent: offset must be a finite number, got {off!r}")
        self.offset = off
        if self.period < 2:
            raise ValueError("BelowAverageAgitatedAgeComponent: period must be >= 2")
        if self.vol_period < 2:
            raise ValueError("BelowAverageAgitatedAgeComponent: vol_period must be >= 2")
        if self.lookback_period < 1:
            raise ValueError("BelowAverageAgitatedAgeComponent: lookback_period must be >= 1")
        if self.max_bars < 1:
            raise ValueError("BelowAverageAgitatedAgeComponent: max_bars must be >= 1")
        self.trend_side = self.parameters.get("trend_side", "below")
        if self.trend_side not in ("below", "above"):
            raise ValueError(f"BelowAverageAgitatedAgeComponent: trend_side must be 'below' or 'above', "
                             f"got {self.trend_side!r}")
        self.swing_side = self.parameters.get("swing_side", "agitated")
        if self.swing_side not in ("agitated", "calm"):
            raise ValueError(f"BelowAverageAgitatedAgeComponent: swing_side must be 'agitated' or 'calm', "
                             f"got {self.swing_side!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-need:]
        if np.isnan(c).any() or (c <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        n = len(c)
        vp, L, mb, p = self.vol_period, self.lookback_period, self.max_bars, self.period

        # trend run
        n_trend = 0
        while n_trend < mb:
            i = n - 1 - n_trend
            m = float(np.mean(c[i - p + 1:i + 1]))
            on = c[i] > m if self.trend_side == "above" else c[i] < m
            if not on:
                break
            n_trend += 1

        # swing run
        r = (c[1:] - c[:-1]) / c[1:]                      # r[k] is the return of bar k+1
        win = np.lib.stride_tricks.sliding_window_view(r, vp)
        s_arr = win.std(axis=1, ddof=1)                   # s_arr[k] = s at bar k + vp
        n_swing = 0
        while n_swing < mb:
            i = n - 1 - n_swing
            k = i - vp
            hist = s_arr[k - L:k + 1]
            share = float(np.sum(hist <= s_arr[k])) / (L + 1)
            on = share > 0.5 if self.swing_side == "agitated" else share <= 0.5
            if not on:
                break
            n_swing += 1

        if n_trend > 0 and n_swing > 0:
            self._raw_value = float(min(n_trend, n_swing) - self.offset)
        else:
            self._raw_value = 0.0
        self.confidence = 1.0
        self.debug_info = {"n_trend": n_trend, "n_swing": n_swing,
                           "trend_side": self.trend_side, "swing_side": self.swing_side}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period + self.max_bars - 1,
                   self.vol_period + self.lookback_period + self.max_bars)
```

```python hand
def hand(df, params):
    import math
    period = int(params.get("period", 200))
    vp = int(params.get("vol_period", 90))
    L = int(params.get("lookback_period", 365))
    mb = int(params.get("max_bars", 365))
    off = float(params.get("offset", 0))
    ts = params.get("trend_side", "below")
    ss = params.get("swing_side", "agitated")
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    need = max(period + mb - 1, vp + L + mb)
    for x in c[t - need + 1:]:
        if x != x or x <= 0:
            return float("nan")

    def on_trend(i):
        total = 0.0
        for k in range(i - period + 1, i + 1):
            total += c[k]
        m = total / period
        return c[i] > m if ts == "above" else c[i] < m

    cache = {}

    def swing(j):
        if j in cache:
            return cache[j]
        rets = []
        for k in range(j - vp + 1, j + 1):
            rets.append((c[k] - c[k - 1]) / c[k])
        m = sum(rets) / vp
        var = 0.0
        for x in rets:
            var += (x - m) ** 2
        v = math.sqrt(var / (vp - 1))
        cache[j] = v
        return v

    def on_swing(i):
        si = swing(i)
        cnt = 0
        for u in range(i - L, i + 1):
            if swing(u) <= si:
                cnt += 1
        share = cnt / (L + 1)
        return share > 0.5 if ss == "agitated" else share <= 0.5

    n_trend = 0
    while n_trend < mb and on_trend(t - n_trend):
        n_trend += 1
    n_swing = 0
    while n_swing < mb and on_swing(t - n_swing):
        n_swing += 1
    if n_trend > 0 and n_swing > 0:
        return float(min(n_trend, n_swing) - off)
    return 0.0
```

classing: {"information": "price", "reading": "trend_strength", "source_of_return": "none (no direction)", "direction": 0, "signal_form": "", "method": "several rules combined", "why": "bars the coin has spent both above its 200-bar SMA and with its 90-bar swing at or under its past-year median (trend_side=above, swing_side=calm)"}

checks:
BelowAverageAgitatedAgeComponent: every check passed
the bot's suite: = 1842 passed, 16 skipped, 76 deselected, 97237 warnings in 414.48s (0:06:54) ==
