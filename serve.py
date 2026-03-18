#!/usr/bin/env python3
"""
Local server for the DCL Live Scorecard overlay.

Serves static files and proxies /api/* requests to the DCL API
to avoid CORS issues in the browser.

Usage:
    python serve.py                     # default port 8080
    python serve.py --port 9000         # custom port
    python serve.py --match 4589        # auto-open match in browser
    python serve.py --match 4589 --dark # dark background mode
"""
import http.server
import urllib.request
import ssl
import argparse
import webbrowser
import sys

API_HOST = "https://dallascricket.org:3000"

# DCL API uses a self-signed certificate — skip verification
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE


class ProxyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/api/"):
            self._proxy()
        else:
            super().do_GET()

    def _proxy(self):
        url = API_HOST + self.path
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0"
        })
        try:
            resp = urllib.request.urlopen(req, timeout=10, context=ctx)
            data = resp.read()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(data)
        except Exception as e:
            self.send_response(502)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(f"Proxy error: {e}".encode())

    def log_message(self, fmt, *args):
        print(f"  {fmt % args}")


def main():
    parser = argparse.ArgumentParser(description="DCL Live Scorecard server")
    parser.add_argument("--port", type=int, default=8080, help="Port to serve on (default: 8080)")
    parser.add_argument("--match", type=str, help="Match ID to open in browser")
    parser.add_argument("--dark", action="store_true", help="Use dark background instead of transparent")
    parser.add_argument("--top", action="store_true", help="Position overlay at top of screen")
    parser.add_argument("--no-open", action="store_true", help="Don't auto-open browser")
    args = parser.parse_args()

    url_params = []
    if args.match:
        url_params.append(f"matchId={args.match}")
    if args.dark:
        url_params.append("theme=dark")
    if args.top:
        url_params.append("position=top")

    base_url = f"http://localhost:{args.port}/index.html"
    if url_params:
        base_url += "?" + "&".join(url_params)

    print(f"\n  DCL Live Scorecard")
    print(f"  ──────────────────")
    print(f"  Server:  http://localhost:{args.port}")
    print(f"  Overlay: {base_url}")
    print(f"\n  Press Ctrl+C to stop\n")

    if args.match and not args.no_open:
        webbrowser.open(base_url)

    try:
        with http.server.HTTPServer(("", args.port), ProxyHandler) as srv:
            srv.serve_forever()
    except KeyboardInterrupt:
        print("\n  Stopped.")
        sys.exit(0)


if __name__ == "__main__":
    main()
