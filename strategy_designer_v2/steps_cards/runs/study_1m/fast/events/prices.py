"""Prices around an event, from public archives. bars(coin): 15-minute dollar bars of a coin on Binance spot (USDT pair; before it exists, BTC pair x BTC). minutes(coin, day): one-minute
opens in dollars. gate(coin, month): one-minute opens on Gate.io (coins not yet on Binance). at(coin, t): the price a taker finds at t = the open of the first bar starting at or after t.
Why this can't leak: at(t) reads the first price AT or AFTER t, never one before; nothing after 2021-12-31 is on disk or asked for."""
import functools, gzip, io, sys, threading, urllib.error, zipfile
from pathlib import Path
import numpy as np, pandas as pd
import os; os.environ.setdefault("STUDY_CACHE", "/root/events_data"); sys.path.insert(0, str(Path(__file__).resolve().parents[2])); from fetch_binance_daily import get
D = Path("/root/events_data"); M1 = D / "min"; M1.mkdir(exist_ok=True); H = 3_600_000; DAY = 24 * H; LAST = 1640995200000; NEVER = {"ICP", "CVX", "QNT", "MANA"}
def _load(p):
    f = D / "bars15" / f"{p}.npz"
    if not f.exists(): return None
    z = np.load(f); return z["t"], z["o"], z["c"], z["v"]
@functools.lru_cache(None)
def btc(): return _load("BTCUSDT")
@functools.lru_cache(900)
def bars(c):
    """t, open, close, value in dollars; the USDT pair from its 25th hour, the BTC pair before."""
    assert c not in NEVER; u, b = _load(c + "USDT"), _load(c + "BTC") if c != "BTC" else None
    if b is not None:
        T, O, C, _ = btc(); i = np.searchsorted(T, b[0]); ok = (i < len(T)); ok[ok] &= T[i[ok]] == b[0][ok]; j = i[ok]; b = tuple(x[ok] for x in b); b = (b[0], b[1] * O[j], b[2] * C[j], b[3] * O[j])
        if u is None: return b
        if len(b[0]) and b[0][0] < u[0][0]: m = b[0] < u[0][0] + DAY; n = u[0] >= u[0][0] + DAY; return tuple(np.concatenate([x[m], y[n]]) for x, y in zip(b, u))
    return u
def pair_at(c, t):
    u = _load_first(c + "USDT"); return c + "USDT" if u is not None and t >= u + DAY or _load_first(c + "BTC") is None else c + "BTC"
@functools.lru_cache(None)
def _load_first(p): x = _load(p); return None if x is None or not len(x[0]) else int(x[0][0])
def opening(c): x = [y for y in (_load_first(c + "USDT"), _load_first(c + "BTC")) if y is not None]; return min(x) if x else None
def _z(u):
    """The file, or None when the archive answers that it does not exist (404). Any other failure stops the run: a hole must not pass for a coin that did not trade."""
    try: return get(u)
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise
def save(f, how, *a, **k): t = f.with_name(f"part-{threading.get_ident()}-{f.name}"); how(t, *a, **k); t.rename(f)     # whole or not at all
def fetch_day(p, day):
    """One-minute opens of a Binance pair for one UTC day (ms of its midnight); kept on disk, an absent day as an empty file."""
    f = M1 / f"{p}-{day}.npy"
    if f.exists(): return
    s = pd.Timestamp(day, unit="ms").strftime("%Y-%m-%d"); assert day < LAST; b = _z(f"https://data.binance.vision/data/spot/daily/klines/{p}/1m/{p}-1m-{s}.zip"); a = np.zeros((0, 3))
    if b: z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 1, 4]); a = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float).values
    save(f, np.save, a)
@functools.lru_cache(4000)
def _day(p, day): f = M1 / f"{p}-{day}.npy"; return np.load(f) if f.exists() else None
def minute(c, t):
    """Open of the first minute starting at or after t, in dollars; None if the minutes are not on disk or none trades within 10 minutes."""
    p = pair_at(c, t); d = int(t // DAY * DAY); a = _day(p, d)
    if a is None or not len(a): return None
    i = np.searchsorted(a[:, 0], t)
    if i == len(a) or a[i, 0] - t > 600_000: return None
    x = a[i, 1]
    if p.endswith("BTC") and c != "BTC":
        b = _day("BTCUSDT", d); j = np.searchsorted(b[:, 0], a[i, 0]) if b is not None and len(b) else None
        if j is None or j == len(b): return None
        x *= b[j, 1]
    return x
def quarter(c, t):
    """The same from the 15-minute bars (first bar starting at or after t, within 2 hours)."""
    x = bars(c)
    if x is None: return None
    i = np.searchsorted(x[0], t); return x[1][i] if i < len(x[0]) and x[0][i] - t <= 2 * H and t < LAST else None
def at(c, t): m = minute(c, t); return m if m is not None else quarter(c, t)
def fetch_gate(c, month):
    f = M1 / f"GATE-{c}-{month}.npy"
    if f.exists(): return
    assert month <= "202112" and c not in NEVER; b = _z(f"https://download.gatedata.org/spot/candlesticks_1m/{month}/{c}_USDT-{month}.csv.gz"); a = np.zeros((0, 3))
    if b:
        d = pd.read_csv(io.BytesIO(gzip.decompress(b)), header=None)     # time, volume, close, high, low, open
        a = d[[0, 5, 2]].astype(float).values; a[:, 0] *= 1000; a = a[np.argsort(a[:, 0])]
    save(f, np.save, a)
