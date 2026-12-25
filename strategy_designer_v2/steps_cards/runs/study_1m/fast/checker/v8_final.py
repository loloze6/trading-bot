"""v8's own final test (2-3 December 2026, XLM SOL DASH UNI LINK FET SHIB, Kraken spot), read again on whole records with my own code. v8 trades on this answer.
  PRICE_SERIES=spot STUDY_CACHE=DIR CACHE=DIR VENV_PYTHON -W ignore v8_final.py old | run | whole [AUTHOR_TABLES]   -> CACHE/v8final/, v8_final.json
old: December's five figures from December's records. run: every window asked by my own rule (whole_own.asked: first 90 days, the plan's warm-up, a hole in the prices) that December's records lack. whole: the five checks with them; then, last, my bars against the author's.
THE BOOK: a coin's day = the sum over the strategies of weight x the strategy's return on it; the portfolio's day = the mean over the coins with a row. HOLDING: each coin's close to close on the same coin-days. TRADES: exits, those on a window's last bar left out, over the coin-days.
THE PASS LINE, December's (06_profitability/helper/rule.yaml, last changed 30 November, before the test's record of 2 December): Sharpe above 0; above holding's; above 0 with any window left out; Calmar above 0.75; 0.01 trade a day.
Written before any figure of the new windows: CLAIM HOLDS if December's five come back to 1e-6 and the whole's five are within 0.01 of 1.496, 1.101, 1.396, 1.362, 1.51 and pass. SAID WEAKER if it passes only thanks to one coin, or no longer at own costs. Beside: the same from 2022, from 2025, by year, without each coin, and how often a book like this one has 20 months at 0 by luck.
Files opened: the test's record and report, the 15 strategies' records of this test (last bar checked), kraken_<7 coins>_1h/4h/1d.csv (windows end 2026-08-31), the author's later/final_v8. Not opened: any day after 2026-08-31, ICP, CVX, QNT, MANA.
Why this can't leak: finished plans and December's own weights; nothing is chosen."""
import json, sys; from pathlib import Path
import numpy as np, pandas as pd
import whole_own as O; from concurrent.futures import ThreadPoolExecutor
G = "final_XLM-SOL-DASH-UNI-LINK-FET-SHIB"; SC, W, nm = O.SC, O.W, O.nm; J = json.loads((SC / f"orchestration/combine/final_tests/{G}.json").read_text()); WT = J["books"]; CO = J["coins"]; assert not set(CO) & {"ICP", "CVX", "QNT", "MANA"}; O.COINS = CO; D = O.C / "v8final"; D.mkdir(exist_ok=True); H = O.H; END = pd.Timestamp("2026-08-31"); LINE = {"Sharpe": 0., "less holding": 0., "one window out": 0., "Calmar": .75, "trades a day": .01}
REC = lambda k: SC / "04_backtest" / O.ROWS[k]["run"] / G / "backtests" / O.ROWS[k]["id"]
sh = lambda v: float(v.mean() / v.std() * 365 ** .5)
def old_bars(k): b = pd.read_csv(REC(k) / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "position", "value"]); assert pd.to_datetime(b.timestamp.str[:10]).max() <= END; return b
def old_trades(k): return pd.read_csv(REC(k) / "chart_trades.csv.gz", usecols=["coin", "window", "exit_time"])
def holes():
    f = D / "holes.pkl"
    if f.exists(): return pd.read_pickle(f)
    jo = O.engine(); r = []
    for k in WT:
        bar = O.ROWS[k]["bar"]; warm = jo.cr.coins.plan_warmup(sys.executable, O.plan(jo, k), bar); b = old_bars(k)[["coin", "window"]].drop_duplicates(); there = {(c.removesuffix("USD"), int(w[1:])) for c, w in zip(b.coin, b.window)}; r += [(k, bar, c, w, (c, w) in there, O.asked(c, w, bar, warm)) for c in CO for w in range(1, 33)]
    x = pd.DataFrame(r, columns=["k", "bar", "coin", "w", "there", "why"]); x.to_pickle(f); return x
def run():
    jo = O.engine(); x = holes(); print("asked", int(x.why.isna().sum()), "absent", int((x.why.isna() & ~x.there).sum()), "there, not asked", int((x.why.notna() & x.there).sum())); x = x[x.why.isna() & ~x.there]; print(x.groupby(["bar", x.w > 18]).size().to_dict(), "of 2026:", int((x.w > 30).sum()), flush=True); rb = jo.cr.rb; import shutil, subprocess
    with ThreadPoolExecutor(4) as pool:
        for k, z in sorted(x.groupby("k"), key=lambda t: O.ROWS[t[0]]["bar"] == "1d"):
            f = D / f"{nm(k)}.pkl"
            if f.exists(): continue
            cfg, bar = O.plan(jo, k), O.ROWS[k]["bar"]; assert cfg.read_bytes() == (REC(k) / "config.json").read_bytes(); dest = O.C / "raw" / f"v8f_{nm(k)}"; shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True); (dest / "config.json").write_bytes(cfg.read_bytes())
            def one(cw): c, w = cw; s = f"{c}USD"; ok, bad = rb.run_part(sys.executable, cfg, rb.protocol(sys.executable, s, bar, None, [W[w - 1]], [f"{q}USD" for q in CO]), [w], dest / s, dest / s / f"windows{w}"); return len(ok), [(c, w, str(b)[-250:]) for b in bad]
            R = list(pool.map(one, zip(z.coin, z.w))); subprocess.run([sys.executable, str(SC / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True); b = pd.read_csv(dest / "chart_bars.csv.gz"); t = pd.read_csv(dest / "chart_trades.csv.gz") if (dest / "chart_trades.csv.gz").exists() else None; bad = sum((r[1] for r in R), []); pd.to_pickle((b, t, bad), f); shutil.rmtree(dest); print(bar, nm(k), sum(r[0] for r in R), "of", len(z), bad, flush=True)
    print("END", flush=True)
def book(whole, drop=(), only=None):
    """coin-days: ret (weighted), held long, traded, engine's costs in; and the trades"""
    P, n = [], 0
    for k, w in WT.items():
        b, t = old_bars(k), old_trades(k); f = D / f"{nm(k)}.pkl"
        if whole and f.exists(): nb, nt, _ = pd.read_pickle(f); assert not set(zip(b.coin, b.window)) & set(zip(nb.coin, nb.window)); b = pd.concat([b, nb[b.columns]]); t = pd.concat([t, nt[t.columns]]) if nt is not None else t
        last = b.sort_values("timestamp").groupby(["coin", "window"]).timestamp.last(); e = pd.to_datetime(last.reindex(pd.MultiIndex.from_frame(t[["coin", "window"]])).to_numpy(), utc=True, format="ISO8601"); n += int((pd.to_datetime(t.exit_time, utc=True, format="ISO8601").to_numpy() != e.to_numpy()).sum())
        b = b.sort_values(["coin", "window", "timestamp"]); b["position"] = b.position.fillna(0.); g = b.groupby(["coin", "window"]); b["turn"] = (b.position - (g.position.shift(1) * (1 + g.close.pct_change()) / (1 + g.value.pct_change())).fillna(0)).abs(); b["day"] = pd.to_datetime(b.timestamp.str[:10]); d = b.groupby(["coin", "window", "day"], as_index=False).agg(position=("position", "last"), value=("value", "last"), turn=("turn", "sum")); g = d.groupby(["coin", "window"]); d["ret"], d["pp"] = g.value.pct_change(), g.position.shift(1); d = d.dropna(subset=["ret"]).drop_duplicates(["day", "coin"]); P.append(d.assign(ret=d.ret * w, pp=d.pp.fillna(0) * w, turn=d.turn * w, k=nm(k), bar=O.ROWS[k]["bar"]))
    x = pd.concat(P); x["coin"] = x.coin.str.removesuffix("USD"); return x, n
_h = {}
def close(c):
    if c not in _h: d = pd.read_csv(O.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"]); d["day"] = pd.to_datetime(d.timestamp.str[:10]); d = d[d.day <= END].drop_duplicates("day").set_index("day").close.sort_index(); _h[c] = d.asfreq("D").pct_change(fill_method=None).dropna()
    return _h[c]
def wins(ix): return pd.Series({q: i + 1 for i, y in enumerate(W) for q in pd.date_range(y["test"]["start"], y["test"]["end"])}).reindex(ix)
def checks(cd, n=None):
    day = cd.groupby(level="day").mean(); hc = pd.concat({c: close(c) for c in cd.index.get_level_values("coin").unique()}, names=["coin", "day"]).swaplevel().reindex(cd.index); hold = hc.groupby(level="day").mean().dropna(); i = day.index.intersection(hold.index); day, hold = day[i], hold[i]; w = wins(i); e = (1 + day).cumprod(); y = e.iloc[-1] ** (365 / len(day)) - 1; f = float((1 - e / e.cummax().clip(lower=1)).max())
    r = {"Sharpe": sh(day), "less holding": sh(day) - sh(hold), "one window out": min(sh(day[w != q]) for q in w.dropna().unique()), "Calmar": y / f}
    if n is not None: r["trades a day"] = n / int(cd.index.get_level_values("day").isin(i).sum())
    return r, day, {"% a year": round(100 * float(y), 1), "worst fall %": round(100 * f, 1), "days": len(day), "coin-days": len(cd)}
def show(whole):
    x, n = book(whole); cd = x.groupby(["day", "coin"]).ret.sum(); r, day, i = checks(cd, n); return x, n, cd, r, day, i
def old():
    x, n, cd, r, day, i = show(False); p = [q["value"] for q in J["report"]["final_coins"]["checks"]]; print("mine", r, i, n); print("published", p, "largest gap", max(abs(a - b) for a, b in zip(r.values(), p))); print("line in the record", [q["threshold"] for q in J["report"]["final_coins"]["checks"]], list(LINE.values()))
if __name__ == "__main__" and sys.argv[1] in ("old", "run"): {"old": old, "run": run}[sys.argv[1]]()
def whole():
    x0, n0, c0, r0, d0, i0 = show(False); x, n, cd, r, day, i = show(True); Z = {"asked, absent": [int(holes().why.isna().sum()), int((holes().why.isna() & ~holes().there).sum())], "run; stopped": [int(sum(pd.read_pickle(f)[0].groupby(["coin", "window"]).ngroups for f in D.glob("????????????.pkl"))), [b for f in D.glob("????????????.pkl") for b in pd.read_pickle(f)[2]]]}
    F = lambda q: {a: round(float(b), 3) for a, b in q.items()}; Z["five checks, December"] = F(r0) | i0; Z["five checks, whole"] = F(r) | i; Z["passes"] = {a: bool(b > LINE[a] if a != "trades a day" else b >= LINE[a]) for a, b in r.items()}; Y = lambda d: {str(y): [round(sh(v), 2), round(36500 * float(v.mean()), 1)] for y, v in d.groupby(d.index.year)}; Z["by year, December: Sharpe, % a year"], Z["by year, whole"] = Y(d0), Y(day)
    per = {"from 2022": "2022", "from 2025": "2025"}; Z["later years, whole"] = {p: F(checks(cd[cd.index.get_level_values("day") >= a])[0]) for p, a in per.items()}; Z["without one coin: Sharpe, less holding, one window out, Calmar"] = {c: [round(float(v), 2) for v in checks(cd[cd.index.get_level_values("coin") != c])[0].values()] for c in CO}
    two = pd.read_csv(O.C / "two_costs.csv").set_index(["coin", "year"])["mean"]; eng = {c: (O.T.COST["fee_bps"] + O.T.COST["slippage_bps"].get(c + "USD", O.T.COST["slippage_bps"]["default"])) for c in CO}; cost = lambda c, y: two.get((c, y), two.get((c, min((q for a, q in two.index if a == c), default=0)), np.nan)); own = np.array([cost(c, y) for c, y in zip(x.coin, x.day.dt.year)]); own = np.where(np.isnan(own), x.coin.map(eng), own); Z["cost bps a side, engine; own by year"] = {c: [round(eng[c], 1)] + [round(float(cost(c, y)), 1) for y in range(2022, 2027)] for c in CO}
    net = (x.ret + x.turn * (x.coin.map(eng) - own) * 1e-4 - x.pp.clip(lower=0) * 2.37e-4); ce = x.assign(net=net).groupby(["day", "coin"]).net.sum(); q, dn, _ = checks(ce); Z["five checks at own costs and funding"] = F(q); Z["by year at own costs"] = Y(dn)
    g = np.random.default_rng(0)
    def redraw(v, size, n=4000, L=60): v = v.to_numpy(); k = -(-size // L); return np.array([v[(g.integers(0, len(v) - L + 1, k)[:, None] + np.arange(L)).ravel()[:size]] for _ in range(n)])
    u = redraw(day, len(day)); s = u.mean(1) / u.std(1, ddof=1) * 365 ** .5; Z["Sharpe's error; redraws with a Sharpe under 0, of 100"] = [round(float(s.std()), 2), round(100 * float((s < 0).mean()), 1)]; late = day["2025":]; u = redraw(day[:"2024"], len(late)); Z["days since January 2025; their Sharpe, % a year; the days to 2024: Sharpe; a stretch as poor drawn from them, of 100; one at or under 0"] = [len(late), round(sh(late), 2), round(36500 * float(late.mean()), 1), round(sh(day[:"2024"]), 2), round(100 * float((u.mean(1) <= late.mean()).mean()), 1), round(100 * float((u.mean(1) <= 0).mean()), 1)]
    m = np.array([day[i * 30:(i + 1) * 30].mean() for i in range(len(day) // 30)]); a = np.array([late[i * 30:(i + 1) * 30].mean() for i in range(len(late) // 30)]); Z["since January 2025, error of the mean, % a year"] = round(36500 * float(a.std(ddof=1) / len(a) ** .5), 1); Z["by bar, Sharpe 2025, 2026, December and whole"] = {b: [[round(sh(q[(q.bar == b) & (q.day.dt.year == y)].groupby("day").ret.sum()), 2) for q in (x0, x)] for y in (2025, 2026)] for b in ("1d", "4h", "1h")}
    if len(sys.argv) > 2:
        P = Path(sys.argv[2]); A = pd.read_csv(P / "new_chart_bars.csv.gz"); B = pd.concat([pd.read_pickle(D / f"{nm(k)}.pkl")[0].assign(strategy=k) for k in WT if (D / f"{nm(k)}.pkl").exists()]); j = A.merge(B, on=["strategy", "coin", "window", "timestamp"], suffixes=("", "_m"), how="outer", indicator=True); Z["author's bars, mine, shared; largest gap position, value, close"] = [len(A), len(B), int((j._merge == "both").sum()), *[float((j[c].fillna(0) - j[c + "_m"].fillna(0))[j._merge == "both"].abs().max()) for c in ("position", "value", "close")]]; Z["author's windows not mine; mine not theirs"] = [sorted(set(zip(A.strategy.map(nm), A.coin, A.window)) - set(zip(B.strategy.map(nm), B.coin, B.window))), sorted(set(zip(B.strategy.map(nm), B.coin, B.window)) - set(zip(A.strategy.map(nm), A.coin, A.window)))]
    (H / "v8_final.json").write_text(json.dumps(Z, indent=1) + "\n")
    for a, b in Z.items(): print(a, json.dumps(b))
if __name__ == "__main__" and sys.argv[1] == "whole": whole()
def blind():
    """How much could v8 have lost since January 2025 and still pass December's line? A steady loss is taken from each day since then until one check fails. And how often one of the five 20-month stretches before is as poor."""
    x, n, cd, r, day, i = show(True); late = cd.index.get_level_values("day") >= "2025-01-01"; out = {}
    for y in range(0, 101, 1):
        q = cd.copy(); q[late] -= y / 36500; z, d, _ = checks(q, n); bad = [a for a in z if not (z[a] > LINE[a])]; l = d["2025":]
        if bad: break
        out = {"still passes at, % a year since 2025": round(36500 * float(l.mean()), 1), "made over those 20 months, %": round(100 * float((1 + l).prod() - 1), 1), "checks": {a: round(float(b), 2) for a, b in z.items()}}
    out["first check to fail"] = bad; v = day[:"2024"].to_numpy(); out["20-month stretches before 2025, one after the other, % a year"] = [round(36500 * float(v[len(v) - (k + 1) * 603:len(v) - k * 603].mean()), 1) for k in range(len(v) // 603)][::-1]; w = day.rolling(603).mean() * 36500; out["every 603-day stretch ending before 2025: lowest, % a year"] = round(float(w[:"2024"].min()), 1)
    Z = json.loads((H / "v8_final.json").read_text()); Z["what the test cannot see"] = out; (H / "v8_final.json").write_text(json.dumps(Z, indent=1) + "\n"); print(json.dumps(out))
if __name__ == "__main__" and sys.argv[1] == "blind": blind()
