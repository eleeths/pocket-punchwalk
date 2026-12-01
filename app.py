"""Pocket Punchwalk web app — standard library only, no dependencies.

Run:  META_API_KEY=... python3 app.py [port]     (default port 8790)
The key is read from the environment only; it is never stored or logged.
"""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from punchwalk import process  # noqa: E402

STATIC = Path(__file__).parent / "static"


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # keep logs clean, never log bodies/keys
        pass

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            body = (STATIC / "index.html").read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/api/punchlist":
            self.send_error(404)
            return
        key = os.environ.get("META_API_KEY", "")
        if not key:
            self._json(500, {"error": "META_API_KEY not configured on server"})
            return
        length = int(self.headers.get("Content-Length", 0))
        try:
            payload = json.loads(self.rfile.read(length) or b"{}")
            transcript = str(payload.get("transcript", "")).strip()
            if len(transcript) < 20:
                self._json(400, {"error": "Transcript is too short — paste or dictate a real walkthrough."})
                return
            self._json(200, process(transcript, key))
        except Exception as exc:  # surface honestly, never fake a result
            self._json(502, {"error": f"Processing failed: {exc}"})

    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8790
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
