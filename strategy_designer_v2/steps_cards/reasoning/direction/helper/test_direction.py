"""Tests of the direction step (card: ../card.md) on the why's toy frames and on a need with named coin groups."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parents[1]
for p in ("why", "need", "direction"):
    sys.path.insert(0, str(R / p / "helper"))
import why as W  # noqa: E402
import chain as C  # noqa: E402
import test_why as T  # noqa: E402
import need as N  # noqa: E402
import direction as DR  # noqa: E402


def chain_and_need(**kw):
    x = T.toy(**kw)
    c = W.build(C.with_groups(x), {})
    return c, N.build(c, x)


def test_one_requirement_per_measured_part_and_nothing_filtered():
    c, need = chain_and_need(hold=True)
    d = DR.build(c, need)
    assert d["requirements"][0]["part"] == "the side held"
    assert sorted(r["part"] for r in d["requirements"][1:]) == sorted(N.KINDS)


def test_the_words_are_the_requirements_and_nothing_else():
    c, need = chain_and_need()
    d = DR.build(c, need)
    d["words"] = DR.words(d)
    for r in d["requirements"]:
        if r["so"] != "no requirement":
            assert r["so"] in d["words"] and r["because"] in d["words"]
    assert "Component" not in d["words"]


def test_where_comes_from_the_coin_groups_the_why_named():
    c, need = chain_and_need()
    need["metric"]["by coin group"] = [
        {"coins": "coins moving on their own", "points": -10.0, "by kind": {"signals": -7.0, "holding periods": -3.0, "the trade gate": 0.0}},
        {"coins": "more volatile coins", "points": -4.0, "by kind": {"signals": -2.0, "holding periods": -2.0, "the trade gate": 0.0}}]
    d = DR.build(c, need)
    assert d["where"] == "coins moving on their own and more volatile coins"
    sig = next(r for r in d["requirements"] if r["part"] == "signals")
    assert "-7.0" in sig["because"] and "coins moving on their own" in sig["because"]


def test_no_coin_named_means_all_coins_and_no_box():
    c, need = chain_and_need()
    d = DR.build(c, need)
    assert d["where"] == "all the portfolio's coins"
    assert "--target-box" not in DR.command("c", "words.txt", 40)
    assert "--need c " in DR.command("c", "words.txt", 40)            # the run is judged against its campaign's need
