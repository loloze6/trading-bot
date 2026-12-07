"""F9, part 2: a v8 strategy's common record made again, its whole chain (step 4 on the 25 portfolio coins, the chart
files, step 5's measure, step 6's check), with common_record.record_one unchanged, into a scratch copy of the steps
folders (ROOT/<mode>/steps/...): nothing in the repository is written.

  VENV_PYTHON rerun_v8.py ROOT --mode as_is|clean BOOK_PREFIX [BOOK_PREFIX ...] [--coins BTC,ETH]

  as_is   the plan's config unchanged: the proof that the engine with the option (off) gives the same record
  clean   every standardise of the config's strategies: target removed (the default 10) and over "speaking"
          (registry.py, F9): the clean rule
  --coins only those coins (a shard; step 5 and 6 are then not called: a shard is not a record)

A book prefix is the start of a v8 book id (e.g. 074-01); v8's books: orchestration/combine/portfolios/v8/portfolio.json.
The plan's own in-sample measure.py (05_verification/<run>/verdicts/<id>/measure.py) is step 5's measure, as in the
committed records. Why this cannot leak: the engine runs each window as step 4 does; the option reads past values only.
"""
import argparse, json, os, shutil, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration/common_record/helper"))
import common_record as cr  # noqa: E402

V8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
HELPERS = ("04_backtest/helper", "05_verification/helper", "06_profitability/helper")


def clean(cfg):
    n = 0
    for r in cfg["strategies"]["regimes"].values():
        for c in (r or {}).get("components", []):
            for t in c.get("transforms", []):
                if t["op"] == "standardise":
                    t["params"].pop("target", None)
                    t["params"]["over"] = "speaking"
                    n += 1
    return n


def root_for(out, mode):
    root = out / mode / "steps"
    for h in HELPERS:                       # record_one calls the helpers under its steps folder: the real ones
        link = root / h
        if not link.exists():
            link.parent.mkdir(parents=True, exist_ok=True)
            link.symlink_to(STEPS / h)
    return root


def one(out, mode, key, coins):
    run, rid = key.split("__", 1)
    plan = STEPS / "03_test_plan" / run / "plans" / f"{rid}.md"
    root = root_for(out, mode)
    d = root / "03_test_plan" / run / "plans"
    d.mkdir(parents=True, exist_ok=True)
    cfg = json.loads(plan.with_name(rid + "_config.json").read_text())
    changed = clean(cfg) if mode == "clean" else 0
    shutil.copy(plan, d / plan.name)
    src = plan.with_name(rid + "_config.json")
    if mode == "as_is":
        shutil.copy(src, d / src.name)      # the same bytes
    else:
        (d / src.name).write_text(json.dumps(cfg, indent=2) + "\n")
    t0 = time.time()
    if coins:
        rec = out / mode / "shards" / f"{rid}__{'_'.join(coins)}"
        windows = json.loads(cr.WINDOWS.read_text())
        print(cr.backtest(d / plan.name, sys.executable, rec, windows, coins)[:300], flush=True)
    else:
        res = cr.record_one(d / plan.name, run, sys.executable, steps=root,
                            measure_py=STEPS / "05_verification" / run / "verdicts" / rid / "measure.py")
        print(json.dumps({"id": rid, "step5": res["step5"], "step6": res["step6"]["status"]}), flush=True)
    print(f"{mode} {rid}: {changed} standardise changed, {round(time.time() - t0)} s", flush=True)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("root", type=Path)
    a.add_argument("--mode", choices=("as_is", "clean"), required=True)
    a.add_argument("books", nargs="+")
    a.add_argument("--coins", default="")
    x = a.parse_args()
    keys = [b["key"] for b in V8["books"]]
    for p in x.books:
        k = [k for k in keys if k.split("__", 1)[1].startswith(p)]
        if len(k) != 1:
            sys.exit(f"{p}: {len(k)} v8 books match")
        one(x.root.resolve(), x.mode, k[0], [c for c in x.coins.split(",") if c])
