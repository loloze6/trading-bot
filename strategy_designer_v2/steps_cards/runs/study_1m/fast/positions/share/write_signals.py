"""The two ideas that passed the first bar and then failed their own test, in the common format, on our 25 coins, to 2024-12-31 (late data).   /root/venv/bin/python -W ignore positions/share/write_signals.py
-> share/signals/crowd_24.csv.gz, large_24.csv.gz (way 1 long, -1 short, 0 = the signal ends; hours 24). large_24 is empty for most of 2022: the figure is not on file.
Why this can't leak: known_at is the close of the hour that decided; the figures behind it were stamped 10 minutes earlier at the latest (fetch_metrics.py)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); import ideas as I, stands as S
C = I.fast.panel("1h", late=True)["close"]["2021-06":]; W, _ = S.two(C, I.metrics(C.columns))
for k in S.TWO: w = W[k].copy(); w.iloc[-1] = 0; print(k, I.fast.share_signal(k, w, {"bar": "1h"}, 24, folder=HERE))      # every signal ends with the file
