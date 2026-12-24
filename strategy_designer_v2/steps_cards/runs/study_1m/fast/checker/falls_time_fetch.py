"""Lists and hourly prices for falls_moments.py: the 40 most traded perpetuals of each quarter 2022-Q1 to 2026-Q3 (90 days before, listed 90 days, traded the day before, dead ones in), Binance's archive.
  CACHE=DIR VENV_PYTHON falls_time_fetch.py   -> CACHE/lists_q.json, CACHE/fh2/PAIR.pkl      (needs moving_lists.py, facts_fetch.py every)
Why this can't leak: a list uses the 90 days before its quarter; finished hours to 2026-08-31; the 4 final coins are left out."""
import json; from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import facts_fetch as F, fact_season as S
D = F.C / "fh2"; D.mkdir(exist_ok=True)
def lists(n=40):
    out = {}
    for q in pd.date_range("2022-01-01", "2026-07-01", freq="QS"): y = q - S.D1; v = S.CV.loc[y] - S.CV.loc[y - 90 * S.D1]; ok = S.PC.loc[y].notna() & (S.FIRST.reindex(v.index) <= q - 90 * S.D1); out[str(q.date())] = list(v[ok].sort_values(ascending=False).index[:n])
    return out
def one(p):
    f = D / f"{p}.pkl"
    if not f.exists(): x = F.many(p, "1h", "2021-09", "2026-08", [4]); pd.to_pickle(None if x is None else x[4], f)
if __name__ == "__main__":
    L = lists(); (F.C / "lists_q.json").write_text(json.dumps(L)); P = sorted({p for v in L.values() for p in v[:25]} | {c + "USDT" for c in F.OURS}); print(len(P), "pairs", flush=True)
    with ThreadPoolExecutor(20) as ex: list(ex.map(one, P))
    print("done")
