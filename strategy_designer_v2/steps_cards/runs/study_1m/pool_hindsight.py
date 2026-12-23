"""How much of the replay without hindsight is still hindsight? Its pool holds only books step 5 confirmed on ALL years, the years it is
then judged on included. Here the same simple rule is played on two pools:
  EVERY   every idea ever tried with a committed step 4 record (run.md), the failures included;
  KEPT    of these, the ones the judge may choose from (the register's confirmed books).
  VENV_PYTHON runs/study_1m/pool_hindsight.py

THE RULE, written before any result (2026-12-23):
- One number per idea and 4-month window: the mean over its coins of the record's net return (engine's costs). An idea tried in several
  runs counts once (its last run by name order). Ideas need 12 windows at least.
- At each window k from the 7th in date order (the end of 2019 on), an idea is taken if its past windows (at least 6) give t = mean / (swing / sqrt n) >= 2.
  It is held in window k, sized by 1 / its past swing. Ideas of one brief (the number before the dash) share one equal part.
- Figure: the portfolio's Sharpe over the windows (x sqrt 3), and the mean next-window result per idea taken, in its own past swings.
- Reading: KEPT minus EVERY is what knowing the future verdict adds. If EVERY is at least 80 % of KEPT, the replay stands as it is;
  if not, the replay's figures are to be cut by that share. The bar t >= 1 is shown beside, deciding nothing.
Not measured here: the ideas themselves were written in late 2026 by a model that knows these years; that hindsight stays in both pools.
Why this can't leak: window k is traded from windows before k only.
"""
import json, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
STEPS = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(STEPS / "../../trading-bot/backtest"), str(STEPS / "common"), str(STEPS / "orchestration/combine/helper"), str(STEPS / "orchestration/portfolio_rule_judge/helper")]

def starts():
    import yaml
    d = yaml.safe_load((STEPS / "../../trading-bot/config/folds.yaml").read_text())["folds"]
    return {k: [w["start"] for w in v] for k, v in d.items()}

def parse(f):
    t = Path(f).read_text(errors="replace"); coin, rows = None, []
    d = re.search(r"- Data: .*", t); folds = re.search(r"folds? ([A-D](?:, [A-D])*)", d[0] if d else ""); kind = "2016" if "research_2016" in t[:3000] else (folds[1] if folds else None)
    for line in t.splitlines():
        m = re.match(r"- (\w+USD): \d+ of", line)
        if m: coin = m[1]; continue
        m = re.match(r"\| w(\d+) \| (\d+) \| [^|]* \| (-?[\d.]+(?:e-?\d+)?) \|", line)
        if m and coin: rows.append((coin, int(m[1]), int(m[2]), float(m[3]) / 100))
    return f.parts[-4], f.parts[-2], kind, rows

def table():
    W16 = [w["test"]["start"] for w in json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text())]
    F = FOLDS
    with ProcessPoolExecutor(4) as ex: got = list(ex.map(parse, sorted(STEPS.glob("04_backtest/*/backtests/*/run.md")), chunksize=40))
    out, skipped = {}, 0
    for run, i, kind, rows in got:
        if kind is None or not rows: skipped += 1; continue
        dates = W16 if kind == "2016" else [s for n in kind.split(", ") for s in F[n]]
        s = pd.DataFrame(rows, columns=["coin", "w", "trades", "ret"])
        if s.w.max() > len(dates): skipped += 1; continue
        s["start"] = [dates[w - 1] for w in s.w]
        out[(run, i)] = s.groupby("start").ret.mean()
    print("records", len(got), "read", len(out), "skipped", skipped); return out

def play(M, bar):
    ks = list(M.columns); res, per, taken = {}, [], []
    fam = pd.Series([re.match(r"(\d+)", i)[1] if re.match(r"(\d+)", i) else i for i in M.index], index=M.index)
    for j in range(6, len(ks)):
        past = M.iloc[:, :j]; n = past.notna().sum(axis=1); sd = past.std(axis=1); t = past.mean(axis=1) / (sd / n ** .5)
        now = M.iloc[:, j]; ok = (n >= 6) & (sd > 1e-6) & (t >= bar) & now.notna()
        x = (now / sd)[ok]; taken.append(int(ok.sum())); per += list(x)
        res[ks[j]] = float(x.groupby(fam[ok]).mean().mean()) if ok.any() else 0.0
    r = pd.Series(res); se = (3 / len(r)) ** .5
    s = lambda y: round(float(y.mean() / y.std() * 3 ** .5), 2)
    return {"sharpe": s(r), "error": round(se, 2), "sharpe_2022+": s(r["2022":]), "per_idea_taken": round(float(np.mean(per)), 3), "taken_per_window": round(float(np.mean(taken)), 1), "windows": len(r)}

if __name__ == "__main__":
    FOLDS = starts(); print({k: (v[0], v[-1], len(v)) for k, v in FOLDS.items()})
    T = table(); last = {}
    for (run, i), s in sorted(T.items()): last[i] = (run, s)
    M = pd.DataFrame({i: s for i, (run, s) in last.items()}).T; M = M[sorted(M.columns)]; M = M.loc[:, M.columns >= "2018-01-01"]
    M = M[M.notna().sum(axis=1) >= 12]
    reg = {r["id"] for r in json.loads((STEPS / "orchestration/ideas_similarities_check/register/books.json").read_text())}
    import judge_rule as jr
    kept = M.index.isin({jr.ROWS[k]["id"] for k in jr.universe()}); inreg = M.index.isin(reg)
    print("ideas", len(M), "| in the register", int(inreg.sum()), "| the judge's pool", int(kept.sum()), "| windows", M.shape[1], M.columns[0], M.columns[-1])
    out = {}
    for bar in (2, 1):
        for name, m in (("EVERY", M), ("KEPT", M[kept]), ("REFUSED", M[~inreg])):
            out[f"{name} t>={bar}"] = play(m, bar); print(name, bar, out[f"{name} t>={bar}"])
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
