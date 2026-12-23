"""The premium direction's signals in the common format (fast.share_signal), failed ones too; days to 2021.  VENV_PYTHON share/share_signals.py   (after ../fetch.py)
  signals/<name>.csv.gz   known_at (UTC, the bar's close), coin, way, hours. Way: the one expected before the run (`with` or `against` the gap: wave1.py's table).
  gap_z_1h.csv.gz         the raw matter, for crossings: each coin's Binance premium (perpetual against spot), z of its last 30 days, hourly, stamped at the hour's START, known at its END, from 2020-01
  funding_z_1h.csv.gz     the same for the last 24 hours of funding paid, every 8 hours
A z under -2 right after a fall = sellers with borrowed money were in a hurry (`forced`: bet against it: t 1.8 over 4 h, gone one hour late).
Why this can't leak: as wave1.py: closed hours, 30 days ending there."""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent)); import wave1 as w, wave2 as w2
fast, px = w.fast, w2.px; S = w.signals(px)
for n, h in (("own", 24), ("rush", 4), ("forced", 4), ("deribit", 24), ("derifund", 24), ("korea", 24), ("lend", 24)): print(n, fast.share_signal(f"gap_{n}", S[n][2] * w.extreme(S[n][1], h), px, h, folder=H))
print("us_buyers", fast.share_signal("us_buyers", w2.build()["avg24 long"], px, 24, folder=H))
S["own"][1].dropna(how="all").round(2).rename_axis("hour").to_csv(H / "gap_z_1h.csv.gz"); f = w.z(S["fund"][1]).dropna(how="all"); f[f.index.hour % 8 == 7].round(2).rename_axis("hour").to_csv(H / "funding_z_1h.csv.gz")
