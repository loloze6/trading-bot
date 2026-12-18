# CoinRankAmongCoinsComponent: night20261217_market_layer | the market layer (no plan: built with the layer) | CoinRankAmongCoinsComponent

## attempt 1 (written by hand with the layer, not by the step's model)

answer: built
class: CoinRankAmongCoinsComponent
settings: {"period": 20}
reason: No component places the coin among the other coins. The market layer gives each bar the coin's place among the market's other coins (`coin_rank`); this class averages it over a window, centred on 0, the fewest component that opens "compared with other assets at the same time".

table: Feed-based components (non-OHLCV data)
row: | `CoinRankAmongCoinsComponent` | `period` (20) | mean of `coin_rank` over the last `period` rows − 0.5. `coin_rank` at a bar: the share of the market's other coins whose move over that bar was below the coin's (a tie counts half) | −0.5 (the weakest coin at every bar) to +0.5 (the strongest at every bar); 0 in the middle on average | graded | share of coins (dimensionless) | `period` (20) | `coin_rank` (a feed). A missing column or a NaN among the last `period` rows (no move of its own, or no other coin counted) gives NaN | a cross-section: the coin compared with the other coins at the same time. Opens "compared with other assets at the same time" |

```python class
class CoinRankAmongCoinsComponent(SubStrategyComponent):
    """
    The coin's average place among the market's coins over the last `period` bars, on every bar:

        raw_value = mean of coin_rank over the last period rows (bar t included) - 0.5

    coin_rank is, at one bar, the share of the market's other coins whose move was below the coin's (a tie counts
    half): 0 the weakest, 1 the strongest (data/market.py). raw_value runs from -0.5 (the weakest at every bar) to
    +0.5 (the strongest at every bar); 0 when the coin was in the middle on average. A cross-section: the coin
    compared with the other coins at the same time.
    Warm-up: period rows. NaN: a missing or NaN coin_rank among the last period rows gives NaN (the coin had no move,
    or no other coin counted, at that bar).

    WHY THIS CANNOT LEAK: it reads only the coin_rank column of the last period rows, bar t included; the coin_rank of
    bar t compares the moves of bar t (the coin's and the market's coins'), all known at bar t's close (the feed's
    window is one bar; DataManager's causality guard refuses a later one).
    """

    consumes_feeds = ("coin_rank",)

    def __init__(self, name="Coin rank among coins", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self.period = _market_period("CoinRankAmongCoinsComponent", self.parameters.get("period", 20))
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = 0.0
        self.debug_info = {}
        if not self.is_ready():
            return
        if "coin_rank" not in data.columns:
            self._raw_value = float("nan")
            self.debug_info = {'nan_policy': 'propagate_invalid', 'reason': 'coin_rank_missing'}
            return
        r = data['coin_rank'].astype(float).iloc[-self.period:].to_numpy()
        self._raw_value = float(r.mean() - 0.5) if not np.isnan(r).any() else float("nan")
        self.confidence = 1.0
        self.debug_info = {'period': self.period}

    def is_ready(self):
        return self.data is not None and len(self.data) >= self.get_required_periods()

    def get_required_periods(self):
        return self.period
```

```python hand
def hand(df, params):
    n = int(params.get("period", 20))
    r = [float(x) for x in list(df["coin_rank"])]
    total = 0.0
    for k in range(n):
        x = r[len(r) - 1 - k]
        if x != x:
            return float("nan")
        total = total + x
    return total / n - 0.5
```

classing: {"information": "price + macro and other markets", "reading": "level", "source_of_return": "relative value between assets", "direction": 0, "signal_form": "", "method": "one rule", "why": "the coin's average place among the market's coins by their moves over each bar, minus one half: a ranking at each moment"}

checks:
standard checks (tests/test_built_components.py): passed
catalogue: passed
real data (daily, the 25 market coins): from 2016, 61,946 bars, 0 without a finite value once warm, 3 settings; over the whole files 6 failures (BTC 529 of 4,662 bars, LTC 49, all in 2013-2015, when the market held 0 to 2 coins and no other coin had a move that day: NaN by definition, no coin to compare with)
the bot's suite: see runs/NIGHT_20261217_MARKET_LAYER_RUN.md, stage 4

## attempt 2 (rebuilt by hand 2026-12-18 with the raw layer, not by the step's model; runs/NIGHT_20261218_MARKET_RAW_RUN.md)

answer: built
class: CoinRankAmongCoinsComponent
settings: {"period": 20}
reason: Rebuilt on the run's other coins, raw: the coin's rank among the run's other coins, computed in the component from their closes.

table: Feed-based components (non-OHLCV data)
row: | `CoinRankAmongCoinsComponent` | `period` (20) | mean over the last `period` rows of the coin's rank − 0.5; the rank at a row = the share of the other coins counted there whose move is below the coin's (a tie counts half) | −0.5 (the weakest at every row) to +0.5 (the strongest at every row); 0 in the middle on average. Averaging pulls it to the middle: Measured (2026-12-18, the 25 portfolio coins as the list, each as the traded coin): `period` 20 on 1d bars, 98 % of values between −0.152 and +0.165 (80 % between −0.083 and +0.085); `period` 24 on 1h bars, −0.130 to +0.136 (80 %: −0.068 to +0.070): a regime threshold of ±0.3 is never reached | graded | share of coins (dimensionless) | `period` + 1 (21) | `close` and the feed family `other_coins` (the other coins of the run's list, raw: the strategy needs it, the engine adds it, `common/run_coins.md`). A row where the coin has no move or no other coin counts gives NaN | a cross-section: the coin compared with the run's other coins over the same bars. Opens "compared with other assets at the same time" |

```python class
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
    ranks = []
    for k in range(n):
        own, others = _moves(df, t - k)
        counted = [x for x in others if x == x]
        if own != own or not counted:
            return float("nan")
        below = sum(1.0 for x in counted if x < own) + sum(0.5 for x in counted if x == own)
        ranks.append(below / len(counted))
    return sum(ranks) / n - 0.5
```

classing: {"information": "price + macro and other markets", "reading": "level", "source_of_return": "relative value between assets", "direction": "0", "signal_form": "", "method": "one rule", "why": "the coin's average place among the run's other coins by their moves over each bar, minus one half: a ranking at each moment"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 191 classes: passed
real data (component_harness.check_real_data, daily, every cached Kraken coin as the list, each as the traded coin, from its first bar where another coin has a close): every check passed, from the bar after which another coin always has a close (a first run from the first bar with any other coin: BTC and LTC in 2013-15, when the list had one or two other coins with empty days, gave NaN on 631 and 131 bars at period 60: an honest no-market, the harness rule changed for the family)
measured spread (the 25 portfolio coins as the list): in the catalogue row
the bot's suite: see runs/NIGHT_20261218_MARKET_RAW_RUN.md, stage 4
