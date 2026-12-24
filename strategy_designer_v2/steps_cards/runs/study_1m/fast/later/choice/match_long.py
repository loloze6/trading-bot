"""The match of LONG.md: as match.py, and the money traded over the 12 (24) months before must be close too.   VENV_PYTHON -W ignore later/choice/match_long.py   -> later/choice/tables/match_long.json
Why this can't leak: at a quarter's first day only days before it are read; no gain and no price change is read."""
import json; from pathlib import Path
import numpy as np, pandas as pd
import match as MT
H = Path(__file__).resolve().parent; T = MT.table(); V = MT.h.tables()[1]; V.columns = [c[:-4] for c in V]; D1 = pd.Timedelta("1D"); out = {"12": {}, "24": {}}; U = {}
for q, t in T.groupby("q"):
    a = pd.Timestamp(q); o, c = t[t.own], t[~t.own]
    for m in ("12", "24"):
        l = np.log(V.loc[a - pd.DateOffset(months=int(m)):a - D1].fillna(0).mean().clip(lower=1)); out[m][q] = {}
        for r in o.itertuples():
            d = [np.abs(np.log(c.money.to_numpy()) - np.log(r.money)), np.abs(np.log(np.clip(c.age.to_numpy(), 1, MT.OLD)) - np.log(min(r.age, MT.OLD))), np.abs(l.reindex(c.coin).to_numpy() - l[r.coin])]; ok = np.flatnonzero(np.all([z <= np.log(2) for z in d], axis=0)); ok = ok[np.argsort(sum(z[ok] ** 2 for z in d), kind="stable")][:3]; out[m][q][r.coin] = list(c.coin.iloc[ok])
    al = {x for m in out for v in out[m][q].values() for x in v}; U[q] = {r.coin: [round(r.money / 1e6), int(r.place), int(r.age)] for r in t.itertuples() if r.own or r.coin in al}
(H / "tables/match_long.json").write_text(json.dumps(out | {"table": U}, indent=0) + "\n"); old = json.loads((H / "tables/match.json").read_text()); done = {q: {c for v in old["match"][q].values() for c in v} | set(old["rule 60"][q]) for q in old["match"]}
for m in out:
    for p, f in (("2022-24", lambda q: q < "2025"), ("2025-26", lambda q: q >= "2025")): z = [(q, c, v) for q in out[m] if f(q) for c, v in out[m][q].items()]; pairs = [(q, x) for q, c, v in z for x in v]; print(m, "months", p, "| coin-quarters of ours", len(z), "without", sum(not v for *_, v in z), "| nearest", len(pairs), "of them in the runs made", sum(x in done[q] for q, x in pairs), "| missing coin-quarters", len({(q, x) for q, x in pairs if x not in done[q]}))
