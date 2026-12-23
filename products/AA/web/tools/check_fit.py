#!/usr/bin/env python3
"""Check that every section of the Artasy website fits inside one screen on computers, iPads and phones.

Runs the site from this folder on a throw-away local server, opens it at several screen sizes with a headless
browser and prints, for each section, 'ok' or how many pixels it is taller than the window.
Exit code 1 when a section does not fit or the page scrolls sideways.

Usage:  python tools/check_fit.py            (Needs Playwright and its browser: pip install playwright, playwright install chromium)
"""
import functools
import http.server
import os
import sys
import threading

from playwright.sync_api import sync_playwright

WEB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZES = [(2560, 1440), (1920, 1080), (1680, 1050), (1536, 864), (1440, 900), (1366, 768), (1280, 720),
         (1180, 820), (1024, 768), (834, 1194), (768, 1024), (430, 760), (393, 700), (360, 640)]
SECTIONS = ['.first', '#story', '#studio', '#diary', '#sounds', '#collections', 'footer.foot']
PHONE_ROOM = 1.5     # how many screens tall a section may be on a phone (width under 640)
PHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1'


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    if sys.platform == 'win32':
        sys.stdout.reconfigure(encoding='utf-8')
    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=WEB))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = 'http://127.0.0.1:%d/index.html' % server.server_port
    table = {s: [] for s in SECTIONS + ['sideways']}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for w, h in SIZES:
            mobile = w < 800
            ctx = browser.new_context(viewport={'width': w, 'height': h}, is_mobile=mobile, has_touch=w <= 1180,    # tablets count as touch screens too
                                      **({'user_agent': PHONE} if w < 600 else {}))
            page = ctx.new_page()
            page.goto(url, wait_until='load')
            page.wait_for_timeout(2500)
            heights = page.evaluate("s => s.map(q => { const e = document.querySelector(q); return e ? Math.round(e.getBoundingClientRect().height) : -1 })", SECTIONS)
            room = h * PHONE_ROOM if w < 640 else h        # on a phone a section may be a little taller than the screen (nothing is hidden to fit it)
            for s, v in zip(SECTIONS, heights):
                table[s].append('ok' if v <= room + 1 else '+%d' % (v - room))
            table['sideways'].append('YES' if page.evaluate('document.documentElement.scrollWidth > innerWidth') else 'no')
            ctx.close()
        browser.close()
    server.shutdown()
    print('%-12s' % 'section', ' '.join('%9s' % ('%dx%d' % s) for s in SIZES))
    for s in SECTIONS + ['sideways']:
        print('%-12s' % s, ' '.join('%9s' % x for x in table[s]))
    print('(a number = pixels the section is taller than it may be: the window, or 1.5 windows on a phone; ok = fits)')
    bad = any(x not in ('ok', 'no') for row in table.values() for x in row)
    print('RESULT:', 'some sections do not fit' if bad else 'every section fits on every size')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
