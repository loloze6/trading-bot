"""This direction's signals in the common format (BRIEFS.md rule 15), to 2021, on Binance's closes, 25 coins.   VENV_PYTHON share_all.py   -> share/signals/
falls: way = the position of falls.py (0 to 1), a day held. state_sign: with the day's move in calm, against it in agitation (sign2.py). state: 1 calm, -1 agitated, 0 between (a CONDITION, not a bet; it speaks after a FALL only: root.py, four.py).
Why this can't leak: made at the end of the 4-hour bar from closed hours; fast.share_signal stamps the bar's close."""
import numpy as np, pandas as pd, minutes, fast, candles, falls, sign2
from breaks import limits, HERE
p1 = candles.panel("1h"); C = p1["close"]; px = falls.four(p1); q = sign2.ratio(C)[0]; s = q.lt(limits(q, .2), axis=0) * 1. - q.gt(limits(q, .8), axis=0) * 1.; s = s[s.index.hour % 4 == 3]; s.index = s.index - pd.Timedelta("3h")
for n, w, h in (("falls", falls.signal(C), 24), ("state_sign", sign2.signal(C, "ends"), 24), ("state", s, 4)): print(n, fast.share_signal(n, w, px, h, folder=str(HERE / "share")))
