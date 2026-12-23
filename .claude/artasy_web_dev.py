"""Preview server for artasy-web (used by .claude/launch.json -> "artasy-web").

Why it exists: the plain `python -m http.server` lets the browser keep an old copy of the page, so edits could be
invisible until someone reloads by hand. This server
  * sends `Cache-Control: no-store` for every file, and
  * adds a tiny live-reload snippet to index.html that reloads the page as soon as any file in artasy-web changes.
Only the preview uses it; the real site is just the static files in products/AA/web/ (moved from artasy-web/ on 13/11/2026).
"""
import http.server
import os
import socketserver

PORT = 8766
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'products', 'AA', 'web')
os.chdir(ROOT)

SNIPPET = (b"<script>(function(){var last;setInterval(function(){fetch('/__stamp',{cache:'no-store'})"
           b".then(function(r){return r.text()}).then(function(t){if(last&&t!==last)location.reload();last=t})"
           b".catch(function(){})},700)})()</script>")


def stamp():
    newest = 0.0
    for folder, _, files in os.walk('.'):
        for name in files:
            try:
                newest = max(newest, os.path.getmtime(os.path.join(folder, name)))
            except OSError:
                pass
    return repr(newest).encode()


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def _send(self, body, ctype):
        self.send_response(200)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split('?')[0]
        if path == '/__stamp':
            return self._send(stamp(), 'text/plain')
        if path in ('/', '/index.html'):
            with open('index.html', 'rb') as f:
                html = f.read()
            return self._send(html.replace(b'</body>', SNIPPET + b'</body>'), 'text/html; charset=utf-8')
        return super().do_GET()

    def log_message(self, *args):
        pass


socketserver.ThreadingTCPServer.allow_reuse_address = True
socketserver.ThreadingTCPServer.request_queue_size = 128   # a page opens dozens of requests at once; the default waiting line of 5 made a few of them fail with "connection reset"
with socketserver.ThreadingTCPServer(('', PORT), Handler) as server:
    server.serve_forever()
