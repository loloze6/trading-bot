"""The market a strategy reads (trading-bot/config/market.yaml, data/market.py; 2026-12-17) is the portfolio group:
every universe coin not in the final group, so a strategy never reads a final coin through the market. When the next
final draw changes the groups, this test fails until the market's list follows."""
from pathlib import Path

import yaml

import coins

MARKET = Path(__file__).resolve().parents[3] / "trading-bot" / "config" / "market.yaml"


def test_the_market_is_the_portfolio_group_and_holds_no_final_coin():
    listed = yaml.safe_load(MARKET.read_text())["coins"]
    assert sorted(listed) == sorted(coins.portfolio_group())
    assert not set(listed) & set(coins.FINAL)
