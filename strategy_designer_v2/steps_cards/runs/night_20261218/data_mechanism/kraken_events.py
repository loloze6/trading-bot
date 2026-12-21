"""Stage (d), candidate #42: scheduled events on the venue, Kraken's status page (record:
runs/NIGHT_20261218_DATA_MECHANISM_RUN.md).

History: `status.kraken.com/history.json?page=N` (three months a page, back to the page's first event), every incident;
the scheduled ones (the status page's "[Scheduled]" events: maintenance, upgrades, forks, migrations) whose name names
one of the 24 live coins by its ticker in brackets, e.g. "(ETH)". For each, its detail (`/incidents/<code>.json`): when
it was announced (`created_at`), when it was planned (`scheduled_for`), its updates.
Point in time, the checks fixed before reading: (1) announced before it was planned to start (lead time > 0);
(2) rescheduled after the announcement: more than one update of status "scheduled" (the planned time read today may
then be a later revision than the one announced first: a backtest must read the planned time as it stood at each
update, not today's). Counts per coin and per kind (maintenance of deposits/withdrawals or funding; a network upgrade,
fork or migration).

  python3 -I .../kraken_events.py      -> kraken_events.json   (public endpoints, no key)
Why this cannot leak: it reads published notices with their own times; no decision reads it.
"""
import collections
import json
import re
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOT = HERE.parents[4] / "trading-bot"
COINS = [c[:-3] for c in json.loads((BOT / "portfolios/v8_24coins/portfolio.json").read_text())["coins"]]
NETWORK = re.compile(r"upgrade|fork|migration|hard|network|token swap|rebrand|redenomination|mainnet", re.I)


def get(url):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Python-urllib/3"}),
                                        timeout=60) as r:
                return json.load(r)
        except Exception:
            time.sleep(3 * (k + 1))
    return None


def main():
    found, page, total = [], 0, 0
    while True:
        d = get(f"https://status.kraken.com/history.json?page={page}")
        if not d or not d.get("months"):
            break
        n = 0
        for m in d["months"]:
            for i in m["incidents"]:
                n += 1
                name = i["name"]
                coins = [c for c in COINS if f"({c})" in name or (c == "BTC" and "(XBT)" in name)]
                if i.get("impact") == "maintenance" and coins:
                    found.append({"code": i["code"], "name": name, "coins": coins})
        total += n
        if n == 0 and page > 5:
            break
        start = d.get("start_time", "")
        if start and start < "2016-01-01":
            break
        page += 1
        time.sleep(0.3)
    rows = []
    for f in found:
        x = get(f"https://status.kraken.com/incidents/{f['code']}.json")
        if not x:
            continue
        inc = x.get("incident", x)
        ups = inc.get("incident_updates", [])
        sched = [u for u in ups if u.get("status") == "scheduled"]
        lead_h = None
        if inc.get("scheduled_for") and inc.get("created_at"):
            import datetime as dt
            a = dt.datetime.fromisoformat(inc["created_at"].replace("Z", "+00:00"))
            b = dt.datetime.fromisoformat(inc["scheduled_for"].replace("Z", "+00:00"))
            lead_h = (b - a).total_seconds() / 3600
        rows.append({**f, "created_at": inc.get("created_at"), "scheduled_for": inc.get("scheduled_for"),
                     "lead_hours": lead_h, "scheduled_updates": len(sched),
                     "network": bool(NETWORK.search(f["name"]))})
        time.sleep(0.2)
    leads = sorted(r["lead_hours"] for r in rows if r["lead_hours"] is not None)
    res = {"pages": page + 1, "incidents_read": total, "scheduled_on_our_coins": len(rows),
           "network_events": sum(r["network"] for r in rows),
           "first": min((r["created_at"] or "9") for r in rows) if rows else None,
           "lead_hours_p10_median_p90": [leads[len(leads) // 10], leads[len(leads) // 2], leads[9 * len(leads) // 10]] if leads else None,
           "announced_after_planned_start": sum(1 for x in leads if x <= 0),
           "rescheduled_after_announcement": sum(1 for r in rows if r["scheduled_updates"] > 1),
           "by_coin": dict(collections.Counter(c for r in rows for c in r["coins"]).most_common()),
           "network_by_coin": dict(collections.Counter(c for r in rows if r["network"] for c in r["coins"]).most_common()),
           "events": rows}
    print({k: v for k, v in res.items() if k != "events"})
    (HERE / "kraken_events.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
