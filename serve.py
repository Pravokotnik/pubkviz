"""Serve the quiz on http://localhost:8000 without browser caching.

Run:  python3 serve.py      (stop with Ctrl+C)
"""
import functools
import http.server
import os

PORT = 8000


class NoCache(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


handler = functools.partial(NoCache, directory=os.path.dirname(os.path.abspath(__file__)))
with http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler) as httpd:
    print(f"Quiz running at http://localhost:{PORT}  (Ctrl+C to stop)")
    httpd.serve_forever()
