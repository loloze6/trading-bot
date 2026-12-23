"""Lead 2 again, with enough coins to tell: 6 to 22 coins could not show a Sharpe of 1 (cross_section.py). Here every USDT pair Binance spot ever
listed, the dead ones included (fetch_binance_daily.py), so no coin is there because it survived.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/cross_section_wide.py choose | check NAME

THE RULES, written before any result of this file (2026-12-23):
- Each day the 50 pairs with the largest traded value over the last 30 days, listed 90 days at least; no dollar or other currency token, no
  gold token, no wrapped coin, no leveraged token (names below).
- The same 9 signals and holding times as cross_section.py, the same book (rank weights, half long, half short). Cost 15 bps a trade (coins
  thinner than the live ones). A pair whose bars stop is sold at its last close. Funding is not charged: not on file for these coins.
- `choose` reads days to 2021-12-31 only: on if t >= 2.5 (9 more tries: 18 in all). `check` reads 2022-01-01 to 2026-08-31 once, for the best
  one that passes: it shows something if its Sharpe there is above 0.5. No variant passes: the lead is closed as a price-only book.
Why this can't leak: rank, value and age at d use days to d; the book earns from d+1; nothing after 2026-08-31 is on file."""
import json, os, re, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import cross_section as cs
OUT = set("USDC BUSD TUSD PAX USDP USDS USDSB DAI FDUSD SUSD UST USTC EUR EURI GBP AUD TRY BRL RUB UAH NGN BIDR IDRT BKRW VAI AEUR XUSD USD1 USDE BFUSD PAXG XAUT WBTC WBETH BETH BNSOL BVND ZAR ARS PLN RON CZK JPY MXN COP RLUSD U".split())
def ok(p):
    b = p[:-4]; return b not in OUT and not (re.search(r"(UP|DOWN|BULL|BEAR)$", b) and b not in ("JUP", "SYRUP", "UP"))
def load(end):
    d = pd.read_pickle(Path(os.environ["STUDY_CACHE"]) / "binance_daily.pkl"); d = d[(d.day <= end) & d.pair.map({p: ok(p) for p in d.pair.unique()})].drop_duplicates(["day", "pair"])
    C, V = (d.pivot(index="day", columns="pair", values=x).asfreq("D") for x in ("close", "value"))
    big = V.rolling(30, min_periods=25).mean().where((C.notna().cumsum() > 90) & C.notna())
    return C, V, big.rank(axis=1, ascending=False) <= 50
if __name__ == "__main__":
    choose = sys.argv[1] == "choose"; a, z = ("2017-08-01", "2021-12-31") if choose else ("2022-01-01", cs.END)
    C, V, top = load(z); r, B = cs.books(C, V, top); F = pd.DataFrame(0.0, index=C.index, columns=C.columns); res = {}
    n = top.sum(axis=1); print("pairs", C.shape[1], "| pairs a day", n[a:z].groupby(n[a:z].index.year).mean().round(0).to_dict(), "| pairs whose bars stop before the end", int((C.apply(pd.Series.last_valid_index) < C.index[-1]).sum()))
    for k in (list(B) if choose else [sys.argv[2]]):
        net = cs.run(B[k], r, F, 15e-4)[a:z]; w = B[k][a:z]
        res[k] = {"net": cs.show(net, w), "before costs": cs.show(cs.run(B[k], r, F, 0)[a:z], w), "by_year_%": {int(y): round(100 * g.sum(), 1) for y, g in net.groupby(net.index.year)}}
        print(k, res[k]["net"], "| before costs sharpe", res[k]["before costs"]["sharpe"], res[k]["by_year_%"])
    (HERE / f"cross_section_wide_{'choose' if choose else 'check_' + sys.argv[2]}.json").write_text(json.dumps(res, indent=1) + "\n")
