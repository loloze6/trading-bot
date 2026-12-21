"""v8 against v24 (and v27) on the fresh dates (A1221_FILL_AND_FRESH_DATES_RUN.md, section 4): the four metrics of the
expected outcomes (Sharpe; yearly return at a 20 % worst fall, `update.at_fall`; return and worst fall at the same size), each against
holding, the error on the Sharpe gap, the same on the days fresh to every reading, the parts by bar size and the
stretches; and the check that a strategy run in two versions has the same chart. By the forward record's functions.

  VENV_PYTHON runs/a1221_fill_and_fresh_dates/compare.py [--name fresh_dates_2026-09-01_filled]
"""
import argparse, gzip, hashlib, json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "forward_record" / "helper")); sys.path.insert(0, str(STEPS / "common"))
import forward_record as fr  # noqa: E402
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
import update as up  # noqa: E402  (at_fall: the project's "yearly return at a 20 % worst fall")

VERSIONS = ["v8", "v24", "v27"]
FRESH_ALL = "2026-11-18"       # the first day no reading had seen (section 4 (c))
FIRST_RUN_END = "2026-11-25"   # the first run's last day (section 3)


def pct(x):
    return "-" if x is None else f"{100 * x:+.2f} %"


def metrics(r, size):
    """The four metrics on daily returns r at weights adding to `size`: at the same size (÷ size)."""
    r = np.asarray(r, dtype=float)
    s, s1 = fr.stats(r), fr.stats(r / size)
    af = up.at_fall(pd.Series(r))        # the scale for a 20 % worst fall on the daily returns, then compounded
    at20 = af["yearly"] if af else None
    return {"days": len(r), "sharpe": s["sharpe"], "at20": at20, "return": s["return"], "fall": s["worst_fall"],
            "return1": s1["return"], "fall1": s1["worst_fall"]}


def sharpe_any(r):
    r = np.asarray(r, dtype=float)
    return r.mean() / r.std(ddof=1) * math.sqrt(365) if len(r) > 1 and r.std() > 0 else None


def chart_hash(path):
    with gzip.open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main():
    a = argparse.ArgumentParser(); a.add_argument("--name", default="fresh_dates_2026-09-01_filled"); args = a.parse_args()
    out = STEPS / "orchestration" / "combine" / "final_tests" / args.name
    days, frozen, size, charts, bar = {}, {}, {}, {}, {}
    for v in VERSIONS:
        frozen[v] = json.loads((out / v / "frozen.json").read_text())
        rows = fr.read_days(out / v / "days.csv")
        days[v] = pd.DataFrame(rows).set_index("day")[["portfolio", "holding"]].astype(float)
        size[v] = sum(b["weight"] for b in frozen[v]["books"])
        for b in frozen[v]["books"]:
            charts[(v, b["key"])] = fr.engine_dir(b, v, STEPS / "04_backtest" / args.name / v) / "chart_bars.csv.gz"
            bar[b["key"]] = fr.bar_of(STEPS / b["plan"])
    common = sorted(set.intersection(*(set(d.index) for d in days.values())))
    for v in VERSIONS:
        days[v] = days[v].loc[common]
    hold = days["v8"].holding
    for v in VERSIONS[1:]:
        assert np.allclose(days[v].holding, hold), "holding differs between versions"

    def table(sel, title):
        print(f"### {title} ({len(sel)} days, {sel[0]} to {sel[-1]})\n")
        print("| | Weights add to | Return | Sharpe | Worst fall | Yearly at a 20 % fall | Return at size 1 | Worst fall at size 1 | Return above holding | Sharpe above holding |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        h = metrics(hold.loc[sel].values, 1.0)
        res = {}
        for v in VERSIONS:
            m = metrics(days[v].portfolio.loc[sel].values, size[v]); res[v] = m
            sh = sharpe_any(days[v].portfolio.loc[sel].values); hs = sharpe_any(hold.loc[sel].values)
            print(f"| {v} | {size[v]:.4f} | {pct(m['return'])} | {sh:.2f} | {pct(-m['fall'])} | {pct(m['at20'])} | "
                  f"{pct(m['return1'])} | {pct(-m['fall1'])} | {'yes' if m['return'] > h['return'] else 'no'} | "
                  f"{'yes' if sh > hs else 'no'} |")
        print(f"| holding the 25 coins | | {pct(h['return'])} | {sharpe_any(hold.loc[sel].values):.2f} | {pct(-h['fall'])} | | | | | |\n")
        x, y = days["v8"].portfolio.loc[sel].values, days["v24"].portfolio.loc[sel].values
        s8, s24 = sharpe_any(x), sharpe_any(y)
        rho = np.corrcoef(x, y)[0, 1]
        se = math.sqrt(max(0.0, 2 * (1 - rho)) * 365 / len(sel))
        wins = {"M1 Sharpe": "v8" if s8 > s24 else "v24",
                "M2 yearly at a 20 % fall": "v8" if res["v8"]["at20"] > res["v24"]["at20"] else "v24",
                "M3 return at size 1": "v8" if res["v8"]["return1"] > res["v24"]["return1"] else "v24",
                "M4 worst fall at size 1": "v8" if res["v8"]["fall1"] < res["v24"]["fall1"] else "v24"}
        print("v8 against v24: " + "; ".join(f"{k}: {w}" for k, w in wins.items())
              + f". Sharpe gap {s8 - s24:+.2f}; correlation of the days {rho:.3f}; error on the gap about {se:.2f}.\n")
        return wins

    w_all = table(common, "Every day")
    table([d for d in common if d >= FRESH_ALL], "The days fresh to every reading")
    print("### By stretch: v8\n")
    for lab, sel in ((f"to {FIRST_RUN_END}", [d for d in common if d <= FIRST_RUN_END]),
                     (f"after {FIRST_RUN_END}", [d for d in common if d > FIRST_RUN_END])):
        m = metrics(days["v8"].portfolio.loc[sel].values, size["v8"])
        print(f"- {lab} ({len(sel)} days): {pct(m['return'])}, Sharpe {sharpe_any(days['v8'].portfolio.loc[sel].values):.2f}, worst fall {pct(-m['fall'])}")
    print("\n### By bar size: v8 (each part's strategies at their own weights)\n")
    print("| Part | Weight | Days | Return | Sharpe | Worst fall |\n|---|---|---|---|---|---|")
    w8 = {b["key"]: b["weight"] for b in frozen["v8"]["books"]}
    start, last = frozen["v8"]["start_day"], common[-1]
    for sz in ("1d", "4h", "1h"):
        keys = [k for k in w8 if bar[k] == sz]
        d = fr.keep_forward(fr.portfolio_and_holding(w8, {k: charts[("v8", k)] for k in keys}), start)
        d = d[d.index <= pd.Timestamp(last)]
        s = fr.stats(d.portfolio.tolist())
        print(f"| {sz} ({len(keys)}) | {sum(w8[k] for k in keys):.4f} | {s['days']} | {pct(s['return'])} | "
              f"{'-' if s['sharpe'] is None else round(s['sharpe'], 2)} | {pct(-s['worst_fall'])} |")
    print("\n### The same strategy in two versions: the same chart?\n")
    for other in ("v24", "v27"):
        shared = [k for (v, k) in charts if v == "v8" and (other, k) in charts]
        same = sum(chart_hash(charts[("v8", k)]) == chart_hash(charts[(other, k)]) for k in shared)
        print(f"- v8 and {other}: {len(shared)} strategies shared, {same} charts byte-identical")
    print("\n### v24's three strategies not in v8, alone (each at its v24 weight)\n")
    w24 = {b["key"]: b["weight"] for b in frozen["v24"]["books"]}
    extra = [k for k in w24 if k not in w8]
    print("| Strategy | Bar | Weight in v24 | Return | Sharpe | Worst fall |\n|---|---|---|---|---|---|")
    for k in extra + ["the three together"]:
        ks = extra if k == "the three together" else [k]
        d = fr.keep_forward(fr.portfolio_and_holding(w24, {x: charts[("v24", x)] for x in ks}), start)
        d = d[d.index <= pd.Timestamp(last)]
        s = fr.stats(d.portfolio.tolist())
        name = k if k == "the three together" else k.split("__", 1)[1]
        print(f"| {name} | {bar.get(k, '')} | {sum(w24[x] for x in ks):.4f} | {pct(s['return'])} | "
              f"{'-' if s['sharpe'] is None else round(s['sharpe'], 2)} | {pct(-s['worst_fall'])} |")
    return w_all


if __name__ == "__main__":
    main()
