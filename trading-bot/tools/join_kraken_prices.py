"""Write the joined price series (data/price_series.py): local_data/joined/kraken_<COIN>USD_<1h|4h|1d>.csv, in the
format of Kraken spot's files, from two local sources:
  spot     local_data/kraken_<COIN>USD_<bar>.csv
  Futures  local_data/krakenfutures_<COIN>USD_price_1h.csv (tools/fetch_kraken_futures_candles.py)

One rule for every coin and bar. The join is the first full UTC day of the coin's unbroken history on Kraken Futures:
after its last hole of more than a day, as the path to live counts a coin's history (FET: 116 days without a candle).
  - Before it: spot's rows, unchanged. A coin with no perpetual keeps spot's rows throughout.
  - From it: one row for each bar the venue gave (4h and 1d: built from its hours, tools/derive_kraken_bars.py); open,
    high, low, close are Futures'; volume and trade count are those of spot's own file at the same bar, 0 when nothing
    traded on spot in it; quote_asset_volume = volume x close, as in the spot files.
  - An hour the venue gave no candle for has no row, as the bot had none.
  - The series ends with the first of the two files to end (whole days): a price is never written without its volume.
A coin the venue lists (local_data/krakenfutures_<COIN>USD_analytics_1d.csv) whose hourly candles were not fetched is
refused, never taken for a coin without a perpetual.

  python tools/join_kraken_prices.py [--coins BTC ETH ...]

The folder is computed, so it is not in git: run this once on a new machine, and again after a data tool added days.

Why this can't leak: each bar holds the prices and the volume of its own hours; the join is a past date; nothing is
rescaled or filled.
"""
import argparse, csv, datetime as dt, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from data import coverage, price_series  # noqa: E402
from tools.derive_kraken_bars import FMT, HEADER, aggregate, read  # noqa: E402

DATA = Path(__file__).resolve().parents[1] / "local_data"
HOURS = {"1h": 1, "4h": 4, "1d": 24}
DAY = dt.timedelta(days=1)


def futures_rows(symbol, data):
    """The venue's hourly rows in spot's format (volume left to spot), and their last day; ([], None) without a perpetual."""
    path = Path(data) / f"krakenfutures_{symbol}_price_1h.csv"
    if not path.exists():
        if (Path(data) / f"krakenfutures_{symbol}_analytics_1d.csv").exists():
            raise ValueError(f"{path.name} not fetched: run tools/fetch_kraken_futures_candles.py")
        return [], None
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))[1:]
    out = [[r[0], r[1], r[2], r[3], r[4], "0", r[0][:14] + "59:59.999", "0", "0", "", "", "0"] for r in rows]
    return out, coverage.ranges(coverage.load(data)[path.name])[-1][1]


def join_day(futures):
    """The first full UTC day of the venue's candles after their last hole of more than a day (None without candles)."""
    if not futures:
        return None
    times = [dt.datetime.strptime(r[0], FMT) for r in futures]
    first = max((b for a, b in zip(times, times[1:]) if b - a > DAY), default=times[0])
    return first.date() if first.hour == 0 else first.date() + DAY


def instant(stamp):
    """A row's opening time as 'YYYY-MM-DD HH:MM:SS' (a day written alone: its midnight)."""
    return stamp[:19] if len(stamp) > 10 else stamp + " 00:00:00"


def join(spot, futures, bar, start, last):
    """The rows of the joined file: spot's before the day `start`, then the venue's prices with spot's volume, to the
    day `last`. `spot`: spot's file at this bar; `futures`: the venue's hours."""
    if start is None:
        return [r for r in spot if r[0][:10] <= str(last)]
    out = [r for r in spot if r[0][:10] < str(start)]
    own = {instant(r[0]): r for r in spot if r[0][:10] >= str(start)}
    short = bool(spot) and len(spot[0][0]) == 10        # some daily files write the day alone, others its midnight too
    hours = [r for r in futures if str(start) <= r[0][:10] <= str(last)]
    for r in (hours if bar == "1h" else aggregate(hours, HOURS[bar])):
        s = own.get(instant(r[0]))
        volume, trades = (s[5], s[8]) if s else ("0", "0")
        out.append([instant(r[0])[:10 if short else 19]] + r[1:5] + [volume, r[6], repr(float(volume) * float(r[4])), trades, "", "", "0"])
    return out


def build(symbol, data=None):
    """Writes the coin's joined files; {file name: (first covered day or None, last day, source)} and a summary line."""
    data = Path(data or DATA)
    futures, fut_last = futures_rows(symbol, data)
    start, done, said = join_day(futures), {}, []
    for bar in HOURS:
        name = f"kraken_{symbol}_{bar}.csv"
        if not (data / name).exists():
            continue
        first, spot_last = coverage.ranges(coverage.load(data)[name])[-1]
        last = min(spot_last, fut_last) if start else spot_last
        rows = join(read(data / name), futures, bar, start, last)
        dest = data / price_series.JOINED / name
        dest.parent.mkdir(exist_ok=True)
        tmp = dest.with_suffix(f".tmp{os.getpid()}")
        with tmp.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(HEADER)
            w.writerows(rows)
        tmp.replace(dest)
        done[name] = (first, last, f"spot, then Kraken Futures' price with spot's volume from {start}"
                      if start else "spot throughout (no perpetual on Kraken Futures)")
        said.append(f"{bar} to {last}")
    return done, f"{symbol}: {'Futures from ' + str(start) if start else 'spot throughout'}; {', '.join(said)}"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--coins", nargs="*")
    args = a.parse_args()
    symbols = ([f"{c}USD" for c in args.coins] if args.coins else
               sorted(p.name[len("kraken_"):-len("_1d.csv")] for p in DATA.glob("kraken_*_1d.csv")))
    out = DATA / price_series.JOINED
    out.mkdir(exist_ok=True)
    with ProcessPoolExecutor(max_workers=max(1, (os.cpu_count() or 2) - 1)) as pool:
        entries = {}
        for done, line in pool.map(build, symbols):
            print(line, flush=True)
            entries.update(done)
    coverage.replace(out, entries)                      # a file is written whole: its coverage is the whole of it


if __name__ == "__main__":
    sys.exit(main())
