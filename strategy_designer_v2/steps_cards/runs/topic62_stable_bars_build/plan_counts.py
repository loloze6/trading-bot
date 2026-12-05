"""Topic 62 build, the rerun plan (2026-12-04, counted, nothing run): for every common record (25 portfolio coins,
32 research windows), its strategy's required and stable bars (this build's AdvancedStrategy on the record's config)
and the coin-windows the data use gives before (2 x required_bars, in calendar days) and after (stable_bars, in
bars of the coin's file); whether it is in portfolio v14; whether its stable bars exceed the old load (its values at
a window's first bar were then not final). Read only. Run: VENV_PYTHON plan_counts.py -> plan_counts.json"""
import bisect, datetime as dt, json, logging, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS.parents[1] / "trading-bot"))
logging.disable(logging.CRITICAL)
import coins  # noqa: E402
from strategies.main_strategy import AdvancedStrategy  # noqa: E402

WINDOWS = json.loads((STEPS / "04_backtest" / "windows" / "research_2016.json").read_text())
PORT = {b["key"] for b in json.loads((STEPS / "orchestration/combine/portfolios/v14/portfolio.json").read_text())["books"]}
DAYS = {c: coins.dates(c) for c in coins.portfolio_group()}
SEC = {"1d": 86400, "4h": 14400, "1h": 3600}


def used(c, k, w, need_days, in_bars):
    s, e = w["test"]["start"], w["test"]["end"]
    d = DAYS[c]
    if not coins.usable(c, s) or coins.longest_hole(d, s, e) > coins.HOLE_DAYS:
        return False
    if in_bars:
        return bisect.bisect_left(d, dt.date.fromisoformat(s)) >= need_days
    return d[0] <= coins.warmup_start(s, need_days * 86400)


rows = []
for f in sorted((STEPS / "orchestration" / "common_record").glob("*_run/*.json")):
    r = json.loads(f.read_text())
    cfg = STEPS / r["record"] / "config.json"
    if not cfg.exists():  # a record whose config copy is not committed: its plan's config (the copy's source)
        cfg = STEPS / r["plan"].replace(".md", "_config.json")
    bar = r["id"].rsplit("_", 1)[-1]
    try:
        s = AdvancedStrategy(config_path=str(cfg), candle_interval_seconds=SEC.get(bar, 86400))
    except Exception as e:  # noqa: BLE001  (a config the bot refuses today: listed, not counted)
        rows.append({"key": f"{r['run']}__{r['id']}", "error": str(e)[:120]})
        continue
    sec = SEC.get(bar, 86400)
    old_days, new_days = -(-2 * s.required_bars * sec // 86400), -(-s.stable_bars * sec // 86400)
    old = sum(used(c, k, w, old_days, False) for c in DAYS for k, w in enumerate(WINDOWS, 1))
    new = sum(used(c, k, w, new_days, True) for c in DAYS for k, w in enumerate(WINDOWS, 1))
    key = f"{r['run']}__{r['id']}"
    rows.append({"key": key, "bar": bar, "required_bars": s.required_bars, "stable_bars": s.stable_bars,
                 "regime_periods": s.regime_engine.get_required_periods(), "old_cw": old, "new_cw": new,
                 "recorded_cw": r["windows_run"], "seconds": r.get("seconds"), "in_v14": key in PORT,
                 "stable_over_old": s.stable_bars > 2 * s.required_bars})
(HERE / "plan_counts.json").write_text(json.dumps(rows, indent=1))
ok = [x for x in rows if "error" not in x]
print("records", len(rows), "refused", len(rows) - len(ok))
print("coin-windows change", sum(x["new_cw"] != x["old_cw"] for x in ok), "added", sum(x["new_cw"] - x["old_cw"] for x in ok))
print("stable > old load", sum(x["stable_over_old"] for x in ok), [x["key"][:60] for x in ok if x["stable_over_old"]])
print("in v14", sum(x["in_v14"] for x in ok), "of which change", sum(x["in_v14"] and x["new_cw"] != x["old_cw"] for x in ok))
print("seconds of the records that change", sum((x["seconds"] or 0) for x in ok if x["new_cw"] != x["old_cw"] or x["stable_over_old"]))
