"""An idea's category, from its config (common/idea_category.md: the five standard questions and the signal's form;
common/idea_category_record.md: the record written beside every plan). The one calculation: step 3's code writes the
record with it, and every reader (the census B21, the portfolio's analysis) reads an idea tested before through it.

  VENV_PYTHON common/idea_category.py CONFIG_JSON BAR     an idea's category record (BAR: 1d, 4h, 1h)

The classing of the bot's components (by hand, from each class's docstring and catalogue row) is
`idea_category_components.csv`, beside this file. A class without a row there is read as "unclassed component".

Why this cannot leak: it reads a config, never a result or a bar.
"""
import csv
import functools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLASSING = HERE / "idea_category_components.csv"
# the detector components that compute the regime itself (written by step 3's code: `profile_*` before B23, `regime_*` since)
REGIME_IDS = {"profile_trend", "profile_swing", "regime_trend", "regime_agitation"}

INFORMATION = ["price", "volume", "trades and the order book", "derivatives", "on-chain", "sentiment and news",
               "macro and other markets", "calendar"]
SOURCES = ["trend", "reversal", "carry", "value", "volatility", "seasonality", "flow and liquidity",
           "relative value between assets", "event"]
NO_SOURCE = "none named by the config"
UNCLASSED = "unclassed component"
COMPARED = ["the asset's own past", "other assets at the same time"]
# question 3 (idea_category.md): "other assets at the same time when a component reads another asset": a component
# whose information is "macro and other markets" reads other assets (the market's columns, 2026-12-17)
OTHER_ASSETS = "macro and other markets"
HORIZONS = ["within a day", "days", "weeks", "months"]
METHODS = ["one rule", "several rules combined", "a statistical model", "a learned model"]
FORMS = ["breakout", "failed breakout", "support and resistance", "divergence"]
METHOD_RANK = {"none": 0, "one rule": 1, "several rules combined": 2, "a statistical model": 3}
BAR_HOURS = {"1d": 24, "4h": 4, "1h": 1}
FIELDS = ["information", "source_of_return", "compared_with", "horizon", "method", "signal_form", "hold_hours"]


@functools.lru_cache(maxsize=1)
def load_classing(path=CLASSING):
    with open(path) as f:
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


def class_idea(config, bar_hours, classing=None, with_detector=True):
    """The idea's answers as sets (the census's form): information, sources, forms, method, compared, horizon,
    hold_hours, and `unclassed` (the classes with no classing row)."""
    classing = load_classing() if classing is None else classing
    parts = [(u, True) for v in (config.get("strategies", {}).get("regimes") or {}).values() if v
             for u in v.get("components", [])]
    if with_detector:
        parts += [(u, False) for u in (config.get("regime_detector") or {}).get("components", [])
                  if u.get("id") not in REGIME_IDS]
    info, sources, forms, ranks, reading, unclassed = set(), set(), set(), [], 0, []
    for u, in_strategy in parts:
        row = classing.get(u["class"].split(".")[-1])
        if row is None:
            unclassed.append(u["class"].split(".")[-1])
            continue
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
                compared=COMPARED[1] if OTHER_ASSETS in info else COMPARED[0], horizon=horizon_of(hold), hold_hours=hold,
                unclassed=sorted(set(unclassed)))


def ordered(values, order):
    return " + ".join(v for v in order if v in values) or "none"


def category(config, bar):
    """An idea's category record (common/idea_category_record.md): each question's value, as one string (questions 1
    and 2 and the signal's form: the exclusive combination, "price + calendar"). A component with no classing row
    makes every question read "unclassed component" (visible, not refused), and names its class."""
    c = class_idea(config, BAR_HOURS[bar])
    if c["unclassed"]:
        rec = {k: UNCLASSED for k in FIELDS[:-1]}
        return {**rec, "hold_hours": c["hold_hours"], "unclassed": c["unclassed"], "classing": CLASSING.name}
    return {"information": ordered(c["information"], INFORMATION),
            "source_of_return": ordered(c["sources"], SOURCES + [NO_SOURCE]),
            "compared_with": c["compared"], "horizon": c["horizon"], "method": c["method"],
            "signal_form": ordered(c["forms"], FORMS) if c["forms"] else "",
            "hold_hours": c["hold_hours"], "classing": CLASSING.name}


def bar_of(plan_id):
    """An idea's bar from its plan id (`..._1d`, `_4h`, `_1h`)."""
    return plan_id.rsplit("_", 1)[-1]


def category_file(config_path):
    """Where a plan's category record lives: `<id>_category.json` beside `<id>_config.json`."""
    p = Path(config_path)
    return p.with_name(p.name[: -len("_config.json")] + "_category.json")


def write_category(config_path):
    """Writes the plan's category record beside its config (step 3's code calls it); returns it."""
    from lib import write_atomic
    p = Path(config_path)
    rec = category(json.loads(p.read_text()), bar_of(p.name[: -len("_config.json")]))
    write_atomic(category_file(p), json.dumps(rec, indent=1) + "\n")
    return rec


def read_category(config_path):
    """A plan's category: its record when written, else computed from its config (an idea tested before: the earlier
    runs' files are not rewritten); None without a config."""
    p = Path(config_path)
    f = category_file(p)
    if f.exists():
        return json.loads(f.read_text())
    if not p.exists():
        return None
    return category(json.loads(p.read_text()), bar_of(p.name[: -len("_config.json")]))


if __name__ == "__main__":
    import pinned  # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    print(json.dumps(category(json.loads(Path(sys.argv[1]).read_text()), sys.argv[2]), indent=1))
