"""E37's check (session E, 2026-12-21): the coin-and-fold list of common/data_available.md (written by hand on 2026-11-18,
19 coins) against what the files say today: for each coin, the windows of each fold (A to D,
trading-bot/backtest/research_folds.py) it can be run in, by candidate rules, to find which rule the hand list follows.

  VENV_PYTHON card_vs_files.py OUT.json
Reads the daily files' dates only (no price).
"""
import json, sys
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "common"))
import coins as C  # noqa: E402
sys.path.insert(0, str(STEPS.parents[1] / "trading-bot/backtest"))
import research_folds as rf  # noqa: E402

CARD = {   # the card's list (2026-11-18), per coin: {fold: windows of 6, or "part" with its count of 12 in B and C}
    **{c: {"A": 6, "B": 6, "C": 6, "D": 6} for c in ("BTC", "ETH", "LTC", "XMR", "XRP", "ZEC")},
    **{c: {"A": 6, "D": 6, "B+C": n} for c, n in (("ADA", 8), ("DOGE", 5), ("LINK", 6), ("TRX", 4), ("UNI", 2), ("AAVE", 1))},
    **{c: {"A": 6, "D": 6} for c in ("AVAX", "SOL", "INJ")}, "NEAR": {"A": 1, "D": 6},
    **{c: {"D": 6} for c in ("SUI", "TAO", "ONDO")},
}
doc = rf.load_folds()
folds = {f: rf.fold_windows(doc, f) for f in "ABCD"}
files = sorted(p.name.split("_")[1][:-3] for p in C.DATA.glob("kraken_*USD_1d.csv"))


def counts(coin, rule):
    days = C.dates(coin)
    out = {}
    for f, ws in folds.items():
        n = 0
        for w in ws:
            s, e = w["test"]["start"], w["test"]["end"]
            if rule == "covers":                                    # the file holds the window's first and last day
                ok = str(days[0]) <= s and str(days[-1]) >= e
            elif rule == "used":                                    # data_use.md section 3, no warm-up (90 days, holes)
                ok = C.left_out(coin, s, e, days=days) is None and str(days[-1]) >= e
            else:                                                   # with a warm-up of `rule` days
                ok = C.left_out(coin, s, e, days=days, warmup_seconds=int(rule) * 86400) is None and str(days[-1]) >= e
            n += ok
        out[f] = n
    return out


res = {}
for coin in files:
    res[coin] = {r: counts(coin, r) for r in ("covers", "used", "395", "475")}


def as_card(c):
    """A coin's counts in the card's terms: A and D windows, and B and C together."""
    return {"A": c["A"], "D": c["D"], "B+C": c["B"] + c["C"]}


def card_terms(card):
    return {"A": card.get("A", 0), "D": card.get("D", 0), "B+C": card.get("B+C", card.get("B", 0) + card.get("C", 0))}


cmp = {r: {c: as_card(res[c][r]) == card_terms(CARD[c]) for c in CARD} for r in ("covers", "used", "395", "475")}
Path(sys.argv[1]).write_text(json.dumps({"card": CARD, "files": res, "equal_by_rule": cmp}, indent=1))
for r, v in cmp.items():
    print(r, sum(v.values()), "of", len(v), "equal; differ:", [c for c, ok in v.items() if not ok])
print("coins with files:", len(files))
