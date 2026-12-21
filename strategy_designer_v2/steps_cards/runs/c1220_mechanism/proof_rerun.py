"""Rerun proof of the mechanism's changes (record: runs/C1220_MECHANISM_RUN.md): each case runs step 4's exact call
(run_protocol.py) in a tree before the change (its trading-bot/ code from git, the same data files) and in this tree;
every output file is compared byte for byte (the night before's proof_same_files.compare: allowed apart only the run's
ids and times and the commit mark). For each run: trades, net return, Sharpe, and the bars held for no value
(metrics.json "nan_forecast").

  VENV_PYTHON -I .../proof_rerun.py TREE_BEFORE OUT SET [SET ...]
SET: "v8" (the 15 distinct v8 strategies, BTCUSD, their own bar), "sample" (10 plans drawn from step 3's configs that
read no feed, seed "c1220 topic 77"), "short" (the configs whose history was short: the lending run's 2 plans, read
from its branch, and night6's 031-02.g1.b1 and 031-02.b1.b2.b2, BTCUSD 1d), "feeds" (strategies reading a feed:
funding 1d and 1h, the other coins, the lending rate, the yields), "coarser" (D6's new case: the perpetual's daily
buying share read on hourly bars, the 2023 window only: the perpetual's days start 2022-03). Windows: 2021-01 to 04 and
2023-01 to 04.
Writes OUT/proof_<sets>.json.

Why this cannot leak: it reruns finished configs on dates already used; no decision reads its output.
"""
import glob
import json
import random
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(HERE.parent / "night_20261218" / "data_mechanism"))
import proof_merge as pm   # noqa: E402

p = pm.p
PL = REPO / "strategy_designer_v2/steps_cards/03_test_plan"
DM = HERE.parent / "night_20261218" / "data_mechanism"


def bar_of(path):
    for tf in ("1d", "4h", "1h"):
        if Path(path).name.endswith(f"_{tf}.json") or Path(path).name.endswith(f"_{tf}_config.json"):
            return tf
    raise ValueError(path)


def cases(name, out):
    if name == "v8":
        return [(f"v8 {Path(f).stem}", Path(f), "BTCUSD", bar_of(f), None)
                for f in sorted(glob.glob(str(REPO / "trading-bot/portfolios/v8_24coins/strategies/*.json")))]
    if name == "sample":
        ok = []
        for f in sorted(glob.glob(str(PL / "**/*_config.json"), recursive=True)):
            try:
                c = json.loads(Path(f).read_text())
            except Exception:
                continue
            if not c.get("aux_feeds"):
                try:
                    bar_of(f)
                except ValueError:
                    continue
                ok.append(f)
        pick = random.Random("c1220 topic 77").sample(ok, 10)
        return [(f"sample {Path(f).parent.parent.name} {Path(f).stem}", Path(f), "BTCUSD", bar_of(f), None) for f in pick]
    if name == "short":
        got = []
        for plan in ("133-01_expensive-leverage-fall-continues_1d_config.json",
                     "133-02_cheap-leverage-fall-rebounds_1d_config.json"):
            text = subprocess.run(["git", "show", f"origin/n1218_lending_rate_run:strategy_designer_v2/steps_cards/"
                                   f"03_test_plan/n1218_lending_rate_run/plans/{plan}"], cwd=REPO, capture_output=True,
                                  text=True, check=True).stdout
            dst = out / "configs" / plan
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(text)
            got.append((f"lending {plan[:6]}", dst, "BTCUSD", "1d", None))
        got += [("night6 031-02.g1.b1", PL / "night6_indecision_run/plans/031-02.g1.b1_deep-down-day-bounce-more-coins_1d_config.json", "BTCUSD", "1d", None),
                ("night6 031-02.b1.b2.b2", PL / "night6_yearlow_run/plans/031-02.b1.b2.b2_sharp-rebound-near-low-fails_1d_config.json", "BTCUSD", "1d", None)]
        return got
    if name == "feeds":
        fund = HERE.parent / "night_20261217" / "data_map" / "reads_funding_1d.json"
        return [("funding 1d", fund, "BTCUSD", "1d", None), ("funding 1h", fund, "BTCUSD", "1h", None),
                ("other coins 1d", REPO / "trading-bot/tests/fixtures/other_coins/reads_the_other_coins_1d.json",
                 "BTCUSD", "1d", pm.LIST),
                ("lending 1d", DM / "reads_lending_1d.json", "BTCUSD", "1d", None),
                ("yields 1d", DM / "reads_yields_1d.json", "BTCUSD", "1d", None)]
    if name == "coarser":   # D6's new case: a daily count read on hourly bars (the code before refuses it)
        return [("perp day 1h", HERE / "reads_perp_day_1h.json", "BTCUSD", "1h", None)]
    raise SystemExit(f"unknown set {name}")


def figures(folder):
    res = {}
    for m in sorted(folder.rglob("metrics.json")):
        d = json.loads(m.read_text())
        c = d.get("core", {})
        nf = d.get("nan_forecast") or {}
        res[str(m.parent.relative_to(folder))] = {
            "trades": c.get("trade_count"), "net_return_pct": c.get("net_return_pct"), "sharpe": c.get("sharpe"),
            "no_value_bars": nf.get("bars", 0)}
    return res


def main():
    before, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    sets = sys.argv[3:]
    result = []
    n = 0
    for s in sets:
        for name, cfg, sym, bar, lst in cases(s, out):
            n += 1
            tag = f"{n:02d}"                       # one folder per case (names can share a long prefix)
            wins = p.WINDOWS[1:] if s == "coarser" else p.WINDOWS
            ra = pm.run(before, cfg, sym, bar, out / "before" / tag, wins, lst)
            rb = pm.run(REPO, cfg, sym, bar, out / "after" / tag, wins, lst)
            rep = p.compare(out / "before" / tag / "out", out / "after" / tag / "out")
            row = {"set": s, "case": name, "config": str(cfg), "symbol": sym, "bar": bar, "exit_before": ra,
                   "exit_after": rb, "same": rep["same"], "differ": rep["differ"], "differ_allowed": rep["differ_allowed"],
                   "only_before": rep["only_before"], "only_after": rep["only_after"],
                   "before": figures(out / "before" / tag / "out"), "after": figures(out / "after" / tag / "out")}
            result.append(row)
            print(s, name, ra, rb, rep["same"], "same,", len(rep["differ"]), "differ", rep["differ"][:3],
                  rep["only_before"][:2], rep["only_after"][:2], flush=True)
            (out / f"proof_{'_'.join(sets)}.json").write_text(json.dumps(result, indent=1, default=str))
    (HERE / f"proof_{'_'.join(sets)}.json").write_text(json.dumps(result, indent=1, default=str) + "\n")


if __name__ == "__main__":
    main()
