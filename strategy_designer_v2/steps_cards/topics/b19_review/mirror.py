"""B19 (runs/B19_RUN.md): the rising-market strategies that pay, unchanged, run by the bot's backtest on prices turned
upside down (each price p becomes K / p: a rise becomes a fall, a bar's high its low, a long position a short one).
No model call. Nothing of the repository's bot or data is changed: the backtest runs in a copy outside the repository
whose price files are turned (the bot reads its prices from its own folder, trading-bot/local_data).

  python3 mirror.py --sample                              the sample (sample.json), drawn once by a fixed seed
  python3 mirror.py --build DIR                           the copy: the bot's code, the 25 portfolio coins' turned
                                                          files, the steps' helpers, the sampled plans
  python3 DIR/strategy_designer_v2/steps_cards/topics/b19_review/mirror.py --shard i/n --python VENV_PYTHON --out OUT
                                                          (run from the copy; OUT: this folder's turned/ in the repository)

WHY THIS CANNOT LEAK: a turned bar is made from that bar alone (open K/open, high K/low, low K/high, close K/close;
K one constant per coin; volumes as they are), so a bar still holds only what was known at its close. Steps 4, 5 and
6 are called unchanged, with the holdout guard and its dates as in the repository. The copy holds the portfolio coins'
files only: no final coin can be read; the sealed folder is not copied.
"""
import argparse, json, random, shutil, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
REPO = STEPS.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "common_record" / "helper"))
sys.path.insert(0, str(HERE.parent / "b18_review"))

SEED, SIZE = "B19", 12
SAMPLE = HERE / "sample.json"
REL = "strategy_designer_v2/steps_cards"
COPIED = ["common", "03_test_plan/helper", "04_backtest/helper", "04_backtest/windows", "05_verification/helper", "06_profitability/helper",
          "orchestration/common_record/helper", "topics/b18_review", "topics/b19_review", "topics/b17_review"]


def stored(key):
    run, rid = key.split("/", 1)
    return json.loads((STEPS / "orchestration" / "common_record" / run / f"{rid}.json").read_text())


def make_sample():
    fam = json.loads((HERE.parent / "b17_review" / "families.json").read_text())
    keys = sorted(k for k, v in fam.items() if v == "rising markets, long" and stored(k)["step6"]["status"] == "profitable enough"
                  and stored(k)["step5"]["status"] == "confirmed")
    picked = random.Random(SEED).sample(keys, SIZE)
    order = sorted(picked, key=lambda k: -stored(k)["seconds"])      # shards of about equal engine time
    SAMPLE.write_text(json.dumps({"seed": SEED, "among": len(keys), "order": order}, indent=1) + "\n")
    print(f"{SIZE} of {len(keys)} rising-market long strategies confirmed and profitable on the 25 coins")


def build(dest):
    import pandas as pd
    import coins
    dest = dest.resolve()
    if REPO in dest.parents or dest == REPO:
        sys.exit("the copy must be outside the repository")
    bot = dest / "trading-bot"
    shutil.copytree(REPO / "trading-bot", bot, ignore=shutil.ignore_patterns("local_data", "__pycache__", ".pytest_cache"))
    # the bot imports the recorder's reader from strategy-research/tools (data/fetchers/whale_footprint_fetcher.py)
    shutil.copytree(REPO / "strategy-research" / "tools" / "recorder", dest / "strategy-research" / "tools" / "recorder",
                    ignore=shutil.ignore_patterns("__pycache__"))
    (bot / "local_data").mkdir()
    shutil.copy(REPO / "trading-bot" / "local_data" / "coverage.yaml", bot / "local_data" / "coverage.yaml")
    n = 0
    for c in coins.portfolio_group():
        day = pd.read_csv(coins.DATA / f"kraken_{c}USD_1d.csv")
        k = float(day.close.median()) ** 2              # the turned prices stay at the coin's own size
        for f in sorted(coins.DATA.glob(f"kraken_{c}USD_*.csv")):
            d = pd.read_csv(f)
            hi, lo = d.high.copy(), d.low.copy()
            d["open"], d["close"], d["high"], d["low"] = k / d.open, k / d.close, k / lo, k / hi
            d.to_csv(bot / "local_data" / f.name, index=False)
            n += 1
    for rel in COPIED:
        shutil.copytree(STEPS / rel, dest / REL / rel, ignore=shutil.ignore_patterns("__pycache__", "halves", "turned", "draws"))
    for key in json.loads(SAMPLE.read_text())["order"]:
        r = stored(key)
        run, rid = key.split("/", 1)
        files = [r["plan"], r["plan"][:-3] + "_config.json", r.get("measure", f"05_verification/{run}/verdicts/{rid}/measure.py"),
                 f"orchestration/common_record/{run}/{rid}.json"]
        for rel in files:
            (dest / REL / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(STEPS / rel, dest / REL / rel)
    print(f"the copy is in {dest}: {n} turned price files of {len(coins.portfolio_group())} coins")


def one(key, python, work, out_dir):
    import coins
    import common_record as cr
    import shorts_by_swing as halves
    if REPO.joinpath(".git").exists():
        sys.exit("run this from the copy (--build), not from the repository: its prices are not turned")
    run, rid = key.split("/", 1)
    out = out_dir / f"{run}__{rid}.json"
    if out.exists():
        return
    r = stored(key)
    plan = STEPS / r["plan"]
    measure = STEPS / r.get("measure", f"05_verification/{run}/verdicts/{rid}/measure.py")
    windows = json.loads(cr.WINDOWS.read_text())
    record = work / "records" / run / rid
    t0 = time.time()
    if not cr.ran(record):
        print(cr.backtest(plan, python, record, windows, coins.portfolio_group())[:300], flush=True)
    if not cr.ran(record):          # nothing ran (the engine stopped on every coin): no result file, say so
        print(f"{key}: NOT RUN: see {record / 'run.md'}", flush=True)
        return
    du = coins.new_data_use("b19", python)
    tmp = work / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    every, calm, wild = halves.split(record, halves.swings(windows))
    res = {"key": key, "on_real_prices": {"step5": r["step5"]["status"], "t": r["step5"]["statistic"], "step6": r["step6"]["status"],
                                          "coin_windows": r["windows_run"]},
           "turned": halves.judge(plan, measure, python, record, every, du, tmp),
           "turned_calmer": halves.judge(plan, measure, python, record, calm, du, tmp),
           "turned_wilder": halves.judge(plan, measure, python, record, wild, du, tmp),
           "seconds": round(time.time() - t0, 1)}
    out_dir.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1) + "\n")
    print(f"{key}: real t {r['step5']['statistic']:.2f}; " + "; ".join(
        f"{h}: {res[h]['step5']} (t {res[h]['t']:.2f}), {res[h]['step6']}" for h in ("turned", "turned_calmer", "turned_wilder")
        if res[h]["t"] is not None) + f"; {res['seconds']:.0f} s", flush=True)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--sample", action="store_true")
    a.add_argument("--build", type=Path)
    a.add_argument("--shard")
    a.add_argument("--python")
    a.add_argument("--out", type=Path)
    a.add_argument("--work", type=Path, default=Path.home() / "b19_work")
    args = a.parse_args()
    if args.sample:
        return make_sample()
    if args.build:
        return build(args.build)
    i, n = (int(x) for x in args.shard.split("/"))
    for key in json.loads(SAMPLE.read_text())["order"][i - 1::n]:
        one(key, args.python, args.work, args.out.resolve())


if __name__ == "__main__":
    main()
