"""The night's coin-selection data (record: ../../NIGHT_20261217_COIN_SELECTION_RUN.md): the live portfolio v8's
return on each coin, day by day, before and after the coin's measured cost of trading, at unit size (no coin factor
yet: the factor is applied by the tests, measured on the choice period only).

Coins read (common/data_use.md; the final group XLM, SOL, DASH, UNI, LINK, FET, SHIB is never read):
- the portfolio group's coins that have a step 9 common record and a measured cost (the venue's order book,
  runs/coin_choice_replay/coins.csv): AAVE ADA ALGO ATOM AVAX BCH BTC CRV DOGE DOT ETH FIL GRT INJ LDO LTC NEAR TRX XRP,
  and ZEC, XMR (excluded from live by the operator's risk filter: kept as data only, flagged);
- the 9 coins the coin-choice replay ran v8 on (ALICE APT ARB AXS BAT CFX ICP PAXG QNT): their coin-days are
  runs/coin_choice_replay/coin_days_tool_records.csv.gz (the records themselves are git-ignored and absent here).
Not read: ONDO, PEPE, SUI, TAO (no measured cost), MANA (no record), the final coins.

Per (day, coin), with w_b the version's weights (rule 5) and the records' fields (live_preparation backtest.book_days):
  gross = sum_b w_b * (ret_b + turn_b * engine_cost_c)      the engine's costs added back (backtest.charge)
  turn  = sum_b w_b * turn_b                                 the share of the coin's money traded that day
  cost  = fee + half the book spread + slippage at 25 USD   the coin's measured cost of one trade
  net   = gross - turn * cost
  active = some book held a position at the previous close
A book without a record that day adds 0 (as portfolio_book.Book.daily).

Why this cannot leak: it reads finished records (each bar's position decided by the engine on data to that bar's
close) and one measured cost per coin (the order books of 2026-12-07: a cost known today, applied to every year, as
the live backtest does; a coin's cost is a stable criterion, topic 69). Nothing here chooses a coin.
"""
import sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
REPO = STEPS.parents[1]
sys.path.insert(0, str(REPO / "live_preparation/coin_choice/helper"))
import backtest as bt  # noqa: E402
import coins as coin_rules  # noqa: E402

PORTFOLIO = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ",
             "LDO", "LTC", "NEAR", "TRX", "XRP"]
EXCLUDED = ["ZEC", "XMR"]                     # the operator's risk filter (topic 69, filter 4): data only
NEW = ["ALICE", "APT", "ARB", "AXS", "BAT", "CFX", "ICP", "PAXG", "QNT"]
ALL = PORTFOLIO + EXCLUDED + NEW


def main():
    assert not set(ALL) & set(coin_rules.FINAL), "a final coin would be read"
    cd, weights = bt.coin_days("v8", PORTFOLIO + EXCLUDED)
    tool = pd.read_csv(STEPS / "runs/coin_choice_replay/coin_days_tool_records.csv.gz", parse_dates=["day"])
    tool = tool[tool.coin.isin([c + "USD" for c in NEW]) & tool.book.isin(weights)]
    cd = pd.concat([cd.drop(columns="source"), tool.drop(columns="source")], ignore_index=True)
    cd["day"] = pd.to_datetime(cd.day)
    cd["w"] = cd.book.map(weights)
    cd["c"] = cd.coin.str[:-3]
    eng = {c: bt.engine_cost(c) for c in ALL}
    cd["g"] = cd.w * (cd.ret + cd.turn * cd.c.map(eng))
    cd["t"] = cd.w * cd.turn
    cd["held"] = (cd.prev_pos.fillna(0).abs() > 1e-9) & (cd.w > 0)
    out = cd.groupby(["day", "c"]).agg(window=("window", "first"), gross=("g", "sum"), turn=("t", "sum"),
                                       active=("held", "any"), books=("book", "nunique")).reset_index()
    venue = pd.read_csv(STEPS / "runs/coin_choice_replay/coins.csv").set_index("coin")
    cost = {c: venue.loc[c, "fee"] + 0.5 * venue.loc[c, "spread"] + venue.loc[c, "slip25"] for c in ALL}
    out["cost"] = out.c.map(cost)
    out["net"] = out.gross - out.turn * out.cost
    out = out.rename(columns={"c": "coin"})
    out.to_csv(HERE / "coin_days.csv.gz", index=False, float_format="%.8g")
    s = out.groupby("coin").agg(days=("day", "size"), first=("day", "min"), last=("day", "max"),
                                cost_bps=("cost", lambda x: x.iloc[0] * 1e4), turn_year=("turn", lambda x: x.mean() * 365))
    print(s.round(2).to_string())
    print("weights sum", round(sum(weights.values()), 4), "books", len(weights))


if __name__ == "__main__":
    main()
