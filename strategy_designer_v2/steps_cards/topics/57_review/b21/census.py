"""B21: the census of what our tested ideas watch (runs/B21_RUN.md; definitions: common/idea_category.md).

No model call, no backtest, no price file. Reads, under steps_cards/:
  topics/57_review/b21/components.csv            the classing of every component (by hand)
  03_test_plan/<run>/plans/<id>_config.json        an idea's components
  04_backtest/<run>/backtests/<id>/                its backtest record (exists)
  05_verification/<run>/verdicts/<id>/result.json  its step 5 verdict
  06_profitability/<run>/checks/<id>/result.json   its step 6 answer
  05_verification/<run>/common/verdicts/<id>/, 06_profitability/<run>/common/checks/<id>/  the common record, shown beside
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

NOTIONS = ["close", "shape", "volume", "calendar", "funding", "trades", "other coins", "outside"]
NOTION_NAMES = {"close": "the close", "shape": "the bar's shape", "volume": "the volume", "calendar": "the calendar",
                "funding": "funding and derivatives", "trades": "trades and the order book",
                "other coins": "other coins and the market", "outside": "outside the market"}
MECHANISMS = ["continuation", "reversal", "breakout", "support and resistance", "volatility", "trend strength",
              "volume", "divergence", "calendar", "positioning and sentiment", "chosen by a model"]
FIXED = {"level_nodir": "support and resistance", "agitation": "volatility", "trend_strength": "trend strength",
         "volume": "volume", "divergence": "divergence", "time": "calendar", "positioning": "positioning and sentiment",
         "learned": "chosen by a model", "failed_break": "reversal"}
COMPLEXITY = {1: "1. one reading", 2: "2. a combination", 3: "3. a fitted model"}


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


def notions_of(row, params):
    notions = set(row["watched_notions"].split(" + ")) - {""}
    for rule in filter(None, (s.strip() for s in row["notions_by_setting"].split(";"))):
        cond, change = rule.split(":")
        if setting_matches(cond, params):
            (notions.add if change[0] == "+" else notions.discard)(change[1:])
    return notions


def direction_of(row, params):
    d = int(row["direction"])
    for rule in filter(None, (s.strip() for s in row["direction_by_setting"].split(";"))):
        cond, value = rule.split(":")
        if setting_matches(cond, params):
            d = int(value)
    return d


def mechanism_of(row, use):
    reading = row["reading"]
    if reading == "constant":
        return None
    if reading in FIXED:
        return FIXED[reading]
    sign = (1 if use.get("weight", 1.0) >= 0 else -1)
    sign *= (-1) ** sum(1 for t in use.get("transforms", []) if t.get("op") == "negate")
    with_move = direction_of(row, use.get("params", {})) * sign > 0
    if reading == "break":
        return "breakout" if with_move else "reversal"
    return "continuation" if with_move else "reversal"


def status(path):
    try:
        return json.loads(path.read_text()).get("status")
    except (OSError, ValueError):
        return None


def night_of(run):
    m = re.match(r"night(\d+)c?_", run)
    return f"night {int(m.group(1))}" if m else "other runs"


def class_idea(config, classing):
    uses = [u for v in (config.get("strategies", {}).get("regimes") or {}).values() if v for u in v.get("components", [])]
    notions, mechs, levels, reading_uses = set(), set(), [], 0
    for u in uses:
        row = classing[u["class"].split(".")[-1]]
        if row["reading"] == "constant":
            continue
        reading_uses += 1
        notions |= notions_of(row, u.get("params", {}))
        mechs.add(mechanism_of(row, u))
        levels.append(int(row["complexity"]))
    level = max(levels) if levels else 0
    if reading_uses >= 2:
        level = max(level, 2)
    detector = set()
    for u in (config.get("regime_detector") or {}).get("components", []):
        detector |= notions_of(classing[u["class"].split(".")[-1]], u.get("params", {}))
    return notions, mechs, level, detector, [u["class"].split(".")[-1] for u in uses]


def main():
    classing = load_classing()
    ideas, no_config = [], []
    for bt in sorted(CARDS.glob("04_backtest/*/backtests/*/")):
        run, iid = bt.parent.parent.name, bt.name
        verdict = status(CARDS / "05_verification" / run / "verdicts" / iid / "result.json")
        if verdict is None:
            continue
        cfg = CARDS / "03_test_plan" / run / "plans" / f"{iid}_config.json"
        if not cfg.exists():
            no_config.append(f"{run}/{iid}")
            continue
        notions, mechs, level, detector, classes = class_idea(json.loads(cfg.read_text()), classing)
        prof = status(CARDS / "06_profitability" / run / "checks" / iid / "result.json")
        c_ver = status(CARDS / "05_verification" / run / "common" / "verdicts" / iid / "result.json")
        c_prof = status(CARDS / "06_profitability" / run / "common" / "checks" / iid / "result.json")
        ideas.append(dict(
            run=run, night=night_of(run), idea=iid,
            notions=" + ".join(n for n in NOTIONS if n in notions) or "none",
            mechanisms=" + ".join(m for m in MECHANISMS if m in mechs) or "none",
            complexity=level, detector_notions=" + ".join(n for n in NOTIONS if n in detector) or "none",
            components=" ".join(classes), verdict=verdict,
            confirmed=int(verdict == "confirmed"),
            paying=int(verdict == "confirmed" and prof == "profitable enough"),
            common_verdict=c_ver or "", common_paying=int(c_ver == "confirmed" and c_prof == "profitable enough")))
    with open(HERE / "ideas.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ideas[0]))
        w.writeheader()
        w.writerows(ideas)

    n = len(ideas)
    out = [f"# B21: the census of the tested ideas (written by `census.py`; read `runs/B21_RUN.md`)", "",
           f"{n} tested ideas (a backtest record and a step 5 verdict), {len({i['run'] for i in ideas})} runs. "
           f"Ideas with a verdict and no config: {len(no_config)}. Verdicts: "
           + ", ".join(f"{k} {v}" for k, v in collections.Counter(i['verdict'] for i in ideas).most_common()) + ".",
           "An idea counts once in each notion and each mechanism it holds (the shares can add up to more than "
           "100 %); the combinations are exclusive. Confirmed: step 5 on the idea's own record; paying: confirmed and "
           "step 6 \"profitable enough\" on it; on the common record: confirmed and profitable on the 25 coins, where "
           "that record exists.", ""]

    def table(title, key_of, keys=None, names=None):
        groups = collections.defaultdict(list)
        for i in ideas:
            for k in key_of(i):
                groups[k].append(i)
        keys = keys or sorted(groups, key=lambda k: -len(groups[k]))
        out.extend([f"## {title}", "", "| | Ideas | Share | Confirmed | Paying | Paying on the common record |",
                    "|---|---|---|---|---|---|"])
        for k in keys:
            g = groups.get(k, [])
            out.append(f"| {(names or {}).get(k, k)} | {len(g)} | {100 * len(g) / n:.1f} % | "
                       f"{sum(i['confirmed'] for i in g)} | {sum(i['paying'] for i in g)} | "
                       f"{sum(i['common_paying'] for i in g)} |")
        out.append(f"| all ideas | {n} | 100 % | {sum(i['confirmed'] for i in ideas)} | "
                   f"{sum(i['paying'] for i in ideas)} | {sum(i['common_paying'] for i in ideas)} |")
        out.append("")
        return groups

    split = lambda field: (lambda i: i[field].split(" + "))
    by_notion = table("By watched notion (counted once in each)", split("notions"), NOTIONS + ["none"], NOTION_NAMES)
    table("By combination of watched notions (exclusive)", lambda i: [i["notions"]])
    top_mechs = {k for k, _ in collections.Counter(i["mechanisms"] for i in ideas).most_common(15)}
    by_mech = table("By mechanism (counted once in each)", split("mechanisms"), MECHANISMS + ["none"])
    table("By combination of mechanisms (exclusive; the 15 largest, then the rest)",
          lambda i: [i["mechanisms"] if i["mechanisms"] in top_mechs else "the rest"])
    table("By complexity", lambda i: [COMPLEXITY.get(i["complexity"], "0. reads nothing (a constant only)")],
          ["0. reads nothing (a constant only)"] + list(COMPLEXITY.values()))
    table("The regime detector's notions (counted apart: where the idea acts, not what it reads)",
          split("detector_notions"), NOTIONS + ["none"], NOTION_NAMES)

    nights = sorted({i["night"] for i in ideas}, key=lambda s: (s == "other runs", int(s.split()[1]) if s[0] == "n" else 0))
    out.extend(["## By night: the share of ideas reading each notion, and holding each mechanism", "",
                "| | Ideas | " + " | ".join(NOTION_NAMES[k] for k in NOTIONS[:4]) + " | "
                + " | ".join(MECHANISMS) + " |", "|---|---|" + "---|" * (4 + len(MECHANISMS))])
    for night in nights:
        g = [i for i in ideas if i["night"] == night]
        cells = [f"{100 * sum(k in i['notions'].split(' + ') for i in g) / len(g):.0f} %" for k in NOTIONS[:4]]
        cells += [f"{100 * sum(k in i['mechanisms'].split(' + ') for i in g) / len(g):.0f} %" for k in MECHANISMS]
        out.append(f"| {night} | {len(g)} | " + " | ".join(cells) + " |")
    out.append("")

    used_s = collections.Counter(c for i in ideas for c in set(i["components"].split()))
    out.extend(["## What is absent", "",
                f"- Watched notions with no idea: {', '.join(NOTION_NAMES[k] for k in NOTIONS if not by_notion.get(k)) or 'none'}; "
                f"under {ABSENT_SHARE:.0%}: {', '.join(NOTION_NAMES[k] for k in NOTIONS if 0 < len(by_notion.get(k, [])) < ABSENT_SHARE * n) or 'none'}.",
                f"- Mechanisms with no idea: {', '.join(k for k in MECHANISMS if not by_mech.get(k)) or 'none'}; "
                f"under {ABSENT_SHARE:.0%}: {', '.join(k for k in MECHANISMS if 0 < len(by_mech.get(k, [])) < ABSENT_SHARE * n) or 'none'}.",
                "", "Components that exist in the bot and that no tested idea's strategy ever used "
                "(in a regime detector or not), by notion and reading:", "",
                "| Component | Notions | Reading | In a regime detector (configs) | Why (`components.csv`) |",
                "|---|---|---|---|---|"])
    for name, row in sorted(classing.items(), key=lambda kv: (kv[1]["watched_notions"], kv[1]["reading"], kv[0])):
        if not used_s[name]:
            out.append(f"| `{name}` | {row['watched_notions'] or 'none'} | {row['reading']} | "
                       f"{row['in_regime_detector_configs']} | {row['why']} |")
    out.append("")
    (HERE / "census.md").write_text("\n".join(out))
    print(f"{n} ideas; no config: {len(no_config)}")


if __name__ == "__main__":
    main()
