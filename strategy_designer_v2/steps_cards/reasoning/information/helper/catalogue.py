"""information (card: ../card.md; notion E, common/information.md): the catalogue of what a strategy can read, by kind,
coin and history.

  VENV_PYTHON strategy_designer_v2/steps_cards/reasoning/information/helper/catalogue.py [--data DIR] [--out DIR]

Reads, read only: every .csv under the data folder (default trading-bot/local_data/, the engine's loader,
data/data_manager.py), common/data_available.md's column table and the card's own, common/idea_category_components.csv,
the workflow's venue (04_backtest/helper/run_backtest.py, VENUE) and what it drops (backtest/venue_resolver.resolve),
the two lines that say whether a strategy reads other assets, common/information.md's table of what the live bot reads.
Writes catalogue.json and catalogue.md.

Why this cannot leak: it reads which columns hold values and their first and last dates; no strategy's decision reads it.
"""
import argparse, ast, csv, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FUNC = HERE.parent
STEPS = FUNC.parents[1]
REPO = STEPS.parents[1]
BOT = REPO / "trading-bot"
sys.path.insert(0, str(STEPS / "common"))

DATA = BOT / "local_data"
QUOTES = ("USDT", "USD")                         # the quotes a symbol ends with, the longer first
FEEDS = {"funding": "funding_rate", "fear_greed": "fear_greed"}   # a name part -> the engine's feed (feed_registry.py)
CHOOSE = ("2016-01-01", "2021-12-31")            # data_use.md, section 2: the choose (explore) part
OTHER_ASSETS_LINES = [                            # (file, text): the lines that say a strategy reads one coin only
    (BOT / "core" / "launcher.py", "Wire and run a single-symbol backtest"),
    (STEPS / "common" / "idea_definition.md", "is about one coin at a time"),
]
OTHER = "macro and other markets"


def md_table(path, heading):
    import target_box
    return target_box.md_table(path, heading)


def column_classes():
    """Column -> kind: data_available.md's table, then the card's table for the columns it does not class yet."""
    out = {}
    for path, heading in ((STEPS / "common" / "data_available.md", "## The information the data provides"),
                          (FUNC / "card.md", "**The columns `data_available.md` does not class yet**")):
        for row in md_table(path, heading):
            out.setdefault(row[0], row[1])
    return out


def components():
    """Kind -> the components that read it (idea_category_components.csv: information, information_by_setting)."""
    out = {}
    with open(STEPS / "common" / "idea_category_components.csv") as f:
        for r in csv.DictReader(f):
            kinds = {k.strip() for k in r["information"].split("+") if k.strip()}
            for part in filter(None, r["information_by_setting"].split(",")):
                kinds |= {k.strip() for k in part.split(":", 1)[1].split("+") if k.strip()}
            for k in kinds:
                out.setdefault(k, []).append(r["component"])
    return {k: sorted(v) for k, v in out.items()}


def live_sources():
    """Kind -> what the live bot reads of it (common/information.md, "What the live bot reads"); a kind not there: no."""
    return {r[0]: {"live": "yes", "source": r[1], "bar": r[2], "known_after_close": r[3]}
            for r in md_table(STEPS / "common" / "information.md", "## What the live bot reads")}


def workflow_venue():
    """The workflow's (exchange, the feeds it drops): run_backtest.py's VENUE, resolved by the engine's own resolver."""
    tree = ast.parse((STEPS / "04_backtest" / "helper" / "run_backtest.py").read_text())
    venue = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                 and any(getattr(t, "id", None) == "VENUE" for t in n.targets))
    # The engine's resolver, loaded from its file: another helper's `backtest` module (live_preparation/coin_choice)
    # can hold the name in the same process (common/portfolio_book.py), so the package is not imported by name.
    import importlib.util
    spec = importlib.util.spec_from_file_location("engine_venue_resolver", BOT / "backtest" / "venue_resolver.py")
    venue_resolver = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(venue_resolver)
    r = venue_resolver.resolve(*venue) or {}
    return r.get("exchange", venue[0]), r.get("drop_feeds", [])


def other_assets():
    """Whether a strategy can read other assets at the same time: no while both lines say one coin; else unknown."""
    lines = []
    for path, text in OTHER_ASSETS_LINES:
        n = next((i for i, l in enumerate(path.read_text().splitlines(), 1) if text in l), None) if path.exists() else None
        lines.append({"file": str(path.relative_to(REPO)), "line": n, "text": text})
    found = all(x["line"] for x in lines)
    return {"kind": OTHER, "coin": "all", "available": "no" if found else "unknown",
            "read_by_the_workflow": "no" if found else "unknown", "lines": lines,
            "why": "the engine runs one symbol per backtest and an idea is about one coin" if found
                   else "a line that said one coin only is gone: read the engine again"}


def name_parts(path):
    """(coin, venue, feed, bar) from a file's name (rule 2 of the card)."""
    parts = path.stem.split("_")
    feed = next((FEEDS[k] for k in FEEDS if k in path.stem), "ohlcv")
    bar = {"daily": "1d"}.get(parts[-1], parts[-1])
    if feed == "fear_greed":
        return "all", None, feed, bar
    venue, symbol = (parts[0], parts[1]) if parts[0].islower() else ("binance", parts[0])
    coin = next((symbol[:-len(q)] for q in QUOTES if symbol.endswith(q) and len(symbol) > len(q)), symbol)
    return coin, venue, feed, bar


def read_file(path, classes):
    """{kind: (from, to)} for the kinds whose columns hold a value; the unclassed columns with values."""
    import pandas as pd
    d = pd.read_csv(path, low_memory=False)
    day = d["timestamp"].astype(str).str[:10] if "timestamp" in d.columns else None
    kinds, unclassed = {}, []
    for c in d.columns:
        v = d[c]
        if not v.notna().any() or (v.fillna(0) == 0).all():
            continue
        if c not in classes:
            unclassed.append(c)
            continue
        if day is None:
            continue
        days = day[v.notna()]
        lo, hi = kinds.get(classes[c], (None, None))
        kinds[classes[c]] = (min(filter(None, (lo, days.min()))), max(filter(None, (hi, days.max()))))
    return kinds, unclassed


def build(data=DATA):
    import idea_category as IC
    data = Path(data)
    classes, comps, live = column_classes(), components(), live_sources()
    exchange, dropped = workflow_venue()
    files, not_data, by = [], [], {}
    for p in sorted(data.rglob("*")):
        if p.is_dir():
            continue
        rel = str(p.relative_to(data))
        if p.suffix != ".csv":
            not_data.append(rel)
            continue
        coin, venue, feed, bar = name_parts(p)
        kinds, unclassed = read_file(p, classes)
        read = (venue in (None, exchange)) and feed not in dropped
        why = ("yes" if read else f"no: the feed {feed} is dropped on {exchange} (backtest/venue_resolver.py, drop_feeds)"
               if feed in dropped else f"no: venue {venue}, the workflow reads {exchange} (run_backtest.py, VENUE)")
        files.append({"file": rel, "coin": coin, "venue": venue, "feed": feed, "bar": bar,
                      "kinds": sorted(kinds), "unclassed": unclassed, "read_by_the_workflow": why})
        for k, (lo, hi) in kinds.items():
            by.setdefault((k, coin), []).append({"file": rel, "venue": venue, "bar": bar, "from": lo, "to": hi,
                                                 "read": why == "yes", "why": why})
    coins = sorted({f["coin"] for f in files})
    price_span = {c: (min(s["from"] for s in by[("price", c)]), max(s["to"] for s in by[("price", c)]))
                  for c in coins if ("price", c) in by}
    rows = []
    for k in [x for x in IC.INFORMATION if x != OTHER]:
        for c in coins:
            src = by.get((k, c), [])
            if c == "all" and not src:
                continue
            read = [s for s in src if s["read"]]
            row = {"kind": k, "coin": c, "available": "yes" if src else "no",
                   "from": min((s["from"] for s in src), default=None), "to": max((s["to"] for s in src), default=None),
                   "bar": sorted({s["bar"] for s in src}),
                   "source": [{x: s[x] for x in ("file", "venue", "bar", "from", "to")} for s in src],
                   "read_by_the_workflow": "yes" if read else ("no" if not src else src[0]["why"]),
                   "readable": len(comps.get(k, [])), "live": live.get(k, {"live": "no"}), "request": None}
            if not read and c in price_span:
                row["request"] = {"from": max(CHOOSE[0], price_span[c][0]), "to": price_span[c][1],
                                  "covers_choose_part": price_span[c][0] <= CHOOSE[1] and price_span[c][1] >= CHOOSE[0]}
            rows.append(row)
    return {"data": str(data.relative_to(REPO)) if data.is_relative_to(REPO) else data.name,
            "workflow_venue": {"exchange": exchange, "drop_feeds": dropped},
            "counts": {"files": len(files), "coins": len([c for c in coins if c != "all"]),
                       "files_per_kind": {k: sum(k in f["kinds"] for f in files) for k in IC.INFORMATION},
                       "not_data": len(not_data)},
            "rows": rows, "other_assets": other_assets(), "components": comps, "live": live,
            "files": files, "not_data": not_data}


def summary(cat):
    """Per kind: the coins available, read by the workflow, and the earliest day."""
    out = {}
    for r in cat["rows"]:
        s = out.setdefault(r["kind"], {"available": [], "read": [], "from": None, "bar": []})
        if r["available"] == "yes":
            s["available"].append(r["coin"])
            s["bar"] = sorted(set(s["bar"]) | set(r["bar"]))
            s["from"] = min(filter(None, (s["from"], r["from"])))
        if r["read_by_the_workflow"] == "yes":
            s["read"].append(r["coin"])
    return out


def markdown(cat):
    s = summary(cat)
    L = ["# Information catalogue: what a strategy can read", "",
         "(Written by `helper/catalogue.py` from the disk; card: `card.md`. Do not edit by hand.)", "",
         f"Data: `{cat['data']}`, {cat['counts']['files']} csv files, {cat['counts']['coins']} coins. "
         f"The workflow's venue: {cat['workflow_venue']['exchange']}, feeds dropped: "
         f"{', '.join(cat['workflow_venue']['drop_feeds']) or 'none'}.", "",
         "## By kind", "", "| Kind | Coins on disk | Read by the workflow | From | Bars on disk | Files | Components that read it | "
         "Live (source, bar, known after the close) |", "|---|---|---|---|---|---|---|---|"]
    for k, v in s.items():
        lv = cat["live"].get(k)
        L.append(f"| {k} | {len(v['available'])} | {len(v['read'])} | {v['from'] or '-'} | {', '.join(v['bar']) or '-'} | "
                 f"{cat['counts']['files_per_kind'][k]} | {len(cat['components'].get(k, []))} | "
                 + (f"yes: {lv['source']}, {lv['bar']}, {lv['known_after_close']}" if lv else "no") + " |")
    o = cat["other_assets"]
    L += [f"| {o['kind']} (other assets at the same time) | - | {o['read_by_the_workflow']} | - | - | - | "
          f"{len(cat['components'].get(o['kind'], []))} | no |", "",
          f"**Other assets at the same time: {o['available']}** ({o['why']}): " +
          "; ".join(f"`{x['file']}:{x['line']}` \"{x['text']}\"" for x in o["lines"]) + ".", "",
          "## Kinds on disk beyond price, volume and calendar", "", "| Kind | Coin | From | To | Bar | Source (venue) | Read by the workflow |",
          "|---|---|---|---|---|---|---|"]
    for r in cat["rows"]:
        if r["available"] == "yes" and r["kind"] not in ("price", "volume", "calendar"):
            L.append(f"| {r['kind']} | {r['coin']} | {r['from']} | {r['to']} | {', '.join(r['bar'])} | " +
                     ", ".join(f"`{x['file']}` ({x['venue']})" for x in r["source"]) + f" | {r['read_by_the_workflow']} |")
    L += ["", "## Every coin: price (and volume, calendar) as read by the workflow", "",
          "| Coin | Price from | Price to | Bars | Volume | Calendar | Price read by the workflow |", "|---|---|---|---|---|---|---|"]
    idx = {(r["kind"], r["coin"]): r for r in cat["rows"]}
    for c in sorted({r["coin"] for r in cat["rows"] if r["coin"] != "all"}):
        p, v, cal = idx[("price", c)], idx[("volume", c)], idx[("calendar", c)]
        L.append(f"| {c} | {p['from'] or '-'} | {p['to'] or '-'} | {', '.join(p['bar']) or '-'} | {v['available']} | "
                 f"{cal['available']} | {p['read_by_the_workflow']} |")
    req = [r for r in cat["rows"] if r["request"]]
    need = {r["coin"]: r["request"] for r in req}
    choose = sorted(c for c, q in need.items() if q["covers_choose_part"])
    L += ["", "## Information requests: the history a missing kind would need", "",
          f"A kind not read by the workflow for a coin would need its history over the choose part "
          f"({CHOOSE[0]} to {CHOOSE[1]}, `data_use.md`) and after: from the later of {CHOOSE[0]} and the coin's first "
          f"price day, to its last price day. Only coins with price days in the choose part can serve it.", "",
          "| Kind | Coins lacking it | Of them, with price days in the choose part |", "|---|---|---|"]
    for k in s:
        rk = [r for r in req if r["kind"] == k]
        if rk:
            L.append(f"| {k} | {len(rk)} | {sum(r['request']['covers_choose_part'] for r in rk)} |")
    L += ["", f"The need per coin (the same for every missing kind), for the {len(choose)} coins with price days in "
          "the choose part:", "", "| Coin | Needed from | To |", "|---|---|---|"]
    L += [f"| {c} | {need[c]['from']} | {need[c]['to']} |" for c in choose]
    un = sorted({u for f in cat["files"] for u in f["unclassed"]})
    L += ["", f"Unclassed columns with values: {', '.join(un) or 'none'}. "
          f"Files that are not data: {', '.join(cat['not_data']) or 'none'}.", ""]
    return "\n".join(L)


def to_json(cat):
    """The catalogue as json, one row (and one file) per line, so a rerun's diff reads row by row."""
    d = lambda x: json.dumps(x, sort_keys=True)
    parts = [f' "{k}": [\n' + ",\n".join("  " + d(x) for x in cat[k]) + "\n ]" if k in ("rows", "files")
             else f' "{k}": {d(cat[k])}' for k in sorted(cat)]
    return "{\n" + ",\n".join(parts) + "\n}\n"


def write(cat, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "catalogue.json").write_text(to_json(cat))
    (out / "catalogue.md").write_text(markdown(cat))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--data", default=str(DATA))
    ap.add_argument("--out", default=str(FUNC))
    a = ap.parse_args(argv)
    cat = build(a.data)
    write(cat, a.out)
    s = summary(cat)
    for k, v in s.items():
        print(f"{k}: {len(v['available'])} coins on disk, {len(v['read'])} read by the workflow, from {v['from']}")
    print(f"other assets at the same time: {cat['other_assets']['available']}")


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    main()
