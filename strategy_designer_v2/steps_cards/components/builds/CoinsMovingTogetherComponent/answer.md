# CoinsMovingTogetherComponent: night20261218_market_raw | the raw layer (no plan: built with the layer) | CoinsMovingTogetherComponent

## attempt 1 (written by hand 2026-12-18 with the raw layer, not by the step's model; runs/NIGHT_20261218_MARKET_RAW_RUN.md)

answer: built
class: CoinsMovingTogetherComponent
settings: {"period": 20}
reason: New with the raw layer: no component says how many of the run's coins move together (the night's research question 3: how many coins move together on a bar and what follows for one coin). The fewest measure: the share rising minus the share falling, averaged over a window; holds for any list size.

table: Feed-based components (non-OHLCV data)
row: | `CoinsMovingTogetherComponent` | `period` (20) | mean over the last `period` rows of (coins that rose − coins that fell) / coins counted, over the traded coin and the other coins of the run's list (a coin unchanged counts in neither) | −1 (every coin fell at every row) to +1 (every coin rose at every row); near 0 when the coins split: how broad the market's move is, whatever its size. Measured (2026-12-18, the 25 portfolio coins as the list, each as the traded coin): `period` 20 on 1d bars, 98 % of values between −0.285 and +0.352 (80 % between −0.156 and +0.202); `period` 24 on 1h bars, −0.239 to +0.247 (80 %: −0.141 to +0.145) | graded | share of coins (dimensionless) | `period` + 1 (21) | `close` and the feed family `other_coins` (the other coins of the run's list, raw: the strategy needs it, the engine adds it, `common/run_coins.md`). A row where no coin counts gives NaN | breadth of the run's market: how many coins move together. Opens "macro and other markets" |

```python class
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
```

```python hand
def _closes(df, t):
    """The traded coin's close and the other coins' closes at row t (the columns other_close_<k>, k in order)."""
    ks = sorted(int(c[len("other_close_"):]) for c in df.columns if c.startswith("other_close_"))
    row = df.iloc[t]
    return float(row["close"]), [float(row[f"other_close_{k}"]) for k in ks]


def _move(now, then):
    if now == now and then == then and now > 0 and then > 0:
        return math.log(now) - math.log(then)
    return float("nan")


def _moves(df, t):
    """(the traded coin's move at row t, the other coins' moves at row t): log(close t / close t - 1), NaN when a close
    is missing or not above 0."""
    o1, others1 = _closes(df, t)
    o0, others0 = _closes(df, t - 1)
    return _move(o1, o0), [_move(a, b) for a, b in zip(others1, others0)]


def _market(df, t):
    own, others = _moves(df, t)
    counted = [x for x in [own] + others if x == x]
    return sum(counted) / len(counted) if counted else float("nan")


def hand(df, params):
    n = int(params.get("period", 20))
    t = len(df) - 1
    shares = []
    for k in range(n):
        own, others = _moves(df, t - k)
        counted = [x for x in [own] + others if x == x]
        if not counted:
            return float("nan")
        shares.append((sum(1 for x in counted if x > 0) - sum(1 for x in counted if x < 0)) / len(counted))
    return sum(shares) / n
```

classing: {"information": "macro and other markets", "reading": "level", "source_of_return": "by sign", "direction": "+1", "signal_form": "", "method": "one rule", "why": "the share of the run's coins that rose minus the share that fell, averaged over a window: how broad the market's move is"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 191 classes: passed
real data (component_harness.check_real_data, daily, every cached Kraken coin as the list, each as the traded coin, from its first bar where another coin has a close): every check passed (a finite value on every bar once warm, every coin, 3 settings)
measured spread (the 25 portfolio coins as the list): in the catalogue row
the bot's suite: see runs/NIGHT_20261218_MARKET_RAW_RUN.md, stage 4
