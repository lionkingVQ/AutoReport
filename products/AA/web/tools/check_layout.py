#!/usr/bin/env python3
"""Look for broken layout in the Artasy website at many screen sizes and zoom levels: words laid over other words, words cut off by their frame,
words outside their card, words beyond the window, boxes that overlap although they follow each other in the page, a page that scrolls sideways.

Runs the site from this folder on a throw-away local server and opens it in a headless browser at 38 sizes (CSS pixels, so a zoom of 200% on a
1440 x 900 screen is 720 x 450, a zoom of 50% is 2880 x 1800). At every size it looks at each section, the studio with the textures tab, four pop-ups
(a collection, a collection with a long story, the QR code, say hello) and the menu.
Words under the floating sound button count only where a section fits the window, or at the end of a taller section.

Needs Playwright and its browser: pip install playwright, playwright install chromium
Usage:  python tools/check_layout.py                 every size
        python tools/check_layout.py --from 20 --to 30   only sizes 20 to 29 of the list (a full run takes about 10 minutes)
        python tools/check_layout.py --selftest      puts an old fault back (labels of the palette row on top of each other) and checks that it is caught
Exit code 1 when something is found.
"""
import argparse
import functools
import http.server
import sys
import threading

from playwright.sync_api import sync_playwright

WEB = __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
SIZES = [(320, 568), (360, 640), (375, 667), (390, 844), (412, 915), (430, 932), (480, 300), (540, 720), (576, 360), (600, 960), (640, 360), (667, 375), (720, 450),
         (768, 1024), (820, 1180), (823, 514), (834, 1194), (844, 390), (900, 700), (960, 540), (960, 600), (1024, 768), (1100, 700), (1152, 720), (1180, 820),
         (1280, 720), (1309, 818), (1366, 768), (1440, 900), (1536, 864), (1600, 1000), (1680, 1050), (1800, 1125), (1920, 1080), (2149, 1343), (2560, 1440),
         (2880, 1800), (3200, 1800)]
SECTIONS = ['.first', '#story', '#studio', '#diary', '#sounds', '#collections', 'footer.foot']
NO_MOTION = '.reveal{opacity:1!important;transform:none!important;transition:none!important}*,*::before,*::after{animation-duration:0s!important;animation-delay:0s!important}'
OLD_FAULT = '.pal{flex:1 1 0!important;min-width:0!important}.pal-row{overflow:visible!important;margin:0!important;padding:0!important}'

CHECK = """(scopeSel) => {
  const vw = innerWidth, out = [];
  const scope = scopeSel ? document.querySelector(scopeSel) : document.body;
  const name = e => { if (!e) return '?'; let s = e.tagName.toLowerCase(); if (e.id) return s + '#' + e.id; const c = (e.getAttribute && e.getAttribute('class') || '').trim().split(/\\s+/)[0]; return c ? s + '.' + c : s; };
  const clips = e => { const list = []; for (let a = e; a && a !== document.body && a !== document.documentElement; a = a.parentElement) { const cs = getComputedStyle(a); if (/(hidden|clip|auto|scroll)/.test(cs.overflowX + cs.overflowY)) list.push(a); } return list; };
  const rects = [];
  const walker = document.createTreeWalker(scope, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const t = walker.currentNode; if (!t.textContent.trim()) continue;
    const e = t.parentElement; if (!e || e.closest('script,style,noscript,[hidden],.hero-bg,.sr-only')) continue;
    let hid = false;
    for (let a = e; a && a !== document.body; a = a.parentElement) { const c = getComputedStyle(a); if (c.display === 'none' || c.visibility === 'hidden') { hid = true; break; } }
    if (hid) continue;
    const range = document.createRange(); range.selectNodeContents(t);
    for (const r of range.getClientRects()) {
      if (r.width < 1.5 || r.height < 1.5) continue;
      let visible = true, cut = false, scrolls = false, clipName = null;
      let vl = r.left, vt = r.top, vr = r.right, vb = r.bottom;
      const cx = (r.left + r.right) / 2, cy = (r.top + r.bottom) / 2;
      for (const clip of clips(e)) {
        const cr = clip.getBoundingClientRect(), sc = /(auto|scroll)/.test(getComputedStyle(clip).overflowX + getComputedStyle(clip).overflowY);
        if (sc) scrolls = true;
        if (cx < cr.left || cx > cr.right || cy < cr.top || cy > cr.bottom) { visible = false; break; }
        vl = Math.max(vl, cr.left); vt = Math.max(vt, cr.top); vr = Math.min(vr, cr.right); vb = Math.min(vb, cr.bottom);
        if (!sc && !e.closest('.cs-scroll') && (r.left < cr.left - 2 || r.right > cr.right + 2 || r.top < cr.top - 2 || r.bottom > cr.bottom + 2)) { cut = true; clipName = name(clip); }
      }
      if (!visible) continue;
      rects.push({l: vl, t: vt, r: vr, b: vb, e, txt: t.textContent.trim().slice(0, 22), cut, clip: clipName, scrolls, fixedTop: !!e.closest('.top'), dock: !!e.closest('.dock')});
    }
  }
  // 1. words laid over other words (the fixed header over the page does not count)
  for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) {
    const a = rects[i], b = rects[j];
    if (a.e === b.e || a.e.contains(b.e) || b.e.contains(a.e) || a.fixedTop || b.fixedTop) continue;
    const w = Math.min(a.r, b.r) - Math.max(a.l, b.l), h = Math.min(a.b, b.b) - Math.max(a.t, b.t);
    if (w <= 2 || h <= 2) continue;
    const area = w * h, small = Math.min((a.r - a.l) * (a.b - a.t), (b.r - b.l) * (b.b - b.t));
    if (area / small < 0.35) continue;
    out.push({kind: (a.dock || b.dock) ? 'words under the sound button' : 'words over words', what: '"' + a.txt + '" (' + name(a.e) + ')  x  "' + b.txt + '" (' + name(b.e) + ')'});
  }
  // 2. words cut off by their own frame
  rects.filter(x => x.cut && !x.fixedTop).forEach(x => out.push({kind: 'words cut off', what: '"' + x.txt + '" (' + name(x.e) + ') by ' + x.clip}));
  // 3. words beyond the window (outside a scroller)
  rects.filter(x => !x.scrolls && (x.r > vw + 1 || x.l < -1)).forEach(x => out.push({kind: 'words beyond the window', what: '"' + x.txt + '" (' + name(x.e) + ')'}));
  // 4. words spilling out of their card
  const frames = '.studio-card,.day,.coll,.hello,.mixer,.store,.chip,.tune,.amb-btn,.pal,.sbtn,.hello-btn,.brush-tabs button,.cs-about,.sheet-card,.story-pic,.foot-close,.qr-box';
  scope.querySelectorAll(frames).forEach(fr => {
    const fb = fr.getBoundingClientRect(); if (!fb.width || getComputedStyle(fr).visibility === 'hidden') return;
    rects.forEach(x => {
      if (!fr.contains(x.e)) return;
      if (x.l < fb.left - 1.5 || x.r > fb.right + 1.5 || (x.t < fb.top - 1.5 && !x.scrolls) || (x.b > fb.bottom + 1.5 && !x.scrolls)) {
        if (fr.closest('.cs-scroll')) return;
        out.push({kind: 'words outside their frame', what: '"' + x.txt + '" outside ' + name(fr)});
      }
    });
  });
  // 5. boxes that follow each other in the page but overlap (pictures, buttons, cards, not only words)
  const skip = '.hero-mark,.cs-body,.cs-banner,.ba-cut,.ba-rail,.ba-color,.ba input,.knob,canvas,.hero-bg,.story-pic';
  const flowOK = c => ['block', 'flex', 'grid', 'inline-block', 'inline-flex', 'list-item', 'table', 'inline-grid'].includes(c.display) && ['static', 'relative'].includes(c.position) && c.visibility !== 'hidden';
  scope.querySelectorAll('*').forEach(el => {
    if (el.closest('svg') || el.matches(skip) || el.closest(skip) && el.closest('.ba')) return;
    const cs = getComputedStyle(el); if (!flowOK(cs)) return;
    const b = el.getBoundingClientRect(); if (b.width < 4 || b.height < 4) return;
    let sib = el.nextElementSibling;
    while (sib) {
      const sc = getComputedStyle(sib);
      if (flowOK(sc) && !sib.matches(skip)) {
        const c = sib.getBoundingClientRect();
        const w = Math.min(b.right, c.right) - Math.max(b.left, c.left), h = Math.min(b.bottom, c.bottom) - Math.max(b.top, c.top);
        if (c.width >= 4 && c.height >= 4 && w > 3 && h > 3 && !el.contains(sib) && !sib.contains(el)) out.push({kind: 'boxes overlap', what: name(el) + ' x ' + name(sib)});
      }
      sib = sib.nextElementSibling;
    }
  });
  return out;
}"""

POPUPS = [('collection pop-up', "document.querySelectorAll('#shelf a.coll')[0].click()"),
          ('collection pop-up (long story)', "[...document.querySelectorAll('#shelf a.coll')].find(c => c.getAttribute('aria-label').startsWith('Spellbound')).click()"),
          ('QR pop-up', "document.querySelector('.hero [data-dl]').click()"),
          ('say-hello pop-up', "document.querySelector('#sayHello').click()")]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--from', dest='lo', type=int, default=0)
    ap.add_argument('--to', dest='hi', type=int, default=len(SIZES))
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    http.server.ThreadingHTTPServer.request_queue_size = 128
    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=WEB))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = 'http://127.0.0.1:%d/index.html' % server.server_port

    report = {}

    def add(size, where, issues):
        for it in issues:
            report.setdefault((it['kind'], it['what']), {}).setdefault(where, []).append(size)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for w, h in SIZES[args.lo:args.hi]:
            tag = '%dx%d' % (w, h)
            ctx = browser.new_context(viewport={'width': w, 'height': h}, has_touch=w <= 1180, is_mobile=w < 800)
            page = ctx.new_page()
            try:
                page.goto(url, wait_until='load')
                page.add_style_tag(content=NO_MOTION)
                if args.selftest:
                    page.add_style_tag(content=OLD_FAULT)
                page.evaluate('document.fonts.ready')
                page.wait_for_timeout(1800)
                if page.evaluate('document.documentElement.scrollWidth > innerWidth + 1'):
                    add(tag, 'page', [{'kind': 'page scrolls sideways', 'what': ''}])
                for sec in SECTIONS:
                    page.evaluate("s => document.querySelector(s).scrollIntoView({block:'start', behavior:'instant'})", sec)
                    page.wait_for_timeout(120)
                    res = page.evaluate(CHECK, None)
                    tall = page.evaluate("s => document.querySelector(s).getBoundingClientRect().height", sec) > h + 2
                    dock = lambda x: x['kind'] == 'words under the sound button'
                    add(tag, sec, [x for x in res if not dock(x)] + ([] if tall else [x for x in res if dock(x)]))
                    if tall:    # a taller section is judged at its end: what scrolls past under the sound button is not a fault
                        page.evaluate("s => { const r = document.querySelector(s).getBoundingClientRect(); window.scrollTo({top: scrollY + r.bottom - innerHeight, behavior: 'instant'}); }", sec)
                        page.wait_for_timeout(120)
                        add(tag, sec + ' (end)', [x for x in page.evaluate(CHECK, None) if dock(x)])
                page.evaluate("document.querySelector('#studio').scrollIntoView({block:'start', behavior:'instant'})")
                page.evaluate("document.querySelector('#tabPats').click(); document.querySelectorAll('#palRow .pal')[9].click()")
                page.wait_for_timeout(250)
                add(tag, 'studio textures', page.evaluate(CHECK, '#studio'))
                for label, js in POPUPS:
                    page.evaluate("document.querySelector('#hero').scrollIntoView({block:'start', behavior:'instant'})")
                    page.evaluate(js)
                    page.wait_for_timeout(700)
                    sheet = page.evaluate("(() => { const s = [...document.querySelectorAll('.sheet')].find(x => !x.hidden); return s ? '#' + s.id + ' .sheet-card' : null; })()")
                    add(tag, label, page.evaluate(CHECK, sheet) if sheet else [{'kind': 'pop-up did not open', 'what': label}])
                    page.keyboard.press('Escape')
                    page.wait_for_timeout(150)
                page.evaluate("document.querySelector('#story').scrollIntoView({block:'start', behavior:'instant'})")
                page.wait_for_timeout(200)
                page.evaluate("document.querySelector('#menuBtn').click()")
                page.wait_for_timeout(600)
                add(tag, 'menu', page.evaluate(CHECK, '#menu'))
            except Exception as ex:      # a size that cannot even be checked is a finding too
                add(tag, 'crash', [{'kind': 'the check itself failed', 'what': str(ex)[:120]}])
            ctx.close()
        browser.close()

    print('sizes %d to %d of %d' % (args.lo, min(args.hi, len(SIZES)) - 1, len(SIZES)))
    for (kind, what), where in sorted(report.items()):
        sizes = sorted({z for sz in where.values() for z in sz}, key=lambda z: int(z.split('x')[0]))
        print('%-28s %s\n      sizes: %s\n      where: %s' % (kind, what, ', '.join(sizes), ', '.join(sorted(where))[:160]))
    if args.selftest:
        caught = any(k[0].startswith('words') for k in report)
        print('SELFTEST:', 'the old fault was caught' if caught else 'THE CHECKER MISSED THE OLD FAULT')
        return 0 if caught else 1
    print('RESULT:', 'problems found' if report else 'no problems found')
    return 1 if report else 0


if __name__ == '__main__':
    sys.exit(main())
