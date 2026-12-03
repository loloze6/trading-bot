"""B21: the census of the tested ideas on the five standard questions (runs/B21_RUN.md; common/idea_category.md).

No model call, no backtest, no price file. Reads, under steps_cards/:
  common/idea_category_components.csv           the classing of every component (by hand; common/idea_category.py)
  03_test_plan/<run>/plans/<id>_config.json        an idea's components, its holding period (min_holding_bars)
  04_backtest/<run>/backtests/<id>/                its backtest record (exists); the id ends with its bar (_1d, _4h, _1h)
  05_verification/<run>/verdicts/<id>/result.json  its step 5 verdict
  06_profitability/<run>/checks/<id>/result.json   its step 6 answer
  05_verification/<run>/common/verdicts/<id>/, 06_profitability/<run>/common/checks/<id>/  the common record, beside
Writes, beside this file: ideas.csv (one line per tested idea) and census.md (the tables).

Run: python3 strategy_designer_v2/steps_cards/topics/57_review/b21/census.py
"""
import collections
import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
CARDS = HERE.parents[2]
ABSENT_SHARE = 0.02  # fixed before the census: under 2 % of ideas is "almost absent"
# the detector components that compute the regime itself (written by step 3's code: `profile_*` before B23, `regime_*` since)
import sys
sys.path.insert(0, str(CARDS / "common"))
from idea_category import (REGIME_IDS, INFORMATION, SOURCES, NO_SOURCE, COMPARED, HORIZONS, METHODS, FORMS,  # noqa: E402
                           BAR_HOURS, load_classing, class_idea, ordered)  # the one calculation (common/idea_category.py)

# Whether the bot could express an absent value today: read from the repository (components.csv, the fetchers,
# trading-bot/config/venue_data_capability.yaml, common/idea_definition.md); "I do not know" where it cannot tell.
EXPRESSIBLE = {
    "trades and the order book": "a component exists for large trades' imbalance (needs the whale feed, a fetcher exists); none for the order book. Data in the backtest's history: I do not know (the Kraken recorder records live data, not the past years)",
    "derivatives": "two funding components exist; the funding fetcher reads Binance futures. Whether the research backtest loads funding for its coins and years: I do not know. Open interest, basis: no component",
    "on-chain": "no component, no on-chain data in the repository",
    "sentiment and news": "two Fear and Greed components exist and a fetcher (one index for the whole market, not per coin); whether the backtest loads it: I do not know. News: no component, no data",
    "macro and other markets": "no component; other coins' bars are in the data, but an idea reads its own coin only (idea_definition.md); no macro data",
    "calendar": "three components exist (weekday, hour, hours to settlement) and the timestamp is in every bar",
    "carry": "funding components exist (see derivatives); data: I do not know",
    "value": "no component, no fundamental data (on-chain or other)",
    "volatility": "no: the bot holds the coin, long or short; it cannot hold a position in volatility itself (options)",
    "seasonality": "yes: the calendar components; the timestamp is in every bar",
    "flow and liquidity": "volume-pressure components exist (volume on up against down bars); trades and order book: see above",
    "relative value between assets": "no component; other coins' bars are in the data; ruled out today by the idea's definition (one coin) and one coin per strategy",
    "event": "no component, no event data (listings, unlocks, upgrades)",
    "other assets at the same time": "as relative value between assets",
    "months": "yes: the holding period is set in bars (`min_holding_bars`); a daily idea held 30 days or more",
    "a statistical model": "yes: three components fit a correlation with later returns (`components.csv`, method)",
    "a learned model": "no component fits a learned model (the statistical ones fit correlations only)",
}


def status(path):
    try:
        return json.loads(path.read_text()).get("status")
    except (OSError, ValueError):
        return None


def night_of(run):
    m = re.match(r"night(\d+)c?_", run)
    return f"night {int(m.group(1))}" if m else "other runs"


def main():
    classing = load_classing()
    ideas, no_config, moved = [], [], collections.Counter()
    for bt in sorted(CARDS.glob("04_backtest/*/backtests/*/")):
        run, iid = bt.parent.parent.name, bt.name
        verdict = status(CARDS / "05_verification" / run / "verdicts" / iid / "result.json")
        if verdict is None:
            continue
        cfg = CARDS / "03_test_plan" / run / "plans" / f"{iid}_config.json"
        if not cfg.exists():
            no_config.append(f"{run}/{iid}")
            continue
        config = json.loads(cfg.read_text())
        bar = iid.rsplit("_", 1)[-1]
        c = class_idea(config, BAR_HOURS[bar], classing)
        s = class_idea(config, BAR_HOURS[bar], classing, with_detector=False)
        for q in ("information", "sources", "method", "forms"):
            moved[q] += c[q] != s[q]
        moved["any"] += any(c[q] != s[q] for q in ("information", "sources", "method", "forms"))
        prof = status(CARDS / "06_profitability" / run / "checks" / iid / "result.json")
        c_ver = status(CARDS / "05_verification" / run / "common" / "verdicts" / iid / "result.json")
        c_prof = status(CARDS / "06_profitability" / run / "common" / "checks" / iid / "result.json")
        ideas.append(dict(
            run=run, night=night_of(run), idea=iid, bar=bar, hold_hours=c["hold_hours"],
            information=ordered(c["information"], INFORMATION),
            source_of_return=ordered(c["sources"], SOURCES + [NO_SOURCE]),
            compared_with=c["compared"], horizon=c["horizon"], method=c["method"],
            signal_form=ordered(c["forms"], FORMS) if c["forms"] else "",
            information_strategy_only=ordered(s["information"], INFORMATION),
            source_strategy_only=ordered(s["sources"], SOURCES + [NO_SOURCE]),
            verdict=verdict, confirmed=int(verdict == "confirmed"),
            paying=int(verdict == "confirmed" and prof == "profitable enough"),
            common_verdict=c_ver or "", common_paying=int(c_ver == "confirmed" and c_prof == "profitable enough")))
    with open(HERE / "ideas.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ideas[0]))
        w.writeheader()
        w.writerows(ideas)

    n = len(ideas)
    pct = lambda k: f"{100 * k / n:.1f} %"
    out = ["# B21: the census of the tested ideas, on the five standard questions "
           "(written by `census.py`; read `runs/B21_RUN.md`)", "",
           f"{n} tested ideas (a backtest record and a step 5 verdict), {len({i['run'] for i in ideas})} runs. "
           f"Ideas with a verdict and no config, left out: {len(no_config)}. Verdicts: "
           + ", ".join(f"{k} {v}" for k, v in collections.Counter(i['verdict'] for i in ideas).most_common()) + ".",
           "An idea counts once in each value it holds (shares can add up to more than 100 %). Confirmed: step 5 on "
           "the idea's own record; paying: confirmed and step 6 \"profitable enough\" on it; on the common record: "
           "confirmed and profitable on the 25 coins, where that record exists. The regime detector's components "
           f"count as the idea's, except those that compute the regime itself; this moved {moved['any']} ideas "
           f"(information {moved['information']}, source of return {moved['sources']}, method {moved['method']}, "
           f"signal's form {moved['forms']}).", ""]

    def table(title, field, keys, multi=True, note=""):
        groups = collections.defaultdict(list)
        for i in ideas:
            for k in (i[field].split(" + ") if multi else [i[field]]):
                groups[k].append(i)
        out.extend([f"## {title}", ""] + ([note, ""] if note else []) +
                   ["| | Ideas | Share | Confirmed | Paying | Paying on the common record |", "|---|---|---|---|---|---|"])
        for k in keys + [k for k in groups if k not in keys and k not in ("", "none")]:
            g = groups.get(k, [])
            out.append(f"| {k} | {len(g)} | {pct(len(g))} | {sum(i['confirmed'] for i in g)} | "
                       f"{sum(i['paying'] for i in g)} | {sum(i['common_paying'] for i in g)} |")
        if groups.get("none"):
            g = groups["none"]
            out.append(f"| reads nothing (a constant only) | {len(g)} | {pct(len(g))} | | | |")
        out.extend([f"| all ideas | {n} | 100 % | {sum(i['confirmed'] for i in ideas)} | "
                    f"{sum(i['paying'] for i in ideas)} | {sum(i['common_paying'] for i in ideas)} |", ""])
        return groups

    absent = {}
    for title, field, keys in [("1. What information does it use?", "information", INFORMATION),
                               ("2. Why should it earn? (the source of return)", "source_of_return", SOURCES + [NO_SOURCE]),
                               ("3. Compared with what?", "compared_with", COMPARED),
                               ("4. Over what horizon? (the holding period: under a day; 1 to 6 days; 7 to 29 days; 30 days and more)", "horizon", HORIZONS),
                               ("5. By what method?", "method", METHODS)]:
        g = table(title, field, keys)
        absent[title] = [k for k in keys if k != NO_SOURCE and len(g.get(k, [])) < ABSENT_SHARE * n]
    table("1, exclusive: the combination of information", "information",
          sorted({i["information"] for i in ideas}, key=lambda k: -sum(i["information"] == k for i in ideas)), multi=False)
    table("2, exclusive: the combination of sources of return", "source_of_return",
          sorted({i["source_of_return"] for i in ideas}, key=lambda k: -sum(i["source_of_return"] == k for i in ideas)),
          multi=False)
    forms = table("The signal's form (a sub-level, counted apart; never a source of return)", "signal_form", FORMS,
                  note="A way to build the signal. An idea with none of these reads a plain move, level or state.")

    out.extend(["## The grid: information (rows) by source of return (columns), ideas in each cell", "",
                "| | " + " | ".join(SOURCES + [NO_SOURCE]) + " |", "|---|" + "---|" * (len(SOURCES) + 1)])
    for info in INFORMATION:
        cells = [sum(info in i["information"].split(" + ") and s in i["source_of_return"].split(" + ") for i in ideas)
                 for s in SOURCES + [NO_SOURCE]]
        out.append(f"| {info} | " + " | ".join(str(c) if c else "·" for c in cells) + " |")
    out.extend(["", "(· an empty cell. An idea reading price and volume, betting on a trend, counts in two cells.)", ""])

    nights = sorted({i["night"] for i in ideas},
                    key=lambda s: (s == "other runs", int(s.split()[1]) if s.startswith("night") else 0))
    cols = [("price only", lambda i: i["information"] == "price"),
            ("volume", lambda i: "volume" in i["information"]),
            ("calendar", lambda i: "calendar" in i["information"])] + \
           [(s, (lambda s: lambda i: s in i["source_of_return"].split(" + "))(s))
            for s in ["trend", "reversal", "seasonality", "flow and liquidity", NO_SOURCE]] + \
           [(h, (lambda h: lambda i: i["horizon"] == h)(h)) for h in HORIZONS]
    out.extend(["## By night: the share of ideas", "", "| | Ideas | " + " | ".join(c for c, _ in cols) + " |",
                "|---|---|" + "---|" * len(cols)])
    for night in nights:
        g = [i for i in ideas if i["night"] == night]
        out.append(f"| {night} | {len(g)} | " + " | ".join(f"{100 * sum(f(i) for i in g) / len(g):.0f} %"
                                                          for _, f in cols) + " |")
    out.append("")

    out.extend(["## What is absent (no idea, or under 2 % of ideas), and whether the bot could express it today", "",
                "| Question | Value | Ideas | Could the bot express it today? |", "|---|---|---|---|"])
    for title, values in absent.items():
        field = {"1": "information", "2": "source_of_return", "3": "compared_with", "4": "horizon", "5": "method"}[title[0]]
        for v in values:
            k = sum(v in (i[field].split(" + ")) for i in ideas)
            out.append(f"| {title.split('?')[0]}? | {v} | {k} | {EXPRESSIBLE.get(v, 'I do not know')} |")
    out.append("")
    (HERE / "census.md").write_text("\n".join(out))
    print(f"{n} ideas; no config: {len(no_config)}; moved by the detector rule: {dict(moved)}")


if __name__ == "__main__":
    main()
