"""B21: the census of the tested ideas on the five standard questions (runs/B21_RUN.md; common/idea_category.md).

No model call, no backtest, no price file. Reads, under steps_cards/:
  topics/57_review/b21/components.csv            the classing of every component (by hand)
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
REGIME_IDS = {"profile_trend", "profile_swing", "regime_trend", "regime_agitation"}

INFORMATION = ["price", "volume", "trades and the order book", "derivatives", "on-chain", "sentiment and news",
               "macro and other markets", "calendar"]
SOURCES = ["trend", "reversal", "carry", "value", "volatility", "seasonality", "flow and liquidity",
           "relative value between assets", "event"]
NO_SOURCE = "none named by the config"
COMPARED = ["the asset's own past", "other assets at the same time"]
HORIZONS = ["within a day", "days", "weeks", "months"]
METHODS = ["one rule", "several rules combined", "a statistical model", "a learned model"]
FORMS = ["breakout", "failed breakout", "support and resistance", "divergence"]
METHOD_RANK = {"none": 0, "one rule": 1, "several rules combined": 2, "a statistical model": 3}
BAR_HOURS = {"1d": 24, "4h": 4, "1h": 1}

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


def load_classing():
    with open(HERE / "components.csv") as f:
        return {r["component"]: r for r in csv.DictReader(f)}


def setting_matches(cond, params):
    """'side=down|below' or 'extreme=low&form=proximity' against a component's params."""
    for part in cond.split("&"):
        key, values = part.split("=")
        if str(params.get(key)) not in values.split("|"):
            return False
    return True


def rules(text):
    for rule in filter(None, (s.strip() for s in text.split(";"))):
        cond, value = rule.rsplit(":", 1)
        yield cond, value


def information_of(row, params):
    info = set(row["information"].split(" + ")) - {""}
    for cond, change in rules(row["information_by_setting"]):
        if setting_matches(cond, params):
            info.add(change.lstrip("+"))
    return info


def sources_of(row, use, in_strategy):
    """The source(s) of return of one component use (common/idea_category.md, question 2)."""
    params = use.get("params", {})
    source = row["source_of_return"]
    if source == "by setting":
        source = "trend"  # the default signal ("momentum")
        for cond, value in rules(row["source_by_setting"]):
            if setting_matches(cond, params):
                source = value
    if source in ("", "none", "none (no direction)"):
        return set()
    if source == "by sign":
        if not in_strategy:
            return set()  # in a detector its direction is a condition on where to act, not a bet
        d = int(row["direction"])
        for cond, value in rules(row["direction_by_setting"]):
            if setting_matches(cond, params):
                d = int(value)
        sign = 1 if use.get("weight", 1.0) >= 0 else -1
        sign *= (-1) ** sum(1 for t in use.get("transforms", []) if t.get("op") == "negate")
        return {"trend" if d * sign > 0 else "reversal"}
    if not in_strategy and source != "seasonality":
        return set()
    return set(source.split(" + "))


def horizon_of(hours):
    return "within a day" if hours < 24 else "days" if hours < 24 * 7 else "weeks" if hours < 24 * 30 else "months"


def class_idea(config, bar_hours, classing, with_detector=True):
    parts = [(u, True) for v in (config.get("strategies", {}).get("regimes") or {}).values() if v
             for u in v.get("components", [])]
    if with_detector:
        parts += [(u, False) for u in (config.get("regime_detector") or {}).get("components", [])
                  if u.get("id") not in REGIME_IDS]
    info, sources, forms, ranks, reading = set(), set(), set(), [], 0
    for u, in_strategy in parts:
        row = classing[u["class"].split(".")[-1]]
        if row["reading"] == "constant":
            continue
        reading += 1
        info |= information_of(row, u.get("params", {}))
        sources |= sources_of(row, u, in_strategy)
        if row["signal_form"]:
            forms.add(row["signal_form"])
        ranks.append(METHOD_RANK[row["method"]])
    rank = max(ranks) if ranks else 0
    if reading >= 2:
        rank = max(rank, 2)
    hold = (config.get("strategies", {}).get("min_holding_bars") or 1) * bar_hours
    return dict(information=info, sources=sources or {NO_SOURCE}, forms=forms,
                method={0: "none", 1: "one rule", 2: "several rules combined", 3: "a statistical model"}[rank],
                compared="the asset's own past", horizon=horizon_of(hold), hold_hours=hold)


def status(path):
    try:
        return json.loads(path.read_text()).get("status")
    except (OSError, ValueError):
        return None


def night_of(run):
    m = re.match(r"night(\d+)c?_", run)
    return f"night {int(m.group(1))}" if m else "other runs"


def ordered(values, order):
    return " + ".join(v for v in order if v in values) or "none"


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
