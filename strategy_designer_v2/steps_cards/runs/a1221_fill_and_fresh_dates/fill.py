"""Fill the hourly, 4-hour and daily Kraken files from the day after their last row to UNTIL (the operator's choice,
2026-12-21: "fill the data first, then rerun fresh dates"; runs/A1221_FILL_AND_FRESH_DATES_RUN.md).

Hourly: Kraken's public Trades made into hourly bars by the existing tool's own functions
(trading-bot/tools/extend_kraken_hourly.py: `trade_bars`, `row`, `same`; unchanged, imported). The tool checks a coin's
trades against the archive's last published day before using them; no archive quarter is published after the files'
last day (2026-11-17), so the same check is made against the file's own last day(s), themselves written from the trades
and checked against the 2026Q3 archive (coverage.yaml): the coin's last CHECK_DAYS days rebuilt from the trades must
equal the file, every hour (prices equal, volume within 1e-9, trade count equal; `same`), or nothing is written for
that coin. Then the hours after the file's last row are appended, never an hour the file already has.
4-hour: rebuilt from the hourly file by the existing tool (`derive_kraken_bars.derive`, unchanged).
Daily: the existing tool (`extend_kraken_daily.extend`, unchanged; Kraken's public daily candles).

Proof that no existing row changed: every file must start with its bytes at BASE (the commit the fill starts from),
checked before each commit; the record adds `git diff --numstat BASE` (0 lines deleted per file).
Each coin is committed on its own (a stop loses at most the coin in progress; `trade_bars` saves its progress every
200 calls, outside git, and resumes from it).

  VENV_PYTHON runs/a1221_fill_and_fresh_dates/fill.py --coins BTC ETH ... [--check-days 3 --check-coins ETH XRP LTC]
                                                       [--daily] [--no-commit]

Why this can't leak: only finished days are written (UNTIL is a finished UTC day); an hourly bar holds only the trades
of its own hour (`trade_bars` buckets each trade by its own timestamp's hour) and is stamped with the hour's start; a
4-hour bar holds only its four hours; the engine hands each bar's decision the rows up to that bar.
"""
import argparse, csv, datetime as dt, json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
BOT = REPO / "trading-bot"
sys.path.insert(0, str(BOT / "tools")); sys.path.insert(0, str(BOT))
import extend_kraken_hourly as H  # noqa: E402
import extend_kraken_daily as D  # noqa: E402
import derive_kraken_bars as V  # noqa: E402
from data import coverage  # noqa: E402

DATA = BOT / "local_data"
BASE = "2f8c9a6fe52"
UNTIL = dt.date(2026, 12, 20)          # the last finished UTC day when the fill started (2026-12-21)
UTC = dt.timezone.utc
PROOF = HERE / "fill_proof.json"
TRADES_SOURCE = "Kraken public trades, made into hourly bars (tools/extend_kraken_hourly.py)"


def log(s):
    print(f"{dt.datetime.now(UTC):%H:%M:%S} {s}", flush=True)


def at_base(path):
    """The file's bytes at BASE."""
    return subprocess.run(["git", "show", f"{BASE}:{path.relative_to(REPO)}"], cwd=REPO, capture_output=True, check=True).stdout


def keeps_base(path):
    """(the file starts with its bytes at BASE, the number of bytes added)."""
    b, now = at_base(path), path.read_bytes()
    return now.startswith(b), len(now) - len(b)


def load():
    return json.loads(PROOF.read_text()) if PROOF.exists() else {"base": BASE, "until": str(UNTIL), "coins": {}, "daily": {}}


def save(p):
    tmp = PROOF.with_suffix(".tmp"); tmp.write_text(json.dumps(p, indent=1) + "\n"); tmp.replace(PROOF)


def ts(s):
    return int(dt.datetime.strptime(s[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=UTC).timestamp())


def commit(msg, paths):
    for i in range(10):
        a = subprocess.run(["git", "add", "--", *map(str, paths)], cwd=REPO, capture_output=True, text=True)
        if a.returncode == 0:
            c = subprocess.run(["git", "commit", "-q", "-m", msg + "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
                                "Claude-Session: https://claude.ai/code/session_012maTgVFHpcKM7TUUaUvTig"], cwd=REPO, capture_output=True, text=True)
            if c.returncode == 0 or "nothing to commit" in c.stdout + c.stderr:
                break
        time.sleep(3)
    else:
        raise RuntimeError(f"commit failed: {msg}")
    for i in range(4):
        if subprocess.run(["git", "push", "-q", "-u", "origin", "a1221-fill-and-fresh-dates"], cwd=REPO, capture_output=True).returncode == 0:
            return
        time.sleep(2 ** (i + 1))
    log("  push failed (kept locally; pushed with the next coin)")


def fill_hourly(coin, check_days, p):
    h1, h4 = DATA / f"kraken_{coin}USD_1h.csv", DATA / f"kraken_{coin}USD_4h.csv"
    st = p["coins"].setdefault(coin, {})
    if st.get("committed") or st.get("refused"):
        return log(f"{coin}: {'done' if st.get('committed') else 'refused'} before: skipped")
    if not st.get("hourly_written"):
        if h1.read_bytes() != at_base(h1):
            raise RuntimeError(f"{coin}: the hourly file differs from BASE but is not recorded as written: look first")
        rows = list(csv.reader(h1.open(encoding="utf-8", newline="")))
        last_t = ts(rows[-1][0])
        last_day = dt.datetime.fromtimestamp(last_t, UTC).date()
        c0 = int(dt.datetime.combine(last_day - dt.timedelta(days=check_days - 1), dt.time(), UTC).timestamp())
        c1 = int(dt.datetime.combine(last_day + dt.timedelta(days=1), dt.time(), UTC).timestamp())
        end = int(dt.datetime.combine(UNTIL + dt.timedelta(days=1), dt.time(), UTC).timestamp())
        t0 = time.time()
        bars, calls = H.trade_bars(coin, c0, end, log)
        ref = {ts(r[0]): (r[1], r[2], r[3], r[4], r[5], r[8]) for r in rows[1:] if c0 <= ts(r[0]) < c1}
        built = {t: b for t, b in bars.items() if c0 <= t < c1}
        bad = sorted(t for t in set(ref) | set(built) if t not in ref or t not in built or not H.same(ref[t], built[t]))
        st.update({"check": {"days": f"{dt.datetime.fromtimestamp(c0, UTC):%Y-%m-%d} to {last_day}",
                             "hours_in_file": len(ref), "hours_from_trades": len(built), "differ": len(bad),
                             "first_differences": [dt.datetime.fromtimestamp(t, UTC).strftime("%Y-%m-%d %H:%M") for t in bad[:5]]},
                   "calls": calls, "minutes": round((time.time() - t0) / 60, 1)})
        if bad:
            st["refused"] = f"{len(bad)} of {len(ref)} checked hours differ: nothing written"
            save(p); return log(f"{coin}: REFUSED, {st['refused']}")
        new = [H.row(t, *bars[t]) for t in sorted(bars) if last_t < t < end]       # never an hour the file already has
        tmp = h1.with_suffix(".csv.filltmp")
        tmp.write_bytes(h1.read_bytes())
        with tmp.open("a", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(new)
        tmp.replace(h1)
        st.update({"hourly_written": True, "hours_added": len(new), "first_added": new[0][0] if new else None,
                   "last_added": new[-1][0] if new else None,
                   "hours_without_trade": (end - last_t) // 3600 - 1 - len(new)})
        save(p)
    if max(r[1] for r in coverage.ranges(coverage.load(DATA).get(h1.name))) < UNTIL:      # recorded once
        last_day = dt.datetime.fromtimestamp(ts(at_base(h1).decode().rstrip("\n").rsplit("\n", 1)[-1]), UTC).date()
        coverage.record(DATA, h1.name, last_day + dt.timedelta(days=1), UNTIL, TRADES_SOURCE)
    log(f"  {V.derive(h1, 4)}")
    for f in (h1, h4):
        ok, added = keeps_base(f)
        if not ok:
            raise RuntimeError(f"{f.name}: a row present at BASE changed: stopped, nothing committed")
        st[f"{f.name}_keeps_base"] = {"rows_before_byte_identical": True, "bytes_added": added}
    st["4h_last"] = list(csv.reader(h4.open(encoding="utf-8")))[-1][0]
    save(p)
    commit(f"data: {coin} hourly and 4-hour bars filled to {UNTIL} from Kraken's public trades", [h1, h4, DATA / "coverage.yaml", PROOF])
    st["committed"] = True; save(p)
    log(f"{coin}: {st['hours_added']} hours added ({st['first_added']} to {st['last_added']}); check {st['check']['days']}: "
        f"{st['check']['hours_in_file']} hours, {st['check']['differ']} differ; {st['calls']} calls, {st['minutes']} min")


def fill_daily(coins, p):
    for c in coins:
        path = DATA / f"kraken_{c}USD_1d.csv"
        if p["daily"].get(c, {}).get("done"):
            continue
        line = D.extend(path, str(UNTIL))
        ok, added = keeps_base(path)
        if not ok:
            raise RuntimeError(f"{path.name}: a row present at BASE changed: stopped")
        p["daily"][c] = {"result": line, "rows_before_byte_identical": True, "bytes_added": added,
                         "last_day": list(csv.reader(path.open(encoding="utf-8")))[-1][0], "done": True}
        save(p); log(line); time.sleep(1)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--coins", nargs="+", required=True)
    a.add_argument("--check-days", type=int, default=3)
    a.add_argument("--check-coins", nargs="*", default=[], help="coins checked on --check-days days (the others: 1 day, the tool's own rule)")
    a.add_argument("--daily", action="store_true", help="the daily files of --coins (one commit)")
    args = a.parse_args()
    p = load()
    if args.daily:
        fill_daily(args.coins, p)
        commit(f"data: daily bars of {len(args.coins)} coins filled to {UNTIL} (tools/extend_kraken_daily.py)",
               [DATA / f"kraken_{c}USD_1d.csv" for c in args.coins] + [DATA / "coverage.yaml", PROOF])
        return
    for c in args.coins:
        fill_hourly(c, args.check_days if c in args.check_coins else 1, p)


if __name__ == "__main__":
    main()
