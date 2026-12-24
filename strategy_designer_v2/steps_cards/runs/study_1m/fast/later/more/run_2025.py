"""Part 2 of RUN.md: moving/bot_moving.py's own code on 2025-01 to 2026-08.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/more/run_2025.py lists | data | anew | jobs | run [1d | 4h 1h]   -> /root/more/days/
What differs, and nothing else: its dates (2024-12 becomes 2026-08; first day 2025-01-01; the replay's windows 28 to 32), its folder (/root/more), its lists (here), the note on prices (tables/prices_2025.json), and the clock of Binance's spot files, in microseconds since 2025; anew(). `run` is resumable; never two at once.
The engine's price folder is a new one: the one of 2022 to 2024 is kept beside it as local_data_to_2024.
Why this can't leak: as bot_moving.py; a quarter's list uses the money traded in the quarter before; no price after 2026-08-31 (asserted there)."""
import json, sys, types
from pathlib import Path
import pandas as pd
H = Path(__file__).resolve().parent; FA = H.parents[1]; LISTS = H / "tables/lists_2025.json"; src = (FA / "moving/bot_moving.py").read_text()
for a, b, n in (("2024-12", "2026-08", None), ('Path("/root/moving")', 'Path("/root/more")', 1), ('A0 = "2022-01-01"', 'A0 = "2025-01-01"', 1), ("W19, W27 = 18, 26", "W19, W27 = 27, 31", 1), ('(HERE / "tables/prices.json").write_text', f'Path("{H}/tables/prices_2025.json").write_text', 1), ('pd.to_datetime(d[0].astype("int64"), unit="ms")', 'pd.to_datetime(d[0].where(d[0] < 1e14, d[0] // 1000).astype("int64"), unit="ms")', 1)): assert src.count(a) == n or (n is None and src.count(a) > 4), (a, src.count(a)); src = src.replace(a, b)
m = types.ModuleType("moving_2025"); m.__file__ = str(FA / "moving/bot_moving.py"); sys.modules["moving_2025"] = m; exec(compile(src.split('if __name__ == "__main__"')[0], m.__file__, "exec"), m.__dict__)
m.lists = lambda: {k: {q: [p[:-4] for p in v] for q, v in d.items()} for k, d in json.loads(LISTS.read_text()).items()}
def lists():
    sys.path[:0] = [str(H.parent / "held")]; import held as h; C, V, *_ = h.tables(); born = C.apply(pd.Series.first_valid_index); D1 = pd.Timedelta("1D"); L = {"top12": {}, "a": {}, "b": {}}
    for q in pd.date_range("2025-01-01", "2026-07-01", freq="QS"): s = V[q - pd.DateOffset(months=3):q - D1].sum(); s = s[[p for p in s.index if pd.notna(born[p]) and born[p] <= q - 90 * D1 and pd.notna(C.at[q - D1, p])]].nlargest(60); [L[k].__setitem__(str(q.date()), list(s.index[:n])) for k, n in (("top12", 12), ("a", 25), ("b", 60))]
    LISTS.write_text(json.dumps(L, indent=0) + "\n"); print({q: sum(p[:-4] in m.OURS for p in v) for q, v in L["b"].items()}, "ours of each 60;", len({p for v in L["b"].values() for p in v}), "names")
def anew():
    """A ticker without a trade for more than 7 days, then back, is another coin (LIT, PUMP) or as good as one (AERGO): its file starts again there. The engine then leaves out its first 90 days by itself."""
    for f in sorted(m.B.DATA.glob("kraken_*_1h.csv")):
        x = pd.read_csv(f, dtype={"timestamp": str}); t = pd.to_datetime(x.timestamp[x.number_of_trades > 0]); g = t[t.diff() > pd.Timedelta("7D")]
        if not len(g): continue
        a = g.iloc[-1]; print(f.name, "starts again", a)
        for b in ("1h", "4h", "1d"): q = Path(str(f).replace("_1h", f"_{b}")); y = pd.read_csv(q, dtype={"timestamp": str}); y[pd.to_datetime(y.timestamp) >= a.normalize() + pd.Timedelta("1D")].to_csv(q, index=False)
if __name__ == "__main__":
    a = sys.argv; {"lists": lists, "data": m.data, "anew": anew, "jobs": m.jobs, "run": lambda: m.run(a[2:] or ["1d"])}[a[1]]()
