#!/usr/bin/env bash
# One-time (and re-runnable) setup of the Aethon Telegram bot on an Ubuntu VM
# (tested target: Oracle Cloud Always Free, VM.Standard.A1.Flex, Ubuntu 22.04/24.04).
# Run as the normal 'ubuntu' user, not root:  bash setup.sh
set -euo pipefail

REPO_URL="${REPO_URL:-https://github.com/AyeniTaiwoSPC270/aetheon.git}"
APP_DIR="${APP_DIR:-$HOME/aetheon}"

echo "== system packages"
sudo apt-get update -y
sudo apt-get install -y git curl build-essential

echo "== uv"
if ! command -v uv >/dev/null 2>&1; then
  curl -LsSf https://astral.sh/uv/install.sh | sh
fi
export PATH="$HOME/.local/bin:$PATH"

echo "== code"
if [ -d "$APP_DIR/.git" ]; then
  git -C "$APP_DIR" pull --ff-only
else
  git clone "$REPO_URL" "$APP_DIR"
fi
cd "$APP_DIR"

echo "== python deps (no dev group)"
uv sync --no-dev

if [ ! -f .env ]; then
  echo
  echo "!! No .env found in $APP_DIR."
  echo "   Create it now (nano .env) with TELEGRAM_BOT_TOKEN= and TELEGRAM_CHAT_ID= (values only you have),"
  echo "   chmod 600 .env, then re-run: bash deploy/oracle/setup.sh"
  exit 1
fi
chmod 600 .env

echo "== lore index for /query (downloads the small embedding model once)"
uv run python -m src.magic_index.embed || echo "(embed failed: /query will not work, other commands will)"

echo "== systemd service"
sed "s#__APP_DIR__#$APP_DIR#g; s#__USER__#$USER#g" deploy/oracle/aethon-bot.service \
  | sudo tee /etc/systemd/system/aethon-bot.service >/dev/null
sudo systemctl daemon-reload
sudo systemctl enable --now aethon-bot
sleep 3
sudo systemctl --no-pager status aethon-bot | head -12
echo
echo "Done. Logs:  journalctl -u aethon-bot -f"
