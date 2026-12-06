#!/usr/bin/env bash
#
# The alert's signal (live_preparation/04_hosting.md, D7). Run every 15 minutes by trading-bot-healthcheck.timer.
# If the run's summary.md was rewritten less than 90 minutes ago (the bot rewrites it at every hourly cycle), send ONE
# request to the check's address at healthchecks.io. Otherwise send nothing: the silence is the alarm.
# Nothing else leaves the host: the request carries no data about the account, the positions or the keys.
#
# Settings (from the service's EnvironmentFile; the variables after the first two exist so it can be tested off the host):
#   RUN_NAME   the run's name                         (/etc/trading-bot/run.env)
#   HC_URL     the check's address                    (/etc/trading-bot/healthcheck.env)
#   BOT_DIR    the bot's folder                       default /opt/trading-bot/trading-bot
#   STATE_DIR  where the last signal's time is kept   default $STATE_DIRECTORY or /var/lib/trading-bot
#   MAX_AGE_MIN  how old a summary may be             default 90
set -euo pipefail

BOT_DIR="${BOT_DIR:-/opt/trading-bot/trading-bot}"
STATE_DIR="${STATE_DIR:-${STATE_DIRECTORY:-/var/lib/trading-bot}}"
MAX_AGE_MIN="${MAX_AGE_MIN:-90}"
RUN_NAME="${RUN_NAME:-}"
HC_URL="${HC_URL:-}"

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
