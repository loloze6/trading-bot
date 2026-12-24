"""Raw prices for the checks of the facts register (A21, F1, A12): Binance's public archive, no key.   CACHE=DIR VENV_PYTHON facts_fetch.py hourly|daily|every
hourly: 1h closes of the perpetuals of our 25 coins (2020-10 to 2026-08) and of the 40 most traded spot pairs of December 2021 that are not ours (2021-11 to 2026-08), to their last traded hour -> CACHE/fh/COIN.pkl
daily: 1d closes and dollars of the perpetuals, 2025-01 to 2026-08: 2025-10 to 12 of every pair (the list of 2026-01), then every month of the coins of the lists of 2025-01 and 2026-01 -> CACHE/fd/PAIR.pkl
every: 1d of EVERY perpetual, 2025-01 to 2026-08, dead ones in (the lists of each month) -> CACHE/fd/PAIR_2025-01.pkl
Why this can't leak: finished candles; nothing after 2026-08 is asked for; the 4 final coins are left out."""
import json, os, re, sys; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import pandas as pd, fetch_all_15m as A
from moving_fetch import OURS, rows
from moving_lists import FINAL, NOT, base
C = Path(os.environ["CACHE"]); H, F = C / "fh", C / "fd"; H.mkdir(exist_ok=True); F.mkdir(exist_ok=True)
def others():
    v = {f.stem: float((lambda x: x.dollars[x.index >= "2021-12-01"].sum())(pd.read_pickle(f))) for f in (C / "all15").glob("*USDT.pkl")}; v = pd.Series(v).drop([c for c in v if base(c) in FINAL | NOT | {"PAXG"} or c[:-4] in OURS + ["PEPE", "SHIB1000"]], errors="ignore"); return [c[:-4] for c in v.sort_values(ascending=False).index[:40]]
def many(p, bar, a, b, cols):
    ks = [k for k in A.ls(f"data/futures/um/monthly/klines/{p}/{bar}/", "Key") if k.endswith(".zip") and a <= k[-11:-4] <= b]
    if not ks: return None
    x = pd.concat([rows(k, [0, *cols, 8]) for k in ks]); x.index = pd.to_datetime(x[0], unit="ms"); x = x[~x.index.duplicated()].sort_index()
    gone = sorted({f"{t:%Y-%m-%d}" for t in pd.date_range(x.index[0], x.index[-1], freq=bar).difference(x.index)}) if bar == "1h" else [f"{t:%Y-%m-%d}" for t in pd.date_range(x.index[0], x.index[-1]).difference(x.index)]; add = []
    for d in gone:
        try: z = rows(f"data/futures/um/daily/klines/{p}/{bar}/{p}-{bar}-{d}.zip", [0, *cols, 8]); z.index = pd.to_datetime(z[0], unit="ms"); add.append(z)
        except RuntimeError: pass
    x = pd.concat([x] + add); x = x[~x.index.duplicated()].sort_index(); return x[:x.index[x[8] > 0][-1]][list(cols)] if (x[8] > 0).any() else None
def hour(a):
    c, start = a; f = H / f"{c}.pkl"
    if not f.exists(): n = {"SHIB": "1000SHIB", "XEC": "1000XEC", "LUNC": "1000LUNC"}.get(c, c); x = many(n + "USDT", "1h", start, "2026-08", [4]); pd.to_pickle(None if x is None else x[4], f)
def day(a):
    p, s = a; f = F / f"{p}_{s}.pkl"
    if not f.exists(): x = many(p, "1d", s, "2025-12" if s == "2025-10" else "2026-08", [4, 7]); pd.to_pickle(None if x is None else x.set_axis(["close", "dollars"], axis=1), f)
if __name__ == "__main__":
    if sys.argv[1] == "hourly":
        o = others(); print(o, flush=True); (C / "others40.json").write_text(json.dumps(o))
        with ThreadPoolExecutor(12) as ex: list(ex.map(hour, [(c, "2020-10") for c in OURS] + [(c, "2021-11") for c in o]))
    elif sys.argv[1] == "every":
        P = [k.split("/")[-2] for k in A.ls("data/futures/um/monthly/klines/", "Prefix")]; P = [p for p in P if re.fullmatch(r"[A-Z0-9]+USDT", p) and base(p) not in FINAL | NOT]
        with ThreadPoolExecutor(32) as ex: list(ex.map(day, [(p, "2025-01") for p in P]))
    else:
        P = [k.split("/")[-2] for k in A.ls("data/futures/um/monthly/klines/", "Prefix")]; P = [p for p in P if re.fullmatch(r"[A-Z0-9]+USDT", p) and base(p) not in FINAL | NOT]
        with ThreadPoolExecutor(16) as ex: list(ex.map(day, [(p, "2025-10") for p in P]))
        print("part 1", flush=True)
        def top(V): return list(V.sort_values(ascending=False).index[:110])
        a = {f.stem: pd.read_pickle(f) for f in (C / "perp1d").glob("*USDT.pkl")}; L25 = top(pd.Series({p: float(x.dollars["2024-10-03":"2024-12-31"].sum()) for p, x in a.items() if len(x) and p in P})); b = {p: pd.read_pickle(F / f"{p}_2025-10.pkl") for p in P}; L26 = top(pd.Series({p: float(x.dollars["2025-10-03":].sum()) for p, x in b.items() if x is not None}))
        with ThreadPoolExecutor(16) as ex: list(ex.map(day, [(p, "2025-01") for p in sorted(set(L25) | set(L26) | {"BTCUSDT"})]))
    print("done", flush=True)
    if sys.argv[1] == "daily":      # and any coin of fact_middle.py's 2026 list of 100 still without its 2026 prices (its list also asks for 90 days of listing)
        import fact_middle as M
        with ThreadPoolExecutor(8) as ex: list(ex.map(day, [(p, "2025-01") for p in M.ranked(M.Q4, pd.Timestamp("2026-01-01"), 100)]))
