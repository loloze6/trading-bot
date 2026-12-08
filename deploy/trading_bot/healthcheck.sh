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
# The alerts *broken* and *high exposure* (live_preparation/06_live.md), the same way: for each category in HC_ALERTS,
# the run's alerts.json (written every hour and at the stop by the bot) is read; "<address>/fail" when the category
# lists a reason, "<address>" when it lists none. Sent under the same conditions as the fall signals.
#
# Settings (from the service's EnvironmentFile; the variables after the first two exist so it can be tested off the host):
#   RUN_NAME   the run's name                         (/etc/trading-bot/run.env)
#   HC_URL     the check's address                    (/etc/trading-bot/healthcheck.env)
#   HC_FALL_ALERTS  levels and their checks' addresses, separated by commas, no spaces:
#              0.20=https://hc-ping.com/...,0.30=https://hc-ping.com/...  (/etc/trading-bot/healthcheck.env; empty: none)
#   HC_ALERTS  categories and their checks' addresses, separated by commas, no spaces:
#              broken=https://hc-ping.com/...,high_exposure=https://hc-ping.com/...  (healthcheck.env; empty: none)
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
HC_ALERTS="${HC_ALERTS:-}"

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

signal() {  # signal NAME URL BAD: "<url>/fail" when BAD is 1, "<url>" otherwise; a failure is reported, not fatal
    local state target
    if [ "$3" = "1" ]; then state="fail"; target="$2/fail"; else state="success"; target="$2"; fi
    if curl -fsS -m 10 --retry 3 -o /dev/null "$target"; then
        echo "$1: $state sent"
    else
        echo "$1: the $state signal failed"
    fi
}

fall_alerts() {
    fall_file="$BOT_DIR/live_runs/$RUN_NAME/fall.json"
    if [ -z "$HC_FALL_ALERTS" ]; then
        return 0
    fi
    if [ ! -f "$fall_file" ]; then
        echo "no fall.json for run $RUN_NAME (no stop_fall in its portfolio?): no fall signal sent"
        return 0
    fi
    fall_age_min=$(( (now - $(stat -c %Y "$fall_file")) / 60 ))
    if [ "$fall_age_min" -ge "$MAX_AGE_MIN" ]; then
        echo "fall.json is $fall_age_min min old (limit $MAX_AGE_MIN): no fall signal sent"
        return 0
    fi
    fall="$(sed -n 's/.*"fall": *\([-0-9.eE+]*\).*/\1/p' "$fall_file")"
    if [ -z "$fall" ]; then
        echo "fall.json has no fall: no fall signal sent"
        return 0
    fi
    for alert in ${HC_FALL_ALERTS//,/ }; do
        level="${alert%%=*}"
        url="${alert#*=}"
        signal "fall $fall, level $level" "$url" "$(awk -v f="$fall" -v l="$level" 'BEGIN { print (f >= l) ? 1 : 0 }')"
    done
}

alerts() {
    local file="$BOT_DIR/live_runs/$RUN_NAME/alerts.json"
    [ -n "$HC_ALERTS" ] || return 0
    if [ ! -f "$file" ]; then
        echo "no alerts.json for run $RUN_NAME: no alert signal sent"
        return 0
    fi
    if [ $(( (now - $(stat -c %Y "$file")) / 60 )) -ge "$MAX_AGE_MIN" ]; then
        echo "alerts.json is older than $MAX_AGE_MIN min: no alert signal sent"
        return 0
    fi
    local alert category url reasons
    for alert in ${HC_ALERTS//,/ }; do
        category="${alert%%=*}"
        url="${alert#*=}"
        if ! reasons="$(python3 -c 'import json, sys; print(len(json.load(open(sys.argv[1]))[sys.argv[2]]))' \
                "$file" "$category" 2>/dev/null)"; then
            echo "$category: not in alerts.json: no signal sent"
            continue
        fi
        signal "$category ($reasons reasons)" "$url" "$([ "$reasons" -gt 0 ] && echo 1 || echo 0)"
    done
}

fall_alerts
alerts
