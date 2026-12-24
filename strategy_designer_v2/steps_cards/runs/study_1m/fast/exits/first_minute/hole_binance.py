"""Does Binance's book empty at 22:00 UTC too?   VENV_PYTHON hole_binance.py -> hole_binance.json      5 days on which Kraken had its hole, 6 coins; Binance's public daily files (data.binance.vision, bookDepth: money within
0.2 % of the price, a picture each 30 s or so). The lowest picture of each window beside the middle of 21:50 to 22:00. Looked at once, no rule written before. Money in the book only: no price read, so nothing can leak."""
import collections, csv, io, json, statistics as st, urllib.request, zipfile
from pathlib import Path
A = collections.defaultdict(list); W = (("21:58:00", "22:00:00"), ("22:00:00", "22:01:00"), ("22:01:00", "22:02:00"), ("22:02:00", "22:05:00"))
for d in ("2026-06-29", "2026-07-10", "2026-07-31", "2026-08-17", "2026-08-24"):
    for c in "GRT ATOM FIL CRV DOGE AAVE".split():
        u = f"https://data.binance.vision/data/futures/um/daily/bookDepth/{c}USDT/{c}USDT-bookDepth-{d}.zip"; z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read())); R = list(csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0])))); by = collections.defaultdict(float); lv = min(abs(float(r["percentage"])) for r in R)
        for r in R:
            if abs(float(r["percentage"])) == lv: by[r["timestamp"][11:]] += float(r["notional"])
        base = st.median(v for t, v in by.items() if "21:50:00" <= t < "22:00:00")
        for a, b in W:
            if v := [x for t, x in by.items() if a <= t < b]: A[a].append(min(v) / base)
o = {"within, % of price": lv, **{f"from {a}": {"coin-days": len(v), "middle": round(st.median(v), 2), "lowest": round(min(v), 2)} for a, v in A.items()}}; (Path(__file__).resolve().parent / "hole_binance.json").write_text(json.dumps(o, indent=1) + "\n"); print(o)
