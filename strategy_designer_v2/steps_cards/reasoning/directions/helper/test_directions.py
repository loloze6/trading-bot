"""Tests of the chain (../card.md): the step back's bounds (no rejected left, turns, budget), the theme and the command
of a direction, the register's states. Stub steps: no model call, no records."""
import json, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import directions as dr  # noqa: E402


class Fake:
    """A chain whose step 2 writes one hypothesis per call (cost c) and whose step 3 rejects the first `rejects`."""

    def __init__(self, tmp, cost=0.5, rejects=99):
        self.dir, self.journal = tmp, tmp / "journal.jsonl"
        self.cost, self.rejects, self.hs, self.vs, self.call_recs = cost, rejects, [], [], []

    def calls(self):
        return self.call_recs

    def hypotheses(self, step_back):
        hid = f"H{len(self.hs) + 1:03d}"
        parent = self.unanswered()[0]["hypothesis"] if step_back else None
        self.hs.append({"id": hid, "parent": parent})
        rec = {"turn": len(self.call_recs) + 1, "cost": self.cost}
        self.call_recs.append(rec)
        with self.journal.open("a") as f:
            f.write(json.dumps({"usd": self.cost}) + "\n")
        return rec

    def room(self):
        for h in self.hs[len(self.vs):]:
            self.vs.append({"hypothesis": h["id"], "room": len(self.vs) >= self.rejects})

    def verdicts(self):
        return self.vs

    def unanswered(self):
        parents = {h["parent"] for h in self.hs}
        return [v for v in self.vs if not v["room"] and v["hypothesis"] not in parents]


def test_it_stops_when_no_rejected_is_left(tmp_path):
    ch = Fake(tmp_path, rejects=1)
    assert dr.steps_2_and_3(ch, 5, None) == "no rejected hypothesis left to answer"
    assert [h["parent"] for h in ch.hs] == [None, "H001"]


def test_it_stops_at_the_turn_count(tmp_path):
    ch = Fake(tmp_path)
    assert dr.steps_2_and_3(ch, 3, None) == "turn count reached (3)" and len(ch.hs) == 3


def test_it_does_not_start_a_call_that_could_pass_the_budget(tmp_path):
    ch = Fake(tmp_path, cost=0.8)
    r = dr.steps_2_and_3(ch, 10, 2.0)
    assert r.startswith("budget") and len(ch.hs) == 2 and dr.spent(ch) == pytest.approx(1.6)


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
