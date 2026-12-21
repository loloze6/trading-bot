"""The coins with data and their folds (data_coins.py): the card's list is the rendering of today's files; step 7 lets a
line name exactly the coins with a daily file (line E37, 2026-12-21)."""
import sys
from pathlib import Path

import data_coins as D


def test_the_card_s_list_is_the_files_rendering():
    assert D.card_block(D.CARD.read_text(encoding="utf-8")) == D.render()


def test_the_coins_are_the_daily_files_and_hold_the_hand_list_s_19():
    cs = D.coins()
    assert len(cs) == len(list(D.C.DATA.glob("kraken_*USD_1d.csv"))) >= 66
    hand = "BTC ETH LTC XMR XRP ZEC ADA DOGE LINK TRX UNI AAVE AVAX SOL INJ NEAR SUI TAO ONDO".split()
    assert set(hand) <= set(cs)


def test_a_coin_s_windows_follow_data_use_s_rule():
    """BTC is used in every window of the four folds; SUI (first day 2023-05-03) in fold A's last window and all of D."""
    fw = D.folds()
    assert {f: len(v) for f, v in D.windows("BTC", fw).items()} == {"A": 6, "B": 6, "C": 6, "D": 6}
    sui = D.windows("SUI", fw)
    assert sui["A"] == ["2023-09"] and len(sui["D"]) == 6 and not sui["B"] and not sui["C"]


def test_step_7_names_exactly_the_coins_with_data():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "07_common" / "helper"))
    import analyse
    assert analyse.COINS == set(D.coins())
    assert analyse.data_problems("instruments: MANA, BTC; period: folds A, D") == ""      # a coin the hand list left out
    assert analyse.data_problems("instruments: UTC, DVOL; period: folds A") == "UTC, DVOL"  # words of the card, not coins
