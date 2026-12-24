"""Which daily strategies are run elsewhere, their weight, and those left out with the reason (RUN.md, rules).   STUDY_CACHE=/root/study_cache /root/venv/bin/python -W ignore elsewhere/strategies.py   -> tables/strategies.json
Weights: the replay's own, window by window; the fixed book takes their mean over the 19 windows of 2018-09 to 2024-12. No price of another market is read here."""
import collections, gzip, json, os, re, sys
from pathlib import Path
os.environ["PRICE_SERIES"] = "spot"; HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1])); import pandas as pd, replay_days as rd, common_record as cr
jr = rd.jr; H = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; W = json.loads((rd.STEPS / "04_backtest/windows/research_2016.json").read_text())
jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); T, by = collections.Counter(), {}
for s in range(8, 27):
    w = jr.weights(H[str(s)], None, "erc", frozenset(range(1, s + 1)), alls); t = sum(w.values()); by[W[s]["test"]["start"]] = {k: v / t for k, v in w.items() if jr.ROWS[k]["bar"] == "1d"}
    for k, v in by[W[s]["test"]["start"]].items(): T[k] += v / 19
out = {"run": {}, "left out": {}, "by window": by, "daily strategies' part of the whole weight": round(sum(T.values()), 3)}
for k, v in sorted(T.items(), key=lambda a: -a[1]):
    p = Path(cr.find_plan(jr.ROWS[k]["run"], jr.ROWS[k]["id"])[0]); t = p.with_name(p.stem + "_config.json").read_text(); c = json.loads(t); ids = re.findall(r'"id": "([^"]+)",\s*"class": "[^"]*WeekdayComponent"', t); why = None
    if ids:
        days = sorted({json.dumps({a: b for a, b in x.items() if a != "id"}) for r in c["regime_detector"]["rules"] for g in r["any_of"] for x in g if x["id"] in ids}); why = "needs the day of the week (a position held into, or a move measured over, Saturday or Sunday): " + " ".join(days)
    elif "TradeCount" in t or "AverageTradeSize" in t: why = "reads the number of trades, which funds do not publish"
    elif c.get("aux_feeds") not in (None, []): why = "reads " + str(c["aux_feeds"])
    out["left out" if why else "run"][k] = {"weight": round(v, 5), "why": why} if why else {"weight": round(v, 5), "plan": str(p.relative_to(rd.STEPS))}
(HERE / "tables/strategies.json").write_text(json.dumps(out, indent=1) + "\n"); d = sum(T.values()); print("run", len(out["run"]), round(sum(x["weight"] for x in out["run"].values()) / d, 3)); [print(k[-60:], round(x["weight"] / d, 3), x["why"]) for k, x in out["left out"].items()]
print({w: round(sum(v for k, v in x.items() if k in out["run"]) / sum(x.values()), 2) for w, x in by.items()})
