# CI ID: AGRI-SRC-001 | Version: 1.2
"""AgriSense Lite web server (Python standard library only, no installs needed).

Run from the repository root:

    python src/server.py

then open http://localhost:8000 in a browser.
"""

import json
import os
import re
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SRC_DIR)

from agrisense import __version__, auth, health, storage  # noqa: E402

WEB_DIR = os.path.join(SRC_DIR, "web")
CHECK_ROUTE = re.compile(r"^/api/plots/(P-\d{3})/check$")
CONTENT_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".svg": "image/svg+xml",
    ".png": "image/png",
}


def bearer_token(headers):
    """Read the session token from an 'Authorization: Bearer <token>' header."""
    value = headers.get("Authorization") or ""
    return value[7:].strip() if value.startswith("Bearer ") else None


def handle_api(method, path, headers, body):
    """Route one API call and return (status_code, payload).

    Kept free of networking code so the tests can call it directly.
    """
    token = bearer_token(headers)

    if method == "GET" and path == "/api/version":
        return 200, {"version": __version__}

    if method == "POST" and path == "/api/login":
        username = str(body.get("username", ""))
        token = auth.login(username, str(body.get("password", "")))
        if token is None:
            return 401, {"error": "Invalid username or password"}
        return 200, {"token": token, "username": username}

    # CR-003: logout ends the session
    if method == "POST" and path == "/api/logout":
        auth.logout(token)
        return 200, {"ok": True}

    # CR-003: plot data is only available to logged-in users
    if path.startswith("/api/plots") and auth.user_for(token) is None:
        return 401, {"error": "Please log in first"}

    if method == "GET" and path == "/api/plots":
        return 200, {"plots": [storage.plot_summary(p) for p in storage.load_plots()]}

    match = CHECK_ROUTE.match(path)
    if method == "POST" and match:
        plot = storage.find_plot(match.group(1))
        if plot is None:
            return 404, {"error": "Plot not found"}
        try:
            return 200, health.check_plot(plot, body.get("nir"), body.get("red"))
        except ValueError as exc:  # CR-001: invalid reading -> clear message
            return 400, {"error": str(exc)}
        except Exception:  # noqa: BLE001 - report any failure to the client
            return 500, {"error": "Health check failed"}

    return 404, {"error": "Unknown endpoint"}


class Handler(BaseHTTPRequestHandler):
    server_version = "AgriSenseLite/" + __version__

    def _send(self, status, payload):
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _api(self, method):
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b""
        try:
            body = json.loads(raw or b"{}")
        except json.JSONDecodeError:
            self._send(400, {"error": "Request body must be JSON"})
            return
        if not isinstance(body, dict):
            body = {}
        status, payload = handle_api(method, self.path.split("?", 1)[0], self.headers, body)
        self._send(status, payload)

    def _static(self):
        path = self.path.split("?", 1)[0]
        if path == "/":
            path = "/index.html"
        full = os.path.normpath(os.path.join(WEB_DIR, path.lstrip("/")))
        if not full.startswith(WEB_DIR + os.sep) or not os.path.isfile(full):
            self.send_error(404, "Not found")
            return
        with open(full, "rb") as handle:
            data = handle.read()
        self.send_response(200)
        ext = os.path.splitext(full)[1].lower()
        self.send_header("Content-Type", CONTENT_TYPES.get(ext, "application/octet-stream"))
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):  # noqa: N802 - name required by BaseHTTPRequestHandler
        if self.path.startswith("/api/"):
            self._api("GET")
        else:
            self._static()

    def do_POST(self):  # noqa: N802
        self._api("POST")


def main():
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"AgriSense Lite v{__version__} running at http://localhost:{port}  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
