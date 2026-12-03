"""The simulated exchange account of the `backtest` and `mock` modes (live_preparation/02_modes.md, 02_execution.md).

It plays Kraken Futures' account: cash in USD and one signed quantity per coin's linear perpetual (1 contract = 1
coin). An order fills at the given price moved by the coin's slippage (a buy pays more, a sell gets less, as the
backtest's MockExecutionHandler does) and pays the fee on the filled amount (both from config/cost_model.json, Kraken
futures). The account's total is the cash plus every position at its mark: a linear perpetual's value.

Why this cannot leak: it fills at the price the caller gives (the last completed hour's close) and knows nothing else.
"""
from __future__ import annotations

from config.cost_model import resolve_cost_model

VENUE = ("kraken", "futures")


class SimulatedAccount:
    def __init__(self, start_value: float, coins, cost_model_path: str | None = None):
        self.cash = float(start_value)
        self.positions = {c: 0.0 for c in coins}
        self.marks = {}            # each coin's last price seen: what the account is valued at between two starts
        kwargs = {"path": cost_model_path} if cost_model_path else {}
        fee_bps, _ = resolve_cost_model(*VENUE, **kwargs)
        self.fee_rate = fee_bps / 10000
        self.slippage = {c: resolve_cost_model(*VENUE, symbol=c, **kwargs)[1] / 10000 for c in coins}

    def position(self, coin: str) -> float:
        return self.positions[coin]

    def total(self, marks: dict) -> float:
        self.marks.update(marks)
        return self.cash + sum(q * self.marks[c] for c, q in self.positions.items() if q)

    def fill(self, coin: str, qty: float, price: float) -> dict:
        """Fill a market order of `qty` coins (+ buy, - sell) at `price`, with slippage and fee."""
        filled = price * (1 + self.slippage[coin]) if qty > 0 else price * (1 - self.slippage[coin])
        fee = abs(qty) * filled * self.fee_rate
        self.cash -= qty * filled + fee
        # the exchange holds whole steps: no float remainder (e.g. 1e-17 BTC) survives the sum of fills
        self.positions[coin] = round(self.positions[coin] + qty, 12)
        self.marks[coin] = price
        return {"qty": qty, "price": filled, "fee": fee}
