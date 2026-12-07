#!/usr/bin/env bash
#
# The alert's signal (live_preparation/04_hosting.md, D7). Run every 15 minutes by trading-bot-healthcheck.timer.
# If the run's summary.md was rewritten less than 90 minutes ago (the bot rewrites it at every hourly cycle), send ONE
# request to the check's address at healthchecks.io. Otherwise send nothing: the silence is the alarm.
# Nothing else leaves the host: the request carries no data about the account, the positions or the keys.
#
# The fall alerts (topic 70), after that signal: for each level in HC_FALL_ALERTS, the run's fall.json (written every
# hour by the safety stop, live/safety.py) is read and the level's own check is signalled: "<address>/fail" when the
# fall is at or above the level, "<address>" below it. healthchecks.io emails when a check goes down and when it comes
# back up. Sent only when the liveness signal was sent and fall.json is as recent as summary.md's limit; a failed fall
# signal is reported and does not stop the others. Nothing about the account leaves the host but "fail" or "success".
#
# Settings (from the service's EnvironmentFile; the variables after the first two exist so it can be tested off the host):
#   RUN_NAME   the run's name                         (/etc/trading-bot/run.env)
#   HC_URL     the check's address                    (/etc/trading-bot/healthcheck.env)
#   HC_FALL_ALERTS  levels and their checks' addresses, separated by commas, no spaces:
#              0.20=https://hc-ping.com/...,0.30=https://hc-ping.com/...  (/etc/trading-bot/healthcheck.env; empty: none)
#   BOT_DIR    the bot's folder                       default /opt/trading-bot/trading-bot
#   STATE_DIR  where the last signal's time is kept   default $STATE_DIRECTORY or /var/lib/trading-bot
#   MAX_AGE_MIN  how old a summary may be             default 90
set -euo pipefail

BOT_DIR="${BOT_DIR:-/opt/trading-bot/trading-bot}"
STATE_DIR="${STATE_DIR:-${STATE_DIRECTORY:-/var/lib/trading-bot}}"
MAX_AGE_MIN="${MAX_AGE_MIN:-90}"
RUN_NAME="${RUN_NAME:-}"
HC_URL="${HC_URL:-}"
HC_FALL_ALERTS="${HC_FALL_ALERTS:-}"

if [ -z "$HC_URL" ]; then
    echo "HC_URL is empty in /etc/trading-bot/healthcheck.env: no signal sent"
    exit 0
fi
if [ -z "$RUN_NAME" ]; then
    echo "RUN_NAME is empty: no signal sent"
    exit 0
fi

summary="$BOT_DIR/live_runs/$RUN_NAME/summary.md"
if [ ! -f "$summary" ]; then
    echo "no summary.md for run $RUN_NAME: no signal sent"
    exit 0
fi

now="$(date +%s)"
written="$(stat -c %Y "$summary")"
age_min=$(( (now - written) / 60 ))
if [ "$age_min" -ge "$MAX_AGE_MIN" ]; then
    echo "summary.md is $age_min min old (limit $MAX_AGE_MIN): no signal sent"
    exit 0
fi

curl -fsS -m 10 --retry 3 -o /dev/null "$HC_URL"
mkdir -p "$STATE_DIR"
echo "$now" > "$STATE_DIR/last_signal"
echo "signal sent (summary.md $age_min min old)"

fall_file="$BOT_DIR/live_runs/$RUN_NAME/fall.json"
if [ -z "$HC_FALL_ALERTS" ]; then
    exit 0
fi
if [ ! -f "$fall_file" ]; then
    echo "no fall.json for run $RUN_NAME (no stop_fall in its portfolio?): no fall signal sent"
    exit 0
fi
fall_age_min=$(( (now - $(stat -c %Y "$fall_file")) / 60 ))
if [ "$fall_age_min" -ge "$MAX_AGE_MIN" ]; then
    echo "fall.json is $fall_age_min min old (limit $MAX_AGE_MIN): no fall signal sent"
    exit 0
fi
fall="$(sed -n 's/.*"fall": *\([-0-9.eE+]*\).*/\1/p' "$fall_file")"
if [ -z "$fall" ]; then
    echo "fall.json has no fall: no fall signal sent"
    exit 0
fi
for alert in ${HC_FALL_ALERTS//,/ }; do
    level="${alert%%=*}"
    url="${alert#*=}"
    if awk -v f="$fall" -v l="$level" 'BEGIN { exit !(f >= l) }'; then
        state="fail"; target="$url/fail"
    else
        state="success"; target="$url"
    fi
    if curl -fsS -m 10 --retry 3 -o /dev/null "$target"; then
        echo "fall $fall, level $level: $state sent"
    else
        echo "fall $fall, level $level: the $state signal failed"
    fi
done
