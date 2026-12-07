"""coin_choice (card: ../../coin_choice.md): which coins the live bot trades, and what a portfolio version earns on them
at the real account, rounded to the venue's units, after measured costs.

  VENV_PYTHON coin_choice.py rank     --inputs IN --out OUT
  VENV_PYTHON coin_choice.py prices   --coins A,B --daily-until D --hourly-until D --python VENV_PYTHON --out OUT
  VENV_PYTHON coin_choice.py records  --version v8 --coins A,B --python VENV_PYTHON
  VENV_PYTHON coin_choice.py backtest --version v8 --out OUT --tops 12,20,25 --accounts 100,500
  VENV_PYTHON coin_choice.py all      --inputs IN --out OUT --version v8 --tops 12,20,25 --accounts 100,500 \
                                      --daily-until D --hourly-until D --python VENV_PYTHON

IN: the measured inputs of the venue's perpetuals (measure.py's files: universe.json, hourly_summary.json,
sources.json, daily_futures.csv.gz, daily_other.csv.gz, books.jsonl.gz, funding.csv.gz, fees.json, v8_measures.json,
measured.json). OUT: the run's folder (its files are listed on the card). Every stage skips what exists (resumable):
`rank` writes OUT/ranking.csv once; `prices` fetches only coins without a daily file; `records` runs only strategy-coin
pairs without a record; `backtest` rewrites OUT/backtest.json from the records.
"""
import argparse, json, sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ranking  # noqa: E402

REPO = HERE.parents[2]


def do_rank(inputs, out):
    out.mkdir(parents=True, exist_ok=True)
    if (out / "ranking.csv").exists():
        print("ranking exists: kept", flush=True)
        return
    df, corr, meta = ranking.rank(inputs)
    rk, info = ranking.ranked(df, corr, full_history_only=True)
    df.to_csv(out / "coins.csv")
    rk.to_csv(out / "ranking.csv")
    counts = {"listed": int(len(df)), "tradeable": int(df.tradeable.sum()), "filter2_data": int(df.f2_pass.sum()),
              "filter2_by_source": df[df.f2_pass].f2_source.value_counts().to_dict(),
              "filter3_full_history": int((df.f2_pass & df.f3_covers_962).sum()),
              "excluded_by_operator": int((df.inputs_ok & df.excluded_by_operator).sum()),
              "inputs_missing": int((df.f2_pass & ~df.inputs_ok).sum()), **info}
    (out / "ranking.json").write_text(json.dumps({**meta, **counts}, indent=1, default=str) + "\n")
    print(json.dumps(counts, default=str), flush=True)


def tops_coins(out, tops):
    rk = __import__("pandas").read_csv(out / "ranking.csv")
    return {n: list(rk.coin.head(n)) for n in tops}


def venue_table(out):
    import pandas as pd
    df = pd.read_csv(out / "coins.csv")
    return {r.coin: {"step": r.step, "fee": r.fee, "spread": r.spread, "slip25": r.slip25, "slip250": r.slip250}
            for r in df.itertuples() if pd.notna(r.spread) and pd.notna(r.slip25) and pd.notna(r.slip250)}


def do_backtest(version, out, tops, accounts):
    import backtest as bt
    import coins as coin_rules
    lists = {f"top {n}": c for n, c in tops_coins(out, tops).items()}
    v = json.loads((bt.cb.FUNC / "portfolios" / version / "sizing.json").read_text())
    lists[f"{version}'s own {len(v['coin_factor'])} coins (in-sample)"] = [c[:-3] for c in v["coin_factor"]]
    lists[f"the final test's {len(coin_rules.FINAL)} coins (unseen)"] = list(coin_rules.FINAL)
    venue = venue_table(out)
    every = sorted({c for cs in lists.values() for c in cs})
    cd, weights = bt.coin_days(version, every)
    have = set(cd.coin.str[:-3])
    res = {"version": version, "lists": {}, "not_run": {}}
    for name, cs in lists.items():
        missing = [c for c in cs if c not in have]
        no_cost = [c for c in cs if c in have and c not in venue]
        run = [c for c in cs if c in have and c in venue]
        if missing or no_cost:
            res["not_run"][name] = {"no record": missing, "no measured cost": no_cost}
        res["lists"][name] = {"coins_asked": cs, "coins_run": run,
                              "accounts": {str(a): bt.portfolio(cd, weights, run, a, venue) for a in accounts}}
        print(name, json.dumps({a: x["columns"]["rounded, after measured costs"] for a, x in res["lists"][name]["accounts"].items()}), flush=True)
    new = cd[cd.source.str.startswith("live_preparation")]
    new.to_csv(out / "coin_days_tool_records.csv.gz", index=False, float_format="%.8g")
    (out / "backtest.json").write_text(json.dumps(res, indent=1, default=float) + "\n")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("stage", choices=["rank", "prices", "records", "backtest", "all"])
    a.add_argument("--inputs", type=Path)
    a.add_argument("--out", type=Path)
    a.add_argument("--version", default="v8")
    a.add_argument("--coins", default="")
    a.add_argument("--tops", default="12,20,25")
    a.add_argument("--accounts", default="100,500")
    a.add_argument("--daily-until", type=date.fromisoformat)
    a.add_argument("--hourly-until", type=date.fromisoformat)
    a.add_argument("--python")
    x = a.parse_args()
    tops = [int(t) for t in x.tops.split(",")]
    accounts = [int(t) for t in x.accounts.split(",")]
    if x.stage in ("rank", "all"):
        do_rank(x.inputs, x.out)
    coin_list = [c for c in x.coins.split(",") if c] or (
        sorted({c for cs in tops_coins(x.out, tops).values() for c in cs}) if x.out and (x.out / "ranking.csv").exists() else [])
    if x.stage in ("prices", "all"):
        import prices
        prices.fetch(coin_list, x.python, x.out / "work", x.daily_until, x.hourly_until, x.out / "prices.jsonl")
    if x.stage in ("records", "all"):
        import backtest as bt
        import coins as coin_rules
        bt.run_records(x.version, sorted(set(coin_list) | set(coin_rules.FINAL)), x.python)
    if x.stage in ("backtest", "all"):
        do_backtest(x.version, x.out, tops, accounts)


if __name__ == "__main__":
    sys.path.insert(0, str(REPO / "strategy_designer_v2" / "steps_cards" / "common"))
    import pinned
    pinned.ensure()
    main()
