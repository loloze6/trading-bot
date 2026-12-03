"""A18's check by hand: on one record, the coin-days in the idea's regime recomputed from the record's bars and each
coin's daily price file with regime.coin_regime called directly, against step 6's count; and the book's days (a day
whose start, the close before it, has a coin in the regime) against step 6's book.

  python3 hand_check.py RECORD

Why this cannot leak: it reads a finished record; each day's regime uses closes up to that day's close.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "06_profitability/helper"))
sys.path.insert(0, str(STEPS / "common"))
import check_profitability as cp  # noqa: E402
import regime as R  # noqa: E402
from coins import DATA  # noqa: E402

rec = Path(sys.argv[1])
name = cp.idea_regime(rec)
want = set(name.split())
mine, book_days, all_days = set(), set(), 0
for coin in sorted(p for p in rec.iterdir() if p.is_dir()):
    px = pd.read_csv(DATA / f"kraken_{coin.name}_1d.csv", usecols=["timestamp", "close"])
    px["day"] = pd.to_datetime(px.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    st = R.coin_regime(px.drop_duplicates("day").set_index("day").close)
    ok = pd.Series(True, index=st.index)
    for w in want:
        ok &= st["trend" if w in R.TRENDS else "agitation"] == w
    for f in sorted(coin.glob("w*/bars.csv.gz")):
        days = sorted(pd.to_datetime(pd.read_csv(f, usecols=["timestamp"]).timestamp).dt.normalize().unique())
        all_days += len(days)
        for i, d in enumerate(days):
            if ok.get(d, False):
                mine.add((coin.name, f.parent.name, d))
                if i + 1 < len(days):
                    book_days.add((int(f.parent.name[1:]), days[i + 1]))
book, _, _, _, n_days, *_ = cp.load(rec, name)
step6_book = {(w, d.tz_localize(None)) for w, s in book.items() for d in s.index}
print(f"{rec.name} [{name}]: coin-days of the record {all_days}; in the regime by hand {len(mine)}, by step 6 {n_days}, "
      f"difference {len(mine) - n_days}; the book's days by hand {len(book_days)}, by step 6 {len(step6_book)}, "
      f"differing {len(book_days ^ step6_book)}")
