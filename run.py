"""Pxxl 入口檔：用 granian 啟動 SearXNG（與 start.sh 相同）。"""
import os
import secrets
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("SEARXNG_SECRET", secrets.token_hex(32))
port = os.environ.get("PORT") or os.environ.get("SEARXNG_PORT") or "8888"
os.execvp(sys.executable, [sys.executable, "-m", "granian", "--interface", "wsgi",
                           "--host", "0.0.0.0", "--port", port,
                           "--blocking-threads", "4", "searx.webapp:app"])
