#!/usr/bin/env bash
#
# Install the trading bot on a fresh Debian 13 host (live_preparation/04_hosting.md, D3 to D9).
# Run ONCE, as root, from the clone the runbook makes (RUNBOOK.md, "The bootstrap"). Safe to run twice: it never
# overwrites a filled file in /etc/trading-bot/, and it does NOT start the bot (the operator does, after the key).
#
#   sudo bash /opt/trading-bot/deploy/trading_bot/install.sh
#
# What it does: packages; UTC clock with network time; the user `bot` (no administrator rights); the code's folders
# and owners; the Python environment from the pinned requirements; the settings files in /etc/trading-bot/; the
# systemd units; the firewall; automatic security updates (never an automatic reboot); the `status` command.
set -euo pipefail

CODE=/opt/trading-bot
BOT_DIR="$CODE/trading-bot"
ETC=/etc/trading-bot
BOT_USER=bot
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"

say() { printf '\n== %s\n' "$*"; }
fail() { printf 'STOP: %s\n' "$*" >&2; exit 1; }

[ "$(id -u)" -eq 0 ] || fail "run as root: sudo bash $0"
[ "$SRC" = "$CODE/deploy/trading_bot" ] || fail "this script must run from the clone at $CODE (it runs from $SRC)"
[ -d "$BOT_DIR" ] || [ -d "$CODE/.git" ] || fail "no clone at $CODE"

say "1/9 Packages"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
# git, venv, firewall, automatic updates, curl (the alert), network time. The pinned Python packages are all
# prebuilt wheels for Python 3.13 (checked 2026-12-04): no compiler needed.
apt-get install -y -qq git python3 python3-venv curl ufw unattended-upgrades ca-certificates systemd-timesyncd

say "2/9 Clock: UTC, synchronised"
timedatectl set-timezone UTC
systemctl enable --now systemd-timesyncd
timedatectl set-ntp true

say "3/9 The user '$BOT_USER' (no administrator rights)"
if id "$BOT_USER" >/dev/null 2>&1; then
    echo "already there"
else
    useradd --system --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin "$BOT_USER"
fi

say "4/9 The code's folders"
# Only trading-bot/ and deploy/ are checked out, plus small folders the bot reads (strategy-research/tools/recorder,
# 0.5 MB, imported by data/fetchers/whale_footprint_fetcher.py; strategy-research/config; the research windows file). The research data (local_data/,
# 180 MB) stays out, except the two hourly files the bot's own tests read (BTC and ETH, 22 MB): the stage 3 tests are
# rerun on the host (D11, check 8).
git -C "$CODE" sparse-checkout set --no-cone \
    '/trading-bot/' '!/trading-bot/local_data/' \
    '/trading-bot/local_data/kraken_BTCUSD_1h.csv' '/trading-bot/local_data/kraken_ETHUSD_1h.csv' \
    '/trading-bot/local_data/kraken_BTCUSD_1d.csv' '/trading-bot/local_data/kraken_ETHUSD_1d.csv' \
    '/trading-bot/local_data/coverage.yaml' \
    '/strategy-research/tools/recorder/' '/strategy-research/config/' \
    '/strategy_designer_v2/steps_cards/04_backtest/windows/' '/deploy/'
# Updates by `git pull` as root use the read-only deploy key made in the bootstrap.
if [ -f "$ETC/deploy_key" ]; then
    git -C "$CODE" config core.sshCommand "ssh -i $ETC/deploy_key -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
fi
# The bot (user `bot`) records the code's commit at each start; git refuses a folder owned by another user unless told.
git config --system --get-all safe.directory | grep -qxF "$CODE" || git config --system --add safe.directory "$CODE"
# The code belongs to root (an update is done by the administrator); the bot writes only its run folders and its log.
install -d -o "$BOT_USER" -g "$BOT_USER" -m 0755 "$BOT_DIR/live_runs" "$BOT_DIR/logs"

say "5/9 The Python environment (the pinned requirements)"
[ -x "$CODE/venv/bin/python" ] || python3 -m venv "$CODE/venv"
"$CODE/venv/bin/pip" install --quiet --disable-pip-version-check --no-cache-dir -r "$BOT_DIR/requirements.txt"
"$CODE/venv/bin/python" -c "import ccxt, pandas, numpy, scipy, sklearn, hmmlearn; print('python packages import: ok')"

say "6/9 The settings files in $ETC (a filled file is never overwritten)"
install -d -o root -g root -m 0755 "$ETC"
make_file() {  # make_file NAME MODE GROUP  (content on stdin); creates only when absent, always fixes owner and mode
    local path="$ETC/$1"
    if [ -e "$path" ]; then
        echo "$1: already there, content kept"
    else
        cat > "$path"
        echo "$1: created"
    fi
    chown "root:$3" "$path"
    chmod "$2" "$path"
}
make_file run.env 0644 root <<'EOT'
# The run the service trades (live_preparation/04_hosting.md, D4). A new run: change RUN_NAME (and PORTFOLIO), then
#   sudo systemctl restart trading-bot
# No quotes, no spaces around the = sign.
RUN_NAME=connectivity_v8_21coins
PORTFOLIO=portfolios/v8_21coins/portfolio.json
MODE=paper
EOT
make_file kraken.env 0640 "$BOT_USER" <<'EOT'
# Kraken Futures key (D5): paste the two values after the = signs with nano; never on a command line.
# No quotes, no spaces.
KRAKEN_FUTURES_API_KEY=
KRAKEN_FUTURES_API_SECRET=
EOT
make_file healthcheck.env 0640 "$BOT_USER" <<'EOT'
# The check's address at healthchecks.io (D7), pasted with nano: HC_URL=https://hc-ping.com/...
# No quotes, no spaces.
HC_URL=
EOT

say "7/9 The systemd units"
for u in trading-bot.service trading-bot-healthcheck.service trading-bot-healthcheck.timer; do
    install -m 0644 "$SRC/$u" "/etc/systemd/system/$u"
done
systemctl daemon-reload
# The alert's timer runs from now on (it sends nothing while HC_URL is empty). The bot itself is NOT started or enabled
# here: the operator does it after the key (RUNBOOK.md).
systemctl enable --now trading-bot-healthcheck.timer

say "8/9 Firewall: everything in refused except SSH, everything out allowed"
SSH_PORT="$(sshd -T 2>/dev/null | awk '$1 == "port" {print $2; exit}')"
SSH_PORT="${SSH_PORT:-22}"
ufw default deny incoming
ufw default allow outgoing
ufw allow "$SSH_PORT/tcp"
ufw --force enable

say "9/9 Security updates by themselves, reboots never; the status command"
cat > /etc/apt/apt.conf.d/20auto-upgrades <<'EOT'
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
EOT
cat > /etc/apt/apt.conf.d/52trading-bot-unattended <<'EOT'
// live_preparation/04_hosting.md, D9: a reboot is a start from flat; the operator chooses when.
Unattended-Upgrade::Automatic-Reboot "false";
EOT
ln -sf "$SRC/status.sh" /usr/local/bin/status

echo
echo "Installed. The bot is NOT started. Next: RUNBOOK.md (the Kraken key, live_check, the alert's address, start)."
