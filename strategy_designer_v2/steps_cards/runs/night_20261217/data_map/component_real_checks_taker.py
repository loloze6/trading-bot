"""The components step's build-time checks of TakerBuyShareComponent on real data (record: NIGHT_20261217_DATA_MAP_RUN.md).
  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261217/data_map/component_real_checks_taker.py
Daily bars of every coin with a taker volume file except the final coins (never read), the feeds read as the engine
attaches them (tests/component_harness.py, feed_on_bars). Why this cannot leak: it checks a component's values."""
import sys
from pathlib import Path
BOT = Path(__file__).resolve().parents[5] / "trading-bot"
sys.path.insert(0, str(BOT)); sys.path.insert(0, str(BOT / "tests"))
import logging; logging.disable(logging.CRITICAL)
import component_harness as H
import strategies.strategy_components as SC
cls = SC.TakerBuyShareComponent
FINAL = {"XLMUSD", "SOLUSD", "UNIUSD", "LINKUSD", "SHIBUSD", "DASHUSD", "FETUSD"}
data = {c: d for c, d in H.real_data(feeds=cls.consumes_feeds).items() if c not in FINAL and len(d)}
print("coins", len(data), "rows", sum(len(d) for d in data.values()))
for p in [{}, {"period": 7}, {"period": 30}]:
    print(p, H.check_real_data(cls, p, data) or "ok: a finite value on every bar once warm")
