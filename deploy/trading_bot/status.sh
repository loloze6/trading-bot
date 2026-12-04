#!/usr/bin/env bash
#
# `status`: what the bot is doing, in one screen (live_preparation/04_hosting.md, D8). READ ONLY: it changes nothing.
# Type `status` over SSH. Send its whole output to Claude for the daily check.
#
# Settings (defaults are the host's; the others exist so it can be tested off the host):
#   RUN_ENV      /etc/trading-bot/run.env            RUN_NAME, PORTFOLIO, MODE
#   BOT_DIR      /opt/trading-bot/trading-bot
#   STATE_DIR    /var/lib/trading-bot                 holds last_signal (the alert's last request)
#   UNIT         trading-bot                          the service's name
#   STATUS_NO_SYSTEMD=1                               skip systemctl (off the host)
#   LOG_FILE     $BOT_DIR/logs/portfolio_<mode>.log   the bot's own log (warnings and errors)
set -uo pipefail

RUN_ENV="${RUN_ENV:-/etc/trading-bot/run.env}"
BOT_DIR="${BOT_DIR:-/opt/trading-bot/trading-bot}"
STATE_DIR="${STATE_DIR:-/var/lib/trading-bot}"
UNIT="${UNIT:-trading-bot}"

RUN_NAME="${RUN_NAME:-}"; PORTFOLIO="${PORTFOLIO:-}"; MODE="${MODE:-}"
if [ -r "$RUN_ENV" ]; then
    while IFS='=' read -r k v; do
        case "$k" in
            RUN_NAME) RUN_NAME="$v" ;;
            PORTFOLIO) PORTFOLIO="$v" ;;
            MODE) MODE="$v" ;;
            *) ;;
        esac
    done < <(grep -E '^(RUN_NAME|PORTFOLIO|MODE)=' "$RUN_ENV")
fi
LOG_FILE="${LOG_FILE:-$BOT_DIR/logs/portfolio_${MODE:-paper}.log}"
RUN_DIR="$BOT_DIR/live_runs/$RUN_NAME"

line() { printf '%-18s %s\n' "$1" "$2"; }

echo "=== STATUS $(date -u '+%Y-%m-%d %H:%M:%S') UTC ($(TZ=Europe/Paris date '+%H:%M') Paris) ==="

# --- the service ---------------------------------------------------------------------------------------------------
if [ "${STATUS_NO_SYSTEMD:-}" = 1 ] || ! command -v systemctl >/dev/null 2>&1; then
    line "Service" "(systemd not read)"
else
    state="$(systemctl is-active "$UNIT" 2>/dev/null || true)"
    show="$(systemctl show "$UNIT" -p ActiveEnterTimestamp -p NRestarts -p Result 2>/dev/null || true)"
    since="$(printf '%s\n' "$show" | sed -n 's/^ActiveEnterTimestamp=//p')"
    restarts="$(printf '%s\n' "$show" | sed -n 's/^NRestarts=//p')"
    result="$(printf '%s\n' "$show" | sed -n 's/^Result=//p')"
    line "Service" "$UNIT: ${state:-unknown}${result:+ (result: $result)}"
    line "Active since" "${since:-n/a}"
    line "Restarts" "${restarts:-n/a} since the service was last started by hand or at boot (automatic restarts after a failure)"
fi
line "Run" "${RUN_NAME:-?} (mode ${MODE:-?}, portfolio ${PORTFOLIO:-?})"

# --- the run's records ---------------------------------------------------------------------------------------------
if [ ! -d "$RUN_DIR" ]; then
    line "Run folder" "not found: $RUN_DIR (the bot has not started this run)"
else
    session="$(find "$RUN_DIR" -maxdepth 1 -type d -name 'session_*' | sort | tail -n 1)"
    if [ -z "$session" ] || [ ! -f "$session/account.csv" ]; then
        line "Session" "${session:+$(basename "$session"): }no cycle recorded yet (the warm-up takes about 17 minutes)"
    else
        python3 - "$session" <<'PY'
import csv, datetime as dt, json, sys
from pathlib import Path
s = Path(sys.argv[1])
def t(x): return dt.datetime.fromisoformat(x)
rows = [r for r in csv.DictReader(open(s / "account.csv", newline="", encoding="utf-8"))]
# the stop's own closing row is not an hourly cycle: its hour is the clock time, not a whole hour
hourly = [r for r in rows if t(r["hour"]).minute == 0 and t(r["hour"]).second == 0]
launched = ""
try:
    launched = json.loads((s / "session.json").read_text())["launched_utc"]
except Exception:
    pass
print(f"{'Session':<18} {s.name}, launched {launched or '?'} UTC")
if not hourly:
    print(f"{'Last cycle':<18} none yet")
    sys.exit(0)
last = hourly[-1]
h, d = t(last["hour"]), t(last["decided_utc"])
now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)
age = now - d
mins = int(age.total_seconds() // 60)
print(f"{'Last cycle':<18} hour {h:%Y-%m-%d %H:%M}, decided {(d - h).total_seconds():.0f} s after the hour, {mins // 60} h {mins % 60:02d} min ago")
have = {t(r["hour"]) for r in hourly}
first = min(have)
expected = int((h - first).total_seconds() // 3600) + 1
missing = sorted(x for x in (first + dt.timedelta(hours=i) for i in range(expected)) if x not in have)
print(f"{'Cycles':<18} {len(hourly)} in this session (hours missing since the first one: {len(missing)}"
      + (": " + ", ".join(f"{m:%d %H:%M}" for m in missing[:12]) + (" ..." if len(missing) > 12 else "") if missing else "") + ")")
print(f"{'Account total':<18} {float(last['total']):.2f}")
late = [r for r in hourly[1:] if (t(r["decided_utc"]) - t(r["hour"])).total_seconds() > 60]
print(f"{'Late cycles':<18} {len(late)} decided more than 60 s after their hour (the first cycle after a start is not counted)")
coins = s / "coins.csv"
if coins.exists():
    c = list(csv.DictReader(open(coins, newline="", encoding="utf-8")))
    n = [r for r in c if r["hour"] == last["hour"]]
    nz = sum(1 for r in n if float(r["order"] or 0) != 0)
    sent = sum(1 for r in n if r["sent"] == "True")
    print(f"{'Last orders':<18} {len(n)} coins, {nz} orders not zero, {sent} sent")
PY
    fi
fi

# --- errors, the alert, the host -----------------------------------------------------------------------------------
today="$(date -u +%Y-%m-%d)"
if [ -f "$LOG_FILE" ]; then
    n="$(grep -c "^$today .* - ERROR - " "$LOG_FILE" || true)"
    line "Errors today" "$n in $LOG_FILE"
    if [ "${n:-0}" -gt 0 ]; then
        grep "^$today .* - ERROR - " "$LOG_FILE" | tail -n 3 | cut -c1-200 | sed 's/^/                   /'
    fi
else
    line "Errors today" "0 (no log file yet: $LOG_FILE)"
fi

if [ -r "$STATE_DIR/last_signal" ]; then
    ts="$(cat "$STATE_DIR/last_signal")"
    ago=$(( ($(date +%s) - ts) / 60 ))
    line "Last alert signal" "$(date -u -d "@$ts" '+%Y-%m-%d %H:%M:%S') UTC (${ago} min ago)"
else
    line "Last alert signal" "never (no signal sent yet)"
fi

line "Disk used" "$(df -h --output=used,size,pcent / | tail -n 1 | awk '{print $1 " of " $2 " (" $3 ")"}')"
line "Memory used" "$(free -m | awk '/^Mem:/ {print $3 " MB of " $2 " MB"}')"
if [ -e /var/run/reboot-required ]; then
    line "Reboot needed" "YES: a security update asks for a reboot (do it at a time you choose)"
else
    line "Reboot needed" "no"
fi

# --- the run's own summary -----------------------------------------------------------------------------------------
echo
if [ -f "$RUN_DIR/summary.md" ]; then
    echo "--- $RUN_DIR/summary.md ---"
    cat "$RUN_DIR/summary.md"
fi
