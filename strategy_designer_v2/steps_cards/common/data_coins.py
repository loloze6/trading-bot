"""The coins with data and their folds, derived from the files, never written by hand (session E, 2026-12-21; line E37;
the operator: "ensure reading the coin would give the same information than data card has").

**A coin with data** is a coin with a daily file in `trading-bot/local_data/` (`kraken_<COIN>USD_1d.csv`). **Its
windows in a fold** (folds A to D, `trading-bot/backtest/research_folds.py`, 6 windows each) are the windows
`common/data_use.md`'s section 3 uses, the warm-up aside (a plan's warm-up is the plan's, not the coin's): the window
starts after the coin's first 90 days, has no hole of more than one day, and the file reaches its last day.

One source for two readers: the list in `common/data_available.md` ("The coins with data in each fold") is this
module's rendering, between its two markers (`render`, written by `--write`; `--check` says whether the card is the
rendering of today's files); step 7 (`07_common/helper/analyse.py`) takes the coins a line may name from `coins()`.

    VENV_PYTHON common/data_coins.py --write      (or --check)

Why this cannot leak: it reads each file's dates only (no price) and decides nothing about a strategy.
"""
import sys
from pathlib import Path

COMMON = Path(__file__).resolve().parent
CARD = COMMON / "data_available.md"
BEGIN = "<!-- the coins with data in each fold: rendered by common/data_coins.py from the files; never edited by hand -->"
END = "<!-- end of the rendered coins -->"
sys.path.insert(0, str(COMMON))
import coins as C  # noqa: E402  (the files' dates and data_use.md's rules)


def coins(data=C.DATA):
    """The coins with a daily file, sorted."""
    return sorted(p.name[len("kraken_"):-len("USD_1d.csv")] for p in Path(data).glob("kraken_*USD_1d.csv"))


def folds():
    """{fold: its windows} (A to D) as the research's own fold loader gives them."""
    bt = COMMON.parents[2] / "trading-bot" / "backtest"
    if str(bt) not in sys.path:
        sys.path.insert(0, str(bt))
    import research_folds as rf
    doc = rf.load_folds()
    return {f: rf.fold_windows(doc, f) for f in "ABCD"}


def windows(coin, fold_windows, data=C.DATA):
    """{fold: the labels of the windows the coin is used in} (the rule in this module's docstring)."""
    days = C.dates(coin, data)
    last = str(days[-1])
    return {f: [w["label"] for w in ws
                if C.left_out(coin, w["test"]["start"], w["test"]["end"], data, days) is None and last >= w["test"]["end"]]
            for f, ws in fold_windows.items()}


def render(data=C.DATA):
    """The card's list: one row per coin with data, its windows in each fold (of 6)."""
    fw = folds()
    rows = []
    for c in coins(data):
        w = windows(c, fw, data)
        rows.append(f"| {c} | " + " | ".join(str(len(w[f])) if w[f] else "" for f in "ABCD") + " |")
    n = len(rows)
    return "\n".join([BEGIN,
                      f"{n} coins with a daily file; for each, how many of the fold's 6 windows it is used in (blank: none).",
                      "| Coin | A | B | C | D |", "|---|---|---|---|---|"] + rows + [END])


def card_block(text):
    """The rendered block in the card's text (between the markers), or None."""
    if BEGIN not in text or END not in text:
        return None
    return text[text.index(BEGIN):text.index(END) + len(END)]


def main():
    text = CARD.read_text(encoding="utf-8")
    block, now = card_block(text), render()
    if "--write" in sys.argv:
        if block is None:
            sys.exit(f"{CARD.name}: the markers are missing")
        CARD.write_text(text.replace(block, now), encoding="utf-8")
        print(f"{CARD.name}: the coins rendered ({len(coins())} coins)")
    elif block == now:
        print(f"{CARD.name}: the coins are the files' (the same)")
    else:
        sys.exit(f"{CARD.name}: the coins differ from the files: run common/data_coins.py --write")


if __name__ == "__main__":
    sys.path.insert(0, str(COMMON))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
