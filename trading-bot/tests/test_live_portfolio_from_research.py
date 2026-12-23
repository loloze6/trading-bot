"""The live tool that writes a portfolio folder from a research version (live/tools/portfolio_from_research.py;
live_preparation/02_portfolio_config.md, 03_coin_scaling.md, 03_size.md; strategy_designer_v2/steps_cards/common/sizing.md).

`--no-coin-scaling` writes the file as before (v8 on v8_20coins' coins: byte-identical to portfolios/v8_20coins); the
default writes the sizing factors exactly as the research's helper gives them, and the bot loads the result;
`--accepted-fall` moves only the size, in proportion, and the safety stop (the accepted fall itself); the cap is written
as given (3 by default, topic 70).
"""
import json
import sys
from pathlib import Path

import pytest

BOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BOT))
STEPS = BOT.parent / "strategy_designer_v2" / "steps_cards"
V8_20 = BOT / "portfolios" / "v8_20coins"
HELPER = STEPS / "orchestration" / "combine" / "helper" / "sizing.py"
needs_research = pytest.mark.skipif(not (V8_20.exists() and HELPER.exists() and
                                         (STEPS / "orchestration" / "combine" / "portfolios" / "v8").exists()),
                                    reason="research version v8 or its sizing helper missing")


def _coins():
    return [c[:-3] for c in json.loads((V8_20 / "portfolio.json").read_text())["coins"]]


def _build(out, **kw):
    from live.tools.portfolio_from_research import build
    return build("v8", _coins(), out, **kw)


def _for_version(coins, fall):
    sys.path.insert(0, str(HELPER.parent))
    import sizing
    return sizing.for_version("v8", coins, fall)


@needs_research
@pytest.mark.timeout(300)
def test_no_coin_scaling_writes_the_file_as_before(tmp_path):
    out = _build(tmp_path / "pf", coin_scaling=False)
    assert (out / "portfolio.json").read_bytes() == (V8_20 / "portfolio.json").read_bytes()
    ours = sorted(p.name for p in (out / "strategies").iterdir())
    assert ours == sorted(p.name for p in (V8_20 / "strategies").iterdir())
    assert all((out / "strategies" / n).read_bytes() == (V8_20 / "strategies" / n).read_bytes() for n in ours)


@needs_research
@pytest.mark.timeout(300)
def test_the_default_writes_the_helpers_factors_and_the_bot_loads_them(tmp_path):
    from live import portfolio as pf
    out = _build(tmp_path / "pf")
    doc = json.loads((out / "portfolio.json").read_text())
    f = _for_version([c + "USD" for c in _coins()], 0.40)
    b = doc["coin_scaling"]
    assert b == {"on": True, "measured_on": f["measured_on"], "daily_target": f["reference_daily_vol"],
                 "correlation_factor": f["correlation_factor"], "coin_scalar": f["coin_factor"],
                 "default_scalar": f["default_coin_factor"]}
    assert doc["size"] == f["max_drawdown_factor"]
    assert doc["size"] == pytest.approx(0.40 / (2 * f["worst_fall_at_the_factors"]), abs=5e-4)  # the fall is rounded
    assert doc["sizing_source"] == {"version": "v8", "commit": f["commit"], "accepted_fall": 0.40,
                                    "worst_fall_at_the_factors": f["worst_fall_at_the_factors"]}
    for c in f["coins_without_record"]:                     # a coin with no research record takes the default
        assert b["coin_scalar"][c] == b["default_scalar"]
    p = pf.load(out / "portfolio.json")
    assert p.size == doc["size"] and p.coin_scaling.on
    assert p.multiplier("BTCUSD") == pytest.approx(doc["size"] * b["coin_scalar"]["BTCUSD"] * b["correlation_factor"])
    without = json.loads((V8_20 / "portfolio.json").read_text())
    assert doc["stop_fall"] == 0.40 and doc["max_leverage"] == 3          # the two limits (common/leverage.md)
    assert p.stop_fall == 0.40 and p.max_leverage == 3
    assert {k: v for k, v in doc.items()
            if k not in ("coin_scaling", "size", "sizing_source", "stop_fall", "max_leverage")} == without


@needs_research
@pytest.mark.timeout(300)
def test_the_accepted_fall_moves_only_the_size(tmp_path):
    a = json.loads((_build(tmp_path / "a") / "portfolio.json").read_text())
    b = json.loads((_build(tmp_path / "b", accepted_fall=0.20) / "portfolio.json").read_text())
    assert b["sizing_source"]["accepted_fall"] == 0.20
    assert b["size"] == pytest.approx(a["size"] / 2, abs=1e-4)
    assert b["coin_scaling"] == a["coin_scaling"]
    assert b["stop_fall"] == 0.20 and a["stop_fall"] == 0.40           # the safety stop is the accepted fall
    assert b["max_leverage"] == a["max_leverage"] == 3


@needs_research
@pytest.mark.timeout(300)
def test_the_cap_is_written_as_given(tmp_path):
    doc = json.loads((_build(tmp_path / "pf", max_leverage=2.5) / "portfolio.json").read_text())
    assert doc["max_leverage"] == 2.5 and doc["stop_fall"] == 0.40


def test_the_tested_size_is_copied_from_test_3_and_refused_without_it(tmp_path, monkeypatch):
    from live.tools import portfolio_from_research as tool
    monkeypatch.setattr(tool, "STEPS", tmp_path)
    f = tmp_path / "orchestration" / "combine" / "portfolios" / "v1" / "path_to_live.json"
    f.parent.mkdir(parents=True)
    size = {"coin_factor": {"BUSD": 2.0, "AUSD": 3.0}, "default_coin_factor": 2.5, "correlation_factor": 1.6, "max_drawdown_factor": 0.99,
            "worst_fall_at_the_factors": 0.2016, "accepted_fall": 0.4, "reference_daily_vol": 0.01, "measured_on": "active days", "costs": "measured"}
    say = lambda answer: f.write_text(json.dumps({"3": {"answer": answer, "commit": "c1", "shown": {"new": {"size": size}}}}))
    with pytest.raises(SystemExit, match="nothing yet"):
        tool.tested_fields("v1", ["AUSD", "BUSD"], 0.4)
    say("KEEP LIVE")
    with pytest.raises(SystemExit, match="test 3 says KEEP LIVE"):
        tool.tested_fields("v1", ["AUSD", "BUSD"], 0.4)
    say("BETTER")
    d = tool.tested_fields("v1", ["AUSD", "BUSD"], 0.4)
    assert d["size"] == 0.99 and d["coin_scaling"]["correlation_factor"] == 1.6 and list(d["coin_scaling"]["coin_scalar"].items()) == [("AUSD", 3.0), ("BUSD", 2.0)]
    assert d["stop_fall"] == 0.4 and d["max_leverage"] == 3 and d["sizing_source"]["commit"] == "c1"
    for coins, fall in ((["AUSD"], 0.4), (["AUSD", "BUSD"], 0.3)):
        with pytest.raises(SystemExit, match="other coins or another accepted fall"):
            tool.tested_fields("v1", coins, fall)
