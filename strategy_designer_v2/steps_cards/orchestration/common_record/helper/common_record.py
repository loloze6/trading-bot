"""common_record: a candidate's common record (common/data_use.md, step 9). One plan, its config unchanged, on every
portfolio coin with a common record (common/coins.py, common_record_coins(): 25 coins) over the 32 windows of
04_backtest/windows/research_2016.json, a (coin, window) pair only when coins.usable(coin, window start) (after the
coin's first 90 days); then the record's chart files, step 5's measure (the plan's own measure.py, no model call:
information) and step 6's check.

  python3 common_record.py PLAN --run NAME_run --python VENV_PYTHON
  python3 common_record.py --register --shard i/n --python VENV_PYTHON
  python3 common_record.py --stale --shard i/n --python VENV_PYTHON      makes again, in full, every common record of the
                                                  register that is incomplete or out of date (common/completeness.py)

PLAN is a plan in 03_test_plan/<run>/plans/; its in-sample measure.py is read from 05_verification/<run>/verdicts/<id>/.
--register: every `paying` book of orchestration/ideas_similarities_check/register/books.json (its plan from its run),
in the register's key order, shard i of n (the books whose position p, from 0, has p % n == i - 1); a book whose result
exists is not run again (resumable).

The files (the fixed interface, read by the portfolio's builders):
  04_backtest/<run>/common/backtests/<id>/        the record (run.md, config.json, <SYMBOL>/wK/, chart_bars.csv.gz,
                                                  chart_trades.csv.gz); wK is the K-th window of research_2016.json
                                                  for every coin, so one K is one period
  05_verification/<run>/common/verdicts/<id>/     step 5 (result.json, verdict.md, measure.py)
  06_profitability/<run>/common/checks/<id>/      step 6 (result.json, check.md)
  orchestration/common_record/<run>/<id>.json     the result; orchestration/common_record/INDEX.md, one line per record
A step whose output exists is not called again. Prints one last line: the result as JSON.

Why this cannot leak: no bar is read here; the engine runs each window as step 4 does (its own dates and warm-up), and
the 90-day rule reads only each coin's first day. The final group's coins are never read: the coins come from
common_record_coins(), which leaves them out.
"""
import argparse, contextlib, fcntl, json, os, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
REPO = STEPS.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "04_backtest" / "helper"))
from lib import write_atomic, utc_now, header_fields  # noqa: E402
import coins  # noqa: E402  (the coin groups and the 90-day rule)
import record_files as rf  # noqa: E402  (a record's per-period files, loose or packed: common/record_files.py)
import idea_category as IC  # noqa: E402  (the idea's category record, common/idea_category_record.md)
import run_backtest as rb  # noqa: E402  (step 4's own calls of the engine, used unchanged)
import completeness as cp  # noqa: E402  (is a record complete and up to date: common/completeness.py)
from completeness import coin_windows  # noqa: E402,F401  (the one count of the windows asked, used here and by the check)

WINDOWS = STEPS / "04_backtest" / "windows" / "research_2016.json"
NAME = "common"     # the folder of the common records in each step's run folder
REGISTER = STEPS / "orchestration" / "ideas_similarities_check" / "register" / "books.json"


def folders(run, steps=None):
    s = steps or STEPS
    return {"backtests": s / "04_backtest" / run / NAME / "backtests",
            "verdicts": s / "05_verification" / run / NAME / "verdicts",
            "checks": s / "06_profitability" / run / NAME / "checks",
            "result": s / "orchestration" / "common_record" / run}


@contextlib.contextmanager
def lock(name):
    """Shards run at the same time on one machine: an index (read, a line changed, written) is updated by one at a
    time. The lock file is in the system's temporary folder, outside the repository."""
    with open(Path(tempfile.gettempdir()) / f"common_record_{name}.lock", "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def backtest(plan, python, dest, windows, coin_list, usable=coins.usable, data=None):
    """Step 4 on the common data: one wrapper call per coin on the windows it is used in (coin_windows: one count,
    before the engine runs), the calls at the same time, with step 4's own run_part (each window its own run_backtest
    call, warm-up and holdout guard). Writes run.md in step 4's shape, every window left out with its reason, and
    returns the index line. `data` (optional, last): the folder of the coins' daily files the count reads."""
    plan_id, h = plan.stem, header_fields(plan.read_text(encoding="utf-8"))
    bar = h["data-bar"]
    config_path = plan.with_name(plan_id + "_config.json")
    warmup = coins.plan_warmup(python, config_path, bar)
    per = coin_windows(windows, coin_list, usable, warmup, data, bar)
    if dest.exists():
        import shutil
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    (dest / "config.json").write_bytes(config_path.read_bytes())
    syms = {c: f"{c}USD" for c in coin_list}
    # Every call carries the run's list: the coins of the record (common/run_coins.md), those left out included
    protos = {c: rb.protocol(python, syms[c], bar, None, [windows[k - 1] for k in keep], [syms[x] for x in coin_list])
              for c, (keep, _) in per.items() if keep}
    with ThreadPoolExecutor(max_workers=max(1, min(len(protos), rb.cores()))) as pool:
        # run_part names window i w<numbers[i]> (step 4, since data use 2): the kept windows' own numbers in the file
        futs = {c: pool.submit(rb.run_part, python, config_path, protos[c], per[c][0], dest / syms[c],
                               dest / syms[c] / "windows") for c in protos}
        done = {c: f.result() for c, f in futs.items()}
    report, summary = [], []
    for c in coin_list:
        sym = syms[c]
        keep, left = per[c]
        rows, failed = done.get(c, ([], []))
        n_left = sum(len(ks) for ks in left.values())
        part = f"- {sym}: {len(rows)} of {len(windows)} windows run."
        if left:
            part += f" {n_left} left out by the data use (common/data_use.md, section 3): " + "; ".join(
                f"{', '.join(f'w{k}' for k in ks)} ({why})" for why, ks in left.items()) + "."
        if rows:
            part += ("\n\n| window | trades | forecast vs next return (all bars) | net return % |\n|---|---|---|---|\n"
                     + "".join(f"| w{k} | {t} | {fc} | {nr} |\n" for k, t, fc, nr in rows))
        for k, reason, tail in failed:
            part += f"\n- w{k} not run: {reason}.\n\n```\n{tail}\n```\n"
        report.append(part)
        lo = f" ({n_left} left out by the data use)" if left else ""
        if rows:
            summary.append(f"{sym} {len(rows)}/{len(windows)}" + (f" ({len(failed)} not run: {failed[0][1]})" if failed else "") + lo)
        else:
            summary.append(f"{sym} not run ({failed[0][1] if failed else 'no window'})" + lo)
    venue = next(iter(protos.values()))["venue"]["label"] if protos else ""
    instruments = ", ".join(coin_list)
    write_atomic(dest / "run.md", f"# Backtest of {plan_id}\n\n"
                 f"- Plan: `{os.path.relpath(plan, dest)}`\n- Config: `config.json` (a copy of the plan's config)\n"
                 f"- Data: {instruments} as {', '.join(syms[c] for c in coin_list)}; {bar} bars; windows {WINDOWS.stem}{coins.SERIES_SAID}"
                 f" (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)\n"
                 f"- Venue: {venue}\n- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, "
                 f"unchanged; warm-up loaded before each window\n\n" + "\n".join(report) + "\n")
    ran = any(done.get(c, ([], []))[0] for c in coin_list)
    cp.write(dest, per, {c: [k for k, *_ in rows] for c, (rows, _) in done.items()},
             {c: {k: reason for k, reason, _ in failed} for c, (_, failed) in done.items()}, bar, windows, config_path, warmup, data)
    rf.pack(dest)          # the record's per-period files packed in one file, lossless (common/record_files.py, 2026-12-20)
    return f"{plan_id}: {'ran' if ran else 'not run'}: {'; '.join(summary)} [{bar}, windows {WINDOWS.stem}]"


def ran(record):
    """Step 4's output exists: run.md and at least one window run."""
    return (record / "run.md").exists() and bool(rf.glob(record, "*/w*/metrics.json"))


def call(cmd):
    """One step's helper; its whole output printed (the caller's log keeps it)."""
    r = subprocess.run([sys.executable] + [str(c) for c in cmd], capture_output=True, text=True)
    print(f"--- {Path(str(cmd[0])).name} (exit {r.returncode})\n{(r.stdout + r.stderr).strip()}", flush=True)
    return r.returncode


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def commit():
    r = subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True)
    d = subprocess.run(["git", "-C", str(REPO), "status", "--porcelain", "--untracked-files=no"],
                       capture_output=True, text=True)
    return r.stdout.strip() + ("-dirty" if d.stdout.strip() else "")


def coverage(record):
    """{symbol: windows run} of a record."""
    return rf.windows_by_coin(record) if record.is_dir() else {}


def index_line(rel_id, r):
    s5, s6 = r["step5"], r["step6"]
    sh = {m["measure"]: m["value"] for m in (s6.get("measures") or [])}
    f = lambda x: "-" if x is None else f"{x:+.2f}"
    return (f"{rel_id}: {len(r['coins_run'])} of {len(r['coins_asked'])} coins, {r['windows_run']} coin-windows; "
            f"step 5 {s5.get('status')} (main {s5.get('main')}); step 6 {s6.get('status')} "
            f"(Sharpe {f(sh.get('sharpe_min'))}, minus holding {f(sh.get('sharpe_vs_hold_min'))}, "
            f"Calmar {f(sh.get('calmar_min'))}); {r['seconds']:.0f} s")


class Refused(Exception):
    """A book whose plan or measure.py cannot be found by the rule of find_plan."""


def _config(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def find_plan(run, rid, steps=None):
    """A book's plan and step 5's measure.py, one rule for every book (designer, 2026-11-27): each is found by the plan
    id in the book's own run first; else in the one other run whose plan's config equals the book's record config
    (04_backtest/<run>/backtests/<id>/config.json; a run that reran other runs' plans, e.g. paying_rerun_run, holds
    only steps 4 and 6). Several matches whose plan files and measure.py are byte-identical are one plan: the first in
    sorted order is used, and every match is returned (designer, 2026-11-27). No match, or several that differ:
    Refused, naming them. Returns (plan, measure.py, the runs that matched: [] when both are in the book's own run)."""
    steps = steps or STEPS
    plan = steps / "03_test_plan" / run / "plans" / f"{rid}.md"
    measure = steps / "05_verification" / run / "verdicts" / rid / "measure.py"
    if plan.exists() and measure.exists():
        return plan, measure, []
    want = _config(steps / "04_backtest" / run / "backtests" / rid / "config.json")
    if want is None:
        raise Refused(f"{run}/{rid}: no plan or measure.py in its run, and no record config to find them by")
    hits = sorted(p.parents[1].name for p in steps.glob(f"03_test_plan/*/plans/{rid}.md")
                  if p.parents[1].name != run and _config(p.with_name(rid + "_config.json")) == want)
    def files(other):          # the plan and measure.py this match would give, and their bytes
        pl = plan if plan.exists() else steps / "03_test_plan" / other / "plans" / f"{rid}.md"
        me = measure if measure.exists() else steps / "05_verification" / other / "verdicts" / rid / "measure.py"
        return pl, me, (pl.read_bytes(), me.read_bytes() if me.exists() else None)
    found = [files(o) for o in hits]
    if not hits or len({k for _, _, k in found}) > 1:
        raise Refused(f"{run}/{rid}: no plan in its run, and {len(hits)} other runs with its config"
                      + (f" whose plan or measure.py differ ({', '.join(hits)})" if hits else ""))
    plan, measure, _ = found[0]
    if not measure.exists():
        raise Refused(f"{run}/{rid}: no measure.py in its run nor in {', '.join(hits)}")
    return plan, measure, hits


def record_one(plan, run, python, steps=None, coin_list=None, usable=coins.usable, measure_py=None, matched=None):
    """The common record of one plan, every step skipped whose output exists. Returns the result."""
    steps = steps or STEPS
    plan = Path(plan).resolve()
    rid = plan.stem
    f = folders(run, steps)
    out_file = f["result"] / f"{rid}.json"
    measure_py = measure_py or steps / "05_verification" / run / "verdicts" / rid / "measure.py"
    if not measure_py.exists():
        sys.exit(f"no in-sample measure.py for {rid} in {run}")
    coin_list = coin_list or coins.common_record_coins()
    windows = json.loads(WINDOWS.read_text(encoding="utf-8"))
    t0, made_by = time.time(), commit()      # the code, read before this call writes any (tracked) index
    record = f["backtests"] / rid
    for k in ("backtests", "verdicts", "checks", "result"):
        f[k].mkdir(parents=True, exist_ok=True)
    if not ran(record):
        line = backtest(plan, python, record, windows, coin_list, usable)
        with lock(run):
            rb.index_line(f["backtests"] / "INDEX.md", rid, line)
        print(line, flush=True)
    if ran(record) and not (record / "chart_bars.csv.gz").exists():
        call([steps / "04_backtest/helper/chart_files.py", record])        # committed names: a candidate's record
    with lock(run):                                                         # steps 5 and 6 write their INDEX.md
        if ran(record) and not (f["verdicts"] / rid / "result.json").exists():
            call([steps / "05_verification/helper/make_verdict.py", plan, "--python", python, "--records-root",
                  f["backtests"], "--verdicts-dir", f["verdicts"], "--measure", measure_py])
        if ran(record) and not (f["checks"] / rid / "result.json").exists():
            call([steps / "06_profitability/helper/check_profitability.py", record, "--checks-dir", f["checks"]])
    v, c = load(f["verdicts"] / rid / "result.json"), load(f["checks"] / rid / "result.json")
    cov = coverage(record)
    mm = (v or {}).get("main_measure") or {}
    st = mm.get("statistic")
    old = load(out_file) or {}
    res = {"plan": os.path.relpath(plan, steps), "measure": os.path.relpath(measure_py, steps),
           **({"plan_found_in": matched} if matched else {}), "run": run, "id": rid,
           "record": os.path.relpath(record, steps), "windows_file": os.path.relpath(WINDOWS, steps),
           "coins_asked": [f"{x}USD" for x in coin_list], "coins_run": sorted(cov), "coin_windows": cov,
           "windows_run": sum(cov.values()), "record_state": cp.why_not(record) or "complete",
           **({"category": cat} if (cat := IC.read_category(plan.with_name(plan.stem + "_config.json"))) else {}),
           "step5": {"status": (v or {}).get("status", "no verdict"), "main": mm.get("value"),
                     "statistic": st.get("value") if isinstance(st, dict) else None},
           "step6": {"status": (c or {}).get("status", "not checked"), "measures": (c or {}).get("measures", []),
                     "informative": (c or {}).get("informative")},
           "seconds": round(time.time() - t0 + (old.get("seconds") or 0.0), 1),     # every call's time, a resume's added
           "made_utc": old.get("made_utc") or utc_now(), "commit": old.get("commit") or made_by}
    write_atomic(out_file, json.dumps(res, indent=2) + "\n")
    index = steps / "orchestration" / "common_record" / "INDEX.md"
    key = f"{run}/{rid}"
    with lock("index"):
        lines = [l for l in (index.read_text(encoding="utf-8").splitlines() if index.exists() else [])
                 if ": " in l and not l.startswith(("#", key + ":"))]
        write_atomic(index, "# Common records (orchestration/common_record/card.md): one line per record\n\n"
                     + "".join(l + "\n" for l in sorted(lines + [index_line(key, res)])))
    return res


def paying_books(register=REGISTER):
    """The register's paying books, in its key order."""
    return sorted((b for b in json.loads(Path(register).read_text(encoding="utf-8")) if b.get("kind") == "paying"),
                  key=lambda b: b["key"])


def remove(run, rid, steps=None):
    """A record's own files (steps 4, 5 and 6), before it is made again: git keeps the old ones. Its result keeps only what
    names it, so that a remake cut in the middle stays on the list of the records to make again."""
    import shutil
    f = folders(run, steps)
    for k in ("backtests", "verdicts", "checks"):
        shutil.rmtree(f[k] / rid, ignore_errors=True)
    out, names = f["result"] / f"{rid}.json", ("plan", "measure", "plan_found_in", "run", "id", "windows_file", "coins_asked")
    write_atomic(out, json.dumps({**{k: v for k, v in (load(out) or {}).items() if k in names}, "record_state": "being made again"}, indent=2) + "\n")


def stale(steps=None, register=None):
    """[(key, run, id, plan, measure.py, why)] of the common records no reader may use today, by key. The plan and
    measure.py are those the old result names."""
    out = []
    for key, rec, res in cp.common_records(steps, register):
        why = cp.why_not(rec)
        if why:
            r = load(res)
            root, plan = steps or STEPS, r["plan"]
            measure = r.get("measure") or f"05_verification/{plan.split('/')[1]}/verdicts/{r['id']}/measure.py"    # not named before 2026-11-27
            out.append((key, r["run"], r["id"], root / plan, root / measure, why))
    return out


def shard(items, i, n):
    return [x for p, x in enumerate(items) if p % n == i - 1]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("plan", type=Path, nargs="?")
    a.add_argument("--run")
    a.add_argument("--python", required=True)
    a.add_argument("--register", action="store_true", help="every paying book of the similarity register")
    a.add_argument("--stale", action="store_true", help="the common records that are incomplete or out of date, made again in full")
    a.add_argument("--shard", default="1/1", help="i/n: shard i of n of the register's paying books")
    a.add_argument("--only", help="with --register: these register keys only (comma-separated), within the shard")
    a.add_argument("--keys-file", type=Path, help="with --register: a JSON list of register keys (books of any kind) "
                   "run in place of the paying books (next steps A2: the confirmed books failing Calmar alone)")
    args = a.parse_args()
    if args.stale:
        i, n = (int(x) for x in args.shard.split("/"))
        jobs = shard(stale(), i, n)
        if args.only:
            jobs = [j for j in jobs if j[0] in set(args.only.split(","))]
        print(f"shard {i}/{n}: {len(jobs)} records to make again", flush=True)
        for key, run, rid, plan, measure, why in jobs:
            t0 = time.time()
            remove(run, rid)
            r = record_one(plan, run, args.python, measure_py=measure)
            print(f"{key}: was {why}; {time.time() - t0:.0f} s; now {r['record_state']}; {json.dumps({'step5': r['step5']['status'], 'step6': r['step6']['status']})}", flush=True)
        return
    if args.register:
        i, n = (int(x) for x in args.shard.split("/"))
        if args.keys_file:
            want = set(json.loads(args.keys_file.read_text(encoding="utf-8")))
            books = shard(sorted((b for b in json.loads(REGISTER.read_text(encoding="utf-8")) if b["key"] in want),
                                 key=lambda b: b["key"]), i, n)
        else:
            books = shard(paying_books(), i, n)
        if args.only:
            books = [b for b in books if b["key"] in set(args.only.split(","))]
        print(f"shard {i}/{n}: {len(books)} {'listed' if args.keys_file else 'paying'} books", flush=True)
        for b in books:
            if (folders(b["run"])["result"] / f"{b['id']}.json").exists():
                print(f"{b['key']}: record exists, not run again", flush=True)
                continue
            t0 = time.time()
            try:
                plan, measure, matched = find_plan(b["run"], b["id"])
            except Refused as e:                          # recorded in the log; the shard goes on
                print(f"{b['key']}: refused: {e}", flush=True)
                continue
            r = record_one(plan, b["run"], args.python, measure_py=measure, matched=matched)
            print(f"{b['key']}: {time.time() - t0:.0f} s; {json.dumps({'step6': r['step6']['status']})}", flush=True)
        return
    if not args.plan or not args.run:
        a.error("give a PLAN and --run, or --register")
    r = record_one(args.plan, args.run, args.python)
    print(json.dumps({"common_record": index_line(f"{args.run}/{r['id']}", r)}))


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
