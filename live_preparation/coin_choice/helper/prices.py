"""coin_choice, the prices (card: ../../coin_choice.md): the daily, hourly and four-hour price files of a coin that has
none in trading-bot/local_data/, from the source the rule chooses (ranking.source_rule, fix 2).

For each coin: its history on each source (the coin itself only): Kraken's spot archive (Kraken_OHLCVT_Full, the
daily member), the venue's futures (Kraken Futures' charts API, daily candles), Binance's spot market (<COIN>USDT,
data.binance.vision). The rule for files: the venue's futures when their history is within 90 days (the days never
used, data_use.md) of the longest; else the longest. Then the files, with rows to the same last day as the other files
(--daily-until, --hourly-until):
- Kraken spot: the archive's members by byte ranges, trading-bot/tools/ingest_kraken_archive.py (hourly rows to
  2025-12-31, where the archive part of every hourly file ends), extend_kraken_daily.py, extend_kraken_hourly.py;
- Kraken Futures or Binance: the candles written in the files' 12 columns here, every row inside the sealed holdout
  dropped (the ingest's own bounds, `_holdout_bounds`), the range recorded in coverage.yaml (data/coverage.py);
- the 4-hour file from the hourly one (tools/derive_kraken_bars.py).
Files are named kraken_<COIN>USD_<bar>.csv whatever the source (the name the engine reads); coverage.yaml names the
source of every range. No tool or code in trading-bot/ is changed: its tools are called as they are.
Why this cannot leak: raw price files; every row a finished UTC bar stamped at its opening; no row inside the holdout;
the engine hands each bar's decision the rows up to that bar.
"""
import csv, io, json, re, subprocess, sys, time, urllib.error, urllib.request, zipfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
BOT = REPO / "trading-bot"
DATA = BOT / "local_data"
sys.path.insert(0, str(HERE))
import ranking  # noqa: E402

UA = {"User-Agent": "curl/8.5.0"}
ARCHIVE = "https://assets.kraken.com/marketing/institutions/Kraken_OHLCVT_Full.zip.part0{}"
FUT = "https://futures.kraken.com/api/charts/v1/trade/PF_{}USD/{}?from={}&to={}"
BIN_LIST = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?prefix=data/spot/{}/klines/{}USDT/{}/&delimiter=/"
BIN_FILE = "https://data.binance.vision/data/spot/{}/klines/{s}USDT/{b}/{s}USDT-{b}-{}.zip"
ARCHIVE_HOURLY_END = date(2025, 12, 31)      # where the archive part of every hourly file ends (coverage.yaml)
KRAKEN_PAIR = {"BTC": "XBT", "DOGE": "XDG"}
COLUMNS = ["timestamp", "open", "high", "low", "close", "volume", "close_time", "quote_asset_volume", "number_of_trades",
           "taker_buy_base_asset_volume", "taker_buy_quote_asset_volume", "ignore"]


def get(url, binary=False, method="GET", rng=None, tries=6):
    h = dict(UA, **({"Range": rng} if rng else {}))
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h, method=method), timeout=120) as r:
                return r if method == "HEAD" else (r.read() if binary else json.loads(r.read()))
        except urllib.error.HTTPError as e:
            if e.code in (403, 404):
                return None
            time.sleep(2 ** i)
        except Exception:
            time.sleep(2 ** i)
    raise RuntimeError(f"no answer: {url}")


class Archive:
    """Kraken's full OHLCVT archive (5 parts read as one zip) by HTTP byte ranges: its members, read one at a time."""

    def __init__(self):
        self.sizes = [int(get(ARCHIVE.format(i), method="HEAD").headers["Content-Length"]) for i in range(5)]
        self.offs = [sum(self.sizes[:i]) for i in range(5)]
        self.zf = zipfile.ZipFile(io.BufferedReader(_Ranged(self), 1 << 20))
        self.names = {Path(n).name: n for n in self.zf.namelist()}

    def member(self, name):
        return self.zf.read(self.names[name]) if name in self.names else None      # zipfile checks the CRC32


class _Ranged(io.RawIOBase):
    def __init__(self, a):
        self.a, self.pos, self.size = a, 0, sum(a.sizes)

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, o, w=0):
        self.pos = o if w == 0 else self.pos + o if w == 1 else self.size + o
        return self.pos

    def readinto(self, b):
        n, out = min(len(b), self.size - self.pos), b""
        while n > 0:
            i = max(j for j in range(5) if self.a.offs[j] <= self.pos)
            lo = self.pos - self.a.offs[i]
            hi = min(self.a.sizes[i], lo + n) - 1
            d = get(ARCHIVE.format(i), binary=True, rng=f"bytes={lo}-{hi}")
            out += d
            self.pos += len(d)
            n -= len(d)
        b[:len(out)] = out
        return len(out)


def _days(first, last, n):
    """A source's history: its first and last day, its span in days (first to last), its rows."""
    return {"first_day": str(first), "last_day": str(last), "days": (last - first).days + 1, "rows": n} if n else None


def histories(coin, archive=None):
    """The coin's daily history on each source: {source: {first_day, last_day, days} or None}."""
    out = {}
    raw = archive.member(f"{KRAKEN_PAIR.get(coin, coin)}USD_1440.csv") if archive else None
    if raw:
        t = [int(l.split(b",")[0]) for l in raw.splitlines() if l[:1].isdigit()]
        out["kraken_spot"] = _days(datetime.fromtimestamp(t[0], timezone.utc).date(), datetime.fromtimestamp(t[-1], timezone.utc).date(), len(t))
    else:
        out["kraken_spot"] = None
    fd = futures_candles(coin, "1d", int(datetime(2018, 1, 1, tzinfo=timezone.utc).timestamp()), int(time.time()))
    out["futures"] = _days(min(fd).date(), max(fd).date(), len(fd)) if fd else None
    months = binance_months(coin, "1d")
    if months:
        rows = binance_rows(coin, "1d", "monthly", months[0])
        first = datetime.fromtimestamp(rows[0][0] / 1000, timezone.utc).date() if rows else None
        y, m = map(int, months[-1].split("-"))
        last = date(y + m // 12, m % 12 + 1, 1) - timedelta(days=1)          # the last published month's last day
        out["binance"] = _days(first, last, len(months)) if first else None
    else:
        out["binance"] = None
    return out


def choose(h, end=None):
    """The rule for files (fix 2): the venue's futures when their history is within 90 days of the longest; else the
    longest. Every source is extended to the same last day, so a history's length is counted from its first day to
    `end` (default today)."""
    end = end or date.today()
    span = {s: {"days": (end - date.fromisoformat(x["first_day"])).days + 1} if x else None for s, x in h.items()}
    longest = max((x["days"] for x in span.values() if x), default=0)
    return ranking.source_rule(span, need_days=max(longest - 90, 1))[0]


def futures_candles(coin, res, start, end):
    """{bar start (UTC datetime): (open, high, low, close, volume)} from Kraken Futures' charts API."""
    step = {"1h": 2000 * 3600, "1d": 1500 * 86400}[res]
    out, t = {}, start
    while t < end:
        page = get(FUT.format(coin, res, t, min(end, t + step))) or {}
        for c in page.get("candles", []):
            out[datetime.fromtimestamp(c["time"] // 1000, timezone.utc).replace(tzinfo=None)] = tuple(
                float(c[k]) for k in ("open", "high", "low", "close", "volume"))
        t += step
    return out


def binance_months(coin, bar):
    xml = get(BIN_LIST.format("monthly", coin, bar), binary=True)
    return sorted(re.findall(rf"{coin}USDT-{bar}-(\d{{4}}-\d{{2}})\.zip</Key>", (xml or b"").decode()))


def binance_rows(coin, bar, kind, stamp):
    """One Binance klines file (a month or a day): rows [open time ms, open, high, low, close, volume, close time ms,
    quote volume, trades, taker base, taker quote, ignore], times in ms (the files of 2025 on may hold microseconds)."""
    b = get(BIN_FILE.format(kind, stamp, s=coin, b=bar), binary=True)
    if b is None:
        return []
    z = zipfile.ZipFile(io.BytesIO(b))
    rows = []
    for line in z.read(z.namelist()[0]).decode().splitlines():
        p = line.split(",")
        if not p[0].isdigit():
            continue
        t, ct = int(p[0]), int(p[6])
        t, ct = (t // 1000, ct // 1000) if t > 10 ** 14 else (t, ct)
        rows.append([t, *map(float, p[1:6]), ct, float(p[7]), int(p[8]), float(p[9]), float(p[10]), 0])
    return rows


def fmt(t):
    return t.strftime("%Y-%m-%d %H:%M:%S")


def write_file(coin, bar, rows, source, until):
    """rows: [(bar start datetime, open, high, low, close, volume, quote volume or None, trades or None)], sorted.
    Drops rows after `until` and inside the sealed holdout; writes the file; records its range in coverage.yaml."""
    sys.path.insert(0, str(BOT))
    sys.path.insert(0, str(BOT / "tools"))
    from data import coverage
    import ingest_kraken_archive as ik
    lo, hi = ik._holdout_bounds()
    lo, hi = lo.tz_localize(None) if lo.tzinfo else lo, hi.tz_localize(None) if hi.tzinfo else hi
    sec = {"1h": 3600, "1d": 86400}[bar]
    keep = [r for r in rows if r[0].date() <= until and not (lo <= r[0] < hi)]
    f = DATA / f"kraken_{coin}USD_{bar}.csv"
    if f.exists():
        raise SystemExit(f"{f.name} exists: not overwritten")
    with open(f, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(COLUMNS)
        for t, o, h, l, c, v, q, n in keep:
            w.writerow([fmt(t), o, h, l, c, v, fmt(t + timedelta(seconds=sec - 1)) + ".999", q if q is not None else "",
                        n if n is not None else "", "", "", 0])
    coverage.record(DATA, f.name, keep[0][0], keep[-1][0], source)
    return {"file": f.name, "rows": len(keep), "first": fmt(keep[0][0]), "last": fmt(keep[-1][0]),
            "dropped_in_holdout": sum(1 for r in rows if lo <= r[0] < hi), "source": source}


def from_futures(coin, daily_until, hourly_until):
    start = int(datetime(2018, 1, 1, tzinfo=timezone.utc).timestamp())
    end = int(datetime.combine(daily_until + timedelta(days=1), datetime.min.time(), timezone.utc).timestamp())
    out = []
    for bar, until in (("1d", daily_until), ("1h", hourly_until)):
        c = futures_candles(coin, bar, start, end)
        rows = [(t, *v, None, None) for t, v in sorted(c.items())]
        out.append(write_file(coin, bar, rows, f"Kraken Futures PF_{coin}USD, last-trade candles (charts API)", until))
    return out


def from_binance(coin, daily_until, hourly_until):
    out = []
    for bar, until in (("1d", daily_until), ("1h", hourly_until)):
        raw = []
        months = binance_months(coin, bar)
        for m in months:
            raw += binance_rows(coin, bar, "monthly", m)
        last = datetime.fromtimestamp(raw[-1][0] / 1000, timezone.utc).date() if raw else None
        d = (last + timedelta(days=1)) if last else None
        while d and d <= until:                           # the days after the last published month
            raw += binance_rows(coin, bar, "daily", d.isoformat())
            d += timedelta(days=1)
        rows = sorted({datetime.fromtimestamp(r[0] / 1000, timezone.utc).replace(tzinfo=None): r for r in raw}.items())
        rows = [(t, r[1], r[2], r[3], r[4], r[5], r[7], r[8]) for t, r in rows]
        out.append(write_file(coin, bar, rows, f"Binance spot {coin}USDT klines (data.binance.vision)", until))
    return out


def from_kraken_spot(coin, archive, python, work, daily_until, hourly_until):
    """The path of DATA_COINS_RUN.md and DATA_HOURLY_9_COINS_RUN.md, the bot's tools as they are."""
    pair = KRAKEN_PAIR.get(coin, coin)
    d1, d60 = Path(work) / "arch1d", Path(work) / "arch1h"
    d1.mkdir(parents=True, exist_ok=True)
    d60.mkdir(parents=True, exist_ok=True)
    (d1 / f"{pair}USD_1440.csv").write_bytes(archive.member(f"{pair}USD_1440.csv"))
    cut = int(datetime.combine(ARCHIVE_HOURLY_END + timedelta(days=1), datetime.min.time(), timezone.utc).timestamp())
    (d60 / f"{pair}USD_60.csv").write_bytes(b"".join(l + b"\n" for l in archive.member(f"{pair}USD_60.csv").splitlines()
                                                     if l[:1].isdigit() and int(l.split(b",")[0]) < cut))
    run = lambda *a: subprocess.run([str(python), *map(str, a)], cwd=BOT, check=True, capture_output=True, text=True).stdout
    log = run("tools/ingest_kraken_archive.py", "--resolution", "1440", "--assets", coin, "--archive-dir", d1)
    log += run("tools/ingest_kraken_archive.py", "--resolution", "60", "--assets", coin, "--archive-dir", d60)
    log += run("tools/extend_kraken_daily.py", "--coins", coin, "--until", daily_until)
    log += run("tools/extend_kraken_hourly.py", "--coins", coin, "--until", hourly_until)
    return [{"source": "Kraken spot (archive, then the public API)", "log": log[-2000:]}]


def derive_4h(coin, python):
    subprocess.run([str(python), "tools/derive_kraken_bars.py", "--hours", "4", "--pairs", f"{coin}USD"], cwd=BOT,
                   check=True, capture_output=True)


def fetch(coins, python, work, daily_until, hourly_until, log_file):
    """Every coin of `coins` without a daily file: its histories, the source chosen, its files. Appends one JSON line
    per coin to `log_file` (the record of what was fetched); a coin whose files exist is skipped (resumable)."""
    todo = [c for c in coins if not (DATA / f"kraken_{c}USD_1d.csv").exists()]
    if not todo:
        return []
    archive = Archive()
    done = []
    for c in todo:
        h = histories(c, archive)
        src = choose(h)
        if src == "kraken_spot":
            files = from_kraken_spot(c, archive, python, work, daily_until, hourly_until)
        elif src == "futures":
            files = from_futures(c, daily_until, hourly_until)
        elif src == "binance":
            files = from_binance(c, daily_until, hourly_until)
        else:
            files = []
        if files:
            derive_4h(c, python)
        rec = {"coin": c, "histories": h, "source": src, "files": files}
        with open(log_file, "a") as fh:
            fh.write(json.dumps(rec, default=str) + "\n")
        done.append(rec)
        print(json.dumps({"coin": c, "source": src, "histories": h}, default=str), flush=True)
    return done
