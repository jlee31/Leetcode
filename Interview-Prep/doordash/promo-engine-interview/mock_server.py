"""
Local fake promotions service for Part 3 (HTTP).

    python3 mock_server.py            # well-behaved server on http://localhost:8000
    python3 mock_server.py --flaky    # first request for each page fails (alternating 503 / 429)
    python3 mock_server.py --slow     # page 2 takes 5 seconds to respond (test your timeout)

Endpoint:
    GET /v1/stores/{store_id}/promotions?page={n}

Only store "store_42" exists; any other store id returns 404.
Standard library only, no installs needed.
"""
import argparse
import json
import os
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {}
for n in (1, 2):
    with open(os.path.join(HERE, "api", f"page_{n}.json")) as f:
        PAGES[n] = json.load(f)

ARGS = None
SEEN = set()  # (store, page) pairs already requested, for --flaky


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        if status == 429:
            self.send_header("Retry-After", "1")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        parts = url.path.strip("/").split("/")
        # expected: v1 / stores / {id} / promotions
        if len(parts) != 4 or parts[0] != "v1" or parts[1] != "stores" or parts[3] != "promotions":
            return self._send(404, {"error": "not found"})
        store = parts[2]
        if store != "store_42":
            return self._send(404, {"error": f"store '{store}' does not exist"})

        try:
            page = int(parse_qs(url.query).get("page", ["1"])[0])
        except ValueError:
            return self._send(400, {"error": "page must be an integer"})
        if page not in PAGES:
            return self._send(400, {"error": f"page {page} out of range"})

        key = (store, page)
        if ARGS.flaky and key not in SEEN:
            SEEN.add(key)
            status = 503 if page % 2 else 429
            return self._send(status, {"error": "try again later"})

        if ARGS.slow and page == 2:
            time.sleep(5)

        self._send(200, PAGES[page])

    def log_message(self, fmt, *args):
        print("[mock]", self.address_string(), fmt % args)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=8000)
    p.add_argument("--flaky", action="store_true")
    p.add_argument("--slow", action="store_true")
    ARGS = p.parse_args()
    print(f"Mock promotions service on http://localhost:{ARGS.port}  (flaky={ARGS.flaky}, slow={ARGS.slow})")
    ThreadingHTTPServer(("localhost", ARGS.port), Handler).serve_forever()
