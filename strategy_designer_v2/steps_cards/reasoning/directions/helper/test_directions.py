"""Tests of the chain (../card.md): the step back's bounds (no rejected left, turns, budget), the theme and the command
of a direction, the register's states. Stub steps: no model call, no records."""
import json, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import directions as dr  # noqa: E402


class Fake:
    """A chain with `n_places` pairs with room; each step 2 call (cost c) writes `per_call` of the places left."""

    def __init__(self, tmp, cost=0.5, n_places=5, per_call=2):
        self.dir, self.journal = tmp, tmp / "journal.jsonl"
        self.cost, self.n, self.per, self.written, self.call_recs, self.roomed = cost, n_places, per_call, 0, [], 0

    def pairs(self):
        return []

    def calls(self):
        return self.call_recs

    def places_left(self):
        return list(range(self.n - self.written))

    def hypotheses(self):
        self.written = min(self.n, self.written + self.per)
        rec = {"turn": len(self.call_recs) + 1, "cost": self.cost}
        self.call_recs.append(rec)
        with self.journal.open("a") as f:
            f.write(json.dumps({"usd": self.cost}) + "\n")
        return rec

    def room(self):
        self.roomed += 1


def test_it_stops_when_every_pair_with_room_has_its_hypothesis(tmp_path):
    ch = Fake(tmp_path, n_places=5, per_call=2)
    assert dr.steps_3_2_3(ch, 5, None) == "every pair with room has its hypothesis"
    assert len(ch.call_recs) == 3 and ch.roomed == 1


def test_it_stops_at_the_turn_count(tmp_path):
    ch = Fake(tmp_path, n_places=9, per_call=2)
    assert dr.steps_3_2_3(ch, 3, None).startswith("turn count reached (3); 3 pairs") and ch.roomed == 1


def test_it_does_not_start_a_call_that_could_pass_the_budget(tmp_path):
    ch = Fake(tmp_path, cost=0.8, n_places=20, per_call=1)
    r = dr.steps_3_2_3(ch, 10, 2.0)
    assert r.startswith("budget") and len(ch.call_recs) == 2 and dr.spent(ch) == pytest.approx(1.6)


def test_the_theme_and_the_command():
    h = {"behaviour": "Sharp falls  rebound within days; wrong if they keep falling.", "information": "price + volume",
         "position": "rise without cost"}
    t = dr.theme_text(h, {"bar": "In falling agitated, long, the strategies the portfolio holds make +1.00 points."})
    assert t.startswith("Sharp falls rebound within days") and "The information it reads: price + volume." in t
    assert "stays out of the portfolio's deepest falls" in t and t.endswith("+1.00 points.")
    c = dr.command("camp", "H004", "falling agitated, long", dr.STEP / "camp_run" / "H004.theme.txt")
    assert "--run camp_h004_run" in c and '--target-box "falling agitated, long"' in c
    assert "strategy_designer_v2/steps_cards/reasoning/directions/camp_run/H004.theme.txt" in c


def test_every_position_has_its_words():
    assert set(dr.POSITION_WORDS) == {"both ways", "rise without cost", "rise with cost", "hedge"}
