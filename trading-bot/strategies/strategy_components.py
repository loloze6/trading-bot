from strategies.strategy_base import (
    SubStrategyComponent,
    ComponentOutput,
)
from typing import Dict, Any, List, Optional, Tuple
import pandas as pd
import logging
import numpy as np

logger = logging.getLogger("trading_bot")

# >>>>>>>>>>> Component implementations <<<<<<<<<<<

class RSquaredRegimeComponent(SubStrategyComponent):
    """
    Measures linear trend strength using the R-squared (Coefficient of Determination)
    of closing prices over time.
    Outputs a value between 0.0 (pure noise/chop) and 1.0 (perfect straight line).
    """
    def __init__(self, name: str = "RSquared_Regime", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = None):
        super().__init__(name, weight, parameters or {})
        self.period = self.parameters.get('period', 48)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            close = data['close'].values[-self.period:]
            x = np.arange(self.period)
            correlation_matrix = np.corrcoef(x, close)
            r_squared = correlation_matrix[0, 1] ** 2
            self._raw_value = r_squared
            self.confidence = 1.0
            self.debug_info = {'r_squared': float(r_squared)}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.period

    def get_required_periods(self) -> int:
        return self.period

class EfficiencyRatioRegimeComponent(SubStrategyComponent):
    """
    Measures trend efficiency using Kaufman's Efficiency Ratio (ER).
    Outputs a smoothed value between 0.0 (pure chop) and 1.0 (perfectly directional trend).
    """
    def __init__(self, name: str = "ER_Regime", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = None):
        super().__init__(name, weight, parameters or {})
        self.period = self.parameters.get('period', 24)
        self.smooth_period = self.parameters.get('smooth_period', 5)
        self.er_history = []

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            close = data['close'].values
            raw_change = abs(close[-1] - close[-(self.period + 1)])
            path_length = np.sum(np.abs(np.diff(close[-(self.period + 1):])))
            raw_er = float(raw_change / path_length) if path_length != 0 else 0.0
            self.er_history.append(raw_er)
            if len(self.er_history) > self.smooth_period * 3:
                self.er_history.pop(0)
            er_series = pd.Series(self.er_history)
            smoothed_er = float(er_series.ewm(span=self.smooth_period, adjust=False).mean().iloc[-1])
            self._raw_value = smoothed_er
            self.confidence = 1.0
            self.debug_info = {'er_raw': raw_er, 'er_smoothed': smoothed_er}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.period + 1

    def get_required_periods(self) -> int:
        return self.period + 1

class VolatilityPercentileRegimeComponent(SubStrategyComponent):
    """
    Calculates the Smoothed percentile rank of current volatility.
    Outputs a value between 0.0 (dead chop) and 1.0 (explosive volatility).
    """
    def __init__(self, name: str = "VolRank_Regime", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = self.parameters.get('vol_period', 20)
        self.lookback_period = self.parameters.get('lookback_period', 100)
        self.smooth_period = self.parameters.get('smooth_period', 5)
        self.rank_history = []

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            close = data['close'].values
            total_lookback = self.lookback_period + self.vol_period
            rets = np.diff(close[-total_lookback:]) / close[-total_lookback+1:]
            vols = pd.Series(rets).rolling(self.vol_period).std().dropna().values
            current_vol = vols[-1]
            if len(vols) > 0:
                raw_percentile = float(np.sum(vols <= current_vol) / len(vols))
            else:
                raw_percentile = 0.5
            self.rank_history.append(raw_percentile)
            if len(self.rank_history) > self.smooth_period * 3:
                self.rank_history.pop(0)
            rank_series = pd.Series(self.rank_history)
            smoothed_rank = float(rank_series.ewm(span=self.smooth_period, adjust=False).mean().iloc[-1])
            self._raw_value = smoothed_rank
            self.confidence = 1.0
            self.debug_info = {
                'vol_raw_rank': raw_percentile,
                'vol_percentile_smoothed': smoothed_rank
            }

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.lookback_period + self.vol_period

    def get_required_periods(self) -> int:
        return self.lookback_period + self.vol_period

class ADXDirectionalComponent(SubStrategyComponent):
    """
    Regime detector component using ADX Directional Movement Index.
    DI-Ratio = (+DI - -DI) / (+DI + -DI), range [-1, +1].
    During downtrend pauses: -DI stays elevated → |DI-Ratio| > 0.35 → TRENDING maintained,
    blocking the "ER collapse → false RANGING" failure mode. Requires OHLCV (high/low).
    """
    def __init__(self, name: str = "ADX_Directional", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = None):
        super().__init__(name, weight, parameters or {})
        self.period = self.parameters.get('period', 24)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            high = data['high'].values
            low = data['low'].values
            close = data['close'].values

            h_diff = np.diff(high)
            l_diff = np.diff(low)
            plus_dm = np.where((h_diff > -l_diff) & (h_diff > 0), h_diff, 0.0)
            minus_dm = np.where((-l_diff > h_diff) & (-l_diff > 0), -l_diff, 0.0)

            tr = np.maximum(
                high[1:] - low[1:],
                np.maximum(np.abs(high[1:] - close[:-1]), np.abs(low[1:] - close[:-1]))
            )

            alpha = 1.0 / self.period
            n = len(tr)
            tr_s = np.zeros(n)
            pdm_s = np.zeros(n)
            mdm_s = np.zeros(n)
            tr_s[0], pdm_s[0], mdm_s[0] = tr[0], plus_dm[0], minus_dm[0]
            for i in range(1, n):
                tr_s[i] = tr_s[i-1] + alpha * (tr[i] - tr_s[i-1])
                pdm_s[i] = pdm_s[i-1] + alpha * (plus_dm[i] - pdm_s[i-1])
                mdm_s[i] = mdm_s[i-1] + alpha * (minus_dm[i] - mdm_s[i-1])

            eps = 1e-10
            plus_di = 100.0 * pdm_s / (tr_s + eps)
            minus_di = 100.0 * mdm_s / (tr_s + eps)

            p_di = float(plus_di[-1])
            m_di = float(minus_di[-1])
            di_sum = p_di + m_di
            di_ratio = float((p_di - m_di) / (di_sum + eps))

            dx = np.abs(plus_di - minus_di) / (plus_di + minus_di + eps) * 100.0
            adx_s = np.zeros(n)
            adx_s[0] = dx[0]
            for i in range(1, n):
                adx_s[i] = adx_s[i-1] + alpha * (dx[i] - adx_s[i-1])

            self._raw_value = di_ratio
            self.confidence = 1.0
            self.debug_info = {
                'adx_value': float(adx_s[-1]),
                'di_ratio': di_ratio,
                'plus_di': p_di,
                'minus_di': m_di,
            }

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.period + 1

    def get_required_periods(self) -> int:
        return self.period + 1

class VarianceRatioComponent(SubStrategyComponent):
    """
    Regime detector component using the Variance Ratio test (Lo-MacKinlay).
    VR(k) = σ²(k) / [k × σ²(1)] on overlapping log returns.
    VR ≥ 1.10 → positive autocorrelation (trending).
    VR ≤ 0.90 → negative autocorrelation (mean-reverting / ranging).
    VR ≈ 1.0 → random walk (trend pause, ambiguous).
    Uses close prices only. Requires window + k bars minimum.
    """
    def __init__(self, name: str = "VR5_100", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = None):
        super().__init__(name, weight, parameters or {})
        self.k = self.parameters.get('k', 5)
        self.window = self.parameters.get('window', 100)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            close = data['close'].values[-(self.window + self.k):]
            log_returns = np.diff(np.log(close))

            var1 = float(np.var(log_returns[-self.window:], ddof=1))

            k_returns = np.array([
                np.sum(log_returns[i:i + self.k])
                for i in range(len(log_returns) - self.k + 1)
            ])
            var_k = float(np.var(k_returns[-self.window:], ddof=1))

            eps = 1e-12
            vr = var_k / (self.k * var1 + eps)

            self._raw_value = vr
            self.confidence = 1.0
            self.debug_info = {'vr5': vr, 'var1': var1, 'var_k': var_k}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.window + self.k

    def get_required_periods(self) -> int:
        return self.window + self.k

class PriceEvolutionComponent(SubStrategyComponent):
    """
    TRENDING REGIME - Primary directional alpha generator.
    Measures the net percentage price change over a specific window and scales it into a forecast.
    """
    def __init__(self, name: str = "PriceEvo", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = None):
        super().__init__(name, weight, parameters or {})
        self.period = self.parameters.get('period', 20)
        self.scaling_factor = self.parameters.get('scaling_factor', 2.0)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            close = data['close'].values
            trend_pct = (close[-1] - close[-(self.period + 1)]) / close[-(self.period + 1)] * 100
            self._raw_value = float(trend_pct * self.scaling_factor)
            self.confidence = 1.0
            self.debug_info = {
                'trend_pct': float(trend_pct),
                'scaling_factor': float(self.scaling_factor),
            }

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.period + 1

    def get_required_periods(self) -> int:
        return self.period + 1

class RSIPullbackComponent(SubStrategyComponent):
    """
    HEDGE FOR TRENDING REGIME.
    Acts as a micro mean-reversion filter. When the market is overextended in the
    direction of the trend, this outputs a contrarian forecast to dampen the primary signal.

    Its RSI is Wilder's (EWM alpha 1/period, adjust=False, of gains and losses) over the
    last WINDOW_PERIODS x period closes + 1, never over more (fix 2026-12-04, the operator's
    go): it averaged over the whole row buffer, whose length depends on the history loaded
    and on the other components' periods, so 8 % of a 1h book's values changed with the
    load (TOPIC62_STABLE_BARS_BUILD_RUN). The weight left outside the window is
    (1 - 1/period)^(10 x period), below 5e-5. Ready and required at that window, so
    stable_bars covers it.
    Why this can't leak: it reads only closes at or before the bar, fewer than before.
    """

    WINDOW_PERIODS = 10
    def __init__(self, name: str = "RSIPullback", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = None):
        super().__init__(name, weight, parameters or {})
        self.period = self.parameters.get('period', 14)
        self.scaling_factor = self.parameters.get('scaling_factor', 0.4)
        self.long_only = self.parameters.get('long_only', False)
        self.entry_threshold = self.parameters.get('entry_threshold', 0.0)
        self.window = self.WINDOW_PERIODS * self.period

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            close = data['close'].iloc[-(self.window + 1):]
            delta = close.diff()
            gain = delta.clip(lower=0).ewm(alpha=1/self.period, adjust=False).mean()
            loss = -delta.clip(upper=0).ewm(alpha=1/self.period, adjust=False).mean()
            rs = gain / loss
            rsi_series = 100.0 - (100.0 / (1.0 + rs))
            current_rsi = float(rsi_series.iloc[-1])
            if pd.isna(current_rsi):
                # CUL-273: nan_policy="propagate_invalid" (base class default).
                # A NaN RSI (e.g. loss==0 -> rs undefined, or a gap-contaminated
                # window) is a genuinely unmeasurable bar, not "the market is
                # neutral" -- 50.0 was a fabricated value silently indistinguishable
                # from a real, measured neutral reading. Propagate NaN instead;
                # strategy_engine.py::forecast() already refuses to build a
                # forecast from a NaN component value (treats it as not-ready
                # for this bar, same as the existing not_ready_component path).
                self._raw_value = float('nan')
                self.confidence = 0.0
                self.debug_info = {'current_rsi': None, 'nan_policy': 'propagate_invalid'}
                return
            pullback_score = (50.0 - current_rsi) * self.scaling_factor
            if self.long_only:
                pullback_score = max(0.0, pullback_score)
            self._raw_value = float(pullback_score)
            self.confidence = 1.0
            self.debug_info = {'current_rsi': float(current_rsi)}

    def generate_forecast(self) -> ComponentOutput:
        output = super().generate_forecast()
        if self.entry_threshold > 0 and abs(output.forecast) < self.entry_threshold:
            return ComponentOutput(0.0, 0.0, self.name, self.parameters, self.weight,
                                   {**output.debug_info, 'threshold_filtered': True})
        return output

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.window + 1

    def get_required_periods(self) -> int:
        return self.window + 1

class EMASpreadComponent(SubStrategyComponent):
    """
    TRENDING REGIME - Primary Directional Alpha.
    Measures the percentage spread between a Fast EMA and a Slow EMA.
    Provides a smoothed, persistent directional forecast that ignores single-candle noise.

    D-191: `average` "ema" (default) is the EMA spread above, unchanged.
    `average` "sma" swaps both averages for simple means of the last
    fast_period / slow_period closes including the current one (as
    MovingAverageDistanceComponent's "sma"): (SMA_fast - SMA_slow) / SMA_slow
    x 100 x scaling_factor. A NaN close inside either SMA window gives NaN.
    "sma" is ready at max(fast_period, slow_period) bars; "ema" keeps
    slow_period. An unknown `average` raises when the component is built.
    """

    AVERAGES = ("ema", "sma")

    def __init__(self, name: str = "EMASpread", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = None):
        super().__init__(name, weight, parameters or {})
        self.fast_period = self.parameters.get('fast_period', 9)
        self.slow_period = self.parameters.get('slow_period', 21)
        self.scaling_factor = self.parameters.get('scaling_factor', 5.0)
        self.average = self.parameters.get('average', 'ema')
        if self.average not in self.AVERAGES:
            raise ValueError(f"EMASpreadComponent: average must be one of "
                             f"{self.AVERAGES}, got {self.average!r}")
        if self.average == "sma":
            # Safety review: on "sma" a period that is not an integer >= 1
            # would slice the wrong window (0 -> whole buffer, negative ->
            # iloc[k:], 9.7 -> truncated to 9). Integral floats (50.0) are
            # accepted as ints; bools are refused. "ema" is not checked.
            self.fast_period = self._sma_period('fast_period', self.fast_period)
            self.slow_period = self._sma_period('slow_period', self.slow_period)

    @staticmethod
    def _sma_period(key: str, value: Any) -> int:
        if isinstance(value, (bool, np.bool_)):
            ok = False
        elif isinstance(value, (int, np.integer)):
            ok = True
        elif isinstance(value, (float, np.floating)):
            ok = bool(np.isfinite(value)) and float(value).is_integer()
        else:
            ok = False
        if not ok or int(value) < 1:
            raise ValueError(f"EMASpreadComponent: {key} must be an integer >= 1 "
                             f"when average is 'sma', got {value!r}")
        return int(value)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            close = data['close']
            if self.average == "sma":
                self._update_sma(close)
                return
            fast_ema = close.ewm(span=self.fast_period, adjust=False).mean().iloc[-1]
            slow_ema = close.ewm(span=self.slow_period, adjust=False).mean().iloc[-1]
            spread_pct = ((fast_ema - slow_ema) / slow_ema) * 100.0
            self._raw_value = float(spread_pct * self.scaling_factor)
            self.confidence = 1.0
            self.debug_info = {
                'fast_ema': float(fast_ema),
                'slow_ema': float(slow_ema),
                'spread_pct': float(spread_pct),
            }

    def _update_sma(self, close: pd.Series):
        # skipna=False: a NaN close in either window gives a NaN spread.
        fast_sma = close.iloc[-int(self.fast_period):].mean(skipna=False)
        slow_sma = close.iloc[-int(self.slow_period):].mean(skipna=False)
        spread_pct = ((fast_sma - slow_sma) / slow_sma) * 100.0
        self._raw_value = float(spread_pct * self.scaling_factor)
        self.confidence = 1.0
        self.debug_info = {
            'fast_sma': float(fast_sma),
            'slow_sma': float(slow_sma),
            'spread_pct': float(spread_pct),
            'average': 'sma',
        }

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        if self.average == "sma":
            return max(int(self.fast_period), int(self.slow_period))
        return self.slow_period

class PriceOverextensionHedgeComponent(SubStrategyComponent):
    """
    HEDGE FOR TRENDING REGIME.
    Measures the Z-Score of the current price relative to a baseline EMA.
    When price deviates too far (exhaustion climax), it outputs a contrarian
    forecast to dynamically reduce position size and protect profits.
    """
    def __init__(self, name: str = "OverextensionHedge", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = None):
        super().__init__(name, weight, parameters or {})
        self.period = self.parameters.get('period', 21)
        self.scaling_factor = self.parameters.get('scaling_factor', 2.0)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            close = data['close']
            baseline_ema = close.ewm(span=self.period, adjust=False).mean().iloc[-1]
            rolling_std = close.rolling(window=self.period).std().iloc[-1]
            current_price = close.iloc[-1]
            if rolling_std > 0:
                z_score = (current_price - baseline_ema) / rolling_std
            else:
                z_score = 0.0
            self._raw_value = -float(z_score * self.scaling_factor)
            self.confidence = 1.0
            self.debug_info = {
                'baseline_ema': float(baseline_ema),
                'z_score': float(z_score),
            }

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.period

    def get_required_periods(self) -> int:
        return self.period

class MacroTrendFilterComponent(SubStrategyComponent):
    """
    HEDGE FOR TRENDING REGIME.
    Measures the structural macro trend using a high-timeframe equivalent EMA (e.g., 200-period).
    Outputs a baseline directional forecast to prevent shorting in a macro bull market
    and prevent longing in a macro bear market.
    """
    def __init__(self, name: str = "MacroTrendFilter", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = None):
        super().__init__(name, weight, parameters or {})
        self.period = self.parameters.get('period', 200)
        self.scaling_factor = self.parameters.get('scaling_factor', 2.0)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            close = data['close']
            macro_ema = close.ewm(span=self.period, adjust=False).mean().iloc[-1]
            current_price = close.iloc[-1]
            distance_pct = ((current_price - macro_ema) / macro_ema) * 100.0
            self._raw_value = float(distance_pct * self.scaling_factor)
            self.confidence = 1.0
            self.debug_info = {
                'macro_ema': float(macro_ema),
                'distance_pct': float(distance_pct),
            }

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.period

    def get_required_periods(self) -> int:
        return self.period


class MovingAverageDistanceComponent(SubStrategyComponent):
    """
    Distance of the close from its moving average, on every bar:

        MA = mean(close[t-period+1 .. t])                 (average "sma", bar t included)
        MA = EMA(close, span=period, adjust=False)[t]     (average "ema")
        base "percent":      d = (close[t] - MA) / MA x 100
        base "usual_moves":  d = (close[t] - MA) / MA / s,
                             s = std (ddof 1) of close[j] / close[j-1] - 1, j = t-vol_period+1 .. t; d = 0 when s = 0
        form "distance" (default): raw_value = d
        form "proximity":          raw_value = 1 / (1 + max(0, d))

    With period 200, "sma", "usual_moves", vol_period 30 and "proximity", the output is
    1 / (1 + max(0, (close[t] - SMA200) / SMA200 / s30)).
    Range: "distance" is unbounded and signed (positive above the average). "proximity" is above 0 and up to 1:
    1 at or below the average, shrinking toward 0 as the close rises above it.
    Warm-up: period ("percent"), max(period, vol_period + 1) ("usual_moves").
    NaN: an SMA window holding a NaN close, or a NaN latest close, gives NaN. With "usual_moves", a NaN close or a
    close not above 0 among the last vol_period + 1 rows gives NaN. An MA of 0 gives NaN (never on real bars).
    The defaults (form "distance") give the original output, unchanged.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the rows up to and including bar t (the last row of
    data): the last period closes (or the EMA over the rows given) and the last vol_period + 1 closes.
    """

    def __init__(self, name="MovingAverageDistance", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 50))
        if self.period < 2:
            raise ValueError(f"MovingAverageDistanceComponent: period must be >= 2, got {self.period}")
        self.average = self.parameters.get("average", "sma")
        if self.average not in ("sma", "ema"):
            raise ValueError(
                f"MovingAverageDistanceComponent: average must be one of ('sma', 'ema'), got {self.average!r}")
        self.base = self.parameters.get("base", "percent")
        if self.base not in ("percent", "usual_moves"):
            raise ValueError(
                f"MovingAverageDistanceComponent: base must be one of ('percent', 'usual_moves'), got {self.base!r}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"MovingAverageDistanceComponent: vol_period must be >= 2, got {self.vol_period}")
        self.form = self.parameters.get("form", "distance")
        if self.form not in ("distance", "proximity"):
            raise ValueError(
                f"MovingAverageDistanceComponent: form must be one of ('distance', 'proximity'), got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float)
        c = float(close.iloc[-1])
        if self.average == "sma":
            w = close.iloc[-self.period:]
            ma = float("nan") if w.isna().any() else float(w.mean())
        else:
            ma = float(close.ewm(span=self.period, adjust=False).mean().iloc[-1])
        if np.isnan(c) or np.isnan(ma) or ma == 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        frac = (c - ma) / ma
        if self.base == "percent":
            d = frac * 100.0
        else:
            cl = close.iloc[-(self.vol_period + 1):].to_numpy(dtype=float)
            if np.isnan(cl).any() or (cl <= 0).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            r = cl[1:] / cl[:-1] - 1.0
            s = float(np.std(r, ddof=1))
            d = 0.0 if s == 0 else frac / s
        if self.form == "proximity":
            self._raw_value = float(1.0 / (1.0 + max(0.0, d)))
        else:
            self._raw_value = float(d)
        self.confidence = 1.0
        self.debug_info = {'ma': ma, 'distance': d, 'form': self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "usual_moves":
            return max(self.period, self.vol_period + 1)
        return self.period


class DonchianBreakoutComponent(SubStrategyComponent):
    """
    Where the close sits in a channel of the last `period` bars, on every bar.

        exclude_current = 0 (default): window = bars t-period+1 .. t   (bar t included)
        exclude_current = 1:           window = bars t-period .. t-1   (bar t excluded)
        source = "close" (default): H, L = highest and lowest close of the window
        source = "high_low":        H = max(high), L = min(low) over the window
        form = "position" (default):
            pos = (close[t] - L) / (H - L), pos = 0.5 when H = L
            raw_value = (2 x pos - 1) x scaling_factor
        form = "below_proximity":
            mid = (H + L) / 2, D = (mid - close[t]) / mid x 100
            raw_value = 1 / (1 + D) when close[t] < mid, else 0   (scaling_factor not used)

    Range and sign: "position" with exclude_current 0 runs from -sf to +sf. It is signed, positive above the
    window's middle and 0 at the middle or for a zero range. With exclude_current 1 it is unbounded and signed:
    -sf at the prior low, +sf at the prior high, beyond them outside the prior range.
    "below_proximity" runs from 0 to below 1, never negative.
    The defaults (exclude_current 0, form "position") are the original output, unchanged.
    Warm-up: period + exclude_current rows, bar t included.

    NaN: a NaN in any value read (the window's closes, or highs and lows, and close[t]) gives NaN. With
    "below_proximity", a mid not above 0 gives NaN (never on real bars).
    Building raises for period < 1, a source other than "close" or "high_low", a form other than "position"
    or "below_proximity", or an exclude_current other than 0 or 1.

    WHY THIS CANNOT LEAK: it reads only the last period + exclude_current rows of data (the last row is bar t):
    the window's closes or highs and lows (ending at bar t, or at bar t-1 with exclude_current 1) and close[t],
    all known at bar t's close.
    """

    def __init__(self, name="DonchianBreakout", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 48))
        if self.period < 1:
            raise ValueError(f"DonchianBreakoutComponent: period must be >= 1, got {self.period}")
        self.scaling_factor = float(self.parameters.get("scaling_factor", 20.0))
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high_low"):
            raise ValueError(f"DonchianBreakoutComponent: source must be 'close' or 'high_low', got {self.source!r}")
        self.form = self.parameters.get("form", "position")
        if self.form not in ("position", "below_proximity"):
            raise ValueError(
                f"DonchianBreakoutComponent: form must be 'position' or 'below_proximity', got {self.form!r}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(f"DonchianBreakoutComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        stop = n - self.exclude_current
        start = stop - self.period
        close_t = float(data["close"].astype(float).iloc[-1])
        if self.source == "close":
            win = data["close"].astype(float).iloc[start:stop]
            hi_vals = win
            lo_vals = win
        else:
            hi_vals = data["high"].astype(float).iloc[start:stop]
            lo_vals = data["low"].astype(float).iloc[start:stop]
        if np.isnan(close_t) or hi_vals.isna().any() or lo_vals.isna().any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        H = float(hi_vals.max())
        L = float(lo_vals.min())
        if self.form == "position":
            rng = H - L
            pos = 0.5 if rng == 0 else (close_t - L) / rng
            value = (2.0 * pos - 1.0) * self.scaling_factor
        else:
            mid = (H + L) / 2.0
            if not mid > 0:
                value = float("nan")
            elif close_t < mid:
                D = (mid - close_t) / mid * 100.0
                value = 1.0 / (1.0 + D)
            else:
                value = 0.0
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"high": H, "low": L, "close": close_t, "exclude_current": self.exclude_current}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + self.exclude_current

class VolumeExpansionHedgeComponent(SubStrategyComponent):
    """
    HEDGE FOR TRENDING REGIME.
    Addresses the specific weakness of fakeout LONG breakouts.
    Measures short-term volume against a longer-term baseline.
    If the market pushes higher on declining/weak volume (Bull Trap),
    this component outputs a contrarian forecast to block the long signal.
    """
    def __init__(self, name: str = "VolumeExpansionHedge", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = self.parameters.get('vol_period', 24)
        self.scaling_factor = self.parameters.get('scaling_factor', 20.0)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            volume = data['volume'].values
            close = data['close'].values
            avg_volume = pd.Series(volume).rolling(window=self.vol_period).mean().iloc[-1]
            current_volume = volume[-1]
            price_change = close[-1] - close[-2]
            if price_change > 0 and current_volume < avg_volume:
                weakness = 1.0 - (current_volume / avg_volume)
                self._raw_value = -float(weakness * self.scaling_factor)
            else:
                self._raw_value = 0.0
            self.confidence = 1.0
            self.debug_info = {
                'avg_volume': float(avg_volume),
                'current_volume': float(current_volume),
            }

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.vol_period + 1

    def get_required_periods(self) -> int:
        return self.vol_period + 1

class KeltnerBreakoutComponent(SubStrategyComponent):
    """
    TRENDING REGIME - Primary Directional Alpha.
    Uses Volatility-Adjusted Keltner Channels to filter out slow-grind fakeouts.
    Only generates strong forecasts when price forcefully breaks the ATR bands.
    """
    def __init__(self, name: str = "KeltnerBreakout", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = None):
        super().__init__(name, weight, parameters or {})
        self.ema_period = self.parameters.get('ema_period', 20)
        self.atr_period = self.parameters.get('atr_period', 20)
        self.atr_multiplier = self.parameters.get('atr_multiplier', 1.5)
        self.scaling_factor = self.parameters.get('scaling_factor', 20.0)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            high = data['high']
            low = data['low']
            close = data['close']
            tr1 = high - low
            tr2 = (high - close.shift(1)).abs()
            tr3 = (low - close.shift(1)).abs()
            true_range = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
            atr = true_range.rolling(window=self.atr_period).mean().iloc[-1]
            baseline_ema = close.ewm(span=self.ema_period, adjust=False).mean().iloc[-1]
            upper_band = baseline_ema + (self.atr_multiplier * atr)
            lower_band = baseline_ema - (self.atr_multiplier * atr)
            current_price = close.iloc[-1]
            if current_price > baseline_ema:
                band_distance = upper_band - baseline_ema
                oscillator = (current_price - baseline_ema) / band_distance if band_distance > 0 else 0
            else:
                band_distance = baseline_ema - lower_band
                oscillator = (current_price - baseline_ema) / band_distance if band_distance > 0 else 0
            oscillator = max(-1.2, min(1.2, oscillator))
            self._raw_value = float(oscillator * self.scaling_factor)
            self.confidence = 1.0
            self.debug_info = {
                'baseline_ema': float(baseline_ema),
                'upper_band': float(upper_band),
                'lower_band': float(lower_band),
                'atr': float(atr),
                'oscillator': float(oscillator),
            }

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= max(self.ema_period, self.atr_period) + 1

    def get_required_periods(self) -> int:
        return max(self.ema_period, self.atr_period) + 1

# ============================================================================
# COMPONENT : BUY AND HOLD STRATEGY
# ============================================================================

class BuyAndHoldStrategy(SubStrategyComponent):
    """Simple buy-and-hold strategy."""

    def __init__(self, name: str = "BuyAndHold", weight: float = 1.0, parameters: Optional[Dict[str, Any]] = {}):
        super().__init__(name, weight, parameters=parameters)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            self._raw_value = 10
            self.confidence = 1.0
            self.debug_info = {}

    def is_ready(self) -> bool:
        return self.data is not None

    def get_required_periods(self) -> int:
        return 0

# ============================================================================
# COMPONENT : PRICE PERCENTAGE INDICATOR
# ============================================================================

class PriceEvolutionOnPeriodComponent(SubStrategyComponent):
    """
    TRENDING REGIME - Primary trend signal generator.
    Measures net directional momentum over recent window.
    """
    def __init__(self, name: str = "PriceEvolutionOnPeriodComponent", weight: float = 0.7, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.comparison_period = self.parameters.get('comparison_period', 20)
        self.scaling_factor = self.parameters.get('scaling_factor', 20)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            close = data['close'].values
            trend_pct = (close[-1] - close[-(self.comparison_period+1)]) / close[-(self.comparison_period+1)] * 100
            self._raw_value = trend_pct
            self.confidence = min(abs(trend_pct) / 10.0, 1.0)
            self.debug_info = {}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.comparison_period + 1

    def get_required_periods(self) -> int:
        return self.comparison_period + 1


# ============================================================================
# COMPONENT DIVERGENCE CHECK BETWEEN MA INDICATOR
# ============================================================================

class MomentumDivergenceComponent(SubStrategyComponent):
    """
    TRENDING REGIME - Secondary trend confirmation.
    Confirms primary trend direction by checking short-term vs long-term momentum alignment.
    """
    def __init__(self, name: str = "TrendConfirm5x20", weight: float = 0.3, parameters: Optional[Dict[str, Any]] = {}):
        super().__init__(name, weight, parameters=parameters)
        self.short_period = self.parameters.get('short_period', 5)
        self.long_period = self.parameters.get('long_period', 20)
        self.scaling_factor = self.parameters.get('scaling_factor', 1.5)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            close = data['close'].values
            short_trend = (close[-1] - close[-self.short_period]) / close[-self.short_period] * 100
            long_trend = (close[-1] - close[-self.long_period]) / close[-self.long_period] * 100
            alignment = float(short_trend * long_trend)
            self._raw_value = alignment
            self.confidence = min(abs(alignment) / 20.0, 1.0)
            self.debug_info = {
                'short_trend_pct': float(short_trend),
                'long_trend_pct': float(long_trend),
            }

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.long_period

    def get_required_periods(self) -> int:
        return self.long_period

# ============================================================================
# COMPONENT VOLATILITY INDICATOR
# ============================================================================

class VolatilityFromStdDevComponent(SubStrategyComponent):
    """Volatility filter based on standard deviation of price returns."""

    def __init__(self, name="RegimeVol", weight=0.3, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = self.parameters.get('vol_period', 20)
        self.scaling_factor = self.parameters.get('scaling_factor', 1.0)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            close = data['close'].values
            rets = np.diff(close[-self.vol_period:]) / close[-self.vol_period+1:]
            vol_pct = np.std(rets) * 100
            self._raw_value = vol_pct
            self.confidence = min(vol_pct / 5.0, 1.0)
            self.debug_info = {}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.vol_period

    def get_required_periods(self) -> int:
        return self.vol_period

# ============================================================================
# COMPONENT EMA DIFFERENCES
# ============================================================================

class EMADiff(SubStrategyComponent):
    """Forecast based on Short vs Long EMA gap."""

    def __init__(self, name="RegimeVol", weight=0.3, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.ST_EMA_period = self.parameters.get('ST_EMA_period', 12)
        self.LT_EMA_period = self.parameters.get('LT_EMA_period', 26)

    def update(self, data: pd.DataFrame):
        self.data = data
        if self.is_ready():
            ST_EMA = data['close'].ewm(span=self.ST_EMA_period).mean().iloc[-1]
            LT_EMA = data['close'].ewm(span=self.LT_EMA_period).mean().iloc[-1]
            self._raw_value = ST_EMA - LT_EMA
            self.confidence = min(self._raw_value / 5.0, 1.0)
            self.debug_info = {}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.LT_EMA_period

    def get_required_periods(self) -> int:
        return self.LT_EMA_period


# ============================================================================
# COMPONENT: FUNDING RATE MEAN REVERSION  (H-041-A, Improvement 01)
# edge_source.category: structural_forced_flow
# ============================================================================

class FundingRateMeanReversionComponent(SubStrategyComponent):
    """
    Fires at 8h Binance funding settlement boundaries (UTC hour 0, 8, 16)
    when |funding_rate| > threshold.

    Forecast = -sign(funding_rate) * scaling_factor at active bars; 0 elsewhere.
    Relies on 'funding_rate' column being merged into the bar DataFrame by the
    prescreen loader or data_manager before update() is called.

    threshold=0.0 is a legitimate, intentional design (continuous mode: fire at every
    settlement regardless of magnitude, not just extremes) — NOT an error condition.
    F5a (2026-07-04): this previously raised ZeroDivisionError in the confidence
    calculation whenever threshold=0.0, silently swallowed by main_strategy.update()'s
    broad exception handler, which made every continuous-mode config appear to have
    zero active bars (a bug artifact, not a real "no signal" result — see run_044,
    the F5 fixture for this exact failure).
    """

    consumes_feeds = ("funding_rate",)

    def __init__(self, name="FundingMR", weight=1.0, parameters=None):
        params = parameters or {}
        params.setdefault("standardized_forecast", False)
        super().__init__(name, weight, params)
        self.threshold = float(params.get("threshold", 0.001))
        self.scaling_factor = float(params.get("scaling_factor", 10.0))
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}

        if not self.is_ready():
            return

        if "funding_rate" not in data.columns:
            return

        # Settlement boundary: UTC hour must be divisible by 8
        try:
            ts = pd.Timestamp(data["timestamp"].iloc[-1])
            if ts.hour % 8 != 0:
                return
        except Exception:
            return

        funding_rate = data["funding_rate"].iloc[-1]
        if funding_rate is None or (hasattr(funding_rate, "__float__") and np.isnan(float(funding_rate))):
            # CUL-273: nan_policy="propagate_invalid". This IS a settlement
            # bar (already past the boundary check above) with a genuinely
            # missing/unmeasurable funding print -- a data-quality gap, not
            # "no signal fired." Distinct from the two legitimate 0.0-return
            # cases above/below (non-settlement bar; funding present but under
            # threshold) -- those are real "nothing to report" readings and
            # keep returning 0.0. This one propagates NaN instead of silently
            # reusing the same 0.0 a real non-event would produce.
            self._raw_value = float('nan')
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'funding_rate_missing_at_settlement'}
            return
        funding_rate = float(funding_rate)

        if abs(funding_rate) <= self.threshold:
            return

        # Mean-reversion: negative forecast when funding is positive (longs pay)
        signal = -np.sign(funding_rate) * self.scaling_factor
        self._raw_value = float(np.clip(signal, -20.0, 20.0))
        if self.threshold > 0:
            self.confidence = min(abs(funding_rate) / (self.threshold * 3.0), 1.0)
        else:
            # Continuous mode: no threshold reference to scale "how extreme" against —
            # every settlement bar is an equally legitimate signal instance.
            self.confidence = 1.0
        self.debug_info = {
            "funding_rate": funding_rate,
            "at_settlement": True,
            "raw_signal": signal,
        }

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= 2

    def get_required_periods(self) -> int:
        return 2


class FundingRateComponent(SubStrategyComponent):
    """
    Graded version of FundingRateMeanReversionComponent (D-051). Every bar:

        raw_value = -(mean of funding_rate over the last `period` rows, bar t included) x 10000

    the funding rate in basis points, sign flipped (contrarian: negative when longs pay). `period` 1 (the default) is
    the latest funding print, the original output, unchanged. A larger `period` is the average rate over the last
    `period` bars (setting added 2026-12-17, the data map: the same measure over a window, components card rule 1):
    a bar's row is the funding paid over the bar (FEED_AGG 'accrue', 2026-12-17: the rates in force during it summed),
    so on 1h bars `period` 24 is the average hourly rate a position paid over the last day, and on 1d bars `period` 1
    is the day's funding and `period` 7 the mean daily funding of the last week (before 2026-12-17 a 1d row carried
    only the day's last hourly rate). Measured (12 portfolio coins, 2020-2026, before the sign flip, bp): 1h median
    +0.13 (5th to 95th percentile -0.23 to +0.69); 1d median +2.5 (-4.3 to +16.0). No threshold and no scaling_factor:
    natural units, the config's transforms scale it (`negate` gives the carry reading: positive when longs pay).
    Units: basis points of the funding paid over one bar. On the Kraken venue (the workflow's) the feed is
    local_data/krakenfutures_<SYMBOL>_funding_1h.csv, a rate per hour (a usual 0.01 % per 8 h reads 0.125 bp); before
    Kraken's own history the rows are Binance's, converted to the same unit (local_data/README.md 3.3b).

    Data: 'funding_rate', merged by DataManager (agg 'accrue', fill 'carry_forward'): every bar carries the funding
    paid over it, from rates known before its close.
    No lookahead: a print is never attached before its own timestamp. A
    missing column, None or NaN among the rows read gives NaN (a data gap -- never a fabricated
    0.0, which would read as a real "no funding" print).

    WHY THIS CANNOT LEAK: it reads only the funding_rate column of the last `period` rows, bar t included; a rate is
    attached to a bar only when it was stamped before the bar's close (feed funding_rate: window 0, delay 0; the
    causality guard of DataManager refuses a later one).
    """

    consumes_feeds = ("funding_rate",)

    def __init__(self, name="FundingRate", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("FundingRateComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}

        if not self.is_ready():
            return

        if "funding_rate" not in data.columns:
            self._raw_value = float('nan')
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'funding_rate_missing'}
            return
        values = pd.to_numeric(data["funding_rate"].iloc[-self.period:], errors="coerce").to_numpy(dtype=float)
        if np.isnan(values).any():
            self._raw_value = float('nan')
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'funding_rate_missing'}
            return

        funding_rate = float(values.mean()) if self.period > 1 else float(values[-1])
        self._raw_value = -funding_rate * 10000.0
        self.confidence = 1.0
        self.debug_info = {"funding_rate": funding_rate, **({"period": self.period} if self.period > 1 else {})}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        # 2, not 1: the strategy engine needs 2 history values before it
        # forecasts, and a component's history buffer is sized from this.
        return max(2, self.period)


# ============================================================================
# COMPONENT: FEAR & GREED CONTRARIAN  (H-041-C, Improvement 01)
# edge_source.category: persistent_behavioral_bias
# ============================================================================

class FearGreedContrarianComponent(SubStrategyComponent):
    """
    Contrarian sentiment signal firing at daily boundary bars (UTC hour == 0).
    Uses the previous day's Fear & Greed index value (after +1 day A8.4 shift).

    Fires when fear_greed < fear_threshold (→ long, contrarian against fear) or
    fear_greed > greed_threshold (→ short, contrarian against greed).
    Zero on all other bars.

    Requires the 'fear_greed' column, merged onto the bars by DataManager with
    the feed's one-day publication delay (FEED_DELAY_SECONDS, CUL-356).
    """

    consumes_feeds = ("fear_greed",)

    def __init__(self, name="FGContrarian", weight=1.0, parameters=None):
        params = parameters or {}
        params.setdefault("standardized_forecast", False)
        super().__init__(name, weight, params)
        self.fear_threshold = float(params.get("fear_threshold", 25.0))
        self.greed_threshold = float(params.get("greed_threshold", 75.0))
        self.scaling_factor = float(params.get("scaling_factor", 10.0))
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}

        if not self.is_ready():
            return

        if "fear_greed" not in data.columns:
            return

        # Signal fires only at the daily boundary bar (UTC midnight)
        try:
            ts = pd.Timestamp(data["timestamp"].iloc[-1])
            if ts.hour != 0:
                return
        except Exception:
            return

        fg = data["fear_greed"].iloc[-1]
        if fg is None or (hasattr(fg, "__float__") and np.isnan(float(fg))):
            # CUL-273: nan_policy="propagate_invalid". This IS the daily
            # boundary bar (already past the check above) with a genuinely
            # missing fear/greed print -- a data-quality gap, not "no signal
            # today." Distinct from the non-boundary-bar 0.0 return above,
            # which is a real "nothing to report" reading, not a gap.
            self._raw_value = float('nan')
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'fear_greed_missing_at_boundary'}
            return
        fg = float(fg)

        if fg < self.fear_threshold:
            signal = self.scaling_factor          # contrarian: buy into fear
        elif fg > self.greed_threshold:
            signal = -self.scaling_factor         # contrarian: sell into greed
        else:
            return

        self._raw_value = float(np.clip(signal, -20.0, 20.0))
        self.confidence = min(abs(fg - 50.0) / 50.0, 1.0)
        self.debug_info = {
            "fear_greed": fg,
            "at_daily_boundary": True,
            "raw_signal": signal,
        }

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= 2

    def get_required_periods(self) -> int:
        return 2


class FearGreedComponent(SubStrategyComponent):
    """
    Graded version of FearGreedContrarianComponent (D-051). Every bar:

        raw_value = 50 - fear_greed

    in index points, -50..+50: contrarian, positive in fear (index below 50),
    negative in greed. No thresholds and no scaling_factor: the config's
    transforms scale it.

    Data: 'fear_greed', merged by DataManager with fill 'carry_forward'
    (CUL-355) and a one-day publication delay (CUL-356): every bar of day D
    carries day D-1's value. A missing column, None or NaN gives NaN (never a
    fabricated 50, which would read as a real neutral reading).
    """

    consumes_feeds = ("fear_greed",)

    def __init__(self, name="FearGreed", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}

        if not self.is_ready():
            return

        value = data["fear_greed"].iloc[-1] if "fear_greed" in data.columns else None
        if value is None or pd.isna(value):
            self._raw_value = float('nan')
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'fear_greed_missing'}
            return

        fg = float(value)
        self._raw_value = 50.0 - fg
        self.confidence = 1.0
        self.debug_info = {"fear_greed": fg}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        # 2, not 1: the strategy engine needs 2 history values before it forecasts.
        return 2


# ============================================================================
# COMPONENT: MACD HISTOGRAM CROSSOVER  (H-MACD, run_053)
# edge_source.category: persistent_behavioral_bias
# ============================================================================

class MacdHistogramCrossoverComponent(SubStrategyComponent):
    """
    MACD(12,26,9) histogram zero-crossing detector with directional state.

    histogram = (EMA_fast - EMA_slow) - EMA_signal(EMA_fast - EMA_slow)

    Fires +scaling_factor the bar the histogram crosses from <=0 to >0 (bullish),
    -scaling_factor the bar it crosses from >=0 to <0 (bearish), 0 on all other
    bars (event-pulse signal, matching FundingRateMeanReversionComponent /
    FearGreedContrarianComponent convention — activation_rate is meant to be
    measured on these active bars only).

    Existing EMADiff computes only the MACD line (ST_EMA - LT_EMA): no signal
    line, no cross-bar state, no direction. This component adds the signal line
    and a stateful sign comparison against the previous bar's histogram sign,
    which a stateless transform op cannot express.
    """

    def __init__(self, name="MacdHistCrossover", weight=1.0, parameters=None):
        params = parameters or {}
        params.setdefault("standardized_forecast", False)
        super().__init__(name, weight, params)
        self.fast_period = int(params.get("fast_period", 12))
        self.slow_period = int(params.get("slow_period", 26))
        self.signal_period = int(params.get("signal_period", 9))
        self.scaling_factor = float(params.get("scaling_factor", 10.0))
        self._raw_value = 0.0
        self._prev_histogram_sign = None  # None until the first ready bar is observed

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}

        if not self.is_ready():
            return

        close = data['close']
        fast_ema = close.ewm(span=self.fast_period, adjust=False).mean()
        slow_ema = close.ewm(span=self.slow_period, adjust=False).mean()
        macd_line = fast_ema - slow_ema
        signal_line = macd_line.ewm(span=self.signal_period, adjust=False).mean()
        histogram = macd_line - signal_line

        current_hist = float(histogram.iloc[-1])
        current_sign = 1 if current_hist > 0 else (-1 if current_hist < 0 else 0)

        crossover_direction = 0
        # Skip the very first observed bar: with no real previous sign, comparing
        # against a placeholder would fabricate a spurious crossover at warm-up.
        if self._prev_histogram_sign is not None:
            if self._prev_histogram_sign <= 0 and current_sign > 0:
                crossover_direction = 1
            elif self._prev_histogram_sign >= 0 and current_sign < 0:
                crossover_direction = -1

        if crossover_direction != 0:
            self._raw_value = float(np.clip(crossover_direction * self.scaling_factor, -20.0, 20.0))
            self.confidence = 1.0
        else:
            self.confidence = 0.0

        self.debug_info = {
            'macd_line': float(macd_line.iloc[-1]),
            'signal_line': float(signal_line.iloc[-1]),
            'histogram': current_hist,
            'crossover_direction': crossover_direction,
        }

        self._prev_histogram_sign = current_sign

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.slow_period + self.signal_period


class MacdHistogramComponent(SubStrategyComponent):
    """
    The MACD histogram as a percent of the close, on every bar -- the graded
    version of MacdHistogramCrossoverComponent (D-051):

        macd      = EMA_fast(close) - EMA_slow(close)
        signal    = EMA_signal(macd)
        raw_value = (macd - signal) / close x 100

    Price-free, so comparable across assets. EMAs use span = period,
    adjust=False, over the bar window the component is given (as the crossover
    component); the value depends slightly on that window's length. Stateless:
    no memory of earlier bars. No scaling_factor: the config's transforms
    scale it.

    No lookahead: every EMA runs over closes up to and including bar t. A NaN
    latest close gives NaN.
    """

    def __init__(self, name="MacdHistogram", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.fast_period = int(self.parameters.get("fast_period", 12))
        self.slow_period = int(self.parameters.get("slow_period", 26))
        self.signal_period = int(self.parameters.get("signal_period", 9))
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}

        if not self.is_ready():
            return

        close = data['close']
        fast_ema = close.ewm(span=self.fast_period, adjust=False).mean()
        slow_ema = close.ewm(span=self.slow_period, adjust=False).mean()
        macd_line = fast_ema - slow_ema
        signal_line = macd_line.ewm(span=self.signal_period, adjust=False).mean()
        histogram = float(macd_line.iloc[-1] - signal_line.iloc[-1])
        last_close = float(close.iloc[-1])

        self._raw_value = histogram / last_close * 100.0
        self.confidence = 1.0
        self.debug_info = {'histogram': histogram, 'close': last_close}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.slow_period + self.signal_period


# ============================================================================
# COMPONENT: SMA TREND, LONG-ONLY (P4_ts_trend, SMA(100)-daily)
# edge_source.category: persistent_behavioral_bias
# ============================================================================

class SmaTrendLongOnlyComponent(SubStrategyComponent):
    """
    Canonical time-series momentum: long (full allocation) when close > SMA(L),
    flat otherwise. Long-only (no shorts) -- this component NEVER outputs a
    negative raw_value. Designed for daily bars per the registered brief
    (lookback_L=100 calendar days, not swept; single fixed formulation, not the
    alternative "trailing L-day return > 0" framing -- that is a separate
    registered trial per the brief's own hypothesis_space note).

    ENGINE LIMITATION (documented, not silently approximated away): the brief
    specifies "execution: next-day open after signal change." This engine's
    ExecutionHandler fills exclusively at the CURRENT bar's close
    (data['close'].iloc[-1], hardcoded throughout execution/execution_handler.py)
    -- there is no next-bar-open fill mode anywhere in the engine. The closest
    faithful approximation without new engine work: this component's raw_value
    at bar T reflects the long/flat state determined from data THROUGH bar
    T-1's close (a one-bar lag), so a crossover detected on day T-1's close
    only takes effect starting day T's processing -- filled at day T's CLOSE,
    not day T's OPEN. This is NOT identical to next-day-open execution (open
    vs close differ, sometimes materially, around gaps) -- see
    pre_registration.yaml's known_engine_caveat for this run.

    standardized_forecast forced False (matching FundingRateMeanReversionComponent
    / FearGreedContrarianComponent / MacdHistogramCrossoverComponent convention):
    this is a binary long/flat state, not a magnitude-scaled correlation signal,
    so generic stddev_24-based normalization does not apply and is skipped
    entirely -- main_strategy.py's std_dev_period is never consulted for this
    component's output.
    """

    def __init__(self, name="SmaTrendLongOnly", weight=1.0, parameters=None):
        params = parameters or {}
        params.setdefault("standardized_forecast", False)
        super().__init__(name, weight, params)
        self.lookback_L = int(params.get("lookback_L", 100))
        self.scaling_factor = float(params.get("scaling_factor", 10.0))
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}

        if not self.is_ready():
            return

        close = data['close']
        sma = close.rolling(self.lookback_L).mean()

        # One-bar lag (see class docstring "ENGINE LIMITATION") -- use the
        # PRIOR bar's fully-formed close/SMA, not the current bar's, so the
        # signal a bar acts on was already determined before that bar started.
        prior_close = float(close.iloc[-2])
        prior_sma   = float(sma.iloc[-2])
        is_long     = prior_close > prior_sma

        self._raw_value = self.scaling_factor if is_long else 0.0
        self.confidence = 1.0
        self.debug_info = {
            'prior_close': prior_close,
            'prior_sma': prior_sma,
            'is_long': is_long,
        }

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.lookback_L + 1   # +1 for the one-bar lag (bar T-1 must be fully formed)


# ============================================================================
# COMPONENT: GATED SMA TREND, LONG-ONLY (P4_ts_trend_r1_er_gate, entry-latch)
# edge_source.category: persistent_behavioral_bias
# ============================================================================

class GatedSmaTrendLongOnlyComponent(SubStrategyComponent):
    """
    SMA(100) long-only trend-following, gated by Kaufman Efficiency Ratio
    ER(er_period) at entry ONLY -- an entry-only LATCH, not a continuous
    regime gate. Built for the P4_ts_trend_r1_er_gate refinement after
    backtest_specification's first attempt (wiring the gate through
    regime_detector/strategies.regimes dispatch) was found to implement a
    continuous ER trailing stop instead: that wiring re-evaluates whether
    ANY forecast is produced every bar based on the CURRENT regime, so an
    ER drop mid-position forced an exit -- a different hypothesis than the
    one registered. This component keeps the gate check confined to the
    single bar it belongs on.

    LATCH SEMANTICS:
    - The gate (ER(er_period) >= gate_threshold) is checked EXACTLY ONCE
      per episode: on the bar the SMA(lookback_L) signal transitions from
      off to on (a fresh cross-up). Internal state (`_in_position`,
      `_prior_signal`) persists across `update()` calls -- the same
      stateful-component pattern already used by
      MacdHistogramCrossoverComponent's prior-histogram-sign tracking.
    - If the gate check on that bar PASSES: the position is latched in
      (`_in_position = True`) and held at `scaling_factor` for every
      subsequent bar the SMA signal remains on, REGARDLESS of what ER does
      afterward. In-position ER changes have no effect -- there is no
      re-check, no early exit, no re-gating while the episode is open.
    - If the gate check on that bar FAILS: the entry is skipped ENTIRELY
      for this episode (output 0). This is NOT a deferred entry -- the
      component does not re-check the gate on a later bar while the SMA
      signal stays on; the only way back in is a fresh off-then-on
      transition (a real cross-down followed by a real cross-up).
    - Exit is the unchanged parent rule: the bar the SMA signal goes off
      (cross-down), `_in_position` clears and output returns to 0 --
      identical to SmaTrendLongOnlyComponent's own exit behavior.

    ER BASIS: Kaufman ER_t(er_period) = abs(close_t - close_{t-n}) /
    sum(abs(close_i - close_i-1)), computed RAW (no smoothing -- unlike
    EfficiencyRatioRegimeComponent's EWM-smoothed regime-detector version;
    the brief's gate_definition specifies the unsmoothed formula), over a
    window ending at the SAME prior bar (T-1) the SMA comparison uses --
    identical one-bar lag, no lookahead, no cross-contamination between the
    two indicators' effective "as-of" bar.

    ENGINE CAVEAT (verbatim from the brief's execution_convention, inherited
    unchanged from SmaTrendLongOnlyComponent -- the gate does not change
    this): "Execution: next-day open after signal change. Engine caveat:
    this backtester fills at bar close, not next-bar open -- see
    strategies/strategy_components.py::SmaTrendLongOnlyComponent's docstring
    for the one-bar-lag approximation actually used; not identical to true
    next-open execution." This component's raw_value at bar T reflects the
    long/flat/gate state determined from data THROUGH bar T-1's close (the
    same one-bar lag), so a signal or gate decision made on day T-1's close
    only takes effect starting day T's processing -- filled at day T's
    CLOSE, not day T's OPEN.

    Parameterized (lookback_L, scaling_factor, er_period, gate_threshold) so
    a separate ER(10) run (S1, the brief's secondary robustness check) can
    reuse this same class with er_period=10 -- a distinct registered trial,
    not a sweep run through this component.
    """

    def __init__(self, name="GatedSmaTrendLongOnly", weight=1.0, parameters=None):
        params = parameters or {}
        params.setdefault("standardized_forecast", False)
        super().__init__(name, weight, params)
        self.lookback_L = int(params.get("lookback_L", 100))
        self.scaling_factor = float(params.get("scaling_factor", 10.0))
        self.er_period = int(params.get("er_period", 20))
        self.gate_threshold = float(params.get("gate_threshold", 0.30))
        self._raw_value = 0.0
        self._in_position = False
        self._prior_signal = False  # False until the first computable bar --
                                     # matches SmaTrendLongOnlyComponent/
                                     # MacdHistogramCrossoverComponent's
                                     # "no fabricated transition at warmup" rule

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}

        if not self.is_ready():
            return

        close = data['close']
        sma = close.rolling(self.lookback_L).mean()

        # One-bar lag (see class docstring "ENGINE CAVEAT") -- identical
        # convention to SmaTrendLongOnlyComponent: use bar T-1's fully-formed
        # close/SMA, not bar T's.
        prior_close = float(close.iloc[-2])
        prior_sma = float(sma.iloc[-2])
        is_long_signal = prior_close > prior_sma

        # Kaufman ER(er_period), RAW (unsmoothed), same one-bar lag: window
        # ends at the same prior bar (T-1) the SMA comparison uses.
        close_vals = close.values
        er_window = close_vals[-(self.er_period + 2):-1]  # er_period+1 closes ending at T-1
        raw_change = abs(float(er_window[-1]) - float(er_window[0]))
        path_length = float(np.sum(np.abs(np.diff(er_window))))
        prior_er = raw_change / path_length if path_length != 0 else 0.0

        entered_this_bar = False
        gate_rejected_this_bar = False

        if is_long_signal and not self._prior_signal:
            # Transition bar (signal off -> on): the ONLY point the gate is
            # ever evaluated. No deferred entry, no re-check on later bars.
            if prior_er >= self.gate_threshold:
                self._in_position = True
                entered_this_bar = True
            else:
                self._in_position = False
                gate_rejected_this_bar = True
        elif not is_long_signal:
            # Signal-off bar (cross-down, or signal never triggered): flat,
            # latch cleared -- unchanged parent exit rule.
            self._in_position = False
        # else: signal still on, not a transition bar -- _in_position is left
        # exactly as it was (the latch: hold if in, stay skipped if rejected).

        if self._in_position:
            self._raw_value = self.scaling_factor
        else:
            self._raw_value = 0.0
        self.confidence = 1.0

        self.debug_info = {
            'prior_close': prior_close,
            'prior_sma': prior_sma,
            'is_long_signal': is_long_signal,
            'prior_er': prior_er,
            'gate_threshold': self.gate_threshold,
            'in_position': self._in_position,
            'entered_this_bar': entered_this_bar,
            'gate_rejected_this_bar': gate_rejected_this_bar,
        }

        self._prior_signal = is_long_signal

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        # SMA needs lookback_L+1 (one-bar lag); ER needs er_period+2 (er_period+1
        # closes ending at the SAME prior bar, one-bar lag) -- take the binding one.
        return max(self.lookback_L + 1, self.er_period + 2)


# ============================================================================
# COMPONENT: WHALE LARGE-TRADE IMBALANCE  (roadmap Phase 2.3, dispatch W13)
# edge_source.category: structural_forced_flow
# ============================================================================

#: Bar-DataFrame columns this component reads. Both are registered aux-feed
#: names in `data/feed_registry.py::WHALE_FOOTPRINT_FEEDS`, and both live in
#: `RESERVED_FEED_REGISTRY` rather than `FEED_REGISTRY` -- a caller must opt in
#: BY NAME and the campaign_data_policy designation gate still decides
#: (feed_registry.py:51-93). Naming them here creates no read path of its own.
WHALE_LT_IMBALANCE_COLUMN = "whale_lt_imbalance"
WHALE_ATTESTED_COLUMN = "whale_attested"


class WhaleLargeTradeImbalanceComponent(SubStrategyComponent):
    """
    HYPOTHESIS -- ONE FALSIFIABLE CLAIM
    -----------------------------------
    SUSTAINED LARGE-TRADE ORDER-FLOW IMBALANCE PREDICTS SHORT-HORIZON
    CONTINUATION. Precisely: when `whale_lt_imbalance` (the signed share of a
    bar's large-trade notional, in [-1, +1] -- see
    `strategy-research/tools/recorder/whale_features.py` definition (a)) holds ONE
    sign with magnitude >= `min_abs_imbalance` on each of `persistence_bars`
    consecutive FULLY-ATTESTED bars, the next bar's return carries that same
    sign more often than the opposite one.

    FALSIFIED IF the rank correlation between this component's forecast and the
    next bar's return is <= 0 over the bars where it is active. The claim is
    directional and one-sided on purpose: a negative correlation would falsify
    CONTINUATION and support the opposite mechanism (large prints marking
    exhaustion), which is a different hypothesis and would need its own
    registration -- it is not this one "with the sign flipped".

    NOTHING IN THIS CLASS EVALUATES THAT CLAIM. It builds the instrument that
    lets a separately-gated evaluation put the question, exactly as
    `whale_features.py` does one level down. There is no return, no
    correlation and no P&L anywhere in this file.

    SIGN CONVENTION: `whale_lt_imbalance` > 0 means large-trade notional was
    net TAKER-BUY (whale_features.py "SIGN IS THE TAKER'S SIDE"). Continuation
    therefore maps a positive imbalance to a POSITIVE (long) forecast -- the
    forecast is NOT negated. A mean-reversion reading of the same feature is a
    different component, not a `scaling_factor: -10.0` variant of this one:
    inverting the sign inverts the hypothesis, and the docstring above would
    then be a lie about what the config is testing.

    WHAT "SUSTAINED" MEANS, AND WHY N=3
    ------------------------------------
    `persistence_bars` (default 3) is the number of consecutive attested bars
    the imbalance must hold. It is a REGISTERED DEFAULT, chosen from the
    hypothesis wording before any evaluation, NOT tuned against data -- no IC,
    correlation or return was computed at any point in choosing it. The
    reasoning: at N=1 "sustained" is vacuous (one bar is a single reading). At
    N=2 the claim rests on one repetition, which cannot be told apart from a
    single large order worked across a bar boundary -- the exact artifact the
    hypothesis has to exclude to be about sustained FLOW rather than one
    print. N=3 is the smallest window that requires the imbalance to survive
    two independent bar boundaries.

    `min_abs_imbalance` (default 0.5) is likewise derived from the feature's
    own algebra, not from data. LTI = (B - S) / (B + S) over large-trade
    notional, so |LTI| >= 0.5 is exactly "at least 3:1 one-directional", the
    natural reading of "imbalanced". Any pre-registration consuming this
    component must FREEZE both values in its own (c) frozen-parameters block.

    NaN HANDLING -- EXPLICIT, AND THE POINT OF THE COMPONENT
    --------------------------------------------------------
    `_raw_value` is NaN whenever the component ABSTAINS, and NaN is appended to
    the engine's history deque as an abstention. This is the framework's
    documented mechanism, not an invention: `DOC/STRATEGY_FRAMEWORK.md`
    invariant 1 -- "NaN appends are legal and intentional ... never inject 0.0
    placeholders into history deques".

    Zero is NOT abstention here. `whale_lt_imbalance` = 0 asserts that whale
    flow was measured and was BALANCED, which is a claim; `whale_features.py`
    already refuses to emit 0.0 for an unmeasured bar for exactly this reason
    (its definition (a): "Not 0.0: zero asserts that whale flow was balanced,
    which is a measurement, and there was none to measure"). This component
    keeps that distinction rather than collapsing it one layer up. The five
    states, exhaustively:

      1. Fewer than `persistence_bars` bars buffered -> `is_ready()` is False
         and the engine appends nothing (normal warmup).
      2. A required column is absent from the bar DataFrame -> ABSTAIN (NaN).
         The feed was not wired; the component has measured nothing. A 0.0 here
         would make a missing aux feed indistinguishable from measured-balanced
         flow, which is how a wiring bug becomes a scientific result.
      3. Any bar in the persistence window is UNATTESTED (`whale_attested` != 1)
         -> ABSTAIN (NaN). Includes the current bar. An unattested bar's feature
         columns are already NaN upstream (whale_features.py NaN-s
         `_VALUE_COLUMNS` when a coverage gap intersects the bar).
      4. Any bar in the window has a NaN imbalance while attested (no trade
         reached the pair's own large-trade threshold tau) -> ABSTAIN (NaN).
         Whale flow existed to be measured only if a whale traded.
      5. All `persistence_bars` bars measured -> a real result: the mean
         imbalance scaled to forecast units if the sustained condition holds,
         and EXACTLY 0.0 if it does not. 0.0 is correct here and is the only
         place it is: the flow WAS measured on every bar of the window and was
         not sustainedly one-directional. That is an inactive measurement, the
         same kind `FundingRateMeanReversionComponent` emits below its
         threshold -- not an abstention.

    State 3 is why `is_ready()` deliberately does NOT consult attestation. The
    engine appends to the history deque only when `is_ready()` is True
    (strategy_engine.py:77-82), and `apply_transform_pipeline` seeds from
    `history.iloc[-1]` (registry.py:105). A component that went not-ready on an
    unattested bar would append nothing, and the next forecast would be
    computed from the last ATTESTED bar's value -- a silent stale carry, which
    is the other failure the dispatch that built this forbids. Readiness is a
    bar-count question; attestation is a value question, and it is answered in
    the value.

    CONSEQUENCE, STATED RATHER THAN HIDDEN: NaN propagates. A NaN raw value
    makes this component's post-pipeline value NaN and hence the whole
    per-regime ensemble sum NaN (strategy_engine.py:97-122), so a bar this
    component abstains on produces a NaN forecast for the regime, not a partial
    forecast from the other components. That is the honest reading -- the bar's
    forecast is undefined, not zero -- and it is why this component belongs in
    a single-component config for its own univariate test. Mixing it into a
    multi-component ensemble makes its abstentions silence the other
    components too; do that only deliberately.

    TWO BLOCKERS ON THE CURRENT CAPTURE, RECORDED HERE SO NEITHER IS MISREAD AS
    AN INVITATION TO LOWER A THRESHOLD (dispatch W14 step 3; W13 first noted
    (a) alone, W14 adds (b) and the registered resolution for both).

    (a) THIS COMPONENT CANNOT FIRE. Dispatch W11 measured attested bars
    arriving in runs of at most 2 consecutive bars (`prereg_whale_footprint_v2
    .yaml`: `avg_holding_bars_primary.w11_measurement_attempt`), against a
    registered `persistence_bars` of 3 -- so state 3 (any unattested bar in
    the window) applies to every bar and the output is NaN throughout.

    (b) THE UNIVARIATE PRE-REGISTRATION ITSELF IS ALSO BLOCKED, by a separate
    gate on the raw feature column: `prereg_whale_footprint_v2.yaml`'s
    `required_coverage_floor` (0.80) is not currently met (measured
    `attested_bar_fraction` 0.4178 whole-capture / 0.5455 post-hole steady
    state -- see that file's `required_coverage_floor.w11_status`). This is
    the OTHER hypothesis test (univariate, on the raw column -- see this
    file's own hypothesis statement above), which the pre-registration gates
    independently of this component; the director explicitly REJECTED routing
    that test through this component's sustained-subset forecast (dispatch
    W14, R4) because they are different hypotheses.

    BOTH SHARE ONE ROOT CAUSE: reconnect churn in the recorder (~6
    ws_disconnects/10h, each destroying a whole 1h bar's attestation --
    `prereg_whale_footprint_v2.yaml`: `required_coverage_floor.w11_status`).
    THE REGISTERED FIX FOR BOTH IS HOST MIGRATION -- moving the recorder off
    its current host/network -- NOT threshold relaxation. Concretely: NOT
    lowering `persistence_bars` below 3 (that would fit this component's
    parameter to the capture's gap structure rather than to the hypothesis),
    and NOT lowering `required_coverage_floor` in the pre-registration (that
    file's own `w11_status` already explains why: the floor's job is to catch
    this exact regression, and lowering it to wherever the metric currently
    sits turns a tripped alarm into a new normal). No threshold anywhere was
    changed by this note.

    DATA PATH: the normal aux-feed path and no other. Both columns arrive on the
    bar DataFrame via `DataManager.register_feed()` ->
    `_premerge_aux_feeds()` -> `_merge_asof_with_causality_guard()`
    (data_manager.py:704-786), which enforces the W9 `window_seconds`
    declaration -- `FEED_WINDOW_SECONDS[<whale feed>] == bar_seconds`
    (feed_registry.py:46-95), the forward window
    `[timestamp, timestamp + bar_seconds)` the features actually aggregate. The
    guard refuses to attach a value whose declared window ends after the bar it
    targets. This component reads the merged column and adds no loader of its
    own, exactly as `FundingRateMeanReversionComponent` reads `funding_rate`.
    """

    consumes_feeds = (WHALE_LT_IMBALANCE_COLUMN, WHALE_ATTESTED_COLUMN)

    def __init__(self, name="WhaleLTImbalance", weight=1.0, parameters=None):
        params = parameters or {}
        params.setdefault("standardized_forecast", False)
        super().__init__(name, weight, params)
        self.persistence_bars = int(params.get("persistence_bars", 3))
        self.min_abs_imbalance = float(params.get("min_abs_imbalance", 0.5))
        self.scaling_factor = float(params.get("scaling_factor", 10.0))
        if self.persistence_bars < 1:
            raise ValueError(
                f"persistence_bars must be >= 1, got {self.persistence_bars} -- "
                "a sustained-imbalance component with a non-positive window has "
                "no hypothesis to encode."
            )
        # Abstention is the SAFE START. Before the first update() the component
        # has measured nothing, and 0.0 would be a claim about that nothing.
        self._raw_value = float("nan")

    def _abstain(self, reason: str, **detail):
        self._raw_value = float("nan")
        self.confidence = 0.0
        self.debug_info = {"abstained": True, "abstain_reason": reason, **detail}

    def update(self, data: pd.DataFrame):
        self.data = data
        # Reset to ABSTAIN, not to 0.0 -- every early return below is a
        # "measured nothing" case, and the default must say so.
        self._raw_value = float("nan")
        self.debug_info = {}

        if not self.is_ready():
            return

        missing = [
            c for c in (WHALE_LT_IMBALANCE_COLUMN, WHALE_ATTESTED_COLUMN)
            if c not in data.columns
        ]
        if missing:
            self._abstain("aux_feed_columns_absent", missing_columns=missing)
            return

        n = self.persistence_bars
        window_imbalance = data[WHALE_LT_IMBALANCE_COLUMN].iloc[-n:].astype(float).values
        window_attested = data[WHALE_ATTESTED_COLUMN].iloc[-n:].astype(float).values

        # Attestation is all-or-nothing per bar and the window is a conjunction:
        # a single unattested bar means the persistence claim is unverifiable,
        # not false. Episodes are never joined across an unattested gap -- same
        # rule tools/recorder/whale_persistence.py applies to the same feature.
        n_unattested = int(np.sum(~(window_attested == 1.0)))
        if n_unattested:
            self._abstain(
                "window_not_fully_attested",
                persistence_bars=n,
                unattested_bars_in_window=n_unattested,
            )
            return

        n_unmeasured = int(np.sum(np.isnan(window_imbalance)))
        if n_unmeasured:
            # Attested but NaN: no trade in that bar reached the pair's own
            # trailing large-trade threshold. Nothing to measure, so nothing is
            # asserted (whale_features.py definition (a)).
            self._abstain(
                "no_large_trade_in_window",
                persistence_bars=n,
                unmeasured_bars_in_window=n_unmeasured,
            )
            return

        # From here the whole window is MEASURED: any output is a real result,
        # 0.0 included.
        signs = np.sign(window_imbalance)
        same_sign = bool(np.all(signs == signs[0])) and signs[0] != 0.0
        all_above_threshold = bool(np.all(np.abs(window_imbalance) >= self.min_abs_imbalance))
        sustained = same_sign and all_above_threshold

        mean_imbalance = float(np.mean(window_imbalance))
        if sustained:
            # Continuation: forecast carries the imbalance's own sign. |mean| is
            # in [min_abs_imbalance, 1] here, so the emitted forecast spans
            # [+-min_abs_imbalance*sf, +-sf] and the clip is a guard, not the
            # normal path -- the -20..+20 pipeline convention is respected by
            # construction at the default sf=10.0.
            self._raw_value = float(np.clip(mean_imbalance * self.scaling_factor, -20.0, 20.0))
            self.confidence = float(min(abs(mean_imbalance), 1.0))
        else:
            self._raw_value = 0.0
            self.confidence = 0.0

        self.debug_info = {
            "abstained": False,
            "persistence_bars": n,
            "window_imbalance": [float(v) for v in window_imbalance],
            "mean_imbalance": mean_imbalance,
            "same_sign": same_sign,
            "all_above_threshold": all_above_threshold,
            "sustained": sustained,
            "min_abs_imbalance": self.min_abs_imbalance,
        }

    def is_ready(self) -> bool:
        # Bar-count ONLY -- attestation must NOT be consulted here. See the
        # class docstring, "State 3 is why is_ready() deliberately does not
        # consult attestation": a not-ready bar appends nothing, and the next
        # forecast would then be seeded from the last attested bar's value.
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.persistence_bars


# --- strategy_designer_v2 components (approved by the operator, 2026-11-14) ---

class MovingAverageSlopeComponent(SubStrategyComponent):
    """
    Percent change of a moving average over the last `lookback` bars, on every bar:

        raw_value = (MA[t] - MA[t - lookback]) / MA[t - lookback] x 100

    MA is the simple average of `period` closes (average: "sma") or their EMA (average: "ema", span = period,
    adjust=False). Graded and signed: positive while the average rises, negative while it falls. No lag beyond the
    average's own: MA[t] includes bar t's close. No scaling_factor: the config's transforms scale it.
    """

    AVERAGES = ("sma", "ema")

    def __init__(self, name="MovingAverageSlope", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 200))
        self.lookback = int(self.parameters.get("lookback", 20))
        self.average = self.parameters.get("average", "sma")
        if self.average not in self.AVERAGES:
            raise ValueError(f"MovingAverageSlopeComponent: average must be one of {self.AVERAGES}, got {self.average!r}")
        if self.period < 2 or self.lookback < 1:
            raise ValueError("MovingAverageSlopeComponent: period must be >= 2 and lookback >= 1")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close']
        if self.average == "sma":
            ma_now = float(close.iloc[-self.period:].mean(skipna=False))
            ma_then = float(close.iloc[-(self.period + self.lookback):-self.lookback].mean(skipna=False))
        else:
            ema = close.ewm(span=self.period, adjust=False).mean()
            ma_now, ma_then = float(ema.iloc[-1]), float(ema.iloc[-1 - self.lookback])
        self._raw_value = (ma_now - ma_then) / ma_then * 100.0
        self.confidence = 1.0
        self.debug_info = {'moving_average': ma_now, 'moving_average_then': ma_then}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.lookback


class MovingAverageAgeComponent(SubStrategyComponent):
    """
    How long the current side of a moving average has lasted, signed, on every bar:

        raw_value = +n while the close (or the fast average) has been above the slow average for the last n bars,
                    -n while it has been below it for the last n bars,

    n counting bar t itself and capped at `max_bars`. The slow average is the SMA of `period` closes; with
    `fast_period` set, the fast SMA of `fast_period` closes is compared with it instead of the close (for example
    50 and 200: the age of a golden or death cross). Signed. A regime measure, not a forecast source: it jumps at the
    cross (from +max_bars to -1). No lag: both averages include bar t's close.
    """

    def __init__(self, name="MovingAverageAge", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 200))
        fp = self.parameters.get("fast_period")
        self.fast_period = int(fp) if fp not in (None, "", 0) else None
        self.max_bars = int(self.parameters.get("max_bars", 120))
        if self.period < 2 or self.max_bars < 1 or (self.fast_period is not None and not 1 <= self.fast_period < self.period):
            raise ValueError("MovingAverageAgeComponent: period >= 2, max_bars >= 1, and 1 <= fast_period < period")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].iloc[-(self.period + self.max_bars):]
        slow = close.rolling(self.period).mean().iloc[-self.max_bars:]
        fast = close.rolling(self.fast_period).mean().iloc[-self.max_bars:] if self.fast_period else close.iloc[-self.max_bars:]
        above = (fast > slow).to_numpy()
        side = above[-1]
        n = 0
        for v in above[::-1]:
            if v != side:
                break
            n += 1
        self._raw_value = float(n if side else -n)
        self.confidence = 1.0
        self.debug_info = {'bars_on_side': n, 'above': bool(side)}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.max_bars


class WeekdayComponent(SubStrategyComponent):
    """
    The coming bar's weekday, as a regime measure, on every bar:

        raw_value = weekday of (timestamp[t] + one bar's spacing), UTC: 0 Monday ... 6 Sunday

    Known at bar t's close: no lookahead. For a regime rule (for example "eq 5": the coming bar is stamped Saturday);
    not a bet in itself.
    """

    def __init__(self, name="Weekday", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        ts = pd.to_datetime(data["timestamp"].iloc[-2:], utc=True)
        self._raw_value = float((ts.iloc[-1] + (ts.iloc[-1] - ts.iloc[-2])).weekday())
        self.confidence = 1.0
        self.debug_info = {'coming_weekday': int(self._raw_value)}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return 2


class DistanceFromHighComponent(SubStrategyComponent):
    """
    The close's percent distance from the extreme of a recent window, on every bar:

        W = the last `period` rows, bar t included (exclude_current 0),
            or rows t-period .. t-1, bar t excluded (exclude_current 1)
        column: "close" with source "close"; with source "high", the bar's extreme on the
                `extreme` side: the `high` column (extreme "high") or the `low` column (extreme "low")
        R = max(column over W) with extreme "high" (default), min(column over W) with extreme "low"
        form "percent" (default):  raw_value = (close[t] - R) / R x 100
        form "proximity":          raw_value = (1 / (1 + D)) ** power,
                                   D = max(0, (R - close[t]) / R x 100)  (extreme "high")
                                   D = max(0, (close[t] - R) / R x 100)  (extreme "low")

    The defaults (extreme "high") give the original output, unchanged. With period 20, source "high",
    exclude_current 1 and extreme "low", the output is
    (close[t] - min(low[t-20..t-1])) / min(low[t-20..t-1]) x 100.

    Range and sign: graded. "high", "percent": 0 to -100 with exclude_current 0; -100 and up, signed,
    with exclude_current 1. "low", "percent": 0 and up with exclude_current 0 (the close is never below
    its own bar's low); -100 and up, signed, with exclude_current 1: negative and larger in size the
    further the close falls below the prior low. "proximity": above 0, up to 1.
    Warm-up: period + exclude_current rows, bar t included.

    NaN: a NaN in the window, a NaN close[t], or an R not above 0 gives NaN. Building the component
    raises for a period below 2, a source other than "close" or "high", an exclude_current other than
    0 or 1, a form other than "percent" or "proximity", a power not above 0, or an extreme other than
    "high" or "low".

    WHY THIS CANNOT LEAK: it reads only the close of the last row (bar t) and the close, high or low of
    the last period + exclude_current rows, all known at bar t's close; no later row is read.
    """

    def __init__(self, name="DistanceFromHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 60))
        if self.period < 2:
            raise ValueError(f"DistanceFromHighComponent: period must be >= 2, got {self.period}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"DistanceFromHighComponent: source must be 'close' or 'high', got {self.source!r}")
        ex = self.parameters.get("exclude_current", 0)
        if ex not in (0, 1):
            raise ValueError(f"DistanceFromHighComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self.form = self.parameters.get("form", "percent")
        if self.form not in ("percent", "proximity"):
            raise ValueError(f"DistanceFromHighComponent: form must be 'percent' or 'proximity', got {self.form!r}")
        self.power = float(self.parameters.get("power", 1.0))
        if not self.power > 0:
            raise ValueError(f"DistanceFromHighComponent: power must be above 0, got {self.power}")
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"DistanceFromHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        col = "close" if self.source == "close" else self.extreme
        values = data[col].astype(float)
        if self.exclude_current:
            win = values.iloc[-(self.period + 1):-1]
        else:
            win = values.iloc[-self.period:]
        c = float(data["close"].astype(float).iloc[-1])
        if win.isna().any() or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        ref = float(win.max()) if self.extreme == "high" else float(win.min())
        if not ref > 0:
            self._raw_value = float("nan")
        elif self.form == "percent":
            self._raw_value = float((c - ref) / ref * 100.0)
        else:
            if self.extreme == "high":
                d = max(0.0, (ref - c) / ref * 100.0)
            else:
                d = max(0.0, (c - ref) / ref * 100.0)
            self._raw_value = float((1.0 / (1.0 + d)) ** self.power)
        self.confidence = 1.0
        self.debug_info = {'reference': ref, 'extreme': self.extreme, 'column': col}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.exclude_current



def trailing_return_stds(owner, r, vol_period: int, count: int) -> list:
    """The std (ddof 1) of each of the last `count` windows of `vol_period` returns, newest first:

        stds[k] = np.std(r[m - k - vol_period : m - k], ddof=1),  k = 0 .. count - 1,  m = len(r)

    Topic 33 (2026-11-20; measured: 82 % of a book whose components average 720 such stds, recomputed on every
    bar). The values of the previous call are reused when this call's returns are the previous call's shifted by one
    (the same values, compared byte for byte): stds[k] for k >= 1 is then the previous stds[k - 1], np.std on the same
    returns. Only stds[0] is computed. Otherwise all are computed. The list is the one the loop gives, value for value.
    `owner` (the component) keeps the previous call's returns and stds.

    WHY THIS CANNOT LEAK: it reads only `r`, which the caller builds from closes at or before bar t; a reused std
    was computed from the same returns.
    """
    m = len(r)
    prev = getattr(owner, "_trailing_stds_memo", None)
    if (prev is not None and prev[1] == (vol_period, count) and len(prev[0]) == m
            and prev[0][1:].tobytes() == r[:-1].tobytes()):
        stds = [float(np.std(r[m - vol_period:m], ddof=1))] + prev[2][:-1]
    else:
        stds = [float(np.std(r[m - k - vol_period:m - k], ddof=1)) for k in range(count)]
    owner._trailing_stds_memo = (np.array(r, dtype=float, copy=True), (vol_period, count), stds)
    return stds


class VolatilityScaledReturnComponent(SubStrategyComponent):
    """
    A past move against the coin's usual move, on every bar:

        e = t - lag                                           (lag 0: bar t itself)
        ret = close[e] / close[e - period] - 1
        s(i) = std (ddof 1) of the vol_period one-bar returns close[j] / close[j-1] - 1, j = i-vol_period+1 .. i
        m = mean(s(e - vol_lookback + 1) .. s(e))             (vol_lookback 1: m = s(e))
        raw_value = ret / (m x sqrt(period)),  0 when m = 0

    The defaults (period 1, vol_period 20, lag 0, vol_lookback 1) give the original output, unchanged.
    With vol_lookback above 1 the base is the average usual move over the lookback. With period 24,
    vol_period 168 and vol_lookback 720 the output equals the 24-bar return in usual moves times
    s(t) / mean of s over the last 720 bars.
    Range: unbounded and signed, like the move: positive after a rise, negative after a fall. Graded.
    Warm-up: max(period + 1, vol_period + vol_lookback) + lag rows, bar t included.
    NaN: a NaN close among those rows gives NaN. A flat base (m = 0, never seen on real bars) gives 0.
    Building the component raises for a period below 1, a vol_period below 2, a lag below 0 or a
    vol_lookback below 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last
    max(period + 1, vol_period + vol_lookback) + lag rows of data, all at or before bar t (the last row).
    """

    def __init__(self, name="VolScaledReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 1))
        if self.period < 1:
            raise ValueError(f"VolatilityScaledReturnComponent: period must be >= 1, got {self.period}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"VolatilityScaledReturnComponent: vol_period must be >= 2, got {self.vol_period}")
        self.lag = int(self.parameters.get("lag", 0))
        if self.lag < 0:
            raise ValueError(f"VolatilityScaledReturnComponent: lag must be >= 0, got {self.lag}")
        self.vol_lookback = int(self.parameters.get("vol_lookback", 1))
        if self.vol_lookback < 1:
            raise ValueError(
                f"VolatilityScaledReturnComponent: vol_lookback must be >= 1, got {self.vol_lookback}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].astype(float).to_numpy()
        n = len(c)
        req = self.get_required_periods()
        used = c[n - req:n - self.lag]
        if np.isnan(used).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        e = n - 1 - self.lag
        ret = c[e] / c[e - self.period] - 1.0
        span = c[e - self.vol_lookback + 1 - self.vol_period:e + 1]   # the closes of the vol_lookback windows
        sds = trailing_return_stds(self, span[1:] / span[:-1] - 1.0, self.vol_period, self.vol_lookback)
        m = float(np.mean(sds))
        if not m > 0:
            self._raw_value = 0.0
        else:
            self._raw_value = float(ret / (m * np.sqrt(self.period)))
        self.confidence = 1.0
        self.debug_info = {'return': float(ret), 'current_std': sds[0], 'mean_std': m}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period + 1, self.vol_period + self.vol_lookback) + self.lag


class BarsSinceHighComponent(SubStrategyComponent):
    """
    How recent the last new closing high is, as a regime measure, on every bar:

        raw_value = max(0, max_bars - k)

    k is the number of bars since the last bar whose close was the highest of its prior `lookback` closes (k = 0 on
    that bar). Graded: `max_bars` on the day of a new high, falling by one each bar after it, 0 once the high is older
    than `max_bars` bars. For a regime rule ("a new high within the last `max_bars` bars"), not a forecast source:
    it jumps from 0 to `max_bars` on the day of a new high. Closes only, no lookahead.
    """

    def __init__(self, name="BarsSinceHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.lookback = int(self.parameters.get("lookback", 20))
        self.max_bars = int(self.parameters.get("max_bars", 20))
        if self.lookback < 2 or self.max_bars < 1:
            raise ValueError("BarsSinceHighComponent: lookback >= 2 and max_bars >= 1")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].iloc[-(self.lookback + self.max_bars + 1):].astype(float).to_numpy()
        n = len(close)
        for k in range(0, self.max_bars + 1):
            i = n - 1 - k
            prior = close[i - self.lookback:i]
            if len(prior) == self.lookback and close[i] > prior.max():
                self._raw_value = float(max(0, self.max_bars - k))
                self.debug_info = {'bars_since_high': k}
                break
        self.confidence = 1.0

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.lookback + self.max_bars + 1


class VolumeRatioComponent(SubStrategyComponent):
    """
    Recent volume against its own longer base, on every bar:

        R = volume[t - short_period + 1 .. t]                             (bar t included)
        short_statistic = "mean" (default): num = mean(R)
        short_statistic = "median":         num = median(R)  (average of the two middle values for an even count)
        W = volume[t - period - exclude_current + 1 .. t - exclude_current]  (the base ends exclude_current bars before t)
            exclude_current = 0 (default): W = volume[t - period + 1 .. t]
            exclude_current = 1:           W = volume[t - period .. t - 1]
            exclude_current = 49, period 120: W = volume[t - 168 .. t - 49]
        statistic = "mean" (default):  den = mean(W)
        statistic = "median":          den = median(W)  (average of the two middle values for an even count)
        form = "ratio" (default):  raw_value = num / den
        form = "centred":          raw_value = num / den - 1
        form = "log":              raw_value = ln(num / den)

    The defaults (exclude_current 0, short_period 1, form "ratio", statistic "mean", short_statistic "mean") give
    volume[t] / mean volume, the original output, unchanged; exclude_current 0 and 1 are the original windows.
    exclude_current above 1 lags the base: with period 120, exclude_current 49 and short_period 48 the output is
    mean(volume[t-47..t]) / mean(volume[t-168..t-49]), falling as recent volume thins against the earlier base.
    With period 72, short_period 72 and short_statistic "median" the output is median / mean of the last 72 volumes
    (0 to 2, nearing 1 as the volume spreads evenly).
    Graded, with no direction. With form "ratio" the value is non-negative and equals 1 when the numerator equals
    the base. With both statistics "mean" and exclude_current 0 it is at most period / short_period. form
    "centred" shifts the value down by 1, and form "log" gives the natural log of the ratio.
    Warm-up: period + exclude_current rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of the rows up to and including bar t (the last row of
    data), over at most the last period + exclude_current rows; a bar's volume is known at that bar's close.

    NaN: a NaN volume in either window, or a base of 0, gives NaN. With form "log", a recent statistic of 0 gives
    NaN (zero volume, never seen on real bars). A missing `volume` column raises.
    Building the component raises for a period below 2, an exclude_current that is not an integer >= 0, a
    short_period below 1 or above period, a form other than "ratio", "centred" or "log", or a statistic or
    short_statistic other than "mean" or "median".
    """

    def __init__(self, name="VolumeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 30))
        if self.period < 2:
            raise ValueError(f"VolumeRatioComponent: period must be >= 2, got {self.period}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        try:
            ex_int = int(ex)
        except (TypeError, ValueError):
            raise ValueError(f"VolumeRatioComponent: exclude_current must be an integer >= 0, got {ex!r}")
        if ex_int != ex or ex_int < 0:
            raise ValueError(f"VolumeRatioComponent: exclude_current must be an integer >= 0, got {ex!r}")
        self.exclude_current = ex_int
        self.short_period = int(self.parameters.get("short_period", 1))
        if self.short_period < 1 or self.short_period > self.period:
            raise ValueError(
                f"VolumeRatioComponent: short_period must be between 1 and period, got {self.short_period}")
        self.form = self.parameters.get("form", "ratio")
        if self.form not in ("ratio", "centred", "log"):
            raise ValueError(f"VolumeRatioComponent: form must be 'ratio', 'centred' or 'log', got {self.form!r}")
        st = self.parameters.get("statistic", "mean")
        if st not in ("mean", "median"):
            raise ValueError(f"VolumeRatioComponent: statistic must be 'mean' or 'median', got {st!r}")
        self.statistic = st
        sst = self.parameters.get("short_statistic", "mean")
        if sst not in ("mean", "median"):
            raise ValueError(f"VolumeRatioComponent: short_statistic must be 'mean' or 'median', got {sst!r}")
        self.short_statistic = sst
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vol = data['volume'].astype(float)
        recent = vol.iloc[-self.short_period:]
        if recent.isna().any():
            num = float("nan")
        elif self.short_statistic == "median":
            num = float(np.median(recent.to_numpy()))
        else:
            num = float(recent.mean(skipna=False))
        ex = self.exclude_current
        start = len(vol) - self.period - ex
        stop = len(vol) - ex
        base = vol.iloc[start:stop]
        if base.isna().any():
            den = float("nan")
        elif self.statistic == "median":
            den = float(np.median(base.to_numpy()))
        else:
            den = float(base.mean(skipna=False))
        if np.isnan(num) or np.isnan(den) or not den > 0:
            self._raw_value = float("nan")
        elif self.form == "log":
            self._raw_value = float(np.log(num / den)) if num > 0 else float("nan")
        else:
            self._raw_value = float(num / den - (1.0 if self.form == "centred" else 0.0))
        self.confidence = 1.0
        self.debug_info = {'recent_volume': num, 'base_volume': den, 'statistic': self.statistic,
                           'short_statistic': self.short_statistic, 'exclude_current': ex}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.exclude_current


class RsiChangeFromPriorLowComponent(SubStrategyComponent):
    """
    The RSI now against the RSI at the earlier lowest close, on every bar:

        s = bar of the lowest close among bars t-lookback .. t-exclude-1 (the most recent such bar on a tie)
        raw_value = RSI(t) - RSI(s)

        RSI(i) = 100 x G / (G + L)   (50 when G + L = 0, no movement at all)
        G, L   = EWM (alpha = 1/rsi_period, adjust=False, seeded with the first value) of the gains max(d, 0) and the
                 losses max(-d, 0) of the rsi_window one-bar close changes d ending at bar i (closes i-rsi_window .. i)

    Range -100 to +100, signed: positive when the RSI now is above the RSI at the earlier closing low (the momentum
    side of a bullish divergence), negative when it is below. Graded in RSI points. It does not test whether the close is
    at or below that low. Warm-up: lookback + rsi_window + 1 rows (131 at the defaults).

    NaN: a NaN close anywhere in the last lookback + rsi_window + 1 rows gives NaN. Nonsensical settings raise at
    construction.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last lookback + rsi_window + 1 rows, the last of
    which is bar t; every RSI is computed from closes at or before its own bar.
    """

    def __init__(self, name="RsiChangeFromPriorLow", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.rsi_period = int(self.parameters.get("rsi_period", 14))
        self.lookback = int(self.parameters.get("lookback", 30))
        self.exclude = int(self.parameters.get("exclude", 3))
        self.rsi_window = int(self.parameters.get("rsi_window", 100))
        if self.rsi_period < 1:
            raise ValueError(f"RsiChangeFromPriorLowComponent: rsi_period must be >= 1, got {self.rsi_period}")
        if self.lookback < 2:
            raise ValueError(f"RsiChangeFromPriorLowComponent: lookback must be >= 2, got {self.lookback}")
        if self.exclude < 0 or self.exclude >= self.lookback:
            raise ValueError(
                f"RsiChangeFromPriorLowComponent: exclude must be in [0, lookback), got {self.exclude}")
        if self.rsi_window < self.rsi_period:
            raise ValueError(
                f"RsiChangeFromPriorLowComponent: rsi_window must be >= rsi_period, got {self.rsi_window}")
        self._raw_value = 0.0

    def _rsi(self, closes, i):
        alpha = 1.0 / self.rsi_period
        seg = closes[i - self.rsi_window:i + 1]
        d = np.diff(seg)
        gains = np.where(d > 0, d, 0.0)
        losses = np.where(d < 0, -d, 0.0)
        g = gains[0]
        l = losses[0]
        for k in range(1, len(d)):
            g = (1.0 - alpha) * g + alpha * gains[k]
            l = (1.0 - alpha) * l + alpha * losses[k]
        if g + l == 0:
            return 50.0
        return 100.0 * g / (g + l)

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        closes = data['close'].iloc[-self.get_required_periods():].astype(float).to_numpy()
        if np.isnan(closes).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        n = len(closes)
        t = n - 1
        s = t - self.lookback
        for i in range(t - self.lookback, t - self.exclude):
            if closes[i] <= closes[s]:
                s = i
        rsi_now = self._rsi(closes, t)
        rsi_low = self._rsi(closes, s)
        self._raw_value = float(rsi_now - rsi_low)
        self.confidence = 1.0
        self.debug_info = {'rsi_now': rsi_now, 'rsi_at_low': rsi_low, 'bars_since_low': t - s,
                           'low_close': float(closes[s])}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.lookback + self.rsi_window + 1


class RangeCompressionRatioComponent(SubStrategyComponent):
    """
    How narrow a short stretch of bars is against a longer base, on every bar.

        exclude_current = 0 (default): short = bars t-short_period+1 .. t,  long = bars t-long_period+1 .. t
        exclude_current = 1:           short = bars t-short_period .. t-1,  long = bars t-long_period .. t-1
        exclude_current = 2:           short = bars t-short_period .. t-1,  long = bars t-long_period+1 .. t
        S = max(high[short]) - min(low[short])
        base = "range" (default):    B = max(high[long]) - min(low[long])
        base = "mean_bar_range":     B = mean(high[i] - low[i] for i in long)
        ratio = S / B
        form = "compression" (default): raw_value = 1 - ratio   (0.0 when B == 0)
        form = "width":                 raw_value = ratio       (1.0 when B == 0)

    Range & sign: base "range": 0 to 1, never negative, no direction ("compression" near 1 when the short band is
    very narrow, 0 when it spans the whole long range; "width" the reverse). base "mean_bar_range": "width" is 0 and
    up, unbounded (the stretch counted in average bar ranges); "compression" is 1 minus that, up to 1, signed,
    rising as the stretch narrows. Graded.
    Warm-up: long_period + 1 rows when exclude_current is 1, else long_period rows (bar t included); the short
    window needs short_period + 1 rows at most, never more than long_period since short_period < long_period.
    exclude_current 0 and 1 and base "range" are the original outputs, unchanged. exclude_current 2 leaves bar t
    out of the stretch only, so bar t's own move cannot widen it, while the base of average bar ranges includes it.

    NaN: a NaN high or low in any row read (long window or short window) gives NaN. A missing column raises.
    Building the component raises for short_period < 1, short_period >= long_period, exclude_current not 0, 1 or 2,
    form other than "compression" or "width", base other than "range" or "mean_bar_range".

    WHY THIS CANNOT LEAK: it reads only the `high` and `low` columns of the last long_period + 1 rows at most of
    data, the last row being bar t; no later row exists in the data it is given.
    """

    def __init__(self, name="RangeCompression", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.short_period = int(self.parameters.get("short_period", 20))
        self.long_period = int(self.parameters.get("long_period", 100))
        if self.short_period < 1:
            raise ValueError(f"RangeCompressionRatioComponent: short_period must be >= 1, got {self.short_period}")
        if self.short_period >= self.long_period:
            raise ValueError(
                f"RangeCompressionRatioComponent: short_period must be < long_period, "
                f"got {self.short_period} and {self.long_period}")
        ex = self.parameters.get("exclude_current", 0)
        if ex not in (0, 1, 2):
            raise ValueError(f"RangeCompressionRatioComponent: exclude_current must be 0, 1 or 2, got {ex!r}")
        self.exclude_current = int(ex)
        self.form = self.parameters.get("form", "compression")
        if self.form not in ("compression", "width"):
            raise ValueError(
                f"RangeCompressionRatioComponent: form must be 'compression' or 'width', got {self.form!r}")
        self.base = self.parameters.get("base", "range")
        if self.base not in ("range", "mean_bar_range"):
            raise ValueError(
                f"RangeCompressionRatioComponent: base must be 'range' or 'mean_bar_range', got {self.base!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        high = data['high'].astype(float)
        low = data['low'].astype(float)
        sp = self.short_period
        lp = self.long_period
        if self.exclude_current == 1:
            lh, ll = high.iloc[-(lp + 1):-1], low.iloc[-(lp + 1):-1]
            sh, sl = high.iloc[-(sp + 1):-1], low.iloc[-(sp + 1):-1]
        elif self.exclude_current == 2:
            lh, ll = high.iloc[-lp:], low.iloc[-lp:]
            sh, sl = high.iloc[-(sp + 1):-1], low.iloc[-(sp + 1):-1]
        else:
            lh, ll = high.iloc[-lp:], low.iloc[-lp:]
            sh, sl = high.iloc[-sp:], low.iloc[-sp:]
        if lh.isna().any() or ll.isna().any() or sh.isna().any() or sl.isna().any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        s_range = float(sh.max() - sl.min())
        if self.base == "mean_bar_range":
            b = float((lh - ll).mean())
        else:
            b = float(lh.max() - ll.min())
        if b == 0:
            self._raw_value = 0.0 if self.form == "compression" else 1.0
        else:
            ratio = s_range / b
            self._raw_value = float(1.0 - ratio) if self.form == "compression" else float(ratio)
        self.confidence = 1.0
        self.debug_info = {'short_range': s_range, 'base': b, 'base_kind': self.base,
                           'exclude_current': self.exclude_current}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.long_period + (1 if self.exclude_current == 1 else 0)


class LowerWickComponent(SubStrategyComponent):
    """
    The bar's lower shadow, against a range base or the price:

        W = min(open[t], close[t]) - low[t]
        relative_to = "range" (default):
            B = mean(high[i] - low[i]) over i = t - exclude_current - base_period + 1 .. t - exclude_current
                exclude_current 0 (default): bars t-base_period+1 .. t, bar t included
                exclude_current 1:           bars t-base_period .. t-1, bar t excluded
            raw_value = W / B, 0.0 when B = 0
            base_period 1, exclude_current 0 (defaults): B = high[t] - low[t], the original output, unchanged
            base_period 20, exclude_current 0: W / mean(high[i] - low[i], i = t-19 .. t)
        relative_to = "close":
            raw_value = W / close[t] x 100 (base_period and exclude_current are not read)

    Range and sign: never negative on real bars; no direction. "range" at the defaults is 0 to 1; with
    base_period above 1 it is 0 and up, at most base_period with exclude_current 0 (the mean includes bar t's
    range), unbounded above with exclude_current 1. "close" is 0 and up. 0 when the bar has no lower shadow,
    growing linearly as the shadow lengthens.
    Warm-up: base_period + exclude_current rows with "range" (1 at the defaults), 1 row with "close".
    NaN: a NaN open, high, low or close on bar t, or a NaN high or low in the base rows, gives NaN. With "close",
    a close[t] not above 0 gives NaN (never on real bars). B = 0 reads 0.0.

    WHY THIS CANNOT LEAK: it reads the open, high, low and close of bar t (the last row of data) and, with
    "range", the high and low of the base rows t-exclude_current-base_period+1 .. t-exclude_current, all at or
    before bar t; no later row exists in data.

    Building the component raises for a relative_to other than "range" or "close", a base_period that is not an
    integer >= 1, or an exclude_current other than 0 or 1.
    """

    def __init__(self, name="LowerWick", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        rt = self.parameters.get("relative_to", "range")
        if rt not in ("range", "close"):
            raise ValueError(f"LowerWickComponent: relative_to must be 'range' or 'close', got {rt!r}")
        self.relative_to = rt
        bp = self.parameters.get("base_period", 1)
        if isinstance(bp, bool):
            raise ValueError(f"LowerWickComponent: base_period must be an integer >= 1, got {bp!r}")
        try:
            bp_int = int(bp)
        except (TypeError, ValueError):
            raise ValueError(f"LowerWickComponent: base_period must be an integer >= 1, got {bp!r}")
        if bp_int != bp or bp_int < 1:
            raise ValueError(f"LowerWickComponent: base_period must be an integer >= 1, got {bp!r}")
        self.base_period = bp_int
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(f"LowerWickComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        o = float(data["open"].iloc[-1])
        h = float(data["high"].iloc[-1])
        lo = float(data["low"].iloc[-1])
        c = float(data["close"].iloc[-1])
        if np.isnan(o) or np.isnan(h) or np.isnan(lo) or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        w = min(o, c) - lo
        if self.relative_to == "close":
            if not c > 0:
                self._raw_value = float("nan")
            else:
                self._raw_value = float(w / c * 100.0)
            self.confidence = 1.0
            self.debug_info = {"wick": w, "close": c}
            return
        n = len(data)
        stop = n - self.exclude_current
        start = stop - self.base_period
        highs = data["high"].iloc[start:stop].astype(float).to_numpy()
        lows = data["low"].iloc[start:stop].astype(float).to_numpy()
        if np.isnan(highs).any() or np.isnan(lows).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        b = float(np.sum(highs - lows)) / self.base_period
        self._raw_value = 0.0 if b == 0 else float(w / b)
        self.confidence = 1.0
        self.debug_info = {"wick": w, "base_range": b, "base_period": self.base_period,
                           "exclude_current": self.exclude_current}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.relative_to == "close":
            return 1
        return self.base_period + self.exclude_current


class CloseLocationInRangeComponent(SubStrategyComponent):
    """
    Where the close of one bar sits inside that bar's range, read lag bars back:

        e = t - lag                  (lag 0, the default: e = t, bar t itself)
        reference = "low" (default): raw_value = (close[e] - low[e]) / (high[e] - low[e])
        reference = "high":          raw_value = (high[e] - close[e]) / (high[e] - low[e])
        raw_value = 0.5 when high[e] == low[e] (either reference)

    With lag 1 and reference "low": (close[t-1] - low[t-1]) / (high[t-1] - low[t-1]), the prior bar's
    close location. lag 0 with either reference is the original output, unchanged.
    Range and sign: 0 to 1 when the close lies inside [low, high] (always on real bars), never negative,
    no direction. "low": 0 at the bar's low, 1 at its high. "high": 0 at the bar's high, 1 at its low.
    Graded and continuous in the close, high and low while the range is above 0.
    Warm-up: lag + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the high, low and close of the single row e = t - lag of the data
    (the row lag rows before the last one, the last one being bar t); no later row is read, and a bar's
    high, low and close are known at that bar's close.

    NaN: a NaN high, low or close on bar e gives NaN. A missing column raises.
    Building the component raises for a reference other than "low" or "high", or a lag that is not an
    integer >= 0.
    """

    def __init__(self, name="CloseLocation", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        ref = self.parameters.get("reference", "low")
        if ref not in ("low", "high"):
            raise ValueError(f"CloseLocationInRangeComponent: reference must be 'low' or 'high', got {ref!r}")
        self.reference = ref
        lag = self.parameters.get("lag", 0)
        if isinstance(lag, bool):
            raise ValueError(f"CloseLocationInRangeComponent: lag must be an integer >= 0, got {lag!r}")
        try:
            lag_int = int(lag)
        except (TypeError, ValueError):
            raise ValueError(f"CloseLocationInRangeComponent: lag must be an integer >= 0, got {lag!r}")
        if lag_int != lag or lag_int < 0:
            raise ValueError(f"CloseLocationInRangeComponent: lag must be an integer >= 0, got {lag!r}")
        self.lag = lag_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        idx = len(data) - 1 - self.lag
        h = float(data['high'].iloc[idx])
        l = float(data['low'].iloc[idx])
        c = float(data['close'].iloc[idx])
        if np.isnan(h) or np.isnan(l) or np.isnan(c):
            value = float("nan")
        else:
            rng = h - l
            if rng == 0:
                value = 0.5
            elif self.reference == "high":
                value = (h - c) / rng
            else:
                value = (c - l) / rng
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'high': h, 'low': l, 'close': c, 'lag': self.lag, 'reference': self.reference}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.lag + 1


class OpenToLowDropComponent(SubStrategyComponent):
    """
    The depth of the bar's intrabar fall below its open, on every bar:

        raw_value = (open[t] - low[t]) / open[t] x 100

    Graded and non-negative on real bars (low <= open): 0 when the bar never traded below its open, larger the
    deeper the fall from the open to the low, at most 100. It carries no direction. The unit is percent of the open.
    Warm-up: 1 row (bar t only).

    WHY THIS CANNOT LEAK: it reads only the `open` and `low` columns of the last row of data, which is bar t. Both
    are known at that bar's close.

    NaN: a NaN open or low at bar t gives NaN. An open that is not above 0, which never happens on real bars, also
    gives NaN. A missing column raises.
    """

    def __init__(self, name="OpenToLowDrop", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        o = float(data['open'].iloc[-1])
        lo = float(data['low'].iloc[-1])
        if np.isnan(o) or np.isnan(lo) or not o > 0:
            self._raw_value = float("nan")
        else:
            self._raw_value = float((o - lo) / o * 100.0)
        self.confidence = 1.0
        self.debug_info = {'open': o, 'low': lo}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return 1


class RsiAboveMidlineShareComponent(SubStrategyComponent):
    """
    How persistently the RSI has held one side of its midline over the last `window` bars:

        raw_value = (number of bars i in t-window+1 .. t on the counted side) / window - 0.5

        counted side: RSI(i) > 50, i.e. G(i) > L(i)   (side = "above", default, today's output)
                      RSI(i) < 50, i.e. G(i) < L(i)   (side = "below")

        RSI(i) = 100 x G / (G + L). G and L are the EWMs (alpha = 1/period, adjust=False, seeded at the first change)
        of the gains max(d, 0) and losses max(-d, 0) of the rsi_window one-bar close changes d ending at bar i
        (closes i-rsi_window .. i). When G + L = 0 the RSI is 50, which is neither above nor below 50.

    Range: -0.5 to +0.5 in steps of 1/window, signed. It is +0.5 when every bar of the window is on the counted side
    and -0.5 when none is. Graded: it grows by 1/window for each further bar on the counted side.
    Warm-up: window + rsi_window rows, bar t included (the oldest RSI needs rsi_window changes, so rsi_window + 1
    closes).

    NaN: a NaN close anywhere in the last window + rsi_window rows gives NaN. A missing `close` column raises.
    These settings raise when the component is built: period < 1, window < 1, rsi_window < period, and a side other
    than "above" or "below".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last window + rsi_window rows of data, the last
    row being bar t. Each RSI(i) uses closes up to bar i <= t.
    """

    def __init__(self, name="RsiMidlineShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 14))
        self.window = int(self.parameters.get("window", 30))
        self.rsi_window = int(self.parameters.get("rsi_window", 100))
        self.side = self.parameters.get("side", "above")
        if self.period < 1:
            raise ValueError(f"RsiAboveMidlineShareComponent: period must be >= 1, got {self.period}")
        if self.window < 1:
            raise ValueError(f"RsiAboveMidlineShareComponent: window must be >= 1, got {self.window}")
        if self.rsi_window < self.period:
            raise ValueError(
                f"RsiAboveMidlineShareComponent: rsi_window must be >= period, got {self.rsi_window} < {self.period}")
        if self.side not in ("above", "below"):
            raise ValueError(f"RsiAboveMidlineShareComponent: side must be 'above' or 'below', got {self.side!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.window + self.rsi_window
        closes = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(closes).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        alpha = 1.0 / self.period
        count = 0
        for j in range(self.window):
            seg = closes[j:j + self.rsi_window + 1]
            diffs = np.diff(seg)
            gains = np.where(diffs > 0, diffs, 0.0)
            losses = np.where(diffs < 0, -diffs, 0.0)
            g = gains[0]
            l = losses[0]
            for k in range(1, len(diffs)):
                g = (1.0 - alpha) * g + alpha * gains[k]
                l = (1.0 - alpha) * l + alpha * losses[k]
            if self.side == "above":
                if g > l:
                    count += 1
            else:
                if g < l:
                    count += 1
        self._raw_value = float(count) / self.window - 0.5
        self.confidence = 1.0
        self.debug_info = {'bars_on_side': count, 'window': self.window, 'side': self.side}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.window + self.rsi_window


class RsiMidlineAgeComponent(SubStrategyComponent):
    """
    How long the RSI has held its side of the midline 50, on every bar:

        RSI(i) = 100 x G(i) / (G(i) + L(i)); G(i), L(i) = EWM (alpha 1/period, adjust=False, seeded at the first
        change) of the gains max(d, 0) and losses max(-d, 0) of the `rsi_window` one-bar close changes d ending at
        bar i. G + L = 0 is RSI 50.
        up(i) = G(i) > L(i)    (RSI > 50; an RSI of exactly 50 counts on the lower side)
        n = length of the run of bars ending at t with the same up/down side as bar t, capped at max_bars
        raw_value = +n if up(t) else -n

    Range: -max_bars .. -1 and +1 .. +max_bars, integers, never 0. Positive on the upper side, negative on the lower
    side. The size grows by one for each further bar on the same side.
    Warm-up: max_bars + rsi_window rows, bar t included.
    NaN: a NaN close anywhere in the last max_bars + rsi_window rows gives NaN. `period` < 1, `max_bars` < 1 or
    `rsi_window` < `period` raises when the component is built. (A `tie_side` setting, added by the components step,
    was removed on 2026-11-17: it changed nothing on real data, rule 2.)

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max_bars + rsi_window rows of data, the last
    being bar t; every RSI it uses ends at a bar i <= t.
    """

    def __init__(self, name="RsiMidlineAge", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 14))
        self.max_bars = int(self.parameters.get("max_bars", 60))
        self.rsi_window = int(self.parameters.get("rsi_window", 100))
        if self.period < 1:
            raise ValueError(f"RsiMidlineAgeComponent: period must be >= 1, got {self.period}")
        if self.max_bars < 1:
            raise ValueError(f"RsiMidlineAgeComponent: max_bars must be >= 1, got {self.max_bars}")
        if self.rsi_window < self.period:
            raise ValueError(f"RsiMidlineAgeComponent: rsi_window must be >= period, got {self.rsi_window}")
        self._raw_value = 0.0

    def _up(self, closes: np.ndarray) -> bool:
        d = np.diff(closes)
        gains = np.where(d > 0, d, 0.0)
        losses = np.where(d < 0, -d, 0.0)
        a = 1.0 / self.period
        g = float(gains[0])
        l = float(losses[0])
        for k in range(1, len(d)):
            g = (1.0 - a) * g + a * float(gains[k])
            l = (1.0 - a) * l + a * float(losses[k])
        return g > l

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-need:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        sides = []
        for j in range(self.max_bars):
            end = len(c) - j
            sides.append(self._up(c[end - self.rsi_window - 1:end]))
        side = sides[0]
        n = 1
        while n < self.max_bars and sides[n] == side:
            n += 1
        self._raw_value = float(n if side else -n)
        self.confidence = 1.0
        self.debug_info = {'up': bool(side), 'run': n}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.max_bars + self.rsi_window


class HighProximityMomentumComponent(SubStrategyComponent):
    """
    A return weighted by how close the close is to its recent high, on every bar:

        H[t]  = max(close[t - period + 1 .. t])                      (bar t included)
        R     = (close[t] - close[t - return_period]) / close[t - return_period] x 100
        proximity "convex" (default): W = (1 / (1 + D)) ^ power,  D = (H[t] - close[t]) / H[t] x 100
        proximity "ratio":            W = (close[t] / H[t]) ^ power
        raw_value = W x R

    Range and sign: unbounded and signed, with the same sign as R. Since 0 < W <= 1 for positive closes, its size
    is at most |R|. It equals R at a new high and shrinks the further the close sits below the high. Graded.
    Warm-up: max(period, return_period + 1) rows, bar t included.
    NaN: a NaN close in the last period rows or at close[t - return_period] gives NaN. A highest close or base
    close not above 0 also gives NaN.
    Building the component raises for a period below 2, a power not above 0, a return_period below 1, or a
    proximity other than "convex" or "ratio".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the rows up to and including bar t (the last row of
    data): the last period closes and the close return_period rows before bar t.
    """

    def __init__(self, name="HighProximityMomentum", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 365))
        if self.period < 2:
            raise ValueError(f"HighProximityMomentumComponent: period must be >= 2, got {self.period}")
        self.power = float(self.parameters.get("power", 2.0))
        if not self.power > 0:
            raise ValueError(f"HighProximityMomentumComponent: power must be > 0, got {self.power}")
        self.return_period = int(self.parameters.get("return_period", 30))
        if self.return_period < 1:
            raise ValueError(
                f"HighProximityMomentumComponent: return_period must be >= 1, got {self.return_period}")
        self.proximity = self.parameters.get("proximity", "convex")
        if self.proximity not in ("convex", "ratio"):
            raise ValueError(
                f"HighProximityMomentumComponent: proximity must be 'convex' or 'ratio', got {self.proximity!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].astype(float).to_numpy()
        win = c[-self.period:]
        base = float(c[-(self.return_period + 1)])
        ct = float(c[-1])
        self.confidence = 1.0
        if np.isnan(win).any() or np.isnan(base) or np.isnan(ct):
            self._raw_value = float("nan")
            return
        h = float(np.max(win))
        if not h > 0 or not base > 0:
            self._raw_value = float("nan")
            return
        if self.proximity == "convex":
            d = (h - ct) / h * 100.0
            w = float(np.power(1.0 / (1.0 + d), self.power))
        else:
            w = float(np.power(ct / h, self.power))
        ret = (ct - base) / base * 100.0
        self._raw_value = float(w * ret)
        self.debug_info = {'high': h, 'weight': w, 'return_pct': ret}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.period, self.return_period + 1)


class HighProximityVolatilityRatioComponent(SubStrategyComponent):
    """
    Closeness to the high close, times how calm current volatility is against its past:

        H    = max(close[t - period + 1 .. t])
        P    = 100 + (close[t] - H) / H x 100
        r(j) = close[j] / close[j - 1] - 1
        s(i) = std (ddof 1) of r(i - vol_period + 1 .. i)
        R    = mean(s(t - vol_lookback + 1 .. t)) / s(t)
        raw_value = P x R

    Graded, non-negative, unbounded above, no direction. P is 100 at a new high and lower the deeper the close
    sits below it. R is above 1 when today's volatility is below its past mean.
    Warm-up: max(period, vol_lookback + vol_period) rows, bar t included (385 at the defaults).

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, vol_lookback + vol_period)
    rows of data, the last row being bar t; a close is known at its bar's close.

    NaN: a NaN close in those rows gives NaN, and so do an H not above 0 or a current std s(t) of 0.
    Building the component raises for period < 2, vol_period < 2 or vol_lookback < 1.
    """

    def __init__(self, name="HighProximityVolRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 365))
        if self.period < 2:
            raise ValueError(f"HighProximityVolatilityRatioComponent: period must be >= 2, got {self.period}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"HighProximityVolatilityRatioComponent: vol_period must be >= 2, got {self.vol_period}")
        self.vol_lookback = int(self.parameters.get("vol_lookback", 365))
        if self.vol_lookback < 1:
            raise ValueError(
                f"HighProximityVolatilityRatioComponent: vol_lookback must be >= 1, got {self.vol_lookback}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        high = float(np.max(c[-self.period:]))
        last = float(c[-1])
        if not high > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        prox = 100.0 + (last - high) / high * 100.0
        rets = c[1:] / c[:-1] - 1.0
        stds = pd.Series(rets).rolling(self.vol_period).std(ddof=1).to_numpy()[-self.vol_lookback:]
        s_now = float(stds[-1])
        mean_s = float(np.mean(stds))
        if np.isnan(s_now) or np.isnan(mean_s) or not s_now > 0:
            self._raw_value = float("nan")
        else:
            self._raw_value = float(prox * mean_s / s_now)
        self.confidence = 1.0
        self.debug_info = {'proximity': prox, 'std_now': s_now, 'std_mean': mean_s}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.period, self.vol_lookback + self.vol_period)


class VolatilityRankedFallComponent(SubStrategyComponent):
    """
    Today's fall in usual moves, weighted by how high volatility stands against its recent past:

        r(j)  = close[j] / close[j-1] - 1
        s(i)  = std (ddof 1) of r(i - vol_period + 1 .. i)
        fall  = max(0, -r(t) / s(t))
        rank  = (number of i in t - lookback + 1 .. t with s(i) <= s(t)) / lookback
        raw_value = fall x rank

    Range and sign: 0 and up, unbounded above, never negative. It is 0 on an up or flat bar. On a down bar it
    grows with the depth of the fall measured in usual moves, and with the rank of today's volatility. The rank
    is above 0 (s(t) counts itself) and at most 1. Graded, one-sided, no short side.
    Warm-up: lookback + vol_period rows, bar t included.
    NaN: a NaN close anywhere in the last lookback + vol_period rows gives NaN. A current std s(t) that is not
    above 0 also gives NaN (20 equal returns, never seen on real bars).
    Building the component raises for a vol_period below 2 or a lookback below 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last lookback + vol_period rows of data, which
    end at bar t (the last row); every return and every std uses closes at or before bar t.
    """

    def __init__(self, name="VolRankedFall", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"VolatilityRankedFallComponent: vol_period must be >= 2, got {self.vol_period}")
        self.lookback = int(self.parameters.get("lookback", 120))
        if self.lookback < 1:
            raise ValueError(f"VolatilityRankedFallComponent: lookback must be >= 1, got {self.lookback}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).iloc[-n:].to_numpy()
        self.confidence = 1.0
        if np.isnan(c).any():
            self._raw_value = float("nan")
            return
        r = c[1:] / c[:-1] - 1.0
        stds = trailing_return_stds(self, r, self.vol_period, self.lookback)[::-1]   # oldest first
        s_t = stds[-1]
        if not s_t > 0:
            self._raw_value = float("nan")
            return
        rank = sum(1 for x in stds if x <= s_t) / float(self.lookback)
        fall = max(0.0, -float(r[-1]) / s_t)
        self._raw_value = float(fall * rank)
        self.debug_info = {'return': float(r[-1]), 'std': s_t, 'fall': fall, 'rank': rank}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.lookback + self.vol_period


class VolumeWeightedScaledReturnComponent(SubStrategyComponent):
    """
    The bar's return in usual moves, weighted by the bar's volume against its average, on every bar:

        r(j)  = close[j] / close[j-1] - 1
        s     = std (ddof 1) of r(t - vol_period + 1) .. r(t)              (bar t's return included)
        z     = r(t) / s        (0 when s = 0)
        v     = volume[t] / mean(volume[t - volume_period + 1 .. t])       (bar t included)
        raw_value = z x v

    Graded, signed, unbounded: positive after a rise, negative after a fall. The size grows with the size of
    the move in the coin's usual moves and with how heavy the bar's volume was against its average. v is above
    0 and at most volume_period. The fall-positive reading is its mirror, given exactly by the `negate` step.
    Warm-up: max(vol_period + 1, volume_period) rows, bar t included.

    NaN: a NaN close in the last vol_period + 1 rows, or a NaN volume in the last volume_period rows, gives NaN.
    A mean volume not above 0 gives NaN (never seen on real bars). A flat return window (s = 0, never seen on
    real bars) gives 0. Building the component raises for a vol_period below 2 or a volume_period below 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last vol_period + 1 rows and the `volume`
    column of the last volume_period rows of data, all up to and including bar t (the last row). A bar's close
    and volume are known at that bar's close.
    """

    def __init__(self, name="VolumeWeightedScaledReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"VolumeWeightedScaledReturnComponent: vol_period must be >= 2, got {self.vol_period}")
        self.volume_period = int(self.parameters.get("volume_period", 30))
        if self.volume_period < 2:
            raise ValueError(
                f"VolumeWeightedScaledReturnComponent: volume_period must be >= 2, got {self.volume_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float).iloc[-(self.vol_period + 1):].to_numpy()
        vol = data['volume'].astype(float).iloc[-self.volume_period:].to_numpy()
        if np.isnan(close).any() or np.isnan(vol).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = close[1:] / close[:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        den = float(vol.mean())
        if not den > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        ratio = float(vol[-1] / den)
        z = 0.0 if s == 0 else float(rets[-1] / s)
        self._raw_value = float(z * ratio)
        self.confidence = 1.0
        self.debug_info = {'scaled_return': z, 'volume_ratio': ratio, 'return_std': s}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.vol_period + 1, self.volume_period)


class FallCloseLocationComponent(SubStrategyComponent):
    """
    A one-day move to one side, scaled by a usual size, times where bar t closed in its range:

        side = "down" (default): move = max(0, -(close[t] / close[t-1] - 1))   ("std")
                                 move = max(0, close[t-1] - close[t])           ("mean_bar_range")
                                 loc  = (high[t] - close[t]) / (high[t] - low[t])
        side = "up":             move = max(0, close[t] / close[t-1] - 1)       ("std")
                                 move = max(0, close[t] - close[t-1])           ("mean_bar_range")
                                 loc  = (close[t] - low[t]) / (high[t] - low[t])
        loc = 0.5 when high[t] = low[t] (either side)

        base = "std" (default):     F = move / s, where s = std (ddof 1) of the vol_period one-bar returns
                                    close[j] / close[j-1] - 1, j = t-exclude_current-vol_period+1 .. t-exclude_current.
                                    F = 0 when s = 0.
        base = "mean_bar_range":    F = move / B, where B = mean(high[i] - low[i]) over
                                    i = t-exclude_current-vol_period+1 .. t-exclude_current.
                                    F = 0 when B = 0.
        raw_value = F x loc

    side "down", with every base and exclude_current, is the original output, unchanged. side "up" is the
    rise-side mirror: with vol_period 30, base "std", exclude_current 0 the output is
    max(0, (close[t] / close[t-1] - 1) / s30) x (close[t] - low[t]) / (high[t] - low[t]).

    Range: 0 and up, unbounded above, never negative, no direction. The value is 0 on bars that did not close to
    the counted side, and it grows with the move and as the close nears the extreme on that side.

    Warm-up: vol_period + 1 + exclude_current rows with "std"; max(vol_period + exclude_current, 2) rows with
    "mean_bar_range"; bar t included.

    NaN: a NaN in any value read gives NaN. With "std", a close not above 0 among the return bases or at
    close[t-1] gives NaN (never on real bars). s = 0 or B = 0 gives 0.0.
    Building the component raises for a vol_period below 1 (below 2 with "std"), a base other than "std" or
    "mean_bar_range", an exclude_current other than 0 or 1, or a side other than "down" or "up".

    WHY THIS CANNOT LEAK: it reads only the close, high and low of the rows up to and including bar t (the last
    row of data): close[t], close[t-1], high[t], low[t], and the base rows ending at bar t-exclude_current. Every
    one of these values is known at bar t's close.
    """

    def __init__(self, name="FallCloseLocation", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 60))
        self.base = self.parameters.get("base", "std")
        if self.base not in ("std", "mean_bar_range"):
            raise ValueError(f"FallCloseLocationComponent: base must be 'std' or 'mean_bar_range', got {self.base!r}")
        if self.vol_period < 1:
            raise ValueError(f"FallCloseLocationComponent: vol_period must be >= 1, got {self.vol_period}")
        if self.base == "std" and self.vol_period < 2:
            raise ValueError(f"FallCloseLocationComponent: vol_period must be >= 2 with base 'std', got {self.vol_period}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool) or ex not in (0, 1):
            raise ValueError(f"FallCloseLocationComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self.side = self.parameters.get("side", "down")
        if self.side not in ("down", "up"):
            raise ValueError(f"FallCloseLocationComponent: side must be 'down' or 'up', got {self.side!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float).to_numpy()
        high = data['high'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        n = len(close)
        vp = self.vol_period
        ex = self.exclude_current
        c_t = close[n - 1]
        c_p = close[n - 2]
        h_t = high[n - 1]
        l_t = low[n - 1]
        if np.isnan(c_t) or np.isnan(c_p) or np.isnan(h_t) or np.isnan(l_t):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if self.base == "std":
            cw = close[n - 1 - ex - vp: n - ex]
            if np.isnan(cw).any() or not (cw[:-1] > 0).all() or not c_p > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            rets = cw[1:] / cw[:-1] - 1.0
            s = float(np.std(rets, ddof=1))
            r_t = c_t / c_p - 1.0
            move = max(0.0, r_t) if self.side == "up" else max(0.0, -r_t)
            factor = move / s if s > 0 else 0.0
            scale = s
        else:
            hw = high[n - ex - vp: n - ex]
            lw = low[n - ex - vp: n - ex]
            if np.isnan(hw).any() or np.isnan(lw).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            b = float(np.mean(hw - lw))
            d = c_t - c_p
            move = max(0.0, d) if self.side == "up" else max(0.0, -d)
            factor = move / b if b > 0 else 0.0
            scale = b
        rng = h_t - l_t
        if rng == 0:
            loc = 0.5
        elif self.side == "up":
            loc = (c_t - l_t) / rng
        else:
            loc = (h_t - c_t) / rng
        self._raw_value = float(factor * loc)
        self.confidence = 1.0
        self.debug_info = {'move_factor': factor, 'location': loc, 'scale': scale,
                           'base': self.base, 'side': self.side, 'exclude_current': ex}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        if self.base == "std":
            return self.vol_period + 1 + self.exclude_current
        return max(self.vol_period + self.exclude_current, 2)


class StallUnderHighCountComponent(SubStrategyComponent):
    """
    How many of the last `window` bars closed just under their prior high:

        H(i) = max(close[i - period] .. close[i - 1])          (bar i excluded)
        stall(i) = 1 if close[i] < H(i) and (H(i) - close[i]) / H(i) x 100 <= band, else 0
        raw_value = sum of stall(i) for i = t - window + 1 .. t

    Range: 0 to window (integers), never negative, no direction. 0 when no bar of the window sat in the band
    under its prior high, window when every bar did. A bar at or above its prior high (a new closing high) is
    not counted, and neither is a bar more than `band` percent below it.
    Warm-up: window + period rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last window + period rows of data, the last
    of which is bar t; each H(i) uses the closes strictly before bar i, and i <= t.

    NaN: a NaN close anywhere in the last window + period rows gives NaN; an H(i) not above 0 gives NaN (never on
    real bars). A missing `close` column raises.
    Building the component raises for a window below 1, a period below 2, or a band not above 0.
    """

    def __init__(self, name="StallUnderHighCount", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 60))
        if self.window < 1:
            raise ValueError(f"StallUnderHighCountComponent: window must be >= 1, got {self.window}")
        self.period = int(self.parameters.get("period", 365))
        if self.period < 2:
            raise ValueError(f"StallUnderHighCountComponent: period must be >= 2, got {self.period}")
        self.band = float(self.parameters.get("band", 10.0))
        if not self.band > 0:
            raise ValueError(f"StallUnderHighCountComponent: band must be above 0, got {self.band}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        count = 0
        for k in range(self.window):
            idx = self.period + k
            h = float(np.max(c[k:idx]))
            if not h > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            x = float(c[idx])
            if x < h and (h - x) / h * 100.0 <= self.band:
                count += 1
        self._raw_value = float(count)
        self.confidence = 1.0
        self.debug_info = {'stall_count': count, 'band': self.band}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.window + self.period


class VolatilityRatioToAverageComponent(SubStrategyComponent):
    """
    The current return volatility against its own recent average, on every bar:

        r[j]  = close[j] / close[j-1] - 1
        s(i)  = std (ddof 1) of r[i - vol_period + 1 .. i]       (vol_period returns ending at bar i, r[i] included)
        raw_value = s(t) / mean(s(t - vol_lookback + 1) .. s(t))

    Range: 0 and up, at most vol_lookback (the mean includes s(t)), never negative. There is no direction. The value is
    1 when the current volatility equals its mean over the lookback, above 1 when it is higher and below 1 when it is
    lower. It is graded: it grows continuously with the current volatility.
    Warm-up: vol_lookback + vol_period rows, bar t included (80 at the defaults).

    NaN: a NaN close anywhere in the last vol_lookback + vol_period rows gives NaN. A mean of s equal to 0 (every
    return window flat, never seen on real bars) gives NaN. A missing `close` column raises.
    Building the component raises for a vol_period below 2 or a vol_lookback below 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last vol_lookback + vol_period rows of data, the last
    of which is bar t; a bar's close is known at that bar's close.
    """

    def __init__(self, name="VolRatioToAvg", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"VolatilityRatioToAverageComponent: vol_period must be >= 2, got {self.vol_period}")
        self.vol_lookback = int(self.parameters.get("vol_lookback", 60))
        if self.vol_lookback < 1:
            raise ValueError(f"VolatilityRatioToAverageComponent: vol_lookback must be >= 1, got {self.vol_lookback}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = c[1:] / c[:-1] - 1.0
        stds = trailing_return_stds(self, r, self.vol_period, self.vol_lookback)
        s_t = stds[0]
        avg = float(np.mean(stds))
        if np.isnan(s_t) or np.isnan(avg) or not avg > 0:
            self._raw_value = float("nan")
        else:
            self._raw_value = float(s_t / avg)
        self.confidence = 1.0
        self.debug_info = {'current_std': s_t, 'mean_std': avg}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.vol_lookback + self.vol_period


class RankWeightedScaledMoveComponent(SubStrategyComponent):
    """
    The day's move against the coin's mean absolute move, weighted by how low today's volatility ranks:

        r(j)  = close[j] / close[j-1] - 1
        m     = mean(abs(r(j))) over j = t-abs_period+1 .. t
        s(i)  = std (ddof 1) of r(i-vol_period+1) .. r(i)
        rank  = (number of i in t-lookback+1 .. t with s(i) <= s(t)) / lookback
        raw_value = r(t) / m x (1 - rank)        (r(t) / m taken as 0 when m = 0)

    Range and sign: signed like the day's move. Its size is at most abs_period x (1 - 1/lookback), because
    |r(t)| <= abs_period x m and the rank counts s(t) itself. It grows with the move in mean absolute moves and as
    the volatility rank falls; it tends to 0 when today's volatility ranks highest. Graded.
    Warm-up: max(lookback + vol_period, abs_period + 1) rows, bar t included (120 at the defaults).
    NaN: a NaN close in those rows gives NaN. A flat window (m = 0, never seen on real bars) gives 0.
    Building the component raises for abs_period < 1, vol_period < 2 or lookback < 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(lookback + vol_period, abs_period + 1)
    rows of data, the last row being bar t; every return used ends at or before bar t.
    """

    def __init__(self, name="RankWeightedScaledMove", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.abs_period = int(self.parameters.get("abs_period", 60))
        if self.abs_period < 1:
            raise ValueError(f"RankWeightedScaledMoveComponent: abs_period must be >= 1, got {self.abs_period}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"RankWeightedScaledMoveComponent: vol_period must be >= 2, got {self.vol_period}")
        self.lookback = int(self.parameters.get("lookback", 100))
        if self.lookback < 2:
            raise ValueError(f"RankWeightedScaledMoveComponent: lookback must be >= 2, got {self.lookback}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).iloc[-n:].to_numpy()
        self.confidence = 1.0
        if np.isnan(c).any():
            self._raw_value = float("nan")
            return
        r = c[1:] / c[:-1] - 1.0
        if np.isnan(r).any() or np.isinf(r).any():
            self._raw_value = float("nan")
            return
        r_t = float(r[-1])
        m = float(np.mean(np.abs(r[-self.abs_period:])))
        move = 0.0 if m == 0 else r_t / m
        stds = trailing_return_stds(self, r, self.vol_period, self.lookback)
        s_t = stds[0]
        rank = float(sum(1 for s in stds if s <= s_t)) / self.lookback
        self._raw_value = float(move * (1.0 - rank))
        self.debug_info = {'move_in_mean_abs': move, 'mean_abs_return': m, 'std_t': s_t, 'vol_rank': rank}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.lookback + self.vol_period, self.abs_period + 1)


class RiseBeyondLargestMovesComponent(SubStrategyComponent):
    """
    The part of a window's log rise that its k largest up-bars do not account for, on every bar:

        R = ln(close[t]) - ln(close[t - period])                      (the period-bar log return)
        r_j = ln(close[j]) - ln(close[j - 1]),  j = t - period + 1 .. t
        T = sum of the k largest positive r_j (all positive r_j if fewer than k are positive; 0 if none)
        raw_value = max(0, R - T)

    This is the same value as max(R, 0) x (1 - min(T / R, 1)) for R > 0, and 0 for R <= 0, because T >= 0.
    Graded, no direction: 0 and up, never negative, at most R. It is 0 when the window did not rise or when
    its k biggest up-bars carry all of the rise. It grows as the rise gets larger and less of it sits in those bars.
    Units: natural-log return.
    Warm-up: period + 1 rows, bar t included.

    NaN: a NaN close in the last period + 1 rows gives NaN. A close that is not above 0 there gives NaN
    (never seen on real bars). A missing `close` column raises.
    Building the component raises for a period below 2, a k below 1, or a k of period or more (with every bar
    counted, T >= R and the output would be 0 on every bar).

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data, bar t (the last
    row) included. No later row exists in the data it is given.
    """

    def __init__(self, name="RiseBeyondLargestMoves", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 72))
        if self.period < 2:
            raise ValueError(f"RiseBeyondLargestMovesComponent: period must be >= 2, got {self.period}")
        self.k = int(self.parameters.get("k", 3))
        if self.k < 1 or self.k >= self.period:
            raise ValueError(
                f"RiseBeyondLargestMovesComponent: k must be between 1 and period - 1, got {self.k}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].astype(float).to_numpy()[-(self.period + 1):]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        logc = np.log(c)
        lr = np.diff(logc)
        total_rise = float(logc[-1] - logc[0])
        pos = np.sort(lr[lr > 0])[::-1][:self.k]
        top = float(pos.sum()) if pos.size else 0.0
        self._raw_value = float(max(0.0, total_rise - top))
        self.confidence = 1.0
        self.debug_info = {'log_rise': total_rise, 'top_k_up_sum': top}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1


class LossShareBeyondLargestComponent(SubStrategyComponent):
    """
    Share of a window's summed one-bar losses not carried by its k largest losses, signed by the window's net return:

        r[j] = close[j] / close[j-1] - 1,                 j = t-period+1 .. t
        losses = { -r[j] : r[j] < 0 }
        L = sum(losses)
        T = sum of the k largest losses (all of them if there are k or fewer)
        S = 1 - T / L    (S = 0 when there are k or fewer losses, which includes L = 0)
        raw_value = sign(close[t] / close[t-period] - 1) x S

    Range: -1 to +1, exclusive. The value is negative over a net fall, positive over a net rise and 0 when the net
    return is 0. Its size is 0 when the k biggest losing bars carry all the losses. It grows towards 1 as the
    losses spread over many small bars.
    Graded: S is continuous in the closes. The sign flips where the net return crosses 0.
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN close in the last period + 1 rows gives NaN. A close not above 0 there also gives NaN (never on
    real bars).
    Building the component raises for period < 2, k < 1, or k >= period (every return counted: always 0).

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data, which end at bar t
    (the last row); a bar's close is known at that bar's close.
    """

    def __init__(self, name="LossShareBeyondLargest", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 72))
        if self.period < 2:
            raise ValueError(f"LossShareBeyondLargestComponent: period must be >= 2, got {self.period}")
        self.k = int(self.parameters.get("k", 3))
        if self.k < 1:
            raise ValueError(f"LossShareBeyondLargestComponent: k must be >= 1, got {self.k}")
        if self.k >= self.period:
            raise ValueError(
                f"LossShareBeyondLargestComponent: k must be below period, got k={self.k}, period={self.period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data["close"].astype(float).to_numpy()[-(self.period + 1):]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = c[1:] / c[:-1] - 1.0
        losses = -r[r < 0]
        if len(losses) <= self.k:
            share = 0.0
        else:
            total = float(losses.sum())
            top = float(np.sort(losses)[::-1][:self.k].sum())
            share = max(0.0, 1.0 - top / total) if total > 0 else 0.0
        net = c[-1] / c[0] - 1.0
        self._raw_value = float(np.sign(net) * share)
        self.confidence = 1.0
        self.debug_info = {"loss_count": int(len(losses)), "share": share, "net_return": float(net)}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class TopGainsShareOfRiseComponent(SubStrategyComponent):
    """
    How much of the window's net rise its few largest up-bars carry, on every bar:

        R = close[t] / close[t - period] - 1                       (net simple rise)
        r[j] = close[j] / close[j - 1] - 1,  j = t - period + 1 .. t
        T = sum of the k largest r[j] > 0 (all the positive ones if there are fewer than k)
        share = min(T / R, 1) if R > 0 else 0
        form = "share" (default): raw_value = share
        form = "residual":        raw_value = 1 - share if R > 0 else 0

    The default "share" is the original output, unchanged. It runs 0 to 1, never negative, with no direction.
    It is near 0 for a grind of many small up-bars, 1 when the k largest up-bars carry the whole rise or more,
    and 0 when the window did not rise.
    "residual" runs 0 to below 1, never negative, with no direction. A rise needs at least one positive
    return, so T > 0. It is 0 when the window did not rise or when the top k up-bars carry the whole rise, and
    it grows towards 1 as the rise is spread over many small up-bars. It is continuous in the closes,
    including where R crosses 0.
    Warm-up: period + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data, bar t (the
    last row) included; a bar's close is known at that bar's close.

    NaN: a NaN close in the last period + 1 rows gives NaN. A close not above 0 there gives NaN (never on real
    bars). A missing `close` column raises.
    Building the component raises for a period below 2, a k below 1, a k >= period, or a form other than
    "share" or "residual".
    """

    def __init__(self, name="TopGainsShareOfRise", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 72))
        if self.period < 2:
            raise ValueError(f"TopGainsShareOfRiseComponent: period must be >= 2, got {self.period}")
        self.k = int(self.parameters.get("k", 3))
        if self.k < 1:
            raise ValueError(f"TopGainsShareOfRiseComponent: k must be >= 1, got {self.k}")
        if self.k >= self.period:
            raise ValueError(
                f"TopGainsShareOfRiseComponent: k must be below period, got k={self.k}, period={self.period}")
        self.form = self.parameters.get("form", "share")
        if self.form not in ("share", "residual"):
            raise ValueError(
                f"TopGainsShareOfRiseComponent: form must be 'share' or 'residual', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].astype(float).to_numpy()[-(self.period + 1):]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rise = float(c[-1] / c[0] - 1.0)
        rets = c[1:] / c[:-1] - 1.0
        pos = np.sort(rets[rets > 0])[::-1][:self.k]
        top = float(pos.sum()) if pos.size else 0.0
        if rise > 0:
            share = min(top / rise, 1.0)
            value = share if self.form == "share" else 1.0 - share
        else:
            share = 0.0
            value = 0.0
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'net_rise': rise, 'top_gains': top, 'share': share, 'form': self.form}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1


class TopLossesShareOfFallComponent(SubStrategyComponent):
    """
    How much of the window's net fall its k largest one-bar losses make up, on every bar:

        F = close[t - period] - close[t]                                (the net fall, price units)
        losses = close[j-1] - close[j] for j = t-period+1 .. t where that change is > 0
        T = sum of the k largest losses (all of them if there are fewer than k)
        form = "share" (default):  raw_value = T / F                          if F > 0, else 0.0
        form = "weighted":         raw_value = (T / F) * (F / close[t-period] * 100)   if F > 0, else 0.0

    Graded, never negative, no direction (a long-only rebound reading). "share" is near k / period for a fall
    spread evenly over many bars. It reaches 1 or more when a few bars carry the whole fall, or when gains offset
    part of it. It is 0 when the window did not fall, and it grows without bound as a falling window's net fall
    nears 0. "weighted" adds the size of the fall: it is the top losses as a percent of the window's first close.
    Warm-up: period + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data (bars t-period .. t),
    the last row being bar t; each close is known at its bar's close.

    NaN: a NaN close in the last period + 1 rows gives NaN. With "weighted", a close[t-period] not above 0 gives NaN
    (never on real bars). A missing `close` column raises.
    Building the component raises for a period below 2, a k below 1, or a form other than "share" or "weighted".
    """

    def __init__(self, name="TopLossesShareOfFall", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 72))
        if self.period < 2:
            raise ValueError(f"TopLossesShareOfFallComponent: period must be >= 2, got {self.period}")
        self.k = int(self.parameters.get("k", 3))
        if self.k < 1:
            raise ValueError(f"TopLossesShareOfFallComponent: k must be >= 1, got {self.k}")
        self.form = self.parameters.get("form", "share")
        if self.form not in ("share", "weighted"):
            raise ValueError(f"TopLossesShareOfFallComponent: form must be 'share' or 'weighted', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].astype(float).to_numpy()[-(self.period + 1):]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        fall = float(c[0] - c[-1])
        if not fall > 0:
            self._raw_value = 0.0
            self.confidence = 1.0
            self.debug_info = {'net_fall': fall, 'top_losses': 0.0}
            return
        d = np.diff(c)
        losses = -d[d < 0]
        top = float(np.sort(losses)[::-1][:self.k].sum())
        share = top / fall
        if self.form == "weighted":
            if not c[0] > 0:
                self._raw_value = float("nan")
            else:
                self._raw_value = float(share * (fall / c[0] * 100.0))
        else:
            self._raw_value = float(share)
        self.confidence = 1.0
        self.debug_info = {'net_fall': fall, 'top_losses': top, 'share': share}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1


class TopVolumesShareComponent(SubStrategyComponent):
    """
    Share of the window's volume carried by its heaviest bars, on every bar:

        W = volume[t - period + 1 .. t]                     (bar t included)
        T = sum of the top_k largest values of W
        raw_value = T / sum(W)

    Range: top_k / period (every bar the same volume) up to 1 (all the volume in top_k bars); never negative;
    no direction. Graded: continuous in the volumes, growing as the volume bunches into a few bars.
    Warm-up: period rows, bar t included.

    NaN: a NaN volume anywhere in W gives NaN; a sum(W) not above 0 gives NaN (never on real bars, whose volume
    is positive). A missing `volume` column raises.
    Building the component raises for period < 2, top_k < 1, or top_k >= period.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of the last `period` rows of data, the last row being
    bar t; a bar's volume is known at that bar's close.
    """

    def __init__(self, name="TopVolumesShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 72))
        if self.period < 2:
            raise ValueError(f"TopVolumesShareComponent: period must be >= 2, got {self.period}")
        self.top_k = int(self.parameters.get("top_k", 3))
        if self.top_k < 1:
            raise ValueError(f"TopVolumesShareComponent: top_k must be >= 1, got {self.top_k}")
        if self.top_k >= self.period:
            raise ValueError(
                f"TopVolumesShareComponent: top_k must be below period, got top_k={self.top_k}, "
                f"period={self.period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        w = data['volume'].astype(float).iloc[-self.period:].to_numpy()
        if np.isnan(w).any():
            self._raw_value = float("nan")
        else:
            total = float(np.sum(w))
            if not total > 0:
                self._raw_value = float("nan")
            else:
                top = float(np.sum(np.sort(w)[-self.top_k:]))
                self._raw_value = float(top / total)
                self.debug_info = {'top_volume_sum': top, 'total_volume': total}
        self.confidence = 1.0

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period


class HoursToSettlementComponent(SubStrategyComponent):
    """
    The hours from the coming bar's start to the next funding settlement (00:00, 08:00, 16:00 UTC):

        spacing = timestamp[t] - timestamp[t-1]
        coming  = timestamp[t] + spacing                (the start of the coming bar)
        h       = UTC hour of coming
        raw_value = 8 - (h mod 8)

    Range: 1 to 8, integers, never negative, with no direction. It is 1 when the coming bar starts one hour
    before a settlement and 8 when it starts on a settlement. It grows the further the coming bar is from the
    next settlement.
    Warm-up: 2 rows (bar t and bar t-1, for the spacing).
    NaN: a NaN/NaT timestamp on bar t or t-1 gives NaN; a spacing not above 0 gives NaN (never on real bars).
    Naive timestamps are read as UTC. Numeric timestamps are read as epoch seconds, ms, us or ns by their size.

    WHY THIS CANNOT LEAK: it reads only the `timestamp` column of the last two rows (bar t-1 and bar t); the
    coming bar's start is bar t's stamp plus the spacing already seen, known at bar t's close.
    """

    def __init__(self, name="HoursToSettlement", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self._raw_value = 0.0

    @staticmethod
    def _seconds(x):
        if x is None:
            return float("nan")
        if isinstance(x, (bool, np.bool_)):
            return float("nan")
        if isinstance(x, (int, float, np.integer, np.floating)):
            v = float(x)
            if v != v:
                return float("nan")
            a = abs(v)
            if a > 1e17:
                return v / 1e9
            if a > 1e14:
                return v / 1e6
            if a > 1e11:
                return v / 1e3
            return v
        ts = pd.Timestamp(x)
        if pd.isna(ts):
            return float("nan")
        if ts.tzinfo is None:
            ts = ts.tz_localize("UTC")
        else:
            ts = ts.tz_convert("UTC")
        return ts.value / 1e9

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        s_prev = self._seconds(data["timestamp"].iloc[-2])
        s_now = self._seconds(data["timestamp"].iloc[-1])
        if np.isnan(s_prev) or np.isnan(s_now) or not (s_now - s_prev) > 0:
            self._raw_value = float("nan")
        else:
            coming = s_now + (s_now - s_prev)
            hour = int(np.floor(coming / 3600.0)) % 24
            self._raw_value = float(8 - (hour % 8))
            self.debug_info = {"coming_hour_utc": hour, "spacing_seconds": s_now - s_prev}
        self.confidence = 1.0

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return 2


class HourOfDayComponent(SubStrategyComponent):
    """
    The UTC hour of the coming bar's start:

        spacing = timestamp[t] - timestamp[t-1]
        next    = timestamp[t] + spacing
        raw_value = hour of `next` in UTC, 0 .. 23

    Range: integers 0 to 23, never negative. It carries no direction. It rises by one each hour and
    returns from 23 to 0 at midnight UTC. It is a calendar regime measure for a rule such as
    `between` 21.5 and 23.5 (coming bars stamped 22:00 and 23:00). It is not a bet in itself.
    On 1d bars stamped at hour 0 it reads 0 on every bar.
    Warm-up: 2 rows (bars t-1 and t).
    NaN: a NaN/NaT timestamp on bar t or t-1 gives NaN. A spacing not above 0 gives NaN (never on real bars).
    Naive timestamps are read as UTC. Numeric timestamps are read as epoch seconds, ms, µs or ns by size.

    WHY THIS CANNOT LEAK: it reads only the `timestamp` column of the last two rows (bars t-1 and t). Both are
    known at bar t's close, and the coming bar's start is extrapolated from them without reading any later row.
    """

    _NS_PER_HOUR = 3_600_000_000_000

    def __init__(self, name="HourOfDay", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self._raw_value = 0.0

    @staticmethod
    def _to_ns(x):
        if x is None:
            return None
        if isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, bool):
            v = float(x)
            if v != v:
                return None
            a = abs(v)
            if a < 1e11:
                return int(round(v * 1e9))
            if a < 1e14:
                return int(round(v * 1e6))
            if a < 1e17:
                return int(round(v * 1e3))
            return int(v)
        ts = pd.Timestamp(x)
        if pd.isna(ts):
            return None
        if ts.tz is None:
            ts = ts.tz_localize("UTC")
        return int(ts.value)

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n0 = self._to_ns(data['timestamp'].iloc[-2])
        n1 = self._to_ns(data['timestamp'].iloc[-1])
        if n0 is None or n1 is None or not (n1 - n0) > 0:
            self._raw_value = float("nan")
        else:
            nxt = n1 + (n1 - n0)
            self._raw_value = float((nxt // self._NS_PER_HOUR) % 24)
        self.confidence = 1.0
        self.debug_info = {'hour_of_coming_bar': self._raw_value}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return 2


class NarrowRangeBreakoutComponent(SubStrategyComponent):
    """
    A break out of a narrow stretch, scaled by how narrow the stretch is, on every bar:

        stretch = bars t-period .. t-1                      (bar t excluded)
        H = max(high over the stretch), L = min(low over the stretch), S = H - L
        B = mean(high[i] - low[i]) over the last base_period bars, bar t included
        side = "above" (default): brk = max(0, close[t] - H)
        side = "below":           brk = max(0, L - close[t])
        raw_value = brk / close[t] x 100 x B / S            (0.0 when S = 0)

    Range & sign: 0 and up, unbounded above, never negative; no direction. "above" is 0 when the close is at or
    below the prior high. "below" is 0 when the close is at or above the prior low. Both grow with the size of
    the break and with how narrow the stretch is against the average bar range. side "above" is the original
    output, unchanged; use `negate` on "below" for a short-side forecast.
    Warm-up: max(base_period, period + 1) rows, bar t included.
    NaN: a NaN high or low in the stretch or in the last base_period rows, or a NaN close[t], gives NaN. A
    close[t] not above 0 gives NaN (never on real bars). S = 0 (period identical flat bars) gives 0.0.
    Building the component raises for a period below 1, a base_period below 1, or a side other than "above"
    or "below".

    WHY THIS CANNOT LEAK: it reads only the high, low and close of the rows up to and including bar t (the last
    row of data): highs and lows of the last max(base_period, period + 1) rows and the close of bar t, all known
    at bar t's close.
    """

    def __init__(self, name="NarrowRangeBreakout", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 12))
        if self.period < 1:
            raise ValueError(f"NarrowRangeBreakoutComponent: period must be >= 1, got {self.period}")
        self.base_period = int(self.parameters.get("base_period", 180))
        if self.base_period < 1:
            raise ValueError(f"NarrowRangeBreakoutComponent: base_period must be >= 1, got {self.base_period}")
        side = self.parameters.get("side", "above")
        if side not in ("above", "below"):
            raise ValueError(f"NarrowRangeBreakoutComponent: side must be 'above' or 'below', got {side!r}")
        self.side = side
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        high = data['high'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        close_t = float(data['close'].astype(float).to_numpy()[-1])
        sh = high[-(self.period + 1):-1]
        sl = low[-(self.period + 1):-1]
        bh = high[-self.base_period:]
        bl = low[-self.base_period:]
        if (np.isnan(sh).any() or np.isnan(sl).any() or np.isnan(bh).any() or np.isnan(bl).any()
                or np.isnan(close_t)):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if not close_t > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        hi = float(np.max(sh))
        lo = float(np.min(sl))
        s = hi - lo
        b = float(np.mean(bh - bl))
        if s == 0:
            value = 0.0
            brk = 0.0
        else:
            if self.side == "below":
                brk = max(0.0, lo - close_t)
            else:
                brk = max(0.0, close_t - hi)
            value = brk / close_t * 100.0 * b / s
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'prior_high': hi, 'prior_low': lo, 'stretch_range': s,
                           'mean_bar_range': b, 'break': brk, 'side': self.side}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.base_period, self.period + 1)


class BreakoutInMeanRangesComponent(SubStrategyComponent):
    """
    Distance of the close from a recent extreme, in mean bar ranges, on every bar:

        stretch = bars t-period .. t-1 (high_current 0) or t-period+1 .. t (high_current 1)
        X = close (source "close"), or the bar's extreme on the `extreme` side (source "high"):
            the high column with extreme "high", the low column with extreme "low"
        R = max(X over the stretch) (extreme "high", default) or min(X over the stretch) (extreme "low")
        B = mean(high[i] - low[i]) over bars t-base_period+1 .. t (base_exclude_current 0)
            or t-base_period .. t-1 (base_exclude_current 1)
        side "above": raw_value = max(0, close[t] - R) / B
        side "below": raw_value = max(0, R - close[t]) / B
        raw_value = 0.0 when B = 0.

    With period 1, base_period 20, side "above", high_current 1, base_exclude_current 0, source "high" and
    extreme "low": (close[t] - low[t]) / mean(high[i] - low[i], i = t-19 .. t), the close location in the bar
    times the bar's range multiple.
    The defaults (extreme "high" and every earlier default) give the original output, unchanged.
    Range: 0 and up, unbounded above, never negative; no direction; graded, linear in the distance.
    Warm-up: max(base_period + base_exclude_current, period + 1 - high_current) rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the high, low and close of rows up to and including bar t (the last row
    of data): the stretch ends at bar t-1 or t, the base rows end at bar t or t-1, and close[t] is known at
    bar t's close.

    NaN: a NaN X value in the stretch, a NaN high or low in the base rows, or a NaN close[t] gives NaN.
    Building the component raises for period < 1, base_period < 1, side not "above"/"below", high_current or
    base_exclude_current not 0 or 1, source not "high"/"close", extreme not "high"/"low".
    """

    def __init__(self, name="BreakoutInMeanRanges", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 12))
        if self.period < 1:
            raise ValueError(f"BreakoutInMeanRangesComponent: period must be >= 1, got {self.period}")
        self.base_period = int(self.parameters.get("base_period", 180))
        if self.base_period < 1:
            raise ValueError(f"BreakoutInMeanRangesComponent: base_period must be >= 1, got {self.base_period}")
        self.side = self.parameters.get("side", "above")
        if self.side not in ("above", "below"):
            raise ValueError(f"BreakoutInMeanRangesComponent: side must be 'above' or 'below', got {self.side!r}")
        hc = self.parameters.get("high_current", 0)
        if hc not in (0, 1) or isinstance(hc, float) and hc != int(hc):
            raise ValueError(f"BreakoutInMeanRangesComponent: high_current must be 0 or 1, got {hc!r}")
        self.high_current = int(hc)
        bex = self.parameters.get("base_exclude_current", 0)
        if bex not in (0, 1):
            raise ValueError(f"BreakoutInMeanRangesComponent: base_exclude_current must be 0 or 1, got {bex!r}")
        self.base_exclude_current = int(bex)
        self.source = self.parameters.get("source", "high")
        if self.source not in ("high", "close"):
            raise ValueError(f"BreakoutInMeanRangesComponent: source must be 'high' or 'close', got {self.source!r}")
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(f"BreakoutInMeanRangesComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        t = n - 1
        high = data['high'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        close = data['close'].astype(float).to_numpy()
        if self.source == "close":
            col = close
        elif self.extreme == "high":
            col = high
        else:
            col = low
        if self.high_current == 1:
            stretch = col[t - self.period + 1:t + 1]
        else:
            stretch = col[t - self.period:t]
        b_stop = n - self.base_exclude_current
        b_start = b_stop - self.base_period
        bh = high[b_start:b_stop]
        bl = low[b_start:b_stop]
        c = close[t]
        self.confidence = 1.0
        if np.isnan(stretch).any() or np.isnan(bh).any() or np.isnan(bl).any() or np.isnan(c):
            self._raw_value = float("nan")
            return
        level = float(np.max(stretch)) if self.extreme == "high" else float(np.min(stretch))
        base = float(np.mean(bh - bl))
        if self.side == "above":
            dist = max(0.0, float(c) - level)
        else:
            dist = max(0.0, level - float(c))
        self._raw_value = 0.0 if base == 0 else float(dist / base)
        self.debug_info = {'level': level, 'mean_bar_range': base, 'distance': dist,
                           'extreme': self.extreme, 'side': self.side}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.base_period + self.base_exclude_current, self.period + 1 - self.high_current)


class NarrowRangeBreakoutRangeRatioComponent(SubStrategyComponent):
    """
    A narrow-range upward breakout, weighted by how quiet the recent bars are against the long average bar range:

        H = max(high[t-period .. t-1])                  (the stretch, bar t excluded)
        S = H - min(low[t-period .. t-1])
        B = mean(high[i] - low[i]) over the last base_period bars, bar t included
        L = mean(high[i] - low[i]) over the last ratio_long_period bars, bar t included
        Q = mean(high[i] - low[i]) over the last ratio_short_period bars, bar t included
        raw_value = max(0, close[t] - H) / close[t] x 100 x B / S x L / Q
        raw_value = 0.0 when S = 0 or Q = 0

    This equals NarrowRangeBreakoutComponent(period, base_period) x L / Q.
    Range and sign: 0 and up, unbounded above, never negative, no direction. It is 0 when the close is at or below
    the prior high. It grows with the size of the break, the narrowness of the stretch, and the quietness of the
    last ratio_short_period bars against the last ratio_long_period bars.
    Graded: continuous in the close at the prior high.
    Warm-up: max(base_period, period + 1, ratio_long_period) rows, bar t included (360 at the defaults).

    NaN: a NaN high or low in any row read, or a NaN close[t], gives NaN. A close[t] not above 0 gives NaN.
    Building the component raises for a period, base_period or ratio_short_period below 1, and for a
    ratio_short_period at or above ratio_long_period.

    WHY THIS CANNOT LEAK: it reads only the high, low and close columns of the last
    max(base_period, period + 1, ratio_long_period) rows of data, bar t (the last row) included. The stretch uses
    rows t-period .. t-1. Every value it reads is known at bar t's close.
    """

    def __init__(self, name="NarrowRangeBreakoutRangeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 12))
        self.base_period = int(self.parameters.get("base_period", 180))
        self.ratio_long_period = int(self.parameters.get("ratio_long_period", 360))
        self.ratio_short_period = int(self.parameters.get("ratio_short_period", 42))
        if self.period < 1:
            raise ValueError(f"NarrowRangeBreakoutRangeRatioComponent: period must be >= 1, got {self.period}")
        if self.base_period < 1:
            raise ValueError(
                f"NarrowRangeBreakoutRangeRatioComponent: base_period must be >= 1, got {self.base_period}")
        if self.ratio_short_period < 1:
            raise ValueError(
                f"NarrowRangeBreakoutRangeRatioComponent: ratio_short_period must be >= 1, "
                f"got {self.ratio_short_period}")
        if self.ratio_short_period >= self.ratio_long_period:
            raise ValueError(
                f"NarrowRangeBreakoutRangeRatioComponent: ratio_short_period must be below ratio_long_period, "
                f"got {self.ratio_short_period} and {self.ratio_long_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        high = data["high"].astype(float).to_numpy()
        low = data["low"].astype(float).to_numpy()
        close_t = float(data["close"].astype(float).to_numpy()[-1])
        p = self.period
        st_h = high[-(p + 1):-1]
        st_l = low[-(p + 1):-1]
        rng = high - low
        b_win = rng[-self.base_period:]
        l_win = rng[-self.ratio_long_period:]
        q_win = rng[-self.ratio_short_period:]
        if (np.isnan(close_t) or np.isnan(st_h).any() or np.isnan(st_l).any()
                or np.isnan(b_win).any() or np.isnan(l_win).any() or np.isnan(q_win).any()):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if not close_t > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        H = float(np.max(st_h))
        S = H - float(np.min(st_l))
        B = float(np.mean(b_win))
        L = float(np.mean(l_win))
        Q = float(np.mean(q_win))
        brk = max(0.0, close_t - H)
        if S <= 0 or Q <= 0:
            value = 0.0
        else:
            value = brk / close_t * 100.0 * B / S * L / Q
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"prior_high": H, "stretch_range": S, "base_mean_range": B,
                           "long_mean_range": L, "short_mean_range": Q}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.base_period, self.period + 1, self.ratio_long_period)


class MeanBarRangeRatioComponent(SubStrategyComponent):
    """
    Mean bar range over a short window against the same mean over a long window, on every bar:

        r(i) = high[i] - low[i]                      (range "absolute", default)
        r(i) = (high[i] - low[i]) / close[i]         (range "relative")
        L = mean r(i) over i = t-long_period+1 .. t  (bar t included)
        Q = mean r(i) over i = t-short_period+1 .. t (bar t included)
        form "ratio" (default): raw_value = L / Q
        form "expansion":       raw_value = Q / L - 1

    Range & sign: "ratio" is short_period/long_period and up, unbounded above, never negative, no direction
    (1 at equal ranges, above 1 as recent bars get quieter). "expansion" is -1 to long_period/short_period - 1,
    signed: 0 when the recent ranges equal the long average, positive as they widen, negative as they shrink.
    The defaults (range "absolute", form "ratio") are the original output, unchanged.
    Warm-up: long_period rows, bar t included.
    NaN: a NaN high or low (or, with "relative", a NaN close or a close not above 0) in the last long_period rows
    gives NaN. "ratio" with Q = 0 and "expansion" with L = 0 give NaN (never on real bars).

    WHY THIS CANNOT LEAK: it reads only the high, low (and with "relative" the close) of the last long_period rows
    of data, ending at bar t, the last row; all are known at bar t's close.
    """

    def __init__(self, name="MeanBarRangeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.long_period = int(self.parameters.get("long_period", 360))
        self.short_period = int(self.parameters.get("short_period", 42))
        if self.short_period < 1:
            raise ValueError(f"MeanBarRangeRatioComponent: short_period must be >= 1, got {self.short_period}")
        if self.short_period >= self.long_period:
            raise ValueError("MeanBarRangeRatioComponent: short_period must be below long_period, got "
                             f"{self.short_period} and {self.long_period}")
        self.range_kind = self.parameters.get("range", "absolute")
        if self.range_kind not in ("absolute", "relative"):
            raise ValueError(f"MeanBarRangeRatioComponent: range must be 'absolute' or 'relative', got {self.range_kind!r}")
        self.form = self.parameters.get("form", "ratio")
        if self.form not in ("ratio", "expansion"):
            raise ValueError(f"MeanBarRangeRatioComponent: form must be 'ratio' or 'expansion', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.long_period
        hi = data["high"].astype(float).to_numpy()[-n:]
        lo = data["low"].astype(float).to_numpy()[-n:]
        r = hi - lo
        bad = bool(np.isnan(r).any())
        if not bad and self.range_kind == "relative":
            cl = data["close"].astype(float).to_numpy()[-n:]
            if np.isnan(cl).any() or not bool((cl > 0).all()):
                bad = True
            else:
                r = r / cl
        if bad:
            self._raw_value = float("nan")
        else:
            L = float(np.mean(r))
            Q = float(np.mean(r[-self.short_period:]))
            if self.form == "ratio":
                self._raw_value = float(L / Q) if Q > 0 else float("nan")
            else:
                self._raw_value = float(Q / L - 1.0) if L > 0 else float("nan")
            self.debug_info = {"long_mean": L, "short_mean": Q, "range": self.range_kind, "form": self.form}
        self.confidence = 1.0

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.long_period




class IchimokuCloudPositionComponent(SubStrategyComponent):
    """
    Where the close sits against the Ichimoku cloud, on every bar.

        e = t - displacement
        M(p) = (max(high[e-p+1 .. e]) + min(low[e-p+1 .. e])) / 2
        A = (M(tenkan_period) + M(kijun_period)) / 2,  B = M(senkou_period)
        top = max(A, B),  bottom = min(A, B)

        edge = "top" (default):  d = close[t] - top,  edge value = top
        edge = "nearest":        d = close[t] - top     (edge value top)    when close[t] > top
                                 d = close[t] - bottom  (edge value bottom) when close[t] < bottom
                                 d = 0                  (edge value bottom) when bottom <= close[t] <= top

        base = "edge" (default): raw_value = d / edge value x 100
        base = "close":          raw_value = d / close[t] x 100

    The defaults ("top", "edge") give the original output, unchanged.
    Range: with base "edge" it is -100 and up; with base "close" it is below +100 and unbounded below.
    Signed: positive above the cloud. With "nearest" it is negative below the cloud and 0 inside it, and it is
    continuous at both edges. Graded.
    Warm-up: max(tenkan_period, kijun_period, senkou_period) + displacement rows, bar t included.

    NaN: a NaN high or low in the windows ending at bar e, or a NaN close[t], gives NaN. A divisor that is not
    above 0 gives NaN; this never happens on real bars.
    Building raises for any period < 1, a displacement < 0, an edge other than "top" or "nearest", or a base
    other than "edge" or "close".

    WHY THIS CANNOT LEAK: it reads the high and low of rows up to bar e = t - displacement, and the close of
    bar t, the last row of data. It reads no row after t.
    """

    def __init__(self, name="IchimokuCloudPosition", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.tenkan_period = int(self.parameters.get("tenkan_period", 9))
        self.kijun_period = int(self.parameters.get("kijun_period", 26))
        self.senkou_period = int(self.parameters.get("senkou_period", 52))
        self.displacement = int(self.parameters.get("displacement", 26))
        for nm, p in (("tenkan_period", self.tenkan_period), ("kijun_period", self.kijun_period),
                      ("senkou_period", self.senkou_period)):
            if p < 1:
                raise ValueError(f"IchimokuCloudPositionComponent: {nm} must be >= 1, got {p}")
        if self.displacement < 0:
            raise ValueError(f"IchimokuCloudPositionComponent: displacement must be >= 0, got {self.displacement}")
        self.edge = self.parameters.get("edge", "top")
        if self.edge not in ("top", "nearest"):
            raise ValueError(f"IchimokuCloudPositionComponent: edge must be 'top' or 'nearest', got {self.edge!r}")
        self.base = self.parameters.get("base", "edge")
        if self.base not in ("edge", "close"):
            raise ValueError(f"IchimokuCloudPositionComponent: base must be 'edge' or 'close', got {self.base!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        h = data['high'].astype(float).to_numpy()
        lo = data['low'].astype(float).to_numpy()
        c = float(data['close'].astype(float).iloc[-1])
        e = len(data) - 1 - self.displacement

        def mid(p):
            hw = h[e - p + 1:e + 1]
            lw = lo[e - p + 1:e + 1]
            if np.isnan(hw).any() or np.isnan(lw).any():
                return float("nan")
            return (float(hw.max()) + float(lw.min())) / 2.0

        a = (mid(self.tenkan_period) + mid(self.kijun_period)) / 2.0
        b = mid(self.senkou_period)
        self.confidence = 1.0
        if np.isnan(a) or np.isnan(b) or np.isnan(c):
            self._raw_value = float("nan")
            return
        top = max(a, b)
        bottom = min(a, b)
        if self.edge == "top":
            d, ref = c - top, top
        elif c > top:
            d, ref = c - top, top
        elif c < bottom:
            d, ref = c - bottom, bottom
        else:
            d, ref = 0.0, bottom
        div = ref if self.base == "edge" else c
        if not div > 0:
            self._raw_value = float("nan")
            return
        self._raw_value = float(d / div * 100.0)
        self.debug_info = {'span_a': a, 'span_b': b, 'top': top, 'bottom': bottom,
                           'edge': self.edge, 'base': self.base}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.tenkan_period, self.kijun_period, self.senkou_period) + self.displacement


class IchimokuCloudSlopeComponent(SubStrategyComponent):
    """
    The slope of the Ichimoku cloud's mid level over `lookback` bars, on every bar:

        for a bar i, e = i - displacement and
        M(p) = (max(high[e-p+1 .. e]) + min(low[e-p+1 .. e])) / 2
        A(i) = (M(tenkan_period) + M(kijun_period)) / 2,  B(i) = M(senkou_period)
        C(i) = (A(i) + B(i)) / 2                       (the leading spans plotted at bar i)
        S = (C(t) - C(t - lookback)) / C(t - lookback) x 100
        form = "percent" (default):  raw_value = S
        form = "proximity":          raw_value = 1 / (1 + D),  D = max(0, -S)

    Range and sign. With "percent" the value is -100 and up, unbounded above, and signed. It is positive while the
    cloud's mid level rises, negative while it falls. With "proximity" it runs above 1/101 up to 1 and is never
    negative. It is 1 when the cloud is flat or rising and shrinks toward 0 as the cloud falls faster. Graded, and
    continuous in the highs and lows. The default "percent" is the original output, unchanged.
    Warm-up: max(tenkan_period, kijun_period, senkou_period) + displacement + lookback rows, bar t included.

    NaN: a NaN high or low in any window used for C(t) or C(t - lookback) gives NaN. A C(t - lookback) not above 0
    gives NaN, which never happens on real bars.
    Building the component raises for any period below 1, a displacement below 0, a lookback below 1, or a form
    other than "percent" or "proximity".

    WHY THIS CANNOT LEAK: it reads only the `high` and `low` columns of rows up to bar t - displacement (the last
    row of data is bar t), over windows ending at bars t - displacement and t - lookback - displacement; it never
    reads a row after bar t.
    """

    def __init__(self, name="IchimokuCloudSlope", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.tenkan_period = int(self.parameters.get("tenkan_period", 9))
        self.kijun_period = int(self.parameters.get("kijun_period", 26))
        self.senkou_period = int(self.parameters.get("senkou_period", 52))
        for label, p in (("tenkan_period", self.tenkan_period), ("kijun_period", self.kijun_period),
                         ("senkou_period", self.senkou_period)):
            if p < 1:
                raise ValueError(f"IchimokuCloudSlopeComponent: {label} must be >= 1, got {p}")
        self.displacement = int(self.parameters.get("displacement", 26))
        if self.displacement < 0:
            raise ValueError(f"IchimokuCloudSlopeComponent: displacement must be >= 0, got {self.displacement}")
        self.lookback = int(self.parameters.get("lookback", 26))
        if self.lookback < 1:
            raise ValueError(f"IchimokuCloudSlopeComponent: lookback must be >= 1, got {self.lookback}")
        self.form = self.parameters.get("form", "percent")
        if self.form not in ("percent", "proximity"):
            raise ValueError(
                f"IchimokuCloudSlopeComponent: form must be 'percent' or 'proximity', got {self.form!r}")
        self._raw_value = 0.0

    @staticmethod
    def _mid(high, low, e, p):
        h = high[e - p + 1:e + 1]
        l = low[e - p + 1:e + 1]
        if np.isnan(h).any() or np.isnan(l).any():
            return float("nan")
        return (float(np.max(h)) + float(np.min(l))) / 2.0

    def _cloud_mid(self, high, low, i):
        e = i - self.displacement
        m_t = self._mid(high, low, e, self.tenkan_period)
        m_k = self._mid(high, low, e, self.kijun_period)
        m_s = self._mid(high, low, e, self.senkou_period)
        a = (m_t + m_k) / 2.0
        return (a + m_s) / 2.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        high = data['high'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        t = len(high) - 1
        c_now = self._cloud_mid(high, low, t)
        c_then = self._cloud_mid(high, low, t - self.lookback)
        if np.isnan(c_now) or np.isnan(c_then) or not c_then > 0:
            self._raw_value = float("nan")
        else:
            s = (c_now - c_then) / c_then * 100.0
            if self.form == "proximity":
                d = max(0.0, -s)
                self._raw_value = float(1.0 / (1.0 + d))
            else:
                self._raw_value = float(s)
        self.confidence = 1.0
        self.debug_info = {'cloud_mid_now': c_now, 'cloud_mid_then': c_then, 'form': self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.tenkan_period, self.kijun_period, self.senkou_period) + self.displacement + self.lookback


class IchimokuCloudWidthComponent(SubStrategyComponent):
    """
    Thickness of the Ichimoku cloud plotted at bar t, against the current close:

        e = t - displacement
        M(p) = (max(high[e-p+1 .. e]) + min(low[e-p+1 .. e])) / 2
        A = (M(tenkan_period) + M(kijun_period)) / 2          (leading span A plotted at bar t)
        B = M(senkou_period)                                  (leading span B plotted at bar t)
        W = abs(A - B) / close[t] x 100
        form = "width" (default):  raw_value = W
        form = "proximity":        raw_value = 1 / (1 + W)

    "width": 0 and up, unbounded above, never negative, no direction; 0 when the spans meet.
    "proximity": above 0, up to 1, never negative, no direction; 1 when the spans meet, growing smoothly
    as the cloud thins against the price. The default "width" is the original output, unchanged.
    Graded and continuous in the highs and lows.
    Warm-up: max(tenkan_period, kijun_period, senkou_period) + displacement rows, bar t included.

    NaN: a NaN high or low in any span window ending at bar e, or a NaN close[t], gives NaN; a close[t]
    not above 0 gives NaN (never on real bars). Building the component raises for any period below 1, a
    displacement below 0, or a form other than "width" or "proximity".

    WHY THIS CANNOT LEAK: the spans read only the high and low of bars up to e = t - displacement, and the
    divisor is close[t], the last row of data; no row after bar t is read.
    """

    def __init__(self, name="IchimokuCloudWidth", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.tenkan_period = int(self.parameters.get("tenkan_period", 9))
        self.kijun_period = int(self.parameters.get("kijun_period", 26))
        self.senkou_period = int(self.parameters.get("senkou_period", 52))
        self.displacement = int(self.parameters.get("displacement", 26))
        for nm, p in (("tenkan_period", self.tenkan_period), ("kijun_period", self.kijun_period),
                      ("senkou_period", self.senkou_period)):
            if p < 1:
                raise ValueError(f"IchimokuCloudWidthComponent: {nm} must be >= 1, got {p}")
        if self.displacement < 0:
            raise ValueError(
                f"IchimokuCloudWidthComponent: displacement must be >= 0, got {self.displacement}")
        self.form = self.parameters.get("form", "width")
        if self.form not in ("width", "proximity"):
            raise ValueError(
                f"IchimokuCloudWidthComponent: form must be 'width' or 'proximity', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        high = data['high'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        close = data['close'].astype(float).to_numpy()
        e = len(data) - 1 - self.displacement

        def mid(p):
            h = high[e - p + 1:e + 1]
            l = low[e - p + 1:e + 1]
            if np.isnan(h).any() or np.isnan(l).any():
                return float("nan")
            return (float(np.max(h)) + float(np.min(l))) / 2.0

        a = (mid(self.tenkan_period) + mid(self.kijun_period)) / 2.0
        b = mid(self.senkou_period)
        c = float(close[-1])
        if np.isnan(a) or np.isnan(b) or np.isnan(c) or not c > 0:
            self._raw_value = float("nan")
        else:
            w = abs(a - b) / c * 100.0
            self._raw_value = float(w) if self.form == "width" else float(1.0 / (1.0 + w))
        self.confidence = 1.0
        self.debug_info = {'span_a': a, 'span_b': b, 'close': c, 'form': self.form}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.tenkan_period, self.kijun_period, self.senkou_period) + self.displacement


class IchimokuCloudCrossAgeComponent(SubStrategyComponent):
    """
    How long the close has stayed outside the Ichimoku cloud since it crossed through it from the other side:

        for each bar i: e = i - displacement
            M(p)   = (max(high[e-p+1 .. e]) + min(low[e-p+1 .. e])) / 2
            A      = (M(tenkan_period) + M(kijun_period)) / 2,  B = M(senkou_period)
            top    = max(A, B),  bottom = min(A, B)
            side(i) = +1 if close[i] > top, -1 if close[i] < bottom, 0 otherwise (inside or on an edge)
        sides are read for bars i = t-window+1 .. t
        s = side(t); n = number of consecutive bars ending at t with side s
        q = side of the nearest bar before that run (inside the window) whose side is not 0
        raw_value = s * min(n, max_bars)  if s != 0 and q == -s
                    0                     otherwise (inside the cloud, re-exit on the same side,
                                                     or no earlier outside bar in the window)

    Range: integers -max_bars .. +max_bars. Positive above the cloud after a cross up from below, negative
    below it after a cross down from above. Its size grows by one per bar spent on that side. A regime measure
    for rules (it jumps at a cross), not a forecast source.
    Warm-up: window + max(tenkan_period, kijun_period, senkou_period) + displacement - 1 rows (327 at the
    defaults), bar t included.
    NaN: a NaN high or low in any span window, or a NaN close, used for a side in the window gives NaN.

    WHY THIS CANNOT LEAK: it reads only the high, low and close columns of the last
    get_required_periods() rows of data, bar t (the last row) included. The cloud at bar i uses only bars up to
    i - displacement, and the side of bar i uses close[i]; no row after t is read.
    """

    def __init__(self, name="IchimokuCloudCrossAge", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.tenkan_period = int(self.parameters.get("tenkan_period", 9))
        self.kijun_period = int(self.parameters.get("kijun_period", 26))
        self.senkou_period = int(self.parameters.get("senkou_period", 52))
        self.displacement = int(self.parameters.get("displacement", 26))
        self.max_bars = int(self.parameters.get("max_bars", 120))
        self.window = int(self.parameters.get("window", 250))
        for nm, v in (("tenkan_period", self.tenkan_period), ("kijun_period", self.kijun_period),
                      ("senkou_period", self.senkou_period)):
            if v < 1:
                raise ValueError(f"IchimokuCloudCrossAgeComponent: {nm} must be >= 1, got {v}")
        if self.displacement < 0:
            raise ValueError(f"IchimokuCloudCrossAgeComponent: displacement must be >= 0, got {self.displacement}")
        if self.max_bars < 1:
            raise ValueError(f"IchimokuCloudCrossAgeComponent: max_bars must be >= 1, got {self.max_bars}")
        if self.window <= self.max_bars:
            raise ValueError(
                f"IchimokuCloudCrossAgeComponent: window must be > max_bars, got {self.window} <= {self.max_bars}")
        self._offset = max(self.tenkan_period, self.kijun_period, self.senkou_period) + self.displacement - 1
        self._raw_value = 0.0

    @staticmethod
    def _mid(h, l, e, p):
        hw = h[e - p + 1:e + 1]
        lw = l[e - p + 1:e + 1]
        if np.isnan(hw).any() or np.isnan(lw).any():
            return float("nan")
        return (float(hw.max()) + float(lw.min())) / 2.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        rows = self.get_required_periods()
        h = data["high"].astype(float).to_numpy()[-rows:]
        l = data["low"].astype(float).to_numpy()[-rows:]
        c = data["close"].astype(float).to_numpy()[-rows:]
        sides = []
        for i in range(self._offset, rows):
            e = i - self.displacement
            a = (self._mid(h, l, e, self.tenkan_period) + self._mid(h, l, e, self.kijun_period)) / 2.0
            b = self._mid(h, l, e, self.senkou_period)
            ci = c[i]
            if np.isnan(a) or np.isnan(b) or np.isnan(ci):
                self._raw_value = float("nan")
                self.confidence = 1.0
                self.debug_info = {"nan": True}
                return
            top = max(a, b)
            bottom = min(a, b)
            if ci > top:
                sides.append(1)
            elif ci < bottom:
                sides.append(-1)
            else:
                sides.append(0)
        s = sides[-1]
        value = 0.0
        n = 0
        prior = 0
        if s != 0:
            j = len(sides) - 1
            while j >= 0 and sides[j] == s:
                n += 1
                j -= 1
            while j >= 0 and sides[j] == 0:
                j -= 1
            prior = sides[j] if j >= 0 else 0
            if prior == -s:
                value = float(s * min(n, self.max_bars))
        self._raw_value = value
        self.confidence = 1.0
        self.debug_info = {"side": s, "run": n, "prior_side": prior}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self._offset


class IchimokuBelowCloudDistancePerWidthComponent(SubStrategyComponent):
    """
    Distance of the close below the Ichimoku cloud bottom, per (1 + cloud width), on every bar:

        e = t - displacement
        M(p) = (max(high[e-p+1 .. e]) + min(low[e-p+1 .. e])) / 2
        A = (M(tenkan_period) + M(kijun_period)) / 2,  B = M(senkou_period)
        bottom = min(A, B)
        D = max(0, bottom - close[t]) / close[t] x 100       (distance below the bottom, percent of close)
        W = abs(A - B) / close[t] x 100                        (cloud width, percent of close)
        raw_value = D / (1 + W)

    Range and sign: 0 and up, unbounded above, never negative. The value is 0 inside the cloud (edges included)
    or above it, continuous at the bottom edge, and grows as the close falls further below a thinner cloud.
    Graded, one-sided.
    Warm-up: max(tenkan_period, kijun_period, senkou_period) + displacement rows (78 at the defaults), bar t
    included.
    NaN: a NaN high or low in the windows ending at bar e, or a NaN close[t], gives NaN; a close[t] not above 0
    gives NaN (never on real bars).

    WHY THIS CANNOT LEAK: it reads high and low only on bars up to e = t - displacement, and the close of bar t,
    the last row of data; every value is known at bar t's close.
    """

    def __init__(self, name="Ichimoku Below Cloud Per Width", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.tenkan_period = int(self.parameters.get("tenkan_period", 9))
        self.kijun_period = int(self.parameters.get("kijun_period", 26))
        self.senkou_period = int(self.parameters.get("senkou_period", 52))
        self.displacement = int(self.parameters.get("displacement", 26))
        for nm, p in (("tenkan_period", self.tenkan_period), ("kijun_period", self.kijun_period),
                      ("senkou_period", self.senkou_period)):
            if p < 1:
                raise ValueError(f"IchimokuBelowCloudDistancePerWidthComponent: {nm} must be >= 1, got {p}")
        if self.displacement < 0:
            raise ValueError(
                f"IchimokuBelowCloudDistancePerWidthComponent: displacement must be >= 0, got {self.displacement}")
        self._raw_value = 0.0

    def _mid(self, high, low, e, p):
        h = high.iloc[e - p + 1:e + 1]
        l = low.iloc[e - p + 1:e + 1]
        if h.isna().any() or l.isna().any():
            return float("nan")
        return (float(h.max()) + float(l.min())) / 2.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        high = data['high'].astype(float)
        low = data['low'].astype(float)
        close_t = float(data['close'].astype(float).iloc[-1])
        n = len(data)
        e = n - 1 - self.displacement
        mt = self._mid(high, low, e, self.tenkan_period)
        mk = self._mid(high, low, e, self.kijun_period)
        ms = self._mid(high, low, e, self.senkou_period)
        a = (mt + mk) / 2.0
        b = ms
        if np.isnan(a) or np.isnan(b) or np.isnan(close_t) or not close_t > 0:
            self._raw_value = float("nan")
        else:
            bottom = min(a, b)
            dist = max(0.0, bottom - close_t) / close_t * 100.0
            width = abs(a - b) / close_t * 100.0
            self._raw_value = float(dist / (1.0 + width))
            self.debug_info = {'span_a': a, 'span_b': b, 'distance_below_pct': dist, 'width_pct': width}
        self.confidence = 1.0

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.tenkan_period, self.kijun_period, self.senkou_period) + self.displacement




class SwingHighProximityComponent(SubStrategyComponent):
    """
    How near the close sits below the nearest swing-high level above it, on every bar:

        W = rows t - period + 1 .. t                                      (bar t included)
        swing high: a bar i of W with i - side and i + side inside W (i = t-period+1+side .. t-side)
                    and high[i] >= high[j] for every j in i-side .. i+side, j != i
        levels = { high[i] : i a swing high }
        A = { L in levels : L >= close[t] }
        A empty:     raw_value = 0.0
        otherwise:   L = min(A), D = (L - close[t]) / L x 100,
                     raw_value = (1 / (1 + D)) ** power

    Range 0 to 1, never negative, no direction. The value is above 0 and up to 1 when a level exists at or above
    the close, nearing 1 as the close rises to that level from below (1 when the close equals it). It is 0 when no
    swing high in the window is at or above the close. Graded in the gap; the value jumps when the close crosses a
    level (to the next level up, or to 0).
    Warm-up: period rows, bar t included.

    WHY THIS CANNOT LEAK: it reads the `high` column of the last `period` rows of data (bar t the last row) and
    close[t]; a swing high at bar i is confirmed with highs up to i + side <= t, so no row after t is read.

    NaN: a NaN high in the window or a NaN close[t] gives NaN; a level L not above 0 gives NaN (never on real bars).
    Building the component raises for side < 1, period < 2 x side + 1, or power not above 0.
    """

    def __init__(self, name="SwingHighProximity", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 90))
        self.side = int(self.parameters.get("side", 2))
        self.power = float(self.parameters.get("power", 1.0))
        if self.side < 1:
            raise ValueError(f"SwingHighProximityComponent: side must be >= 1, got {self.side}")
        if self.period < 2 * self.side + 1:
            raise ValueError(
                f"SwingHighProximityComponent: period must be >= 2 x side + 1, got {self.period}")
        if not self.power > 0:
            raise ValueError(f"SwingHighProximityComponent: power must be above 0, got {self.power}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        highs = data['high'].astype(float).iloc[-self.period:].to_numpy()
        c = float(data['close'].astype(float).iloc[-1])
        if np.isnan(highs).any() or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        n = len(highs)
        s = self.side
        levels = []
        for j in range(s, n - s):
            neigh = np.concatenate([highs[j - s:j], highs[j + 1:j + s + 1]])
            if highs[j] >= neigh.max():
                levels.append(float(highs[j]))
        above = [lv for lv in levels if lv >= c]
        if not above:
            value = 0.0
            level = float("nan")
        else:
            level = min(above)
            if not level > 0:
                value = float("nan")
            else:
                d = (level - c) / level * 100.0
                value = float((1.0 / (1.0 + d)) ** self.power)
        self._raw_value = value
        self.confidence = 1.0
        self.debug_info = {'level': level, 'n_swing_highs': len(levels), 'close': c}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period


class SwingHighClusterCountComponent(SubStrategyComponent):
    """
    How many swing turns cluster at the nearest swing level on one side of the close.

        W = the last `period` bars ending at bar t (exclude_current 0)
            or bars t-period .. t-1 (exclude_current 1)
        swing point: a bar i of W with `side` bars of W before it and `side` after it, such that
            pivot "high" (default): high[i] >= each of those highs, price p[i] = high[i]
            pivot "low":            low[i]  <  each of those lows,  price p[i] = low[i]
        level "above" (default): L = min(p[i] for swing points with p[i] >= close[t])
        level "below":           L = max(p[i] for swing points with p[i] <  close[t])
        N = number of swing points with abs(p[i] - L) / L * 100 <= band   (L's own included)
        form "count" (default): raw_value = N
        form "proximity":       raw_value = N * (1 / (1 + D)) ** power,
            D = (L - close[t]) / L * 100 ("above") or (close[t] - L) / L * 100 ("below")
        raw_value = 0.0 when no swing point lies on the chosen side of close[t].

    The defaults (pivot "high", exclude_current 0) give the original output, unchanged. With pivot "low",
    exclude_current 1, period 90 and level "above", the value is the number of swing lows of bars t-90 .. t-1
    within `band` percent of the nearest swing-low level at or above the close: the touch count of the
    support the close sits under.
    Range: "count" gives 0, or an integer from 1 to period - 2*side; "proximity" gives 0 to N. Never negative,
    no direction. Graded: it grows by one with each further turn near the level.
    Warm-up: period + exclude_current rows, bar t included.
    NaN: a NaN high (pivot "high") or low (pivot "low") anywhere in W, or a NaN close[t], gives NaN.
    An L not above 0 gives NaN (never on real bars).
    Building the component raises for side < 1, period < 2*side + 1, band not above 0, an unknown form, power
    not above 0, an unknown level, a pivot other than "high" or "low", or an exclude_current other than 0 or 1.

    WHY THIS CANNOT LEAK: it reads the high or low column of the rows of W only, which are at most the last
    period + exclude_current rows of data and end at bar t or t-1. It also reads close[t], the last row. A swing
    point is confirmed only by bars inside W, all at or before bar t.
    """

    def __init__(self, name="SwingHighClusterCount", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 90))
        self.side = int(self.parameters.get("side", 2))
        if self.side < 1:
            raise ValueError(f"SwingHighClusterCountComponent: side must be >= 1, got {self.side}")
        if self.period < 2 * self.side + 1:
            raise ValueError(
                f"SwingHighClusterCountComponent: period must be >= 2*side+1, got {self.period}")
        self.band = float(self.parameters.get("band", 2.0))
        if not self.band > 0:
            raise ValueError(f"SwingHighClusterCountComponent: band must be > 0, got {self.band}")
        self.form = self.parameters.get("form", "count")
        if self.form not in ("count", "proximity"):
            raise ValueError(
                f"SwingHighClusterCountComponent: form must be 'count' or 'proximity', got {self.form!r}")
        self.power = float(self.parameters.get("power", 1.0))
        if not self.power > 0:
            raise ValueError(f"SwingHighClusterCountComponent: power must be > 0, got {self.power}")
        self.level = self.parameters.get("level", "above")
        if self.level not in ("above", "below"):
            raise ValueError(
                f"SwingHighClusterCountComponent: level must be 'above' or 'below', got {self.level!r}")
        self.pivot = self.parameters.get("pivot", "high")
        if self.pivot not in ("high", "low"):
            raise ValueError(
                f"SwingHighClusterCountComponent: pivot must be 'high' or 'low', got {self.pivot!r}")
        ex = self.parameters.get("exclude_current", 0)
        if ex not in (0, 1):
            raise ValueError(
                f"SwingHighClusterCountComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        col = "high" if self.pivot == "high" else "low"
        p = data[col].astype(float).to_numpy()
        end = len(p) - self.exclude_current
        w = p[end - self.period:end]
        close_t = float(data["close"].astype(float).iloc[-1])
        if np.isnan(w).any() or np.isnan(close_t):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        s = self.side
        prices = []
        for j in range(s, self.period - s):
            v = w[j]
            nb = np.concatenate([w[j - s:j], w[j + 1:j + s + 1]])
            if self.pivot == "high":
                ok = bool(np.all(v >= nb))
            else:
                ok = bool(np.all(v < nb))
            if ok:
                prices.append(float(v))
        if self.level == "above":
            cands = [x for x in prices if x >= close_t]
        else:
            cands = [x for x in prices if x < close_t]
        if not cands:
            self._raw_value = 0.0
            self.confidence = 1.0
            self.debug_info = {"swing_points": len(prices), "level": None, "count": 0}
            return
        L = min(cands) if self.level == "above" else max(cands)
        if not L > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        n = 0
        for x in prices:
            if abs(x - L) / L * 100.0 <= self.band:
                n += 1
        if self.form == "count":
            val = float(n)
        else:
            if self.level == "above":
                d = (L - close_t) / L * 100.0
            else:
                d = (close_t - L) / L * 100.0
            val = float(n * (1.0 / (1.0 + d)) ** self.power)
        self._raw_value = val
        self.confidence = 1.0
        self.debug_info = {"swing_points": len(prices), "level": L, "count": n}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.exclude_current


class SwingLowTouchNearnessComponent(SubStrategyComponent):
    """
    Nearness-weighted count of the swing lows close to the current close, while the close is falling:

        swing low: a bar i in t-period+1+side .. t-side whose low[i] < low[j] for every j in
                   i-side .. i-1 and i+1 .. i+side (all inside the last `period` bars, bar t included)
        D_i = abs(close[t] - low[i]) / close[t] x 100                    (percent of the close)
        w_i = max(0, 1 - D_i / band)                                     (1 on the level, 0 at the band's edge)
        G   = 1 if close[t] < close[t - fall_period] else 0
        raw_value = G x sum of w_i over the swing lows

    Range: 0 up to the number of swing lows (at most period - 2 x side). It is never negative and has no
    direction. It is 0 with no swing low within `band` percent of the close, and 0 when the close is not below
    its value fall_period bars ago. It grows continuously with each further nearby swing low and with the
    nearness of the close to each one.
    Warm-up: max(period, fall_period + 1) rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the `low` column of the last `period` rows and the `close` of the last
    row (bar t) and of the row fall_period rows before it. A swing low at bar i is confirmed with lows up to
    bar i + side <= t, all known at bar t's close.

    NaN: a NaN low in the window, or a NaN close[t] or close[t - fall_period], gives NaN. A close[t] not above 0
    gives NaN (never on real bars).
    Building the component raises for side < 1, period < 2 x side + 1, band not above 0, or fall_period < 1.
    """

    def __init__(self, name="SwingLowTouchNearness", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 90))
        self.side = int(self.parameters.get("side", 2))
        self.band = float(self.parameters.get("band", 1.5))
        self.fall_period = int(self.parameters.get("fall_period", 5))
        if self.side < 1:
            raise ValueError(f"SwingLowTouchNearnessComponent: side must be >= 1, got {self.side}")
        if self.period < 2 * self.side + 1:
            raise ValueError(
                f"SwingLowTouchNearnessComponent: period must be >= 2 x side + 1, got {self.period}")
        if not self.band > 0:
            raise ValueError(f"SwingLowTouchNearnessComponent: band must be above 0, got {self.band}")
        if self.fall_period < 1:
            raise ValueError(
                f"SwingLowTouchNearnessComponent: fall_period must be >= 1, got {self.fall_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        lows = data['low'].astype(float).iloc[-self.period:].to_numpy()
        closes = data['close'].astype(float)
        c_t = float(closes.iloc[-1])
        c_base = float(closes.iloc[-(self.fall_period + 1)])
        if np.isnan(lows).any() or np.isnan(c_t) or np.isnan(c_base) or not c_t > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        k = self.side
        n = len(lows)
        total = 0.0
        swings = 0
        for i in range(k, n - k):
            neighbours = np.concatenate([lows[i - k:i], lows[i + 1:i + k + 1]])
            if np.all(lows[i] < neighbours):
                swings += 1
                d = abs(c_t - lows[i]) / c_t * 100.0
                w = 1.0 - d / self.band
                if w > 0:
                    total += w
        gate = 1.0 if c_t < c_base else 0.0
        self._raw_value = float(gate * total)
        self.confidence = 1.0
        self.debug_info = {'swing_lows': swings, 'weighted_touches': total, 'falling': bool(gate)}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.period, self.fall_period + 1)


class ResistanceBreakTouchCountComponent(SubStrategyComponent):
    """
    The touch count of the resistance level the close has just broken, times the margin of the break, on every bar:

        W = close[t - period + 1 .. t]                                  (bar t included)
        swing high: bar i in t - period + 1 + side .. t - side with
                    close[i] >= close[j] for j = i - side .. i - 1 and
                    close[i] >  close[j] for j = i + 1 .. i + side        (all inside W)
        L = the highest swing-high close with close[t - cross_period] <= L < close[t]
        N = the number of swing highs i with abs(close[i] - L) / L x 100 <= band (L's own included)
        raw_value = N x (close[t] - L) / L x 100,   0.0 when no swing high satisfies the crossing condition

    Range: 0 and up, unbounded above, never negative; no direction. It is 0 when no level was crossed upward
    within the last cross_period bars, and it grows with the level's touch count and with the close's percent
    distance above it.
    Warm-up: max(period, cross_period + 1) rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, cross_period + 1) rows of data,
    bar t (the last row) included. A swing high at bar i is confirmed by the closes of bars i+1 .. i+side, which all
    lie at or before bar t.

    NaN: a NaN close in the last max(period, cross_period + 1) rows gives NaN. An L not above 0 gives NaN (never on
    real bars). A missing `close` column raises.
    Building the component raises for a side below 1, a period below 2 x side + 1, a band not above 0, or a
    cross_period below 1.
    """

    def __init__(self, name="ResistanceBreakTouchCount", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 90))
        self.side = int(self.parameters.get("side", 2))
        self.band = float(self.parameters.get("band", 2.0))
        self.cross_period = int(self.parameters.get("cross_period", 1))
        if self.side < 1:
            raise ValueError(f"ResistanceBreakTouchCountComponent: side must be >= 1, got {self.side}")
        if self.period < 2 * self.side + 1:
            raise ValueError(
                f"ResistanceBreakTouchCountComponent: period must be >= 2 x side + 1, got {self.period}")
        if not self.band > 0:
            raise ValueError(f"ResistanceBreakTouchCountComponent: band must be above 0, got {self.band}")
        if self.cross_period < 1:
            raise ValueError(
                f"ResistanceBreakTouchCountComponent: cross_period must be >= 1, got {self.cross_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        w = c[-self.period:]
        s = self.side
        highs = []
        for k in range(s, self.period - s):
            v = w[k]
            if np.all(v >= w[k - s:k]) and np.all(v > w[k + 1:k + s + 1]):
                highs.append(float(v))
        c_now = float(c[-1])
        c_before = float(c[-1 - self.cross_period])
        crossed = [h for h in highs if c_before <= h < c_now]
        if not crossed:
            self._raw_value = 0.0
            self.confidence = 1.0
            self.debug_info = {'swing_highs': len(highs), 'level': None, 'touches': 0}
            return
        level = max(crossed)
        if not level > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        touches = sum(1 for h in highs if abs(h - level) / level * 100.0 <= self.band)
        self._raw_value = float(touches * (c_now - level) / level * 100.0)
        self.confidence = 1.0
        self.debug_info = {'swing_highs': len(highs), 'level': level, 'touches': touches}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.period, self.cross_period + 1)


class TouchWeightedSupportBreakDepthComponent(SubStrategyComponent):
    """
    How far the close sits under the most-touched support level of the prior bars, weighted by that level's
    touch count:

        W = bars t-period .. t-1                                   (bar t excluded)
        swing low: bar i of W, i in t-period+side .. t-1-side, with low[i] < low[i-k] and low[i] < low[i+k]
                   for k = 1 .. side (strictly lower; all those bars inside W)
        N_j = #{swing lows i : abs(low[i] - low[j]) / low[j] x 100 <= band}   (j's own included)
        candidates = swing lows j with low[j] >= close[t]
        L = low[j] of the candidate with the largest N_j (a tie goes to the lowest low[j]); N = that N_j
        raw_value = N x (L - close[t]) / L x 100, or 0.0 when there is no candidate

    Range: 0 and up, never negative, below N x 100. It has no direction. It is 0 when the close is above every
    swing low of W, and it grows with the close's percent depth under the level and with the level's touch count.
    Graded: continuous in close[t] while the chosen level stays the same, and 0 at the level itself. It jumps where
    the close crosses another swing low.
    Warm-up: period + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads the `low` column of bars t-period .. t-1 and the `close` of bar t (the last row
    of data), nothing later; a swing low is confirmed only by the side bars after it inside W, all before bar t.

    NaN: a NaN low in W or a NaN close[t] gives NaN; a candidate level not above 0 gives NaN (never on real bars).
    Building the component raises for a side below 1, a period below 2 x side + 1, or a band not above 0.
    """

    def __init__(self, name="TouchWeightedSupportBreakDepth", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 90))
        self.side = int(self.parameters.get("side", 2))
        self.band = float(self.parameters.get("band", 2.0))
        if self.side < 1:
            raise ValueError(f"TouchWeightedSupportBreakDepthComponent: side must be >= 1, got {self.side}")
        if self.period < 2 * self.side + 1:
            raise ValueError(
                f"TouchWeightedSupportBreakDepthComponent: period must be >= 2 x side + 1, got {self.period}")
        if not self.band > 0:
            raise ValueError(f"TouchWeightedSupportBreakDepthComponent: band must be above 0, got {self.band}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.period
        lows = data['low'].astype(float).to_numpy()[-(n + 1):-1]
        c = float(data['close'].astype(float).iloc[-1])
        self.confidence = 1.0
        if np.isnan(lows).any() or np.isnan(c):
            self._raw_value = float("nan")
            return
        swings = []
        for i in range(self.side, n - self.side):
            v = lows[i]
            ok = True
            for k in range(1, self.side + 1):
                if not (v < lows[i - k] and v < lows[i + k]):
                    ok = False
                    break
            if ok:
                swings.append(float(v))
        best_n = 0
        best_level = None
        for level in swings:
            if level < c:
                continue
            if not level > 0:
                self._raw_value = float("nan")
                return
            cnt = sum(1 for p in swings if abs(p - level) / level * 100.0 <= self.band)
            if cnt > best_n or (cnt == best_n and best_level is not None and level < best_level):
                best_n = cnt
                best_level = level
        if best_level is None:
            self._raw_value = 0.0
        else:
            self._raw_value = float(best_n * (best_level - c) / best_level * 100.0)
        self.debug_info = {'level': best_level, 'touches': best_n, 'swing_lows': len(swings)}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1


class VolatilityScaledDistanceFromHighComponent(SubStrategyComponent):
    """
    Distance of the close from a window extreme, in usual one-bar moves or in percent:

        R = max (extreme "high") or min (extreme "low") of X over
            bars t-period .. t-1     (exclude_current 1, default; bar t excluded)
            bars t-period+1 .. t     (exclude_current 0; bar t included)
        X = close (source "close", default), or the bar's extreme on the `extreme` side
            (source "high": the high column for "high", the low column for "low")
        D = R (base "level", default) or close[t] (base "close")
        s = std (ddof 1) of the vol_period one-bar returns close[j] / close[j-1] - 1, j = t-vol_period+1 .. t
        scale "usual_moves" (default): raw_value = (close[t] - R) / D / s   (0 when s = 0)
        scale "percent":               raw_value = (close[t] - R) / D x 100

    With period 1, source "high", exclude_current 0, base "close", extreme "high", scale "percent":
    (close[t] - high[t]) / close[t] x 100, from -100 to 0. It is 0 with the close at the day's high and grows
    more negative as the close sits further below it. negate gives the positive reading.
    Range: unbounded and signed. It is 0 at R, positive above it and negative below it.
    Warm-up: max(period + exclude_current, vol_period + 1) with "usual_moves"; period + exclude_current with
    "percent". Bar t is included.
    NaN: a NaN in any value read gives NaN. An R, a return base close or (with base "close") a close[t] that is
    not above 0 gives NaN. s = 0 gives 0.
    The defaults (scale "usual_moves") give the original output, unchanged.

    WHY THIS CANNOT LEAK: it reads only the rows up to and including bar t (the last row of data): close, plus
    high or low over at most the last period + exclude_current rows and closes over at most the last
    vol_period + 1 rows.
    """

    def __init__(self, name="VolScaledDistFromHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"VolatilityScaledDistanceFromHighComponent: period must be >= 1, got {self.period}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"VolatilityScaledDistanceFromHighComponent: vol_period must be >= 2, got {self.vol_period}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(
                f"VolatilityScaledDistanceFromHighComponent: source must be 'close' or 'high', got {self.source!r}")
        ex = self.parameters.get("exclude_current", 1)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(
                f"VolatilityScaledDistanceFromHighComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self.base = self.parameters.get("base", "level")
        if self.base not in ("level", "close"):
            raise ValueError(
                f"VolatilityScaledDistanceFromHighComponent: base must be 'level' or 'close', got {self.base!r}")
        self.extreme = self.parameters.get("extreme", "high")
        if self.extreme not in ("high", "low"):
            raise ValueError(
                f"VolatilityScaledDistanceFromHighComponent: extreme must be 'high' or 'low', got {self.extreme!r}")
        self.scale = self.parameters.get("scale", "usual_moves")
        if self.scale not in ("usual_moves", "percent"):
            raise ValueError(
                "VolatilityScaledDistanceFromHighComponent: scale must be 'usual_moves' or 'percent', "
                f"got {self.scale!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        close = data["close"].astype(float)
        if self.exclude_current == 1:
            start, stop = n - 1 - self.period, n - 1
        else:
            start, stop = n - self.period, n
        if self.source == "close":
            col = "close"
        else:
            col = "high" if self.extreme == "high" else "low"
        win = data[col].astype(float).iloc[start:stop]
        c_t = float(close.iloc[-1])
        if win.isna().any() or np.isnan(c_t):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        R = float(win.max()) if self.extreme == "high" else float(win.min())
        D = R if self.base == "level" else c_t
        if not R > 0 or not D > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if self.scale == "percent":
            self._raw_value = float((c_t - R) / D * 100.0)
            self.confidence = 1.0
            self.debug_info = {"level": R, "divisor": D, "scale": self.scale}
            return
        cl = close.iloc[-(self.vol_period + 1):].to_numpy()
        if np.isnan(cl).any() or not (cl[:-1] > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = cl[1:] / cl[:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        if s == 0:
            self._raw_value = 0.0
        else:
            self._raw_value = float((c_t - R) / D / s)
        self.confidence = 1.0
        self.debug_info = {"level": R, "divisor": D, "std": s, "scale": self.scale}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.scale == "percent":
            return self.period + self.exclude_current
        return max(self.period + self.exclude_current, self.vol_period + 1)




class PastPredictivePowerWeightedCompositeComponent(SubStrategyComponent):
    """
    Four price effects, weighted by how well each predicted the realised forward return over a past window.

    Signals on bar i (closes only):
        s1(i) = close[i] / close[i - return_period] - 1                         (momentum)
        s2(i) = -(close[i] / close[i - reversal_period] - 1)                    (reversal)
        s3(i) = close[i] / max(close[i - high_period + 1 .. i]) - 1             (distance from high)
        s4(i) = -std_ddof1(r[i - vol_period + 1 .. i]), r[j] = close[j]/close[j-1] - 1   (volatility level)
    z_k(t) = (s_k(t) - mean(s_k[t-z_window+1 .. t])) / std_ddof1(same window), 0 when that std is 0.
    Training rows: i = t - corr_lookback .. t - horizon, y(i) = close[i + horizon] / close[i] - 1.
    w_k = Pearson corr(s_k(i), y(i)) over the training rows, 0 when either side is flat.
    weighting "correlation" (default): sum_k w_k z_k(t) / sum_k |w_k|, 0 when sum |w_k| = 0.
    weighting "best":   sign(w_k*) z_k*(t), k* = argmax |w_k| (first of s1..s4 on a tie); 0 when all w_k = 0.
    weighting "single": w_k z_k(t), k the effect named by `signal`
                        ("momentum" s1, "reversal" s2, "high" s3, "volatility" s4).
    weighting "regression": 100 sum_k b_k x_k(t), x_k = (s_k - m_k) / sd_k with m_k, sd_k (ddof 1) over the
                        training rows (signals with sd_k = 0 dropped), b_k the OLS slopes of y on the x_k with an
                        intercept; 0 when every signal is dropped.

    Range & sign: "correlation", "best" and "single" are signed, with abs at most max |z_k(t)| (about 19.05 at
    z_window 365). "single" grows with the effect's strength and with |w_k|, and its sign flips when the effect
    recently worked in reverse. "regression" is unbounded and signed.
    Warm-up: max(z_window - 1, corr_lookback) + max(return_period, reversal_period, high_period - 1, vol_period)
    + 1 rows (455), bar t included.
    NaN: a NaN close, or a close not above 0, in the last warm-up rows gives NaN.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last warm-up rows of data, ending at bar t.
    The latest forward return used is y(t - horizon) = close[t] / close[t - horizon] - 1, which is fully realised
    at bar t's close.
    """

    _SIGNALS = ("momentum", "reversal", "high", "volatility")

    def __init__(self, name="PastPredictivePowerComposite", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters
        self.return_period = int(p.get("return_period", 28))
        self.reversal_period = int(p.get("reversal_period", 1))
        self.high_period = int(p.get("high_period", 90))
        self.vol_period = int(p.get("vol_period", 30))
        self.z_window = int(p.get("z_window", 365))
        self.corr_lookback = int(p.get("corr_lookback", 365))
        self.horizon = int(p.get("horizon", 5))
        self.weighting = p.get("weighting", "correlation")
        self.signal = p.get("signal", "momentum")
        if self.return_period < 1:
            raise ValueError(f"return_period must be >= 1, got {self.return_period}")
        if self.reversal_period < 1:
            raise ValueError(f"reversal_period must be >= 1, got {self.reversal_period}")
        if self.high_period < 2:
            raise ValueError(f"high_period must be >= 2, got {self.high_period}")
        if self.vol_period < 2:
            raise ValueError(f"vol_period must be >= 2, got {self.vol_period}")
        if self.z_window < 2:
            raise ValueError(f"z_window must be >= 2, got {self.z_window}")
        if self.horizon < 1:
            raise ValueError(f"horizon must be >= 1, got {self.horizon}")
        if self.corr_lookback - self.horizon < 2:
            raise ValueError("corr_lookback - horizon must be >= 2")
        if self.weighting not in ("correlation", "best", "single", "regression"):
            raise ValueError(f"unknown weighting {self.weighting!r}")
        if self.signal not in self._SIGNALS:
            raise ValueError(f"unknown signal {self.signal!r}")
        if self.weighting == "regression" and self.corr_lookback - self.horizon < 5:
            raise ValueError("regression needs corr_lookback - horizon >= 5")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-n:]
        self.confidence = 1.0
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            return
        t = n - 1
        first = t - max(self.z_window - 1, self.corr_lookback)
        S = np.full((4, n), np.nan)
        for i in range(first, n):
            S[0, i] = c[i] / c[i - self.return_period] - 1.0
            S[1, i] = -(c[i] / c[i - self.reversal_period] - 1.0)
            S[2, i] = c[i] / np.max(c[i - self.high_period + 1:i + 1]) - 1.0
            r = c[i - self.vol_period + 1:i + 1] / c[i - self.vol_period:i] - 1.0
            S[3, i] = -float(np.std(r, ddof=1))

        z = np.zeros(4)
        for k in range(4):
            win = S[k, t - self.z_window + 1:t + 1]
            sd = float(np.std(win, ddof=1))
            z[k] = (S[k, t] - float(win.mean())) / sd if sd > 0 else 0.0

        tr = np.arange(t - self.corr_lookback, t - self.horizon + 1)
        y = c[tr + self.horizon] / c[tr] - 1.0
        X = S[:, tr]

        w = np.zeros(4)
        dy = y - y.mean()
        syy = float(np.sum(dy * dy))
        for k in range(4):
            dx = X[k] - X[k].mean()
            sxx = float(np.sum(dx * dx))
            if sxx > 0 and syy > 0:
                w[k] = float(np.sum(dx * dy)) / np.sqrt(sxx * syy)

        if self.weighting == "correlation":
            den = float(np.sum(np.abs(w)))
            out = float(np.sum(w * z)) / den if den > 0 else 0.0
        elif self.weighting == "best":
            a = np.abs(w)
            if not (a > 0).any():
                out = 0.0
            else:
                k = int(np.argmax(a))
                out = float(np.sign(w[k]) * z[k])
        elif self.weighting == "single":
            k = self._SIGNALS.index(self.signal)
            out = float(w[k] * z[k])
        else:
            cols, xt = [], []
            for k in range(4):
                m = float(X[k].mean())
                sd = float(np.std(X[k], ddof=1))
                if sd > 0:
                    cols.append((X[k] - m) / sd)
                    xt.append((S[k, t] - m) / sd)
            if not cols:
                out = 0.0
            else:
                A = np.column_stack([np.ones(len(y))] + cols)
                coef = np.linalg.lstsq(A, y, rcond=None)[0]
                out = 100.0 * float(np.dot(coef[1:], np.array(xt)))

        self._raw_value = float(out)
        self.debug_info = {'weights': w.tolist(), 'z': z.tolist(), 'weighting': self.weighting,
                           'signal': self.signal}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return (max(self.z_window - 1, self.corr_lookback)
                + max(self.return_period, self.reversal_period, self.high_period - 1, self.vol_period) + 1)


class SignalPredictivePowerComponent(SubStrategyComponent):
    """
    Trailing predictive power of one signal: how well it has forecast the return that followed it.

        L = corr_lookback, h = horizon
        training rows: i = t-L .. t-h  (L - h + 1 rows)
        y(i) = close[i+h] / close[i] - 1
        signal = "momentum" (default): s(i) = close[i] / close[i-return_period] - 1
        signal = "reversal":           s(i) = -(close[i] / close[i-reversal_period] - 1)
        signal = "high":               s(i) = close[i] / max(close[i-high_period+1 .. i]) - 1
        signal = "volatility":         s(i) = -std (ddof 1) of the vol_period returns close[j]/close[j-1]-1,
                                              j = i-vol_period+1 .. i
        raw_value = Pearson corr of s(i) with y(i) over the training rows; 0 when s or y is flat there

    Range: -1 to +1, signed. It is positive when a high signal was followed by a higher return (the signal worked).
    It is negative when the signal worked in reverse, and near 0 when it did not predict.
    It is graded and continuous in the closes.
    Warm-up: corr_lookback + D + 1 rows, bar t included. D is the chosen signal's lag: return_period,
    reversal_period, high_period - 1 or vol_period (394 at the defaults).

    NaN: a NaN close, or a close not above 0, in those rows gives NaN.
    Building the component raises for return_period < 1, reversal_period < 1, high_period < 2, vol_period < 2,
    horizon < 1, corr_lookback - horizon < 2, or a signal other than "momentum", "reversal", "high" or
    "volatility".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last corr_lookback + D + 1 rows, bar t being the
    last row. The latest forward return y(t-h) = close[t]/close[t-h] - 1 ends at bar t, so no row after t is read.
    """

    def __init__(self, name="SignalPredictivePower", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters
        self.return_period = int(p.get("return_period", 28))
        self.reversal_period = int(p.get("reversal_period", 1))
        self.high_period = int(p.get("high_period", 90))
        self.vol_period = int(p.get("vol_period", 30))
        self.corr_lookback = int(p.get("corr_lookback", 365))
        self.horizon = int(p.get("horizon", 5))
        self.signal = p.get("signal", "momentum")
        if self.return_period < 1:
            raise ValueError(f"SignalPredictivePowerComponent: return_period must be >= 1, got {self.return_period}")
        if self.reversal_period < 1:
            raise ValueError(
                f"SignalPredictivePowerComponent: reversal_period must be >= 1, got {self.reversal_period}")
        if self.high_period < 2:
            raise ValueError(f"SignalPredictivePowerComponent: high_period must be >= 2, got {self.high_period}")
        if self.vol_period < 2:
            raise ValueError(f"SignalPredictivePowerComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.horizon < 1:
            raise ValueError(f"SignalPredictivePowerComponent: horizon must be >= 1, got {self.horizon}")
        if self.corr_lookback - self.horizon < 2:
            raise ValueError("SignalPredictivePowerComponent: corr_lookback - horizon must be >= 2")
        if self.signal not in ("momentum", "reversal", "high", "volatility"):
            raise ValueError(f"SignalPredictivePowerComponent: unknown signal {self.signal!r}")
        self._raw_value = 0.0

    def _lag(self):
        if self.signal == "momentum":
            return self.return_period
        if self.signal == "reversal":
            return self.reversal_period
        if self.signal == "high":
            return self.high_period - 1
        return self.vol_period

    def _signal_at(self, c, pos):
        if self.signal == "momentum":
            return c[pos] / c[pos - self.return_period] - 1.0
        if self.signal == "reversal":
            return -(c[pos] / c[pos - self.reversal_period] - 1.0)
        if self.signal == "high":
            return c[pos] / np.max(c[pos - self.high_period + 1:pos + 1]) - 1.0
        r = c[pos - self.vol_period + 1:pos + 1] / c[pos - self.vol_period:pos] - 1.0
        return -float(np.std(r, ddof=1))

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        d = self._lag()
        h = self.horizon
        xs = []
        ys = []
        for k in range(self.corr_lookback - h + 1):
            pos = d + k
            xs.append(self._signal_at(c, pos))
            ys.append(c[pos + h] / c[pos] - 1.0)
        x = np.array(xs, dtype=float)
        y = np.array(ys, dtype=float)
        if x.max() == x.min() or y.max() == y.min():
            corr = 0.0
        else:
            dx = x - x.mean()
            dy = y - y.mean()
            den = float(np.sqrt(np.sum(dx * dx) * np.sum(dy * dy)))
            corr = 0.0 if not den > 0 else float(np.clip(np.sum(dx * dy) / den, -1.0, 1.0))
        self._raw_value = float(corr)
        self.confidence = 1.0
        self.debug_info = {"signal": self.signal, "rows": len(xs), "signal_now": float(self._signal_at(c, n - 1))}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.corr_lookback + self._lag() + 1


class ExcessPredictivePowerZComponent(SubStrategyComponent):
    """
    The excess past predictive power of one signal, times that signal's current z-score:

        signal = "high" (default): s(i) = close[i] / max(close[i-high_period+1 .. i]) - 1
        signal = "volatility":     s(i) = -std (ddof 1) of r[j] = close[j] / close[j-1] - 1, j = i-vol_period+1 .. i
        y(i) = close[i+horizon] / close[i] - 1
        w(u) = Pearson corr of s(i) with y(i) over i = u-corr_lookback .. u-horizon (0 when either side is flat)
        wbar(t) = mean of w(t-mean_window) .. w(t-1)
        z(t) = (s(t) - mean) / std (ddof 1) of s over bars t-z_window+1 .. t (0 when s is flat there)
        raw_value = (w(t) - wbar(t)) x z(t)

    Signed. Its absolute value is at most 2 x (z_window-1)/sqrt(z_window), about 38.1. It is positive when the
    signal's power is above its usual level and the signal sits above its mean, or when the power is below usual
    and the signal sits below its mean. Graded, continuous in the closes. signal "high" is the original output,
    unchanged. vol_period is read only by "volatility".
    Warm-up: max(mean_window + corr_lookback, z_window - 1) + D + 1 rows, bar t included, with D = high_period - 1
    ("high") or vol_period ("volatility"). That is 820 at the defaults and 761 for "volatility" with vol_period 30.

    NaN: a NaN close, or a close not above 0, in the last (warm-up) rows gives NaN.
    Building raises for high_period < 2, horizon < 1, corr_lookback - horizon < 2, z_window < 2, mean_window < 1,
    vol_period < 2, or a signal other than "high" or "volatility".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last (warm-up) rows of data, ending at bar t (the
    last row). The forward return y(i) is used only for i <= u - horizon <= t - horizon, so the latest close it
    reads is close[t].
    """

    def __init__(self, name="ExcessPredictivePowerZ", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters
        self.high_period = int(p.get("high_period", 90))
        self.corr_lookback = int(p.get("corr_lookback", 365))
        self.horizon = int(p.get("horizon", 5))
        self.z_window = int(p.get("z_window", 365))
        self.mean_window = int(p.get("mean_window", 365))
        self.signal = p.get("signal", "high")
        self.vol_period = int(p.get("vol_period", 30))
        if self.high_period < 2:
            raise ValueError(f"ExcessPredictivePowerZComponent: high_period must be >= 2, got {self.high_period}")
        if self.horizon < 1:
            raise ValueError(f"ExcessPredictivePowerZComponent: horizon must be >= 1, got {self.horizon}")
        if self.corr_lookback - self.horizon < 2:
            raise ValueError("ExcessPredictivePowerZComponent: corr_lookback - horizon must be >= 2")
        if self.z_window < 2:
            raise ValueError(f"ExcessPredictivePowerZComponent: z_window must be >= 2, got {self.z_window}")
        if self.mean_window < 1:
            raise ValueError(f"ExcessPredictivePowerZComponent: mean_window must be >= 1, got {self.mean_window}")
        if self.vol_period < 2:
            raise ValueError(f"ExcessPredictivePowerZComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.signal not in ("high", "volatility"):
            raise ValueError(
                f"ExcessPredictivePowerZComponent: signal must be 'high' or 'volatility', got {self.signal!r}")
        self._raw_value = 0.0

    def _lead(self):
        return self.high_period - 1 if self.signal == "high" else self.vol_period

    @staticmethod
    def _corr(x, y):
        if x.max() == x.min() or y.max() == y.min():
            return 0.0
        xm = x - x.mean()
        ym = y - y.mean()
        den = np.sqrt(np.sum(xm * xm) * np.sum(ym * ym))
        if not den > 0:
            return 0.0
        return float(np.sum(xm * ym) / den)

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n_rows = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n_rows:]
        if np.isnan(c).any() or (c <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = n_rows - 1
        D = self._lead()
        L, h, zw, mw = self.corr_lookback, self.horizon, self.z_window, self.mean_window

        s = np.full(n_rows, np.nan)
        if self.signal == "high":
            win = np.lib.stride_tricks.sliding_window_view(c, self.high_period)
            s[D:] = c[D:] / win.max(axis=1) - 1.0
        else:
            r = c[1:] / c[:-1] - 1.0
            win = np.lib.stride_tricks.sliding_window_view(r, self.vol_period)
            s[D:] = -win.std(axis=1, ddof=1)

        y = np.full(n_rows, np.nan)
        y[: n_rows - h] = c[h:] / c[: n_rows - h] - 1.0

        def w_at(u):
            lo, hi = u - L, u - h + 1
            return self._corr(s[lo:hi], y[lo:hi])

        w_t = w_at(t)
        wbar = float(np.mean([w_at(u) for u in range(t - mw, t)]))

        zs = s[t - zw + 1: t + 1]
        if zs.max() == zs.min():
            z = 0.0
        else:
            sd = float(np.std(zs, ddof=1))
            z = float((s[t] - zs.mean()) / sd) if sd > 0 else 0.0

        self._raw_value = float((w_t - wbar) * z)
        self.confidence = 1.0
        self.debug_info = {"w": w_t, "wbar": wbar, "z": z, "signal": self.signal}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.mean_window + self.corr_lookback, self.z_window - 1) + self._lead() + 1


class VolScaledBreakAboveHighComponent(SubStrategyComponent):
    """
    How far the close has broken above the prior high, in usual step-bar moves, on every bar:

        H = max(high[t - period] .. high[t - 1])                         (bar t excluded)
        m = mean over k = 0 .. steps-1 of abs(close[t - k*step] / close[t - (k+1)*step] - 1)
        raw_value = max(0, close[t] - H) / close[t] / m                  (0 when m = 0)

    With the defaults (period 480, step 24, steps 30) on 1h bars: the break above the prior 20-day high,
    as a fraction of the close, divided by the mean absolute daily return over the last 30 daily steps.
    Range: 0 and up, unbounded above, never negative. It is 0 while close[t] <= H and grows continuously
    as the close sits further above the prior high, in usual moves. Graded, one-sided, with no direction.
    m = 0 happens only when close[t] = close[t-step]. Then high[t-step] >= close[t] lies inside the prior
    window, so the numerator is 0 too, and the output is 0.
    Warm-up: max(period + 1, step * steps + 1) rows, bar t included (721 at the defaults).

    WHY THIS CANNOT LEAK: it reads the `high` column of rows t-period .. t-1 and the `close` column of
    rows t, t-step, ..., t-steps*step, all at or before bar t (the last row of data). Each value is known
    at its bar's close.

    NaN: a NaN high in the prior window, a NaN close[t] or a NaN among the closes used gives NaN. A close
    not above 0 among them gives NaN (never on real bars). Building the component raises for a period,
    step or steps below 1.
    """

    def __init__(self, name="VolScaledBreakAboveHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 480))
        if self.period < 1:
            raise ValueError(f"VolScaledBreakAboveHighComponent: period must be >= 1, got {self.period}")
        self.step = int(self.parameters.get("step", 24))
        if self.step < 1:
            raise ValueError(f"VolScaledBreakAboveHighComponent: step must be >= 1, got {self.step}")
        self.steps = int(self.parameters.get("steps", 30))
        if self.steps < 1:
            raise ValueError(f"VolScaledBreakAboveHighComponent: steps must be >= 1, got {self.steps}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        high = data['high'].astype(float).to_numpy()
        close = data['close'].astype(float).to_numpy()
        n = len(close)
        prior = high[n - 1 - self.period:n - 1]
        c = close[n - 1]
        if np.isnan(prior).any() or np.isnan(c) or not c > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        h = float(prior.max())
        idx = [n - 1 - k * self.step for k in range(self.steps + 1)]
        pts = close[idx]
        if np.isnan(pts).any() or not (pts > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        moves = np.abs(pts[:-1] / pts[1:] - 1.0)
        m = float(moves.mean())
        brk = max(0.0, c - h) / c
        self._raw_value = float(brk / m) if m > 0 else 0.0
        self.confidence = 1.0
        self.debug_info = {'prior_high': h, 'break_frac': brk, 'mean_abs_move': m}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.period + 1, self.step * self.steps + 1)


class MeanAbsReturnComponent(SubStrategyComponent):
    """
    The usual size of a `period`-bar move, on every bar:

        r(i) = close[i] / close[i - period] - 1,  i = t - window + 1 .. t   (bar t included)
        raw_value = (1 / window) x sum over those i of abs(r(i))

    The returns overlap: one is taken ending at each of the last `window` bars.
    Range & sign: 0 and up, unbounded above, never negative; no direction. It grows with the coin's
    usual `period`-bar move. Units: a fraction of price (a simple return, not percent).
    Warm-up: window + period rows, bar t included (744 at the defaults).
    NaN: a NaN close anywhere in the last window + period rows gives NaN. A close not above 0 there
    gives NaN (never on real bars). A missing `close` column raises.
    Building the component raises for a period below 1 or a window below 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last window + period rows of data.
    Those are bars t - window - period + 1 .. t, and the last row is bar t. A bar's close is known at
    that bar's close.
    """

    def __init__(self, name="MeanAbsReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 24))
        if self.period < 1:
            raise ValueError(f"MeanAbsReturnComponent: period must be >= 1, got {self.period}")
        self.window = int(self.parameters.get("window", 720))
        if self.window < 1:
            raise ValueError(f"MeanAbsReturnComponent: window must be >= 1, got {self.window}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.window + self.period
        c = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
        else:
            r = c[self.period:] / c[:-self.period] - 1.0
            self._raw_value = float(np.mean(np.abs(r)))
        self.confidence = 1.0
        self.debug_info = {'period': self.period, 'window': self.window}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self.period


class MeanAbsScaledFallTimesRiseComponent(SubStrategyComponent):
    """
    A fall in usual moves times a prior rise, on every bar:

        F = close[t] / close[t - fall_period] - 1
        m = mean over i = t-window+1 .. t of abs(close[i] / close[i - fall_period] - 1)   (bar t included)
        R = close[t - rise_lag] / close[t - rise_lag - rise_period] - 1
        raw_value = max(0, -F / m) x max(0, R) x 100      (first factor 0 when m = 0)

    rise_lag 0 (default) ends the rise at bar t: this is the original output, unchanged. rise_lag 1 ends it at bar t-1,
    so it is the rise before the falling bar.
    Range: 0 and up, unbounded above, never negative, no direction. It is 0 unless the fall_period-bar return is negative
    and R is positive, and it grows with both.
    Warm-up: max(window + fall_period, rise_period + rise_lag + 1) rows, bar t included (744 at the defaults).
    NaN: a NaN close in those rows gives NaN; a close not above 0 there gives NaN (never on real bars). m = 0 gives 0.
    Building the component raises for fall_period < 1, window < 1, rise_period < 1 or rise_lag < 0.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(window + fall_period,
    rise_period + rise_lag + 1) rows of data, the last of which is bar t; no later row exists in data.
    """

    def __init__(self, name="MeanAbsScaledFallTimesRise", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.fall_period = int(self.parameters.get("fall_period", 24))
        self.window = int(self.parameters.get("window", 720))
        self.rise_period = int(self.parameters.get("rise_period", 720))
        self.rise_lag = int(self.parameters.get("rise_lag", 0))
        if self.fall_period < 1:
            raise ValueError(f"MeanAbsScaledFallTimesRiseComponent: fall_period must be >= 1, got {self.fall_period}")
        if self.window < 1:
            raise ValueError(f"MeanAbsScaledFallTimesRiseComponent: window must be >= 1, got {self.window}")
        if self.rise_period < 1:
            raise ValueError(f"MeanAbsScaledFallTimesRiseComponent: rise_period must be >= 1, got {self.rise_period}")
        if self.rise_lag < 0:
            raise ValueError(f"MeanAbsScaledFallTimesRiseComponent: rise_lag must be >= 0, got {self.rise_lag}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        last = len(c) - 1
        fp = self.fall_period
        fall = c[last] / c[last - fp] - 1.0
        cur = c[len(c) - self.window:]
        prev = c[len(c) - self.window - fp:len(c) - fp]
        m = float(np.mean(np.abs(cur / prev - 1.0)))
        first = 0.0 if m == 0 else max(0.0, -fall / m)
        rise = c[last - self.rise_lag] / c[last - self.rise_lag - self.rise_period] - 1.0
        second = max(0.0, rise)
        self._raw_value = float(first * second * 100.0)
        self.confidence = 1.0
        self.debug_info = {'fall': float(fall), 'mean_abs_move': m, 'rise': float(rise)}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.window + self.fall_period, self.rise_period + self.rise_lag + 1)


class HighProximityScaledReturnComponent(SubStrategyComponent):
    """
    The return_period-bar return in usual return_period-bar moves, weighted by the nearness of the close to
    its recent closing high:

        H = max(close[t - period + 1 .. t])                                   (bar t included)
        D = max(0, (H - close[t]) / H * 100)                                  (percent below the high)
        W = (1 / (1 + D)) ** power
        r(i) = close[i] / close[i - return_period] - 1
        m = mean(abs(r(i)) for i in t - window + 1 .. t)                      (bar t included)
        raw_value = W * r(t) / m        (0 when m == 0)

    Range & sign: signed like r(t), unbounded in practice. abs(value) <= window, because r(t) is one of the
    window returns in m and W <= 1. At a new high W = 1; W shrinks toward 0 far below the high.
    Graded: continuous in the closes.
    Warm-up: max(period, window + return_period) rows, bar t included (744 at the defaults).
    NaN: a NaN close, or a close not above 0, in those rows gives NaN. m == 0 gives 0.
    Building the component raises for period < 2, return_period < 1, window < 1 or power not above 0.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, window + return_period)
    rows of data, the last of which is bar t; a close is known at its bar's close.
    """

    def __init__(self, name="HighProximityScaledReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 720))
        if self.period < 2:
            raise ValueError(f"HighProximityScaledReturnComponent: period must be >= 2, got {self.period}")
        self.return_period = int(self.parameters.get("return_period", 24))
        if self.return_period < 1:
            raise ValueError(
                f"HighProximityScaledReturnComponent: return_period must be >= 1, got {self.return_period}")
        self.window = int(self.parameters.get("window", 720))
        if self.window < 1:
            raise ValueError(f"HighProximityScaledReturnComponent: window must be >= 1, got {self.window}")
        self.power = float(self.parameters.get("power", 2.0))
        if not self.power > 0:
            raise ValueError(f"HighProximityScaledReturnComponent: power must be above 0, got {self.power}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        high = float(c[-self.period:].max())
        dist = max(0.0, (high - c[-1]) / high * 100.0)
        w = (1.0 / (1.0 + dist)) ** self.power
        rets = c[self.return_period:] / c[:-self.return_period] - 1.0
        recent = rets[-self.window:]
        m = float(np.abs(recent).mean())
        ret = float(recent[-1])
        self._raw_value = 0.0 if m == 0 else float(w * ret / m)
        self.confidence = 1.0
        self.debug_info = {'high': high, 'distance_pct': dist, 'weight': w, 'return': ret, 'mean_abs': m}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.window + self.return_period)


class MeanAbsScaledReturnComponent(SubStrategyComponent):
    """
    A move counted in usual moves, on every bar:

        x = (close[t] / close[t - period] - 1) / m
        base = "mean_abs_return" (default):
            m = mean over i = t-window+1 .. t of abs(close[i] / close[i-period] - 1)
        base = "mean_relative_range":
            m = mean over i = t-window+1 .. t of (high[i] - low[i]) / close[i]
        x = 0 when m = 0
        form = "ratio" (default): raw_value = x
        form = "centred":         raw_value = x - 1

    The defaults (base "mean_abs_return", form "ratio") are the original output, unchanged.
    "centred" reads 0 at a move of exactly one usual move, below 0 for smaller moves (falls included)
    and grows linearly above it.
    Range: "ratio" is signed like the period-bar return; with "mean_abs_return" its size is at most
    window. "centred" is the same minus 1.
    Warm-up: window + period rows with "mean_abs_return"; max(window, period + 1) with
    "mean_relative_range".

    WHY THIS CANNOT LEAK: it reads only the close (and, with "mean_relative_range", the high and the
    low) of the rows up to and including bar t (the last row of data). That covers at most the last
    window + period rows, and each value is known at its bar's close.

    NaN: a NaN in any value read gives NaN, and so does a close not above 0 among them (never on real
    bars). m = 0 gives x = 0 (never on real bars).
    Building raises for period < 1, window < 1, an unknown base or an unknown form.
    """

    def __init__(self, name="MeanAbsScaledReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 24))
        if self.period < 1:
            raise ValueError(f"MeanAbsScaledReturnComponent: period must be >= 1, got {self.period}")
        self.window = int(self.parameters.get("window", 720))
        if self.window < 1:
            raise ValueError(f"MeanAbsScaledReturnComponent: window must be >= 1, got {self.window}")
        self.base = self.parameters.get("base", "mean_abs_return")
        if self.base not in ("mean_abs_return", "mean_relative_range"):
            raise ValueError(
                f"MeanAbsScaledReturnComponent: base must be 'mean_abs_return' or 'mean_relative_range', got {self.base!r}")
        self.form = self.parameters.get("form", "ratio")
        if self.form not in ("ratio", "centred"):
            raise ValueError(f"MeanAbsScaledReturnComponent: form must be 'ratio' or 'centred', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float).to_numpy()
        n = len(close)
        t = n - 1
        p = self.period
        w = self.window
        if self.base == "mean_abs_return":
            seg = close[n - (w + p):]
            if np.isnan(seg).any() or (seg <= 0).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            rets = seg[p:] / seg[:-p] - 1.0
            m = float(np.mean(np.abs(rets)))
            r = float(rets[-1])
        else:
            high = data["high"].astype(float).to_numpy()
            low = data["low"].astype(float).to_numpy()
            cl = close[n - w:]
            hi = high[n - w:]
            lo = low[n - w:]
            c0 = close[t - p]
            if (np.isnan(cl).any() or np.isnan(hi).any() or np.isnan(lo).any() or np.isnan(c0)
                    or (cl <= 0).any() or not c0 > 0):
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            m = float(np.mean((hi - lo) / cl))
            r = float(close[t] / c0 - 1.0)
        x = 0.0 if m == 0 else r / m
        if self.form == "centred":
            x = x - 1.0
        self._raw_value = float(x)
        self.confidence = 1.0
        self.debug_info = {"return": r, "usual_move": m, "base": self.base, "form": self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "mean_abs_return":
            return self.window + self.period
        return max(self.window, self.period + 1)




class MeanAbsoluteMoveRankComponent(SubStrategyComponent):
    """
    Rank of the mean absolute one-bar move within its own recent past, on every bar:

        r[j]  = close[j] / close[j-1] - 1
        m(i)  = mean(abs(r[j]) for j = i - period + 1 .. i)        (bar i's return included)
        raw_value = (number of i in t - lookback + 1 .. t with m(i) <= m(t)) / lookback

    Range: above 0, up to 1, in steps of 1/lookback. It is never negative and has no direction. It is 1 when
    today's mean absolute move is the highest of the lookback. It is 1/lookback when it is the lowest, because
    the count includes m(t) itself. It grows as the mean absolute move rises above its usual level. Stateless
    and unsmoothed.
    Warm-up: period + lookback rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + lookback rows of data, the last
    of which is bar t; every m(i) ends at a bar i <= t.

    NaN: a NaN close in the last period + lookback rows gives NaN. A close not above 0 there gives NaN (never on
    real bars).
    Building the component raises for a period below 1 or a lookback below 2.
    """

    def __init__(self, name="MeanAbsMoveRank", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 168))
        if self.period < 1:
            raise ValueError(f"MeanAbsoluteMoveRankComponent: period must be >= 1, got {self.period}")
        self.lookback = int(self.parameters.get("lookback", 720))
        if self.lookback < 2:
            raise ValueError(f"MeanAbsoluteMoveRankComponent: lookback must be >= 2, got {self.lookback}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        a = np.abs(c[1:] / c[:-1] - 1.0)          # n - 1 = period + lookback - 1 returns
        m = np.empty(self.lookback)
        for k in range(self.lookback):
            m[k] = float(np.sum(a[k:k + self.period])) / self.period
        cur = m[-1]
        rank = float(np.sum(m <= cur)) / self.lookback
        self._raw_value = float(rank)
        self.confidence = 1.0
        self.debug_info = {'mean_abs_move': float(cur), 'rank': rank}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.lookback




class LowProximityScaledRiseComponent(SubStrategyComponent):
    """
    Today's rise in usual one-bar moves, weighted by the nearness of the close to its recent closing low:

        r(j)  = close[j] / close[j-1] - 1
        s     = std (ddof 1) of r(j), j = t-vol_period+1 .. t        (bar t's return included)
        Lo    = min(close[t-period+1 .. t])                          (bar t included)
        D     = (close[t] - Lo) / Lo x 100                           (>= 0, since Lo includes close[t])
        raw_value = max(0, r(t) / s) x 1 / (1 + D)                   (first factor 0 when s = 0)

    Range: 0 and up, unbounded above, never negative, no direction. It is 0 on down and flat bars and grows with
    the size of the rise in usual moves and with the nearness of the close to its low. The weight is in (0, 1] and
    equals 1 at the low.
    Warm-up: max(vol_period + 1, period) rows, bar t included.
    NaN: a NaN close in the last max(vol_period + 1, period) rows gives NaN. A Lo or a return base close not above
    0 gives NaN (never on real bars). s = 0 gives 0.
    Building raises for vol_period < 2 or period < 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(vol_period + 1, period) rows of data,
    the last of which is bar t; no later row exists in what it is given.
    """

    def __init__(self, name="LowProximityScaledRise", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"LowProximityScaledRiseComponent: vol_period must be >= 2, got {self.vol_period}")
        self.period = int(self.parameters.get("period", 90))
        if self.period < 2:
            raise ValueError(f"LowProximityScaledRiseComponent: period must be >= 2, got {self.period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rc = c[-(self.vol_period + 1):]
        bases = rc[:-1]
        if not (bases > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = rc[1:] / bases - 1.0
        s = float(np.std(rets, ddof=1))
        lo = float(np.min(c[-self.period:]))
        if not lo > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        d = (float(c[-1]) - lo) / lo * 100.0
        w = 1.0 / (1.0 + d)
        first = max(0.0, float(rets[-1]) / s) if s > 0 else 0.0
        self._raw_value = float(first * w)
        self.confidence = 1.0
        self.debug_info = {"ret": float(rets[-1]), "std": s, "low": lo, "D": d, "weight": w}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.vol_period + 1, self.period)




class FallGatedRangeMultipleComponent(SubStrategyComponent):
    """
    The range of a fall stretch, in multiples of its own average, read at e = t - lag:

        e = t - lag                                          (lag 0, the default: e = t)
        S(i) = max(high[i-period+1 .. i]) - min(low[i-period+1 .. i])
        M = mean(S(e-base_period+1) .. S(e))
        G = 1 when close[e] < close[e-fall_period], else 0
        raw_value = G x S(e) / M        (0.0 when M is 0)

    Range & sign: 0 and up, at most base_period (M includes S(e)), never negative, no direction. It is 1 when
    the stretch's range equals its mean and 0 when close[e] is not below close[e-fall_period]. lag 0 is the
    original output, unchanged.
    Warm-up: max(base_period + period - 1, fall_period + 1) + lag rows, bar t included.
    NaN: a NaN high or low in bars e-base_period-period+2 .. e, or a NaN close[e] or close[e-fall_period],
    gives NaN, whatever the gate. A mean of 0 gives 0.0 (S(e) is then 0 too).
    Building the component raises for period < 1, base_period < 1, fall_period < 1 or lag < 0.

    WHY THIS CANNOT LEAK: it reads only the rows up to and including bar t (the last row of data), and of them
    only bars up to e = t - lag: high and low of bars e-base_period-period+2 .. e, and close of bars
    e-fall_period and e. Each is known at its bar's close.
    """

    def __init__(self, name="FallGatedRangeMultiple", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 6))
        self.base_period = int(self.parameters.get("base_period", 180))
        self.fall_period = int(self.parameters.get("fall_period", 6))
        self.lag = int(self.parameters.get("lag", 0))
        if self.period < 1:
            raise ValueError(f"FallGatedRangeMultipleComponent: period must be >= 1, got {self.period}")
        if self.base_period < 1:
            raise ValueError(f"FallGatedRangeMultipleComponent: base_period must be >= 1, got {self.base_period}")
        if self.fall_period < 1:
            raise ValueError(f"FallGatedRangeMultipleComponent: fall_period must be >= 1, got {self.fall_period}")
        if self.lag < 0:
            raise ValueError(f"FallGatedRangeMultipleComponent: lag must be >= 0, got {self.lag}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        e = n - 1 - self.lag
        high = data['high'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        close = data['close'].astype(float).to_numpy()
        start = e - self.base_period - self.period + 2
        h = high[start:e + 1]
        lo = low[start:e + 1]
        c_e = close[e]
        c_b = close[e - self.fall_period]
        if np.isnan(h).any() or np.isnan(lo).any() or np.isnan(c_e) or np.isnan(c_b):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        hmax = pd.Series(h).rolling(self.period).max().to_numpy()[self.period - 1:]
        lmin = pd.Series(lo).rolling(self.period).min().to_numpy()[self.period - 1:]
        s = hmax - lmin
        s_e = float(s[-1])
        mean_s = float(np.mean(s))
        gate = 1.0 if c_e < c_b else 0.0
        if mean_s == 0:
            value = 0.0
        else:
            value = gate * s_e / mean_s
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'gate': gate, 'stretch_range': s_e, 'mean_range': mean_s, 'lag': self.lag}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.base_period + self.period - 1, self.fall_period + 1) + self.lag


class ScaledFallRangeMultipleComponent(SubStrategyComponent):
    """
    A stretch's move in usual moves, times its range in usual ranges, on every bar:

        e = t - lag
        R = close[e] / close[e - period] - 1
        r(i) = close[i] / close[i - period] - 1,            i = e - window + 1 .. e
        scale = "mean_abs" (default): m = mean(abs(r(i)))
        scale = "std":                m = std (ddof 1) of r(i)
        S(i) = max(high[i - period + 1 .. i]) - min(low[i - period + 1 .. i])
        B = mean(S(i)),                                     i = e - window + 1 .. e
        side = "down" (default): raw_value = max(0, -R / m) x S(e) / B
        side = "up":             raw_value = max(0,  R / m) x S(e) / B
        raw_value = 0.0 when m = 0 or B = 0

    With period 1, lag 0, window 30, scale "std", side "up":
    max(0, close[t]/close[t-1] - 1) / s30 x (high[t] - low[t]) / mean(high[i] - low[i], i = t-29 .. t).

    Range and sign: 0 and up, never negative, no direction. "down" is 0 when the stretch did not fall, and
    "up" is 0 when it did not rise. The range factor is at most window. The move factor is at most window
    with "mean_abs" and unbounded with "std".
    The defaults (scale "mean_abs", side "down") are the original output, unchanged.
    Warm-up: window + period + lag rows, bar t included.
    NaN: a NaN close in bars e-window-period+1 .. e, or a NaN high or low in bars e-window-period+2 .. e,
    gives NaN, and so does a close not above 0 there (never on real bars).
    Building the component raises for period < 1, lag < 0, window < 1, an unknown scale, scale "std" with
    window < 2, or a side other than "down" or "up".

    WHY THIS CANNOT LEAK: it reads only close, high and low of the rows from e - window - period + 1 up to
    e = t - lag, all at or before bar t (the last row of data). Every value is known at that bar's close.
    """

    def __init__(self, name="ScaledFallRangeMultiple", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 6))
        self.lag = int(self.parameters.get("lag", 6))
        self.window = int(self.parameters.get("window", 180))
        self.scale = self.parameters.get("scale", "mean_abs")
        self.side = self.parameters.get("side", "down")
        if self.period < 1:
            raise ValueError(f"ScaledFallRangeMultipleComponent: period must be >= 1, got {self.period}")
        if self.lag < 0:
            raise ValueError(f"ScaledFallRangeMultipleComponent: lag must be >= 0, got {self.lag}")
        if self.window < 1:
            raise ValueError(f"ScaledFallRangeMultipleComponent: window must be >= 1, got {self.window}")
        if self.scale not in ("mean_abs", "std"):
            raise ValueError(f"ScaledFallRangeMultipleComponent: scale must be 'mean_abs' or 'std', got {self.scale!r}")
        if self.scale == "std" and self.window < 2:
            raise ValueError("ScaledFallRangeMultipleComponent: scale 'std' needs window >= 2")
        if self.side not in ("down", "up"):
            raise ValueError(f"ScaledFallRangeMultipleComponent: side must be 'down' or 'up', got {self.side!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data["close"].astype(float).to_numpy()
        h = data["high"].astype(float).to_numpy()
        lo = data["low"].astype(float).to_numpy()
        p, w = self.period, self.window
        e = len(c) - 1 - self.lag
        cw = c[e - w - p + 1: e + 1]
        hw = h[e - w - p + 2: e + 1]
        lw = lo[e - w - p + 2: e + 1]
        if np.isnan(cw).any() or np.isnan(hw).any() or np.isnan(lw).any() or not (cw > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        idx = np.arange(e - w + 1, e + 1)
        r = c[idx] / c[idx - p] - 1.0
        if self.scale == "std":
            m = float(np.std(r, ddof=1))
        else:
            m = float(np.mean(np.abs(r)))
        S = np.array([np.max(h[i - p + 1: i + 1]) - np.min(lo[i - p + 1: i + 1]) for i in idx])
        B = float(np.mean(S))
        R = float(c[e] / c[e - p] - 1.0)
        if not m > 0 or not B > 0:
            value = 0.0
        else:
            move = -R if self.side == "down" else R
            value = max(0.0, move / m) * float(S[-1]) / B
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"return": R, "m": m, "range": float(S[-1]), "mean_range": B,
                           "scale": self.scale, "side": self.side}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self.period + self.lag


class FallGatedRangeMultipleVolatilityRatioComponent(SubStrategyComponent):
    """
    A fall-gated range multiple times a volatility ratio, on bar t:

        S(i) = max(high[i-period+1 .. i]) - min(low[i-period+1 .. i])
        range_multiple = S(t) / mean(S(t-base_period+1) .. S(t))      (0.0 when that mean is 0)
        r[j] = close[j] / close[j-1] - 1
        s(i) = std (ddof 1) of r[i-vol_period+1 .. i]
        vol_ratio = s(t) / mean(s(t-vol_lookback+1) .. s(t))
        G = 1 if close[t] < close[t-fall_period] else 0
        raw_value = G x range_multiple x vol_ratio

    Range: 0 and up, at most base_period x vol_lookback, never negative; no direction. It is 0 when there is no
    fall over fall_period bars. While the fall lasts it grows continuously with the range multiple and with the
    volatility ratio. Graded inside the gate, and it jumps to 0 at the gate.

    Warm-up: max(base_period + period - 1, fall_period + 1, vol_lookback + vol_period) rows, bar t included
    (402 at the defaults).

    NaN: a NaN high or low in the last base_period + period - 1 rows, or a NaN close in the last
    vol_lookback + vol_period rows or at bar t-fall_period, gives NaN whatever the gate. A close not above 0
    among those rows gives NaN, and so does a mean of s equal to 0 (neither is ever seen on real bars).
    A mean range of 0 gives a range factor of 0.0.
    Building the component raises for period < 1, base_period < 1, fall_period < 1, vol_period < 2,
    or vol_lookback < 1.

    WHY THIS CANNOT LEAK: it reads only the high, low and close of the last get_required_periods() rows of data,
    ending at bar t (the last row), which are all known at bar t's close.
    """

    def __init__(self, name="FallGatedRangeVolRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 6))
        self.base_period = int(self.parameters.get("base_period", 180))
        self.fall_period = int(self.parameters.get("fall_period", 6))
        self.vol_period = int(self.parameters.get("vol_period", 42))
        self.vol_lookback = int(self.parameters.get("vol_lookback", 360))
        if self.period < 1:
            raise ValueError(f"FallGatedRangeMultipleVolatilityRatioComponent: period must be >= 1, got {self.period}")
        if self.base_period < 1:
            raise ValueError(
                f"FallGatedRangeMultipleVolatilityRatioComponent: base_period must be >= 1, got {self.base_period}")
        if self.fall_period < 1:
            raise ValueError(
                f"FallGatedRangeMultipleVolatilityRatioComponent: fall_period must be >= 1, got {self.fall_period}")
        if self.vol_period < 2:
            raise ValueError(
                f"FallGatedRangeMultipleVolatilityRatioComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.vol_lookback < 1:
            raise ValueError(
                f"FallGatedRangeMultipleVolatilityRatioComponent: vol_lookback must be >= 1, got {self.vol_lookback}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        tail = data.iloc[-n:]
        high = tail["high"].astype(float).to_numpy()
        low = tail["low"].astype(float).to_numpy()
        close = tail["close"].astype(float).to_numpy()
        last = n - 1
        p, b, f = self.period, self.base_period, self.fall_period
        v, L = self.vol_period, self.vol_lookback

        hl_start = last - b - p + 2
        cl_start = last - L - v + 1
        if (np.isnan(high[hl_start:]).any() or np.isnan(low[hl_start:]).any()
                or np.isnan(close[cl_start:]).any() or np.isnan(close[last - f])):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if not (close[cl_start:] > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return

        ranges = np.empty(b)
        for k, i in enumerate(range(last - b + 1, last + 1)):
            ranges[k] = high[i - p + 1:i + 1].max() - low[i - p + 1:i + 1].min()
        mean_range = float(ranges.mean())
        range_multiple = float(ranges[-1] / mean_range) if mean_range != 0 else 0.0

        stds = np.empty(L)
        for k, i in enumerate(range(last - L + 1, last + 1)):
            rets = close[i - v + 1:i + 1] / close[i - v:i] - 1.0
            stds[k] = np.std(rets, ddof=1)
        mean_std = float(stds.mean())
        if not mean_std > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        vol_ratio = float(stds[-1] / mean_std)

        gate = 1.0 if close[last] < close[last - f] else 0.0
        self._raw_value = float(gate * range_multiple * vol_ratio)
        self.confidence = 1.0
        self.debug_info = {"gate": gate, "range_multiple": range_multiple, "vol_ratio": vol_ratio}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.base_period + self.period - 1, self.fall_period + 1, self.vol_lookback + self.vol_period)


class PriorFallTimesScaledFallRangeMultipleComponent(SubStrategyComponent):
    """
    The prior long fall that ended at the stretch's start, times the scaled fall and range multiple of the stretch:

        e = t - lag
        P = max(0, -(close[e-period] / close[e-period-prior_period] - 1)) x 100
        r(i) = close[i] / close[i-period] - 1
        m = mean(abs(r(i)), i = e-window+1 .. e)
        S(i) = max(high[i-period+1 .. i]) - min(low[i-period+1 .. i])
        B = mean(S(i), i = e-window+1 .. e)
        F = max(0, -r(e) / m) x S(e) / B          (F = 0 when m = 0 or B = 0)
        raw_value = P x F

    F is ScaledFallRangeMultipleComponent(period, lag, window). The output is graded, 0 and up, never negative,
    with no direction. P is 0 to 100, and each multiple in F is at most window. It is 0 unless both the prior
    prior_period-bar return and the stretch's return are negative.
    Warm-up: max(lag + window + period, lag + period + prior_period + 1) rows, bar t included (553 at the defaults).
    NaN: a NaN close, high or low in any row read gives NaN, and so does a close not above 0 (never on real bars).
    m = 0 or B = 0 gives 0.
    Building the component raises for period < 1, lag < 0, window < 1, or prior_period < 1.

    WHY THIS CANNOT LEAK: it reads close at bars t-lag-window-period+1 .. t-lag and at bar
    t-lag-period-prior_period, and high and low at bars t-lag-window-period+2 .. t-lag. All of these are rows
    at or before bar t (the last row of data).
    """

    def __init__(self, name="PriorFallScaledFallRange", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 6))
        self.lag = int(self.parameters.get("lag", 6))
        self.window = int(self.parameters.get("window", 180))
        self.prior_period = int(self.parameters.get("prior_period", 540))
        if self.period < 1:
            raise ValueError(f"PriorFallTimesScaledFallRangeMultipleComponent: period must be >= 1, got {self.period}")
        if self.lag < 0:
            raise ValueError(f"PriorFallTimesScaledFallRangeMultipleComponent: lag must be >= 0, got {self.lag}")
        if self.window < 1:
            raise ValueError(f"PriorFallTimesScaledFallRangeMultipleComponent: window must be >= 1, got {self.window}")
        if self.prior_period < 1:
            raise ValueError(
                f"PriorFallTimesScaledFallRangeMultipleComponent: prior_period must be >= 1, got {self.prior_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data["close"].astype(float).to_numpy()
        h = data["high"].astype(float).to_numpy()
        lo = data["low"].astype(float).to_numpy()
        n = len(c)
        t = n - 1
        p, w = self.period, self.window
        e = t - self.lag
        cw = c[e - w - p + 1: e + 1]
        hw = h[e - w - p + 2: e + 1]
        lw = lo[e - w - p + 2: e + 1]
        p0 = c[e - p - self.prior_period]
        p1 = c[e - p]
        if (np.isnan(cw).any() or np.isnan(hw).any() or np.isnan(lw).any() or np.isnan(p0)
                or (cw <= 0).any() or not p0 > 0):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = cw[p:] / cw[:-p] - 1.0
        m = float(np.mean(np.abs(r)))
        hmax = np.lib.stride_tricks.sliding_window_view(hw, p).max(axis=1)
        lmin = np.lib.stride_tricks.sliding_window_view(lw, p).min(axis=1)
        s = hmax - lmin
        b = float(np.mean(s))
        fall = max(0.0, -float(r[-1]))
        if m == 0 or b == 0:
            f = 0.0
        else:
            f = fall / m * float(s[-1]) / b
        prior = max(0.0, -(float(p1) / float(p0) - 1.0)) * 100.0
        self._raw_value = float(prior * f)
        self.confidence = 1.0
        self.debug_info = {"prior_fall_pct": prior, "scaled_fall_range_multiple": f, "m": m, "B": b}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.lag + self.window + self.period, self.lag + self.period + self.prior_period + 1)


class PriorSlideDiscountedScaledFallRangeMultipleComponent(SubStrategyComponent):
    """
    A delayed panic reading, discounted by the slide that came before it. With e = t - lag:

        m    = mean_{i=e-window+1..e} abs(close[i] / close[i-period] - 1)
        S(i) = max(high[i-period+1 .. i]) - min(low[i-period+1 .. i])
        B    = mean_{i=e-window+1..e} S(i)
        F    = max(0, -(close[e] / close[e-period] - 1) / m) * S(e) / B     (0 when m = 0 or B = 0)
        R    = close[e] / close[e-prior_period] - 1
        u    = mean_{i=e-window+1..e} abs(close[i] / close[i-prior_period] - 1)
        Q    = 1 + min(0, R / u)                                            (1 when u = 0)
        raw_value = F * Q                                                   (0.0 when F = 0)

    F is ScaledFallRangeMultipleComponent(period, lag, window). Q is 1 when the prior return is 0 or above.
    Q falls by one for each usual prior_period-bar move of slide, so it is 0 at one usual move and negative
    beyond. Q >= 1 - window, because abs(R) is one of the averaged terms.
    Range: signed. 0 when the stretch ending at e did not fall. During a fall: positive while the prior slide
    is shallower than one usual move, negative when deeper. F is at most window * window.
    Warm-up: lag + window + max(period, prior_period) rows, bar t included.

    WHY THIS CANNOT LEAK: it reads close over bars e-window+1-max(period, prior_period) .. e, and high and low
    over bars e-window-period+2 .. e, with e = t - lag <= t. Every row read is at or before bar t.

    NaN: a NaN close, high or low among the rows read gives NaN, and so does a close not above 0 there
    (never on real bars).
    Building the component raises for a period below 1, a lag below 0, a window below 1, or a prior_period
    below 1.
    """

    def __init__(self, name="PriorSlideDiscountedPanic", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 6))
        self.lag = int(self.parameters.get("lag", 6))
        self.window = int(self.parameters.get("window", 180))
        self.prior_period = int(self.parameters.get("prior_period", 42))
        if self.period < 1:
            raise ValueError(f"PriorSlideDiscountedScaledFallRangeMultipleComponent: period must be >= 1, got {self.period}")
        if self.lag < 0:
            raise ValueError(f"PriorSlideDiscountedScaledFallRangeMultipleComponent: lag must be >= 0, got {self.lag}")
        if self.window < 1:
            raise ValueError(f"PriorSlideDiscountedScaledFallRangeMultipleComponent: window must be >= 1, got {self.window}")
        if self.prior_period < 1:
            raise ValueError(
                f"PriorSlideDiscountedScaledFallRangeMultipleComponent: prior_period must be >= 1, got {self.prior_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float).to_numpy()
        high = data["high"].astype(float).to_numpy()
        low = data["low"].astype(float).to_numpy()
        p, q, w = self.period, self.prior_period, self.window
        e = len(close) - 1 - self.lag
        c_lo = e - w + 1 - max(p, q)
        hl_lo = e - w - p + 2
        cw = close[c_lo:e + 1]
        hw = high[hl_lo:e + 1]
        lw = low[hl_lo:e + 1]
        if np.isnan(cw).any() or np.isnan(hw).any() or np.isnan(lw).any() or not (cw > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        idx = np.arange(e - w + 1, e + 1)
        m = float(np.mean(np.abs(close[idx] / close[idx - p] - 1.0)))
        s_vals = np.array([np.max(high[i - p + 1:i + 1]) - np.min(low[i - p + 1:i + 1]) for i in idx])
        b = float(np.mean(s_vals))
        r_fall = close[e] / close[e - p] - 1.0
        if m == 0 or b == 0:
            f = 0.0
        else:
            f = max(0.0, -r_fall / m) * float(s_vals[-1]) / b
        r_prior = close[e] / close[e - q] - 1.0
        u = float(np.mean(np.abs(close[idx] / close[idx - q] - 1.0)))
        factor = 1.0 if u == 0 else 1.0 + min(0.0, r_prior / u)
        self._raw_value = float(f * factor) if f > 0 else 0.0
        self.confidence = 1.0
        self.debug_info = {"fall_range_multiple": f, "prior_return": float(r_prior),
                           "prior_usual_move": u, "prior_factor": factor}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.lag + self.window + max(self.period, self.prior_period)


class NetMoveToRangeRatioComponent(SubStrategyComponent):
    """
    The net move over `period` bars per the range of the window, on every bar:

        move = abs(close[t] - close[t - period])
        source = "high_low" (default): H = max(high[t-period+1 .. t]), L = min(low[t-period+1 .. t])
        source = "close":              H = max(close[t-period+1 .. t]), L = min(close[t-period+1 .. t])
        raw_value = move / (H - L), and 0.0 when H - L = 0

    Range & sign: 0 and up, never negative, no direction. It is at most 1 whenever close[t-period] lies inside
    [L, H], as on almost every real bar, and can exceed 1 only when close[t-period] lies outside the window's
    range. Small for a flat market, 1 when the net move spans the whole range. Graded and continuous while the
    range is above 0.
    The default source "high_low" is the original output, unchanged. "close" divides by the closing range instead.
    Warm-up: period + 1 rows, bar t included.

    NaN: a NaN close[t] or close[t-period], or a NaN in the range window (high and low for "high_low", closes for
    "close"), gives NaN. A range of 0 reads 0.0.
    Building the component raises for a period below 1 or a source other than "high_low" or "close".

    WHY THIS CANNOT LEAK: it reads only the rows t-period .. t of the data it is given (the last period + 1 rows,
    bar t being the last row): close[t-period] and close[t], and the high/low or close of the last period rows.
    All of them are known at bar t's close.
    """

    def __init__(self, name="NetMoveToRange", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 30))
        if self.period < 1:
            raise ValueError(f"NetMoveToRangeRatioComponent: period must be >= 1, got {self.period}")
        self.source = self.parameters.get("source", "high_low")
        if self.source not in ("high_low", "close"):
            raise ValueError(
                f"NetMoveToRangeRatioComponent: source must be 'high_low' or 'close', got {self.source!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float)
        c_now = float(close.iloc[-1])
        c_base = float(close.iloc[-(self.period + 1)])
        if self.source == "close":
            win = close.iloc[-self.period:]
            highs = win
            lows = win
        else:
            highs = data["high"].astype(float).iloc[-self.period:]
            lows = data["low"].astype(float).iloc[-self.period:]
        if np.isnan(c_now) or np.isnan(c_base) or highs.isna().any() or lows.isna().any():
            self._raw_value = float("nan")
        else:
            h = float(highs.max())
            l = float(lows.min())
            rng = h - l
            if rng == 0:
                self._raw_value = 0.0
            else:
                self._raw_value = float(abs(c_now - c_base) / rng)
            self.debug_info = {"net_move": abs(c_now - c_base), "range_high": h, "range_low": l,
                               "source": self.source}
        self.confidence = 1.0

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class FlatnessWeightedRangePositionComponent(SubStrategyComponent):
    """
    Where the close sits in its recent range, weighted by how flat the window's net move is:

        p = period, window = bars t-p+1 .. t (bar t included)
        source = "close" (default): H = max(close[window]), L = min(close[window])
        source = "high_low":        H = max(high[window]),  L = min(low[window])
        pos  = (close[t] - L) / (H - L)
        flat = 1 - abs(close[t] - close[t-p]) / (H - L)
        raw_value = (2 x pos - 1) x flat          (0.0 when H = L)

    The default source "close" is the original output, unchanged. "high_low" measures the position and the
    flatness against the window's full high-low range (the Donchian channel proper).
    Range & sign: signed. It is positive above the window's middle, negative below it, and 0 at the middle or
    for a zero range. It is at most 1 in size whenever close[t-p] lies inside [L, H]. It is unbounded below,
    because flat turns negative when close[t-p] lies outside [L, H] by more than the range allows.
    Graded and continuous in the prices while the range is above 0.
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN in any value read gives NaN. For "close" that is the last period + 1 closes. For "high_low"
    that is the high and low of the last period rows, close[t] and close[t-p]. A zero range gives 0.0.
    Building the component raises for a period below 2 or a source other than "close" or "high_low".

    WHY THIS CANNOT LEAK: it reads only the last period + 1 rows of data (bar t is the last row): the close of
    bar t-p, and the close (or high and low) of bars t-p+1 .. t, all known at bar t's close.
    """

    def __init__(self, name="FlatnessWeightedRangePosition", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 30))
        if self.period < 2:
            raise ValueError(f"FlatnessWeightedRangePositionComponent: period must be >= 2, got {self.period}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high_low"):
            raise ValueError(
                f"FlatnessWeightedRangePositionComponent: source must be 'close' or 'high_low', got {self.source!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        p = self.period
        close = data["close"].astype(float).to_numpy()
        c_t = float(close[-1])
        c_b = float(close[-(p + 1)])
        if self.source == "close":
            win = close[-p:]
            if np.isnan(win).any() or np.isnan(c_b):
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            H = float(win.max())
            L = float(win.min())
        else:
            hi = data["high"].astype(float).to_numpy()[-p:]
            lo = data["low"].astype(float).to_numpy()[-p:]
            if np.isnan(hi).any() or np.isnan(lo).any() or np.isnan(c_t) or np.isnan(c_b):
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            H = float(hi.max())
            L = float(lo.min())
        rng = H - L
        if rng == 0:
            value = 0.0
        else:
            pos = (c_t - L) / rng
            flat = 1.0 - abs(c_t - c_b) / rng
            value = (2.0 * pos - 1.0) * flat
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"H": H, "L": L, "source": self.source}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class RangeShareHumpWeightedReturnComponent(SubStrategyComponent):
    """
    The period-bar return weighted by a hump of the net move's share of the window's high-low range:

        R = close[t] / close[t - period] - 1
        H = max(high[t - period + 1 .. t]),  L = min(low[t - period + 1 .. t])
        s = min(1, abs(close[t] - close[t - period]) / (H - L)),  s = 0 when H - L = 0
        raw_value = R x s x (1 - s)

    Range and sign: -0.25 and up, unbounded above. It is signed like the period-bar return, and its size is
    at most 0.25 x abs(R). It is 0 when the net move is 0, when the net move spans the whole range (s = 1),
    or for a zero range. For a given return it is largest at s = 0.5. Graded and continuous in the prices.
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN close at bar t or t - period, or a NaN high or low in the last period rows, gives NaN.
    A close[t - period] not above 0 gives NaN (never on real bars). Building the component raises for a
    period below 1.

    WHY THIS CANNOT LEAK: it reads close of bars t and t - period and high and low of bars
    t - period + 1 .. t, all at or before the last row of data (bar t), and every one of them is known at bar
    t's close.
    """

    def __init__(self, name="RangeShareHumpReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 30))
        if self.period < 1:
            raise ValueError(f"RangeShareHumpWeightedReturnComponent: period must be >= 1, got {self.period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        p = self.period
        close = data['close'].astype(float)
        high = data['high'].astype(float).iloc[-p:]
        low = data['low'].astype(float).iloc[-p:]
        c_t = float(close.iloc[-1])
        c_b = float(close.iloc[-(p + 1)])
        if np.isnan(c_t) or np.isnan(c_b) or high.isna().any() or low.isna().any() or not c_b > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rng = float(high.max()) - float(low.min())
        r = c_t / c_b - 1.0
        if rng > 0:
            s = min(1.0, max(0.0, abs(c_t - c_b) / rng))
        else:
            s = 0.0
        self._raw_value = float(r * s * (1.0 - s))
        self.confidence = 1.0
        self.debug_info = {'return': r, 'share': s, 'range': rng}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1


class NetMoveRangeAgeComponent(SubStrategyComponent):
    """
    How long the net move has held a large share of the window's high-low range, signed by the move:

        r(i) = abs(close[i] - close[i - period]) / (max(high[i-period+1 .. i]) - min(low[i-period+1 .. i]))
               (r(i) = 0.0 when that range is 0)
        n    = number of consecutive bars i ending at t (bar t included) with r(i) >= level, capped at max_bars
        raw_value = sign(close[t] - close[t - period]) * n

    Range: -max_bars .. +max_bars, integers. Positive while the period-bar return is up, negative while it is
    down. It is 0 when r(t) < level (and when the return is 0, since r(t) is then 0). Its size grows by one for
    each further bar on which the ratio holds at or above level.
    Warm-up: max_bars + period rows, bar t included.
    NaN: a NaN close in the last max_bars + period rows, or a NaN high or low in the last max_bars + period - 1
    rows, gives NaN.
    Building the component raises for period < 1, max_bars < 1, or level not above 0.

    WHY THIS CANNOT LEAK: it reads only the close, high and low of the last max_bars + period rows of data, the
    last of which is bar t; every value is known at bar t's close.
    """

    def __init__(self, name="NetMoveRangeAge", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 30))
        if self.period < 1:
            raise ValueError(f"NetMoveRangeAgeComponent: period must be >= 1, got {self.period}")
        self.level = float(self.parameters.get("level", 0.5))
        if not self.level > 0:
            raise ValueError(f"NetMoveRangeAgeComponent: level must be above 0, got {self.level}")
        self.max_bars = int(self.parameters.get("max_bars", 30))
        if self.max_bars < 1:
            raise ValueError(f"NetMoveRangeAgeComponent: max_bars must be >= 1, got {self.max_bars}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        p = self.period
        m = self.max_bars
        need = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-need:]
        h = data['high'].astype(float).to_numpy()[-need:]
        lo = data['low'].astype(float).to_numpy()[-need:]
        if np.isnan(c).any() or np.isnan(h[1:]).any() or np.isnan(lo[1:]).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        n = 0
        for k in range(m):
            i = need - 1 - k
            rng = float(np.max(h[i - p + 1:i + 1]) - np.min(lo[i - p + 1:i + 1]))
            move = abs(float(c[i] - c[i - p]))
            r = move / rng if rng > 0 else 0.0
            if r >= self.level:
                n += 1
            else:
                break
        ret = float(c[-1] - c[-1 - p])
        sign = 1.0 if ret > 0 else (-1.0 if ret < 0 else 0.0)
        self._raw_value = float(sign * n)
        self.confidence = 1.0
        self.debug_info = {'run_length': n, 'net_move': ret}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.max_bars + self.period


class FallTimesFallComponent(SubStrategyComponent):
    """
    The product of two falls over two horizons, on every bar:

        F_s = max(0, -(close[t] / close[t - short_period] - 1))
        F_l = max(0, -(close[t] / close[t - long_period] - 1))
        raw_value = F_s x F_l x 100

    Range: 0 to below 100, never negative, no direction. It is 0 unless both returns are negative, and it
    grows with the size of each fall. It is graded and continuous in the closes, because the clips at 0 meet
    the product at 0.
    Warm-up: long_period + 1 rows, bar t included.

    NaN: a NaN close at t, t - short_period or t - long_period gives NaN. A base close not above 0 gives NaN
    (never on real bars).
    Building the component raises for a short_period below 1, a long_period below 1, or a short_period at
    or above long_period.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the rows up to and including bar t (the last
    row of data): close[t], close[t - short_period] and close[t - long_period].
    """

    def __init__(self, name="FallTimesFall", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.short_period = int(self.parameters.get("short_period", 10))
        self.long_period = int(self.parameters.get("long_period", 60))
        if self.short_period < 1:
            raise ValueError(f"FallTimesFallComponent: short_period must be >= 1, got {self.short_period}")
        if self.long_period < 1:
            raise ValueError(f"FallTimesFallComponent: long_period must be >= 1, got {self.long_period}")
        if self.short_period >= self.long_period:
            raise ValueError(
                f"FallTimesFallComponent: short_period must be below long_period, got "
                f"{self.short_period} and {self.long_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float)
        c_t = float(close.iloc[-1])
        c_s = float(close.iloc[-(self.short_period + 1)])
        c_l = float(close.iloc[-(self.long_period + 1)])
        if np.isnan(c_t) or np.isnan(c_s) or np.isnan(c_l) or not c_s > 0 or not c_l > 0:
            self._raw_value = float("nan")
        else:
            f_s = max(0.0, -(c_t / c_s - 1.0))
            f_l = max(0.0, -(c_t / c_l - 1.0))
            self._raw_value = float(f_s * f_l * 100.0)
            self.debug_info = {"short_fall": f_s, "long_fall": f_l}
        self.confidence = 1.0

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.long_period + 1




class DownStreakLossInUsualMovesComponent(SubStrategyComponent):
    """
    The move of the current one-sided streak of closes, counted in usual one-bar moves:

        side = "down" (default): n = number of consecutive bars i ending at t with close[i] < close[i-1]
        side = "up":             n = number of consecutive bars i ending at t with close[i] > close[i-1]
        n is capped at max_bars.
        base = "start" (default): P = close[t-n]
        base = "end":             P = close[t]
        m = mean(abs(close[j] / close[j-1] - 1)) over the last `window` one-bar returns, j = t-window+1 .. t
        side "down": raw_value = (close[t-n] - close[t]) / P / m
        side "up":   raw_value = (close[t] - close[t-n]) / P / m
        raw_value = 0.0 when n = 0 (bar t did not move to the counted side), and 0.0 when m = 0.

    With base "end" and side "down" the output is (close[t-n] / close[t] - 1) / m: the rise needed to recover the
    streak's loss, in usual one-bar moves. The defaults (side "down", base "start") are the original output,
    unchanged.
    Range: 0 and up, unbounded above, never negative; no direction. It is graded and continuous in the closes
    while the streak lasts.
    Warm-up: max(window, max_bars) + 1 rows, bar t included.

    NaN: a NaN close in the last max(window, max_bars) + 1 rows gives NaN, and so does a close not above 0 there
    (never on real bars). m = 0 gives 0.0 (never on real bars).
    Building the component raises for a window below 1, a max_bars below 1, a side other than "down" or "up", or a
    base other than "start" or "end".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(window, max_bars) + 1 rows of data, the
    last of which is bar t; no row after t is read.
    """

    def __init__(self, name="DownStreakLoss", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 180))
        if self.window < 1:
            raise ValueError(f"DownStreakLossInUsualMovesComponent: window must be >= 1, got {self.window}")
        self.max_bars = int(self.parameters.get("max_bars", 180))
        if self.max_bars < 1:
            raise ValueError(f"DownStreakLossInUsualMovesComponent: max_bars must be >= 1, got {self.max_bars}")
        self.side = self.parameters.get("side", "down")
        if self.side not in ("down", "up"):
            raise ValueError(f"DownStreakLossInUsualMovesComponent: side must be 'down' or 'up', got {self.side!r}")
        self.base = self.parameters.get("base", "start")
        if self.base not in ("start", "end"):
            raise ValueError(f"DownStreakLossInUsualMovesComponent: base must be 'start' or 'end', got {self.base!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-need:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        last = len(c) - 1
        rets = c[last - self.window + 1:] / c[last - self.window:last] - 1.0
        m = float(np.mean(np.abs(rets)))
        n = 0
        i = last
        while n < self.max_bars:
            if self.side == "down":
                moved = c[i] < c[i - 1]
            else:
                moved = c[i] > c[i - 1]
            if not moved:
                break
            n += 1
            i -= 1
        if n == 0 or m == 0.0:
            value = 0.0
        else:
            start = float(c[last - n])
            end = float(c[last])
            diff = (start - end) if self.side == "down" else (end - start)
            divisor = start if self.base == "start" else end
            value = diff / divisor / m
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'streak_bars': n, 'mean_abs_return': m, 'side': self.side, 'base': self.base}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.window, self.max_bars) + 1


class DownStreakVolumeFadeComponent(SubStrategyComponent):
    """
    How volume fades across the current streak of down (or up) closes, on every bar:

        n = the number of consecutive bars i ending at t with close[i] < close[i-1] (side "down")
            or close[i] > close[i-1] (side "up"), capped at max_bars
        v = volume[t-n+1 .. t], x = 0 .. n-1
        n < 2:                          raw_value = 0
        statistic = "slope" (default):  raw_value = -b / mean(v),  b = sum((x-xm)(v-vm)) / sum((x-xm)^2)
        statistic = "log_ratio":        raw_value = ln(v[0] / v[n-1])
        statistic = "log_slope":        raw_value = -c,  c = sum((x-xm)(y-ym)) / sum((x-xm)^2),  y = ln(v)

    The defaults (side "down", statistic "slope") give the original output, unchanged.
    Graded and signed: positive and growing as volume fades across the streak, negative when it rises.
    "slope" lies strictly within (-6/(n+1), +6/(n+1)). "log_ratio" and "log_slope" are unbounded.
    "log_slope" is the per-bar decay rate of the log volume.
    A flat bar (equal close) ends either streak.
    Warm-up: max_bars + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the `close` and `volume` columns of the last max_bars + 1 rows up to and
    including bar t (the last row of data); a bar's close and volume are known at that bar's close.

    NaN: a NaN close in the last max_bars + 1 rows gives NaN. With "slope", a NaN volume on a streak bar or a mean
    streak volume not above 0 gives NaN. With "log_ratio", a NaN volume or a volume not above 0 at the streak's
    first or last bar gives NaN. With "log_slope", a NaN volume or a volume not above 0 on any streak bar gives NaN.
    Building the component raises for max_bars below 2, a side other than "down" or "up", or a statistic other
    than "slope", "log_ratio" or "log_slope".
    """

    def __init__(self, name="DownStreakVolumeFade", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.max_bars = int(self.parameters.get("max_bars", 180))
        if self.max_bars < 2:
            raise ValueError(f"DownStreakVolumeFadeComponent: max_bars must be >= 2, got {self.max_bars}")
        self.side = self.parameters.get("side", "down")
        if self.side not in ("down", "up"):
            raise ValueError(f"DownStreakVolumeFadeComponent: side must be 'down' or 'up', got {self.side!r}")
        self.statistic = self.parameters.get("statistic", "slope")
        if self.statistic not in ("slope", "log_ratio", "log_slope"):
            raise ValueError(
                "DownStreakVolumeFadeComponent: statistic must be 'slope', 'log_ratio' or 'log_slope', "
                f"got {self.statistic!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        m = self.max_bars + 1
        close = data['close'].astype(float).to_numpy()[-m:]
        vol = data['volume'].astype(float).to_numpy()[-m:]
        self.confidence = 1.0
        if np.isnan(close).any():
            self._raw_value = float("nan")
            return
        n = 0
        j = len(close) - 1
        while n < self.max_bars and j >= 1:
            moved = close[j] < close[j - 1] if self.side == "down" else close[j] > close[j - 1]
            if not moved:
                break
            n += 1
            j -= 1
        self.debug_info = {'streak_bars': n, 'side': self.side, 'statistic': self.statistic}
        if n < 2:
            self._raw_value = 0.0
            return
        v = vol[-n:]
        x = np.arange(n, dtype=float)
        xd = x - x.mean()
        sxx = float(np.sum(xd * xd))
        if self.statistic == "slope":
            if np.isnan(v).any():
                self._raw_value = float("nan")
                return
            vm = float(v.mean())
            if not vm > 0:
                self._raw_value = float("nan")
                return
            b = float(np.sum(xd * (v - vm))) / sxx
            self._raw_value = float(-b / vm)
        elif self.statistic == "log_ratio":
            first, last = float(v[0]), float(v[-1])
            if np.isnan(first) or np.isnan(last) or not first > 0 or not last > 0:
                self._raw_value = float("nan")
                return
            self._raw_value = float(np.log(first / last))
        else:
            if np.isnan(v).any() or not (v > 0).all():
                self._raw_value = float("nan")
                return
            y = np.log(v)
            c = float(np.sum(xd * (y - y.mean()))) / sxx
            self._raw_value = float(-c)

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.max_bars + 1


class UpStreakGainTimesDepthBelowAverageComponent(SubStrategyComponent):
    """
    The up-streak's gain in usual one-bar moves, times the close's percent depth below its simple average:

        n = number of consecutive bars i ending at t with close[i] > close[i-1], capped at max_bars
        m = mean(abs(close[j] / close[j-1] - 1)) over the last `window` one-bar returns, bar t's included
        G = (close[t] - close[t-n]) / close[t-n] / m        (0 when n = 0 or m = 0)
        SMA = mean(close[t-ma_period+1 .. t])
        D = max(0, (SMA - close[t]) / SMA * 100)
        raw_value = G * D

    Range: 0 and up, unbounded above, never negative, with no direction. It is 0 when bar t did not close up
    or when the close is at or above its SMA. It grows with the streak's gain in usual moves and with the depth
    below the average. `negate` gives the short forecast.
    Warm-up: max(window + 1, max_bars + 1, ma_period) rows, bar t included.
    NaN: a NaN close in those rows gives NaN, and so does a close not above 0 there (never on real bars).
    m = 0 gives 0.
    Building the component raises for a window < 1, a max_bars < 1 or an ma_period < 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(window + 1, max_bars + 1, ma_period)
    rows of data, the last being bar t; a close is known at its bar's close.
    """

    def __init__(self, name="UpStreakGainDepth", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 180))
        if self.window < 1:
            raise ValueError(f"UpStreakGainTimesDepthBelowAverageComponent: window must be >= 1, got {self.window}")
        self.max_bars = int(self.parameters.get("max_bars", 180))
        if self.max_bars < 1:
            raise ValueError(
                f"UpStreakGainTimesDepthBelowAverageComponent: max_bars must be >= 1, got {self.max_bars}")
        self.ma_period = int(self.parameters.get("ma_period", 180))
        if self.ma_period < 2:
            raise ValueError(
                f"UpStreakGainTimesDepthBelowAverageComponent: ma_period must be >= 2, got {self.ma_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-need:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        n = 0
        while n < self.max_bars and c[-1 - n] > c[-2 - n]:
            n += 1
        rets = c[-self.window:] / c[-self.window - 1:-1] - 1.0
        m = float(np.mean(np.abs(rets)))
        if n > 0 and m > 0:
            gain = (c[-1] - c[-1 - n]) / c[-1 - n] / m
        else:
            gain = 0.0
        sma = float(np.mean(c[-self.ma_period:]))
        depth = max(0.0, (sma - c[-1]) / sma * 100.0)
        self._raw_value = float(gain * depth)
        self.confidence = 1.0
        self.debug_info = {'streak': n, 'mean_abs_return': m, 'gain_usual_moves': float(gain),
                           'sma': sma, 'depth_pct': float(depth)}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.window + 1, self.max_bars + 1, self.ma_period)


class ThinVolumeScaledReturnComponent(SubStrategyComponent):
    """
    A return in usual moves, weighted by how thin recent volume is against an earlier base:

        r(i)  = close[i] / close[i - period] - 1
        m     = mean(abs(r(i))) over i = t - window + 1 .. t           (bar t included)
        Vr    = mean(volume[t - volume_period + 1 .. t])               (bar t included)
        Vb    = mean(volume[t - base_far .. t - base_near])
        raw_value = r(t) / m * Vb / Vr      (r(t) / m read as 0 when m = 0)

    Range & sign: unbounded, signed like the period-bar return. Its size grows with the move in usual
    moves and as recent volume falls below the base (Vb / Vr above 0, 1 when the means are equal).
    `negate` gives the reading signed against the move.
    Warm-up: max(window + period, base_far + 1) rows, bar t included (768 at the defaults).
    NaN: a NaN close in the last window + period rows, or a NaN volume in either volume window, gives NaN.
    A close not above 0 there gives NaN, and so does Vr not above 0 (neither happens on real bars).
    Building raises for period < 1, window < 1, volume_period < 1, base_near < volume_period,
    or base_far < base_near.

    WHY THIS CANNOT LEAK: it reads only the close and volume of the rows up to and including bar t (the last
    row of data): the closes of the last window + period rows and the volumes of bars t - base_far .. t.
    """

    def __init__(self, name="ThinVolumeScaledReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 48))
        self.window = int(self.parameters.get("window", 720))
        self.volume_period = int(self.parameters.get("volume_period", 48))
        self.base_near = int(self.parameters.get("base_near", 49))
        self.base_far = int(self.parameters.get("base_far", 168))
        if self.period < 1:
            raise ValueError(f"ThinVolumeScaledReturnComponent: period must be >= 1, got {self.period}")
        if self.window < 1:
            raise ValueError(f"ThinVolumeScaledReturnComponent: window must be >= 1, got {self.window}")
        if self.volume_period < 1:
            raise ValueError(
                f"ThinVolumeScaledReturnComponent: volume_period must be >= 1, got {self.volume_period}")
        if self.base_near < self.volume_period:
            raise ValueError(
                f"ThinVolumeScaledReturnComponent: base_near must be >= volume_period, got {self.base_near}")
        if self.base_far < self.base_near:
            raise ValueError(
                f"ThinVolumeScaledReturnComponent: base_far must be >= base_near, got {self.base_far}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float).to_numpy()
        vol = data["volume"].astype(float).to_numpy()
        n = len(close)
        c = close[-(self.window + self.period):]
        recent = vol[-self.volume_period:]
        base = vol[n - 1 - self.base_far: n - self.base_near]
        self.confidence = 1.0
        if np.isnan(c).any() or np.isnan(recent).any() or np.isnan(base).any() or (c <= 0).any():
            self._raw_value = float("nan")
            return
        r = c[self.period:] / c[:-self.period] - 1.0
        m = float(np.mean(np.abs(r)))
        vr = float(np.mean(recent))
        vb = float(np.mean(base))
        if not vr > 0:
            self._raw_value = float("nan")
            return
        scaled = 0.0 if m == 0 else float(r[-1]) / m
        self._raw_value = float(scaled * vb / vr)
        self.debug_info = {"return": float(r[-1]), "mean_abs_return": m,
                           "recent_volume": vr, "base_volume": vb}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.window + self.period, self.base_far + 1)


class RecentToPriorVolatilityWeightedReturnComponent(SubStrategyComponent):
    """
    A period-bar return weighted by recent volatility against a prior base, on every bar:

        R        = close[t] / close[t - period] - 1
        r[j]     = close[j] / close[j-1] - 1
        s_recent = std (ddof 1) of r[j], j = t-vol_period+1 .. t
        s_base   = std (ddof 1) of r[j], j = t-base_lag-base_period+1 .. t-base_lag
        return_scale = "percent" (default): raw_value = R x 100 x s_recent / s_base
        return_scale = "base_std":          raw_value = R / s_base x s_recent / s_base

    With period 1, vol_period 5, base_period 30, base_lag 0 and return_scale "base_std" the value is
    (close[t]/close[t-1] - 1) / s30 x s5 / s30.
    Range: unbounded, signed like the period-bar return, 0 when that return is 0. The size grows with the move
    and with the volatility ratio (0 and up, 1 at equal volatility). return_scale "percent" is the original
    output, unchanged.
    Warm-up: max(period, vol_period, base_lag + base_period) + 1 rows, bar t included.

    NaN: a NaN close in the last warm-up rows gives NaN, and so does a close not above 0 there (never on real
    bars) or an s_base of 0 (flat base returns, never on real bars).
    Building raises for period < 1, vol_period < 2, base_period < 2, base_lag < 0, or a return_scale other
    than "percent" or "base_std".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, vol_period,
    base_lag + base_period) + 1 rows of data, the last of which is bar t; each close is known at its bar's close.
    """

    def __init__(self, name="RecentToPriorVolWeightedReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 48))
        self.vol_period = int(self.parameters.get("vol_period", 48))
        self.base_period = int(self.parameters.get("base_period", 168))
        self.base_lag = int(self.parameters.get("base_lag", 48))
        self.return_scale = self.parameters.get("return_scale", "percent")
        if self.period < 1:
            raise ValueError(f"RecentToPriorVolatilityWeightedReturnComponent: period must be >= 1, got {self.period}")
        if self.vol_period < 2:
            raise ValueError(f"RecentToPriorVolatilityWeightedReturnComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.base_period < 2:
            raise ValueError(f"RecentToPriorVolatilityWeightedReturnComponent: base_period must be >= 2, got {self.base_period}")
        if self.base_lag < 0:
            raise ValueError(f"RecentToPriorVolatilityWeightedReturnComponent: base_lag must be >= 0, got {self.base_lag}")
        if self.return_scale not in ("percent", "base_std"):
            raise ValueError(
                f"RecentToPriorVolatilityWeightedReturnComponent: return_scale must be 'percent' or 'base_std', "
                f"got {self.return_scale!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        w = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-w:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = c[1:] / c[:-1] - 1.0
        recent = r[-self.vol_period:]
        if self.base_lag == 0:
            base = r[-self.base_period:]
        else:
            base = r[-(self.base_lag + self.base_period):-self.base_lag]
        s_recent = float(np.std(recent, ddof=1))
        s_base = float(np.std(base, ddof=1))
        ret = float(c[-1] / c[-1 - self.period] - 1.0)
        if not s_base > 0:
            self._raw_value = float("nan")
        elif self.return_scale == "base_std":
            self._raw_value = float(ret / s_base * s_recent / s_base)
        else:
            self._raw_value = float(ret * 100.0 * s_recent / s_base)
        self.confidence = 1.0
        self.debug_info = {"return": ret, "s_recent": s_recent, "s_base": s_base,
                           "return_scale": self.return_scale}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.vol_period, self.base_lag + self.base_period) + 1


class RecentToPriorVolatilityRatioComponent(SubStrategyComponent):
    """
    Recent one-bar return volatility against an earlier base, on every bar:

        r[j] = close[j] / close[j-1] - 1
        s_recent = std (ddof 1) of r[j], j = t-vol_period+1 .. t
        s_base   = std (ddof 1) of r[j], j = t-base_lag-base_period+1 .. t-base_lag
        form "ratio" (default): raw_value = s_recent / s_base
        form "centred":         raw_value = s_recent / s_base - 1

    Range and sign: "ratio" is 0 and up, unbounded above, never negative, with no direction. It is 1 when the
    recent bars are as volatile as the base and grows continuously as they get more turbulent. "centred" is -1
    and up, signed, and 0 at equal volatility.
    Warm-up: max(vol_period, base_lag + base_period) + 1 rows, bar t included (217 at the defaults).
    NaN: a NaN close among the rows read gives NaN. A close not above 0 among them gives NaN. s_base = 0 gives NaN.
    Building raises for vol_period < 2, base_period < 2, base_lag < 0, or a form other than "ratio" or "centred".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(vol_period, base_lag + base_period) + 1
    rows of data, the last of which is bar t; no row after bar t is read.
    """

    def __init__(self, name="RecentToPriorVolRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 48))
        self.base_period = int(self.parameters.get("base_period", 168))
        self.base_lag = int(self.parameters.get("base_lag", 48))
        self.form = self.parameters.get("form", "ratio")
        if self.vol_period < 2:
            raise ValueError(f"RecentToPriorVolatilityRatioComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.base_period < 2:
            raise ValueError(f"RecentToPriorVolatilityRatioComponent: base_period must be >= 2, got {self.base_period}")
        if self.base_lag < 0:
            raise ValueError(f"RecentToPriorVolatilityRatioComponent: base_lag must be >= 0, got {self.base_lag}")
        if self.form not in ("ratio", "centred"):
            raise ValueError(f"RecentToPriorVolatilityRatioComponent: form must be 'ratio' or 'centred', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        last = len(c) - 1  # bar t

        def returns(first_j, last_j):
            prev = c[first_j - 1:last_j]
            cur = c[first_j:last_j + 1]
            if np.isnan(prev).any() or np.isnan(cur).any():
                return None
            if not (prev > 0).all() or not (cur > 0).all():
                return None
            return cur / prev - 1.0

        r_recent = returns(last - self.vol_period + 1, last)
        b_end = last - self.base_lag
        r_base = returns(b_end - self.base_period + 1, b_end)
        if r_recent is None or r_base is None:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        s_recent = float(np.std(r_recent, ddof=1))
        s_base = float(np.std(r_base, ddof=1))
        if not s_base > 0:
            self._raw_value = float("nan")
        else:
            ratio = s_recent / s_base
            self._raw_value = float(ratio - 1.0) if self.form == "centred" else float(ratio)
        self.confidence = 1.0
        self.debug_info = {"s_recent": s_recent, "s_base": s_base, "form": self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.vol_period, self.base_lag + self.base_period) + 1


class FailedBreakoutDepthComponent(SubStrategyComponent):
    """
    Depth of a close below the level of a recent breakout that failed, read at bar e = t - lag:

        e = t - lag                                   (lag 0, the default: e = t)
        candidates: exclude_current 0 (default): bars e-fail_window+1 .. e   (bar e included)
                    exclude_current 1:           bars e-fail_window .. e-1   (bar e excluded)
        H(j) = max(close[j-period] .. close[j-1])     (source "close", default)
             = max(high[j-period] .. high[j-1])       (source "high")
        j = the most recent candidate with close[j] > H(j)   (strictly higher: a tie is not a breakout)
        R = H(j)     (reference "prior_high", default)
          = low[j]   (reference "breakout_low")
        raw_value = max(0, R - close[e]) / R x 100,  or 0.0 when no candidate broke out

    Range and sign: 0 and up, below 100, never negative; no direction. It is 0 when no breakout lies in the window
    or when close[e] is at or above R. It grows linearly as close[e] sinks below the level.
    The defaults (reference "prior_high", exclude_current 0, lag 0) are the original output, unchanged.
    lag delays the whole reading: the value at t is the lag-0 value at bar t-lag.
    Warm-up: period + fail_window + exclude_current + lag rows, bar t included.

    NaN: source "close" reads closes of bars e-period-fail_window-exclude_current+1 .. e. Source "high" reads highs
    of bars e-period-fail_window-exclude_current+1 .. e-exclude_current-1 and closes of bars
    e-fail_window-exclude_current+1 .. e. reference "breakout_low" also reads low[j]. A NaN in any value read
    gives NaN, and so does an R not above 0 (never on real bars).
    Building the component raises for period < 1, fail_window < 1, a source other than "close" or "high", a
    reference other than "prior_high" or "breakout_low", an exclude_current other than 0 or 1, or a lag that is
    not an integer >= 0.

    WHY THIS CANNOT LEAK: it reads only rows up to bar e = t - lag (the last row of data minus lag), so it reads
    no row after bar t. Every high, low and close it reads is known at that bar's close.
    """

    def __init__(self, name="FailedBreakoutDepth", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"FailedBreakoutDepthComponent: period must be >= 1, got {self.period}")
        self.fail_window = int(self.parameters.get("fail_window", 3))
        if self.fail_window < 1:
            raise ValueError(f"FailedBreakoutDepthComponent: fail_window must be >= 1, got {self.fail_window}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"FailedBreakoutDepthComponent: source must be 'close' or 'high', got {self.source!r}")
        self.reference = self.parameters.get("reference", "prior_high")
        if self.reference not in ("prior_high", "breakout_low"):
            raise ValueError(
                f"FailedBreakoutDepthComponent: reference must be 'prior_high' or 'breakout_low', got {self.reference!r}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(f"FailedBreakoutDepthComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        lag = self.parameters.get("lag", 0)
        if isinstance(lag, bool):
            lag = int(lag)
        try:
            lag_int = int(lag)
        except (TypeError, ValueError):
            raise ValueError(f"FailedBreakoutDepthComponent: lag must be an integer >= 0, got {lag!r}")
        if lag_int != lag or lag_int < 0:
            raise ValueError(f"FailedBreakoutDepthComponent: lag must be an integer >= 0, got {lag!r}")
        self.lag = lag_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        p = self.period
        fw = self.fail_window
        ex = self.exclude_current
        n = len(data)
        e = n - 1 - self.lag
        close = data["close"].astype(float).to_numpy()
        first = e - p - fw - ex + 1
        if self.source == "close":
            src = close
            if np.isnan(close[first:e + 1]).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
        else:
            src = data["high"].astype(float).to_numpy()
            if np.isnan(src[first:e - ex]).any() or np.isnan(close[e - fw - ex + 1:e + 1]).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
        if ex == 0:
            candidates = range(e, e - fw, -1)
        else:
            candidates = range(e - 1, e - fw - 1, -1)
        found = None
        level = None
        for j in candidates:
            hj = float(np.max(src[j - p:j]))
            if close[j] > hj:
                found = j
                level = hj
                break
        if found is None:
            self._raw_value = 0.0
            self.confidence = 1.0
            self.debug_info = {"breakout_bar": None, "e": e}
            return
        if self.reference == "breakout_low":
            r = float(data["low"].astype(float).iloc[found])
        else:
            r = level
        if np.isnan(r) or not r > 0:
            self._raw_value = float("nan")
        else:
            self._raw_value = float(max(0.0, r - close[e]) / r * 100.0)
        self.confidence = 1.0
        self.debug_info = {"breakout_bar": int(found), "e": e, "H": level, "R": r}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.fail_window + self.exclude_current + self.lag


class FailedBreakoutVolumeRatioComponent(SubStrategyComponent):
    """
    The volume of a failed breakout bar against its own average, on bar t:

        j = the most recent bar in t-fail_window+1 .. t (bar t included) with close[j] > H(j)
            source = "close" (default): H(j) = max(close[j-period] .. close[j-1])
            source = "high":            H(j) = max(high[j-period] .. high[j-1])
        failed breakout: such a j exists and close[t] < H(j)
        r = volume[j] / mean(volume[j-volume_period+1 .. j])
        form = "ratio" (default): raw_value = r
        form = "thin":            raw_value = max(0, 1 - r)
        raw_value = 0.0 when no bar of the window broke out, or when close[t] >= H(j)
        (so 0.0 when bar t itself breaks out).

    Range: "ratio" is 0, or above 0 up to volume_period (the mean includes volume[j]). "thin" is 0 to below 1:
    it is 0 when the breakout bar's volume is at or above its average and grows toward 1 as that volume thins.
    Both are never negative and have no direction. They are graded and continuous in the volumes.
    form "ratio" is the original output, unchanged.
    Warm-up: max(period + fail_window, volume_period + fail_window - 1) rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only rows up to and including bar t (the last row of data). The closes
    (and highs) of bars t-period-fail_window+1 .. t and the volumes of bars j-volume_period+1 .. j are read,
    with j <= t. Each is known at its bar's close.

    NaN: a NaN close in the rows read (or a NaN high, with source "high") gives NaN. For a failed breakout,
    a NaN volume in bars j-volume_period+1 .. j, or a mean volume not above 0 (never on real bars), gives NaN.
    Building the component raises for period < 1, fail_window < 1, volume_period < 2, a source other than
    "close" or "high", or a form other than "ratio" or "thin".
    """

    def __init__(self, name="FailedBreakoutVolumeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"FailedBreakoutVolumeRatioComponent: period must be >= 1, got {self.period}")
        self.fail_window = int(self.parameters.get("fail_window", 3))
        if self.fail_window < 1:
            raise ValueError(
                f"FailedBreakoutVolumeRatioComponent: fail_window must be >= 1, got {self.fail_window}")
        self.volume_period = int(self.parameters.get("volume_period", 20))
        if self.volume_period < 2:
            raise ValueError(
                f"FailedBreakoutVolumeRatioComponent: volume_period must be >= 2, got {self.volume_period}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(
                f"FailedBreakoutVolumeRatioComponent: source must be 'close' or 'high', got {self.source!r}")
        self.form = self.parameters.get("form", "ratio")
        if self.form not in ("ratio", "thin"):
            raise ValueError(
                f"FailedBreakoutVolumeRatioComponent: form must be 'ratio' or 'thin', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float).to_numpy()
        n = len(close)
        t = n - 1
        p = self.period
        fw = self.fail_window
        if self.source == "close":
            ref = close
            if np.isnan(close[n - p - fw:]).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
        else:
            ref = data['high'].astype(float).to_numpy()
            if np.isnan(ref[t - p - fw + 1:t]).any() or np.isnan(close[t - fw + 1:]).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
        j = None
        h_j = None
        for cand in range(t, t - fw, -1):
            h = float(np.max(ref[cand - p:cand]))
            if close[cand] > h:
                j = cand
                h_j = h
                break
        if j is None or not close[t] < h_j:
            self._raw_value = 0.0
            self.confidence = 1.0
            self.debug_info = {'breakout_bar': j, 'prior_high': h_j}
            return
        vol = data['volume'].astype(float).to_numpy()
        win = vol[j - self.volume_period + 1:j + 1]
        if np.isnan(win).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        m = float(np.mean(win))
        if not m > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = float(vol[j] / m)
        if self.form == "thin":
            self._raw_value = float(max(0.0, 1.0 - r))
        else:
            self._raw_value = r
        self.confidence = 1.0
        self.debug_info = {'breakout_bar': j, 'prior_high': h_j, 'volume_ratio': r, 'form': self.form}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.period + self.fail_window, self.volume_period + self.fail_window - 1)


class FailedBreakoutExcursionComponent(SubStrategyComponent):
    """
    How far a breakout pushed above the old high before the close fell back under it:

        j = the most recent bar in t-fail_window+1 .. t (bar t included) with close[j] > H(j),
            H(j) = max(close[j-period] .. close[j-1])
        peak_source = "high" (default): P = max(high[j .. t])
        peak_source = "close":          P = max(close[j .. t])
        raw_value = (P - H(j)) / H(j) x 100   when close[t] < H(j)
        raw_value = 0                          when no bar of the window broke out, or close[t] >= H(j)

    Range: 0, or above 0 and unbounded above (at least (close[j] - H(j)) / H(j) x 100 when non-zero,
    since P >= close[j]); never negative; no direction. Graded: it grows linearly with the peak's
    distance above the old high. peak_source "high" is the original output, unchanged.
    Warm-up: period + fail_window rows, bar t included.

    NaN: a NaN close in the last period + fail_window rows gives NaN; with peak_source "high", a NaN
    high in bars j .. t (read only for a failed breakout) gives NaN; an H(j) not above 0 gives NaN
    (never on real bars). Building raises for period < 1, fail_window < 1, or a peak_source other
    than "high" or "close".

    WHY THIS CANNOT LEAK: it reads only the close of the last period + fail_window rows up to and
    including bar t (the last row of data), and with peak_source "high" the high of bars j .. t;
    every one of these is known at bar t's close.
    """

    def __init__(self, name="FailedBreakoutExcursion", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"FailedBreakoutExcursionComponent: period must be >= 1, got {self.period}")
        self.fail_window = int(self.parameters.get("fail_window", 4))
        if self.fail_window < 1:
            raise ValueError(
                f"FailedBreakoutExcursionComponent: fail_window must be >= 1, got {self.fail_window}")
        self.peak_source = self.parameters.get("peak_source", "high")
        if self.peak_source not in ("high", "close"):
            raise ValueError(
                f"FailedBreakoutExcursionComponent: peak_source must be 'high' or 'close', got {self.peak_source!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        close = data['close'].astype(float).to_numpy()[-n:]
        self.confidence = 1.0
        if np.isnan(close).any():
            self._raw_value = float("nan")
            return
        t = n - 1
        j = None
        h = None
        for jj in range(t, t - self.fail_window, -1):
            hj = float(np.max(close[jj - self.period:jj]))
            if close[jj] > hj:
                j = jj
                h = hj
                break
        if j is None:
            self._raw_value = 0.0
            return
        if not h > 0:
            self._raw_value = float("nan")
            return
        if close[t] >= h:
            self._raw_value = 0.0
            return
        if self.peak_source == "high":
            highs = data['high'].astype(float).to_numpy()[-n:][j:]
            if np.isnan(highs).any():
                self._raw_value = float("nan")
                return
            p = float(np.max(highs))
        else:
            p = float(np.max(close[j:]))
        self._raw_value = float((p - h) / h * 100.0)
        self.debug_info = {'breakout_offset': t - j, 'old_high': h, 'peak': p,
                           'peak_source': self.peak_source}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.fail_window


class FailedBreakoutDepthInUsualMovesComponent(SubStrategyComponent):
    """
    Depth of a failed breakout's re-entry close under the old closing high, in usual one-bar moves:

        e = t - lag
        j = the most recent bar with close[j] > H(j), searched in
            exclude_current = 1 (default): e - fail_window .. e - 1   (bar e excluded)
            exclude_current = 0:           e - fail_window + 1 .. e   (bar e included)
        H(j) = max(close[j - period] .. close[j - 1])
        s(e) = std (ddof 1) of the vol_period returns close[i] / close[i-1] - 1, i = e - vol_period + 1 .. e
        raw_value = max(0, H(j) - close[e]) / H(j) / s(e)
        raw_value = 0 when no bar of the window broke out, or when s(e) = 0

    Range: 0 and up, unbounded above, never negative, no direction. It is 0 when close[e] >= H(j), and so 0
    when bar e itself breaks out with exclude_current 0. It grows linearly as close[e] sinks below the old high.
    exclude_current 1 with lag 0 (the defaults) is the original output, unchanged.
    Warm-up: max(period + fail_window + exclude_current, vol_period + 1) + lag rows, bar t included.

    NaN: a NaN close, or a close not above 0, among rows t - warmup + 1 .. e gives NaN.
    s(e) = 0 gives 0 (never on real bars).
    Building raises for period < 1, fail_window < 1, vol_period < 2, exclude_current not 0 or 1,
    or lag not an integer >= 0.

    WHY THIS CANNOT LEAK: it reads only the `close` column of rows t - warmup + 1 .. t - lag, all at or before
    bar t (the last row of data); no row after bar t - lag is read.
    """

    def __init__(self, name="FailedBreakoutDepthInUsualMoves", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"FailedBreakoutDepthInUsualMovesComponent: period must be >= 1, got {self.period}")
        self.fail_window = int(self.parameters.get("fail_window", 3))
        if self.fail_window < 1:
            raise ValueError(
                f"FailedBreakoutDepthInUsualMovesComponent: fail_window must be >= 1, got {self.fail_window}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"FailedBreakoutDepthInUsualMovesComponent: vol_period must be >= 2, got {self.vol_period}")
        ex = self.parameters.get("exclude_current", 1)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(
                f"FailedBreakoutDepthInUsualMovesComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        lag = self.parameters.get("lag", 0)
        if isinstance(lag, bool):
            raise ValueError(f"FailedBreakoutDepthInUsualMovesComponent: lag must be an integer >= 0, got {lag!r}")
        try:
            lag_int = int(lag)
        except (TypeError, ValueError):
            raise ValueError(f"FailedBreakoutDepthInUsualMovesComponent: lag must be an integer >= 0, got {lag!r}")
        if lag_int != lag or lag_int < 0:
            raise ValueError(f"FailedBreakoutDepthInUsualMovesComponent: lag must be an integer >= 0, got {lag!r}")
        self.lag = lag_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].astype(float).to_numpy()
        n = len(c)
        e = n - 1 - self.lag
        req = self.get_required_periods()
        seg = c[n - req:e + 1]
        if np.isnan(seg).any() or (seg <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        x = self.exclude_current
        j_found = None
        h_found = None
        for j in range(e - x, e - x - self.fail_window, -1):
            h = float(np.max(c[j - self.period:j]))
            if c[j] > h:
                j_found = j
                h_found = h
                break
        rets = c[e - self.vol_period + 1:e + 1] / c[e - self.vol_period:e] - 1.0
        s = float(np.std(rets, ddof=1))
        if j_found is None or not s > 0:
            value = 0.0
        else:
            value = max(0.0, h_found - float(c[e])) / h_found / s
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'breakout_bar_offset': None if j_found is None else int(n - 1 - j_found),
                           'old_high': h_found, 'std': s, 'lag': self.lag,
                           'exclude_current': self.exclude_current}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.period + self.fail_window + self.exclude_current, self.vol_period + 1) + self.lag


class BreakoutLowDepthPerRunUpComponent(SubStrategyComponent):
    """
    Depth of the close under the low of the most recent breakout bar, discounted by the rise into that bar:

        H(j) = max(high[j - period] .. high[j - 1])              (bar j excluded)
        j    = the most recent bar in t - fail_window + 1 .. t with close[j] > H(j)
        D    = max(0, low[j] - close[t]) / low[j] x 100
        U    = max(0, close[j] / close[j - rise_period] - 1) x 100
        raw_value = D / (1 + U)
        raw_value = 0.0 when no bar of the window broke out.

    Range: 0 to below 100, never negative, no direction. It is 0 with no breakout in the window, or when
    close[t] >= low[j] (so 0 when bar t itself breaks out). It grows as the close sinks below the breakout
    bar's low and as the run-up into bar j shrinks (U = 0 for a flat or falling run-up). Graded.
    Warm-up: max(period, rise_period) + fail_window rows, bar t included.

    NaN: a NaN high in bars t-fail_window-period+1 .. t-1, a NaN close in bars t-fail_window+1 .. t, or a
    NaN low[j] or close[j - rise_period] for the chosen bar gives NaN. A low[j] or close[j - rise_period]
    not above 0 gives NaN (never on real bars).
    Building the component raises for period < 1, fail_window < 1 or rise_period < 1.

    WHY THIS CANNOT LEAK: it reads only high, low and close of rows up to and including bar t (the last row
    of data): highs of bars t-fail_window-period+1 .. t-1, closes of bars t-fail_window+1 .. t, and low[j],
    close[j - rise_period] with j <= t; every value is known at its bar's close.
    """

    def __init__(self, name="BreakoutLowDepthPerRunUp", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"BreakoutLowDepthPerRunUpComponent: period must be >= 1, got {self.period}")
        self.fail_window = int(self.parameters.get("fail_window", 3))
        if self.fail_window < 1:
            raise ValueError(
                f"BreakoutLowDepthPerRunUpComponent: fail_window must be >= 1, got {self.fail_window}")
        self.rise_period = int(self.parameters.get("rise_period", 20))
        if self.rise_period < 1:
            raise ValueError(
                f"BreakoutLowDepthPerRunUpComponent: rise_period must be >= 1, got {self.rise_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        high = data['high'].to_numpy(dtype=float)
        low = data['low'].to_numpy(dtype=float)
        close = data['close'].to_numpy(dtype=float)
        t = len(close) - 1
        p, fw, rp = self.period, self.fail_window, self.rise_period
        hs = high[t - fw - p + 1:t]
        cs = close[t - fw + 1:t + 1]
        self.confidence = 1.0
        if np.isnan(hs).any() or np.isnan(cs).any():
            self._raw_value = float("nan")
            return
        j = None
        for cand in range(t, t - fw, -1):
            h_prior = float(np.max(high[cand - p:cand]))
            if close[cand] > h_prior:
                j = cand
                break
        if j is None:
            self._raw_value = 0.0
            self.debug_info = {'breakout_bar': None}
            return
        lj = float(low[j])
        base = float(close[j - rp])
        if np.isnan(lj) or np.isnan(base) or not lj > 0 or not base > 0:
            self._raw_value = float("nan")
            return
        depth = max(0.0, lj - float(close[t])) / lj * 100.0
        rise = max(0.0, float(close[j]) / base - 1.0) * 100.0
        self._raw_value = float(depth / (1.0 + rise))
        self.debug_info = {'breakout_bar_offset': t - j, 'breakout_low': lj, 'depth_pct': depth,
                           'run_up_pct': rise}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.period, self.rise_period) + self.fail_window


class FailedBreakoutDepthVolatilityRatioComponent(SubStrategyComponent):
    """
    Depth of a failed closing breakout under the old high, weighted by how calm the recent bars are:

        j = the most recent bar with close[j] > H(j), H(j) = max(close[j-period] .. close[j-1]),
            searched in t-fail_window .. t-1      (exclude_current = 1, default; bar t excluded)
            or in       t-fail_window+1 .. t      (exclude_current = 0)
        depth = max(0, H(j) - close[t]) / H(j) x 100        (0 when no bar of the window broke out)
        r[i] = close[i] / close[i-1] - 1
        s_recent = std (ddof 1) of r[t-vol_period+1 .. t]
        s_base   = std (ddof 1) of r[t-base_vol_period+1 .. t]
        raw_value = depth x s_base / s_recent               (0 when s_recent = 0)

    Range: 0 and up, unbounded above, never negative; no direction. It is 0 with no breakout in the window, or with
    close[t] at or above H(j). It grows as the close sinks under the old high and as the recent volatility falls
    below the longer one.
    Warm-up: max(period + fail_window + exclude_current, vol_period + 1, base_vol_period + 1) rows, bar t included
    (61 at the defaults).
    NaN: a NaN close in those rows gives NaN, and so does a close not above 0 there or an H(j) not above 0 (never on
    real bars). s_recent = 0 (a flat return window, never on real bars) gives 0.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last warm-up rows of data, the last of them being
    bar t; every breakout test, high and return uses closes at or before bar t.
    """

    def __init__(self, name="FailedBreakoutDepthVolRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"FailedBreakoutDepthVolatilityRatioComponent: period must be >= 1, got {self.period}")
        self.fail_window = int(self.parameters.get("fail_window", 3))
        if self.fail_window < 1:
            raise ValueError(
                f"FailedBreakoutDepthVolatilityRatioComponent: fail_window must be >= 1, got {self.fail_window}")
        ex = self.parameters.get("exclude_current", 1)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(
                f"FailedBreakoutDepthVolatilityRatioComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"FailedBreakoutDepthVolatilityRatioComponent: vol_period must be >= 2, got {self.vol_period}")
        self.base_vol_period = int(self.parameters.get("base_vol_period", 60))
        if self.base_vol_period < 2:
            raise ValueError(
                f"FailedBreakoutDepthVolatilityRatioComponent: base_vol_period must be >= 2, "
                f"got {self.base_vol_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-n:]
        t = n - 1
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if self.exclude_current == 1:
            lo, hi = t - self.fail_window, t - 1
        else:
            lo, hi = t - self.fail_window + 1, t
        depth = 0.0
        hj = None
        for j in range(hi, lo - 1, -1):
            h = float(np.max(c[j - self.period:j]))
            if c[j] > h:
                hj = h
                break
        if hj is not None:
            if not hj > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            depth = max(0.0, hj - c[t]) / hj * 100.0
        r = c[1:] / c[:-1] - 1.0
        s_recent = float(np.std(r[-self.vol_period:], ddof=1))
        s_base = float(np.std(r[-self.base_vol_period:], ddof=1))
        if s_recent == 0.0:
            value = 0.0
        else:
            value = depth * s_base / s_recent
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'old_high': hj, 'depth_pct': depth, 's_recent': s_recent, 's_base': s_base}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period + self.fail_window + self.exclude_current,
                   self.vol_period + 1, self.base_vol_period + 1)


class FailedBreakoutDepthRunUpDiscountComponent(SubStrategyComponent):
    """
    Depth of a failed closing breakout under the old high, discounted by the rally into the breakout:

        j    = the most recent bar in t-fail_window+1 .. t (bar t included) with close[j] > H(j),
               H(j) = max(close[j-period] .. close[j-1])
        R(j) = close[j] / close[j-rise_period] - 1
        m    = mean over i = t-window+1 .. t of abs(close[i] / close[i-rise_period] - 1)
        raw_value = max(0, H(j) - close[t]) / H(j) x 100 x max(0, 1 - R(j) / m)

    The value is 0 when no bar of the window broke out, when close[t] >= H(j) (so 0 when bar t itself breaks out),
    or when m = 0.
    Range: 0 and up, never negative, no direction. The depth is below 100, and the weight is 0 to 1 + 1/m: it is 0
    once the run-up is one usual rise_period-bar move or more, 1 for a flat run-up, and above 1 for a falling one.
    Graded: continuous in close[t] while the same breakout stays the most recent.
    Warm-up: max(period + fail_window, rise_period + fail_window, window + rise_period) rows, bar t included
    (140 at the defaults).
    NaN: a NaN close in those rows gives NaN, and so does a close not above 0 there (never on real bars).

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last get_required_periods() rows of data, ending
    at bar t (the last row). Every H(j), R(j) and m uses closes at or before bar t.
    """

    def __init__(self, name="FailedBreakoutDepthRunUpDiscount", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        self.fail_window = int(self.parameters.get("fail_window", 10))
        self.rise_period = int(self.parameters.get("rise_period", 20))
        self.window = int(self.parameters.get("window", 120))
        if self.period < 1:
            raise ValueError(f"FailedBreakoutDepthRunUpDiscountComponent: period must be >= 1, got {self.period}")
        if self.fail_window < 1:
            raise ValueError(
                f"FailedBreakoutDepthRunUpDiscountComponent: fail_window must be >= 1, got {self.fail_window}")
        if self.rise_period < 1:
            raise ValueError(
                f"FailedBreakoutDepthRunUpDiscountComponent: rise_period must be >= 1, got {self.rise_period}")
        if self.window < 1:
            raise ValueError(f"FailedBreakoutDepthRunUpDiscountComponent: window must be >= 1, got {self.window}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        self.confidence = 1.0
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            return
        t = n - 1
        j = None
        hj = None
        for jj in range(t, t - self.fail_window, -1):
            h = float(np.max(c[jj - self.period:jj]))
            if c[jj] > h:
                j = jj
                hj = h
                break
        if j is None or not c[t] < hj:
            self._raw_value = 0.0
            self.debug_info = {"breakout_offset": None if j is None else t - j}
            return
        depth = (hj - c[t]) / hj * 100.0
        idx = np.arange(t - self.window + 1, t + 1)
        m = float(np.mean(np.abs(c[idx] / c[idx - self.rise_period] - 1.0)))
        if not m > 0:
            self._raw_value = 0.0
            return
        r = float(c[j] / c[j - self.rise_period] - 1.0)
        w = max(0.0, 1.0 - r / m)
        self._raw_value = float(depth * w)
        self.debug_info = {"breakout_offset": t - j, "old_high": hj, "depth": depth, "run_up": r,
                           "mean_abs_move": m, "weight": w}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period + self.fail_window, self.rise_period + self.fail_window,
                   self.window + self.rise_period)


class VolatilityWeightedFallComponent(SubStrategyComponent):
    """
    Bar t's fall weighted by the coin's recent volatility:

        r[j] = close[j] / close[j-1] - 1,  j = t - vol_period + 1 .. t   (bar t's return included)
        s    = std(r, ddof=1)
        raw_value = max(0, -r[t]) x 100 x s

    Range: 0 and up, unbounded above, never negative, no direction. It is 0 on up bars and flat bars, and it grows
    with the depth of bar t's fall (in percent) and with the volatility s of the last vol_period one-bar returns.
    Graded and continuous in the closes.
    Warm-up: vol_period + 1 rows, bar t included.

    NaN: a NaN close in the last vol_period + 1 rows gives NaN. A close not above 0 there also gives NaN (never on
    real bars). Building the component raises for a vol_period below 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last vol_period + 1 rows of data, bar t (the last
    row) included. Each close is known at its bar's close.
    """

    def __init__(self, name="VolatilityWeightedFall", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"VolatilityWeightedFallComponent: vol_period must be >= 2, got {self.vol_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        closes = data['close'].astype(float).iloc[-(self.vol_period + 1):].to_numpy()
        if np.isnan(closes).any() or (closes <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = closes[1:] / closes[:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        fall = max(0.0, -float(rets[-1])) * 100.0
        self._raw_value = float(fall * s)
        self.confidence = 1.0
        self.debug_info = {'fall_pct': fall, 'vol': s}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.vol_period + 1


class BarBodySizeComponent(SubStrategyComponent):
    """
    The size of the current bar's body, on every bar:

        B = abs(close[t] - open[t])
        relative_to = "open" (default):
            form = "body" (default): B / open[t] x 100
            form = "drop":           max(0, open[t] - close[t]) / open[t] x 100
        relative_to = "range" (R = high[t] - low[t]):
            form = "body":     B / R                          (0.0 when R = 0)
            form = "flatness": 1 - B / R                      (1.0 when R = 0)
            form = "drop":     max(0, open[t] - close[t]) / R (0.0 when R = 0)

    form "body" is the original output, unchanged. form "drop" is the downward body only: it is 0 on bars closing
    at or above their open and grows linearly with the fall from open to close.
    Range: "body", "open": 0 and up. "body", "range" and "flatness": 0 to 1 on real bars. "drop", "open": 0 to below
    100. "drop", "range": 0 to 1 on real bars. Never negative, no direction.
    Warm-up: 1 row (bar t only).

    WHY THIS CANNOT LEAK: it reads only the open and close (and, with relative_to "range", the high and low) of the
    last row of data, bar t, all known at bar t's close.

    NaN: a NaN in any value read gives NaN. With relative_to "open", an open not above 0 gives NaN (never on real
    bars). A missing column raises. Building the component raises for a relative_to other than "open" or "range",
    a form other than "body", "flatness" or "drop", or form "flatness" with relative_to "open".
    """

    def __init__(self, name="BarBodySize", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.relative_to = self.parameters.get("relative_to", "open")
        if self.relative_to not in ("open", "range"):
            raise ValueError(
                f"BarBodySizeComponent: relative_to must be 'open' or 'range', got {self.relative_to!r}")
        self.form = self.parameters.get("form", "body")
        if self.form not in ("body", "flatness", "drop"):
            raise ValueError(
                f"BarBodySizeComponent: form must be 'body', 'flatness' or 'drop', got {self.form!r}")
        if self.form == "flatness" and self.relative_to != "range":
            raise ValueError("BarBodySizeComponent: form 'flatness' needs relative_to 'range'")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        o = float(data["open"].iloc[-1])
        c = float(data["close"].iloc[-1])
        vals = [o, c]
        h = l = float("nan")
        if self.relative_to == "range":
            h = float(data["high"].iloc[-1])
            l = float(data["low"].iloc[-1])
            vals += [h, l]
        if any(np.isnan(v) for v in vals):
            value = float("nan")
        else:
            body = abs(c - o)
            drop = max(0.0, o - c)
            if self.relative_to == "open":
                if not o > 0:
                    value = float("nan")
                elif self.form == "drop":
                    value = drop / o * 100.0
                else:
                    value = body / o * 100.0
            else:
                r = h - l
                if self.form == "flatness":
                    value = 1.0 if r == 0 else 1.0 - body / r
                elif self.form == "drop":
                    value = 0.0 if r == 0 else drop / r
                else:
                    value = 0.0 if r == 0 else body / r
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"open": o, "close": c, "relative_to": self.relative_to, "form": self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return 1


class VolumeWeightedCloseLocationComponent(SubStrategyComponent):
    """
    Close location in the bar's range, weighted by the bar's volume against its average volume:

        base = volume[t - volume_period - exclude_current + 1 .. t - exclude_current]
            exclude_current = 0 (default): volume[t - volume_period + 1 .. t]  (bar t included)
            exclude_current = 1:           volume[t - volume_period .. t - 1]  (bar t excluded)
        ratio = volume[t] / mean(base)
        rng = high[t] - low[t]
        reference = "signed" (default): loc = 2 x (close[t] - low[t]) / rng - 1   (0 when rng = 0)
        reference = "low":              loc = (close[t] - low[t]) / rng            (0.5 when rng = 0)
        reference = "high":             loc = (high[t] - close[t]) / rng           (0.5 when rng = 0)
        raw_value = loc x ratio

    The defaults ("signed", exclude_current 0) give the original output, unchanged.
    Range: "signed" is signed, positive when the close is in the upper half of the bar. "low" and "high" are
    0 and up, never negative. "high" is 0 with the close at the high and grows as the close nears the low.
    With exclude_current 0 the ratio is at most volume_period; with exclude_current 1 it is unbounded above.
    Graded, continuous in the close and the volumes while rng > 0.
    Warm-up: volume_period + exclude_current rows, bar t included.

    NaN: a NaN high, low or close on bar t, a NaN volume[t], or a NaN volume in the base gives NaN. A base mean
    not above 0 gives NaN (never on real bars).
    Building the component raises for a volume_period below 2, an exclude_current other than 0 or 1, or a
    reference other than "signed", "low" or "high".

    WHY THIS CANNOT LEAK: it reads high, low and close of the last row (bar t) and volume over at most the last
    volume_period + exclude_current rows, all at or before bar t; every value is known at bar t's close.
    """

    def __init__(self, name="VolumeWeightedCloseLocation", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.volume_period = int(self.parameters.get("volume_period", 20))
        if self.volume_period < 2:
            raise ValueError(
                f"VolumeWeightedCloseLocationComponent: volume_period must be >= 2, got {self.volume_period}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(
                f"VolumeWeightedCloseLocationComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self.reference = self.parameters.get("reference", "signed")
        if self.reference not in ("signed", "low", "high"):
            raise ValueError(
                "VolumeWeightedCloseLocationComponent: reference must be 'signed', 'low' or 'high', "
                f"got {self.reference!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        h = float(data["high"].iloc[-1])
        l = float(data["low"].iloc[-1])
        c = float(data["close"].iloc[-1])
        vol = data["volume"].astype(float).to_numpy()
        v_t = float(vol[-1])
        ex = self.exclude_current
        base = vol[n - self.volume_period - ex: n - ex]
        if np.isnan(h) or np.isnan(l) or np.isnan(c) or np.isnan(v_t) or np.isnan(base).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        den = float(np.mean(base))
        if not den > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rng = h - l
        if self.reference == "signed":
            loc = 0.0 if rng == 0 else 2.0 * (c - l) / rng - 1.0
        elif self.reference == "low":
            loc = 0.5 if rng == 0 else (c - l) / rng
        else:
            loc = 0.5 if rng == 0 else (h - c) / rng
        ratio = v_t / den
        self._raw_value = float(loc * ratio)
        self.confidence = 1.0
        self.debug_info = {"location": loc, "volume_ratio": ratio, "reference": self.reference,
                           "exclude_current": ex}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.volume_period + self.exclude_current


class VolumeWeightedCloseLocationVolatilityRatioComponent(SubStrategyComponent):
    """
    Low close on heavy volume in a volatile market, on every bar:

        loc   = (high[t] - close[t]) / (high[t] - low[t])      (0.5 when high[t] == low[t])
        vr    = volume[t] / mean(volume[t - volume_period .. t - 1])   (bar t excluded from the base)
        s(i)  = std (ddof 1) of the vol_period one-bar returns close[j] / close[j-1] - 1, j = i-vol_period+1 .. i
        volr  = s(t) / mean(s(t - vol_lookback + 1) .. s(t))
        raw_value = loc * vr * volr

    Range: 0 and up, unbounded above, never negative, with no direction. It is 0 with the close at the bar's high
    and grows as the close nears the low, as volume rises above its prior average, and as volatility rises above
    its average (volr is at most vol_lookback because the mean includes s(t)).
    Warm-up: max(volume_period + 1, vol_lookback + vol_period) rows, bar t included (80 at the defaults).
    NaN: a NaN in any high, low, close or volume read gives NaN. A close not above 0 among the closes read, a base
    mean volume not above 0, or a mean of s equal to 0 also gives NaN (never seen on real bars).
    Building the component raises for volume_period < 2, vol_period < 2 or vol_lookback < 1.

    WHY THIS CANNOT LEAK: it reads only the rows up to and including bar t (the last row of data). These are
    high[t], low[t], volume of bars t-volume_period .. t, and closes of the last vol_lookback + vol_period rows,
    all known at bar t's close.
    """

    def __init__(self, name="VolumeWeightedCloseLocationVolatilityRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.volume_period = int(self.parameters.get("volume_period", 20))
        if self.volume_period < 2:
            raise ValueError(f"volume_period must be >= 2, got {self.volume_period}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"vol_period must be >= 2, got {self.vol_period}")
        self.vol_lookback = int(self.parameters.get("vol_lookback", 60))
        if self.vol_lookback < 1:
            raise ValueError(f"vol_lookback must be >= 1, got {self.vol_lookback}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        nan = float("nan")
        h = float(data["high"].iloc[-1])
        lo = float(data["low"].iloc[-1])
        c_t = float(data["close"].iloc[-1])
        vol = data["volume"].astype(float).to_numpy()
        v_t = vol[-1]
        base = vol[-(self.volume_period + 1):-1]
        n_c = self.vol_lookback + self.vol_period
        c = data["close"].astype(float).to_numpy()[-n_c:]
        if (np.isnan(h) or np.isnan(lo) or np.isnan(c_t) or np.isnan(v_t)
                or np.isnan(base).any() or np.isnan(c).any() or (c <= 0).any()):
            self._raw_value = nan
            self.confidence = 1.0
            return
        rng = h - lo
        loc = 0.5 if rng == 0 else (h - c_t) / rng
        base_mean = float(base.mean())
        if not base_mean > 0:
            self._raw_value = nan
            self.confidence = 1.0
            return
        vr = v_t / base_mean
        r = c[1:] / c[:-1] - 1.0
        s = np.array([np.std(r[k:k + self.vol_period], ddof=1) for k in range(self.vol_lookback)])
        s_mean = float(s.mean())
        if not s_mean > 0:
            self._raw_value = nan
            self.confidence = 1.0
            return
        volr = float(s[-1]) / s_mean
        self._raw_value = float(loc * vr * volr)
        self.confidence = 1.0
        self.debug_info = {"location": loc, "volume_ratio": vr, "volatility_ratio": volr}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.volume_period + 1, self.vol_lookback + self.vol_period)


class FallVolumeVolatilityWeightedComponent(SubStrategyComponent):
    """
    One-bar fall, weighted by the bar's volume against its prior average and by recent against longer volatility:

        r(j)      = close[j] / close[j-1] - 1
        fall      = max(0, -r(t)) x 100
        vratio    = volume[t] / mean(volume[t-volume_period .. t-1])        (bar t excluded from the base)
        s_recent  = std (ddof 1) of r(j), j = t-vol_period+1 .. t
        s_base    = std (ddof 1) of r(j), j = t-base_vol_period+1 .. t
        raw_value = fall x vratio x s_recent / s_base

    Range: 0 and up, unbounded above, never negative, no direction. It is 0 on up bars and flat bars, and grows
    with the fall, the volume ratio and the volatility ratio. Graded, and continuous in the prices and volumes.
    Warm-up: max(volume_period + 1, vol_period + 1, base_vol_period + 1) rows, bar t included (121 at the defaults).

    NaN: a NaN close among the closes read, or a NaN volume on bar t or in the base, gives NaN, whatever the move's
    sign. A close not above 0 among those read, a base mean volume not above 0, or an s_base of 0 gives NaN (never
    on real bars).
    Building the component raises for a volume_period below 1, or a vol_period or base_vol_period below 2.

    WHY THIS CANNOT LEAK: it reads only the close and volume columns of the last get_required_periods() rows of
    data, the last row being bar t; every value is known at bar t's close.
    """

    def __init__(self, name="FallVolVolWeighted", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.volume_period = int(self.parameters.get("volume_period", 20))
        self.vol_period = int(self.parameters.get("vol_period", 20))
        self.base_vol_period = int(self.parameters.get("base_vol_period", 120))
        if self.volume_period < 1:
            raise ValueError(f"FallVolumeVolatilityWeightedComponent: volume_period must be >= 1, got {self.volume_period}")
        if self.vol_period < 2:
            raise ValueError(f"FallVolumeVolatilityWeightedComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.base_vol_period < 2:
            raise ValueError(
                f"FallVolumeVolatilityWeightedComponent: base_vol_period must be >= 2, got {self.base_vol_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        nc = max(self.vol_period, self.base_vol_period) + 1
        closes = data["close"].astype(float).to_numpy()[-nc:]
        vols = data["volume"].astype(float).to_numpy()
        v_t = float(vols[-1])
        base = vols[-self.volume_period - 1:-1]
        self.confidence = 1.0
        if np.isnan(closes).any() or np.isnan(base).any() or np.isnan(v_t) or not (closes > 0).all():
            self._raw_value = float("nan")
            return
        mean_base = float(np.mean(base))
        if not mean_base > 0:
            self._raw_value = float("nan")
            return
        rets = closes[1:] / closes[:-1] - 1.0
        r_t = float(rets[-1])
        s_recent = float(np.std(rets[-self.vol_period:], ddof=1))
        s_base = float(np.std(rets[-self.base_vol_period:], ddof=1))
        if not s_base > 0:
            self._raw_value = float("nan")
            return
        fall = max(0.0, -r_t) * 100.0
        vratio = v_t / mean_base
        self._raw_value = float(fall * vratio * s_recent / s_base)
        self.debug_info = {"fall_pct": fall, "volume_ratio": vratio, "s_recent": s_recent, "s_base": s_base}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.volume_period + 1, self.vol_period + 1, self.base_vol_period + 1)


class FallVolumeTimesPriorDeclineComponent(SubStrategyComponent):
    """
    The day's fall in usual moves, times its volume multiple, times the decline before it:

        r(j) = close[j] / close[j-1] - 1
        s    = std (ddof 1) of r(j), j = t-vol_period+1 .. t            (bar t's return included)
        F    = max(0, -r(t)) / s                                        (0 when s = 0)
        V    = volume[t] / mean(volume[t-volume_period] .. volume[t-1])  (bar t excluded from the base)
        P    = max(0, -(close[t-1] / close[t-1-decline_period] - 1)) x 100
        raw_value = F x V x P

    Range: 0 and up, unbounded above, never negative; no direction. It is 0 on up and flat bars, and 0 when
    close[t-1] is not below close[t-1-decline_period]. It grows with the fall in usual moves, with the volume
    multiple and with the prior decline in percent.
    Warm-up: max(vol_period + 1, volume_period + 1, decline_period + 2) rows, bar t included (22 at the defaults).

    NaN: a NaN close among the last max(vol_period + 1, decline_period + 2) rows, or a NaN volume at bar t or in
    the base, gives NaN whatever the sign of the move. A close not above 0 there gives NaN, and so does a base
    mean volume not above 0 (neither is seen on real bars). s = 0 gives 0.
    Building the component raises for vol_period < 2, volume_period < 1 or decline_period < 1.

    WHY THIS CANNOT LEAK: it reads only the close and volume columns of the last rows of data, up to and
    including bar t (the last row); the prior decline ends at bar t-1 and the volume base ends at bar t-1.
    """

    def __init__(self, name="FallVolumePriorDecline", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"FallVolumeTimesPriorDeclineComponent: vol_period must be >= 2, got {self.vol_period}")
        self.volume_period = int(self.parameters.get("volume_period", 20))
        if self.volume_period < 1:
            raise ValueError(
                f"FallVolumeTimesPriorDeclineComponent: volume_period must be >= 1, got {self.volume_period}")
        self.decline_period = int(self.parameters.get("decline_period", 20))
        if self.decline_period < 1:
            raise ValueError(
                f"FallVolumeTimesPriorDeclineComponent: decline_period must be >= 1, got {self.decline_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n_close = max(self.vol_period + 1, self.decline_period + 2)
        close = data["close"].astype(float).to_numpy()[-n_close:]
        vol = data["volume"].astype(float).to_numpy()[-(self.volume_period + 1):]
        if np.isnan(close).any() or np.isnan(vol).any() or not (close > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        vp = self.vol_period
        rets = close[-vp:] / close[-vp - 1:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        r_t = float(close[-1] / close[-2] - 1.0)
        fall = max(0.0, -r_t) / s if s > 0 else 0.0
        base_mean = float(np.mean(vol[:-1]))
        if not base_mean > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        vratio = float(vol[-1]) / base_mean
        dp = self.decline_period
        decline = max(0.0, -(float(close[-2]) / float(close[-2 - dp]) - 1.0)) * 100.0
        self._raw_value = float(fall * vratio * decline)
        self.confidence = 1.0
        self.debug_info = {"fall_in_usual_moves": fall, "volume_ratio": vratio, "prior_decline_pct": decline,
                           "std": s}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.vol_period + 1, self.volume_period + 1, self.decline_period + 2)


class CloseLocationTimesVolatilityComponent(SubStrategyComponent):
    """
    The close's location under the bar's high times the recent volatility, on every bar:

        loc = (high[t] - close[t]) / (high[t] - low[t])        (0.5 when high[t] = low[t])
        r[j] = close[j] / close[j-1] - 1,  j = t - vol_period + 1 .. t   (bar t's return included)
        s = standard deviation (ddof 1) of those vol_period returns
        raw_value = loc x s

    Range and sign: 0 and up, never negative on real bars (the close lies inside [low, high], so loc is 0 to 1).
    It has no direction. It is 0 with the close at the bar's high, and it grows as the close nears the bar's low
    and as s rises. It is at most s.
    Warm-up: vol_period + 1 rows, bar t included (21 at the default).
    NaN: a NaN high[t], low[t] or a NaN close among the last vol_period + 1 rows gives NaN. A close not above 0
    among the return bases gives NaN (never on real bars). A zero range gives loc = 0.5.
    Building the component raises for a vol_period below 2.

    WHY THIS CANNOT LEAK: it reads high[t], low[t] and the closes of the last vol_period + 1 rows of data, bar t
    (the last row) included and nothing after it; each value is known at its bar's close.
    """

    def __init__(self, name="CloseLocationTimesVolatility", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"CloseLocationTimesVolatilityComponent: vol_period must be >= 2, got {self.vol_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.vol_period
        closes = data['close'].astype(float).to_numpy()[-(n + 1):]
        h = float(data['high'].iloc[-1])
        l = float(data['low'].iloc[-1])
        c = float(closes[-1])
        if np.isnan(closes).any() or np.isnan(h) or np.isnan(l):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        bases = closes[:-1]
        if not (bases > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = closes[1:] / bases - 1.0
        s = float(np.std(rets, ddof=1))
        rng = h - l
        loc = 0.5 if rng == 0 else (h - c) / rng
        self._raw_value = float(loc * s)
        self.confidence = 1.0
        self.debug_info = {'location': loc, 'volatility': s}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.vol_period + 1


class ExcessPowerReversalTimesMaDistanceComponent(SubStrategyComponent):
    """
    Excess predictive power of the nearness to the high, read as a reversal, times the trend distance:

        s(i)    = close[i] / max(close[i-high_period+1 .. i]) - 1
        y(i)    = close[i+horizon] / close[i] - 1
        w(u)    = Pearson corr of s(i) with y(i) over i = u-corr_lookback .. u-horizon
                  (0 when s or y is flat over those rows)
        wbar(t) = mean of w(t-mean_window) .. w(t-1)
        z(t)    = (s(t) - mean) / std (ddof 1) of s over bars t-z_window+1 .. t   (0 when s is flat there)
        SMA     = mean(close[t-ma_period+1 .. t])
        raw_value = max(0, -(w(t) - wbar(t)) * z(t)) * max(0, (close[t] - SMA) / SMA * 100)

    Range: 0 and up, unbounded above, never negative; no direction. It is 0 unless (w - wbar) * z < 0 and
    close[t] > SMA. Graded: it grows continuously with both factors.
    Warm-up: max(mean_window + corr_lookback, z_window - 1) + high_period rows, at least ma_period (820 at the
    defaults), bar t included.
    NaN: a NaN close, or a close not above 0, in the last (warm-up) rows gives NaN.
    Building raises for high_period < 2, horizon < 1, corr_lookback - horizon < 2, z_window < 2,
    mean_window < 1, ma_period < 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last (warm-up) rows up to and including bar t.
    The latest forward return used is y(t-horizon) = close[t] / close[t-horizon] - 1, which ends at bar t.
    """

    def __init__(self, name="ExcessPowerReversalTrend", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters
        self.high_period = int(p.get("high_period", 90))
        self.corr_lookback = int(p.get("corr_lookback", 365))
        self.horizon = int(p.get("horizon", 5))
        self.z_window = int(p.get("z_window", 365))
        self.mean_window = int(p.get("mean_window", 365))
        self.ma_period = int(p.get("ma_period", 100))
        if self.high_period < 2:
            raise ValueError(f"high_period must be >= 2, got {self.high_period}")
        if self.horizon < 1:
            raise ValueError(f"horizon must be >= 1, got {self.horizon}")
        if self.corr_lookback - self.horizon < 2:
            raise ValueError("corr_lookback - horizon must be >= 2")
        if self.z_window < 2:
            raise ValueError(f"z_window must be >= 2, got {self.z_window}")
        if self.mean_window < 1:
            raise ValueError(f"mean_window must be >= 1, got {self.mean_window}")
        if self.ma_period < 2:
            raise ValueError(f"ma_period must be >= 2, got {self.ma_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        T = len(c) - 1
        hp, L, h = self.high_period, self.corr_lookback, self.horizon
        hi = pd.Series(c).rolling(hp, min_periods=hp).max().to_numpy()
        s = c / hi - 1.0
        y = np.full(T + 1, np.nan)
        y[:T + 1 - h] = c[h:] / c[:T + 1 - h] - 1.0

        def corr(u):
            a = s[u - L:u - h + 1]
            b = y[u - L:u - h + 1]
            if a.max() == a.min() or b.max() == b.min():
                return 0.0
            da = a - a.mean()
            db = b - b.mean()
            den = np.sqrt(np.sum(da * da) * np.sum(db * db))
            if not den > 0:
                return 0.0
            return float(np.sum(da * db) / den)

        w_t = corr(T)
        wbar = float(np.mean([corr(T - k) for k in range(1, self.mean_window + 1)]))
        zw = s[T - self.z_window + 1:T + 1]
        if zw.max() == zw.min():
            z = 0.0
        else:
            sd = float(np.std(zw, ddof=1))
            z = float((s[T] - zw.mean()) / sd) if sd > 0 else 0.0
        sma = float(np.mean(c[T - self.ma_period + 1:T + 1]))
        dist = (c[T] - sma) / sma * 100.0
        rev = max(0.0, -(w_t - wbar) * z)
        trend = max(0.0, dist)
        self._raw_value = float(rev * trend)
        self.confidence = 1.0
        self.debug_info = {"w": w_t, "wbar": wbar, "z": z, "ma_distance": dist}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(max(self.mean_window + self.corr_lookback, self.z_window - 1) + self.high_period,
                   self.ma_period)


class RecentToPriorVolumeScaledReturnComponent(SubStrategyComponent):
    """
    The period-bar return in usual period-bar moves, weighted by recent volume against the volume just before it:

        R      = close[t] / close[t - period] - 1
        m      = mean over i = t-window+1 .. t of abs(close[i] / close[i - period] - 1)
        first  = R / m            (0.0 when m = 0)
        recent = mean(volume[t - period + 1 .. t])
        base   = mean(volume[t - period - base_period + 1 .. t - period])
        raw_value = first * recent / base

    Defaults: period 48, window 720, base_period 120, so the base is bars t-167 .. t-48.
    Range and sign: unbounded and signed like the period-bar return. It is 0 for a flat move. Its size grows
    with the move in usual moves, which is at most `window` because R is one of the averaged returns. It also
    grows with the volume ratio, which is above 0 and is 1 at equal means.
    Warm-up: max(window + period, period + base_period) rows (768 at the defaults), bar t included.
    NaN: a NaN close in the last window + period rows, or a NaN volume in either volume window, gives NaN.
    A close not above 0 there, or a base mean volume not above 0, also gives NaN (never on real bars).
    m = 0 gives 0.
    Building the component raises for period < 1, window < 1 or base_period < 1.

    WHY THIS CANNOT LEAK: it reads only the `close` and `volume` columns of the rows up to and including bar t
    (the last row of data). It reads at most the last max(window + period, period + base_period) rows.
    """

    def __init__(self, name="RecentToPriorVolumeScaledReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 48))
        self.window = int(self.parameters.get("window", 720))
        self.base_period = int(self.parameters.get("base_period", 120))
        if self.period < 1:
            raise ValueError(f"RecentToPriorVolumeScaledReturnComponent: period must be >= 1, got {self.period}")
        if self.window < 1:
            raise ValueError(f"RecentToPriorVolumeScaledReturnComponent: window must be >= 1, got {self.window}")
        if self.base_period < 1:
            raise ValueError(
                f"RecentToPriorVolumeScaledReturnComponent: base_period must be >= 1, got {self.base_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        P, W, B = self.period, self.window, self.base_period
        c = data['close'].astype(float).to_numpy()[-(W + P):]
        v = data['volume'].astype(float).to_numpy()
        recent = v[-P:]
        base = v[-(P + B):-P]
        if np.isnan(c).any() or not (c > 0).all() or np.isnan(recent).any() or np.isnan(base).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        base_mean = float(base.mean())
        if not base_mean > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = c[P:] / c[:W] - 1.0
        ret = float(rets[-1])
        m = float(np.abs(rets).mean())
        first = 0.0 if m == 0 else ret / m
        recent_mean = float(recent.mean())
        self._raw_value = float(first * recent_mean / base_mean)
        self.confidence = 1.0
        self.debug_info = {'return': ret, 'mean_abs_return': m, 'recent_volume': recent_mean,
                           'base_volume': base_mean}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.window + self.period, self.period + self.base_period)


class RiseTimesVolatilityCalmnessComponent(SubStrategyComponent):
    """
    A lagged rise weighted by how calm the market is now, on every bar:

        e = t - lag
        rise = max(0, close[e] / close[e - period] - 1)
        r[j] = close[j] / close[j-1] - 1
        s(i) = std (ddof 1) of r[i-vol_period+1 .. i]          (bar i's return included)
        ratio = mean(s(t-vol_lookback+1) .. s(t)) / s(t)
        raw_value = rise x ratio

    Range: 0 and up, unbounded above, never negative; no direction. It is 0 when the period-bar return
    ending at bar t-lag is 0 or negative. It grows with that rise and as the current volatility s(t) sits
    below its mean over the lookback (ratio 1 at equal volatility).
    Units: simple return (fraction) x ratio of volatilities.
    Warm-up: max(period + lag + 1, vol_lookback + vol_period) rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the rows up to and including bar t (the last
    row of data). The rise uses closes t-lag-period and t-lag, and the volatilities use the closes of bars
    t-vol_lookback-vol_period+1 .. t. A bar's close is known at that bar's close.

    NaN: a NaN close in the rows read gives NaN, and so does a close not above 0 there (never on real bars).
    s(t) = 0 gives NaN (never on real bars).
    Building the component raises for period < 1, lag < 0, vol_period < 2 or vol_lookback < 1.
    """

    def __init__(self, name="RiseTimesCalmness", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 24))
        self.lag = int(self.parameters.get("lag", 24))
        self.vol_period = int(self.parameters.get("vol_period", 720))
        self.vol_lookback = int(self.parameters.get("vol_lookback", 8760))
        if self.period < 1:
            raise ValueError(f"RiseTimesVolatilityCalmnessComponent: period must be >= 1, got {self.period}")
        if self.lag < 0:
            raise ValueError(f"RiseTimesVolatilityCalmnessComponent: lag must be >= 0, got {self.lag}")
        if self.vol_period < 2:
            raise ValueError(
                f"RiseTimesVolatilityCalmnessComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.vol_lookback < 1:
            raise ValueError(
                f"RiseTimesVolatilityCalmnessComponent: vol_lookback must be >= 1, got {self.vol_lookback}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data['close'].astype(float).iloc[-n:].reset_index(drop=True)
        if c.isna().any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        last = len(c) - 1
        base = float(c.iloc[last - self.lag - self.period])
        end = float(c.iloc[last - self.lag])
        rise = max(0.0, end / base - 1.0)
        r = c / c.shift(1) - 1.0
        s = r.rolling(self.vol_period).std(ddof=1)
        s_win = s.iloc[-self.vol_lookback:]
        s_t = float(s.iloc[-1])
        if s_win.isna().any() or not s_t > 0:
            self._raw_value = float("nan")
        else:
            ratio = float(s_win.mean()) / s_t
            self._raw_value = float(rise * ratio)
        self.confidence = 1.0
        self.debug_info = {'rise': rise, 's_t': s_t}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period + self.lag + 1, self.vol_lookback + self.vol_period)


class MeanAbsScaledReturnTimesVolatilityComponent(SubStrategyComponent):
    """
    The period-bar return in usual period-bar moves (optionally capped), times the one-bar volatility:

        x = (close[t] / close[t-period] - 1) / m
        m = mean over i = t-window+1 .. t of abs(close[i] / close[i-period] - 1)   (bar t included)
        x = 0 when m = 0
        cap = None (default): x unchanged (the original output)
        cap = c > 0:          x = clip(x, -c, +c)
        s = std (ddof 1) of r[j] = close[j] / close[j-1] - 1, j = t-vol_period+1 .. t
        raw_value = x * s

    Range: unbounded, signed like the period-bar return, 0 for a flat move. abs(x) is at most window (today's
    return is one of those averaged), and at most cap when cap is set. s is 0 and up.
    Graded: linear in the scaled move (up to cap usual moves, then flat), and growing with s.
    Warm-up: max(window + period, vol_period + 1) rows, bar t included (744 at the defaults).
    NaN: a NaN close, or a close not above 0, in the last max(window + period, vol_period + 1) rows gives NaN.
    m = 0 gives x = 0 (never on real bars).
    Building raises for period < 1, window < 1, vol_period < 2, or a cap that is set and not above 0.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(window + period, vol_period + 1)
    rows of data, the last row being bar t; no later row exists in data.
    """

    def __init__(self, name="MeanAbsScaledReturnTimesVol", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 24))
        self.window = int(self.parameters.get("window", 720))
        self.vol_period = int(self.parameters.get("vol_period", 720))
        if self.period < 1:
            raise ValueError(f"MeanAbsScaledReturnTimesVolatilityComponent: period must be >= 1, got {self.period}")
        if self.window < 1:
            raise ValueError(f"MeanAbsScaledReturnTimesVolatilityComponent: window must be >= 1, got {self.window}")
        if self.vol_period < 2:
            raise ValueError(
                f"MeanAbsScaledReturnTimesVolatilityComponent: vol_period must be >= 2, got {self.vol_period}")
        cap = self.parameters.get("cap", None)
        if cap is not None:
            try:
                cap = float(cap)
            except (TypeError, ValueError):
                raise ValueError(f"MeanAbsScaledReturnTimesVolatilityComponent: cap must be a number > 0, got {cap!r}")
            if not cap > 0:
                raise ValueError(f"MeanAbsScaledReturnTimesVolatilityComponent: cap must be > 0, got {cap!r}")
        self.cap = cap
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-need:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = len(c) - 1
        p = self.period
        idx = np.arange(t - self.window + 1, t + 1)
        rets = c[idx] / c[idx - p] - 1.0
        m = float(np.mean(np.abs(rets)))
        x = (c[t] / c[t - p] - 1.0) / m if m > 0 else 0.0
        if self.cap is not None:
            x = min(max(x, -self.cap), self.cap)
        j = np.arange(t - self.vol_period + 1, t + 1)
        r1 = c[j] / c[j - 1] - 1.0
        s = float(np.std(r1, ddof=1))
        self._raw_value = float(x * s)
        self.confidence = 1.0
        self.debug_info = {"scaled_move": float(x), "mean_abs_return": m, "vol": s, "cap": self.cap}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.window + self.period, self.vol_period + 1)


class UpCloseStreakLengthComponent(SubStrategyComponent):
    """
    Length of the current run of bars that moved to one side, on every bar.

        e = t - lag   (lag 0, default: bar t itself)
        X = close (source "close", default) or high (source "high")
        bar i moves when X[i] > X[i-1] (side "up", default) or X[i] < X[i-1] (side "down")
        n = number of consecutive moving bars ending at e (bar e included), capped at max_bars;
            n = 0 when bar e did not move
        completed streak: a maximal run of moving bars inside bars e-base_window+1 .. e whose
            preceding bar is in that window and did not move, and whose following bar is at or
            before e and did not move (the open streak ending at e is excluded); lengths uncapped
        base "none" (default): raw_value = n
        base "mean_streak":     raw_value = n / mean(completed streak lengths)
        base "rank":            raw_value = (number of completed streaks with length <= n) / K
        every base gives 0 when n = 0

    With side "down", source "high", max_bars 30, lag 1: the number of consecutive lower highs
    ending at t-1, capped at 30.
    Range: "none" 0 .. max_bars (integers, never negative); "mean_streak" 0 and up, at most
    max_bars; "rank" 0 to 1. No direction of its own beyond the side counted.
    Warm-up: max_bars + 1 + lag rows ("none"), max(max_bars, base_window) + 1 + lag rows
    ("mean_streak", "rank"), bar t included.
    NaN: a NaN in the source column among the rows read (the last warm-up - lag rows ending at
    bar e) gives NaN. With "mean_streak" or "rank", no completed streak while n > 0 gives NaN.
    lag 0 keeps every earlier output exactly.

    WHY THIS CANNOT LEAK: it reads only the `close` (or `high`) column of rows e-W+1 .. e,
    e = t - lag <= t, W = warm-up - lag; no row after bar t (nor after bar t-lag) is read.
    """

    def __init__(self, name="UpCloseStreakLength", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.max_bars = int(self.parameters.get("max_bars", 30))
        if self.max_bars < 1:
            raise ValueError(f"UpCloseStreakLengthComponent: max_bars must be >= 1, got {self.max_bars}")
        self.base = self.parameters.get("base", "none")
        if self.base not in ("none", "mean_streak", "rank"):
            raise ValueError(f"UpCloseStreakLengthComponent: base must be 'none', 'mean_streak' or 'rank', got {self.base!r}")
        self.base_window = int(self.parameters.get("base_window", 365))
        if self.base_window < 3:
            raise ValueError(f"UpCloseStreakLengthComponent: base_window must be >= 3, got {self.base_window}")
        self.side = self.parameters.get("side", "up")
        if self.side not in ("up", "down"):
            raise ValueError(f"UpCloseStreakLengthComponent: side must be 'up' or 'down', got {self.side!r}")
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"UpCloseStreakLengthComponent: source must be 'close' or 'high', got {self.source!r}")
        lag = self.parameters.get("lag", 0)
        if isinstance(lag, bool):
            lag = int(lag)
        try:
            lag_int = int(lag)
        except (TypeError, ValueError):
            raise ValueError(f"UpCloseStreakLengthComponent: lag must be an integer >= 0, got {lag!r}")
        if lag_int != lag or lag_int < 0:
            raise ValueError(f"UpCloseStreakLengthComponent: lag must be an integer >= 0, got {lag!r}")
        self.lag = lag_int
        self._raw_value = 0.0

    def _span(self) -> int:
        if self.base == "none":
            return self.max_bars + 1
        return max(self.max_bars, self.base_window) + 1

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        x = data[self.source].astype(float).to_numpy()
        w = self._span()
        end = len(x) - self.lag
        seg = x[end - w:end]
        self.confidence = 1.0
        if np.isnan(seg).any():
            self._raw_value = float("nan")
            return
        if self.side == "up":
            mv = seg[1:] > seg[:-1]
        else:
            mv = seg[1:] < seg[:-1]
        m = np.concatenate([[False], mv])
        last = len(seg) - 1
        n = 0
        k = last
        while k >= 1 and m[k] and n < self.max_bars:
            n += 1
            k -= 1
        if self.base == "none" or n == 0:
            self._raw_value = float(n)
            self.debug_info = {'n': n, 'lag': self.lag}
            return
        start = len(seg) - self.base_window
        lengths = []
        k = start
        while k <= last:
            if m[k]:
                a = k
                while k <= last and m[k]:
                    k += 1
                b = k - 1
                if a > start and b < last:
                    lengths.append(b - a + 1)
            else:
                k += 1
        if len(lengths) == 0:
            self._raw_value = float("nan")
        elif self.base == "mean_streak":
            self._raw_value = float(n / (sum(lengths) / len(lengths)))
        else:
            self._raw_value = float(sum(1 for L in lengths if L <= n) / len(lengths))
        self.debug_info = {'n': n, 'completed_streaks': len(lengths), 'lag': self.lag}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self._span() + self.lag


class VolatilityRatioWeightedScaledFallComponent(SubStrategyComponent):
    """
    The day's fall in usual base-window moves, weighted by recent over base volatility:

        r[j] = close[j] / close[j-1] - 1
        s_recent = std (ddof 1) of r[t-vol_period+1 .. t]        (bar t's return included)
        s_base   = std (ddof 1) of r[t-base_vol_period+1 .. t]   (bar t's return included)
        raw_value = max(0, -r[t]) / s_base * s_recent / s_base
        raw_value = 0.0 when s_base = 0 (every base return equal: never on real bars; the fall is then 0 too)

    Range: 0 and up, unbounded above, never negative, no direction. It is 0 on up and flat bars. It grows with
    the fall in usual base moves and with s_recent / s_base (1 at equal volatility).
    Warm-up: max(vol_period, base_vol_period) + 1 rows, bar t included.

    NaN: a NaN close in the last max(vol_period, base_vol_period) + 1 rows gives NaN, and so does a close not
    above 0 there (never on real bars).
    Building raises for vol_period < 2 or base_vol_period < 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(vol_period, base_vol_period) + 1 rows
    of data, the last row being bar t; every close is known at its bar's close.
    """

    def __init__(self, name="VolRatioScaledFall", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 10))
        self.base_vol_period = int(self.parameters.get("base_vol_period", 60))
        if self.vol_period < 2:
            raise ValueError(f"VolatilityRatioWeightedScaledFallComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.base_vol_period < 2:
            raise ValueError(
                f"VolatilityRatioWeightedScaledFallComponent: base_vol_period must be >= 2, got {self.base_vol_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = max(self.vol_period, self.base_vol_period)
        c = data["close"].astype(float).to_numpy()[-(n + 1):]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = c[1:] / c[:-1] - 1.0
        s_recent = float(np.std(r[-self.vol_period:], ddof=1))
        s_base = float(np.std(r[-self.base_vol_period:], ddof=1))
        fall = max(0.0, -float(r[-1]))
        if not s_base > 0:
            value = 0.0
        else:
            value = fall / s_base * s_recent / s_base
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"fall": fall, "s_recent": s_recent, "s_base": s_base}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.vol_period, self.base_vol_period) + 1


class RiseTimesRangeMultipleComponent(SubStrategyComponent):
    """
    A move over rise_period bars times bar t's range against its usual size, on every bar:

        R = close[t] / close[t - rise_period] - 1
        x = R (side "up") or -R (side "down")
        rise_base = "percent" (default):        F = max(0, x) x 100
        rise_base = "excess_usual_moves":       F = max(0, x / m - 1),
            m = mean over i = t-rise_window+1 .. t of abs(close[i] / close[i-rise_period] - 1)  (bar t included);
            F = 0 when m = 0
        base = "mean_range" (default): Q = (high[t] - low[t]) / mean(high[i] - low[i]),
            i = t-range_period+1 .. t (exclude_current 0) or t-range_period .. t-1 (exclude_current 1);
            Q = 0.0 when that mean is 0
        base = "return_std": Q = (high[t] - low[t]) / close[t] / s, s = std (ddof 1) of the range_period one-bar
            returns close[j] / close[j-1] - 1, j = t-exclude_current-range_period+1 .. t-exclude_current;
            Q = 0.0 when s = 0
        raw_value = F x Q

    The wished settings are rise_period 20, range_period 20, side "up", exclude_current 0, base "return_std",
    rise_base "excess_usual_moves" and rise_window 365. They give
    (high[t] - low[t]) / close[t] / s20 x max(0, (close[t] / close[t-20] - 1) / m365 - 1).
    rise_base "percent" (the default) is the original output, unchanged, with every other setting.
    Range: 0 and up, unbounded above, never negative; no direction. It is 0 when the move is not to the counted
    side ("percent") or not beyond one usual move ("excess_usual_moves"), and 0 for a zero-range bar t.
    Warm-up: max(rise_period + 1, range_period + exclude_current) with "mean_range", or
    max(rise_period + 1, range_period + 1 + exclude_current) with "return_std". With "excess_usual_moves" it is
    also at least rise_window + rise_period.
    NaN: a NaN in any value read gives NaN, whatever the sign of the move. A close not above 0 among the closes
    used as bases (or at bar t with "return_std") also gives NaN. A mean range, s or m of 0 gives 0.0.

    WHY THIS CANNOT LEAK: it reads only the close, high and low of rows up to and including bar t (the last row of
    data), at most the last get_required_periods() rows; every value is known at bar t's close.
    """

    def __init__(self, name="RiseTimesRangeMultiple", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters
        self.rise_period = int(p.get("rise_period", 5))
        self.range_period = int(p.get("range_period", 20))
        self.side = p.get("side", "up")
        ex = p.get("exclude_current", 0)
        self.base = p.get("base", "mean_range")
        self.rise_base = p.get("rise_base", "percent")
        self.rise_window = int(p.get("rise_window", 365))
        if self.rise_period < 1:
            raise ValueError(f"RiseTimesRangeMultipleComponent: rise_period must be >= 1, got {self.rise_period}")
        if self.range_period < 2:
            raise ValueError(f"RiseTimesRangeMultipleComponent: range_period must be >= 2, got {self.range_period}")
        if self.side not in ("up", "down"):
            raise ValueError(f"RiseTimesRangeMultipleComponent: side must be 'up' or 'down', got {self.side!r}")
        if isinstance(ex, bool) or ex not in (0, 1):
            raise ValueError(f"RiseTimesRangeMultipleComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        if self.base not in ("mean_range", "return_std"):
            raise ValueError(
                f"RiseTimesRangeMultipleComponent: base must be 'mean_range' or 'return_std', got {self.base!r}")
        if self.rise_base not in ("percent", "excess_usual_moves"):
            raise ValueError(
                "RiseTimesRangeMultipleComponent: rise_base must be 'percent' or 'excess_usual_moves', "
                f"got {self.rise_base!r}")
        if self.rise_window < 1:
            raise ValueError(f"RiseTimesRangeMultipleComponent: rise_window must be >= 1, got {self.rise_window}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float).to_numpy()
        high = data["high"].astype(float).to_numpy()
        low = data["low"].astype(float).to_numpy()
        t = len(close) - 1
        rp, n, ex = self.rise_period, self.range_period, self.exclude_current
        nan = float("nan")
        c_t, c_b, h_t, l_t = close[t], close[t - rp], high[t], low[t]
        self.confidence = 1.0
        if np.isnan([c_t, c_b, h_t, l_t]).any() or not c_b > 0:
            self._raw_value = nan
            return
        r = c_t / c_b - 1.0
        # range factor
        if self.base == "mean_range":
            hs = high[t - ex - n + 1: t - ex + 1]
            ls = low[t - ex - n + 1: t - ex + 1]
            if np.isnan(hs).any() or np.isnan(ls).any():
                self._raw_value = nan
                return
            b = float(np.mean(hs - ls))
            q = (h_t - l_t) / b if b != 0 else 0.0
        else:
            cs = close[t - ex - n: t - ex + 1]
            if np.isnan(cs).any() or not (cs > 0).all() or not c_t > 0:
                self._raw_value = nan
                return
            rets = cs[1:] / cs[:-1] - 1.0
            s = float(np.std(rets, ddof=1))
            q = (h_t - l_t) / c_t / s if s != 0 else 0.0
        # move factor
        x = r if self.side == "up" else -r
        if self.rise_base == "percent":
            f = max(0.0, x) * 100.0
            m = None
        else:
            cw = close[t - self.rise_window - rp + 1: t + 1]
            if np.isnan(cw).any() or not (cw > 0).all():
                self._raw_value = nan
                return
            m = float(np.mean(np.abs(cw[rp:] / cw[:-rp] - 1.0)))
            f = max(0.0, x / m - 1.0) if m != 0 else 0.0
        self._raw_value = float(f * q)
        self.debug_info = {"move": r, "move_factor": f, "range_factor": q, "usual_move": m,
                           "rise_base": self.rise_base, "base": self.base}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        if self.base == "mean_range":
            req = max(self.rise_period + 1, self.range_period + self.exclude_current)
        else:
            req = max(self.rise_period + 1, self.range_period + 1 + self.exclude_current)
        if self.rise_base == "excess_usual_moves":
            req = max(req, self.rise_window + self.rise_period)
        return req


class RangeInReturnStdComponent(SubStrategyComponent):
    """
    The high-low stretch of the last `period` bars, in usual one-bar return swings, on every bar:

        H = max(high[t - period + 1 .. t]),  L = min(low[t - period + 1 .. t])   (bar t included)
        s = std (ddof 1) of r[j] = close[j] / close[j-1] - 1, j = t - vol_period + 1 .. t  (bar t's return included)
        raw_value = (H - L) / close[t] / s,  0.0 when s = 0

    period = 1 (default): (high[t] - low[t]) / close[t] / s, the original output, unchanged.
    period = 3, vol_period = 20: (max(high[t-2..t]) - min(low[t-2..t])) / close[t] / s20.
    Range: 0 and up, unbounded above, never negative on real bars (high >= low); no direction. It is 0 for a
    zero-range stretch and grows as the stretch widens against the usual one-bar swing. Graded.
    Warm-up: max(period, vol_period + 1) rows, bar t included (31 at the defaults).

    NaN: a NaN high or low in the last `period` rows, or a NaN close in the last vol_period + 1 rows, gives NaN.
    A close not above 0 among those closes gives NaN (never on real bars). s = 0 (a flat return window, never on
    real bars) gives 0.0. A missing column raises.
    Building the component raises for a vol_period below 2 or a period below 1.

    WHY THIS CANNOT LEAK: it reads only the high and low of the last `period` rows and the closes of the last
    vol_period + 1 rows of `data`, all ending at bar t (the last row); every value is known at bar t's close.
    """

    def __init__(self, name="RangeInReturnStd", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        vp = self.parameters.get("vol_period", 30)
        if isinstance(vp, bool) or int(vp) != vp:
            raise ValueError(f"RangeInReturnStdComponent: vol_period must be an integer >= 2, got {vp!r}")
        self.vol_period = int(vp)
        if self.vol_period < 2:
            raise ValueError(f"RangeInReturnStdComponent: vol_period must be >= 2, got {self.vol_period}")
        p = self.parameters.get("period", 1)
        if isinstance(p, bool) or int(p) != p:
            raise ValueError(f"RangeInReturnStdComponent: period must be an integer >= 1, got {p!r}")
        self.period = int(p)
        if self.period < 1:
            raise ValueError(f"RangeInReturnStdComponent: period must be >= 1, got {self.period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.vol_period
        closes = data["close"].astype(float).iloc[-(n + 1):].to_numpy()
        highs = data["high"].astype(float).iloc[-self.period:].to_numpy()
        lows = data["low"].astype(float).iloc[-self.period:].to_numpy()
        if np.isnan(closes).any() or np.isnan(highs).any() or np.isnan(lows).any():
            self._raw_value = float("nan")
        elif not (closes > 0).all():
            self._raw_value = float("nan")
        else:
            rets = closes[1:] / closes[:-1] - 1.0
            s = float(np.std(rets, ddof=1))
            stretch = float(highs.max() - lows.min())
            if not s > 0:
                self._raw_value = 0.0
            else:
                self._raw_value = float(stretch / closes[-1] / s)
            self.debug_info = {"stretch": stretch, "return_std": s, "period": self.period}
        self.confidence = 1.0

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.period, self.vol_period + 1)


class FallTimesRangeExcessComponent(SubStrategyComponent):
    """
    The day's closing loss times the range the bar travelled beyond that loss, both in percent of the prior close:

        L = max(0, close[t-1] - close[t])
        F = L / close[t-1] x 100
        E = max(0, (high[t] - low[t]) - L) / close[t-1] x 100
        raw_value = F x E

    Range and sign: 0 and up, unbounded above, never negative; no direction. It is 0 on up bars and flat bars,
    and 0 when the bar's range does not exceed the closing loss (a gap down). It grows with the fall and with the
    excess range. Continuous in the prices.
    Warm-up: 2 rows (bars t-1 and t).
    NaN: a NaN close[t], close[t-1], high[t] or low[t] gives NaN, whatever the sign of the move. A close[t-1] not
    above 0 gives NaN (never on real bars).

    WHY THIS CANNOT LEAK: it reads only close of the last two rows (bars t-1 and t) and high and low of the last
    row (bar t) of data; all are known at bar t's close.
    """

    def __init__(self, name="FallTimesRangeExcess", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c_prev = float(data["close"].iloc[-2])
        c_now = float(data["close"].iloc[-1])
        h = float(data["high"].iloc[-1])
        lo = float(data["low"].iloc[-1])
        if np.isnan(c_prev) or np.isnan(c_now) or np.isnan(h) or np.isnan(lo) or not c_prev > 0:
            self._raw_value = float("nan")
        else:
            loss = max(0.0, c_prev - c_now)
            fall_pct = loss / c_prev * 100.0
            excess_pct = max(0.0, (h - lo) - loss) / c_prev * 100.0
            self._raw_value = float(fall_pct * excess_pct)
            self.debug_info = {"fall_pct": fall_pct, "excess_range_pct": excess_pct}
        self.confidence = 1.0

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return 2


class PriorBreakoutCloseCountComponent(SubStrategyComponent):
    """
    How many earlier closes broke above their prior closing high, on every bar:

        B(i) = 1 if close[i] > max(close[i-period] .. close[i-1]) else 0   (strictly higher; a tie is not a break)
        raw_value = sum of B(i) over i = t-window .. t-1                    (bar t excluded)

    Range: 0 to window, integers, never negative, no direction. It grows by one for each earlier breakout
    close in the window, so fewer earlier breaks give a smaller value.
    Warm-up: window + period + 1 rows, bar t included (the earliest close read is close[t-window-period]).

    NaN: a NaN close in bars t-window-period .. t-1 gives NaN. close[t] is not read.
    Building the component raises for a window below 1 or a period below 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of rows t-window-period .. t-1, all at or before
    bar t (the last row of data). Each breakout test at bar i uses closes up to bar i only.
    """

    def __init__(self, name="PriorBreakoutCloseCount", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 20))
        if self.window < 1:
            raise ValueError(f"PriorBreakoutCloseCountComponent: window must be >= 1, got {self.window}")
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"PriorBreakoutCloseCountComponent: period must be >= 1, got {self.period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].astype(float).to_numpy()
        t = len(c) - 1
        w, p = self.window, self.period
        seg = c[t - w - p:t]
        if np.isnan(seg).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        count = 0
        for i in range(t - w, t):
            if c[i] > np.max(c[i - p:i]):
                count += 1
        self._raw_value = float(count)
        self.confidence = 1.0
        self.debug_info = {'breakout_count': count, 'window': w, 'period': p}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.window + self.period + 1


class ReclaimedPriorLowPierceDepthComponent(SubStrategyComponent):
    """
    Depth of a reclaimed pierce of the prior low, on every bar:

        L = min(low[t-period] .. low[t-1])                    (bar t excluded)
        D = max(0, L - low[t]) when close[t] >= L, else 0
        base = "percent" (default):    raw_value = D / L x 100
        base = "mean_bar_range":       raw_value = D / B,
                                       B = mean(high[i] - low[i]), i = t-period .. t-1 (bar t excluded);
                                       0.0 when B = 0

    With period 20 and base "mean_bar_range": max(0, L - low[t]) / mean(high[i] - low[i], i = t-20 .. t-1)
    when close[t] >= L, L = min(low[t-20 .. t-1]); otherwise 0.
    Range: "percent" 0 to below 100; "mean_bar_range" 0 and up, unbounded above. Never negative, no direction.
    It is 0 when low[t] does not go under L or when the close stays under L, and it grows linearly with the
    depth of the pierce. base "percent" is the original output, unchanged.
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN in any value read (low over bars t-period .. t, close[t], and with "mean_bar_range" high over
    bars t-period .. t-1) gives NaN, whatever the gate. An L not above 0 gives NaN (never on real bars).
    B = 0 gives 0.0 (never on real bars).

    WHY THIS CANNOT LEAK: it reads only the last period + 1 rows of data (bars t-period .. t, bar t being the
    last row): low of those rows, close of bar t, and high of bars t-period .. t-1; each is known at its bar's
    close.
    """

    def __init__(self, name="ReclaimedPriorLowPierceDepth", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 30))
        if self.period < 1:
            raise ValueError(f"ReclaimedPriorLowPierceDepthComponent: period must be >= 1, got {self.period}")
        self.base = self.parameters.get("base", "percent")
        if self.base not in ("percent", "mean_bar_range"):
            raise ValueError(
                f"ReclaimedPriorLowPierceDepthComponent: base must be 'percent' or 'mean_bar_range', got {self.base!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        p = self.period
        n = len(data)
        low = data["low"].astype(float).to_numpy()
        close = data["close"].astype(float).to_numpy()
        prior_low = low[n - 1 - p:n - 1]
        low_t = float(low[-1])
        close_t = float(close[-1])
        if np.isnan(prior_low).any() or np.isnan(low_t) or np.isnan(close_t):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        L = float(prior_low.min())
        if not L > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        B = None
        if self.base == "mean_bar_range":
            prior_high = data["high"].astype(float).to_numpy()[n - 1 - p:n - 1]
            if np.isnan(prior_high).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            B = float(np.mean(prior_high - prior_low))
        depth = max(0.0, L - low_t) if close_t >= L else 0.0
        if self.base == "percent":
            value = depth / L * 100.0
        else:
            value = depth / B if B > 0 else 0.0
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"prior_low": L, "depth": depth, "base": self.base, "mean_bar_range": B}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class PriorLowReclaimInRangeComponent(SubStrategyComponent):
    """
    Pierce-and-reclaim of the prior low, read inside bar t's range:

        L = min(low[t - period] .. low[t - 1])           (bar t excluded)
        condition: low[t] < L < close[t]                 (bar t pierced L and closed back above it)
        x = (close[t] - L) / (high[t] - low[t])
        form = "reclaim" (default): raw_value = x       when the condition holds, else 0.0
        form = "nearness":          raw_value = 1 - x   when the condition holds, else 0.0

    form "reclaim" is the original output, unchanged. On real bars, while the condition holds, x lies in
    (0, (high[t] - L) / (high[t] - low[t])], which is below 1. So "reclaim" is 0 to below 1, and "nearness"
    is 0, or above 0 and below 1. Both are never negative and have no direction. "nearness" grows as the
    close sits nearer the pierced low against the day's range.
    A zero range cannot meet the condition on real bars (close <= high = low < L) and reads 0.0.
    Warm-up: period + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads the `low` column of the last period + 1 rows (bars t-period .. t) and the
    `high` and `close` of the last row (bar t) only. All of them are known at bar t's close.

    NaN: a NaN low in bars t-period .. t, or a NaN high[t] or close[t], gives NaN.
    Building the component raises for a period below 1, or a form other than "reclaim" or "nearness".
    """

    def __init__(self, name="PriorLowReclaimInRange", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 30))
        if self.period < 1:
            raise ValueError(f"PriorLowReclaimInRangeComponent: period must be >= 1, got {self.period}")
        self.form = self.parameters.get("form", "reclaim")
        if self.form not in ("reclaim", "nearness"):
            raise ValueError(
                f"PriorLowReclaimInRangeComponent: form must be 'reclaim' or 'nearness', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.period
        lows = data['low'].astype(float).iloc[-(n + 1):]
        prior = lows.iloc[:-1]
        low_t = float(lows.iloc[-1])
        high_t = float(data['high'].astype(float).iloc[-1])
        close_t = float(data['close'].astype(float).iloc[-1])
        if prior.isna().any() or np.isnan(low_t) or np.isnan(high_t) or np.isnan(close_t):
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {'prior_low': float("nan")}
            return
        L = float(prior.min())
        rng = high_t - low_t
        value = 0.0
        if low_t < L < close_t and rng > 0:
            share = (close_t - L) / rng
            value = share if self.form == "reclaim" else 1.0 - share
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'prior_low': L, 'range': rng, 'form': self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class PriorDownRunOnUpCloseComponent(SubStrategyComponent):
    """
    Length of the run that bar t's close breaks, on every bar:

        side = "down" (default): when close[t] > close[t-1],
            n = number of consecutive bars i ending at t-1 (i = t-1, t-2, ...) with close[i] < close[i-1]
        side = "up": when close[t] < close[t-1],
            n = number of consecutive bars i ending at t-1 with close[i] > close[i-1]
        m = min(n, max_bars); 0 when bar t does not close to the breaking side
        form = "count" (default): raw_value = m
        form = "beyond_first":    raw_value = max(0, m - 1)

    Range: integers 0 .. max_bars ("count") or 0 .. max_bars - 1 ("beyond_first"), never negative, no direction.
    It grows by one with each further bar in the broken run. A flat bar ends either run and is not a break.
    side "down" (default) with either form is the original output, unchanged.
    Warm-up: max_bars + 2 rows, bar t included.

    NaN: a NaN close anywhere in the last max_bars + 2 rows gives NaN.
    Building the component raises for max_bars < 1, a form other than "count" or "beyond_first",
    or a side other than "down" or "up".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max_bars + 2 rows of data, ending at
    bar t (the last row); a close is known at that bar's close.
    """

    def __init__(self, name="PriorRunOnBreakClose", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.max_bars = int(self.parameters.get("max_bars", 30))
        if self.max_bars < 1:
            raise ValueError(f"PriorDownRunOnUpCloseComponent: max_bars must be >= 1, got {self.max_bars}")
        self.form = self.parameters.get("form", "count")
        if self.form not in ("count", "beyond_first"):
            raise ValueError(
                f"PriorDownRunOnUpCloseComponent: form must be 'count' or 'beyond_first', got {self.form!r}")
        self.side = self.parameters.get("side", "down")
        if self.side not in ("down", "up"):
            raise ValueError(f"PriorDownRunOnUpCloseComponent: side must be 'down' or 'up', got {self.side!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].astype(float).iloc[-(self.max_bars + 2):].to_numpy()
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {'nan': True}
            return
        t = len(c) - 1
        if self.side == "down":
            breaks = c[t] > c[t - 1]
        else:
            breaks = c[t] < c[t - 1]
        n = 0
        if breaks:
            i = t - 1
            while i >= 1 and n < self.max_bars:
                moved = (c[i] < c[i - 1]) if self.side == "down" else (c[i] > c[i - 1])
                if not moved:
                    break
                n += 1
                i -= 1
        m = n
        if self.form == "beyond_first":
            m = max(0, m - 1)
        self._raw_value = float(m)
        self.confidence = 1.0
        self.debug_info = {'run_length': n, 'side': self.side, 'form': self.form}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.max_bars + 2


class VolumeDryUpTimesFallModerationComponent(SubStrategyComponent):
    """
    Volume dry-up weighted by how mild the recent fall is, on every bar:

        A = mean(volume[t - volume_period + 1 .. t])                     (bar t included)
        B = mean(volume[t - 2*volume_period + 1 .. t - volume_period])   (the adjacent base before it)
        dry = max(0, -ln(A / B))
        D = max(0, (close[t - fall_period] - close[t]) / close[t - fall_period] x 100)
        raw_value = dry x 1 / (1 + D)

    Range: 0 and up, unbounded above, never negative; no direction. The value is 0 when A >= B, and it grows as
    recent volume shrinks against the base. The weight is in (0, 1]: it is 1 when close[t] >= close[t - fall_period],
    and it fades toward 0 as the fall deepens. The value is continuous in the volumes and closes.
    Warm-up: max(2 x volume_period, fall_period + 1) rows, bar t included (60 at the defaults).
    NaN: a NaN volume in the last 2 x volume_period rows, or a NaN close[t] or close[t - fall_period], gives NaN.
    A mean volume not above 0, or a close[t - fall_period] not above 0, gives NaN (never on real bars).
    Building the component raises for volume_period < 1 or fall_period < 1.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of the last 2 x volume_period rows and the `close`
    column at bar t and bar t - fall_period, all at or before the last row of data (bar t).
    """

    def __init__(self, name="VolumeDryUpFallModeration", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.volume_period = int(self.parameters.get("volume_period", 30))
        if self.volume_period < 1:
            raise ValueError(
                f"VolumeDryUpTimesFallModerationComponent: volume_period must be >= 1, got {self.volume_period}")
        self.fall_period = int(self.parameters.get("fall_period", 20))
        if self.fall_period < 1:
            raise ValueError(
                f"VolumeDryUpTimesFallModerationComponent: fall_period must be >= 1, got {self.fall_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vp = self.volume_period
        vol = data["volume"].astype(float).to_numpy()
        close = data["close"].astype(float).to_numpy()
        n = len(vol)
        recent = vol[n - vp:]
        base = vol[n - 2 * vp:n - vp]
        c_now = close[-1]
        c_then = close[-1 - self.fall_period]
        if (np.isnan(recent).any() or np.isnan(base).any()
                or np.isnan(c_now) or np.isnan(c_then)):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        a = float(recent.mean())
        b = float(base.mean())
        if not a > 0 or not b > 0 or not c_then > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        dry = max(0.0, -float(np.log(a / b)))
        d = max(0.0, (c_then - c_now) / c_then * 100.0)
        self._raw_value = float(dry / (1.0 + d))
        self.confidence = 1.0
        self.debug_info = {"recent_volume": a, "base_volume": b, "dry_up": dry, "fall_pct": d}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(2 * self.volume_period, self.fall_period + 1)


class VolumeChangeTimesFallDepthComponent(SubStrategyComponent):
    """
    Volume change times fall depth, on every bar:

        A = mean(volume[t - volume_period + 1 .. t])                       (bar t included)
        B = mean(volume[t - 2*volume_period + 1 .. t - volume_period])     (the volume_period bars before them)
        F = max(0, -(close[t] / close[t - fall_period] - 1) x 100)
        raw_value = ln(A / B) x F

    Range & sign: unbounded and signed like the volume change. It is positive when recent volume is above the
    prior base and negative when below. It is 0 when the fall_period-bar return is 0 or positive, or when
    A equals B. F is 0 to below 100. Graded: continuous in the volumes and the closes.
    Warm-up: max(2 * volume_period, fall_period + 1) rows, bar t included (60 at the defaults).
    NaN: a NaN volume in the last 2*volume_period rows, or a NaN close[t] or close[t-fall_period], gives NaN
    whatever the sign of the return. A mean volume not above 0, or a close[t-fall_period] not above 0, also
    gives NaN (never on real bars).
    Building raises for volume_period < 1 or fall_period < 1.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of the last 2*volume_period rows and the `close`
    of the last row (bar t) and of the row fall_period rows before it, all at or before bar t.
    """

    def __init__(self, name="VolumeChangeTimesFallDepth", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.volume_period = int(self.parameters.get("volume_period", 30))
        if self.volume_period < 1:
            raise ValueError(
                f"VolumeChangeTimesFallDepthComponent: volume_period must be >= 1, got {self.volume_period}")
        self.fall_period = int(self.parameters.get("fall_period", 20))
        if self.fall_period < 1:
            raise ValueError(
                f"VolumeChangeTimesFallDepthComponent: fall_period must be >= 1, got {self.fall_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        vp = self.volume_period
        vol = data["volume"].astype(float).to_numpy()
        close = data["close"].astype(float).to_numpy()
        recent = vol[n - vp:n]
        base = vol[n - 2 * vp:n - vp]
        c_now = close[n - 1]
        c_base = close[n - 1 - self.fall_period]
        if np.isnan(recent).any() or np.isnan(base).any() or np.isnan(c_now) or np.isnan(c_base):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        a = float(recent.mean())
        b = float(base.mean())
        if not a > 0 or not b > 0 or not c_base > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        change = float(np.log(a / b))
        fall = max(0.0, -(c_now / c_base - 1.0) * 100.0)
        self._raw_value = float(change * fall)
        self.confidence = 1.0
        self.debug_info = {"recent_volume": a, "base_volume": b, "log_volume_change": change, "fall_pct": fall}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(2 * self.volume_period, self.fall_period + 1)


class CappedScaledRiseTimesDepthBelowHighComponent(SubStrategyComponent):
    """
    Bar t's rise in usual one-bar moves, capped, times the close's percent depth below its closing high:

        r(j) = close[j] / close[j-1] - 1
        s    = std (ddof 1) of r(j), j = t-vol_period+1 .. t (bar t's return included)
        x    = min(max(0, r(t) / s), cap)        (x = 0 when s = 0)
        H    = max(close[t-period+1 .. t])       (bar t included)
        D    = max(0, (H - close[t]) / H x 100)
        raw_value = x * D

    Range and sign: 0 to below cap x 100, never negative, no direction. It is 0 on down and flat bars and 0 at the
    closing high. It grows with the rise up to cap usual moves and linearly with the depth below the high.
    Warm-up: max(vol_period + 1, period) rows, bar t included (31 at the defaults).
    NaN: a NaN close in the last max(vol_period + 1, period) rows gives NaN; a close not above 0 there gives NaN
    (never on real bars). s = 0 gives 0. Building the component raises for vol_period < 2, period < 2, or a cap
    that is not above 0.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(vol_period + 1, period) rows of data,
    the last of which is bar t; a close is known at its bar's close.
    """

    def __init__(self, name="CappedScaledRiseDepthBelowHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 30))
        if self.vol_period < 2:
            raise ValueError(f"CappedScaledRiseTimesDepthBelowHighComponent: vol_period must be >= 2, got {self.vol_period}")
        self.period = int(self.parameters.get("period", 20))
        if self.period < 2:
            raise ValueError(f"CappedScaledRiseTimesDepthBelowHighComponent: period must be >= 2, got {self.period}")
        try:
            self.cap = float(self.parameters.get("cap", 1.0))
        except (TypeError, ValueError):
            raise ValueError("CappedScaledRiseTimesDepthBelowHighComponent: cap must be a number above 0")
        if not self.cap > 0:
            raise ValueError(f"CappedScaledRiseTimesDepthBelowHighComponent: cap must be above 0, got {self.cap}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or (c <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        vp = self.vol_period
        rets = c[-vp:] / c[-vp - 1:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        r = float(rets[-1])
        if s > 0:
            x = min(max(0.0, r / s), self.cap)
        else:
            x = 0.0
        h = float(np.max(c[-self.period:]))
        d = max(0.0, (h - float(c[-1])) / h * 100.0)
        self._raw_value = float(x * d)
        self.confidence = 1.0
        self.debug_info = {"scaled_rise_capped": x, "std": s, "high": h, "depth_pct": d}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.vol_period + 1, self.period)


class ClosingRangeInUsualMovesComponent(SubStrategyComponent):
    """
    The closing range of the bars before bar t, counted in usual one-bar moves:

        H = max(close[t-period .. t-1]), L = min(close[t-period .. t-1])    (bar t excluded)
        m = mean(abs(close[j] / close[j-1] - 1)), j = t-window+1 .. t      (bar t's return included)
        W = (H - L) / close[t-1] / m       (W = 0 when m = 0)
        form = "width" (default):  raw_value = W
        form = "compression":      raw_value = 1 / (1 + W)

    Range and sign: "width" is 0 and up, unbounded above, never negative, with no direction. It grows as the
    closing range widens in usual moves. "compression" is above 0 and up to 1, never negative. It is 1 for a
    zero range and grows as the range narrows.
    Warm-up: max(period, window) + 1 rows, bar t included.
    NaN: a NaN close among the rows read gives NaN, and so does a close not above 0 there (never on real bars).
    m = 0 gives W = 0 (never on real bars).
    Building the component raises for a period below 2, a window below 1, or a form other than "width" or
    "compression".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, window) + 1 rows of data,
    the last row being bar t; no later row exists in data, and the range itself stops at bar t-1.
    """

    def __init__(self, name="ClosingRangeInUsualMoves", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 60))
        if self.period < 2:
            raise ValueError(f"ClosingRangeInUsualMovesComponent: period must be >= 2, got {self.period}")
        self.window = int(self.parameters.get("window", 60))
        if self.window < 1:
            raise ValueError(f"ClosingRangeInUsualMovesComponent: window must be >= 1, got {self.window}")
        self.form = self.parameters.get("form", "width")
        if self.form not in ("width", "compression"):
            raise ValueError(
                f"ClosingRangeInUsualMovesComponent: form must be 'width' or 'compression', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        req = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-req:]
        t = len(c) - 1
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rng = c[t - self.period:t]
        hi = float(np.max(rng))
        lo = float(np.min(rng))
        seg = c[t - self.window:t + 1]
        m = float(np.mean(np.abs(seg[1:] / seg[:-1] - 1.0)))
        if m == 0.0:
            w = 0.0
        else:
            w = (hi - lo) / c[t - 1] / m
        if self.form == "compression":
            self._raw_value = float(1.0 / (1.0 + w))
        else:
            self._raw_value = float(w)
        self.confidence = 1.0
        self.debug_info = {"range_high": hi, "range_low": lo, "usual_move": m, "width": w}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.window) + 1


class BreakoutRunUpDiscountComponent(SubStrategyComponent):
    """
    Run-up discount on a closing breakout above the prior closes:

        G = 1 when close[t] > max(close[t-period] .. close[t-1]), else 0   (strictly higher; bar t excluded)
        R = close[t-rise_lag] / close[t-rise_lag-rise_period] - 1         (the run-up before the break)
        m = mean over i = t-window+1 .. t of abs(close[i] / close[i-rise_period] - 1)
        raw_value = G x max(0, 1 - R / m)      (0.0 when m = 0)

    Defaults: period 60, rise_period 20, rise_lag 1, window 120.
    Range: 0 and up, at most 1 + 1/m (R >= -1), never negative, no direction. It is 0 without a break, and 0
    when the run-up is one usual rise_period-bar move or more. On a break it is 1 at a flat run-up and above 1
    after a prior fall. Graded and continuous in the closes while bar t breaks out.
    Warm-up: max(period + 1, window + rise_period, rise_lag + rise_period + 1) rows (140), bar t included.
    NaN: a NaN close among those rows gives NaN, whatever the gate. A close not above 0 there gives NaN.
    m = 0 gives 0.0.
    Building raises for period < 1, rise_period < 1, rise_lag < 0 or window < 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last get_required_periods() rows of data,
    the last of which is bar t; every close used is at or before bar t.
    """

    def __init__(self, name="BreakoutRunUpDiscount", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 60))
        self.rise_period = int(self.parameters.get("rise_period", 20))
        self.rise_lag = int(self.parameters.get("rise_lag", 1))
        self.window = int(self.parameters.get("window", 120))
        if self.period < 1:
            raise ValueError(f"BreakoutRunUpDiscountComponent: period must be >= 1, got {self.period}")
        if self.rise_period < 1:
            raise ValueError(f"BreakoutRunUpDiscountComponent: rise_period must be >= 1, got {self.rise_period}")
        if self.rise_lag < 0:
            raise ValueError(f"BreakoutRunUpDiscountComponent: rise_lag must be >= 0, got {self.rise_lag}")
        if self.window < 1:
            raise ValueError(f"BreakoutRunUpDiscountComponent: window must be >= 1, got {self.window}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = len(c) - 1
        rp = self.rise_period
        prior_high = float(np.max(c[t - self.period:t]))
        brk = bool(c[t] > prior_high)
        cur = c[t - self.window + 1:t + 1]
        base = c[t - self.window + 1 - rp:t + 1 - rp]
        m = float(np.mean(np.abs(cur / base - 1.0)))
        r = float(c[t - self.rise_lag] / c[t - self.rise_lag - rp] - 1.0)
        if not brk or m == 0.0:
            value = 0.0
        else:
            value = max(0.0, 1.0 - r / m)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"prior_high": prior_high, "breakout": brk, "run_up": r, "mean_abs_return": m}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period + 1, self.window + self.rise_period, self.rise_lag + self.rise_period + 1)


class BreakoutMarginProximityComponent(SubStrategyComponent):
    """
    Nearness of a breaking close to the prior closing high, on every bar:

        H = max(close[t-period] .. close[t-1])          (bar t excluded)
        G = 1 if close[t] > H else 0
        raw_value = G x 1 / (1 + (close[t] - H) / H x 100)

    Range: 0 to 1, never negative, no direction. It is 0 when close[t] <= H (no break; a tie is not a
    break). On a break it is in (0, 1): near 1 for a tiny margin above H, shrinking smoothly as the
    margin (in percent of H) grows.
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN close in the last period + 1 rows gives NaN; an H not above 0 gives NaN (never on real bars).
    Building raises for a period below 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data, bars
    t-period .. t, bar t being the last row; each close is known at its bar's close.
    """

    def __init__(self, name="BreakoutMarginProximity", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 60))
        if self.period < 1:
            raise ValueError(f"BreakoutMarginProximityComponent: period must be >= 1, got {self.period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        p = self.period
        closes = data['close'].astype(float).to_numpy()[-(p + 1):]
        if np.isnan(closes).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        c = float(closes[-1])
        h = float(np.max(closes[:-1]))
        if not h > 0:
            value = float("nan")
        elif c > h:
            value = 1.0 / (1.0 + (c - h) / h * 100.0)
        else:
            value = 0.0
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'prior_high': h, 'close': c}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1


class ChoppinessWeightedScaledReversalComponent(SubStrategyComponent):
    """
    A reversal of the period-bar move in usual swings, weighted by the choppiness of the er_period window:

        R  = close[t] / close[t - period] - 1
        s  = std (ddof 1) of r[j] = close[j] / close[j-1] - 1, j = t - vol_period + 1 .. t (bar t's return included)
        ER = abs(close[t] - close[t - er_period]) / sum_{j = t-er_period+1 .. t} abs(close[j] - close[j-1])
             (ER = 0 when that sum is 0)
        raw_value = -R / (s * sqrt(period)) * (1 - ER)      (the first factor is 0 when s = 0)

    Range and sign: unbounded and signed against the move. It is positive after a fall and negative after a
    rise. It is 0 for a flat move or a straight-line trend (ER = 1). The weight 1 - ER lies in [0, 1].
    Warm-up: max(period, vol_period, er_period) + 1 rows, bar t included.
    NaN: a NaN close in those rows gives NaN, and so does a close not above 0 there (never on real bars).
    s = 0 (flat return window, never on real bars) gives 0.
    Building raises for period < 1, vol_period < 2, er_period < 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, vol_period, er_period) + 1
    rows of data, the last of which is bar t; a close is known at its bar's close.
    """

    def __init__(self, name="ChopWeightedScaledReversal", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 7))
        self.vol_period = int(self.parameters.get("vol_period", 30))
        self.er_period = int(self.parameters.get("er_period", 30))
        if self.period < 1:
            raise ValueError(f"ChoppinessWeightedScaledReversalComponent: period must be >= 1, got {self.period}")
        if self.vol_period < 2:
            raise ValueError(
                f"ChoppinessWeightedScaledReversalComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.er_period < 1:
            raise ValueError(
                f"ChoppinessWeightedScaledReversalComponent: er_period must be >= 1, got {self.er_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = n - 1
        p, vp, ep = self.period, self.vol_period, self.er_period
        rets = c[t - vp + 1:t + 1] / c[t - vp:t] - 1.0
        s = float(np.std(rets, ddof=1))
        move = float(c[t] / c[t - p] - 1.0)
        total = float(np.abs(np.diff(c[t - ep:t + 1])).sum())
        er = float(abs(c[t] - c[t - ep]) / total) if total > 0 else 0.0
        scaled = 0.0 if s == 0 else -move / (s * float(np.sqrt(p)))
        self._raw_value = float(scaled * (1.0 - er))
        self.confidence = 1.0
        self.debug_info = {"move": move, "std": s, "er": er, "scaled_reversal": scaled}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.vol_period, self.er_period) + 1


class PriorDownRunLossOnUpCloseComponent(SubStrategyComponent):
    """
    The move of the run that bar t breaks, on the breaking bar only:

        side = "down" (default): when close[t] > close[t-1],
            n = number of consecutive bars i ending at t-1 (i = t-1, t-2, ...) with close[i] < close[i-1],
                capped at max_bars
            M = (close[t-1-n] - close[t-1]) / close[t-1-n]          (the down run's loss)
        side = "up": when close[t] < close[t-1],
            n = number of consecutive bars i ending at t-1 with close[i] > close[i-1], capped at max_bars
            M = (close[t-1] - close[t-1-n]) / close[t-1-n]          (the up run's gain)
        base = "percent" (default): raw_value = M x 100
        base = "usual_moves":       raw_value = M / m, m = mean(abs(close[j] / close[j-1] - 1)),
                                    j = t-exclude_current-window+1 .. t-exclude_current
        base = "std":               raw_value = M / s, s = std (ddof 1) of close[j] / close[j-1] - 1, same j
        raw_value = 0 when bar t does not close to the breaking side, when n = 0, or when m = 0 / s = 0.

    exclude_current 0 includes bar t's return in the base; 1 uses the window returns ending at t-1.
    side "down" is the original output, unchanged, for every base and exclude_current.
    Range: "down" with "percent" is 0 to below 100; "up" with "percent" is 0 and up; "usual_moves" and
    "std" are 0 and up, unbounded. Never negative, no direction. A flat bar ends either run and is not a break.
    Warm-up: max_bars + 2 rows with "percent"; max(max_bars + 2, window + 1 + exclude_current) otherwise.
    NaN: a NaN close in the last (warm-up) rows gives NaN, and so does a close not above 0 there.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last get_required_periods() rows of data,
    the last of them being bar t; every close read is at or before bar t.
    """

    def __init__(self, name="PriorDownRunLossOnUpClose", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.max_bars = int(self.parameters.get("max_bars", 30))
        if self.max_bars < 1:
            raise ValueError(f"PriorDownRunLossOnUpCloseComponent: max_bars must be >= 1, got {self.max_bars}")
        self.base = self.parameters.get("base", "percent")
        if self.base not in ("percent", "usual_moves", "std"):
            raise ValueError(
                f"PriorDownRunLossOnUpCloseComponent: base must be 'percent', 'usual_moves' or 'std', got {self.base!r}")
        self.window = int(self.parameters.get("window", 30))
        if self.window < 1:
            raise ValueError(f"PriorDownRunLossOnUpCloseComponent: window must be >= 1, got {self.window}")
        if self.base == "std" and self.window < 2:
            raise ValueError("PriorDownRunLossOnUpCloseComponent: window must be >= 2 with base 'std'")
        ex = self.parameters.get("exclude_current", 0)
        if ex not in (0, 1):
            raise ValueError(f"PriorDownRunLossOnUpCloseComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self.side = self.parameters.get("side", "down")
        if self.side not in ("down", "up"):
            raise ValueError(f"PriorDownRunLossOnUpCloseComponent: side must be 'down' or 'up', got {self.side!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data["close"].astype(float).to_numpy()
        need = self.get_required_periods()
        tail = c[-need:]
        self.confidence = 1.0
        if np.isnan(tail).any() or (tail <= 0).any():
            self._raw_value = float("nan")
            return
        t = len(c) - 1
        up = self.side == "up"
        breaks = (c[t] < c[t - 1]) if up else (c[t] > c[t - 1])
        if not breaks:
            return
        n = 0
        while n < self.max_bars:
            i = t - 1 - n
            moved = (c[i] > c[i - 1]) if up else (c[i] < c[i - 1])
            if not moved:
                break
            n += 1
        if n == 0:
            return
        start = c[t - 1 - n]
        if up:
            move = (c[t - 1] - start) / start
        else:
            move = (start - c[t - 1]) / start
        if self.base == "percent":
            value = move * 100.0
        else:
            end = t - self.exclude_current
            rets = np.array([c[j] / c[j - 1] - 1.0 for j in range(end - self.window + 1, end + 1)])
            if self.base == "usual_moves":
                d = float(np.mean(np.abs(rets)))
            else:
                d = float(np.std(rets, ddof=1))
            value = move / d if d > 0 else 0.0
        self._raw_value = float(value)
        self.debug_info = {"run_bars": n, "run_move": float(move), "side": self.side, "base": self.base}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "percent":
            return self.max_bars + 2
        return max(self.max_bars + 2, self.window + 1 + self.exclude_current)


class ScaledFallTimesBrokenDownRunComponent(SubStrategyComponent):
    """
    The slide in usual moves times the length of the down run that bar t's up close breaks:

        gate: close[t] > close[t-1], else the output is 0
        n = number of consecutive bars i ending at t-1 (i = t-1, t-2, ...) with close[i] < close[i-1],
            capped at max_bars; the output is 0 when n = 0
        run = close[t-n .. t-1];  d = (close[t-1] - min(run)) / (max(run) - min(run)), 0 when max = min
        s = std (ddof 1) of the vol_period one-bar returns close[j]/close[j-1] - 1, j = t-vol_period+1 .. t
        F = max(0, -(close[t]/close[t-period] - 1) / (s * sqrt(period))),  F = 0 when s = 0
        raw_value = F * (n - 1 + d)

    Range: 0 and up, unbounded above, never negative, no direction. It is 0 on down and flat bars, on an up
    bar that follows an up or flat bar, after a single down bar, and when close[t] >= close[t-period].
    The run of lower closes is strictly falling, so min(run) = close[t-1] and d is 0 on every bar.
    Warm-up: max(max_bars + 2, period + 1, vol_period + 1) rows, bar t included (32 at the defaults).
    NaN: a NaN close, or a close not above 0, in the warm-up rows gives NaN, whatever the gate.
    s = 0 gives 0. Building raises for period < 1, vol_period < 2, max_bars < 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last get_required_periods() rows of data,
    the last of which is bar t; no later row exists in data.
    """

    def __init__(self, name="ScaledFallTimesBrokenDownRun", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"ScaledFallTimesBrokenDownRunComponent: period must be >= 1, got {self.period}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"ScaledFallTimesBrokenDownRunComponent: vol_period must be >= 2, got {self.vol_period}")
        self.max_bars = int(self.parameters.get("max_bars", 30))
        if self.max_bars < 1:
            raise ValueError(
                f"ScaledFallTimesBrokenDownRunComponent: max_bars must be >= 1, got {self.max_bars}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        w = data['close'].astype(float).to_numpy()[-need:]
        if np.isnan(w).any() or not (w > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = len(w) - 1
        value = 0.0
        n = 0
        d = 0.0
        fall = 0.0
        if w[t] > w[t - 1]:
            i = t - 1
            while n < self.max_bars and w[i] < w[i - 1]:
                n += 1
                i -= 1
            if n > 0:
                run = w[t - n:t]
                hi = float(run.max())
                lo = float(run.min())
                d = (w[t - 1] - lo) / (hi - lo) if hi > lo else 0.0
                rets = w[t - self.vol_period + 1:t + 1] / w[t - self.vol_period:t] - 1.0
                s = float(np.std(rets, ddof=1))
                if s > 0:
                    r = w[t] / w[t - self.period] - 1.0
                    fall = max(0.0, -r / (s * np.sqrt(self.period)))
                value = fall * (n - 1 + d)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'run_length': n, 'tiebreak': d, 'scaled_fall': fall}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.max_bars + 2, self.period + 1, self.vol_period + 1)


class CloseFromMidRangeInMeanRangesComponent(SubStrategyComponent):
    """
    The close's distance from the middle of bar t's own range, on every bar:

        mid = (high[t] + low[t]) / 2
        base = "mean_range" (default):
            B = mean(high[i] - low[i]) over i = t - base_period + 1 .. t   (bar t included)
            raw_value = (close[t] - mid) / B          (0.0 when B = 0)
        base = "percent":
            raw_value = (close[t] - mid) / close[t] x 100   (base_period not read)

    Range & sign: signed; positive when the close is above the middle of the day's range, negative below it,
    and 0 at the middle or for a zero-range bar. "mean_range" runs from -base_period/2 to +base_period/2 on real
    bars, because the mean includes bar t's range. "percent" is below +50 on real bars and is unbounded below in
    principle (a few percent in practice). Both grow linearly with the close's distance from the middle.
    The default (base "mean_range") is the original output, unchanged.
    Warm-up: base_period rows with "mean_range"; 1 row with "percent".

    NaN: a NaN high, low or close among the values read gives NaN. "mean_range": B = 0 (base_period zero-range
    bars in a row, never on real bars) gives 0.0, because the distance is then 0 too. "percent": a close[t] not
    above 0 gives NaN (never on real bars).
    Building the component raises for a base_period that is not an integer >= 1, or a base other than
    "mean_range" or "percent".

    WHY THIS CANNOT LEAK: it reads the high, low and close of bar t (the last row of data) and, with
    "mean_range", the highs and lows of the last base_period rows ending at bar t; no later row is read.
    """

    def __init__(self, name="CloseFromMidRangeInMeanRanges", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        bp = self.parameters.get("base_period", 20)
        if isinstance(bp, bool):
            raise ValueError(f"CloseFromMidRangeInMeanRangesComponent: base_period must be an integer >= 1, got {bp!r}")
        try:
            bp_int = int(bp)
        except (TypeError, ValueError):
            raise ValueError(f"CloseFromMidRangeInMeanRangesComponent: base_period must be an integer >= 1, got {bp!r}")
        if bp_int != bp or bp_int < 1:
            raise ValueError(f"CloseFromMidRangeInMeanRangesComponent: base_period must be an integer >= 1, got {bp!r}")
        self.base_period = bp_int
        self.base = self.parameters.get("base", "mean_range")
        if self.base not in ("mean_range", "percent"):
            raise ValueError(
                f"CloseFromMidRangeInMeanRangesComponent: base must be 'mean_range' or 'percent', got {self.base!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        h = float(data['high'].iloc[-1])
        lo = float(data['low'].iloc[-1])
        c = float(data['close'].iloc[-1])
        if np.isnan(h) or np.isnan(lo) or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        dist = c - (h + lo) / 2.0
        if self.base == "percent":
            if not c > 0:
                self._raw_value = float("nan")
            else:
                self._raw_value = float(dist / c * 100.0)
            self.debug_info = {'distance': dist, 'base': self.base}
        else:
            highs = data['high'].astype(float).iloc[-self.base_period:]
            lows = data['low'].astype(float).iloc[-self.base_period:]
            if highs.isna().any() or lows.isna().any():
                self._raw_value = float("nan")
            else:
                b = float((highs - lows).mean())
                self._raw_value = 0.0 if b == 0 else float(dist / b)
                self.debug_info = {'distance': dist, 'mean_range': b, 'base': self.base}
        self.confidence = 1.0

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return 1 if self.base == "percent" else self.base_period


class CloseOffMidRangeInUsualMovesComponent(SubStrategyComponent):
    """
    The close's signed distance from the bar's mid-range, in usual one-bar moves:

        mid = (high[t] + low[t]) / 2
        s   = std (ddof 1) of r[j] = close[j] / close[j-1] - 1, j = t-vol_period+1 .. t (bar t's return included)
        raw_value = 2 x (close[t] - mid) / close[t] / s,   0.0 when s = 0

    Range and sign: unbounded, signed. It is positive with the close above the bar's middle, negative below it, and
    0 at the middle (a zero-range bar has close = mid, so it reads 0). On real bars its size is at most
    (high[t] - low[t]) / close[t] / s. It equals the bar's close position (2 x pos - 1) times the bar's range in
    usual one-bar moves.
    Graded and continuous in the highs, lows and closes. negate gives the fade reading.
    Warm-up: vol_period + 1 rows, bar t included.

    NaN: a NaN high or low of bar t, or a NaN close among the last vol_period + 1 rows, gives NaN. A close not above
    0 among those gives NaN (never on real bars). s = 0 (a flat return window, never on real bars) gives 0.0.
    Building the component raises for a vol_period below 2.

    WHY THIS CANNOT LEAK: it reads only the high and low of bar t (the last row of data) and the closes of the last
    vol_period + 1 rows, bar t included; every one of them is known at bar t's close.
    """

    def __init__(self, name="CloseOffMidRangeInUsualMoves", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 30))
        if self.vol_period < 2:
            raise ValueError(
                f"CloseOffMidRangeInUsualMovesComponent: vol_period must be >= 2, got {self.vol_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.vol_period
        closes = data['close'].astype(float).iloc[-(n + 1):].to_numpy()
        h = float(data['high'].astype(float).iloc[-1])
        l = float(data['low'].astype(float).iloc[-1])
        if np.isnan(closes).any() or np.isnan(h) or np.isnan(l):
            self._raw_value = float("nan")
        elif not (closes > 0).all():
            self._raw_value = float("nan")
        else:
            rets = closes[1:] / closes[:-1] - 1.0
            s = float(np.std(rets, ddof=1))
            c = float(closes[-1])
            if s == 0:
                self._raw_value = 0.0
            else:
                self._raw_value = float(2.0 * (c - (h + l) / 2.0) / c / s)
            self.debug_info = {'std': s, 'mid': (h + l) / 2.0, 'close': c}
        self.confidence = 1.0

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.vol_period + 1


class ScaledMoveSmallnessComponent(SubStrategyComponent):
    """
    Smallness of the current bar's move in usual one-bar moves, on every bar:

        r[j] = close[j] / close[j-1] - 1
        s    = std (ddof 1) of r[j], j = t-vol_period+1 .. t   (bar t's return included)
        raw_value = 1 / (1 + abs(r[t]) / s)
        s = 0 (every return of the window is 0, so r[t] = 0 too): raw_value = 1.0

    Range: above 0, up to 1, never negative, no direction. It is 1 for a zero move and shrinks toward 0 as the
    move grows against the usual swing. It grows smoothly as the move shrinks.
    Warm-up: vol_period + 1 rows, bar t included.

    NaN: a NaN close among the last vol_period + 1 rows gives NaN. A close not above 0 among the return bases
    (bars t-vol_period .. t-1) gives NaN (never on real bars).
    Building the component raises for a vol_period below 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last vol_period + 1 rows of data, bar t (the
    last row) included; a bar's close is known at that bar's close.
    """

    def __init__(self, name="ScaledMoveSmallness", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"ScaledMoveSmallnessComponent: vol_period must be >= 2, got {self.vol_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.vol_period
        closes = data['close'].astype(float).to_numpy()[-(n + 1):]
        if np.isnan(closes).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        bases = closes[:-1]
        if not (bases > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = closes[1:] / bases - 1.0
        mean_r = float(np.sum(rets)) / n
        var = float(np.sum((rets - mean_r) ** 2)) / (n - 1)
        s = float(np.sqrt(var)) if var > 0 else 0.0
        r_t = float(rets[-1])
        if s > 0:
            value = 1.0 / (1.0 + abs(r_t) / s)
        else:
            value = 1.0
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'return': r_t, 'std': s}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.vol_period + 1


class UpDayVolumeShareComponent(SubStrategyComponent):
    """
    Volume traded on up bars, against a volume base, on every bar:

        U = sum of volume[i] over i = t-period+1 .. t with close[i] > close[i-1]   (bar t included)
        base = "window" (default):  D = sum of volume[t-period+1 .. t]
        base = "mean_volume":       D = mean(volume[t-base_period+1 .. t])          (bar t included)
        form = "share" (default):   raw_value = U / D
        form = "centred":           raw_value = U / D - 0.5   (only with base "window")

    base "window" with either form is the original output, unchanged; base_period is read only by
    "mean_volume".
    Range: "window"/"share" is 0 to 1 and "window"/"centred" is -0.5 to +0.5. "mean_volume" is 0 and up,
    never negative, with no direction: 0 when no bar of the window closed up, and at most base_period when
    base_period >= period. It grows as the up bars carry more volume against the usual bar volume.
    A flat bar (equal close) is not an up bar.
    Warm-up: period + 1 rows ("window"); max(period + 1, base_period) rows ("mean_volume"), bar t included.
    NaN: a NaN close among the last period + 1 rows, or a NaN volume among the volume rows read, gives NaN.
    A D not above 0 gives NaN (never on real bars).
    Building the component raises for a period below 1, a form other than "share" or "centred", a base
    other than "window" or "mean_volume", a base_period below 1, and form "centred" with base "mean_volume".

    WHY THIS CANNOT LEAK: it reads only the `close` and `volume` columns of the last
    max(period + 1, base_period) rows of data, the last of which is bar t; no later row is ever read.
    """

    def __init__(self, name="UpDayVolumeShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(f"UpDayVolumeShareComponent: period must be >= 1, got {self.period}")
        self.form = self.parameters.get("form", "share")
        if self.form not in ("share", "centred"):
            raise ValueError(f"UpDayVolumeShareComponent: form must be 'share' or 'centred', got {self.form!r}")
        self.base = self.parameters.get("base", "window")
        if self.base not in ("window", "mean_volume"):
            raise ValueError(
                f"UpDayVolumeShareComponent: base must be 'window' or 'mean_volume', got {self.base!r}")
        self.base_period = int(self.parameters.get("base_period", 60))
        if self.base_period < 1:
            raise ValueError(f"UpDayVolumeShareComponent: base_period must be >= 1, got {self.base_period}")
        if self.base == "mean_volume" and self.form == "centred":
            raise ValueError("UpDayVolumeShareComponent: form 'centred' applies only to base 'window'")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        p = self.period
        close = data["close"].astype(float).to_numpy()
        vol = data["volume"].astype(float).to_numpy()
        c = close[-(p + 1):]
        v = vol[-p:]
        if np.isnan(c).any() or np.isnan(v).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        up = c[1:] > c[:-1]
        U = float(v[up].sum())
        if self.base == "mean_volume":
            b = vol[-self.base_period:]
            if np.isnan(b).any():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            D = float(b.mean())
        else:
            D = float(v.sum())
        if not D > 0:
            self._raw_value = float("nan")
        else:
            self._raw_value = float(U / D - (0.5 if self.form == "centred" else 0.0))
        self.confidence = 1.0
        self.debug_info = {"up_volume": U, "base": D, "up_bars": int(up.sum())}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "mean_volume":
            return max(self.period + 1, self.base_period)
        return self.period + 1


class UpDownMeanVolumeRatioComponent(SubStrategyComponent):
    """
    Mean volume of up bars against mean volume of down bars, over the last `period` bars:

        for i = t-period+1 .. t (bar t included):
            up bar   when close[i] > close[i-1]
            down bar when close[i] < close[i-1]
            a flat bar (equal close) is in neither group
        r = mean(volume of up bars) / mean(volume of down bars)
        form = "ratio" (default): raw_value = r
        form = "log":             raw_value = ln(r)
        form = "centred":         raw_value = r - 1

    Range & sign: "ratio" is above 0 and unbounded above, with no direction. It is 1 when up and down bars
    trade the same mean volume, and above 1 when up bars trade heavier per bar. "log" is signed and 0 at
    equality. "centred" is -1 and up, signed, and 0 at equality. The value is graded and continuous in the
    volumes. It steps when a bar's close crosses its prior close.
    Warm-up: period + 1 rows (closes t-period .. t), bar t included.

    NaN: a NaN close in the last period + 1 rows or a NaN volume in the last period rows gives NaN. A window
    with no up bar or no down bar gives NaN (never on real 1d bars at period 20). A mean volume not above 0
    gives NaN (never on real bars). A missing column raises.
    Building the component raises for a period below 2 or a form other than "ratio", "log" or "centred".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows and the `volume` column
    of the last period rows of data, the last row being bar t. Every value is known at bar t's close.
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
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        p = self.period
        c = data["close"].astype(float).to_numpy()[-(p + 1):]
        v = data["volume"].astype(float).to_numpy()[-p:]
        if np.isnan(c).any() or np.isnan(v).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        ch = c[1:] - c[:-1]
        up = v[ch > 0]
        dn = v[ch < 0]
        if len(up) == 0 or len(dn) == 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {"n_up": int(len(up)), "n_down": int(len(dn))}
            return
        mu = float(up.mean())
        md = float(dn.mean())
        if not (mu > 0 and md > 0):
            self._raw_value = float("nan")
        else:
            r = mu / md
            if self.form == "log":
                self._raw_value = float(np.log(r))
            elif self.form == "centred":
                self._raw_value = float(r - 1.0)
            else:
                self._raw_value = float(r)
        self.confidence = 1.0
        self.debug_info = {"mean_up_volume": mu, "mean_down_volume": md,
                           "n_up": int(len(up)), "n_down": int(len(dn))}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class DownBarVolumeFadeComponent(SubStrategyComponent):
    """
    How the volume of down bars has changed from an earlier window to a recent one:

        down bar i: close[i] < close[i-1]
        recent window: bars t-short_period+1 .. t          (bar t included)
        base window:   bars t-short_period-base_period+1 .. t-short_period
        A = mean(volume[i]) over the down bars of the recent window
        B = mean(volume[i]) over the down bars of the base window
        raw_value = ln(B / A); 0.0 when either window holds no down bar

    At the defaults (short_period 10, base_period 20): A over bars t-9 .. t, B over bars t-29 .. t-10.
    Range: unbounded, signed. It is 0 when the two means are equal. It is positive and grows as the recent down bars
    get lighter than the earlier ones, and negative as they get heavier. A flat bar is not a down bar.
    Warm-up: short_period + base_period + 1 rows, bar t included (the first base bar needs its prior close).

    NaN: a NaN close in the last short_period + base_period + 1 rows, or a NaN volume in the last
    short_period + base_period rows, gives NaN. A down-bar mean volume not above 0 gives NaN (never on real bars).
    Building the component raises for a short_period or base_period below 1.

    WHY THIS CANNOT LEAK: it reads only the `close` and `volume` columns of the rows up to and including bar t (the
    last row of data), over at most the last short_period + base_period + 1 rows; each is known at its bar's close.
    """

    def __init__(self, name="DownBarVolumeFade", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.short_period = int(self.parameters.get("short_period", 10))
        if self.short_period < 1:
            raise ValueError(f"DownBarVolumeFadeComponent: short_period must be >= 1, got {self.short_period}")
        self.base_period = int(self.parameters.get("base_period", 20))
        if self.base_period < 1:
            raise ValueError(f"DownBarVolumeFadeComponent: base_period must be >= 1, got {self.base_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        w = self.short_period + self.base_period
        close = data['close'].astype(float).to_numpy()[n - w - 1:]
        vol = data['volume'].astype(float).to_numpy()[n - w:]
        if np.isnan(close).any() or np.isnan(vol).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        # position k in vol corresponds to close index k + 1 (its prior close is close[k])
        down = close[1:] < close[:-1]
        base_mask = down[:self.base_period]
        recent_mask = down[self.base_period:]
        base_vol = vol[:self.base_period]
        recent_vol = vol[self.base_period:]
        if not base_mask.any() or not recent_mask.any():
            self._raw_value = 0.0
            self.confidence = 1.0
            self.debug_info = {'recent_down_bars': int(recent_mask.sum()), 'base_down_bars': int(base_mask.sum())}
            return
        a = float(recent_vol[recent_mask].mean())
        b = float(base_vol[base_mask].mean())
        if not a > 0 or not b > 0:
            self._raw_value = float("nan")
        else:
            self._raw_value = float(np.log(b / a))
        self.confidence = 1.0
        self.debug_info = {'recent_down_mean_volume': a, 'base_down_mean_volume': b,
                           'recent_down_bars': int(recent_mask.sum()), 'base_down_bars': int(base_mask.sum())}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.short_period + self.base_period + 1


class DownDayVolumeShareComponent(SubStrategyComponent):
    """
    Share of the window's volume traded on bars that closed down, on every bar:

        window = bars t - period + 1 .. t                    (bar t included)
        D = sum(volume[i] for i in window if close[i] < close[i-1])
        V = sum(volume[i] for i in window)
        form = "share" (default): raw_value = D / V
        form = "centred":         raw_value = D / V - 0.5

    Range: "share" 0 to 1, never negative, no direction (0 when no bar of the window closed down, 1 when every
    bar did). "centred" -0.5 to +0.5, signed: positive when down-close volume dominates, 0 when balanced.
    A flat bar (close[i] == close[i-1]) is not a down bar; its volume counts in V only.
    Graded: continuous in the volumes; it steps where a close crosses the prior close.
    Warm-up: period + 1 rows (the down test for bar t-period+1 reads close[t-period]).

    NaN: a NaN close among the last period + 1 rows, or a NaN volume among the last period rows, gives NaN.
    A total volume V not above 0 gives NaN (never on real bars).
    Building the component raises for a period below 1 or a form other than "share" or "centred".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows and the `volume` column of
    the last period rows of data, all at or before bar t (the last row); each is known at that bar's close.
    """

    def __init__(self, name="DownDayVolumeShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 10)
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"DownDayVolumeShareComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"DownDayVolumeShareComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self.form = self.parameters.get("form", "share")
        if self.form not in ("share", "centred"):
            raise ValueError(f"DownDayVolumeShareComponent: form must be 'share' or 'centred', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.period
        close = data['close'].astype(float).to_numpy()[-(n + 1):]
        vol = data['volume'].astype(float).to_numpy()[-n:]
        if np.isnan(close).any() or np.isnan(vol).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        down = close[1:] < close[:-1]
        total = float(vol.sum())
        if not total > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        down_vol = float(vol[down].sum())
        share = down_vol / total
        self._raw_value = float(share - 0.5) if self.form == "centred" else float(share)
        self.confidence = 1.0
        self.debug_info = {'down_volume': down_vol, 'total_volume': total,
                           'down_bars': int(down.sum()), 'form': self.form}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1


class DownUpVolumeSkewComponent(SubStrategyComponent):
    """
    Mean down-close volume against mean up-close volume over the last `period` bars:

        for i = t-period+1 .. t (bar t included):
            bar i is down when close[i] < close[i-1], up when close[i] > close[i-1] (a flat bar is neither)
        Dm = mean(volume[i] over the down bars), Um = mean(volume[i] over the up bars)
        r = Dm / Um
        form = "centred" (default): raw_value = r - 1
        form = "log":               raw_value = ln(r)
        raw_value = 0.0 when the window has no down bar or no up bar (no comparison: neutral)

    Range and sign: "centred" is -1 and up, unbounded above; "log" is unbounded. Both are signed and are 0 when
    the two means are equal. They are positive when down days carry heavier volume than up days, negative when
    they carry lighter volume, and grow as down days get heavier and up days thinner. Graded: continuous in the
    volumes; it steps only where a close crosses the prior close.
    Warm-up: period + 1 rows (the close before the first window bar is needed for its direction).

    NaN: a NaN close among the last period + 1 rows, or a NaN volume among the last period rows, gives NaN.
    A mean up-bar volume not above 0 gives NaN (never on real bars, where volume is always positive).
    Building the component raises for a period below 2, or a form other than "centred" or "log".

    WHY THIS CANNOT LEAK: it reads only the close of the last period + 1 rows and the volume of the last period
    rows of data, the last row being bar t; every value is known at bar t's close.
    """

    def __init__(self, name="DownUpVolumeSkew", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        if self.period < 2:
            raise ValueError(f"DownUpVolumeSkewComponent: period must be >= 2, got {self.period}")
        self.form = self.parameters.get("form", "centred")
        if self.form not in ("centred", "log"):
            raise ValueError(f"DownUpVolumeSkewComponent: form must be 'centred' or 'log', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        p = self.period
        closes = data["close"].astype(float).to_numpy()[-(p + 1):]
        vols = data["volume"].astype(float).to_numpy()[-p:]
        if np.isnan(closes).any() or np.isnan(vols).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        cur = closes[1:]
        prev = closes[:-1]
        down = vols[cur < prev]
        up = vols[cur > prev]
        if len(down) == 0 or len(up) == 0:
            value = 0.0
        else:
            dm = float(down.mean())
            um = float(up.mean())
            if not um > 0:
                value = float("nan")
            else:
                r = dm / um
                if self.form == "log":
                    value = float(np.log(r)) if r > 0 else float("nan")
                else:
                    value = float(r - 1.0)
        self._raw_value = value
        self.confidence = 1.0
        self.debug_info = {"down_bars": int(len(down)), "up_bars": int(len(up)), "form": self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class UpperWickComponent(SubStrategyComponent):
    """
    The upper shadow of bar t, the part of the bar above its body:

        W = high[t] - max(open[t], close[t])
        relative_to = "range" (default): raw_value = W / (high[t] - low[t]), 0.0 when high[t] = low[t]
        relative_to = "close":           raw_value = W / close[t] x 100
        relative_to = "mean_range":      raw_value = W / B,
            B = mean(high[i] - low[i]) over i = t - exclude_current - base_period + 1 .. t - exclude_current
            (exclude_current 0: bar t included; 1: bars t-base_period .. t-1), 0.0 when B = 0

    Range and sign: never negative on real bars, no direction. 0 when the bar has no upper shadow, growing
    linearly as the shadow lengthens. "range" is 0 to 1. "close" is 0 and up. "mean_range" is 0 to base_period
    with exclude_current 0 (the mean includes bar t's range) and unbounded above with exclude_current 1.
    Warm-up: 1 row with "range" or "close"; base_period + exclude_current rows with "mean_range".
    NaN: a NaN open, high, low or close of bar t, or a NaN high or low in the base rows ("mean_range"), gives NaN.
    With "close", a close[t] not above 0 gives NaN (never on real bars).
    Building the component raises for a relative_to other than "range", "close" or "mean_range", a base_period
    below 1, or an exclude_current other than 0 or 1.

    WHY THIS CANNOT LEAK: it reads only bar t's open, high, low and close and, with "mean_range", the high and low
    of at most the last base_period + exclude_current rows of data, all ending at bar t (the last row).
    """

    def __init__(self, name="UpperWick", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.relative_to = self.parameters.get("relative_to", "range")
        if self.relative_to not in ("range", "close", "mean_range"):
            raise ValueError(
                f"UpperWickComponent: relative_to must be 'range', 'close' or 'mean_range', got {self.relative_to!r}")
        self.base_period = int(self.parameters.get("base_period", 30))
        if self.base_period < 1:
            raise ValueError(f"UpperWickComponent: base_period must be >= 1, got {self.base_period}")
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool):
            ex = int(ex)
        if ex not in (0, 1):
            raise ValueError(f"UpperWickComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        o = float(data["open"].iloc[-1])
        h = float(data["high"].iloc[-1])
        l = float(data["low"].iloc[-1])
        c = float(data["close"].iloc[-1])
        if np.isnan(o) or np.isnan(h) or np.isnan(l) or np.isnan(c):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        w = h - max(o, c)
        if self.relative_to == "range":
            r = h - l
            value = w / r if r > 0 else 0.0
            base = r
        elif self.relative_to == "close":
            value = w / c * 100.0 if c > 0 else float("nan")
            base = c
        else:
            n = len(data)
            stop = n - self.exclude_current
            start = stop - self.base_period
            hi = data["high"].astype(float).to_numpy()[start:stop]
            lo = data["low"].astype(float).to_numpy()[start:stop]
            rng = hi - lo
            if np.isnan(rng).any():
                value = float("nan")
                base = float("nan")
            else:
                base = float(np.mean(rng))
                value = w / base if base > 0 else 0.0
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"upper_wick": w, "base": base, "relative_to": self.relative_to}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.relative_to == "mean_range":
            return self.base_period + self.exclude_current
        return 1


class OpenRiseGivebackShareComponent(SubStrategyComponent):
    """
    How much of the bar's excursion away from its open the close takes back, on bar t:

        side = "rise" (default): x = (high[t] - close[t]) / (high[t] - open[t])  when high[t] > open[t], else 0
        side = "fall":           x = (close[t] - low[t]) / (open[t] - low[t])    when open[t] > low[t], else 0
        cap = None (default):    raw_value = x
        cap = c > 0:             raw_value = min(x, c)

    side "rise" with cap None is the original output, unchanged. side "fall" is its mirror: the share of the
    intrabar fall below the open that the close wins back.
    Range: 0 and up, unbounded above, never negative on real bars; no direction.
        "rise": 0 with the close at the high (or no rise above the open), 1 back at the open, above 1 below it.
        "fall": 0 with the close at the low (or no fall below the open), 1 back at the open, above 1 above it.
        With cap 1: 0 to 1.
    Warm-up: 1 row (bar t only).
    NaN: a NaN in any value read ("rise": open, high, close; "fall": open, low, close) gives NaN. A missing
    column raises.
    Building raises for a cap that is set and not a number above 0, or a side other than "rise" or "fall".

    WHY THIS CANNOT LEAK: it reads only the open, high (or low) and close of the last row of data, bar t,
    all known at that bar's close; no other row is read.
    """

    def __init__(self, name="OpenRiseGivebackShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        cap = self.parameters.get("cap", None)
        if cap is not None:
            if isinstance(cap, bool):
                raise ValueError(f"OpenRiseGivebackShareComponent: cap must be a number above 0, got {cap!r}")
            try:
                cap_f = float(cap)
            except (TypeError, ValueError):
                raise ValueError(f"OpenRiseGivebackShareComponent: cap must be a number above 0, got {cap!r}")
            if not cap_f > 0:
                raise ValueError(f"OpenRiseGivebackShareComponent: cap must be a number above 0, got {cap!r}")
            cap = cap_f
        self.cap = cap
        self.side = self.parameters.get("side", "rise")
        if self.side not in ("rise", "fall"):
            raise ValueError(f"OpenRiseGivebackShareComponent: side must be 'rise' or 'fall', got {self.side!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        o = float(data['open'].iloc[-1])
        c = float(data['close'].iloc[-1])
        if self.side == "rise":
            h = float(data['high'].iloc[-1])
            if np.isnan(o) or np.isnan(h) or np.isnan(c):
                value = float("nan")
            elif h > o:
                value = (h - c) / (h - o)
            else:
                value = 0.0
        else:
            lo = float(data['low'].iloc[-1])
            if np.isnan(o) or np.isnan(lo) or np.isnan(c):
                value = float("nan")
            elif o > lo:
                value = (c - lo) / (o - lo)
            else:
                value = 0.0
        if self.cap is not None and not np.isnan(value):
            value = min(value, self.cap)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'side': self.side, 'cap': self.cap, 'value': self._raw_value}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return 1


class UpBarShareOfRiseComponent(SubStrategyComponent):
    """
    Share of the window's bars that moved to one side, on every bar:

        X = close (source "close", default) or high (source "high")
        bar i moves: X[i] > X[i-1] (side "up", default) or X[i] < X[i-1] (side "down")
        u = (number of moving bars i in t-period+1 .. t) / period
        gate "rise" (default): raw_value = u when close[t] > close[t-period], else 0
        gate "none":           raw_value = u (form "share") or u - 0.5 (form "centred")
        long_period set (gate "none", form "share" only):
                               raw_value = u - v, v = (number of moving bars i in t-long_period+1 .. t) / long_period

    With period 10, gate "none", source "high", side "down": the share of the last 10 bars whose high is below the
    prior bar's high (times 10: the count of lower highs).
    Range: "rise": 0, or 1/period to 1. "none" "share": 0 to 1. "centred": -0.5 to +0.5. With long_period:
    -(1 - period/long_period) to +(1 - period/long_period). Never negative except "centred" and long_period; no
    direction of its own: "up" grows with a rise, "down" with a fall. A flat bar (equal value) is not a move.
    source "close" with side "up" (the defaults) leaves every earlier output unchanged.
    Warm-up: period + 1 rows (long_period + 1 with long_period set), bar t included.
    NaN: a NaN in the source column among the last (warm-up) rows gives NaN.
    Building the component raises for period < 2, an unknown gate, form, source or side, form "centred" with gate
    "rise", a long_period that is not an integer > period or that is set with gate other than "none" or form other
    than "share", and gate "rise" with source other than "close" or side other than "up".

    WHY THIS CANNOT LEAK: it reads only the `close` (or `high`) column of the last (warm-up) rows up to and including
    bar t, the last row of data; a bar's close and high are known at that bar's close.
    """

    def __init__(self, name="UpBarShareOfRise", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 6)
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"UpBarShareOfRiseComponent: period must be an integer >= 2, got {p!r}")
        if p_int != p or p_int < 2:
            raise ValueError(f"UpBarShareOfRiseComponent: period must be an integer >= 2, got {p!r}")
        self.period = p_int
        self.gate = self.parameters.get("gate", "rise")
        if self.gate not in ("rise", "none"):
            raise ValueError(f"UpBarShareOfRiseComponent: gate must be 'rise' or 'none', got {self.gate!r}")
        self.form = self.parameters.get("form", "share")
        if self.form not in ("share", "centred"):
            raise ValueError(f"UpBarShareOfRiseComponent: form must be 'share' or 'centred', got {self.form!r}")
        if self.form == "centred" and self.gate == "rise":
            raise ValueError("UpBarShareOfRiseComponent: form 'centred' needs gate 'none'")
        lp = self.parameters.get("long_period", None)
        if lp is not None:
            if isinstance(lp, bool):
                raise ValueError(f"UpBarShareOfRiseComponent: long_period must be an integer > period, got {lp!r}")
            try:
                lp_int = int(lp)
            except (TypeError, ValueError):
                raise ValueError(f"UpBarShareOfRiseComponent: long_period must be an integer > period, got {lp!r}")
            if lp_int != lp or lp_int <= self.period:
                raise ValueError(f"UpBarShareOfRiseComponent: long_period must be an integer > period, got {lp!r}")
            if self.gate != "none" or self.form != "share":
                raise ValueError("UpBarShareOfRiseComponent: long_period needs gate 'none' and form 'share'")
            lp = lp_int
        self.long_period = lp
        self.source = self.parameters.get("source", "close")
        if self.source not in ("close", "high"):
            raise ValueError(f"UpBarShareOfRiseComponent: source must be 'close' or 'high', got {self.source!r}")
        self.side = self.parameters.get("side", "up")
        if self.side not in ("up", "down"):
            raise ValueError(f"UpBarShareOfRiseComponent: side must be 'up' or 'down', got {self.side!r}")
        if self.gate == "rise" and (self.source != "close" or self.side != "up"):
            raise ValueError("UpBarShareOfRiseComponent: gate 'rise' needs source 'close' and side 'up'")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        x = data[self.source].astype(float).to_numpy()[-n:]
        if np.isnan(x).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {'nan': True}
            return
        if self.side == "up":
            moved = x[1:] > x[:-1]
        else:
            moved = x[1:] < x[:-1]
        u = float(moved[-self.period:].sum()) / self.period
        if self.gate == "rise":
            value = u if x[-1] > x[-1 - self.period] else 0.0
        elif self.long_period is not None:
            v = float(moved[-self.long_period:].sum()) / self.long_period
            value = u - v
        elif self.form == "centred":
            value = u - 0.5
        else:
            value = u
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'share': u, 'source': self.source, 'side': self.side, 'gate': self.gate}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        if self.long_period is not None:
            return self.long_period + 1
        return self.period + 1


class VolatilityMedianAgeComponent(SubStrategyComponent):
    """
    How long the swing has been above or under its past year's median, signed, on every bar (B23, the regime's
    agitation; the twin of MovingAverageAgeComponent):

        r[i]  = (close[i] - close[i-1]) / close[i]                 one-bar returns, as VolatilityPercentileRegime reads them
        s[i]  = std (ddof 1) of r over the vol_period bars ending at i                     the swing at bar i
        up[i] = share of s[i-lookback_period .. i] at or under s[i] > 0.5                 above the window's median
        raw_value = +n while up has held for the last n bars, -n while not up, bar t included, n capped at max_bars.

    Defaults: vol_period 90, lookback_period 365, max_bars 20 (daily bars: the regime's agitation, common/regime.md).
    Warm-up: vol_period + lookback_period + max_bars rows. A regime measure, not a forecast source: it jumps when the
    side changes (from +max_bars to -1). A NaN close in the rows read gives NaN.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last vol_period + lookback_period + max_bars rows,
    bar t being the last row; each swing and each window ends at a bar at or before t.
    """

    def __init__(self, name="VolatilityMedianAge", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 90))
        self.lookback_period = int(self.parameters.get("lookback_period", 365))
        self.max_bars = int(self.parameters.get("max_bars", 20))
        if self.vol_period < 2 or self.lookback_period < 1 or self.max_bars < 1:
            raise ValueError("VolatilityMedianAgeComponent: vol_period >= 2, lookback_period >= 1, max_bars >= 1")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].iloc[-self.get_required_periods():].astype(float).reset_index(drop=True)
        if close.isna().any():
            self._raw_value = float('nan')
            return
        swing = (close.diff() / close).rolling(self.vol_period).std().to_numpy()
        w = self.lookback_period + 1
        up = np.array([np.mean(swing[i - w + 1:i + 1] <= swing[i]) > 0.5
                       for i in range(len(swing) - self.max_bars, len(swing))])
        side = up[-1]
        n = 0
        for v in up[::-1]:
            if v != side:
                break
            n += 1
        self._raw_value = float(n if side else -n)
        self.confidence = 1.0
        self.debug_info = {'bars_on_side': n, 'above_median': bool(side)}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.vol_period + self.lookback_period + self.max_bars


class LowToAverageClosedShareComponent(SubStrategyComponent):
    """
    Share of the gap between a recent extreme and the average that the close has travelled:

        M = mean(close[t-ma_period+1 .. t])                     (bar t included)
        X = low (extreme "low") or high (extreme "high") column with source "extreme"; close with source "close"
        extreme "low":  E = min(X[t-low_period+1 .. t]), G = M - E, x = (close[t] - E) / G
        extreme "high": E = max(X[t-low_period+1 .. t]), G = E - M, x = (E - close[t]) / G
        value = max(0, x); cap "one": min(1, value); cap "none": uncapped
        0.0 when G is not above 0.

    Defaults (extreme "low", source "extreme", cap "one") give the original output, unchanged:
    min(1, max(0, (close[t] - L) / (M - L))) when M > L, else 0.
    Range: cap "one" 0 to 1; cap "none" 0 and up, unbounded above (above 1 past the average). Never negative.
    "low" grows with a rise, "high" grows with a fall. Graded and continuous in the prices while G > 0.
    Warm-up: max(low_period, ma_period) rows, bar t included.
    NaN: a NaN among the X values or the closes read gives NaN.

    WHY THIS CANNOT LEAK: it reads only the last low_period rows of X (low, high or close) and the last
    ma_period closes, all at or before bar t, the last row of data.
    """

    def __init__(self, name="LowToAverageClosedShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.low_period = int(self.parameters.get("low_period", 10))
        if self.low_period < 1:
            raise ValueError(f"LowToAverageClosedShareComponent: low_period must be >= 1, got {self.low_period}")
        self.ma_period = int(self.parameters.get("ma_period", 200))
        if self.ma_period < 2:
            raise ValueError(f"LowToAverageClosedShareComponent: ma_period must be >= 2, got {self.ma_period}")
        self.extreme = self.parameters.get("extreme", "low")
        if self.extreme not in ("low", "high"):
            raise ValueError(f"LowToAverageClosedShareComponent: extreme must be 'low' or 'high', got {self.extreme!r}")
        self.source = self.parameters.get("source", "extreme")
        if self.source not in ("extreme", "close"):
            raise ValueError(f"LowToAverageClosedShareComponent: source must be 'extreme' or 'close', got {self.source!r}")
        self.cap = self.parameters.get("cap", "one")
        if self.cap not in ("one", "none"):
            raise ValueError(f"LowToAverageClosedShareComponent: cap must be 'one' or 'none', got {self.cap!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float)
        if self.source == "close":
            col = close
        else:
            col = data["low" if self.extreme == "low" else "high"].astype(float)
        win = col.iloc[-self.low_period:].to_numpy(dtype=float)
        cwin = close.iloc[-self.ma_period:].to_numpy(dtype=float)
        if np.isnan(win).any() or np.isnan(cwin).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        c = float(cwin[-1])
        m = float(cwin.mean())
        if self.extreme == "low":
            e = float(win.min())
            gap = m - e
            num = c - e
        else:
            e = float(win.max())
            gap = e - m
            num = e - c
        if not gap > 0:
            value = 0.0
        else:
            value = max(0.0, num / gap)
            if self.cap == "one":
                value = min(1.0, value)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"extreme_level": e, "average": m, "gap": gap, "extreme": self.extreme,
                           "source": self.source, "cap": self.cap}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.low_period, self.ma_period)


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


class CloseLocationTimesPriorDeclineComponent(SubStrategyComponent):
    """
    The close's location in bar t's range, times the decline over the last decline_period bars:

        loc = (close[t] - low[t]) / (high[t] - low[t])      (0.5 when high[t] == low[t])
        dec = max(0, -(close[t] / close[t - decline_period] - 1)) x 100
        raw_value = loc x dec

    Range: 0 to below 100, never negative, no sign. It is 0 when the decline_period-bar return is 0 or positive,
    and 0 with the close at the bar's low. It grows as the close nears the bar's high and as the decline deepens.
    Warm-up: decline_period + 1 rows, bar t included.
    NaN: a NaN in close[t], close[t - decline_period], high[t] or low[t] gives NaN. A close[t - decline_period]
    not above 0 gives NaN (never on real bars).
    Building the component raises for a decline_period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads close[t], close[t - decline_period], high[t] and low[t] only. All of them are
    rows up to and including bar t, the last row of data.
    """

    def __init__(self, name="CloseLocationTimesPriorDecline", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("decline_period", 60)
        if isinstance(p, bool):
            raise ValueError(f"CloseLocationTimesPriorDeclineComponent: decline_period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"CloseLocationTimesPriorDeclineComponent: decline_period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"CloseLocationTimesPriorDeclineComponent: decline_period must be an integer >= 1, got {p!r}")
        self.decline_period = p_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float)
        c_t = float(close.iloc[-1])
        c_b = float(close.iloc[-1 - self.decline_period])
        h = float(data['high'].astype(float).iloc[-1])
        l = float(data['low'].astype(float).iloc[-1])
        if np.isnan(c_t) or np.isnan(c_b) or np.isnan(h) or np.isnan(l) or not c_b > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rng = h - l
        loc = 0.5 if rng == 0 else (c_t - l) / rng
        dec = max(0.0, -(c_t / c_b - 1.0)) * 100.0
        self._raw_value = float(loc * dec)
        self.confidence = 1.0
        self.debug_info = {'location': loc, 'decline_pct': dec}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.decline_period + 1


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


class HighAbovePriorHighComponent(SubStrategyComponent):
    """
    The bar's own high against the highest high of the bars before it, on every bar:

        H = max(high[t - period] .. high[t - 1])          (bar t excluded)
        raw_value = (high[t] - H) / H x 100

    Range & sign: -100 and up, unbounded above, signed. It is 0 when high[t] exactly reaches the prior high,
    positive and growing linearly as the intraday push goes further above it, and negative below it.
    Graded and continuous in the highs. Units: percent of the prior high.
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN high among bars t-period .. t gives NaN; an H not above 0 gives NaN (never on real bars).
    A missing `high` column raises. Building the component raises for a period below 1.

    WHY THIS CANNOT LEAK: it reads only the `high` column of the last period + 1 rows of data, bar t (the last
    row) included; bar t's high is known at its close, and no later row is read.
    """

    def __init__(self, name="HighAbovePriorHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 30)
        if isinstance(p, bool):
            raise ValueError(f"HighAbovePriorHighComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"HighAbovePriorHighComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"HighAbovePriorHighComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        high = data['high'].astype(float).to_numpy()
        window = high[-(self.period + 1):-1]
        h_t = float(high[-1])
        if np.isnan(window).any() or np.isnan(h_t):
            self._raw_value = float("nan")
        else:
            level = float(np.max(window))
            if not level > 0:
                self._raw_value = float("nan")
            else:
                self._raw_value = float((h_t - level) / level * 100.0)
        self.confidence = 1.0
        self.debug_info = {'high_t': h_t, 'prior_high': float(np.max(window)) if not np.isnan(window).any() else float("nan")}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1


class PullbackToAdvanceVolumeFadeComponent(SubStrategyComponent):
    """
    The fade of volume since the window's high, on every bar:

        X = high (source "high", default) or close (source "close")
        h = the bar of the highest X[i], i = t - period + 1 .. t  (the most recent one on a tie)
        statistic = "log_ratio" (default):
            h < t:  raw_value = ln( mean(volume[h - advance_period + 1 .. h]) / mean(volume[h + 1 .. t]) )
            h = t:  raw_value = 0.0
        statistic = "log_slope":
            t - h >= 2:  raw_value = -c,  c = sum((x - xm)(y - ym)) / sum((x - xm)^2),
                         y = ln(volume[h + x]), x = 0 .. t - h  (least-squares slope of log volume on bar index)
            t - h < 2:   raw_value = 0.0

    The defaults (source "high", statistic "log_ratio") give the original output, unchanged.
    Range: unbounded, signed, no direction. 0 on the bar that makes the window's high (and, with "log_slope",
    on the bar after it). Positive and growing as volume fades after the high, negative as it rises.
    Warm-up: period + advance_period - 1 rows with "log_ratio"; period rows with "log_slope" (bar t included).

    WHY THIS CANNOT LEAK: it reads only the `high` (or `close`) column over the last period rows and the `volume`
    column over bars h - advance_period + 1 .. t ("log_ratio") or h .. t ("log_slope"), all at or before bar t,
    the last row of data; every value is known at its bar's close.

    NaN: a NaN in the X window gives NaN. A NaN volume among the volumes read gives NaN. A mean volume not
    above 0 ("log_ratio"), or a volume not above 0 ("log_slope"), gives NaN (never on real bars).
    Building the component raises for period < 2, advance_period < 1, a source other than "high" or "close",
    or a statistic other than "log_ratio" or "log_slope".
    """

    def __init__(self, name="PullbackToAdvanceVolumeFade", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 10))
        if self.period < 2:
            raise ValueError(f"PullbackToAdvanceVolumeFadeComponent: period must be >= 2, got {self.period}")
        self.advance_period = int(self.parameters.get("advance_period", 10))
        if self.advance_period < 1:
            raise ValueError(
                f"PullbackToAdvanceVolumeFadeComponent: advance_period must be >= 1, got {self.advance_period}")
        self.source = self.parameters.get("source", "high")
        if self.source not in ("high", "close"):
            raise ValueError(
                f"PullbackToAdvanceVolumeFadeComponent: source must be 'high' or 'close', got {self.source!r}")
        self.statistic = self.parameters.get("statistic", "log_ratio")
        if self.statistic not in ("log_ratio", "log_slope"):
            raise ValueError(
                "PullbackToAdvanceVolumeFadeComponent: statistic must be 'log_ratio' or 'log_slope', "
                f"got {self.statistic!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        t = n - 1
        x = data[self.source].astype(float).to_numpy()[-self.period:]
        self.confidence = 1.0
        if np.isnan(x).any():
            self._raw_value = float("nan")
            return
        offset = int(np.flatnonzero(x == x.max())[-1])
        h = n - self.period + offset
        vol = data["volume"].astype(float).to_numpy()
        if self.statistic == "log_ratio":
            if h == t:
                value = 0.0
            else:
                adv = vol[h - self.advance_period + 1:h + 1]
                pull = vol[h + 1:]
                if np.isnan(adv).any() or np.isnan(pull).any():
                    value = float("nan")
                else:
                    a = float(adv.mean())
                    p = float(pull.mean())
                    value = float(np.log(a / p)) if (a > 0 and p > 0) else float("nan")
        else:
            if t - h < 2:
                value = 0.0
            else:
                v = vol[h:]
                if np.isnan(v).any() or (v <= 0).any():
                    value = float("nan")
                else:
                    y = np.log(v)
                    xs = np.arange(len(v), dtype=float)
                    dx = xs - xs.mean()
                    c = float((dx * (y - y.mean())).sum() / (dx * dx).sum())
                    value = -c
        self._raw_value = float(value)
        self.debug_info = {'high_bar_offset_from_t': t - h, 'source': self.source, 'statistic': self.statistic}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        if self.statistic == "log_slope":
            return self.period
        return self.period + self.advance_period - 1


class LargestScaledRiseInWindowComponent(SubStrategyComponent):
    """
    The largest one-bar move to one side within the last `period` bars:

        x_i = close[i] / close[i-1] - 1          (side = "up", default)
        x_i = -(close[i] / close[i-1] - 1)       (side = "down")
        M   = max over i = t-period+1 .. t of max(0, x_i)
        base = "std" (default): raw_value = M / s, where s = std (ddof 1) of the vol_period one-bar returns
              close[j] / close[j-1] - 1, j = t-vol_period+1 .. t (bar t's included); 0.0 when s = 0
        base = "percent":       raw_value = M x 100   (vol_period not read)

    side "up" with base "std" (the defaults) is the original output, unchanged.
    With period 10, side "down" and base "percent" the output is the deepest daily fall of the last 10 bars, in percent.

    Range: 0 and up, never negative, with no sign of its own. "up" grows with a rise and "down" grows with a fall.
    It is 0 when no bar of the window moved to the counted side. "down" with "percent" is below 100.

    Warm-up: max(period, vol_period) + 1 rows with "std", and period + 1 rows with "percent", bar t included.

    NaN: a NaN close among the rows read gives NaN, and so does a close not above 0 among the return bases (never on
    real bars). s = 0 (a flat return window, never on real bars) gives 0.0.

    Building the component raises for: period < 1, vol_period < 2, a side other than "up" or "down", or a base
    other than "std" or "percent".

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last get_required_periods() rows of data, the
    rows up to and including bar t (the last row); a close is known at its bar's close.
    """

    def __init__(self, name="LargestScaledRiseInWindow", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 5))
        if self.period < 1:
            raise ValueError(f"LargestScaledRiseInWindowComponent: period must be >= 1, got {self.period}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(f"LargestScaledRiseInWindowComponent: vol_period must be >= 2, got {self.vol_period}")
        self.side = self.parameters.get("side", "up")
        if self.side not in ("up", "down"):
            raise ValueError(f"LargestScaledRiseInWindowComponent: side must be 'up' or 'down', got {self.side!r}")
        self.base = self.parameters.get("base", "std")
        if self.base not in ("std", "percent"):
            raise ValueError(f"LargestScaledRiseInWindowComponent: base must be 'std' or 'percent', got {self.base!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        p = self.period
        prev = c[-(p + 1):-1]
        cur = c[-p:]
        if not (prev > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = cur / prev - 1.0
        moves = r if self.side == "up" else -r
        top = max(0.0, float(np.max(moves)))
        if self.base == "percent":
            value = top * 100.0
            s = None
        else:
            cv = c[-(self.vol_period + 1):]
            if not (cv[:-1] > 0).all():
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            rv = cv[1:] / cv[:-1] - 1.0
            s = float(np.std(rv, ddof=1))
            value = 0.0 if not s > 0 else top / s
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"largest_move": top, "std": s, "side": self.side, "base": self.base}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.base == "percent":
            return self.period + 1
        return max(self.period, self.vol_period) + 1


class BelowAverageAgitatedAgeComponent(SubStrategyComponent):
    """
    How long the coin has been both below its moving average and agitated:

        trend(i) = close[i] < mean(close[i-period+1 .. i])                          (bar i included)
        r[j]     = (close[j] - close[j-1]) / close[j]
        s[i]     = std (ddof 1) of r[i-vol_period+1 .. i]
        agit(i)  = (number of k in i-lookback_period .. i with s[k] <= s[i]) / (lookback_period + 1) > 0.5
        n_trend  = consecutive bars i ending at t (bar t included) with trend(i), capped at max_bars
        n_agit   = consecutive bars i ending at t with agit(i), capped at max_bars
        raw_value = min(n_trend, n_agit) - offset   when n_trend > 0 and n_agit > 0
                  = 0                               otherwise

    The swing and its median test are those of VolatilityMedianAgeComponent.
    Range: 0 outside the stretch. Inside it, integers from 1 - offset to max_bars - offset. The size grows by one
    with each further bar in the stretch. It jumps at entry and at exit, so it is a regime measure.
    Warm-up: max(period + max_bars - 1, vol_period + lookback_period + max_bars) rows, bar t included.
    NaN: a NaN close among those rows, or a close not above 0 there (never on real bars), gives NaN.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last (warm-up) rows of data, ending at bar t,
    the last row. Every state of bar i uses closes up to bar i <= t.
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
            raise ValueError(f"BelowAverageAgitatedAgeComponent: offset must be a number, got {off!r}")
        if not np.isfinite(off):
            raise ValueError(f"BelowAverageAgitatedAgeComponent: offset must be finite, got {off!r}")
        self.offset = off
        if self.period < 2:
            raise ValueError(f"BelowAverageAgitatedAgeComponent: period must be >= 2, got {self.period}")
        if self.vol_period < 2:
            raise ValueError(f"BelowAverageAgitatedAgeComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.lookback_period < 1:
            raise ValueError(
                f"BelowAverageAgitatedAgeComponent: lookback_period must be >= 1, got {self.lookback_period}")
        if self.max_bars < 1:
            raise ValueError(f"BelowAverageAgitatedAgeComponent: max_bars must be >= 1, got {self.max_bars}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        m = self.get_required_periods()
        close = data["close"].astype(float).to_numpy()[-m:]
        if np.isnan(close).any() or not (close > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = m - 1
        r = np.full(m, np.nan)
        r[1:] = (close[1:] - close[:-1]) / close[1:]
        first_s = t - self.max_bars + 1 - self.lookback_period
        s = np.full(m, np.nan)
        for i in range(first_s, m):
            s[i] = float(np.std(r[i - self.vol_period + 1:i + 1], ddof=1))

        n_trend = 0
        for k in range(self.max_bars):
            i = t - k
            sma = float(np.mean(close[i - self.period + 1:i + 1]))
            if close[i] < sma:
                n_trend += 1
            else:
                break
        n_agit = 0
        for k in range(self.max_bars):
            i = t - k
            w = s[i - self.lookback_period:i + 1]
            share = float(np.sum(w <= s[i])) / len(w)
            if share > 0.5:
                n_agit += 1
            else:
                break
        if n_trend > 0 and n_agit > 0:
            self._raw_value = float(min(n_trend, n_agit) - self.offset)
        else:
            self._raw_value = 0.0
        self.confidence = 1.0
        self.debug_info = {"n_trend": n_trend, "n_agit": n_agit, "offset": self.offset}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period + self.max_bars - 1, self.vol_period + self.lookback_period + self.max_bars)


class ScaledFallTimesPriorDeclineComponent(SubStrategyComponent):
    """
    The day's fall in usual one-bar moves, amplified by the prior decline in usual multi-bar moves:

        m = mean(abs(close[j] / close[j-1] - 1), j = t-window+1 .. t)                  (bar t's return included)
        u = mean(abs(close[i] / close[i-decline_period] - 1), i = t-window .. t-1)      (ending at t-1)
        F = max(0, -(close[t] / close[t-1] - 1)) / m      (0 when m = 0)
        P = max(0, -(close[t-1] / close[t-1-decline_period] - 1)) / u   (0 when u = 0)
        raw_value = F x (1 + P)

    Range: 0 and up, never negative, no direction. It is 0 on up and flat bars. F is at most window, and
    1 + P runs from 1 to 1 + window. The value grows with the day's fall in usual daily moves and with the
    prior decline in usual decline_period-bar moves. Graded and continuous in the closes.
    Warm-up: window + decline_period + 1 rows, bar t included.
    NaN: a NaN close, or a close not above 0, among those rows gives NaN.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last window + decline_period + 1 rows of
    data, ending at bar t (the last row). The prior decline and u end at bar t-1.

    Building the component raises for window < 1 or decline_period < 1.
    """

    def __init__(self, name="ScaledFallTimesPriorDecline", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 20))
        if self.window < 1:
            raise ValueError(f"ScaledFallTimesPriorDeclineComponent: window must be >= 1, got {self.window}")
        self.decline_period = int(self.parameters.get("decline_period", 5))
        if self.decline_period < 1:
            raise ValueError(
                f"ScaledFallTimesPriorDeclineComponent: decline_period must be >= 1, got {self.decline_period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or (c <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        w = self.window
        d = self.decline_period
        t = len(c) - 1
        r1 = c[t - w + 1:t + 1] / c[t - w:t] - 1.0
        m = float(np.mean(np.abs(r1)))
        rd = c[t - w:t] / c[t - w - d:t - d] - 1.0
        u = float(np.mean(np.abs(rd)))
        ret = c[t] / c[t - 1] - 1.0
        f = max(0.0, -ret) / m if m > 0 else 0.0
        prior = max(0.0, -(c[t - 1] / c[t - 1 - d] - 1.0))
        p = prior / u if u > 0 else 0.0
        self._raw_value = float(f * (1.0 + p))
        self.confidence = 1.0
        self.debug_info = {"fall_in_usual_moves": f, "prior_decline_in_usual_moves": p, "m": m, "u": u}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.window + self.decline_period + 1


class BarFallInWindowRangeComponent(SubStrategyComponent):
    """
    The current bar's closing fall as a share of the window's high-low range, on every bar:

        H = max(high[t - period + 1 .. t]),  L = min(low[t - period + 1 .. t])   (bar t included)
        raw_value = max(0, close[t-1] - close[t]) / (H - L),   0.0 when H - L == 0

    Range and sign: 0 to 1 on real bars, never negative, no direction. It is 0 on up and flat bars and grows
    linearly as the fall covers more of the range. It is bounded because bars t-1 and t both lie in the window
    (period >= 2), so close[t-1] <= H and close[t] >= L.
    Warm-up: period rows, bar t included (bar t-1 lies inside them).
    NaN: a NaN close[t] or close[t-1], or a NaN high or low among the last period rows, gives NaN.
    Building the component raises for a period that is not an integer >= 2.

    WHY THIS CANNOT LEAK: it reads only the last period rows of data (high, low, and the closes of bars t-1 and t),
    the last row being bar t; every value is known at bar t's close.
    """

    def __init__(self, name="BarFallInWindowRange", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 20)
        if isinstance(p, bool):
            raise ValueError(f"BarFallInWindowRangeComponent: period must be an integer >= 2, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"BarFallInWindowRangeComponent: period must be an integer >= 2, got {p!r}")
        if p_int != p or p_int < 2:
            raise ValueError(f"BarFallInWindowRangeComponent: period must be an integer >= 2, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.period
        high = data['high'].astype(float).iloc[-n:].to_numpy()
        low = data['low'].astype(float).iloc[-n:].to_numpy()
        c_now = float(data['close'].iloc[-1])
        c_prev = float(data['close'].iloc[-2])
        if np.isnan(high).any() or np.isnan(low).any() or np.isnan(c_now) or np.isnan(c_prev):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        H = float(high.max())
        L = float(low.min())
        rng = H - L
        fall = max(0.0, c_prev - c_now)
        if rng == 0:
            self._raw_value = 0.0
        else:
            self._raw_value = float(fall / rng)
        self.confidence = 1.0
        self.debug_info = {'fall': fall, 'range_high': H, 'range_low': L}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period


class CloseBelowHighExcessOverUsualComponent(SubStrategyComponent):
    """
    The day's distance from high to close, in mean bar ranges, against its own usual level:

        B(i) = mean(high[j] - low[j], j = i-base_period+1 .. i)      (bar i included)
        P(i) = (high[i] - close[i]) / B(i)                            (0.0 when B(i) = 0)
        raw_value = P(t) / mean(P(t-usual_period) .. P(t-1)) - 1      (bar t excluded from the usual level)

    Range: -1 and up, unbounded above, signed. 0 when P(t) equals its prior mean. Positive and growing as the
    close sits further under a wide high. -1 with the close at the high.
    Warm-up: usual_period + base_period rows, bar t included.

    NaN: a NaN high, low or close among the rows read gives NaN. A prior mean of P not above 0 gives NaN (never on
    real bars). A zero mean range gives P = 0.0 (never on real bars).
    Building raises for base_period or usual_period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the high and low of the last usual_period + base_period rows and the close
    of the last usual_period + 1 rows, all up to and including bar t (the last row of data).
    """

    def __init__(self, name="CloseBelowHighExcess", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_ge1(key, default):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"CloseBelowHighExcessOverUsualComponent: {key} must be an integer >= 1, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"CloseBelowHighExcessOverUsualComponent: {key} must be an integer >= 1, got {v!r}")
            if iv != v or iv < 1:
                raise ValueError(f"CloseBelowHighExcessOverUsualComponent: {key} must be an integer >= 1, got {v!r}")
            return iv

        self.base_period = _int_ge1("base_period", 20)
        self.usual_period = _int_ge1("usual_period", 60)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        bp = self.base_period
        up = self.usual_period
        h = data['high'].astype(float).to_numpy()[-n:]
        l = data['low'].astype(float).to_numpy()[-n:]
        c = data['close'].astype(float).to_numpy()[-n:]
        if np.isnan(h).any() or np.isnan(l).any() or np.isnan(c[bp - 1:]).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = h - l
        p = np.empty(up + 1)
        for m, k in enumerate(range(bp - 1, n)):
            b = float(np.mean(r[k - bp + 1:k + 1]))
            p[m] = (h[k] - c[k]) / b if b != 0 else 0.0
        usual = float(np.mean(p[:up]))
        if not usual > 0:
            self._raw_value = float("nan")
        else:
            self._raw_value = float(p[up] / usual - 1.0)
        self.confidence = 1.0
        self.debug_info = {'p_today': float(p[up]), 'p_usual': usual}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.usual_period + self.base_period


class PriorLowRetestVolumeShrinkComponent(SubStrategyComponent):
    """
    Volume shrink on a retest of the prior low, weighted by the nearness of the close to that low:

        L = min(low[t-period] .. low[t-1])               (bar t excluded)
        j = the bar of that minimum (the most recent one on a tie)
        shrink = max(0, ln(volume[j] / volume[t]))
        near   = 1 / (1 + abs(close[t] - L) / L x 100)
        raw_value = shrink x near   when close[t] >= L x (1 - band / 100)
        raw_value = 0.0             otherwise

    Range: 0 and up, unbounded above, never negative; no direction. It is 0 when bar t trades at or above the low
    day's volume, or when the close sits more than band percent below L. near is above 0 and up to 1 (1 at L).
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN low in the window, or a NaN close[t], volume[t] or volume[j], gives NaN, whatever the gate. An L,
    volume[j] or volume[t] not above 0 gives NaN (never on real bars).
    Building the component raises for a period that is not an integer >= 1, or a band that is not a finite number >= 0.

    WHY THIS CANNOT LEAK: it reads the low of bars t-period .. t-1, the close and volume of bar t and the volume of
    bar j (inside t-period .. t-1), all rows up to and including bar t, the last row of data.
    """

    def __init__(self, name="PriorLowRetestVolumeShrink", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 30)
        if isinstance(p, bool):
            raise ValueError(f"PriorLowRetestVolumeShrinkComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"PriorLowRetestVolumeShrinkComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"PriorLowRetestVolumeShrinkComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        b = self.parameters.get("band", 2.0)
        try:
            b_f = float(b)
        except (TypeError, ValueError):
            raise ValueError(f"PriorLowRetestVolumeShrinkComponent: band must be a finite number >= 0, got {b!r}")
        if isinstance(b, bool) or not np.isfinite(b_f) or b_f < 0:
            raise ValueError(f"PriorLowRetestVolumeShrinkComponent: band must be a finite number >= 0, got {b!r}")
        self.band = b_f
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.period
        low = data['low'].astype(float).to_numpy()
        close = data['close'].astype(float).to_numpy()
        vol = data['volume'].astype(float).to_numpy()
        window = low[-n - 1:-1]
        c = float(close[-1])
        vt = float(vol[-1])
        if np.isnan(window).any() or np.isnan(c) or np.isnan(vt):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        L = float(np.min(window))
        k = n - 1 - int(np.argmin(window[::-1]))  # most recent bar on a tie
        vj = float(vol[-n - 1 + k])
        if np.isnan(vj) or not L > 0 or not vj > 0 or not vt > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        if c < L * (1.0 - self.band / 100.0):
            value = 0.0
            shrink = float("nan")
            near = 0.0
        else:
            shrink = max(0.0, float(np.log(vj / vt)))
            near = 1.0 / (1.0 + abs(c - L) / L * 100.0)
            value = shrink * near
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'prior_low': L, 'low_bar_offset': n - k, 'low_volume': vj, 'volume': vt,
                           'shrink': shrink, 'nearness': near}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1


class PriorLowBarVolumeRatioComponent(SubStrategyComponent):
    """
    Volume of the bar that made the prior low, against that bar's own usual volume:

        L = min(low[t-period] .. low[t-1])                 (bar t excluded)
        j = the bar of L in that window (the most recent one on a tie)
        raw_value = volume[j] / mean(volume[j-volume_period] .. volume[j-1])   (base excludes bar j)

    Range & sign: above 0 on real bars, unbounded above (the base excludes volume[j]), never negative.
    It has no direction: it is 1 when the low-making bar traded its usual volume, and it grows as that bar
    traded heavier.
    Warm-up: period + volume_period + 1 rows, bar t included. j can be as early as t-period, and its base then
    starts at t-period-volume_period.
    NaN: a NaN low in the window gives NaN. A NaN volume at j or in its base gives NaN. A base mean not above 0
    gives NaN (never on real bars).

    WHY THIS CANNOT LEAK: it reads low[t-period .. t-1] and volume[j-volume_period .. j], with j <= t-1. Every row
    it reads is at or before bar t (the last row of data), and each value is known at its bar's close.
    """

    def __init__(self, name="PriorLowBarVolumeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 30)
        vp = self.parameters.get("volume_period", 30)
        for label, val in (("period", p), ("volume_period", vp)):
            if isinstance(val, bool):
                raise ValueError(f"PriorLowBarVolumeRatioComponent: {label} must be an integer >= 1, got {val!r}")
            try:
                iv = int(val)
            except (TypeError, ValueError):
                raise ValueError(f"PriorLowBarVolumeRatioComponent: {label} must be an integer >= 1, got {val!r}")
            if iv != val or iv < 1:
                raise ValueError(f"PriorLowBarVolumeRatioComponent: {label} must be an integer >= 1, got {val!r}")
        self.period = int(p)
        self.volume_period = int(vp)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        lows = data['low'].astype(float).to_numpy()
        vols = data['volume'].astype(float).to_numpy()
        t = len(lows) - 1
        start = t - self.period
        win = lows[start:t]
        if np.isnan(win).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        m = win.min()
        idx = int(np.where(win == m)[0][-1])
        j = start + idx
        vj = vols[j]
        base = vols[j - self.volume_period:j]
        if np.isnan(vj) or np.isnan(base).any():
            self._raw_value = float("nan")
        else:
            den = float(base.mean())
            self._raw_value = float(vj / den) if den > 0 else float("nan")
        self.confidence = 1.0
        self.debug_info = {'low_bar_offset': t - j, 'prior_low': float(m), 'low_bar_volume': float(vj)}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.volume_period + 1


class PriorLowVolumeRatioRetestNearnessComponent(SubStrategyComponent):
    """
    The heaviness of the prior low's volume, weighted by the close's nearness to that low, on every bar:

        L = min(low[t-period] .. low[t-1])            (bar t excluded)
        j = the bar of that minimum (the most recent one on a tie)
        H = volume[j] / mean(volume[j-volume_period+1 .. j])   (bar j included in its base)
        D = abs(close[t] - L) / L x 100
        raw_value = H x 1 / (1 + D)   when close[t] >= L x (1 - band / 100)
        raw_value = 0.0               otherwise

    Range and sign: 0 to volume_period, never negative, no direction. H is above 0 and at most volume_period
    (the mean includes volume[j]). The weight is above 0 and up to 1, and is 1 with the close at L.
    Warm-up: period + volume_period rows, bar t included (j can be t-period, whose base starts at
    t-period-volume_period+1).
    NaN: a NaN low in the window, a NaN close[t] or a NaN volume in the base gives NaN, whatever the gate.
    An L not above 0 or a base mean not above 0 gives NaN (never on real bars).

    WHY THIS CANNOT LEAK: it reads the lows of bars t-period .. t-1, the close of bar t (the last row of data)
    and the volumes of bars j-volume_period+1 .. j with j <= t-1; every row read is at or before bar t.
    """

    @staticmethod
    def _int_at_least_one(value, label):
        if isinstance(value, bool):
            raise ValueError(f"PriorLowVolumeRatioRetestNearnessComponent: {label} must be an integer >= 1, got {value!r}")
        try:
            iv = int(value)
        except (TypeError, ValueError):
            raise ValueError(f"PriorLowVolumeRatioRetestNearnessComponent: {label} must be an integer >= 1, got {value!r}")
        if iv != value or iv < 1:
            raise ValueError(f"PriorLowVolumeRatioRetestNearnessComponent: {label} must be an integer >= 1, got {value!r}")
        return iv

    def __init__(self, name="PriorLowVolumeRatioRetestNearness", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = self._int_at_least_one(self.parameters.get("period", 30), "period")
        self.volume_period = self._int_at_least_one(self.parameters.get("volume_period", 20), "volume_period")
        band = self.parameters.get("band", 2.0)
        if isinstance(band, bool):
            raise ValueError(f"PriorLowVolumeRatioRetestNearnessComponent: band must be a finite number >= 0, got {band!r}")
        try:
            band_f = float(band)
        except (TypeError, ValueError):
            raise ValueError(f"PriorLowVolumeRatioRetestNearnessComponent: band must be a finite number >= 0, got {band!r}")
        if not np.isfinite(band_f) or band_f < 0:
            raise ValueError(f"PriorLowVolumeRatioRetestNearnessComponent: band must be a finite number >= 0, got {band!r}")
        self.band = band_f
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        low = data['low'].astype(float).to_numpy()
        vol = data['volume'].astype(float).to_numpy()
        close_t = float(data['close'].astype(float).iloc[-1])
        start = n - 1 - self.period
        window = low[start:n - 1]
        if np.isnan(window).any() or np.isnan(close_t):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        level = float(window.min())
        pos = int(np.flatnonzero(window == level)[-1])
        j = start + pos
        base = vol[j - self.volume_period + 1:j + 1]
        if np.isnan(base).any() or not level > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        mean_base = float(base.mean())
        if not mean_base > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        heaviness = float(vol[j]) / mean_base
        dist = abs(close_t - level) / level * 100.0
        if close_t >= level * (1.0 - self.band / 100.0):
            self._raw_value = float(heaviness / (1.0 + dist))
        else:
            self._raw_value = 0.0
        self.confidence = 1.0
        self.debug_info = {'level': level, 'low_bar_offset': n - 1 - j, 'heaviness': heaviness,
                           'distance_pct': dist}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.volume_period


class CloseRankInWindowComponent(SubStrategyComponent):
    """
    Where today's close ranks among the closes before it, on every bar:

        W = close[t - period .. t - 1]                (bar t excluded, period closes)
        A = number of i in W with close[i] > close[t] (strictly above; ties are not above)
        raw_value = 1 - A / period

    Range: 0 to 1 in steps of 1/period, never negative. It is 0 when every prior close of the window was higher
    and 1 when none was (close[t] at or above all of them). It grows with a rise. It carries no sign of its own;
    it reads a level (the close's rank in its recent past).
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN close among the last period + 1 rows gives NaN. A missing `close` column raises.
    Building the component raises for a period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data, bar t (the last
    row) included; every close is known at its bar's close.
    """

    def __init__(self, name="Close rank in window", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 30)
        if isinstance(p, bool):
            raise ValueError(f"CloseRankInWindowComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"CloseRankInWindowComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"CloseRankInWindowComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        closes = data['close'].astype(float).iloc[-(self.period + 1):].to_numpy()
        if np.isnan(closes).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        current = closes[-1]
        prior = closes[:-1]
        above = int(np.sum(prior > current))
        self._raw_value = float(1.0 - above / self.period)
        self.confidence = 1.0
        self.debug_info = {'closes_above': above, 'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class ClimaxVolumeFadeComponent(SubStrategyComponent):
    """
    The fade of volume since a recent volume climax whose low has held, on every bar:

        for each candidate c in t-window .. t-1:
            r(c) = volume[c] / mean(volume[c-base_period .. c-1])     (the base excludes bar c)
        c = the candidate with the largest r(c), the most recent one on a tie
        gate = r(c) >= multiple  and  min(close[c+1 .. t]) >= low[c]
        raw_value = max(0, ln(volume[c] / mean(volume[c+1 .. t])))  when gate holds, else 0.0

    With the defaults (window 4, base_period 20, multiple 2.0) on 1d bars: a climax day 1 to 4 days ago, trading at
    least twice its prior 20-day mean volume, whose low no close has broken since. The output is the log of its
    volume over the mean volume since it, clipped at 0.
    Range: 0 and up, unbounded above, never negative; no direction. It grows as volume since the climax shrinks.
    Warm-up: window + base_period + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads volume[t-window-base_period .. t], close[t-window+1 .. t] and low[t-window .. t-1],
    all rows up to and including bar t (the last row of data); nothing after bar t.

    NaN: a NaN in any of those values gives NaN, whatever the gates. A base mean not above 0, a climax volume not above
    0 or a mean volume since the climax not above 0 gives NaN (never on real bars).
    Building the component raises for a window below 1, a base_period below 1, or a multiple that is not a finite
    number above 0.
    """

    def __init__(self, name="ClimaxVolumeFade", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 4))
        if self.window < 1:
            raise ValueError(f"ClimaxVolumeFadeComponent: window must be >= 1, got {self.window}")
        self.base_period = int(self.parameters.get("base_period", 20))
        if self.base_period < 1:
            raise ValueError(f"ClimaxVolumeFadeComponent: base_period must be >= 1, got {self.base_period}")
        try:
            mult = float(self.parameters.get("multiple", 2.0))
        except (TypeError, ValueError):
            raise ValueError("ClimaxVolumeFadeComponent: multiple must be a finite number above 0")
        if not np.isfinite(mult) or not mult > 0:
            raise ValueError(f"ClimaxVolumeFadeComponent: multiple must be a finite number above 0, got {mult}")
        self.multiple = mult
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vol = data['volume'].astype(float).to_numpy()
        close = data['close'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        w, b = self.window, self.base_period
        t = len(vol) - 1
        self.confidence = 1.0
        if (np.isnan(vol[t - w - b:t + 1]).any() or np.isnan(close[t - w + 1:t + 1]).any()
                or np.isnan(low[t - w:t]).any()):
            self._raw_value = float("nan")
            return
        best_r = -np.inf
        c = None
        for cand in range(t - w, t):
            m = float(vol[cand - b:cand].mean())
            if not m > 0:
                self._raw_value = float("nan")
                return
            r = float(vol[cand]) / m
            if r >= best_r:
                best_r = r
                c = cand
        held = float(close[c + 1:t + 1].min()) >= float(low[c])
        if best_r >= self.multiple and held:
            after = float(vol[c + 1:t + 1].mean())
            if not after > 0 or not vol[c] > 0:
                self._raw_value = float("nan")
                return
            self._raw_value = float(max(0.0, np.log(float(vol[c]) / after)))
        else:
            self._raw_value = 0.0
        self.debug_info = {'climax_bar_offset': t - c, 'climax_ratio': best_r, 'low_held': held}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self.base_period + 1


class LargestVolumeRatioInWindowComponent(SubStrategyComponent):
    """
    The largest volume multiple of the last `window` bars, each bar's volume against the mean of the
    `base_period` volumes before it:

        r(i) = volume[i] / mean(volume[i - base_period .. i - 1])     (the base excludes bar i)
        raw_value = max over i = t - window + 1 .. t of r(i)          (bar t included)

    With the defaults (window 5, base_period 20):
        max over i = t-4 .. t of volume[i] / mean(volume[i-20 .. i-1]).

    Range: above 0, unbounded above (each base excludes its own bar), never negative, no direction.
    It is 1 when the heaviest bar of the window trades exactly its prior mean volume, and it grows
    continuously with the largest volume multiple. The bar of the maximum (the most recent one on a tie)
    is reported in debug_info as `bars_ago`.
    Warm-up: window + base_period rows, bar t included.

    NaN: a NaN volume among the last window + base_period rows gives NaN. A base mean that is not
    above 0 also gives NaN (never on real bars). A missing `volume` column raises.
    Building the component raises for a window below 1 or a base_period below 1.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of the last window + base_period rows of
    data, that is bars t-window-base_period+1 .. t, and bar t is the last row it is given.
    """

    def __init__(self, name="Largest volume ratio in window", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 5))
        if self.window < 1:
            raise ValueError(f"LargestVolumeRatioInWindowComponent: window must be >= 1, got {self.window}")
        self.base_period = int(self.parameters.get("base_period", 20))
        if self.base_period < 1:
            raise ValueError(
                f"LargestVolumeRatioInWindowComponent: base_period must be >= 1, got {self.base_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        w = self.window
        b = self.base_period
        vol = data["volume"].astype(float).to_numpy()[-(w + b):]
        if np.isnan(vol).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        best = None
        best_k = None
        for k in range(w):
            i = b + k
            base_mean = float(np.mean(vol[i - b:i]))
            if not base_mean > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            r = float(vol[i] / base_mean)
            if best is None or r >= best:
                best = r
                best_k = k
        self._raw_value = float(best)
        self.confidence = 1.0
        self.debug_info = {"max_volume_ratio": best, "bars_ago": w - 1 - best_k}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self.base_period


class ClimaxLowHoldMarginComponent(SubStrategyComponent):
    """
    How far the lows since a climax-volume bar have held above that bar's low, on every bar:

        r(c) = volume[c] / mean(volume[c - base_period .. c - 1])      (each base excludes the candidate bar)
        j    = the bar c in t - window .. t - 1 with the largest r(c), the most recent one on a tie
        M    = min(low[j + 1 .. t])                                       (bar t included)
        d    = max(0, M - low[j]) / low[j]
        base = "percent" (default):  raw_value = d x 100
        base = "usual_moves":        raw_value = d / m,  m = mean(abs(close[i] / close[i-1] - 1)), i = t-vol_window+1 .. t
                                     (0 when m = 0)

    Range: 0 and up, unbounded above, never negative. It is 0 as soon as any low since the climax reaches or
    breaks low[j]. It grows as the lowest low since the climax sits further above the climax low.
    Warm-up: window + base_period + 1 rows ("percent"); max(that, vol_window + 1) with "usual_moves".
    NaN: a NaN volume in bars t-window-base_period .. t-1, a NaN low in bars j .. t, or (with "usual_moves") a NaN
    close in the last vol_window + 1 rows gives NaN. A base mean volume not above 0, a low[j] not above 0, or a
    close not above 0 among those read also gives NaN (never on real bars).

    WHY THIS CANNOT LEAK: it reads volume of bars t-window-base_period .. t-1, low of bars j .. t (j < t) and close
    of the last vol_window + 1 rows, all at or before bar t, the last row of data.
    """

    def __init__(self, name="ClimaxLowHoldMargin", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 4))
        if self.window < 1:
            raise ValueError(f"ClimaxLowHoldMarginComponent: window must be >= 1, got {self.window}")
        self.base_period = int(self.parameters.get("base_period", 20))
        if self.base_period < 1:
            raise ValueError(f"ClimaxLowHoldMarginComponent: base_period must be >= 1, got {self.base_period}")
        self.base = self.parameters.get("base", "percent")
        if self.base not in ("percent", "usual_moves"):
            raise ValueError(f"ClimaxLowHoldMarginComponent: base must be 'percent' or 'usual_moves', got {self.base!r}")
        self.vol_window = int(self.parameters.get("vol_window", 20))
        if self.vol_window < 1:
            raise ValueError(f"ClimaxLowHoldMarginComponent: vol_window must be >= 1, got {self.vol_window}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vol = data['volume'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        n = len(vol)
        t = n - 1
        K, B = self.window, self.base_period
        vwin = vol[t - K - B:t]
        if np.isnan(vwin).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        best_c, best_r = None, None
        for c in range(t - K, t):
            mean_b = float(np.mean(vol[c - B:c]))
            if not mean_b > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            r = float(vol[c]) / mean_b
            if best_r is None or r >= best_r:
                best_c, best_r = c, r
        j = best_c
        lows = low[j:t + 1]
        if np.isnan(lows).any() or not low[j] > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        lj = float(low[j])
        m_low = float(np.min(low[j + 1:t + 1]))
        d = max(0.0, m_low - lj) / lj
        if self.base == "percent":
            value = d * 100.0
        else:
            closes = data['close'].astype(float).to_numpy()[n - self.vol_window - 1:]
            if np.isnan(closes).any() or not (closes > 0).all():
                value = float("nan")
            else:
                m = float(np.mean(np.abs(closes[1:] / closes[:-1] - 1.0)))
                value = 0.0 if m == 0 else d / m
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'climax_bars_ago': t - j, 'climax_ratio': best_r, 'climax_low': lj, 'min_low_since': m_low}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        req = self.window + self.base_period + 1
        if self.base == "usual_moves":
            req = max(req, self.vol_window + 1)
        return req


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


class BarsSinceLowComponent(SubStrategyComponent):
    """
    Bars since the window's extreme, on every bar:

        X = low[i] (source "low", default), high[i] (source "high") or close[i] (source "close")
        window = X[t - period + 1 .. t]                                   (bar t included)
        extreme "low" (default): j = the bar of the lowest X of the window
        extreme "high":          j = the bar of the highest X of the window
        (on a tie, j is the most recent such bar)
        k = t - j                                                         (k = 0 when bar t holds the extreme)
        form "countdown" (default): raw_value = max(0, max_bars - k)
        form "age":                 raw_value = max(0, k - max_bars)

    With period 60, max_bars 3, source "close", extreme "high" and form "age", the output is max(0, t - j - 3),
    where j is the most recent highest of the last 60 closes.
    extreme "low" with form "countdown" (the defaults) gives the original output, unchanged, with every source.
    Range: "countdown" is min(max_bars, max(0, max_bars - period + 1)) to max_bars. "age" is 0 to
    max(0, period - 1 - max_bars). Both are integers, never negative, with no direction.
    Warm-up: period rows, bar t included.
    NaN: a NaN X in the window gives NaN.
    Building the component raises for a period or max_bars that is not an integer >= 1, a source other than
    "low", "high" or "close", source "low" with extreme "high", source "high" with extreme "low", an extreme
    other than "low" or "high", or a form other than "countdown" or "age".

    WHY THIS CANNOT LEAK: it reads only the column of `source` over the last period rows of data, up to and
    including bar t (the last row); each value is known at its bar's close.
    """

    def __init__(self, name="BarsSinceLow", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_at_least_one(key, default):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"BarsSinceLowComponent: {key} must be an integer >= 1, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"BarsSinceLowComponent: {key} must be an integer >= 1, got {v!r}")
            if iv != v or iv < 1:
                raise ValueError(f"BarsSinceLowComponent: {key} must be an integer >= 1, got {v!r}")
            return iv

        self.period = _int_at_least_one("period", 30)
        self.max_bars = _int_at_least_one("max_bars", 30)
        self.source = self.parameters.get("source", "low")
        if self.source not in ("low", "high", "close"):
            raise ValueError(
                f"BarsSinceLowComponent: source must be 'low', 'high' or 'close', got {self.source!r}")
        self.extreme = self.parameters.get("extreme", "low")
        if self.extreme not in ("low", "high"):
            raise ValueError(f"BarsSinceLowComponent: extreme must be 'low' or 'high', got {self.extreme!r}")
        if self.source == "low" and self.extreme == "high":
            raise ValueError("BarsSinceLowComponent: source 'low' cannot be used with extreme 'high'")
        if self.source == "high" and self.extreme == "low":
            raise ValueError("BarsSinceLowComponent: source 'high' cannot be used with extreme 'low'")
        self.form = self.parameters.get("form", "countdown")
        if self.form not in ("countdown", "age"):
            raise ValueError(f"BarsSinceLowComponent: form must be 'countdown' or 'age', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        x = data[self.source].astype(float).iloc[-self.period:].to_numpy()
        if np.isnan(x).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {'bars_since': float("nan")}
            return
        target = x.min() if self.extreme == "low" else x.max()
        idx = int(np.flatnonzero(x == target)[-1])
        k = (self.period - 1) - idx
        if self.form == "age":
            value = max(0, k - self.max_bars)
        else:
            value = max(0, self.max_bars - k)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'bars_since': k, 'extreme_value': float(target), 'extreme': self.extreme,
                           'form': self.form}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period


class RecoverySpeedAfterSharpFallComponent(SubStrategyComponent):
    """
    Speed of the recovery after the most recent sharp one-bar fall, on every bar:

        r[j] = close[j] / close[j-1] - 1
        s(i) = std (ddof 1) of r[i-vol_period] .. r[i-1]   (the prior returns, bar i's own excluded)
        i    = the most recent bar in t-period+1 .. t with s(i) > 0 and r[i] <= -k x s(i)
        d    = t - i
        raw_value = (-r[i] / s(i)) / d   when such an i exists, d >= 1 and close[t] >= close[i-1]
        raw_value = 0.0                  otherwise (no sharp fall, i = t, or the close still under close[i-1])

    Range: 0 and up, unbounded above, never negative; no direction. When non-zero it is at least k / (period - 1).
    It grows with the fall's depth in usual moves and as the bars taken to regain close[i-1] get fewer.
    Warm-up: period + vol_period + 1 rows, bar t included.
    NaN: a NaN close in the last period + vol_period + 1 rows gives NaN; a close not above 0 there gives NaN
    (never on real bars).
    Building the component raises for period < 2, vol_period < 2, or k not a finite number above 0.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + vol_period + 1 rows of data, the
    last of which is bar t; no later row exists in data.
    """

    def __init__(self, name="RecoverySpeedAfterSharpFall", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 10))
        if self.period < 2:
            raise ValueError(f"RecoverySpeedAfterSharpFallComponent: period must be >= 2, got {self.period}")
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"RecoverySpeedAfterSharpFallComponent: vol_period must be >= 2, got {self.vol_period}")
        try:
            self.k = float(self.parameters.get("k", 2.0))
        except (TypeError, ValueError):
            raise ValueError("RecoverySpeedAfterSharpFallComponent: k must be a finite number above 0")
        if not np.isfinite(self.k) or not self.k > 0:
            raise ValueError(f"RecoverySpeedAfterSharpFallComponent: k must be a finite number above 0, got {self.k}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        w = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-w:]
        if np.isnan(c).any() or (c <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = c[1:] / c[:-1] - 1.0
        n = len(r)
        value = 0.0
        found = None
        for m in range(n - 1, n - 1 - self.period, -1):
            prior = r[m - self.vol_period:m]
            s = float(np.std(prior, ddof=1))
            if s > 0 and r[m] <= -self.k * s:
                found = m
                d = n - 1 - m
                if d >= 1 and c[-1] >= c[m]:
                    value = float((-r[m] / s) / d)
                self.debug_info = {'bars_since_fall': d, 'fall_depth_usual_moves': float(-r[m] / s),
                                   'pre_fall_close': float(c[m])}
                break
        if found is None:
            self.debug_info = {'bars_since_fall': None}
        self._raw_value = value
        self.confidence = 1.0

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + self.vol_period + 1


class RangeInUsualMovesTimesHighProximityComponent(SubStrategyComponent):
    """
    The day's range in usual one-bar moves, weighted by the close's nearness to its recent closing high:

        s  = std (ddof 1) of r[j] = close[j] / close[j-1] - 1, j = t-vol_period+1 .. t   (bar t's return included)
        H  = max(close[t-period+1 .. t])                                                 (bar t included)
        D  = (H - close[t]) / H x 100
        raw_value = (high[t] - low[t]) / close[t] / s x 1 / (1 + D)
        raw_value = 0.0 when s = 0 (a flat return window, never on real bars)

    Range & sign: 0 and up, unbounded above, never negative on real bars, no direction. The proximity weight
    1 / (1 + D) is above 0 and up to 1, and it is 1 when close[t] is the window's highest close.
    Graded: it grows continuously with the day's range in usual moves and as the close nears H.
    Warm-up: max(vol_period + 1, period) rows, bar t included (21 at the defaults).
    NaN: a NaN high[t], low[t] or a NaN close among the rows read gives NaN. A close not above 0 among the return
    bases or at bar t, or an H not above 0, gives NaN (never on real bars).
    Building the component raises for a vol_period below 2 or a period below 1.

    WHY THIS CANNOT LEAK: it reads high[t], low[t] and the closes of the last max(vol_period + 1, period) rows,
    all at or before bar t (the last row of data); no later row is read.
    """

    def __init__(self, name="RangeInUsualMovesNearHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.vol_period = int(self.parameters.get("vol_period", 20))
        if self.vol_period < 2:
            raise ValueError(
                f"RangeInUsualMovesTimesHighProximityComponent: vol_period must be >= 2, got {self.vol_period}")
        self.period = int(self.parameters.get("period", 20))
        if self.period < 1:
            raise ValueError(
                f"RangeInUsualMovesTimesHighProximityComponent: period must be >= 1, got {self.period}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float).to_numpy()
        hi = float(data['high'].astype(float).iloc[-1])
        lo = float(data['low'].astype(float).iloc[-1])
        n = self.get_required_periods()
        window = close[-n:]
        if np.isnan(window).any() or np.isnan(hi) or np.isnan(lo):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rc = close[-(self.vol_period + 1):]
        bases = rc[:-1]
        ct = float(close[-1])
        if (bases <= 0).any() or not ct > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rets = rc[1:] / rc[:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        H = float(np.max(close[-self.period:]))
        if not H > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        D = (H - ct) / H * 100.0
        prox = 1.0 / (1.0 + D)
        if s == 0:
            value = 0.0
        else:
            value = (hi - lo) / ct / s * prox
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'range_in_usual_moves': ((hi - lo) / ct / s) if s != 0 else 0.0,
                           'std': s, 'closing_high': H, 'distance_pct': D, 'proximity': prox}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.vol_period + 1, self.period)


class ClearedPeakAgeComponent(SubStrategyComponent):
    """
    The age of a prior closing peak, read on the bar whose close clears it:

        H = max(close[t-period] .. close[t-1])      (bar t excluded)
        j = the bar of H (the most recent one on a tie)
        age = "between" (default): raw_value = t - 1 - j   when close[t] > H, else 0
        age = "since":             raw_value = t - j       when close[t] > H, else 0

    With period 90 and age "since": t - j when close[t] > max(close[t-90 .. t-1]), else 0.
    Range: "between" 0 .. period - 1, "since" 0 or 1 .. period; integers, never negative, no direction.
    "between" (the default) is the original output, unchanged. "since" counts from the peak's own bar,
    so a clear of a peak set on bar t-1 reads 1 instead of 0.
    A clear needs a strictly higher close; a tie is not one. The value jumps from 0 to the age where
    close[t] crosses H, so it belongs in regime rules.
    Warm-up: period + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data, bar t
    (the last row) included; no row after t exists in what it is given.

    NaN: a NaN close among the last period + 1 rows gives NaN, whatever the gate.
    Building the component raises for a period that is not an integer >= 1, or an age other than
    "between" or "since".
    """

    def __init__(self, name="Cleared peak age", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 60)
        if isinstance(p, bool):
            raise ValueError(f"ClearedPeakAgeComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"ClearedPeakAgeComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"ClearedPeakAgeComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self.age = self.parameters.get("age", "between")
        if self.age not in ("between", "since"):
            raise ValueError(f"ClearedPeakAgeComponent: age must be 'between' or 'since', got {self.age!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        closes = data["close"].astype(float).to_numpy()[-(self.period + 1):]
        if np.isnan(closes).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        window = closes[:-1]
        c = float(closes[-1])
        h = float(np.max(window))
        idx = int(np.flatnonzero(window == h)[-1])
        # window[0] is bar t-period, window[idx] is bar j = t-period+idx
        bars_between = (self.period - 1) - idx      # t - 1 - j
        if c > h:
            value = bars_between + (1 if self.age == "since" else 0)
        else:
            value = 0
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"prior_high": h, "peak_bars_ago": bars_between + 1, "cleared": bool(c > h),
                           "age": self.age}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class VolatilityScaledReturnZScoreComponent(SubStrategyComponent):
    """
    z-score of the volatility-scaled return against its own recent values, on every bar:

        r[j] = close[j] / close[j-1] - 1
        s(i) = std (ddof 1) of r[j], j = i-vol_period+1 .. i
        x(i) = (close[i] / close[i-period] - 1) / (s(i) x sqrt(period)); x(i) = 0 when s(i) = 0
        X    = x(t-z_window+1) .. x(t)
        raw_value = (x(t) - mean(X)) / std(X, ddof 1); 0 when std(X) = 0

    x(i) is VolatilityScaledReturnComponent (period, vol_period) on bar i.
    At the defaults (20, 20, 60): the swing-scaled 20-bar return against its mean over bars t-59 .. t.
    Range and sign: signed, abs at most (z_window - 1) / sqrt(z_window) (7.62 at the defaults), because
    x(t) lies in its own window. Positive as the scaled return rises above its window mean.
    Warm-up: z_window + max(period, vol_period) rows (80), bar t included.
    NaN: a NaN close, or a close not above 0, among the rows read gives NaN.
    Building the component raises for period < 1, vol_period < 2 or z_window < 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last z_window + max(period, vol_period)
    rows of data, which end at bar t (the last row); no later row exists in the data it is given.
    """

    def __init__(self, name="VolScaledReturnZ", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        self.vol_period = int(self.parameters.get("vol_period", 20))
        self.z_window = int(self.parameters.get("z_window", 60))
        if self.period < 1:
            raise ValueError(f"VolatilityScaledReturnZScoreComponent: period must be >= 1, got {self.period}")
        if self.vol_period < 2:
            raise ValueError(f"VolatilityScaledReturnZScoreComponent: vol_period must be >= 2, got {self.vol_period}")
        if self.z_window < 2:
            raise ValueError(f"VolatilityScaledReturnZScoreComponent: z_window must be >= 2, got {self.z_window}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        w = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(w).any() or not (w > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = len(w) - 1
        root = float(np.sqrt(self.period))
        xs = []
        for k in range(self.z_window):
            i = t - self.z_window + 1 + k
            ret = w[i] / w[i - self.period] - 1.0
            r = w[i - self.vol_period + 1:i + 1] / w[i - self.vol_period:i] - 1.0
            s = float(np.std(r, ddof=1))
            xs.append(0.0 if s == 0 else float(ret / (s * root)))
        xs = np.array(xs, dtype=float)
        m = float(np.mean(xs))
        sd = float(np.std(xs, ddof=1))
        self._raw_value = 0.0 if sd == 0 else float((xs[-1] - m) / sd)
        self.confidence = 1.0
        self.debug_info = {"x_t": float(xs[-1]), "x_mean": m, "x_std": sd}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.z_window + max(self.period, self.vol_period)


class RiseTimesBelowAverageRunYouthComponent(SubStrategyComponent):
    """
    A rise weighted by the youth of the close's run under its simple moving average, on every bar:

        R = close[t] / close[t - rise_period] - 1
        n = number of consecutive bars i ending at t (bar t included) with
            close[i] < mean(close[i - ma_period + 1 .. i]), capped at max_bars
        form = "rise" (default): max(0, R) x 100 x 1 / (1 + n - min_run) when n >= min_run, else 0
        form = "signed":         R x 100 x 1 / (1 + max(0, n - min_run))

    Range and sign:
    - "rise": 0 and up, never negative. It is 0 when R <= 0 or when n < min_run.
    - "signed": -100 and up, signed like R. Its weight is 1 while n <= min_run and shrinks smoothly toward
      1 / (1 + max_bars - min_run) as the run ages past min_run.
    - Both grow with a rise.
    - A tie close = SMA counts as not below and ends the run.

    Warm-up: max(ma_period + max_bars - 1, rise_period + 1) rows, bar t included.

    NaN: a NaN close among the warm-up rows gives NaN, and so does a close not above 0 there.

    Building raises for rise_period < 1, ma_period < 2, min_run < 1, max_bars < min_run, or a form other than
    "rise" or "signed". form "rise" is the original output, unchanged.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(ma_period + max_bars - 1,
    rise_period + 1) rows of data, ending at bar t (the last row); each SMA ends at its own bar i <= t.
    """

    def __init__(self, name="RiseTimesBelowAverageRunYouth", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.rise_period = int(self.parameters.get("rise_period", 5))
        self.ma_period = int(self.parameters.get("ma_period", 200))
        self.min_run = int(self.parameters.get("min_run", 20))
        self.max_bars = int(self.parameters.get("max_bars", 365))
        self.form = self.parameters.get("form", "rise")
        if self.rise_period < 1:
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: rise_period must be >= 1, got {self.rise_period}")
        if self.ma_period < 2:
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: ma_period must be >= 2, got {self.ma_period}")
        if self.min_run < 1:
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: min_run must be >= 1, got {self.min_run}")
        if self.max_bars < self.min_run:
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: max_bars must be >= min_run, got {self.max_bars}")
        if self.form not in ("rise", "signed"):
            raise ValueError(f"RiseTimesBelowAverageRunYouthComponent: form must be 'rise' or 'signed', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        w = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-w:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        L = len(c)
        m = self.ma_period
        n = 0
        for k in range(self.max_bars):
            i = L - 1 - k
            sma = float(c[i - m + 1:i + 1].mean())
            if c[i] < sma:
                n += 1
            else:
                break
        R = float(c[-1] / c[-1 - self.rise_period] - 1.0)
        if self.form == "rise":
            if n < self.min_run:
                val = 0.0
            else:
                val = max(0.0, R) * 100.0 / (1.0 + n - self.min_run)
        else:
            val = R * 100.0 / (1.0 + max(0, n - self.min_run))
        self._raw_value = float(val)
        self.confidence = 1.0
        self.debug_info = {"return": R, "run_below_sma": n, "form": self.form}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return max(self.ma_period + self.max_bars - 1, self.rise_period + 1)


class EfficiencyWeightedReturnComponent(SubStrategyComponent):
    """
    The period-bar return weighted by how straight its path was, on every bar:

        R  = close[t] / close[t - period] - 1
        ER = abs(close[t] - close[t - period]) / sum(abs(close[j] - close[j - 1]), j = t - period + 1 .. t)
             (ER = 0 when that sum is 0)
        raw_value = R x ER

    Range and sign: -1 and up, unbounded above, signed like the period-bar return. Its size is at most abs(R):
    equal to it for a straight-line path, near 0 for a choppy one, and 0 for a flat move. Units: simple return
    (fraction) x efficiency ratio (0 to 1). Graded and continuous in the closes.
    Warm-up: period + 1 rows, bar t included.

    NaN: a NaN close among the last period + 1 rows gives NaN. A close[t - period] not above 0 gives NaN (never
    seen on real bars). A path sum of 0 gives 0.0, because the net move is then 0 too.
    Building the component raises for a period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last period + 1 rows of data, bar t (the last
    row) included. A bar's close is known at that bar's close.
    """

    def __init__(self, name="EfficiencyWeightedReturn", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 28)
        if isinstance(p, bool):
            raise ValueError(f"EfficiencyWeightedReturnComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"EfficiencyWeightedReturnComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"EfficiencyWeightedReturnComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data["close"].astype(float).to_numpy()[-(self.period + 1):]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        base = c[0]
        last = c[-1]
        if not base > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = last / base - 1.0
        path = float(np.sum(np.abs(np.diff(c))))
        er = abs(last - base) / path if path > 0 else 0.0
        self._raw_value = float(r * er)
        self.confidence = 1.0
        self.debug_info = {"return": float(r), "efficiency_ratio": float(er), "path": path}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class DaysToMonthEndComponent(SubStrategyComponent):
    """
    Days from the coming bar's start to the next first day of a month, on every bar:

        c = timestamp[t] + (timestamp[t] - timestamp[t-1])        (the coming bar's start, UTC)
        d = the UTC calendar date of c
        F = d if d is the 1st of its month, else the 1st of the month after d's month
        raw_value = (F - d) in days

    Range: integers 0 to 30, never negative, no direction. It reads 0 when the coming bar starts on a month's first
    day (on 1d bars: bar t is the month's last day), 1 the day before, and up to 30 (coming bar on the 2nd of a 31-day
    month). It falls by one each day toward the turn of the month.
    Warm-up: 2 rows (bar t and bar t-1).
    NaN: a NaN/NaT timestamp on bar t or t-1 gives NaN; a spacing not above 0 gives NaN (never on real bars).
    Naive timestamps are read as UTC; numeric timestamps are read as epoch seconds, ms, us or ns by size.

    WHY THIS CANNOT LEAK: it reads only the `timestamp` column of bar t and bar t-1 (the last two rows of data); the
    coming bar's start is bar t's timestamp plus one bar's spacing, known at bar t's close.
    """

    def __init__(self, name="DaysToMonthEnd", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self._raw_value = 0.0

    @staticmethod
    def _to_utc_seconds(x):
        if x is None:
            return float("nan")
        try:
            if pd.isna(x):
                return float("nan")
        except (TypeError, ValueError):
            pass
        if isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, (bool, np.bool_)):
            v = float(x)
            a = abs(v)
            if a < 1e11:
                return v
            if a < 1e14:
                return v / 1e3
            if a < 1e17:
                return v / 1e6
            return v / 1e9
        ts = pd.Timestamp(x)
        if ts is pd.NaT:
            return float("nan")
        if ts.tzinfo is None:
            ts = ts.tz_localize("UTC")
        else:
            ts = ts.tz_convert("UTC")
        return ts.value / 1e9

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        ts = data["timestamp"]
        t1 = self._to_utc_seconds(ts.iloc[-1])
        t0 = self._to_utc_seconds(ts.iloc[-2])
        if np.isnan(t1) or np.isnan(t0) or not (t1 - t0) > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        c = round(t1 + (t1 - t0), 6)
        day_index = int(np.floor(c / 86400.0))
        d = pd.Timestamp(day_index * 86400, unit="s")
        if d.day == 1:
            days = 0
        else:
            if d.month == 12:
                f = pd.Timestamp(year=d.year + 1, month=1, day=1)
            else:
                f = pd.Timestamp(year=d.year, month=d.month + 1, day=1)
            days = int((f - d).days)
        self._raw_value = float(days)
        self.confidence = 1.0
        self.debug_info = {"coming_bar_date": str(d.date()), "days_to_month_turn": days}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return 2


class SameWeekdayVolumeRatioComponent(SubStrategyComponent):
    """
    Volume against its usual level on the same weekday, on every bar:

        base = volume[t - k*step] for k = 1 .. weeks        (bar t excluded)
        raw_value = volume[t] / mean(base)

    With step 7 on daily bars each base bar falls on bar t's weekday; at the defaults (weeks 12, step 7)
    the base is the 12 same-weekday volumes of the last 12 weeks.
    Range: 0 and up, unbounded above (the base excludes bar t), never negative, no direction; 1 when bar t
    trades its weekday's usual volume, growing as it trades heavier, 0 on a zero-volume bar.
    Warm-up: weeks * step + 1 rows, bar t included (85 at the defaults).
    NaN: a NaN volume among the weeks + 1 values read gives NaN; a base mean not above 0 gives NaN
    (weeks zero-volume base bars, never on real bars). A missing `volume` column raises.
    Building the component raises for weeks or step that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of bar t (the last row of data) and of bars
    t - step .. t - weeks*step, all at or before bar t; a bar's volume is known at that bar's close.
    """

    def __init__(self, name="SameWeekdayVolumeRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.weeks = self._int_param("weeks", 12)
        self.step = self._int_param("step", 7)
        self._raw_value = 0.0

    def _int_param(self, key, default):
        v = self.parameters.get(key, default)
        if isinstance(v, bool):
            raise ValueError(f"SameWeekdayVolumeRatioComponent: {key} must be an integer >= 1, got {v!r}")
        try:
            iv = int(v)
        except (TypeError, ValueError):
            raise ValueError(f"SameWeekdayVolumeRatioComponent: {key} must be an integer >= 1, got {v!r}")
        if iv != v or iv < 1:
            raise ValueError(f"SameWeekdayVolumeRatioComponent: {key} must be an integer >= 1, got {v!r}")
        return iv

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vol = data['volume'].astype(float).to_numpy()
        t = len(vol) - 1
        cur = float(vol[t])
        base = np.array([vol[t - k * self.step] for k in range(1, self.weeks + 1)], dtype=float)
        if np.isnan(cur) or np.isnan(base).any():
            self._raw_value = float("nan")
        else:
            den = float(base.mean())
            self._raw_value = float(cur / den) if den > 0 else float("nan")
        self.confidence = 1.0
        self.debug_info = {'volume': cur, 'same_weekday_mean': float(np.mean(base)),
                           'weeks': self.weeks, 'step': self.step}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.weeks * self.step + 1


class DayOfMonthComponent(SubStrategyComponent):
    """
    The UTC calendar day of the month of the current bar:

        raw_value = d, the day (1 to 31) of timestamp[t] read in UTC

    Range: integers 1 to 31, never negative, no direction. It rises by one each day and returns to 1 when a month
    starts. A rule `between` 0.5 and 1.5 selects the bars dated the 1st of a month.
    Warm-up: 1 row (bar t).
    Timestamps: naive timestamps are read as UTC, aware ones are converted to UTC. Numeric timestamps are read as
    epoch seconds, ms, us or ns by their size (below 1e11 seconds, below 1e14 ms, below 1e17 us, else ns).
    NaN: a NaN, NaT or None timestamp on bar t gives NaN. A missing `timestamp` column raises.

    WHY THIS CANNOT LEAK: it reads only the `timestamp` of bar t, the last row of data, which is known at that
    bar's close; no other row and no later row is read.
    """

    def __init__(self, name="DayOfMonth", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self._raw_value = 0.0

    @staticmethod
    def _utc_day(ts):
        if ts is None:
            return float("nan")
        try:
            if pd.isna(ts):
                return float("nan")
        except (TypeError, ValueError):
            pass
        if isinstance(ts, (bool, np.bool_)):
            return float("nan")
        if isinstance(ts, (int, float, np.integer, np.floating)):
            v = float(ts)
            a = abs(v)
            if a < 1e11:
                unit = "s"
            elif a < 1e14:
                unit = "ms"
            elif a < 1e17:
                unit = "us"
            else:
                unit = "ns"
            stamp = pd.to_datetime(v, unit=unit, utc=True)
        else:
            stamp = pd.Timestamp(ts)
            if stamp is pd.NaT:
                return float("nan")
            if stamp.tzinfo is None:
                stamp = stamp.tz_localize("UTC")
            else:
                stamp = stamp.tz_convert("UTC")
        return float(stamp.day)

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        ts = data['timestamp'].iloc[-1]
        day = self._utc_day(ts)
        self._raw_value = float(day)
        self.confidence = 1.0
        self.debug_info = {'timestamp': str(ts), 'day_of_month': day}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return 1


class YouthWeightedDepthBelowHighComponent(SubStrategyComponent):
    """
    Depth of the close below its recent closing high, in usual one-bar moves, weighted by how young that high is:

        H = max(close[t-period+1 .. t])                       (bar t included)
        j = the bar of H (the most recent one on a tie), k = t - j
        s = std (ddof 1) of r[i] = close[i] / close[i-1] - 1, i = t-vol_period+1 .. t (bar t's return included)
        raw_value = max(0, H - close[t]) / H / s * max(0, max_bars - k) / max_bars
        (0 when s = 0)

    Range: 0 and up, unbounded above, never negative. It grows with a fall: 0 with the close at its period-bar
    closing high, 0 when the high is max_bars bars old or older. It grows as the close sinks below the high in usual
    moves and as the high is more recent (weight 1 on the high's own bar).
    Warm-up: max(period, vol_period + 1) rows, bar t included.
    NaN: a NaN close among the rows read gives NaN, and so does a close not above 0 there or an H not above 0
    (never on real bars). s = 0 (a flat return window, never on real bars) gives 0.
    Building the component raises for period < 2, max_bars < 1, vol_period < 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, vol_period + 1) rows of data,
    the last being bar t; no later row exists in data.
    """

    def __init__(self, name="YouthWeightedDepthBelowHigh", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 20))
        self.max_bars = int(self.parameters.get("max_bars", 20))
        self.vol_period = int(self.parameters.get("vol_period", 30))
        if self.period < 2:
            raise ValueError(f"YouthWeightedDepthBelowHighComponent: period must be >= 2, got {self.period}")
        if self.max_bars < 1:
            raise ValueError(f"YouthWeightedDepthBelowHighComponent: max_bars must be >= 1, got {self.max_bars}")
        if self.vol_period < 2:
            raise ValueError(f"YouthWeightedDepthBelowHighComponent: vol_period must be >= 2, got {self.vol_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any() or (c <= 0).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        win = c[-self.period:]
        rev = win[::-1]
        k = int(np.argmax(rev))
        H = float(rev[k])
        if not H > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = c[-(self.vol_period + 1):]
        rets = r[1:] / r[:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        depth = max(0.0, H - float(c[-1])) / H
        youth = max(0, self.max_bars - k) / float(self.max_bars)
        if s == 0:
            val = 0.0
        else:
            val = depth / s * youth
        self._raw_value = float(val)
        self.confidence = 1.0
        self.debug_info = {"high": H, "bars_since_high": k, "std": s, "depth": depth, "youth": youth}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.vol_period + 1)


class LegRecentFallShareComponent(SubStrategyComponent):
    """
    Share of the current leg down from the window's closing high that came in the last `recent` bars:

        j     = the most recent bar of the highest close among close[t-period+1 .. t] (bar t included)
        leg   = close[j] - close[t]
        fall  = max(0, close[t-recent] - close[t])
        raw_value = min(1, fall / leg)  when close[t] < close[j]
        raw_value = 0                   otherwise (the close is at the window's high)

    Range: 0 to 1, never negative; grows with a fall (direction -1). It is 0 when the last `recent` bars did not
    fall, and nears 1 as more of the leg came in them. With recent < period, close[t-recent] <= close[j], so the
    clip at 1 never binds.
    Warm-up: max(period, recent + 1) rows, bar t included.
    NaN: a NaN close among the last max(period, recent + 1) rows gives NaN.
    Building the component raises for period < 2 or recent < 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, recent + 1) rows of data, the
    last row being bar t; no later row exists in data.
    """

    def __init__(self, name="LegRecentFallShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 60))
        if self.period < 2:
            raise ValueError(f"LegRecentFallShareComponent: period must be >= 2, got {self.period}")
        self.recent = int(self.parameters.get("recent", 3))
        if self.recent < 1:
            raise ValueError(f"LegRecentFallShareComponent: recent must be >= 1, got {self.recent}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        if np.isnan(c).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        w = c[-self.period:]
        hi = float(w.max())
        j_back = len(w) - 1 - int(np.flatnonzero(w == hi)[-1])
        ct = float(c[-1])
        if ct < hi:
            fall = max(0.0, float(c[-1 - self.recent]) - ct)
            val = min(1.0, fall / (hi - ct))
        else:
            val = 0.0
        self._raw_value = float(val)
        self.confidence = 1.0
        self.debug_info = {"high": hi, "bars_since_high": j_back}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.recent + 1)


class LegFallSpeedInUsualMovesComponent(SubStrategyComponent):
    """
    Speed of the leg down from the window's closing high, in usual one-bar moves per bar:

        H = max(close[t-period+1 .. t])            (bar t included)
        j = the bar of H, the most recent one on a tie; k = t - j
        s = std (ddof 1) of the vol_period one-bar returns close[i]/close[i-1] - 1, i = t-vol_period+1 .. t
        raw_value = max(0, (H - close[t]) / H) / k / s   when k > 0 and s > 0
        raw_value = 0.0                                   when k = 0 (fresh closing high) or s = 0

    Range: 0 and up, unbounded above, never negative; it grows with a fall: deeper below the high in usual
    moves, and a younger high (k = 1 .. period - 1). Graded and continuous in close[t] while j stays the same.
    It steps as k grows, and it jumps when the high leaves the window.
    Warm-up: max(period, vol_period + 1) rows, bar t included.
    NaN: a NaN close, or a close not above 0, among the last max(period, vol_period + 1) rows gives NaN.
    s = 0 (never on real bars) gives 0.0.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, vol_period + 1) rows of
    data, the last of which is bar t; no later row is read.
    """

    def __init__(self, name="LegFallSpeed", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = int(self.parameters.get("period", 90))
        self.vol_period = int(self.parameters.get("vol_period", 30))
        if self.period < 2:
            raise ValueError(f"LegFallSpeedInUsualMovesComponent: period must be >= 2, got {self.period}")
        if self.vol_period < 2:
            raise ValueError(f"LegFallSpeedInUsualMovesComponent: vol_period must be >= 2, got {self.vol_period}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-need:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        win = c[-self.period:]
        k = int(np.argmax(win[::-1]))  # bars back from t to the most recent highest close
        H = float(win[-1 - k])
        if k == 0:
            self._raw_value = 0.0
            self.confidence = 1.0
            self.debug_info = {"high": H, "bars_since_high": 0}
            return
        seg = c[-(self.vol_period + 1):]
        r = seg[1:] / seg[:-1] - 1.0
        s = float(np.std(r, ddof=1))
        if not s > 0:
            self._raw_value = 0.0
        else:
            depth = max(0.0, (H - float(c[-1])) / H)
            self._raw_value = float(depth / k / s)
        self.confidence = 1.0
        self.debug_info = {"high": H, "bars_since_high": k, "std": s}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.vol_period + 1)


class LegRecentFallDepthInUsualMovesComponent(SubStrategyComponent):
    """
    The recent share of the leg down from the closing high, times the leg's depth in usual `recent`-bar moves:

        H     = max(close[t-period+1 .. t])                       (bar t included)
        m     = mean_{i = t-window+1 .. t} abs(close[i] / close[i-recent] - 1)
        when close[t] < H:
            share = min(1, max(0, close[t-recent] - close[t]) / (H - close[t]))
            depth = (H - close[t]) / H
            raw_value = share x depth / m         (0 when m = 0)
        otherwise raw_value = 0

    Range: 0 and up, never negative, and it grows with a fall. With recent < period it is at most `window`.
    It is 0 at the window's closing high and 0 when the last `recent` bars did not fall.
    Warm-up: max(period, recent + 1, window + recent) rows, bar t included (63 at the defaults).
    NaN: a NaN close among those rows gives NaN, and so does a close not above 0 there (never on real bars).
    m = 0 gives 0.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last max(period, recent + 1, window + recent)
    rows of data, which end at bar t (the last row); a close is known at its bar's close.
    """

    def __init__(self, name="LegRecentFallDepthInUsualMoves", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def as_int(key, default, low):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"LegRecentFallDepthInUsualMovesComponent: {key} must be an integer >= {low}, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"LegRecentFallDepthInUsualMovesComponent: {key} must be an integer >= {low}, got {v!r}")
            if iv != v or iv < low:
                raise ValueError(f"LegRecentFallDepthInUsualMovesComponent: {key} must be an integer >= {low}, got {v!r}")
            return iv

        self.period = as_int("period", 60, 2)
        self.recent = as_int("recent", 3, 1)
        self.window = as_int("window", 60, 1)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = self.get_required_periods()
        c = data["close"].astype(float).to_numpy()[-n:]
        self.confidence = 1.0
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            return
        t = len(c) - 1
        H = float(c[t - self.period + 1:].max())
        ct = float(c[t])
        a = c[t - self.window + 1:t + 1]
        b = c[t - self.window + 1 - self.recent:t + 1 - self.recent]
        m = float(np.mean(np.abs(a / b - 1.0)))
        if not ct < H or not m > 0:
            self._raw_value = 0.0
            self.debug_info = {"high": H, "usual_move": m}
            return
        fall = max(0.0, float(c[t - self.recent]) - ct)
        share = min(1.0, fall / (H - ct))
        depth = (H - ct) / H
        self._raw_value = float(share * depth / m)
        self.debug_info = {"high": H, "share": share, "depth": depth, "usual_move": m}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.period, self.recent + 1, self.window + self.recent)


class LargestVolumeTimesRangeRatioInWindowComponent(SubStrategyComponent):
    """
    The window's largest volume multiple times range multiple, on every bar:

        for a candidate bar i:
            V(i) = volume[i] / mean(volume[i-base_period] .. volume[i-1])        (bar i excluded)
            G(i) = (high[i] - low[i]) / mean(high[j] - low[j], j = i-base_period .. i-1)   (0.0 when that mean is 0)
            s(i) = V(i) x G(i)
        bars = "all" (default): candidates = every bar i in t-window+1 .. t
        bars = "down":          candidates = the bars i in t-window+1 .. t with close[i] < close[i-1]
        raw_value = max over the candidates of s(i); 0.0 with "down" when no candidate exists

    Range & sign: 0 and up, unbounded above, never negative; no direction. bars "all" is the original output,
    unchanged. bars "down" gives the biggest selling day of the window.
    Warm-up: window + base_period rows, bar t included.

    NaN: a NaN volume, high or low in the last window + base_period rows, or (with "down") a NaN close in the
    last window + 1 rows, gives NaN. A volume base mean not above 0 for any bar of the window gives NaN (never
    on real bars). A range base mean of 0 gives a range factor of 0.0.

    WHY THIS CANNOT LEAK: it reads volume, high and low of the last window + base_period rows, and (with "down")
    close of the last window + 1 rows, all at or before bar t, the last row of data.
    """

    def __init__(self, name="LargestVolumeTimesRangeRatioInWindow", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.window = int(self.parameters.get("window", 20))
        if self.window < 1:
            raise ValueError(f"LargestVolumeTimesRangeRatioInWindowComponent: window must be >= 1, got {self.window}")
        self.base_period = int(self.parameters.get("base_period", 90))
        if self.base_period < 1:
            raise ValueError(
                f"LargestVolumeTimesRangeRatioInWindowComponent: base_period must be >= 1, got {self.base_period}")
        self.bars = self.parameters.get("bars", "all")
        if self.bars not in ("all", "down"):
            raise ValueError(
                f"LargestVolumeTimesRangeRatioInWindowComponent: bars must be 'all' or 'down', got {self.bars!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        n = len(data)
        w = self.window
        b = self.base_period
        start = n - w - b
        vol = data['volume'].astype(float).to_numpy()[start:]
        hi = data['high'].astype(float).to_numpy()[start:]
        lo = data['low'].astype(float).to_numpy()[start:]
        self.confidence = 1.0
        if np.isnan(vol).any() or np.isnan(hi).any() or np.isnan(lo).any():
            self._raw_value = float("nan")
            return
        cl = None
        if self.bars == "down":
            cl = data['close'].astype(float).to_numpy()[start:]
            if np.isnan(cl[-(w + 1):]).any():
                self._raw_value = float("nan")
                return
        rng = hi - lo
        m = len(vol)
        best = None
        best_k = None
        for k in range(m - w, m):
            vbase = float(np.mean(vol[k - b:k]))
            if not vbase > 0:
                self._raw_value = float("nan")
                return
            rbase = float(np.mean(rng[k - b:k]))
            vr = vol[k] / vbase
            rr = rng[k] / rbase if rbase != 0 else 0.0
            if cl is not None and not cl[k] < cl[k - 1]:
                continue
            s = float(vr * rr)
            if best is None or s >= best:
                best = s
                best_k = k
        self._raw_value = float(best) if best is not None else 0.0
        self.debug_info = {'bars_ago': (m - 1 - best_k) if best_k is not None else None, 'bars': self.bars}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.window + self.base_period


class FallDiscountedByLargestVolumeRangeMultipleComponent(SubStrategyComponent):
    """
    A fall in percent, discounted by the window's largest volume-times-range multiple:

        reference = "close_ago" (default): F = max(0, -(close[t] / close[t-fall_period] - 1)) x 100
        reference = "high":                F = (H - close[t]) / H x 100,
                                           H = max(close[t-fall_period+1 .. t]), bar t included
        C = max over i = t-window+1 .. t of
              (volume[i] / mean(volume[i-base_period .. i-1]))
            x ((high[i] - low[i]) / mean(high[j] - low[j], j = i-base_period .. i-1))
            (each base excludes its own bar; the range factor is 0.0 when its base mean is 0)
        raw_value = F / (1 + max(0, C - 1))

    Range: 0 to below 100, never negative, no sign of its own. It is 0 when the fall_period-bar return is
    0 or positive ("close_ago") or at a new fall_period-bar closing high ("high"). The weight is above 0 and
    up to 1: it is 1 while C <= 1 and shrinks as C grows.
    Warm-up: max(fall_period + 1, window + base_period) with "close_ago"; max(fall_period, window + base_period)
    with "high".
    NaN: a NaN in any value read gives NaN, whatever the sign of the move. A close[t-fall_period] not above 0
    ("close_ago"), an H not above 0 ("high") or a volume base mean not above 0 also gives NaN (never on real
    bars). A range base mean of 0 gives a range factor of 0.0.
    reference "close_ago" is the original output, unchanged.

    WHY THIS CANNOT LEAK: it reads close, volume, high and low only from the rows up to and including bar t (the
    last row of data): closes at t and t-fall_period, or the last fall_period closes, and volume, high and low
    over the last window + base_period rows.
    """

    def __init__(self, name="FallDiscountedByLargestVolumeRangeMultiple", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_ge1(key, default):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"FallDiscountedByLargestVolumeRangeMultipleComponent: {key} must be an integer >= 1, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"FallDiscountedByLargestVolumeRangeMultipleComponent: {key} must be an integer >= 1, got {v!r}")
            if iv != v or iv < 1:
                raise ValueError(f"FallDiscountedByLargestVolumeRangeMultipleComponent: {key} must be an integer >= 1, got {v!r}")
            return iv

        self.fall_period = _int_ge1("fall_period", 20)
        self.window = _int_ge1("window", 20)
        self.base_period = _int_ge1("base_period", 90)
        self.reference = self.parameters.get("reference", "close_ago")
        if self.reference not in ("close_ago", "high"):
            raise ValueError(
                f"FallDiscountedByLargestVolumeRangeMultipleComponent: reference must be 'close_ago' or 'high', got {self.reference!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data['close'].astype(float).to_numpy()
        vol = data['volume'].astype(float).to_numpy()
        high = data['high'].astype(float).to_numpy()
        low = data['low'].astype(float).to_numpy()
        n = len(close)
        t = n - 1
        invalid = False

        fp = self.fall_period
        if self.reference == "high":
            win = close[n - fp:]
            ct = close[t]
            if np.isnan(win).any():
                invalid = True
                F = float("nan")
            else:
                H = float(win.max())
                if not H > 0:
                    invalid = True
                    F = float("nan")
                else:
                    F = max(0.0, (H - ct) / H * 100.0)
        else:
            c0 = close[t - fp]
            ct = close[t]
            if np.isnan(c0) or np.isnan(ct) or not c0 > 0:
                invalid = True
                F = float("nan")
            else:
                F = max(0.0, -(ct / c0 - 1.0)) * 100.0

        rng = high - low
        b = self.base_period
        C = -np.inf
        for k in range(self.window):
            i = t - self.window + 1 + k
            vb = vol[i - b:i]
            rb = rng[i - b:i]
            if np.isnan(vb).any() or np.isnan(rb).any() or np.isnan(vol[i]) or np.isnan(rng[i]):
                invalid = True
                continue
            vm = float(vb.mean())
            if not vm > 0:
                invalid = True
                continue
            rm = float(rb.mean())
            rr = float(rng[i]) / rm if rm != 0 else 0.0
            prod = float(vol[i]) / vm * rr
            if prod > C:
                C = prod

        if invalid:
            self._raw_value = float("nan")
        else:
            self._raw_value = float(F / (1.0 + max(0.0, C - 1.0)))
        self.confidence = 1.0
        self.debug_info = {'fall': F, 'climax_multiple': C, 'reference': self.reference}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        if self.reference == "high":
            return max(self.fall_period, self.window + self.base_period)
        return max(self.fall_period + 1, self.window + self.base_period)


class BarsSinceLargestVolumeRangeMultipleComponent(SubStrategyComponent):
    """
    Bars since the window's heaviest-and-widest bar, on every bar:

        for i = t-window+1 .. t:
            s(i) = volume[i] / mean(volume[i-base_period+1 .. i])
                   x (high[i] - low[i]) / mean(high[k] - low[k], k = i-base_period+1 .. i)
            (each base includes bar i; the range factor is 0.0 when its mean is 0)
        j = the most recent i with the largest s(i)
        raw_value = t - j

    Range: integers 0 .. window - 1, never negative, no direction. It is 0 on the climax bar and
    rises by one each bar after it. It jumps to 0 at a new larger climax, and it jumps down when
    the climax leaves the window.
    Warm-up: window + base_period - 1 rows (149 at the defaults), bar t included.
    NaN: a NaN volume, high or low among the rows read gives NaN. A volume base mean not above 0
    gives NaN (never on real bars).

    WHY THIS CANNOT LEAK: it reads only the volume, high and low of the last
    window + base_period - 1 rows, ending at bar t (the last row of data); no later row exists in data.
    """

    def __init__(self, name="BarsSinceClimax", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        w = self.parameters.get("window", 60)
        b = self.parameters.get("base_period", 90)
        for label, val in (("window", w), ("base_period", b)):
            if isinstance(val, bool):
                raise ValueError(f"BarsSinceLargestVolumeRangeMultipleComponent: {label} must be an integer >= 1, got {val!r}")
            try:
                iv = int(val)
            except (TypeError, ValueError):
                raise ValueError(f"BarsSinceLargestVolumeRangeMultipleComponent: {label} must be an integer >= 1, got {val!r}")
            if iv != val or iv < 1:
                raise ValueError(f"BarsSinceLargestVolumeRangeMultipleComponent: {label} must be an integer >= 1, got {val!r}")
        self.window = int(w)
        self.base_period = int(b)
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        vol = data['volume'].astype(float).to_numpy()[-need:]
        hi = data['high'].astype(float).to_numpy()[-need:]
        lo = data['low'].astype(float).to_numpy()[-need:]
        if np.isnan(vol).any() or np.isnan(hi).any() or np.isnan(lo).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        rng = hi - lo
        B = self.base_period
        best_s = None
        best_i = None
        for i in range(B - 1, need):
            vm = float(vol[i - B + 1:i + 1].mean())
            if not vm > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            rm = float(rng[i - B + 1:i + 1].mean())
            rf = float(rng[i] / rm) if rm > 0 else 0.0
            s = float(vol[i] / vm) * rf
            if best_s is None or s >= best_s:
                best_s = s
                best_i = i
        self._raw_value = float((need - 1) - best_i)
        self.confidence = 1.0
        self.debug_info = {'climax_size': best_s, 'bars_ago': self._raw_value}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.window + self.base_period - 1


class FallTimesClimaxAgeComponent(SubStrategyComponent):
    """
    A fall weighted by the age of the window's climax bar, on every bar:

        F = max(0, -(close[t] / close[t - fall_period] - 1)) x 100
        s(i) = (volume[i] / mean(volume[i - base_period + 1 .. i]))
               x ((high[i] - low[i]) / mean(high[k] - low[k], k = i - base_period + 1 .. i))
               (each base includes bar i; the range factor is 0.0 when its mean is 0)
        j = the most recent bar i in t - window + 1 .. t with the largest s(i)
        A = t - j
        raw_value = F x (1 + A)

    Range: 0 to below 100 x window, never negative, no sign of its own. It is 0 when the
    fall_period-bar return is 0 or positive. It equals F on the climax day and grows by F with
    each further day since the climax.
    Warm-up: max(fall_period + 1, window + base_period - 1) rows, bar t included (149 at the defaults).
    NaN: a NaN close at t or t - fall_period, or a NaN volume, high or low in the last
    window + base_period - 1 rows, gives NaN. A close[t - fall_period] not above 0 or a volume
    base mean not above 0 gives NaN (never on real bars).
    Building the component raises for fall_period, window or base_period not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads close[t] and close[t - fall_period], and volume, high and low
    of the last window + base_period - 1 rows, all at or before bar t (the last row of data).
    """

    def __init__(self, name="FallTimesClimaxAge", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int_param(key, default):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"FallTimesClimaxAgeComponent: {key} must be an integer >= 1, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"FallTimesClimaxAgeComponent: {key} must be an integer >= 1, got {v!r}")
            if iv != v or iv < 1:
                raise ValueError(f"FallTimesClimaxAgeComponent: {key} must be an integer >= 1, got {v!r}")
            return iv

        self.fall_period = _int_param("fall_period", 20)
        self.window = _int_param("window", 60)
        self.base_period = _int_param("base_period", 90)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        close = data["close"].astype(float).to_numpy()
        high = data["high"].astype(float).to_numpy()
        low = data["low"].astype(float).to_numpy()
        vol = data["volume"].astype(float).to_numpy()
        n = len(close)
        t = n - 1
        self.confidence = 1.0
        c_now = close[t]
        c_base = close[t - self.fall_period]
        rows = self.window + self.base_period - 1
        start = n - rows
        if (np.isnan(c_now) or np.isnan(c_base)
                or np.isnan(vol[start:]).any() or np.isnan(high[start:]).any()
                or np.isnan(low[start:]).any()):
            self._raw_value = float("nan")
            return
        if not c_base > 0:
            self._raw_value = float("nan")
            return
        best = -np.inf
        j = t
        for i in range(t - self.window + 1, t + 1):
            lo = i - self.base_period + 1
            mv = float(np.mean(vol[lo:i + 1]))
            if not mv > 0:
                self._raw_value = float("nan")
                return
            mr = float(np.mean(high[lo:i + 1] - low[lo:i + 1]))
            rf = (high[i] - low[i]) / mr if mr != 0 else 0.0
            s = vol[i] / mv * rf
            if s >= best:
                best = s
                j = i
        age = t - j
        fall = max(0.0, -(c_now / c_base - 1.0)) * 100.0
        self._raw_value = float(fall * (1.0 + age))
        self.debug_info = {"fall_percent": fall, "climax_age": age, "climax_multiple": float(best)}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.fall_period + 1, self.window + self.base_period - 1)


class BarsSinceLowBreakComponent(SubStrategyComponent):
    """
    Bars since the last break of the floor, looking past the current run of breaks:

        break(j) = close[j] < min(low[j-period] .. low[j-1])      (bar j's own low excluded)
        r = the first bar of the run of consecutive break bars ending at t (r = t + 1 when bar t is no break)
        i = the most recent break bar before r
        raw_value = min(t - i, max_bars); max_bars when no such i lies in t-max_bars+1 .. t-1

    Range: 1 to max_bars, integers, never negative, no direction. It grows by one for each further bar the
    floor holds and keeps growing through a run of breaks. It drops to 1 on the first non-break bar after a
    break, so it is a regime measure, not a forecast source.
    Warm-up: max_bars + period rows, bar t included.
    NaN: a NaN close among the last max_bars rows, or a NaN low among bars t-max_bars-period+1 .. t-1, gives
    NaN. Building raises for a period or max_bars that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads close[t-max_bars+1 .. t] and low[t-max_bars-period+1 .. t-1], all rows up to
    and including bar t (the last row of data); no later row exists in data.
    """

    def __init__(self, name="BarsSinceLowBreak", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = self._read_int("period", 20)
        self.max_bars = self._read_int("max_bars", 120)
        self._raw_value = 0.0

    def _read_int(self, key, default):
        v = self.parameters.get(key, default)
        if isinstance(v, bool):
            raise ValueError(f"BarsSinceLowBreakComponent: {key} must be an integer >= 1, got {v!r}")
        try:
            iv = int(v)
        except (TypeError, ValueError):
            raise ValueError(f"BarsSinceLowBreakComponent: {key} must be an integer >= 1, got {v!r}")
        if iv != v or iv < 1:
            raise ValueError(f"BarsSinceLowBreakComponent: {key} must be an integer >= 1, got {v!r}")
        return iv

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data["close"].astype(float).to_numpy()
        lo = data["low"].astype(float).to_numpy()
        t = len(c) - 1
        p = self.period
        m = self.max_bars
        if np.isnan(c[t - m + 1:t + 1]).any() or np.isnan(lo[t - m - p + 1:t]).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        n = m
        in_run = True
        for k in range(m):
            i = t - k
            is_break = c[i] < lo[i - p:i].min()
            if in_run:
                if is_break:
                    continue
                in_run = False
                continue
            if is_break:
                n = k
                break
        self._raw_value = float(n)
        self.confidence = 1.0
        self.debug_info = {"bars_since_break": n, "period": p, "max_bars": m}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.max_bars + self.period


class FloorTouchCountComponent(SubStrategyComponent):
    """
    How many days of the prior window tested the window's floor and held it:

        L = min(low[t-period] .. low[t-1])                       (bar t excluded)
        N = #{ i in t-period .. t-1 : (low[i] - L) / L x 100 <= band  and  close[i] > L }
        gate = "none" (default):  raw_value = N
        gate = "break":           raw_value = N if close[t] < L else 0

    Range: integers 0 to period, never negative, with no direction. The bar that set L counts when it closed
    above its own low. With "break" the value is 0 unless bar t closes under the floor.
    Warm-up: period + 1 rows, bar t included.
    NaN: a NaN low or close in bars t-period .. t-1 gives NaN. With "break", a NaN close[t] also gives NaN.
    An L not above 0 gives NaN (never on real bars).
    Building raises for a period that is not an integer >= 1, a band that is not a finite number >= 0, or a
    gate other than "none" or "break".

    WHY THIS CANNOT LEAK: it reads the low and close of bars t-period .. t-1 and, with gate "break", close[t].
    All of these are rows up to and including the last row of data (bar t); no later row is read.
    """

    def __init__(self, name="FloorTouchCount", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 20)
        if isinstance(p, bool):
            raise ValueError(f"FloorTouchCountComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"FloorTouchCountComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"FloorTouchCountComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        b = self.parameters.get("band", 1.0)
        try:
            b_f = float(b)
        except (TypeError, ValueError):
            raise ValueError(f"FloorTouchCountComponent: band must be a finite number >= 0, got {b!r}")
        if isinstance(b, bool) or not np.isfinite(b_f) or b_f < 0:
            raise ValueError(f"FloorTouchCountComponent: band must be a finite number >= 0, got {b!r}")
        self.band = b_f
        g = self.parameters.get("gate", "none")
        if g not in ("none", "break"):
            raise ValueError(f"FloorTouchCountComponent: gate must be 'none' or 'break', got {g!r}")
        self.gate = g
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        low = data['low'].astype(float).to_numpy()
        close = data['close'].astype(float).to_numpy()
        n = len(low)
        w_low = low[n - 1 - self.period:n - 1]
        w_close = close[n - 1 - self.period:n - 1]
        if np.isnan(w_low).any() or np.isnan(w_close).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        floor = float(w_low.min())
        if not floor > 0:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        near = (w_low - floor) / floor * 100.0 <= self.band
        held = w_close > floor
        count = float(np.sum(near & held))
        if self.gate == "break":
            c = float(close[-1])
            if np.isnan(c):
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            value = count if c < floor else 0.0
        else:
            value = count
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'floor': floor, 'touches': count, 'gate': self.gate}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.period + 1


class VolumeBelowAverageStreakComponent(SubStrategyComponent):
    """
    The length of the current run of quiet-volume bars:

        B(i) = volume[i - period + 1 .. i]   (exclude_current = 0, default: bar i in its own base)
        B(i) = volume[i - period .. i - 1]   (exclude_current = 1: bar i excluded)
        quiet(i) = volume[i] < mean(B(i))
        raw_value = n, the number of consecutive bars i = t, t-1, ... with quiet(i), capped at max_bars

    Range: 0 to max_bars, integers, never negative, no direction. It is 0 when volume[t] >= mean(B(t)),
    and it grows by one for each further quiet bar. A tie (volume equal to its mean) is not quiet.
    Warm-up: max_bars + period - 1 + exclude_current rows, bar t included.
    NaN: a NaN volume in the last (warm-up) rows gives NaN. A missing `volume` column raises.
    Building raises for a period not an integer >= 2, an exclude_current not 0 or 1, or a max_bars
    not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `volume` column of the last max_bars + period - 1 +
    exclude_current rows up to and including bar t (the last row of data); each bar's test uses
    that bar and earlier bars only.
    """

    def __init__(self, name="VolumeBelowAverageStreak", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 20)
        if isinstance(p, bool) or not isinstance(p, (int, np.integer)) or int(p) < 2:
            raise ValueError(f"VolumeBelowAverageStreakComponent: period must be an integer >= 2, got {p!r}")
        self.period = int(p)
        ex = self.parameters.get("exclude_current", 0)
        if isinstance(ex, bool) or ex not in (0, 1):
            raise ValueError(f"VolumeBelowAverageStreakComponent: exclude_current must be 0 or 1, got {ex!r}")
        self.exclude_current = int(ex)
        mb = self.parameters.get("max_bars", 60)
        if isinstance(mb, bool) or not isinstance(mb, (int, np.integer)) or int(mb) < 1:
            raise ValueError(f"VolumeBelowAverageStreakComponent: max_bars must be an integer >= 1, got {mb!r}")
        self.max_bars = int(mb)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        vol = data['volume'].astype(float).to_numpy()
        L = len(vol)
        need = self.get_required_periods()
        if np.isnan(vol[L - need:]).any():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        n = 0
        for k in range(self.max_bars):
            i = L - 1 - k
            if self.exclude_current == 0:
                base = vol[i - self.period + 1:i + 1]
            else:
                base = vol[i - self.period:i]
            if vol[i] < float(base.mean()):
                n += 1
            else:
                break
        self._raw_value = float(n)
        self.confidence = 1.0
        self.debug_info = {'run': n, 'period': self.period, 'exclude_current': self.exclude_current}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.max_bars + self.period - 1 + self.exclude_current


class LaggedFallToSlideRatioComponent(SubStrategyComponent):
    """
    A lagged sharp fall discounted by the slide since it, on every bar:

        e = t - lag
        r[j] = close[j] / close[j-1] - 1
        s = std (ddof 1) of r[j], j = e-vol_period+1 .. e   (bar e's return included)
        F = max(0, -r[e]) / s
        D = max(0, close[e] - close[t]) / close[e] / s
        raw_value = F / (1 + D)          (0.0 when s = 0)

    Range and sign: 0 and up, unbounded above, never negative, no sign of its own. It is 0 when bar e did not
    close down, and F when close[t] is at or above close[e]. It grows with bar e's fall in usual moves and shrinks
    as close[t] slides further below close[e] in usual moves.
    Warm-up: vol_period + lag + 1 rows (bars t-lag-vol_period .. t).
    NaN: a NaN close among those rows, or a close not above 0 there, gives NaN. s = 0 (a flat return window,
    never on real bars) gives 0.0.
    Building raises for a lag that is not an integer >= 0 or a vol_period that is not an integer >= 2.

    WHY THIS CANNOT LEAK: it reads only the `close` column of the last vol_period + lag + 1 rows of data, that is
    bars t-lag-vol_period .. t, where bar t is the last row; a close is known at its bar's close.
    """

    def __init__(self, name="LaggedFallToSlideRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        lag = self.parameters.get("lag", 2)
        vp = self.parameters.get("vol_period", 20)
        if isinstance(lag, bool) or not isinstance(lag, (int, np.integer, float)) or int(lag) != lag or int(lag) < 0:
            raise ValueError(f"LaggedFallToSlideRatioComponent: lag must be an integer >= 0, got {lag!r}")
        if isinstance(vp, bool) or not isinstance(vp, (int, np.integer, float)) or int(vp) != vp or int(vp) < 2:
            raise ValueError(f"LaggedFallToSlideRatioComponent: vol_period must be an integer >= 2, got {vp!r}")
        self.lag = int(lag)
        self.vol_period = int(vp)
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        need = self.get_required_periods()
        c = data['close'].astype(float).to_numpy()[-need:]
        if np.isnan(c).any() or not (c > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        t = need - 1
        e = t - self.lag
        w = c[e - self.vol_period:e + 1]
        r = w[1:] / w[:-1] - 1.0
        s = float(np.std(r, ddof=1))
        if not s > 0:
            self._raw_value = 0.0
            self.confidence = 1.0
            self.debug_info = {'s': s}
            return
        fall = max(0.0, -float(r[-1])) / s
        slide = max(0.0, float(c[e] - c[t])) / float(c[e]) / s
        self._raw_value = float(fall / (1.0 + slide))
        self.confidence = 1.0
        self.debug_info = {'s': s, 'fall_usual_moves': fall, 'slide_usual_moves': slide, 'lag': self.lag}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.vol_period + self.lag + 1


class SlideAfterSharpFallDiscountedByPriorFallComponent(SubStrategyComponent):
    """
    The slide of the close below the close of a sharp-fall day `lag` bars ago, in usual one-bar moves,
    discounted by the fall that came before that day:

        e = t - lag
        r[j] = close[j] / close[j-1] - 1
        s = std (ddof 1) of r[e-vol_period+1 .. e]            (bar e's own return included)
        gate: s > 0 and r[e] / s <= -k
        slide  = max(0, (close[e] - close[t]) / close[e] / s)
        prior  = max(0, -(close[e-1] / close[e-1-prior_period] - 1)) x 100   (percent)
        raw_value = slide / (1 + prior) inside the gate, 0 outside it

    Range: 0 and up, unbounded above, never negative. It is 0 unless bar e fell k usual moves or more, and 0 when
    close[t] is at or above close[e]. It grows as the close slides further below close[e], and the weight
    1 / (1 + prior) is above 0 and up to 1, shrinking as the prior fall deepens. Use `negate` for a short forecast.
    Warm-up: lag + max(vol_period, prior_period + 1) + 1 rows (64 at the defaults), bar t included.
    NaN: a NaN close among the closes read (bars e-vol_period .. e, bar e-1-prior_period, bar t) gives NaN,
    whatever the gate. A close not above 0 among them also gives NaN (never on real bars). s = 0 gives 0.
    Building the component raises for a lag that is not an integer >= 1, a vol_period that is not an integer >= 2,
    a k that is not a finite number above 0, or a prior_period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `close` column of rows up to and including bar t (the last row of
    data): bars e-vol_period .. e, bar e-1-prior_period and bar t, all at or before t.
    """

    def __init__(self, name="SlideAfterSharpFall", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int(key, default, low):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"SlideAfterSharpFallDiscountedByPriorFallComponent: {key} must be an integer >= {low}, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"SlideAfterSharpFallDiscountedByPriorFallComponent: {key} must be an integer >= {low}, got {v!r}")
            if iv != v or iv < low:
                raise ValueError(f"SlideAfterSharpFallDiscountedByPriorFallComponent: {key} must be an integer >= {low}, got {v!r}")
            return iv

        self.lag = _int("lag", 2, 1)
        self.vol_period = _int("vol_period", 20, 2)
        self.prior_period = _int("prior_period", 60, 1)
        k = self.parameters.get("k", 2.0)
        try:
            kf = float(k)
        except (TypeError, ValueError):
            raise ValueError(f"SlideAfterSharpFallDiscountedByPriorFallComponent: k must be a finite number above 0, got {k!r}")
        if isinstance(k, bool) or not np.isfinite(kf) or not kf > 0:
            raise ValueError(f"SlideAfterSharpFallDiscountedByPriorFallComponent: k must be a finite number above 0, got {k!r}")
        self.k = kf
        self._raw_value = 0.0

    def update(self, data: pd.DataFrame):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        c = data['close'].astype(float).to_numpy()
        t = len(c) - 1
        e = t - self.lag
        win = c[e - self.vol_period:e + 1]
        base = c[e - 1 - self.prior_period]
        prev = c[e - 1]
        ce = c[e]
        ct = c[t]
        vals = np.concatenate([win, np.array([base, ct])])
        if np.isnan(vals).any() or not (vals > 0).all():
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        r = win[1:] / win[:-1] - 1.0
        s = float(np.std(r, ddof=1))
        z = float(r[-1] / s) if s > 0 else float("nan")
        if not s > 0 or not z <= -self.k:
            value = 0.0
            slide = 0.0
            prior = 0.0
        else:
            slide = max(0.0, (ce - ct) / ce / s)
            prior = max(0.0, -(prev / base - 1.0)) * 100.0
            value = slide / (1.0 + prior)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {'s': s, 'fall_z': z, 'slide': slide, 'prior_fall_pct': prior}

    def is_ready(self) -> bool:
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self) -> int:
        return self.lag + max(self.vol_period, self.prior_period + 1) + 1


# ============================================================================
# THE RUN'S COINS (2026-12-18; common/run_coins.md: "the market of a run is the coins of the run's own list").
# A strategy on one coin reads its own bars and, through the feed family 'other_coins' (data/feed_registry.py,
# data/other_coins.py), the raw candle of each other coin of its run's list at each bar, in the columns
# other_<field>_<k>. These components aggregate them themselves; none names a coin, each holds for any list size.
#
# The shared measures (one definition each, used by every component below):
#   a coin's move over a row  log(close at the row / its close at the row before), both present and above 0; else the
#                             coin does not count at that row (a hole, not listed yet, its first 90 days, its file
#                             ended). Every coin's move spans the same time: the traded coin's own bar.
#   the coins counted         the traded coin and the other coins with a move at the row.
#   the market's move         the average move of the coins counted, each counting equally.
# ============================================================================

def _list_period(cls_name, p):
    """A period setting: an integer >= 1 (the run's-coins components' one setting)."""
    if isinstance(p, bool):
        raise ValueError(f"{cls_name}: period must be an integer >= 1, got {p!r}")
    try:
        p_int = int(p)
    except (TypeError, ValueError):
        raise ValueError(f"{cls_name}: period must be an integer >= 1, got {p!r}")
    if p_int != p or p_int < 1:
        raise ValueError(f"{cls_name}: period must be an integer >= 1, got {p!r}")
    return p_int


def other_coins(data: pd.DataFrame, field: str) -> np.ndarray:
    """The other coins' `field` (open, high, low, close, volume) as a matrix: one row per row of `data`, one column per
    other coin in the list's order (k = 1, 2, ...); n x 0 when the frame holds no other coin. The one reader of the
    columns other_<field>_<k> (data/other_coins.py): a component reads the coins together, never one by name."""
    prefix = f"other_{field}_"
    cols = sorted((c for c in data.columns if c.startswith(prefix) and c[len(prefix):].isdigit()),
                  key=lambda c: int(c[len(prefix):]))
    if not cols:
        return np.empty((len(data), 0), dtype=np.float64)
    return data[cols].to_numpy(dtype=np.float64)


def coin_moves(data: pd.DataFrame, rows: int):
    """The moves over the last `rows` rows of `data` (its last rows + 1 closes): (own, others), own a vector of the
    traded coin's moves, others a matrix rows x other coins; NaN where a coin does not count (see the section's
    measures)."""
    last = data.iloc[-(rows + 1):]
    own_c = last["close"].to_numpy(dtype=np.float64)
    oth_c = other_coins(last, "close")

    def moves(c):
        c = np.where(c > 0, c, np.nan)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.log(c[1:]) - np.log(c[:-1])

    return moves(own_c), moves(oth_c)


def market_moves(own: np.ndarray, others: np.ndarray) -> np.ndarray:
    """The market's move at each row: the average move of the coins counted (the traded coin and the others); NaN
    where none counts."""
    allm = np.column_stack([own, others]) if others.size else own.reshape(-1, 1)
    n = np.sum(~np.isnan(allm), axis=1)
    s = np.nansum(allm, axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(n > 0, s / np.where(n > 0, n, 1), np.nan)


class MarketMoveComponent(SubStrategyComponent):
    """
    The market's move over the last `period` bars, on every bar:

        raw_value = sum over the last period rows of the market's move at the row

    The market is the coins of the run's list (the traded coin and the other coins), each counting equally; its move at
    a row is the average log move of the coins counted there (the section's measures). Above 0 when the coins rose on
    average, below 0 when they fell. Units: log return (0.10 is about +10.5 %).
    Warm-up: period + 1 rows. NaN: a row among the last period where no coin counts.

    WHY THIS CANNOT LEAK: it reads the closes of the traded coin and of the other coins of the last period + 1 rows,
    bar t included; the other coins' row t holds their bar t, closed by bar t's close (the feed's window is one bar;
    DataManager's causality guard refuses a later one).
    """

    consumes_feeds = ("other_coins",)

    def __init__(self, name="Market move", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("MarketMoveComponent", self.parameters.get("period", 20))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        value, info = self._measure(data)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = dict(info, period=self.period)

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1

    def _measure(self, data):
        own, others = coin_moves(data, self.period)
        m = market_moves(own, others)
        return (float(m.sum()) if not np.isnan(m).any() else float("nan")), {"coins": 1 + others.shape[1]}


class CoinAgainstMarketComponent(SubStrategyComponent):
    """
    The coin's move against the market's over the last `period` bars, on every bar:

        raw_value = log(close[t] / close[t - period]) - sum over the last period rows of the market's move

    Above 0 when the coin rose more (or fell less) than the market of its run's coins, below 0 when it did worse:
    relative strength. Units: log return.
    Warm-up: period + 1 rows. NaN: a NaN or non-positive close among the coin's two closes, or a row among the last
    period where no coin counts.

    WHY THIS CANNOT LEAK: it reads closes of the last period + 1 rows, bar t included, each known at bar t's close (the
    other coins': see MarketMoveComponent).
    """

    consumes_feeds = ("other_coins",)

    def __init__(self, name="Coin against market", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("CoinAgainstMarketComponent", self.parameters.get("period", 20))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        value, info = self._measure(data)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = dict(info, period=self.period)

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1

    def _measure(self, data):
        c = data["close"].to_numpy(dtype=np.float64)
        now, then = c[-1], c[-(self.period + 1)]
        own, others = coin_moves(data, self.period)
        m = market_moves(own, others)
        if not (now > 0 and then > 0) or np.isnan(m).any():
            return float("nan"), {}
        coin = float(np.log(now / then))
        market = float(m.sum())
        return coin - market, {"coin_move": coin, "market_move": market}


class CoinRankAmongCoinsComponent(SubStrategyComponent):
    """
    The coin's average place among the other coins of its run's list over the last `period` bars, on every bar:

        rank at a row = the share of the other coins counted whose move is below the coin's (a tie counts half):
                        0 the weakest, 1 the strongest
        raw_value     = mean of the rank over the last period rows - 0.5

    From -0.5 (the weakest at every row) to +0.5 (the strongest at every row); 0 in the middle on average. A
    cross-section: the coin compared with the other coins over the same bars.
    Warm-up: period + 1 rows. NaN: a row among the last period where the coin has no move or no other coin counts.

    WHY THIS CANNOT LEAK: it compares the moves of the last period rows (bar t included), all known at bar t's close
    (the other coins': see MarketMoveComponent).
    """

    consumes_feeds = ("other_coins",)

    def __init__(self, name="Coin rank among coins", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("CoinRankAmongCoinsComponent", self.parameters.get("period", 20))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        value, info = self._measure(data)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = dict(info, period=self.period)

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1

    def _measure(self, data):
        own, others = coin_moves(data, self.period)
        counted = (~np.isnan(others)).sum(axis=1)
        below = (others < own[:, None]).sum(axis=1) + 0.5 * (others == own[:, None]).sum(axis=1)
        with np.errstate(invalid="ignore", divide="ignore"):
            rank = np.where((counted > 0) & ~np.isnan(own), below / np.where(counted > 0, counted, 1), np.nan)
        return (float(rank.mean() - 0.5) if not np.isnan(rank).any() else float("nan")), {}


class CoinsMovingTogetherComponent(SubStrategyComponent):
    """
    How many of the run's coins moved the same way, over the last `period` bars, on every bar:

        at a row  = (coins counted that rose - coins counted that fell) / coins counted
        raw_value = mean of it over the last period rows

    The coins are the run's list (the traded coin and the other coins). From -1 (every coin fell at every row) to +1
    (every coin rose at every row); near 0 when the coins split. A coin unchanged over a row counts in neither. How
    broad the market's move is, whatever its size.
    Warm-up: period + 1 rows. NaN: a row among the last period where no coin counts.

    WHY THIS CANNOT LEAK: it reads the closes of the last period + 1 rows, bar t included (the other coins': see
    MarketMoveComponent).
    """

    consumes_feeds = ("other_coins",)

    def __init__(self, name="Coins moving together", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("CoinsMovingTogetherComponent", self.parameters.get("period", 20))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        value, info = self._measure(data)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = dict(info, period=self.period)

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1

    def _measure(self, data):
        own, others = coin_moves(data, self.period)
        allm = np.column_stack([own, others]) if others.size else own.reshape(-1, 1)
        counted = (~np.isnan(allm)).sum(axis=1)
        net = (allm > 0).sum(axis=1) - (allm < 0).sum(axis=1)
        with np.errstate(invalid="ignore", divide="ignore"):
            share = np.where(counted > 0, net / np.where(counted > 0, counted, 1), np.nan)
        return (float(share.mean()) if not np.isnan(share).any() else float("nan")), {}


class CoinBehindLeadersComponent(SubStrategyComponent):
    """
    How far the coin is behind the coins of its run that moved most, over the last `period` bars, on every bar:

        a coin's move over the period = log(close[t] / close[t - period]), both present and above 0
        the leaders                   = the third of the other coins with the largest move over the period
                                        (ceil(n / 3) of the n other coins with a move)
        raw_value                     = the leaders' average move - the coin's move

    Above 0 when the leading coins rose more than the coin (the coin has not followed yet), below 0 when the coin moved
    more than even the leaders. Units: log return. Holds for any list size (a third of the other coins).
    Warm-up: period + 1 rows. NaN: the coin's own move missing, or no other coin with a move over the period.

    WHY THIS CANNOT LEAK: it reads the closes of bar t and of period bars before, the coin's and the other coins' (the
    other coins': see MarketMoveComponent).
    """

    consumes_feeds = ("other_coins",)

    def __init__(self, name="Coin behind leaders", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("CoinBehindLeadersComponent", self.parameters.get("period", 20))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        value, info = self._measure(data)
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = dict(info, period=self.period)

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1

    def _measure(self, data):
        last = data.iloc[[-(self.period + 1), -1]]
        own_c = last["close"].to_numpy(dtype=np.float64)
        oth_c = other_coins(last, "close")
        own_c = np.where(own_c > 0, own_c, np.nan)
        oth_c = np.where(oth_c > 0, oth_c, np.nan)
        with np.errstate(invalid="ignore", divide="ignore"):
            own = float(np.log(own_c[1] / own_c[0]))
            moved = np.log(oth_c[1] / oth_c[0]) if oth_c.size else np.empty(0)
        moved = moved[~np.isnan(moved)]
        if np.isnan(own) or not moved.size:
            return float("nan"), {}
        k = int(np.ceil(moved.size / 3))
        leaders = float(np.sort(moved)[-k:].mean())
        return leaders - own, {"leaders_move": leaders, "coin_move": own, "leaders": k}


class TakerBuyShareComponent(SubStrategyComponent):
    """
    The share of the coin's traded volume bought by takers over the last `period` bars, minus one half:

        raw_value = sum(taker_buy_volume) / sum(taker_total_volume) - 0.5   (the last `period` rows, bar t included)

    Takers are the orders that crossed the spread; a buying taker pays the ask. Above 0 when buyers were the more
    aggressive side, below 0 when sellers were; volume-weighted over the window (a busy day counts more). The volumes
    are those of the coin's Binance spot pair against USDT (data/fetchers/taker_volume_fetcher.py: the largest spot
    market of these coins; our Kraken bars carry no aggressor side), one row a day: daily bars only (the feed's window
    is one day; the engine refuses it on shorter bars). Units: share of volume (dimensionless), -0.5 to +0.5; usually
    within a few hundredths of 0. Warm-up: `period` rows. NaN: a NaN among the rows read (no trades that day on
    Binance, or the coin not listed there yet), a missing column, or a zero total.

    WHY THIS CANNOT LEAK: it reads only the two feed columns of the last `period` rows, bar t included; a day's row
    holds that day's trades and is attached only to a bar closing at or after the day's end (feed window one day,
    DataManager's causality guard).
    """

    consumes_feeds = ("taker_buy_volume", "taker_total_volume")

    def __init__(self, name="Taker buy share", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("TakerBuyShareComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if not all(c in data.columns for c in self.consumes_feeds):
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'taker_volume_missing'}
            return
        buy = pd.to_numeric(data['taker_buy_volume'].iloc[-self.period:], errors="coerce").to_numpy(dtype=float)
        total = pd.to_numeric(data['taker_total_volume'].iloc[-self.period:], errors="coerce").to_numpy(dtype=float)
        if np.isnan(buy).any() or np.isnan(total).any() or total.sum() <= 0:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'taker_volume_missing'}
            return
        self._raw_value = float(buy.sum() / total.sum() - 0.5)
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period


class LiquidationShareComponent(SubStrategyComponent):
    """
    The share of the venue perpetual's traded volume that was liquidated over the last `period` bars:

        raw_value = sum(liquidation_volume) / sum(perp_buy_volume + perp_sell_volume)   (the last `period` rows)

    A liquidation is a position closed by force when its margin runs out: selling it does not reflect a view, so a
    high share marks forced flow (a cascade), after which prices often come back. Volumes of the coin's Kraken Futures
    perpetual (PF_<COIN>USD, the live bot's market), one row a day (data/fetchers/kraken_futures_analytics_fetcher.py):
    daily bars only. Units: share of volume (dimensionless), 0 and up; usually below 0.05. No direction (it says how
    forced the trading was, not which way; the price says which way). Warm-up: `period` rows. NaN: a NaN among the rows
    read (before the perpetual's first day, from 2022-03 to 2023-05 by coin), a missing column, or no volume.

    WHY THIS CANNOT LEAK: it reads only the three feed columns of the last `period` rows, bar t included; a day's row
    holds that closed day and is attached only to a bar closing at or after the day's end (feed window one day).
    """

    consumes_feeds = ("liquidation_volume", "perp_buy_volume", "perp_sell_volume")

    def __init__(self, name="Liquidation share", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("LiquidationShareComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if not all(c in data.columns for c in self.consumes_feeds):
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'perp_feeds_missing'}
            return
        rows = data[list(self.consumes_feeds)].iloc[-self.period:].apply(pd.to_numeric, errors="coerce")
        liq = rows["liquidation_volume"].to_numpy(dtype=float)
        vol = (rows["perp_buy_volume"] + rows["perp_sell_volume"]).to_numpy(dtype=float)
        if np.isnan(liq).any() or np.isnan(vol).any() or vol.sum() <= 0:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'perp_feeds_missing'}
            return
        self._raw_value = float(liq.sum() / vol.sum())
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period


class PerpBuyShareComponent(SubStrategyComponent):
    """
    The share of the venue perpetual's traded volume bought by takers over the last `period` bars, minus one half:

        raw_value = sum(perp_buy_volume) / sum(perp_buy_volume + perp_sell_volume) - 0.5   (the last `period` rows)

    Takers are the orders that crossed the spread; a buying taker pays the ask. Above 0 when buyers were the more
    aggressive side on the coin's Kraken Futures perpetual (PF_<COIN>USD, the live bot's own market), below 0 when
    sellers were; volume-weighted over the window (a busy day counts more). One row a day
    (data/fetchers/kraken_futures_analytics_fetcher.py): daily bars only. Units: share of volume (dimensionless), -0.5
    to +0.5; wide on a single day (on 5 coins, the 5th to 95th percentile -0.35 to +0.32 at period 1, median -0.02),
    narrower over a window. Warm-up: `period` rows. NaN: a NaN among the rows read (before the
    perpetual's first day, from 2022-03 to 2023-05 by coin), a missing column, or no volume. The same measure as
    TakerBuyShareComponent, read on the venue's own perpetual instead of Binance's spot market.

    WHY THIS CANNOT LEAK: it reads only the two feed columns of the last `period` rows, bar t included; a day's row
    holds that closed day and is attached only to a bar closing at or after the day's end (feed window one day).
    """

    consumes_feeds = ("perp_buy_volume", "perp_sell_volume")

    def __init__(self, name="Perpetual buy share", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("PerpBuyShareComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if not all(c in data.columns for c in self.consumes_feeds):
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'perp_feeds_missing'}
            return
        rows = data[list(self.consumes_feeds)].iloc[-self.period:].apply(pd.to_numeric, errors="coerce")
        buy = rows["perp_buy_volume"].to_numpy(dtype=float)
        total = (rows["perp_buy_volume"] + rows["perp_sell_volume"]).to_numpy(dtype=float)
        if np.isnan(buy).any() or np.isnan(total).any() or total.sum() <= 0:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'perp_feeds_missing'}
            return
        self._raw_value = float(buy.sum() / total.sum() - 0.5)
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period


class OpenInterestChangeComponent(SubStrategyComponent):
    """
    How much the venue perpetual's open interest changed over the last `period` bars, in log terms:

        raw_value = log(open_interest[t] / open_interest[t - period])

    Open interest is the number of contracts open (in coins) at a day's end: it rises when new positions (and leverage)
    are added, and falls when positions are closed, by choice or by force. Rising open interest with a rising price is
    the crowd adding longs; a crowded side is the fuel of a squeeze. The coin's Kraken Futures perpetual
    (PF_<COIN>USD), one row a day (data/fetchers/kraken_futures_analytics_fetcher.py): daily bars only. Units: log
    change (0.10 is about +10.5 %). No direction by itself (the price says which side was added). Warm-up: `period` + 1
    rows. NaN: either value missing (before 2023-03-07, the API's first open interest, or the perpetual's first day) or
    not above 0, or a missing column.

    WHY THIS CANNOT LEAK: it reads only the open_interest column of rows t and t - period; a day's value is the open
    interest at that day's end, attached only to a bar closing at or after it (feed window one day).
    """

    consumes_feeds = ("open_interest",)

    def __init__(self, name="Open interest change", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("OpenInterestChangeComponent", self.parameters.get("period", 7))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "open_interest" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'open_interest_missing'}
            return
        now = pd.to_numeric(data["open_interest"].iloc[-1], errors="coerce")
        then = pd.to_numeric(data["open_interest"].iloc[-1 - self.period], errors="coerce")
        if not (now > 0 and then > 0):
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'open_interest_missing'}
            return
        self._raw_value = float(np.log(now / then))
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class EquityMarketMoveComponent(SubStrategyComponent):
    """
    The S&P 500's move over the last `period` bars, in log terms:

        raw_value = log(sp500[t] / sp500[t - period])

    The US equity market's trend, read for a coin: crypto has moved with equities' risk appetite since 2020. The same
    value for every coin at a bar. The close of a US trading day D is read once FRED publishes it (stamped 23:00 UTC of
    the next trading day: on daily bars, the bar of that next trading day); weekends and holidays keep the last close. Units: log return (0.05 is about
    +5.1 %). Warm-up: `period` + 1 rows. NaN: either value missing (before 2016-12-16, FRED's first S&P 500 day on
    file) or not above 0, or a missing column.

    WHY THIS CANNOT LEAK: it reads only the sp500 column of rows t and t - period; a close is stamped when FRED
    publishes it (data/fetchers/macro_fetcher.py) and attached only to a bar closing after that time.
    """

    consumes_feeds = ("sp500",)

    def __init__(self, name="Equity market move", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("EquityMarketMoveComponent", self.parameters.get("period", 20))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "sp500" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'sp500_missing'}
            return
        now = pd.to_numeric(data["sp500"].iloc[-1], errors="coerce")
        then = pd.to_numeric(data["sp500"].iloc[-1 - self.period], errors="coerce")
        if not (now > 0 and then > 0):
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'sp500_missing'}
            return
        self._raw_value = float(np.log(now / then))
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class VixLevelComponent(SubStrategyComponent):
    """
    The VIX over the last `period` bars, on average:

        raw_value = mean of vix over the last `period` rows, bar t included

    The VIX is the options market's expected volatility of the S&P 500 over the next 30 days, in percent a year: low in
    calm markets (12 to 15), high in fear (30 and above). A market-wide reading, the same for every coin. The close of
    day D is read once FRED publishes it (the next trading day, 23:00 UTC); weekends keep the last close. Units: index points. Warm-up:
    `period` rows. NaN: a NaN among the rows read (before the file's first row), or a missing column.

    WHY THIS CANNOT LEAK: it reads only the vix column of the last `period` rows; a close is stamped when FRED
    publishes it and attached only to a bar closing after that time.
    """

    consumes_feeds = ("vix",)

    def __init__(self, name="VIX level", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("VixLevelComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "vix" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'vix_missing'}
            return
        v = pd.to_numeric(data["vix"].iloc[-self.period:], errors="coerce").to_numpy(dtype=float)
        if np.isnan(v).any():
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'vix_missing'}
            return
        self._raw_value = float(v.mean())
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period


class DvolLevelComponent(SubStrategyComponent):
    """
    Crypto's own implied volatility over the last `period` bars, on average:

        raw_value = mean of dvol over the last `period` rows, bar t included

    DVOL is Deribit's index of bitcoin's options-implied volatility over the next 30 days, in percent a year (the
    crypto counterpart of the VIX): low in calm markets (around 40), high in fear (80 and above). A market-wide reading,
    the same for every coin (bitcoin's options are the market's deepest). The value at each day's end is read from its
    stamp on, by the first bar that starts at or after it (on daily bars, day D reads the value at D's start); between
    two ends the last one is kept. Units: index points (percent a year). Warm-up: `period` rows.
    NaN: a NaN among the rows read (before the index's first day, 2021-03-24), or a missing column.

    WHY THIS CANNOT LEAK: it reads only the dvol column of the last `period` rows; a day's value is stamped at that
    day's end, the instant it is the index's value, and attached only to a bar closing at or after it.
    """

    consumes_feeds = ("dvol",)

    def __init__(self, name="DVOL level", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("DvolLevelComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "dvol" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'dvol_missing'}
            return
        v = pd.to_numeric(data["dvol"].iloc[-self.period:], errors="coerce").to_numpy(dtype=float)
        if np.isnan(v).any():
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'dvol_missing'}
            return
        self._raw_value = float(v.mean())
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period


class AverageTradeSizeComponent(SubStrategyComponent):
    """
    The average size of a trade over the last `period` bars against its average over the last `base_period` bars,
    minus 1:

        size(n)   = sum(volume over the last n rows) / sum(trade_count over the last n rows)
        raw_value = size(period) / size(base_period) - 1

    Volume is the number of trades times their average size: the same volume made of fewer, larger trades (above 0)
    or of many small ones (below 0). Large trades are often taken as informed or institutional, many small ones as the
    crowd. The bar's volume and its trade count are the coin's own market's (Kraken spot: the bars' volume and the
    feed `trade_count`, Kraken's own count, data/fetchers/trade_count_fetcher.py). Units: ratio minus 1 (0.25: trades
    a quarter larger than usual). Warm-up: `base_period` rows. NaN: a NaN volume or trade count among the rows read (a
    bar without a count: APT, or an hour without a trade), a zero total, or a missing column.

    WHY THIS CANNOT LEAK: it reads the volume and trade_count of the last `base_period` rows, bar t included; a bar's
    count holds the trades of that bar, done by its close (the feed's window is one bar).
    """

    consumes_feeds = ("trade_count",)

    def __init__(self, name="Average trade size", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("AverageTradeSizeComponent", self.parameters.get("period", 1))
        self.base_period = _list_period("AverageTradeSizeComponent", self.parameters.get("base_period", 30))
        if self.period >= self.base_period:
            raise ValueError(f"AverageTradeSizeComponent: period ({self.period}) must be below base_period "
                             f"({self.base_period})")
        self._raw_value = 0.0

    def _size(self, data, n):
        v = pd.to_numeric(data["volume"].iloc[-n:], errors="coerce").to_numpy(dtype=float)
        c = pd.to_numeric(data["trade_count"].iloc[-n:], errors="coerce").to_numpy(dtype=float)
        if np.isnan(v).any() or np.isnan(c).any() or c.sum() <= 0:
            return float("nan")
        return v.sum() / c.sum()

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "trade_count" not in data.columns or "volume" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'trade_count_missing'}
            return
        short, base = self._size(data, self.period), self._size(data, self.base_period)
        if not (short == short and base == base) or base <= 0:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'trade_count_missing'}
            return
        self._raw_value = float(short / base - 1.0)
        self.confidence = 1.0
        self.debug_info = {'period': self.period, 'base_period': self.base_period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.base_period


# ============================================================================
# COMPONENT: THE PRICE OF LEVERAGE (2026-12-18, session C: the dollar lending rate, data_map.md #38)
# ============================================================================

class LendingRateLevelComponent(SubStrategyComponent):
    """
    The price of leverage over the last `period` bars, on average, in percent a year:

        raw_value = mean of bitfinex_usd_lending over the last `period` rows, bar t included, x 365 x 100

    The rate traders pay on Bitfinex to borrow dollars for 30 days to trade on margin (the day's last loan): high when
    many want leverage (crowded longs, the ground of a liquidation cascade), low when few do. A market-wide reading,
    the same for every coin. Measured (2026-12-18): its weekly mean moves with the 19 portfolio coins' mean funding at
    0.29; median by year 26 % (2017), 7 % (2018, 2021), 17 % (2023), 9 % since. The value of each day is read from its
    end on (on daily bars, day D reads the value of D - 1); between two ends the last one is kept. Units: percent a
    year. Warm-up: `period` rows. NaN: a NaN among the rows read (before 2016-07-31), or a missing column.

    WHY THIS CANNOT LEAK: it reads only the bitfinex_usd_lending column of the last `period` rows; a day's value is
    the last loan traded that day, stamped at the day's end, and attached only to a bar closing at or after it.
    """

    consumes_feeds = ("bitfinex_usd_lending",)

    def __init__(self, name="Lending rate level", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("LendingRateLevelComponent", self.parameters.get("period", 1))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "bitfinex_usd_lending" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'lending_rate_missing'}
            return
        v = pd.to_numeric(data["bitfinex_usd_lending"].iloc[-self.period:], errors="coerce").to_numpy(dtype=float)
        if np.isnan(v).any():
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'lending_rate_missing'}
            return
        self._raw_value = float(v.mean() * 365.0 * 100.0)
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period


# ============================================================================
# COMPONENT: US YIELDS (2026-12-18, session C: the 10-year and 2-year yields, data_map.md #11)
# ============================================================================

class YieldChangeComponent(SubStrategyComponent):
    """
    The change of a US Treasury yield over the last `period` bars, in percentage points:

        y(t)      = us_2y_yield, us_10y_yield, or us_10y_yield - us_2y_yield (the curve), by `maturity`
        raw_value = y(t) - y(t - period)

    A rising 2-year yield marks tightening (money getting dearer), when risk assets tend to fall together; the curve
    (10-year minus 2-year) steepening or flattening reads the same cycle from another side. A market-wide reading, the
    same for every coin. Each close is read once FRED publishes it (stamped 23:00 UTC of the next US trading day);
    weekends and holidays keep the last close. Units: percentage points (0.25 = a quarter point). Warm-up: `period` + 1
    rows. NaN: a NaN among the two rows read (before 2016-01), or a missing column.

    WHY THIS CANNOT LEAK: it reads only the yield columns of rows t and t - period; each close is stamped when FRED
    publishes it and attached only to a bar closing at or after that time. FRED does not revise these two series
    (2016-2021 as published on 2022-01-03 equal today's on 1,501 of 1,501 days each).
    """

    MATURITIES = ("2y", "10y", "10y-2y")   # inside the class: a rebuild of the class above cannot remove it
    consumes_feeds = ("us_10y_yield", "us_2y_yield")

    def __init__(self, name="Yield change", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _list_period("YieldChangeComponent", self.parameters.get("period", 20))
        self.maturity = self.parameters.get("maturity", "2y")
        if self.maturity not in self.MATURITIES:
            raise ValueError(f"YieldChangeComponent: maturity must be one of {self.MATURITIES}, got {self.maturity!r}")
        self._raw_value = 0.0

    def _y(self, data, i):
        ten = pd.to_numeric(data["us_10y_yield"].iloc[i], errors="coerce")
        two = pd.to_numeric(data["us_2y_yield"].iloc[i], errors="coerce")
        return {"2y": two, "10y": ten, "10y-2y": ten - two}[self.maturity]

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if not all(c in data.columns for c in self.consumes_feeds):
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'yield_missing'}
            return
        now, then = float(self._y(data, -1)), float(self._y(data, -(self.period + 1)))
        if now != now or then != then:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'yield_missing'}
            return
        self._raw_value = now - then
        self.confidence = 1.0
        self.debug_info = {'period': self.period, 'maturity': self.maturity}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class MoveSignedTradeSizeRunExcessComponent(SubStrategyComponent):
    """
    A run of bars trading in larger-than-usual trades, signed by the recent move:

        size(i) = volume[i] / trade_count[i]                     (the bar's average trade size)
        r(i)    = size(i) / mean(size[i-period+1 .. i])           (bar i included in its own mean)
        n       = number of consecutive bars i ending at t (bar t included) with r(i) > 1, capped at max_bars
        raw     = 0                                               when n < min_run
        raw     = sign(close[t] / close[t-return_period] - 1) x sum_{i=t-n+1..t} (r(i) - 1)   otherwise

    Range and sign: unbounded in practice, signed like the return_period-bar return. It is 0 when the run is
    shorter than min_run bars or when that return is 0. Its size is below max_bars x (period - 1), and it grows
    with each further bar in the run and with each bar's excess trade size.
    Warm-up: max(max_bars + period - 1, return_period + 1) rows, bar t included (89 at the defaults).
    NaN: a NaN volume or trade_count among the last max_bars + period - 1 rows, a missing trade_count column,
    a trade_count not above 0, a mean size not above 0, or a NaN or non-positive close at t-return_period
    (or a NaN close[t]) gives NaN.

    WHY THIS CANNOT LEAK: it reads volume and trade_count over the last max_bars + period - 1 rows, and
    close at bar t and bar t-return_period, all at or before bar t (the last row of data).
    """

    consumes_feeds = ("trade_count",)

    def __init__(self, name="Move-signed trade size run excess", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def as_int(key, default, low):
            v = self.parameters.get(key, default)
            if isinstance(v, bool):
                raise ValueError(f"MoveSignedTradeSizeRunExcessComponent: {key} must be an integer >= {low}, got {v!r}")
            try:
                iv = int(v)
            except (TypeError, ValueError):
                raise ValueError(f"MoveSignedTradeSizeRunExcessComponent: {key} must be an integer >= {low}, got {v!r}")
            if iv != v or iv < low:
                raise ValueError(f"MoveSignedTradeSizeRunExcessComponent: {key} must be an integer >= {low}, got {v!r}")
            return iv

        self.period = as_int("period", 30, 2)
        self.min_run = as_int("min_run", 3, 1)
        self.max_bars = as_int("max_bars", 60, self.min_run)
        self.return_period = as_int("return_period", 3, 1)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "trade_count" not in data.columns:
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        n_rows = self.max_bars + self.period - 1
        vol = data["volume"].astype(float).to_numpy()[-n_rows:]
        tc = data["trade_count"].astype(float).to_numpy()[-n_rows:]
        close = data["close"].astype(float).to_numpy()
        c_now = float(close[-1])
        c_ago = float(close[-1 - self.return_period])
        if (np.isnan(vol).any() or np.isnan(tc).any() or not (tc > 0).all()
                or np.isnan(c_now) or np.isnan(c_ago) or not c_ago > 0):
            self._raw_value = float("nan")
            self.confidence = 1.0
            return
        size = vol / tc
        n = 0
        total = 0.0
        for k in range(self.max_bars):
            idx = n_rows - 1 - k
            m = float(size[idx - self.period + 1: idx + 1].mean())
            if not m > 0:
                self._raw_value = float("nan")
                self.confidence = 1.0
                return
            r = float(size[idx]) / m
            if r > 1.0:
                n += 1
                total += r - 1.0
            else:
                break
        if n < self.min_run:
            value = 0.0
        else:
            ret = c_now / c_ago - 1.0
            sgn = 1.0 if ret > 0 else (-1.0 if ret < 0 else 0.0)
            value = sgn * total
        self._raw_value = float(value)
        self.confidence = 1.0
        self.debug_info = {"run_length": n, "excess_sum": total}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.max_bars + self.period - 1, self.return_period + 1)


class TradeCountRatioComponent(SubStrategyComponent):
    """
    Number of trades on bar t against its own prior norm, on every bar:

        raw_value = trade_count[t] / mean(trade_count[t-period .. t-1]) - 1     (bar t excluded from the base)

    At the default (period 30): trade_count[t] / mean(trade_count[t-30 .. t-1]) - 1.
    Range and sign: -1 and up, unbounded above (the base excludes bar t), signed around 0, no direction.
    It is 0 when bar t trades its usual number of times. It grows continuously as the count rises above
    its prior mean, and it is negative on a thinner bar.
    Warm-up: period + 1 rows, bar t included.

    NaN: a NaN trade_count on bar t or in the base (a bar without trades, a coin without counts), or a
    missing `trade_count` column, gives NaN. A base mean not above 0 gives NaN (never on real bars).
    Building the component raises for a period that is not an integer >= 1.

    WHY THIS CANNOT LEAK: it reads only the `trade_count` column of the last period + 1 rows of data
    (bars t-period .. t). A bar's trade count is known at that bar's close.
    """

    consumes_feeds = ("trade_count",)

    def __init__(self, name="TradeCountRatio", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 30)
        if isinstance(p, bool):
            raise ValueError(f"TradeCountRatioComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"TradeCountRatioComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"TradeCountRatioComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "trade_count" not in data.columns:
            self._raw_value = float("nan")
            self.confidence = 1.0
            self.debug_info = {"error": "missing trade_count column"}
            return
        tc = pd.to_numeric(data["trade_count"], errors="coerce").astype(float)
        current = float(tc.iloc[-1])
        base = tc.iloc[-(self.period + 1):-1]
        if np.isnan(current) or base.isna().any():
            self._raw_value = float("nan")
        else:
            den = float(base.mean())
            if not den > 0:
                self._raw_value = float("nan")
            else:
                self._raw_value = float(current / den - 1.0)
        self.confidence = 1.0
        self.debug_info = {"trade_count": current, "base_mean": float(base.mean(skipna=False))}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1


class SmallTradeBurstScaledReversalComponent(SubStrategyComponent):
    """
    The day's move against itself, in usual one-bar moves, weighted by a burst of many small trades:

        r[j] = close[j] / close[j-1] - 1
        s    = std (ddof 1) of r[j], j = t-vol_period+1 .. t      (bar t's return included)
        M    = -r[t] / s                                          (0 when s = 0)
        C    = trade_count[t] / mean(trade_count[t-count_period] .. trade_count[t-1])   (bar t excluded)
        Z    = (volume[t] / trade_count[t])
               / (sum(volume[t-size_period+1 .. t]) / sum(trade_count[t-size_period+1 .. t])) - 1
        raw_value = M x max(0, C - 1) x max(0, -Z)

    Range and sign: unbounded, signed against the day's move: positive after a fall, negative after a rise.
    It is 0 on a flat day, when today's trade count is at or below its prior mean (C <= 1), or when today's
    average trade size is at or above its usual size (Z >= 0). max(0, C - 1) is 0 and up; max(0, -Z) is 0 to
    below 1. Graded: it grows with the move, the count jump and the size drop.
    Warm-up: max(vol_period + 1, count_period + 1, size_period) rows, bar t included (31 at the defaults).
    NaN: a NaN close, volume or trade_count among the rows read, or a missing trade_count column, gives NaN
    whatever the gates. A bar without trades has no count, and APT has none. A close not above 0, a count base
    mean not above 0, a trade_count[t] not above 0 or a size base not above 0 gives NaN (never on real bars).
    s = 0 gives 0.

    WHY THIS CANNOT LEAK: it reads close over the last vol_period + 1 rows. It reads trade_count over the last
    max(count_period + 1, size_period) rows, and volume over the last size_period rows. All of those rows end
    at bar t, the last row of data, and every value is known at that bar's close.
    """

    consumes_feeds = ("trade_count",)

    def __init__(self, name="SmallTradeBurstScaledReversal", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})

        def _int(key, default, low):
            val = self.parameters.get(key, default)
            if isinstance(val, bool):
                raise ValueError(f"SmallTradeBurstScaledReversalComponent: {key} must be an integer >= {low}, got {val!r}")
            try:
                iv = int(val)
            except (TypeError, ValueError):
                raise ValueError(f"SmallTradeBurstScaledReversalComponent: {key} must be an integer >= {low}, got {val!r}")
            if iv != val or iv < low:
                raise ValueError(f"SmallTradeBurstScaledReversalComponent: {key} must be an integer >= {low}, got {val!r}")
            return iv

        self.vol_period = _int("vol_period", 30, 2)
        self.count_period = _int("count_period", 30, 1)
        self.size_period = _int("size_period", 30, 2)
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        self.confidence = 1.0
        if "trade_count" not in data.columns:
            self._raw_value = float("nan")
            return
        nan = float("nan")
        close = data["close"].astype(float).to_numpy()
        vol = data["volume"].astype(float).to_numpy()
        tc = data["trade_count"].astype(float).to_numpy()

        cl = close[-(self.vol_period + 1):]
        if np.isnan(cl).any() or not (cl > 0).all():
            self._raw_value = nan
            return
        rets = cl[1:] / cl[:-1] - 1.0
        s = float(np.std(rets, ddof=1))
        r_t = float(rets[-1])

        cur_tc = tc[-1]
        cbase = tc[-(self.count_period + 1):-1]
        sv = vol[-self.size_period:]
        stc = tc[-self.size_period:]
        if (np.isnan(cur_tc) or np.isnan(cbase).any() or np.isnan(sv).any()
                or np.isnan(stc).any()):
            self._raw_value = nan
            return
        cmean = float(cbase.mean())
        sum_v = float(sv.sum())
        sum_tc = float(stc.sum())
        if not cmean > 0 or not cur_tc > 0 or not sum_v > 0 or not sum_tc > 0:
            self._raw_value = nan
            return
        count_ratio = float(cur_tc) / cmean
        size_excess = (float(vol[-1]) / float(cur_tc)) / (sum_v / sum_tc) - 1.0

        move = -r_t / s if s > 0 else 0.0
        count_factor = max(0.0, count_ratio - 1.0)
        size_factor = max(0.0, -size_excess)
        self._raw_value = float(move * count_factor * size_factor)
        self.debug_info = {"scaled_move": move, "count_ratio": count_ratio,
                           "size_excess": size_excess, "std": s}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return max(self.vol_period + 1, self.count_period + 1, self.size_period)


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


class OtherCoinsFallShareComponent(SubStrategyComponent):
    """
    Breadth of the run's coins over `period` bars, on every bar:

        candidates = the other coins k of the run's list (columns other_close_<k>), plus the traded coin
                     (column close) with coins = "all"
        a candidate is counted when its close is finite at bar t and at bar t-period; N = number counted
        U = counted coins with close[t] > close[t-period]
        D = counted coins with close[t] < close[t-period]
        side = "down" (default): F = D, O = U;   side = "up": F = U, O = D
        form = "share" (default): raw_value = F / N
        form = "centred":         raw_value = F / N - 0.5
        form = "net":             raw_value = (F - O) / N

    Range: "share" 0 to 1 (steps of 1/N), "centred" -0.5 to +0.5, "net" -1 to +1. All are signed or one-sided
    as stated: "down" grows with a broad fall, "up" with a broad rise. An unchanged coin is counted in N but on
    neither side. The defaults (side "down", coins "others", form "share") are the original output, unchanged.
    Warm-up: period + 1 rows, bar t included.

    WHY THIS CANNOT LEAK: it reads only the other_close_<k> columns (and close with coins "all") at the last
    row of data (bar t) and at the row period bars before it; each coin's close at a bar is known at that
    bar's close.

    NaN: a coin with a NaN close at either bar is not counted; when no coin is counted (no other_close_ column
    with "others", or every candidate missing at one of the two bars) the output is NaN.
    Building the component raises for a period that is not an integer >= 1, a side other than "down" or "up",
    coins other than "others" or "all", or a form other than "share", "centred" or "net".
    """

    consumes_feeds = ("other_coins",)

    def __init__(self, name="OtherCoinsFallShare", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        p = self.parameters.get("period", 20)
        if isinstance(p, bool):
            raise ValueError(f"OtherCoinsFallShareComponent: period must be an integer >= 1, got {p!r}")
        try:
            p_int = int(p)
        except (TypeError, ValueError):
            raise ValueError(f"OtherCoinsFallShareComponent: period must be an integer >= 1, got {p!r}")
        if p_int != p or p_int < 1:
            raise ValueError(f"OtherCoinsFallShareComponent: period must be an integer >= 1, got {p!r}")
        self.period = p_int
        self.side = self.parameters.get("side", "down")
        if self.side not in ("down", "up"):
            raise ValueError(f"OtherCoinsFallShareComponent: side must be 'down' or 'up', got {self.side!r}")
        self.coins = self.parameters.get("coins", "others")
        if self.coins not in ("others", "all"):
            raise ValueError(f"OtherCoinsFallShareComponent: coins must be 'others' or 'all', got {self.coins!r}")
        self.form = self.parameters.get("form", "share")
        if self.form not in ("share", "centred", "net"):
            raise ValueError(
                f"OtherCoinsFallShareComponent: form must be 'share', 'centred' or 'net', got {self.form!r}")
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        cols = [c for c in data.columns if str(c).startswith("other_close_")]
        if self.coins == "all":
            cols = ["close"] + cols
        n = 0
        up = 0
        down = 0
        for c in cols:
            col = pd.to_numeric(data[c], errors="coerce").astype(float)
            a = float(col.iloc[-1])
            b = float(col.iloc[-1 - self.period])
            if not (np.isfinite(a) and np.isfinite(b)):
                continue
            n += 1
            if a > b:
                up += 1
            elif a < b:
                down += 1
        if n == 0:
            self._raw_value = float("nan")
        else:
            f = up if self.side == "up" else down
            o = down if self.side == "up" else up
            if self.form == "net":
                self._raw_value = float((f - o) / n)
            elif self.form == "centred":
                self._raw_value = float(f / n - 0.5)
            else:
                self._raw_value = float(f / n)
        self.confidence = 1.0
        self.debug_info = {"counted": n, "up": up, "down": down, "side": self.side, "form": self.form}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period + 1
