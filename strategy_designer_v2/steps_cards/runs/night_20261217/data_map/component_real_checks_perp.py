"""The components step's build-time checks of LiquidationShareComponent and OpenInterestChangeComponent on real data
(record: NIGHT_20261217_DATA_MAP_RUN.md, series 3).
  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261217/data_map/component_real_checks_perp.py
Daily bars of every coin with a perpetual file except the final coins (never read), the feeds read as the engine
attaches them (tests/component_harness.py, feed_on_bars). Why this cannot leak: it checks a component's values."""
import sys
from pathlib import Path
BOT = Path(__file__).resolve().parents[5] / "trading-bot"
sys.path.insert(0, str(BOT)); sys.path.insert(0, str(BOT / "tests"))
import logging; logging.disable(logging.CRITICAL)
import numpy as np
import component_harness as H
import strategies.strategy_components as SC
FINAL = {"XLMUSD", "SOLUSD", "UNIUSD", "LINKUSD", "SHIBUSD", "DASHUSD", "FETUSD"}
for cls, settings in [(SC.LiquidationShareComponent, [{}, {"period": 3}, {"period": 14}]),
                      (SC.OpenInterestChangeComponent, [{}, {"period": 1}, {"period": 30}])]:
    data = {c: d for c, d in H.real_data(feeds=cls.consumes_feeds).items() if c not in FINAL and len(d)}
    print(cls.__name__, "coins", len(data), "rows", sum(len(d) for d in data.values()))
    for p in settings:
        print("  ", p, H.check_real_data(cls, p, data) or "ok: a finite value on every bar once warm")
    v = np.concatenate([H.values_on(cls, settings[0], d) for d in list(data.values())[:5]])
    v = v[np.isfinite(v)]
    print("   defaults on 5 coins: median", round(float(np.median(v)), 4), "p95", round(float(np.percentile(v, 95)), 4))
