"""Pxxl 入口檔：用 granian 啟動 SearXNG。啟動失敗時網頁會顯示錯誤（見 pxxl_app.py）。"""
import os
import secrets
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("SEARXNG_SECRET", secrets.token_hex(32))
port = os.environ.get("PORT") or os.environ.get("SEARXNG_PORT") or "8888"
print(f"[run.py] Python {sys.version.split()[0]}, port {port}", flush=True)
try:
    import granian  # noqa: F401
    os.execvp(sys.executable, [sys.executable, "-m", "granian", "--interface", "wsgi",
                               "--host", "0.0.0.0", "--port", port,
                               "--blocking-threads", "4", "pxxl_app:app"])
except ImportError:
    # granian 沒裝起來就退回 Python 內建 wsgiref，至少能看到錯誤頁
    from wsgiref.simple_server import make_server
    from pxxl_app import app
    print("[run.py] granian 不可用，改用 wsgiref", flush=True)
    make_server("0.0.0.0", int(port), app).serve_forever()
