"""The steps' picture of the data (common/data_available.md, "What a strategy can read, per information"), rendered
from the information provided (target_box.data_text) into steps 1 and 2 ({{DATA_PROVIDED}}) and idea_definition.md
({{DATA_RULE}}), 2026-12-17. With today's set (price, volume, calendar) it says what the prompts said by hand: one
coin's own bars, never another coin or the market; what becomes provided moves from "cannot read" to "reads"."""
from pathlib import Path

import lib
import target_box as tb

STEPS = Path(__file__).resolve().parents[1]
BASE = ["price", "volume", "calendar"]


def test_today_s_set_reads_one_coin_s_bars_and_never_another_coin_or_the_market():
    t = tb.data_text(BASE)
    reads, cannot = t["DATA_PROVIDED"].split("cannot read", 1)
    assert "open, high, low and close" in reads and "traded volume" in reads and "time of each bar" in reads
    assert "market" not in reads.split("reads only this:", 1)[1]
    assert "the other coins of the run's own list" in cannot and "one named coin's own bars" in cannot
    assert "one coin at a time" in t["DATA_RULE"] and "(price, volume, calendar)" in t["DATA_RULE"]


def test_information_provided_moves_from_cannot_read_to_reads():
    t = tb.data_text(BASE + ["macro and other markets"])
    reads, cannot = t["DATA_PROVIDED"].split("cannot read", 1)
    assert "the other coins of the run's own list" in reads and "the other coins of the run's own list" not in cannot
    assert "one named coin's own bars" in cannot                       # still never testable
    assert "macro and other markets" in t["DATA_RULE"].split(";", 1)[0]


def test_every_row_is_one_information_of_the_standard():
    import idea_category as IC
    rows = tb.md_table(STEPS / "common" / "data_available.md", "## What a strategy can read, per information")
    assert sorted(r[0] for r in rows) == sorted(IC.INFORMATION)


def test_steps_1_and_2_and_the_definition_are_rendered_with_no_placeholder_left():
    lib._RENDERED.clear()
    lib._RENDERED.update(tb.data_text(BASE))
    try:
        for p in ("01_brief/helper/system_prompt.md", "02_ideation/helper/system_prompt.md"):
            text = lib.with_common((STEPS / p).read_text())
            assert "{{DATA_" not in text and "reads only this: price:" in text
        assert "{{" not in lib.with_common("{{IDEA_DEFINITION}}")
    finally:
        lib._RENDERED.clear()
