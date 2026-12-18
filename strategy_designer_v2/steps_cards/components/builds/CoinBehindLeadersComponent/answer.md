# CoinBehindLeadersComponent: night20261218_market_raw | the raw layer (no plan: built with the layer) | CoinBehindLeadersComponent

## attempt 1 (written by hand 2026-12-18 with the raw layer, not by the step's model; runs/NIGHT_20261218_MARKET_RAW_RUN.md)

answer: built
class: CoinBehindLeadersComponent
settings: {"period": 20}
reason: New with the raw layer: no component compares a coin with the coins that moved most (the night's research question 4: leaders and laggards). The fewest measure: the move of the leading third of the other coins minus the coin's; a third holds for any list size.

table: Feed-based components (non-OHLCV data)
row: | `CoinBehindLeadersComponent` | `period` (20) | the average move over the period of the leaders − the coin's move over the period; a coin's move = log(close[t] / close[t-`period`]); the leaders = the third of the other coins with the largest move (ceil(n / 3) of the n other coins with a move) | unbounded, signed; above 0 when the leading coins rose more than the coin (the coin has not followed yet), below 0 when the coin moved more than even the leaders. Measured (2026-12-18, the 25 portfolio coins as the list, each as the traded coin): `period` 20 on 1d bars, 98 % of values between −0.395 and +0.661 (80 % between −0.049 and +0.334); `period` 24 on 1h bars, −0.093 to +0.132 (80 %: −0.009 to +0.071) | graded | log return | `period` + 1 (21) | `close` and the feed family `other_coins` (the other coins of the run's list, raw: the strategy needs it, the engine adds it, `common/run_coins.md`). The coin's move missing, or no other coin with a move over the period, gives NaN | leaders and laggards among the run's coins: a third of the other coins, for any list size. Opens "compared with other assets at the same time" |

```python class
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
    o1, others1 = _closes(df, t)
    o0, others0 = _closes(df, t - n)
    own = _move(o1, o0)
    moved = sorted(x for x in (_move(a, b) for a, b in zip(others1, others0)) if x == x)
    if own != own or not moved:
        return float("nan")
    k = math.ceil(len(moved) / 3)
    return sum(moved[-k:]) / k - own
```

classing: {"information": "price + macro and other markets", "reading": "move", "source_of_return": "relative value between assets", "direction": "0", "signal_form": "", "method": "one rule", "why": "the average move of the third of the run's other coins that moved most, minus the coin's move, over a window: how far the coin is behind the leaders"}

checks:
standard checks (tests/test_built_components.py: warm-up, hand computation at 3 bars x 3 settings, engine as a forecast source, validator in a strategy and in a regime rule): passed
catalogue: one row per class, 191 classes: passed
real data (component_harness.check_real_data, daily, every cached Kraken coin as the list, each as the traded coin, from its first bar where another coin has a close): every check passed, from the bar after which another coin always has a close (as CoinRankAmongCoinsComponent: a first run gave NaN on 264 and 6 bars of BTC and LTC in 2013-15)
measured spread (the 25 portfolio coins as the list): in the catalogue row
the bot's suite: see runs/NIGHT_20261218_MARKET_RAW_RUN.md, stage 4
