"""The portfolio's candidate test of common/path_to_live.md on built versions: step 6's five checks (rule.yaml) on the
version as one book, on the common records. Reads only. From steps_cards: VENV_PYTHON runs/path_to_live_test/portfolio_candidate.py v8 v24 v27"""
import json, sys
from pathlib import Path
import pandas as pd
C = Path(__file__).resolve().parents[2]
for p in ("orchestration/combine/helper", "common"):
    sys.path.insert(0, str(C / p))
import combine as cb  # noqa: E402
import update as up  # noqa: E402
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
W = json.loads((C / "04_backtest/windows/research_2016.json").read_text())
for v in sys.argv[1:]:
    w = {b["key"]: b["weight"] for b in json.loads((up.PORTFOLIOS / v / "portfolio.json").read_text())["books"]}
    d = cb.portfolio(w, rows, up.COMMON)[0]
    h = up.holding(w, rows) if "holding" in dir(up) else None
    h = up.holding(w, rows)
    h = h[0] if isinstance(h, tuple) else h
    same = d.index.intersection(h.dropna().index); d, h = d[same], h[same]
    idx = pd.Series(0, index=d.index)
    for i, x in enumerate(W, 1):
        idx[(d.index >= x["test"]["start"]) & (d.index <= x["test"]["end"])] = i
    st = cb.stats(d); low = min((cb.sharpe(d[idx != i]), i) for i in sorted(set(idx)) if i)
    y = d["2022":]
    print(v, "sharpe", round(cb.sharpe(d), 2), "holding", round(cb.sharpe(h), 2), "lowest, one window out", round(low[0], 2), f"(w{low[1]})",
          "calmar", st["calmar"], "| from 2022: sharpe", round(cb.sharpe(y), 2), "holding", round(cb.sharpe(h["2022":]), 2), "calmar", cb.stats(y)["calmar"])
