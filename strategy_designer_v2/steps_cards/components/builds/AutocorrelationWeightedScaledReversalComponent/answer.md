# AutocorrelationWeightedScaledReversalComponent: n1217_model_run | 133-03_negative-autocorrelation-reversal_1d | AutocorrelationWeightedReversal

## attempt 1

answer: built
class: AutocorrelationWeightedScaledReversalComponent
settings: {"period": 60}
reason: No catalogue component computes the lag-one autocorrelation of returns. `VarianceRatioComponent` uses a variance ratio of k-bar sums, and `ChoppinessWeightedScaledReversalComponent` weights by 1 − ER, so neither gives this coefficient. No config step multiplies a scaled move by a clipped autocorrelation, so one new class computes the product.

table: Directional components
row: | `AutocorrelationWeightedScaledReversalComponent` | `period` (60) | −(r[t] / s) x max(0, −ρ). r[j] = close[j] / close[j-1] − 1 for j = t-`period`+1 .. t, bar t's return included. s = std (ddof 1) of those `period` returns. ρ = Σ_{j=t-`period`+2..t} (r[j-1] − m)(r[j] − m) / Σ_{j=t-`period`+1..t} (r[j] − m)², where m is the mean of the `period` returns (the standard sample lag-one autocorrelation). ρ = 0 and r[t] / s = 0 when s = 0 | Unbounded, signed against bar t's move: positive after a down bar and negative after an up bar. It is 0 when ρ >= 0 or for a flat bar. Its size grows with bar t's move in usual one-bar moves and with the depth of the negative coefficient; the weight max(0, −ρ) runs from 0 to 1 | graded | usual one-bar moves x autocorrelation depth (0 to 1) | `period` + 1 (61) | Closes only (last `period` + 1 rows). A NaN close among them gives NaN, and so does a close not above 0 there (never on real bars). s = 0 (a flat return window, never on real bars) gives 0. These settings raise when the component is built: `period` not an integer >= 3 | Stateless. The first factor is −`VolatilityScaledReturnComponent` (`period` 1, `vol_period` = `period`). ρ uses the window's own mean in both sums (biased ACF estimator), so abs(ρ) <= 1. It is continuous in the closes. On 1d bars the default gives the day's move against its 60-day swing, faded in proportion to how negatively the last 60 daily returns were autocorrelated. `negate` gives the with-the-move reading. No `scaling_factor`: scale it with transforms |

```python class
class AutocorrelationWeightedScaledReversalComponent(SubStrategyComponent):
    """
    The last bar's move in usual one-bar moves, bet against, weighted by how negatively the returns are
    autocorrelated at lag one:

        r[j] = close[j] / close[j-1] - 1,           j = t-period+1 .. t   (bar t's return included)
        m    = mean(r)
        s    = std (ddof 1) of r
        rho  = sum_{j=t-period+2..t} (r[j-1] - m)(r[j] - m) / sum_{j=t-period+1..t} (r[j] - m)^2
        raw_value = -(r[t] / s) x max(0, -rho)

    When s = 0 (a flat return window, never on real bars) both rho and r[t] / s are 0, so the value is 0.
    Range: unbounded and signed against bar t's move: positive after a down bar, negative after an up bar. It is 0
    when rho >= 0 or when bar t is flat. The weight max(0, -rho) is 0 to 1, because abs(rho) <= 1 for this estimator.
    Graded and continuous in the closes.
    Warm-up: period + 1 rows (61 at the default), bar t included.
    NaN: a NaN close in the last period + 1 rows gives NaN, and so does a close not above 0 there (never on real
    bars). Building the component raises for a period that is not an integer >= 3.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data, ending at bar t (the
    last row); a bar's close is known at that bar's close.
    """

    def __init__(self, name="AutocorrWeightedReversal", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 60)
        if isinstance(p, bool):
            raise ValueError(f"AutocorrelationWeightedScaledReversalComponent: period must be an integer >= 3, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"AutocorrelationWeightedScaledReversalComponent: period must be an integer >= 3, got {p!r}")
        if p_int != p or p_int < 3:
            raise ValueError(f"AutocorrelationWeightedScaledReversalComponent: period must be an integer >= 3, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.period
        c = data["close"].astype(float).to_numpy()[-(n + 1):]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = c[1:] / c[:-1] - 1.0
        m = float(r.mean())
        d = r - m
        den = float((d * d).sum())
        if den > 0:
            rho = float((d[:-1] * d[1:]).sum()) / den
            s = float(np.sqrt(den / (n - 1)))
            x = float(r[-1]) / s if s > 0 else 0.0
        else:
            rho = 0.0
            s = 0.0
            x = 0.0
        self._raw_value = float(-x * max(0.0, -rho))
        self.confidence = 1.0
        self.debug_info = {"rho": rho, "scaled_move": x, "std": s}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1
```

```python hand
def hand(df, params):
    import math
    n = int(params.get("period", 60))
    c = [float(x) for x in list(df["close"])]
    t = len(c) - 1
    closes = [c[t - n + k] for k in range(n + 1)]
    for x in closes:
        if x != x:
            return float("nan")
        if not x > 0:
            return float("nan")
    rets = []
    for k in range(1, n + 1):
        rets.append(closes[k] / closes[k - 1] - 1.0)
    total = 0.0
    for x in rets:
        total = total + x
    mean = total / n
    ss = 0.0
    for x in rets:
        ss = ss + (x - mean) * (x - mean)
    if not ss > 0:
        return 0.0
    cov = 0.0
    for k in range(1, n):
        cov = cov + (rets[k - 1] - mean) * (rets[k] - mean)
    rho = cov / ss
    std = math.sqrt(ss / (n - 1))
    scaled = rets[-1] / std
    weight = -rho if rho < 0 else 0.0
    return -scaled * weight
```

classing: {"information": "price", "reading": "move", "source_of_return": "by sign", "direction": -1, "signal_form": "", "method": "a statistical model", "why": "bar t's return in usual one-bar moves, negated, times the depth of the negative lag-one autocorrelation of the last 60 returns"}

checks:
AutocorrelationWeightedScaledReversalComponent: every check passed
the bot's suite: = 1842 passed, 16 skipped, 76 deselected, 97237 warnings in 514.00s (0:08:33) ==
