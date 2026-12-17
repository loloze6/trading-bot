#!/bin/bash
# Stage (d), series #3's live source: when does Wikimedia publish day 2026-12-17's views (Bitcoin's article)?
# One call every 15 minutes, 00:00 to 08:00 UTC; each line: the time asked, the HTTP code, the views (or none).
# Why this cannot leak: it records when a published count appears; no decision reads it.
out="$1"
for i in $(seq 1 33); do
  t=$(date -u +%FT%TZ)
  r=$(curl -s -m 30 -A "research-data-check/1.0" -w " %{http_code}" "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/Bitcoin/daily/20261217/20261217")
  echo "$t ${r: -3} $(echo "${r%???}" | grep -o '"views":[0-9]*')" >> "$out"
  sleep 900
done
