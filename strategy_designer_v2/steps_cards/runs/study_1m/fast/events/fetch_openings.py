"""The minute a coin first traded against dollars on Coinbase (USD) and against won on Upbit (KRW), to 2021-12-31. Free public candles, no key.
  /root/venv/bin/python events/fetch_openings.py coinbase|upbit [late]   -> events/share/openings_<venue>.csv (coin, first_minute_utc); `late`: to 2024-12-31, file openings_<venue>_late.csv (fifth rule of RUN.md)
Only the TIME of the first candle is kept, no price. Pairs already open when the venue's record starts are dropped by the caller (first day = the venue's first day).
What is missing: pairs the venue removed since and no longer lists (Upbit gives only today's markets; Coinbase keeps the removed ones in its list).
Why this can't leak: a first trade is public the minute it happens; the notice that came before it is not used."""
import csv, json, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path
HERE = Path(__file__).resolve().parent; (HERE / "share").mkdir(exist_ok=True); U = timezone.utc; LATE = sys.argv[2:] == ["late"]; END = datetime(2025 if LATE else 2022, 1, 1, tzinfo=U)
def get(u):
    for k in range(8):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client", "Accept": "application/json"}), timeout=30))
        except urllib.error.HTTPError as e:
            if e.code in (400, 404): return []
            time.sleep(1.5 * (k + 1))
        except Exception: time.sleep(1.5 * (k + 1))
    return None
iso = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")
def coinbase(p):
    c = lambda a, b, g: sorted(x[0] for x in get(f"https://api.exchange.coinbase.com/products/{p}/candles?granularity={g}&start={iso(a)}&end={iso(b)}") or [])
    a = datetime(2015, 1, 1, tzinfo=U); d = []
    while a < END and not d: d = c(a, min(a + timedelta(299), END), 86400); a += timedelta(299)
    if not d: return None
    t = datetime.fromtimestamp(d[0], U); h = c(t, t + timedelta(hours=24), 300); h = [x for x in h if x >= d[0]]
    if not h: return None
    t = datetime.fromtimestamp(h[0], U); m = c(t, t + timedelta(minutes=6), 60); return datetime.fromtimestamp(m[0] if m else h[0], U)
def upbit(m):
    q = lambda unit, to, n: get(f"https://api.upbit.com/v1/candles/{unit}?market={m}&count={n}&to={iso(to)}") or []
    to, last = END, None
    while True:
        x = q("days", to, 200); time.sleep(.25)
        if not x: break
        last = min(i["candle_date_time_utc"] for i in x); to = datetime.fromisoformat(last).replace(tzinfo=U)
        if len(x) < 200: break
    if not last: return None
    t = datetime.fromisoformat(last).replace(tzinfo=U); x = q("minutes/10", t + timedelta(hours=25), 160); time.sleep(.25)
    if not x: return None
    t = datetime.fromisoformat(min(i["candle_date_time_utc"] for i in x)).replace(tzinfo=U); y = q("minutes/1", t + timedelta(minutes=11), 11); time.sleep(.25)
    y = [i["candle_date_time_utc"] for i in y if i["candle_date_time_utc"] >= t.strftime("%Y-%m-%dT%H:%M")]
    return datetime.fromisoformat(min(y)).replace(tzinfo=U) if y else t
v = sys.argv[1]
L = [p["id"] for p in get("https://api.exchange.coinbase.com/products") if p["quote_currency"] == "USD"] if v == "coinbase" else [m["market"] for m in get("https://api.upbit.com/v1/market/all") if m["market"].startswith("KRW-")]
with ThreadPoolExecutor(4 if v == "coinbase" else 2) as ex: R = list(zip(L, ex.map(coinbase if v == "coinbase" else upbit, L)))
R = sorted((t, p.replace("KRW-", "").replace("-USD", "")) for p, t in R if t and t < END)
with open(HERE / f"share/openings_{v}{'_late' if LATE else ''}.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(["coin", "first_minute_utc"]); [w.writerow([p, t.strftime("%Y-%m-%d %H:%M")]) for t, p in R]
print(v, "pairs", len(L), "opened to", END.year - 1, len(R))
