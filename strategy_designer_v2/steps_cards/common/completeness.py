"""Is a backtest record complete? (step 4's card, "A complete record"; topic 84; the operator, 2026-12-29: "Go for step 1,
the complete backtests design".)

A record is asked a list of coins and windows. Each (coin, window) is in one of three states:
  done         the engine ran it
  impossible   the data rule leaves it out, with its reason (common/data_use.md, section 3: the coin's first 90 days, a
               history shorter than the plan's warm-up, a hole in its prices): nobody could run it
  missing      it could be run and was not (dates not fetched, the engine stopped, a call cut): the record is INCOMPLETE
A complete record can still be OUT OF DATE: made with another rule, config or prices than today's.
`completeness.json`, beside the record's run.md, says both; `require(record)` stops a reader on a record that is
incomplete or out of date and lists what to make again. One function for every reader; no value is ever put in place of
what was not run.

  VENV_PYTHON common/completeness.py                    every common record of the register: its state (reads the files)
  VENV_PYTHON common/completeness.py --stamp            writes completeness.json for the records made before it existed
  VENV_PYTHON orchestration/common_record/helper/common_record.py --stale --python VENV_PYTHON     makes them again

Limits, said: the prices are compared on the files of the coins traded (the daily file and the plan's bar), up to the
record's last window; a feed's file (funding, open interest ...) is not compared. The engine's own code is not read:
RULE is raised by hand when a change to it, or to the data rule, changes results.
Why this cannot leak: it reads dates, file contents' hashes and the closes a record already holds; it decides nothing
about a trade.
"""
import argparse, hashlib, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import coins as co  # noqa: E402
from lib import write_atomic, utc_now  # noqa: E402

FILE = "completeness.json"
RULE = 1                 # raised when a change to the engine or to the data rule changes the results: every record is then out of date
STEPS = Path(__file__).resolve().parents[1]
REGISTER = STEPS / "orchestration" / "ideas_similarities_check" / "register" / "books.json"


class Incomplete(Exception):
    """A record a reader may not use: incomplete, out of date, or without its completeness file."""


# ---- what is asked ------------------------------------------------------------------------------------------------
def coin_windows(windows, coin_list, usable=co.usable, warmup_seconds=None, data=None, bar=None):
    """{coin: ([K of each window it is used in], {reason: [K left out]})}: one count for every coin, made before the
    engine runs (common/data_use.md, section 3). A window is used when it starts after the coin's first 90 days
    (`usable`), the coin's history covers the warm-up the wrapper loads for the plan (`warmup_seconds`,
    coins.plan_warmup), and it has no hole of more than one day; K is the window's number in the file (w1 = its first
    window for every coin). `data`: the folder of the coins' daily files (default: coins.DATA). `bar`: the plan's bar;
    for a bar shorter than a day, the file the engine reads for it must also cover the warm-up and the window
    (coins.left_out)."""
    out = {}
    for c in coin_list:
        d, b, keep, left = None, False, [], {}
        for k, w in enumerate(windows, 1):
            start, end = w["test"]["start"], w["test"]["end"]
            if not usable(c, start):
                why = co.FIRST_DAYS
            else:
                d = co.dates(c, data or co.DATA) if d is None else d
                if b is False:
                    b = co.bar_periods(c, bar, data or co.DATA) if bar and co.bar_seconds(bar) < 86400 else None
                why = co.left_out(c, start, end, data=data or co.DATA, days=d, warmup_seconds=warmup_seconds, bar=bar, bars=b)
            if why is None:
                keep.append(k)
            else:
                left.setdefault(why, []).append(k)
        out[c] = (keep, left)
    return out


# ---- what it was made with ----------------------------------------------------------------------------------------
def config_sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:16]


def series_folder(name):
    """The price files a record was made on, whatever series this process reads (trading-bot/data/price_series.py):
    the common records are made on spot's, the tests before going live run on the joined ones."""
    return co.STEPS.parents[1] / "trading-bot" / "local_data" / ("" if name == co._series.SPOT else name)


_prices = {}


def prices_sha(coin, bar, to, data=None):
    """One hash of the coin's price rows up to the day `to` included: its daily file (what the data rule reads) and the
    file of the plan's bar. Days added after `to` do not change it; a row corrected before it does."""
    data = Path(data or co.DATA)
    files = [f for f in dict.fromkeys([data / f"kraken_{coin}USD_1d.csv", co.bar_file(coin, bar, data)]) if f is not None]
    key = (coin, bar, to, tuple((str(f), f.stat().st_mtime_ns, f.stat().st_size) for f in files if f.exists()))
    if key not in _prices:
        h = hashlib.sha256()
        for f in files:
            if not f.exists():
                h.update(b"absent")                             # the file coming back, or going, changes the hash
                continue
            raw = f.read_bytes(); end = len(raw)
            while end > 0:                                      # from the end: the rows after `to` are left out
                start = raw.rfind(b"\n", 0, end - 1) + 1
                if start == 0 or raw[start:start + 10].decode() <= to:
                    break
                end = start
            h.update(raw[:end])
        _prices[key] = h.hexdigest()[:16]
    return _prices[key]


def made_with(config, bar, coin_list, to, warmup_seconds, data=None):
    return {"rule": RULE, "price_series": co.PRICE_SERIES, "config": config_sha(config),
            "config_file": os.path.relpath(config, STEPS), "warmup_seconds": warmup_seconds,
            "prices_to": to, "prices": {f"{c}USD": prices_sha(c, bar, to, data) for c in coin_list}}


# ---- the file -----------------------------------------------------------------------------------------------------
def build(asked, done, failed=None, extra=None):
    """The state of each coin's windows. `asked`: coin_windows' answer; `done`: {coin: windows run}; `failed`: {coin:
    {window: reason}} for those the engine did not run; `extra`: windows run that the rule refuses today."""
    out, whole = {}, True
    for c, (keep, left) in asked.items():
        ran, why = set(done.get(c, ())), (failed or {}).get(c, {})
        miss, over = {}, sorted(ran - set(keep))
        for k in sorted(set(keep) - ran):
            miss.setdefault(why.get(k, "never run"), []).append(k)
        out[f"{c}USD"] = {"done": sorted(ran & set(keep)), "impossible": left, "missing": miss, **({"not allowed today": over} if over else {})}
        whole = whole and not miss and not over
    return {"state": "complete" if whole else "incomplete", "coins": out}


def write(record, asked, done, failed, bar, windows, config, warmup_seconds, data=None, **more):
    """completeness.json of a record just made (or, with `stamped`, of one made before the file existed)."""
    to = max(w["test"]["end"] for w in windows)
    doc = {**build(asked, done, failed), "bar": bar, "windows": len(windows),
           "made_with": made_with(config, bar, list(asked), to, warmup_seconds, data), "written_utc": utc_now(), **more}
    write_atomic(Path(record) / FILE, json.dumps(doc, indent=1) + "\n")
    return doc


# ---- the one check ------------------------------------------------------------------------------------------------
def for_portfolio(record):
    """A record of a group (04_backtest/<run>/<group>/backtests/<id>: the common records, a final test's ...): what the
    portfolio's tools decide on. A research record is 04_backtest/<run>/backtests/<id>."""
    p = Path(record).resolve()
    return p.parent.name == "backtests" and p.parents[2].parent.name == "04_backtest"


def why_not(record, have=None, data=None):
    """None when the record may be used, else why, in words. `have`: the (coin symbol, 'wK') pairs its reader found in
    the record's rows; they must be the ones the file says were done."""
    record = Path(record)
    f = record / FILE
    if not f.exists():
        return "no completeness file: made before the check existed (completeness.py --stamp)" if for_portfolio(record) else None
    d = json.loads(f.read_text(encoding="utf-8"))
    miss = [(c, why, ks) for c, v in d["coins"].items() for why, ks in v["missing"].items()]
    if miss:
        n = sum(len(ks) for _, _, ks in miss)
        return f"incomplete: {n} coin-windows not run, e.g. {miss[0][0]} w{miss[0][2][0]} ({miss[0][1]})"
    over = [(c, v["not allowed today"]) for c, v in d["coins"].items() if v.get("not allowed today")]
    if over:
        return f"incomplete: {sum(len(ks) for _, ks in over)} coin-windows run that today's rule leaves out, e.g. {over[0][0]} w{over[0][1][0]}"
    m = d["made_with"]
    if d.get("closes_differ"):
        return f"out of date: its prices are not today's ({', '.join(sorted(d['closes_differ'])[:3])})"
    if m["rule"] != RULE:
        return f"out of date: made under rule {m['rule']}, today's is {RULE}"
    if m.get("config_file") and (STEPS / m["config_file"]).exists() and config_sha(STEPS / m["config_file"]) != m["config"]:
        return "out of date: its config changed"
    moved = [c for c, s in m["prices"].items() if prices_sha(c.removesuffix("USD"), d["bar"], m["prices_to"], data or series_folder(m["price_series"])) != s]
    if moved:
        return f"out of date: the prices of {', '.join(moved[:3])}{' ...' if len(moved) > 3 else ''} changed since"
    if have is not None:
        said = {(c, f"w{k}") for c, v in d["coins"].items() for k in v["done"]}
        if set(have) != said:
            return f"its rows are not what its file says: {len(said - set(have))} coin-windows absent, {len(set(have) - said)} not listed"
    return None


def local(record):
    """The (coin symbol, 'wK') pairs whose bars are on this machine: what steps 5 and 6 read."""
    return {(p.parent.parent.name, p.parent.name) for p in Path(record).glob("*/w*/bars.csv.gz")}


def require(record, have=None, data=None):
    why = why_not(record, have, data)
    if why:
        raise Incomplete(f"{Path(record).name}: {why}")


# ---- the records made before the file existed ---------------------------------------------------------------------
def closes_differ(chart, bar, data=None):
    """{coin: bars whose close in the record is not today's price file's}. The engine writes a close at 6 decimals and
    the chart file keeps 6 significant digits: compared at that precision."""
    import pandas as pd
    out = {}
    for sym, g in chart.groupby("coin"):
        f = co.bar_file(sym.removesuffix("USD"), bar, Path(data or co.DATA))
        p = pd.read_csv(f, usecols=["timestamp", "close"])
        t = pd.to_datetime(p.timestamp, format="ISO8601", utc=True).dt.floor(f"{co.bar_seconds(bar)}s")
        now = p.close.groupby(t).last().round(6)
        was = g.set_index(pd.to_datetime(g.timestamp, format="ISO8601", utc=True)).close
        x = now.reindex(was.index)
        n = int((x.isna() | ((was - x).abs() > 1e-5 * x.abs() + 1e-9)).sum())
        if n:
            out[sym] = n
    return out


def stamp(record, plan, python, coin_list, windows):
    """The completeness file of an old common record: what today's rule asks against the rows it holds, and its closes
    against today's price files. A record that passes both is what a new run would give; else it says what is wrong."""
    import pandas as pd
    from lib import header_fields
    record, plan = Path(record), Path(plan)
    bar, config = header_fields(plan.read_text(encoding="utf-8"))["data-bar"], plan.with_name(plan.stem + "_config.json")
    warm = co.plan_warmup(python, config, bar)
    b = pd.read_csv(record / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close"])
    done = {}
    for c, w in b[["coin", "window"]].drop_duplicates().itertuples(index=False):
        done.setdefault(c.removesuffix("USD"), []).append(int(w[1:]))
    return write(record, coin_windows(windows, coin_list, warmup_seconds=warm, bar=bar), done, None, bar, windows, config, warm,
                 stamped="made before this file existed; windows and closes compared with today's rule and price files",
                 closes_differ=closes_differ(b, bar))


def common_records(steps=None, register=None):
    """[(key, record folder, its result file)] of every register book with a common record, its rows there or not: one
    whose remake was cut or failed stays on the list."""
    steps = Path(steps or STEPS)
    out = []
    for r in json.loads(Path(register or REGISTER).read_text(encoding="utf-8")):
        rec = steps / "04_backtest" / r["run"] / "common" / "backtests" / r["id"]
        res = steps / "orchestration" / "common_record" / r["run"] / f"{r['id']}.json"
        if res.exists():
            out.append((r["key"], rec, res))
    return sorted(out)


def _stamp_one(job):
    rec, plan, coin_list, windows = job
    try:
        stamp(rec, plan, sys.executable, coin_list, windows)
        return None
    except (Exception, SystemExit) as e:         # said, not hidden: the record stays without its file, so unusable
        return f"{Path(rec).name}: {type(e).__name__}: {str(e)[:200]}"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--stamp", action="store_true", help="write the file of the common records that have none")
    a.add_argument("--workers", type=int, default=4)
    args = a.parse_args()
    recs = common_records()
    if args.stamp:
        from concurrent.futures import ProcessPoolExecutor
        jobs = []
        for _, rec, res in recs:
            if not (rec / FILE).exists() and (rec / "chart_bars.csv.gz").exists():
                r = json.loads(res.read_text(encoding="utf-8"))
                jobs.append((str(rec), str(STEPS / r["plan"]), [c.removesuffix("USD") for c in r["coins_asked"]],
                             json.loads((STEPS / r["windows_file"]).read_text(encoding="utf-8"))))
        with ProcessPoolExecutor(args.workers) as ex:
            for e in filter(None, ex.map(_stamp_one, jobs, chunksize=1)):
                print("NOT STAMPED", e, flush=True)
    n = {}
    for key, rec, _ in recs:
        why = why_not(rec)
        kind = "complete" if why is None else why.split(":")[0]
        n[kind] = n.get(kind, 0) + 1
        if why:
            print(f"{key}: {why}")
    print(json.dumps({"common records": len(recs), **n}))


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    main()
