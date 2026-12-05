"""Pxxl 用的 WSGI 入口：正常時就是 searx.webapp:app；
啟動失敗時不 crash，改在網頁上顯示錯誤（Pxxl 看不到日誌時用）。"""
import io
import os
import platform
import sys
import traceback

os.chdir(os.path.dirname(os.path.abspath(__file__)))
if os.path.dirname(os.path.abspath(__file__)) not in sys.path:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


class _Tee(io.TextIOBase):
    def __init__(self, real):
        self.real, self.buf = real, io.StringIO()

    def write(self, s):
        self.buf.write(s)
        try:
            return self.real.write(s)
        except Exception:  # pylint: disable=broad-except
            return len(s)

    def flush(self):
        try:
            self.real.flush()
        except Exception:  # pylint: disable=broad-except
            pass


_tee = _Tee(sys.stderr)
sys.stderr = _tee
try:
    from searx.webapp import app  # noqa: F401
    sys.stderr = _tee.real
except BaseException:  # pylint: disable=broad-except  # 包含 sys.exit()
    sys.stderr = _tee.real
    _report = "\n".join([
        "SearXNG 啟動失敗",
        f"Python {sys.version}",
        f"平台 {platform.platform()}",
        f"cwd {os.getcwd()}",
        "PORT=%s SEARXNG_PORT=%s SEARXNG_SECRET=%s" % (
            os.environ.get("PORT"), os.environ.get("SEARXNG_PORT"),
            "已設定" if os.environ.get("SEARXNG_SECRET") else "未設定"),
        "",
        "---- 日誌 ----",
        _tee.buf.getvalue()[-20000:],
        "---- Traceback ----",
        traceback.format_exc(),
    ])
    print(_report, file=sys.stderr)

    def app(environ, start_response):  # type: ignore[no-redef]
        body = _report.encode("utf-8")
        start_response("500 Internal Server Error",
                       [("Content-Type", "text/plain; charset=utf-8"), ("Content-Length", str(len(body)))])
        return [body]

application = app
