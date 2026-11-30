#!/usr/bin/env python3
"""Tiny server: serves the app to your phone and appends workouts to workout-log.md.
Run:  python3 server.py   (then open the printed URL on your phone, same Wi-Fi)
"""
import http.server, json, os, socket, threading

ROOT = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(ROOT, "workout-log.md")
PORT = 8080
lock = threading.Lock()


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def do_GET(self):
        if self.path.startswith("/api/log"):
            text = open(LOG, encoding="utf-8").read() if os.path.exists(LOG) else ""
            self._send(200, text.encode(), "text/plain; charset=utf-8")
        elif self.path.split("?")[0] in ("/", "/index.html"):
            self._send(200, open(os.path.join(ROOT, "index.html"), "rb").read(), "text/html; charset=utf-8")
        else:  # nothing else is served (no .git, no source, no log file)
            self._send(404, b"")

    def do_POST(self):
        if not self.path.startswith("/api/log"):
            return self._send(404, b"")
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= 2000:
                return self._send(413, b"too large")
            body = json.loads(self.rfile.read(size))
            line = " ".join(str(body["line"]).split())[:500]  # single line only
            with lock:
                new = not os.path.exists(LOG)
                with open(LOG, "a", encoding="utf-8") as f:
                    if new:
                        f.write("# Workout log\n\n")
                    f.write(f"- {line}\n")
            self._send(200, b"ok")
        except Exception as e:
            self._send(400, str(e).encode())

    def _send(self, code, data, ctype="text/plain"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))
        return s.getsockname()[0]
    except OSError:
        return "localhost"
    finally:
        s.close()


if __name__ == "__main__":
    print(f"\nWorkout app running.\n  Phone (same Wi-Fi): http://{lan_ip()}:{PORT}\n  Log file: {LOG}\n")
    http.server.ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
