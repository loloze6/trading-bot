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
