#!/usr/bin/env python3
"""`status`: what the bot is doing, in one screen (live_preparation/04_hosting.md, D8). READ ONLY: it changes nothing.

Type `status` over SSH; send its whole output to Claude for the daily check. Python's standard library only (the
host's own python3), so it works even when the bot's environment is broken.

Settings (the defaults are the host's; the others exist so it can be tested off the host):
  RUN_ENV    /etc/trading-bot/run.env         RUN_NAME, PORTFOLIO, MODE
  BOT_DIR    /opt/trading-bot/trading-bot
  STATE_DIR  /var/lib/trading-bot             last_signal: the alert's last request (healthcheck.sh)
  UNIT       trading-bot                      the service's name
  STATUS_NO_SYSTEMD=1                         do not read systemd (off the host)
  LOG_FILE   BOT_DIR/logs/portfolio_MODE.log  the bot's own log (warnings and errors)
"""
import csv
import datetime as dt
import json
import os
import shutil
import subprocess
from pathlib import Path

ENV = os.environ
RUN_ENV = Path(ENV.get("RUN_ENV", "/etc/trading-bot/run.env"))
BOT_DIR = Path(ENV.get("BOT_DIR", "/opt/trading-bot/trading-bot"))
STATE_DIR = Path(ENV.get("STATE_DIR", "/var/lib/trading-bot"))
UNIT = ENV.get("UNIT", "trading-bot")


def line(name, value):
    print(f"{name:<18} {value}")


def settings():
    """RUN_NAME, PORTFOLIO, MODE: from run.env, else from the environment."""
    found = {k: ENV.get(k, "") for k in ("RUN_NAME", "PORTFOLIO", "MODE")}
    if RUN_ENV.is_file():
        for raw in RUN_ENV.read_text(encoding="utf-8").splitlines():
            key, sep, value = raw.partition("=")
            if sep and key.strip() in found:
                found[key.strip()] = value.strip()
    return found


def service():
    if ENV.get("STATUS_NO_SYSTEMD") == "1" or not shutil.which("systemctl"):
        line("Service", "(systemd not read)")
        return
    state = subprocess.run(["systemctl", "is-active", UNIT], capture_output=True, text=True).stdout.strip()
    shown = subprocess.run(["systemctl", "show", UNIT, "-p", "ActiveEnterTimestamp", "-p", "NRestarts", "-p", "Result"],
                           capture_output=True, text=True).stdout
    p = dict(x.split("=", 1) for x in shown.splitlines() if "=" in x)
    result = f" (result: {p['Result']})" if p.get("Result") else ""
    line("Service", f"{UNIT}: {state or 'unknown'}{result}")
    line("Active since", p.get("ActiveEnterTimestamp") or "n/a")
    line("Restarts", f"{p.get('NRestarts', 'n/a')} automatic restarts after a failure, since the last start by hand or at boot")


def records(run_dir):
    """The current session's cycles, from account.csv and coins.csv (live/portfolio_paper.py)."""
    if not run_dir.is_dir():
        line("Run folder", f"not found: {run_dir} (the bot has not started this run)")
        return
    sessions = sorted(p for p in run_dir.glob("session_*") if p.is_dir())
    if not sessions or not (sessions[-1] / "account.csv").is_file():
        name = f"{sessions[-1].name}: " if sessions else ""
        line("Session", f"{name}no cycle recorded yet (the warm-up takes about 17 minutes)")
        return
    s = sessions[-1]
    t = dt.datetime.fromisoformat
    rows = list(csv.DictReader(open(s / "account.csv", newline="", encoding="utf-8")))
    hourly = [r for r in rows if t(r["hour"]).minute == 0 and t(r["hour"]).second == 0]  # the stop's row: not a cycle
    try:
        launched = json.loads((s / "session.json").read_text(encoding="utf-8"))["launched_utc"]
    except (OSError, ValueError, KeyError):
        launched = "?"
    line("Session", f"{s.name}, launched {launched} UTC")
    if not hourly:
        line("Last cycle", "none yet")
        return
    last = hourly[-1]
    h, d = t(last["hour"]), t(last["decided_utc"])
    mins = int((dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) - d).total_seconds() // 60)
    line("Last cycle", f"hour {h:%Y-%m-%d %H:%M}, decided {(d - h).total_seconds():.0f} s after the hour, "
                       f"{mins // 60} h {mins % 60:02d} min ago")
    have = {t(r["hour"]) for r in hourly}
    first = min(have)
    expected = (first + dt.timedelta(hours=i) for i in range(int((h - first).total_seconds() // 3600) + 1))
    missing = [x for x in expected if x not in have]
    shown = ": " + ", ".join(f"{m:%d %H:%M}" for m in missing[:12]) + (" ..." if len(missing) > 12 else "") if missing else ""
    line("Cycles", f"{len(hourly)} in this session (hours missing since the first one: {len(missing)}{shown})")
    line("Account total", f"{float(last['total']):.2f}")
    late = [r for r in hourly[1:] if (t(r["decided_utc"]) - t(r["hour"])).total_seconds() > 60]
    line("Late cycles", f"{len(late)} decided more than 60 s after their hour (the first cycle after a start is not counted)")
    if (s / "coins.csv").is_file():
        now = [r for r in csv.DictReader(open(s / "coins.csv", newline="", encoding="utf-8")) if r["hour"] == last["hour"]]
        not_zero = sum(1 for r in now if float(r["order"] or 0) != 0)
        sent = sum(1 for r in now if r["sent"] == "True")
        line("Last orders", f"{len(now)} coins, {not_zero} orders not zero, {sent} sent")


def alerts(run_dir):
    """alerts.json (the bot, every hour and at the stop): the reasons behind the alerts broken and high exposure."""
    path = run_dir / "alerts.json"
    if not path.is_file():
        line("Alerts", "(no alerts.json yet)")
        return
    doc = json.loads(path.read_text(encoding="utf-8"))
    for key, name in (("broken", "Broken"), ("high_exposure", "High exposure")):
        line(name, "; ".join(doc.get(key) or []) or f"none (at {doc.get('hour')})")
    proof = run_dir / "alerts_proof.json"
    if not proof.is_file():
        line("Replay proof", "never run yet (every day at 00:20 UTC: trading-bot-proof.timer)")
        return
    p = json.loads(proof.read_text(encoding="utf-8"))
    n = p.get("differs_count", 0)
    verdict = p["error"] if p.get("error") else f"{n} records DIFFER (broken)" if n else "identical"
    line("Replay proof", f"{p.get('checked_utc', '?')[:16]} UTC: {p.get('identical')} of {p.get('records')} records "
                         f"identical; {verdict}; sessions {', '.join(p.get('sessions') or []) or 'none changed'}")


def errors(log_file):
    if not log_file.is_file():
        line("Errors today", f"0 (no log file yet: {log_file})")
        return
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    found = [x for x in log_file.read_text(encoding="utf-8", errors="replace").splitlines()
             if x.startswith(today) and " - ERROR - " in x]
    line("Errors today", f"{len(found)} in {log_file}")
    for x in found[-3:]:
        print(" " * 19 + x[:200])


def host():
    signal = STATE_DIR / "last_signal"
    try:
        ts = int(signal.read_text().strip())
        ago = int((dt.datetime.now(dt.timezone.utc).timestamp() - ts) // 60)
        line("Last alert signal", f"{dt.datetime.fromtimestamp(ts, dt.timezone.utc):%Y-%m-%d %H:%M:%S} UTC ({ago} min ago)")
    except (OSError, ValueError):
        line("Last alert signal", "never (no signal sent yet)")
    disk = shutil.disk_usage("/")
    line("Disk used", f"{disk.used / 1e9:.1f} GB of {disk.total / 1e9:.1f} GB ({100 * disk.used / (disk.used + disk.free):.0f} %)")
    mem = dict(x.split(":", 1) for x in Path("/proc/meminfo").read_text().splitlines() if ":" in x)
    total, avail = (int(mem[k].split()[0]) // 1024 for k in ("MemTotal", "MemAvailable"))
    line("Memory used", f"{total - avail} MB of {total} MB")
    line("Reboot needed", "YES: a security update asks for a reboot (do it at a time you choose)"
         if Path("/var/run/reboot-required").exists() else "no")


def main():
    now = dt.datetime.now(dt.timezone.utc)
    paris = now.astimezone(dt.timezone(dt.timedelta(hours=1)))  # display only; the files are UTC
    try:
        from zoneinfo import ZoneInfo
        paris = now.astimezone(ZoneInfo("Europe/Paris"))
    except Exception:
        pass
    print(f"=== STATUS {now:%Y-%m-%d %H:%M:%S} UTC ({paris:%H:%M} Paris) ===")
    run = settings()
    service()
    line("Run", f"{run['RUN_NAME'] or '?'} (mode {run['MODE'] or '?'}, portfolio {run['PORTFOLIO'] or '?'})")
    run_dir = BOT_DIR / "live_runs" / run["RUN_NAME"]
    records(run_dir)
    alerts(run_dir)
    errors(Path(ENV.get("LOG_FILE", BOT_DIR / "logs" / f"portfolio_{run['MODE'] or 'paper'}.log")))
    host()
    summary = run_dir / "summary.md"
    if run["RUN_NAME"] and summary.is_file():
        print(f"\n--- {summary} ---")
        print(summary.read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    main()
