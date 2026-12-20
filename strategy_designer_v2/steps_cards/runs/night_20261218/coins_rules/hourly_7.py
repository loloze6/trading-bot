"""Task 2 of session E (night of 2026-12-18): the hourly and four-hour files of the 7 coins that have a daily file only
(COMP, ETC, OCEAN, SNX, STORJ, XTZ, YFI), so the 25 coins read on 2026-12-17 have daily and hourly files as the others.

  VENV_PYTHON hourly_7.py [--coins A,B] [--until 2026-11-26]

The hourly part of `live_preparation/coin_choice/helper/prices.py`'s Kraken-spot path (the path of
runs/DATA_HOURLY_9_COINS_RUN.md), the bot's tools as they are: the archive's hourly member cut at 2025-12-31,
tools/ingest_kraken_archive.py --resolution 60, tools/extend_kraken_hourly.py, tools/derive_kraken_bars.py --hours 4.
The daily files are not touched. One JSON line per coin on stdout.
Why this cannot leak: raw price files; every row a finished UTC bar stamped at its opening; the engine hands each bar's
decision the rows up to that bar.
"""
import json, subprocess, sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(REPO / "live_preparation/coin_choice/helper"))
import prices  # noqa: E402

COINS = ["COMP", "ETC", "OCEAN", "SNX", "STORJ", "XTZ", "YFI"]
if "--coins" in sys.argv:
    COINS = sys.argv[sys.argv.index("--coins") + 1].split(",")
UNTIL = sys.argv[sys.argv.index("--until") + 1] if "--until" in sys.argv else "2026-11-26"
WORK = Path(sys.argv[sys.argv.index("--work") + 1]) if "--work" in sys.argv else Path("/tmp/hourly_7")


def main():
    archive = prices.Archive()
    py = sys.executable
    cut = int(datetime.combine(prices.ARCHIVE_HOURLY_END + timedelta(days=1), datetime.min.time(),
                               timezone.utc).timestamp())
    for coin in COINS:
        if (prices.DATA / f"kraken_{coin}USD_1h.csv").exists():
            print(json.dumps({"coin": coin, "skipped": "has an hourly file"}), flush=True)
            continue
        pair = prices.KRAKEN_PAIR.get(coin, coin)
        d60 = WORK / "arch1h"
        d60.mkdir(parents=True, exist_ok=True)
        member = archive.member(f"{pair}USD_60.csv")
        if member is None:
            print(json.dumps({"coin": coin, "skipped": "no hourly member in the archive"}), flush=True)
            continue
        (d60 / f"{pair}USD_60.csv").write_bytes(b"".join(l + b"\n" for l in member.splitlines()
                                                         if l[:1].isdigit() and int(l.split(b",")[0]) < cut))
        run = lambda *a: subprocess.run([py, *map(str, a)], cwd=prices.BOT, check=True, capture_output=True,
                                        text=True).stdout
        log = run("tools/ingest_kraken_archive.py", "--resolution", "60", "--assets", coin, "--archive-dir", d60)
        log += run("tools/extend_kraken_hourly.py", "--coins", coin, "--until", UNTIL)
        prices.derive_4h(coin, py)
        print(json.dumps({"coin": coin, "log": log[-600:]}), flush=True)


if __name__ == "__main__":
    main()
