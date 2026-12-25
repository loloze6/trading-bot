"""Part 1 of RUN.md, the addition: the worst days minute by minute, last price traded and the exchange's mark (what closes a position by force).   VENV_PYTHON -W ignore opposites/moment.py   -> opposites/tables/moment.csv
Why this can't leak: describes days that are over; chooses nothing."""
import io, urllib.request, zipfile; import pandas as pd; from pathlib import Path
H = Path(__file__).resolve().parent; R = []
def day(p, d, kind):
    u = f"https://data.binance.vision/data/futures/um/daily/{kind}/{p}/1m/{p}-1m-{d}.zip"
    try: b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
    except Exception as e: return None
    z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype({i: float for i in range(8)}); x.index = pd.to_datetime(x[0].astype("int64"), unit="ms"); return x.rename(columns={1: "o", 2: "h", 3: "l", 4: "c", 7: "usd"})
for p, d in (("BABYUSDT", "2026-06-05"), ("UNFIUSDT", "2022-06-07"), ("HIFIUSDT", "2025-09-12"), ("BROCCOLI714USDT", "2025-12-31"), ("PEOPLEUSDT", "2024-01-03"), ("SIRENUSDT", "2026-04-04"), ("SIRENUSDT", "2026-03-22"), ("DOGEUSDT", "2021-01-28"), ("RAVEUSDT", "2026-04-09"), ("SOONUSDT", "2025-11-05"), ("STOUSDT", "2026-04-02")):
    x, m = day(p, d, "klines"), day(p, d, "markPriceKlines")
    if x is None: R.append({"coin": p, "day": d}); continue
    o = x.o.iloc[0]; t = x.h.idxmax(); up = lambda k, s: int((s.l >= k * o).sum()) if s is not None else None
    R.append({"coin": p[:-4], "day": d, "high x open, traded": round(x.h.max() / o, 2), "at": str(t)[11:16], "mark high x open": round(m.h.max() / m.o.iloc[0], 2) if m is not None else None, "close x open": round(x.c.iloc[-1] / o, 2), "minutes wholly over 1.5x, traded": up(1.5, x), "mark": up(1.5, m), "over 3x, traded": up(3, x), "over 3x, mark": up(3, m), "from 1.2x to the high, minutes": int((t - x.index[x.h >= 1.2 * o][0]).seconds / 60) if (x.h >= 1.2 * o).any() else None, "traded in the minute of the high, thousand $": round(x.usd[t] / 1e3), "traded over 3x, thousand $": round(x.usd[x.h >= 3 * o].sum() / 1e3)})
T = pd.DataFrame(R); T.to_csv(H / "tables/moment.csv", index=False); print(T.T.to_string())
