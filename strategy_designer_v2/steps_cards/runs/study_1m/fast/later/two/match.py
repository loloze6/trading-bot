"""The bot's 24 coins, each quarter, with 3 coins of the time alike; and which coin-windows are missing (RUN.md).   VENV_PYTHON -W ignore later/two/match.py   -> later/two/tables/match.json, /root/two/todo.json
v8 and v28 are read from their branch (git show), never changed. Alike as in later/choice (history and one quarter's money within a factor of 2; beside: the 12 months' money too). Alike coins are neither of the bot's 24 nor of the 25 the strategies were tested on.
Why this can't leak: only days before each quarter's first are read; no price change, no gain."""
import json, subprocess, sys; from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "choice"), str(H.parent / "held")]; import match as MT
REF = "origin/ccr-6624e33e-aakrpv"; PF = {p: json.loads(subprocess.run(["git", "show", f"{REF}:trading-bot/portfolios/{p}_24coins/portfolio.json"], capture_output=True, text=True, check=True).stdout) for p in ("v8", "v28")}
BOT = ["1000SHIB" if c == "SHIBUSD" else c[:-3] for c in PF["v28"]["coins"]]; assert PF["v8"]["coins"] == PF["v28"]["coins"]; T = MT.table(); T["own"] = T.coin.isin(BOT); V = MT.h.tables()[1]; V.columns = [c[:-4] for c in V]
def match(year):
    out = {}
    for q, t in T.groupby("q"):
        a = pd.Timestamp(q); o, c = t[t.own], t[~t.own & ~t.coin.isin(MT.OURS)]; l = np.log(V.loc[a - pd.DateOffset(months=12):a - MT.D1].fillna(0).mean().clip(lower=1)); out[q] = {}
        for r in o.itertuples():
            d = [np.abs(np.log(c.money.to_numpy()) - np.log(r.money)), np.abs(np.log(np.clip(c.age.to_numpy(), 1, MT.OLD)) - np.log(min(r.age, MT.OLD)))] + ([np.abs(l.reindex(c.coin).to_numpy() - l[r.coin])] if year else []); ok = np.flatnonzero(np.all([z <= np.log(2) for z in d], axis=0)); ok = ok[np.argsort(sum(z[ok] ** 2 for z in d), kind="stable")][:3]; out[q][r.coin] = list(c.coin.iloc[ok])
    return out
if __name__ == "__main__":
    M, M12 = match(False), match(True); tab = {q: {r.coin: [round(r.money / 1e6), int(r.place), int(r.age)] for r in t.itertuples() if r.own or r.coin in {x for m in (M, M12) for v in m[q].values() for x in v}} for q, t in T.groupby("q")}; (H / "tables").mkdir(exist_ok=True); (H / "tables/match.json").write_text(json.dumps({"bot": BOT, "match": M, "match 12 months": M12, "table": tab}, indent=0) + "\n")
    W = json.loads(Path("/root/replica/strategy_designer_v2/steps_cards/04_backtest/windows/research_2016.json").read_text()); C = Path("/root/choice"); ka = json.loads((H.parent / "choice/tables/match.json").read_text()); kl = json.loads((H.parent / "choice/tables/match_long.json").read_text()); import hashlib; name = lambda k: hashlib.md5(k.encode()).hexdigest()[:12] + ".csv.gz"
    qs = {w: [q for q in M if q <= W[w - 1]["test"]["end"] and str((pd.Timestamp(q) + pd.DateOffset(months=3)).date()) > W[w - 1]["test"]["start"]] for w in range(19, 33)}; al = lambda m, q: {x for v in m[q].values() for x in v}
    need = {w: {"alike": {x for q in qs[w] for x in al(M, q)}, "ours": {c for q in qs[w] for c in M[q]}, "alike 12": {x for q in qs[w] for x in al(M12, q)}} for w in qs}; S = {}
    for p, d in PF.items():
        for s in d["strategies"]: S.setdefault(s["research"]["key"], {"bar": s["bar"], "plan": s["research"]["plan"], "weight": {}})["weight"][p] = s["weight"]
    J = {per: {j["k"]: j["coins"] for j in json.loads(Path(f, "jobs.json").read_text())} for per, f in (("22", "/root/moving"), ("25", "/root/more"))}; todo, cnt = [], {}
    for k, s in S.items():
        a = {g: {} for g in ("alike", "ours", "alike 12")}
        for w, n in need.items():
            per = "22" if w < 28 else "25"; have = {c for c, v in J[per].get(k, {}).items() if w in v}
            if s["bar"] == "1d" and any(w in v for v in J[per].get(k, {}).values()):
                for kind, m in (("match", lambda q: al(ka["match"], q)), ("rest", lambda q: set(ka["rule 60"][q])), ("long", lambda q: al(kl["12"], q) | al(kl["24"], q))):
                    if (C / (per + ("L" if kind == "long" else "")) / f"days_{kind}" / name(k)).exists(): have |= {c for q in qs[w] for c in m(q)}
            seen = set(have)
            for g in ("alike", "ours", "alike 12"):
                for c in sorted(n[g] - seen): a[g].setdefault(c, []).append(w); seen.add(c)
        todo.append({"k": k, **s, "want": a}); [cnt.__setitem__((s["bar"], g), cnt.get((s["bar"], g), 0) + sum(map(len, v.values()))) for g, v in a.items()]
    Path("/root/two").mkdir(exist_ok=True); Path("/root/two/todo.json").write_text(json.dumps(todo)); print("missing coin-windows", cnt); print("needed a strategy", {g: sum(len(n[g]) for n in need.values()) for g in ("alike", "ours", "alike 12")}); print("no match, coin-quarters", {n: sum(not v for q in m for v in m[q].values()) for n, m in (("first", M), ("12", M12))}, "of", sum(map(len, M.values())))
    for per, lo, hi in (("22", 19, 27), ("25", 28, 32)): nm = set().union(*[x for w in range(lo, hi + 1) for x in need[w].values()]); hv = {f.name[7:-10] for d in (per, per + "L") for f in (C / d / "prices").glob("kraken_*USD_1h.csv")}; print(per, len(nm), "names, without a price file:", sorted(nm - hv))
