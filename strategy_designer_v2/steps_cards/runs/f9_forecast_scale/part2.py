"""F9, part 2: from strategy to portfolio, before (the committed common records) and after (the measured forecast
scalar: records/scalar/<id>/ from the engine; the three 1h strategies emulated, EMU_DIR/<id>/).
1. per strategy: the forecast on the bars it speaks (average absolute, 10th to 90th percentile, share at the cap),
   step 5 (status, main, statistic) and step 6 (status, measures) on its common record;
2. the portfolio with v8's books and weights at 20 % a year (measure.py's portfolio): Sharpe, yearly, worst fall,
   each strategy's share of the risk;
3. the rules in force today (orchestration/combine/helper/update.py, select) on v8's candidates, with the 15 records
   before and after: the books they choose and their weights, then that portfolio measured. Nothing written there:
   select reads a scratch mirror (SCRATCH/mirror) of the steps folders' records, the 15 replaced.

  VENV_PYTHON part2.py EMU_DIR SCRATCH        writes part2.json here
"""
import json, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import measure as M  # noqa: E402
import update as up  # noqa: E402
import combine as cb  # noqa: E402

EMU, SCRATCH = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
V8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
ROWS = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}


def after_dir(key):
    rid = key.split("__", 1)[1]
    eng = HERE / "records" / "scalar" / rid
    return (eng, "engine") if (eng / "chart_bars.csv.gz").exists() else ((EMU / rid, "emulated") if (EMU / rid / "chart_bars.csv.gz").exists() else (None, None))


def steps56(res):
    if not res:
        return None
    return {"step5": res.get("step5"), "step6": {"status": res["step6"]["status"],
                                                 "measures": {m.get("name", str(i)): m.get("value") for i, m in enumerate(res["step6"].get("measures", []))}}}


def mirror(after):
    """SCRATCH/mirror: 04_backtest/<run>/common/backtests/<id> and orchestration/common_record/<run>/<id>.json for every
    candidate, a link to the committed one, or to the new one for the 15 (after: key -> (record dir, result file))."""
    root = SCRATCH / "mirror"
    for k in V8["candidates"]:
        r = ROWS[k]
        rec = root / "04_backtest" / r["run"] / "common" / "backtests" / r["id"]
        res = root / "orchestration" / "common_record" / r["run"] / f"{r['id']}.json"
        src_rec, src_res = after.get(k, (up.record_dir(r), STEPS / "orchestration/common_record" / r["run"] / f"{r['id']}.json"))
        for link, src in ((rec, src_rec), (res, src_res)):
            link.parent.mkdir(parents=True, exist_ok=True)
            if link.is_symlink() or link.exists():
                link.unlink()
            link.symlink_to(src)
    return root


def choose(root):
    """Today's rules on v8's candidates, reading the mirror; the portfolio they choose, at 20 % a year (measure.py)."""
    cb.STEPS = root                                   # call-time paths only: records and step 5's answers
    try:
        c, w, boxes, crowd, log = up.select(V8["candidates"], ROWS)
        recs = {k: up.record_dir(ROWS[k]) for k in w}
        m = M.portfolio(recs, w)
    finally:
        cb.STEPS = STEPS
    return {"books": {k.split("__", 1)[1]: round(v, 4) for k, v in sorted(w.items(), key=lambda x: -x[1])},
            "left_out_of_v8_books": [l for l in log if any(b["key"] in l for b in V8["books"])],
            "portfolio": m}


if __name__ == "__main__":
    out = {"strategies": {}}
    before, after, how = {}, {}, {}
    for b in V8["books"]:
        k, rid = b["key"], b["key"].split("__", 1)[1]
        run = k.split("__", 1)[0]
        d, kind = after_dir(k)
        before[k] = M.record(k)
        res_b = json.loads((STEPS / "orchestration/common_record" / run / f"{rid}.json").read_text())
        res_a = json.loads((d / "result.json").read_text()) if d is not None and (d / "result.json").exists() else None
        out["strategies"][rid] = {"weight": b["weight"], "after_by": kind,
                                  "before": {"forecast": M.forecast_stats(before[k]), **steps56(res_b)},
                                  "after": ({"forecast": M.forecast_stats(d), **(steps56(res_a) or {"step5": "not run (emulated)", "step6": "not run (emulated)"})}
                                            if d is not None else None)}
        if d is not None:
            after[k] = d
            how[k] = (d, d / "result.json" if res_a else STEPS / "orchestration/common_record" / run / f"{rid}.json")
    out["portfolio_v8_weights"] = {"before": M.portfolio(before), "after": M.portfolio({**before, **after}),
                                   "after_records": {k.split("__", 1)[1][:30]: v for k, (_, v) in
                                                     {k: (0, after_dir(k)[1]) for k in after}.items()}}
    out["rules_today_on_v8_candidates"] = {"before": choose(mirror({})), "after": choose(mirror(how))}
    (HERE / "part2.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps(out["portfolio_v8_weights"], indent=1, default=str)[:2000])
