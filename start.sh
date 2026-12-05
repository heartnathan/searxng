#!/bin/sh
# Pxxl / 一般 PaaS 啟動腳本：不靠 Docker，直接用 granian 跑 SearXNG
set -e
cd "$(dirname "$0")"
# 沒設 SEARXNG_SECRET 就每次啟動隨機產生（只影響內部簽章，重啟後舊的圖片代理連結失效而已）
if [ -z "$SEARXNG_SECRET" ]; then
  SEARXNG_SECRET=$(python -c 'import secrets;print(secrets.token_hex(32))')
  export SEARXNG_SECRET
fi
exec python -m granian --interface wsgi --host 0.0.0.0 --port "${PORT:-${SEARXNG_PORT:-8888}}" \
  --blocking-threads 4 searx.webapp:app
