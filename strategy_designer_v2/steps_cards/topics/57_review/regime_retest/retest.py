"""The regime retest (runs/REGIME_RETEST_RUN.md): each past idea that named a market profile, unchanged, rerun by the
bot's backtest with the new regime rule in its config (common/regime.md), then steps 5 (its stored criterion,
--measure: no model call) and 6. No model call.

  python3 retest.py --list                                   order.json: the ideas, night 11 first then back in time
  python3 retest.py --shard i/n --python VENV_PYTHON [--work DIR] [--kind trend|all] [--swing-class NAME]

WHY THIS CANNOT LEAK: the regime components read closes up to the bar's own close; steps 4, 5 and 6 are called
unchanged (warm-up, holdout guard). Each idea runs on its own run's coins and windows.
"""
import argparse, json, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "03_test_plan" / "helper"))
sys.path.insert(0, str(STEPS / "common"))
import os
ORDER, AFTER = Path(os.environ.get("RETEST_ORDER", HERE / "order.json")), HERE / "after"
CLASS = "strategies.strategy_components."
MEAN_DAYS, HELD_DAYS, SWING_DAYS, YEAR_DAYS = 200, 20, 90, 365


def old_profile(config):
    """The idea's regime, read from the old profile's vetoes (a veto names what the profile is NOT)."""
    v = {(x["id"], x["rules"][0]["op"]) for x in config.get("regime_detector", {}).get("vetoes", []) if str(x.get("id", "")).startswith("profile_")}
    trend = "falling" if ("profile_trend", "gte") in v else "rising" if ("profile_trend", "lte") in v else \
        "choppy" if {("profile_trend", "gt"), ("profile_trend", "lt")} <= v else None
    swing = "agitated" if ("profile_swing", "lte") in v else "calm" if ("profile_swing", "gt") in v else None
    return trend, swing


def new_config(config, bar, swing_class, only=None):
    """only: 'trend' or 'swing' puts that element alone on the new rule; the other keeps the old profile's."""
    from make_test_plan import bars_per_day
    trend, swing = old_profile(config)
    old_profile_names = (trend, swing)
    n = bars_per_day(bar)
    held = HELD_DAYS * n
    rd = config["regime_detector"]
    flat = next(x["result"] for x in rd["vetoes"] if str(x["id"]).startswith("profile_"))
    gone = {"trend": ("profile_trend",), "swing": ("profile_swing",), None: ("profile_trend", "profile_swing")}[only]
    rd["components"] = [c for c in rd.get("components", []) if c.get("id") not in gone]
    keep = [x for x in rd["vetoes"] if x["id"] not in gone]
    trend, swing = (trend if only != "swing" else None), (swing if only != "trend" else None)
    new = []

    def veto(cid, op, value):
        new.append({"id": cid, "transforms": [{"op": "identity"}], "rules": [{"op": op, "value": value}], "result": flat})
    if trend:
        rd["components"].append({"id": "regime_trend", "class": CLASS + "MovingAverageAgeComponent",
                                 "params": {"period": MEAN_DAYS * n, "max_bars": held}})
        {"rising": lambda: veto("regime_trend", "lt", held), "falling": lambda: veto("regime_trend", "gt", -held),
         "choppy": lambda: (veto("regime_trend", "gte", held), veto("regime_trend", "lte", -held))}[trend]()
    if swing:
        if not swing_class:
            raise ValueError("the idea names an agitation: --swing-class is needed")
        rd["components"].append({"id": "regime_agitation", "class": CLASS + swing_class,
                                 "params": {"vol_period": SWING_DAYS * n, "lookback_period": YEAR_DAYS * n, "max_bars": held}})
        veto("regime_agitation", "lt", held) if swing == "agitated" else veto("regime_agitation", "gt", -held)
    rd["vetoes"] = new + keep
    return config, *old_profile_names


def night(run):
    m = re.match(r"night(\d+)", run)
    return int(m.group(1)) if m else 0


def make_list():
    rows = []
    for f in sorted(STEPS.glob("03_test_plan/*_run/plans/*_config.json")):
        run, rid = f.parts[-3], f.name[:-len("_config.json")]
        try:
            trend, swing = old_profile(json.loads(f.read_text()))
        except ValueError:
            continue
        v = STEPS / "05_verification" / run / "verdicts" / rid
        if not (trend or swing) or not (v / "measure.py").exists() or not (v / "result.json").exists() \
                or not (STEPS / "04_backtest" / run / "backtests" / rid / "run.md").exists():
            continue
        rows.append({"key": f"{run}/{rid}", "trend": trend, "swing": swing})
    rows.sort(key=lambda r: (-night(r["key"].split("/")[0]), r["key"]))
    ORDER.write_text(json.dumps(rows, indent=0) + "\n")
    print(len(rows), "ideas;", sum(1 for r in rows if not r["swing"]), "name a trend alone")


def load(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def summary(v, c, record):
    st = ((v or {}).get("main_measure") or {}).get("statistic")
    run_md = (record / "run.md").read_text() if (record / "run.md").exists() else ""
    return {"step5": (v or {}).get("status"), "t": st.get("value") if isinstance(st, dict) else None,
            "direction_agrees": ((v or {}).get("direction_check") or {}).get("agrees"),
            "step6": (c or {}).get("status"), "measures": (c or {}).get("measures"),
            "coin_windows": len(list(record.glob("*USD/w*/"))) or len(list(record.glob("*USD/windows/*/"))),
            "run_md_head": run_md[:300]}


def one(row, python, work, swing_class, only=None, replay=False):
    run, rid = row["key"].split("/", 1)
    after = HERE / "replay" if replay else AFTER if only is None else HERE / f"after_{only}_only"
    out = after / f"{run}__{rid}.json"
    if out.exists():
        return
    plan0 = STEPS / "03_test_plan" / run / "plans" / f"{rid}.md"
    text = plan0.read_text()
    bar = next(l.split(":", 1)[1].strip() for l in text.splitlines() if l.startswith("data-bar:"))
    config, trend, swing = new_config(json.loads(plan0.with_name(rid + "_config.json").read_text()), bar, swing_class, only)
    base = work / ("replay" if replay else only or "both") / run
    plan = base / "plans" / f"{rid}.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(text)
    plan.with_name(rid + "_config.json").write_text(json.dumps(config, indent=1) + "\n")
    du = STEPS / "orchestration" / "loop" / run / "data_use.json"
    record = base / "backtests" / rid
    t0 = time.time()
    logs = []
    for cmd in ([STEPS / "04_backtest/helper/run_backtest.py", plan, "--python", python, "--out-root", base / "backtests"]
                + (["--data-use", du] if (load(du) or {}).get("version") == 2 else []),
                [STEPS / "05_verification/helper/make_verdict.py", plan, "--python", python, "--records-root", base / "backtests",
                 "--verdicts-dir", base / "verdicts", "--measure", STEPS / "05_verification" / run / "verdicts" / rid / "measure.py"],
                [STEPS / "06_profitability/helper/check_profitability.py", record, "--checks-dir", base / "checks"]):
        if "run_backtest" in str(cmd[0]) and (record / "run.md").exists():
            continue
        if replay and "make_verdict" in str(cmd[0]):   # the stored criterion carries the old rule: step 5 is run later, on the kept record
            continue
        p = subprocess.run([sys.executable] + [str(c) for c in cmd], capture_output=True, text=True)
        logs.append((p.stdout + p.stderr)[-300:])
    if not (record / "run.md").exists():           # nothing ran: no result file, say so
        print(f"{row['key']}: NOT RUN: {logs[0][-200:] if logs else ''}", flush=True)
        return
    old = STEPS / "04_backtest" / run / "backtests" / rid
    res = {"key": row["key"], "trend": trend, "swing": swing, "bar": bar,
           "before": summary(load(STEPS / "05_verification" / run / "verdicts" / rid / "result.json"),
                             load(STEPS / "06_profitability" / run / "checks" / rid / "result.json"), old),
           "after": summary(load(base / "verdicts" / rid / "result.json"), load(base / "checks" / rid / "result.json"), record),
           "seconds": round(time.time() - t0, 1), "logs": logs if not load(base / "verdicts" / rid / "result.json") else []}
    if replay:                                   # the replay keeps what the night of 2026-11-29 lost: the whole record, packed, and step 6's full result
        import tarfile
        kept = HERE / "replay_records"
        kept.mkdir(exist_ok=True)
        with tarfile.open(kept / f"{run}__{rid}.tar.gz", "w:gz") as tar:
            tar.add(record, arcname=f"{run}/{rid}")
            tar.add(plan, arcname=f"{run}/plans/{plan.name}")
            tar.add(plan.with_name(rid + "_config.json"), arcname=f"{run}/plans/{rid}_config.json")
        res["step6_result"] = load(base / "checks" / rid / "result.json")
        res["regime_measures"] = load(record / "regime_measures.json")
        res["record"] = f"replay_records/{run}__{rid}.tar.gz"
    after.mkdir(exist_ok=True)
    out.write_text(json.dumps(res, indent=1) + "\n")
    b, a = res["before"], res["after"]
    print(f"{row['key']} [{trend} {swing}]: before {b['step5']} t {b['t']}, {b['step6']} | after {a['step5']} t {a['t']}, {a['step6']} | {res['seconds']:.0f} s", flush=True)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--list", action="store_true")
    a.add_argument("--shard")
    a.add_argument("--python")
    a.add_argument("--work", type=Path, default=Path.home() / "regime_retest_work")
    a.add_argument("--kind", choices=["trend", "swing", "all"], default="all", help="trend: the ideas that name a trend alone; swing: those that name an agitation")
    a.add_argument("--swing-class", default="VolatilityMedianAgeComponent", help="the agitation component of the B23 build (it must be in the bot)")
    a.add_argument("--only", choices=["trend", "swing"], help="the element check: this element alone on the new rule, the other on the old profile's; results in after_<element>_only/")
    a.add_argument("--replay", action="store_true", help="the replay on the merged workflow (runs/REGIME_REPLAY_RUN.md): steps 4 and 6, no step 5; results in replay/, each record kept packed in replay_records/")
    a.add_argument("--reverse", action="store_true", help="the shard from its end (a second container helping a late shard)")
    a.add_argument("--bar", default="1d", help="the ideas on this bar size only (the other sizes need their data fetched)")
    args = a.parse_args()
    if args.list:
        return make_list()
    rows = [r for r in json.loads(ORDER.read_text()) if (args.kind == "all" or (args.kind == "trend") == (not r["swing"])) and r["key"].endswith("_" + args.bar)]
    i, n = (int(x) for x in args.shard.split("/"))
    mine = rows[i - 1::n]
    for row in (mine[::-1] if args.reverse else mine):
        try:
            one(row, args.python, args.work, args.swing_class, args.only, args.replay)
        except Exception as e:                      # one idea's failure is printed, the shard goes on
            print(f"{row['key']}: FAILED: {type(e).__name__}: {e}", flush=True)


if __name__ == "__main__":
    main()
