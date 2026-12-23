#!/usr/bin/env python3
"""Build the whole Artasy website into ONE html file that opens by double-click: no server, no internet, nothing next to it.

Everything the page normally loads from its folders (pictures, sounds, fonts, scripts, the QR library) is kept inside the file.
The page code is not rewritten: the pictures and sounds sit in <script type="application/x-asset"> blocks (base64) and a small loader hands
them out when the page asks for them by their usual relative paths (img/..., audio/..., vendor/...): in fetch(), image and script
sources, SVG images, and HTML the page builds itself. So what the page does with them (recoloring a picture, brush strokes, the sounds)
works from a file on disk, which a plain folder opened with a double-click cannot do (the browser refuses to read files from files).
Pictures written straight into the page and the css (the first screen, the fonts, the texture chips) are put in as data addresses.

The one change to the page code: on a computer, the QR code of the Download button points to https://artasy.net/get.html (the smart
download link on the live site), because a file on disk has no address a phone could open.

Usage:  python tools/build_single.py [--out dist/Artasy-website.html]       (needs only Python 3; dist/ is not kept in git)
Run it again after every change to the site: the file is a snapshot.
"""
import argparse
import base64
import datetime
import html
import re
import sys
from pathlib import Path

WEB = Path(__file__).resolve().parent.parent
SMART = 'https://artasy.net/get.html'
MIME = {'.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.svg': 'image/svg+xml', '.gif': 'image/gif',
        '.mp3': 'audio/mpeg', '.woff2': 'font/woff2', '.js': 'text/javascript'}
SKIP_DIRS = {'tools', 'data', 'dist'}                                       # builders, their sources, the output
SKIP_FILES = {'index.html', 'get.html', 'README.md', 'style.css', 'app.js', 'logo.js', 'collections-data.js'}

# Hands out the files kept in this page. Everything the page asks for that is not one of them goes on as usual.
LOADER = r'''
(() => {
  const store = Object.create(null), made = Object.create(null);
  document.querySelectorAll('script[type="application/x-asset"]').forEach(s => { store[s.getAttribute('data-path')] = s; });
  const base = document.baseURI.replace(/[?#].*$/, '').replace(/[^/]*$/, '');
  const keyOf = u => {                                            // 'img/x.webp?v=1' or the full address of it -> 'img/x.webp', when this file holds it
    if (u instanceof URL) u = u.href;
    if (typeof u !== 'string') return null;
    u = u.trim().replace(/[?#].*$/, '');
    if (u.startsWith(base)) u = u.slice(base.length);
    u = u.replace(/^\.\//, '');
    return store[u] ? u : null;
  };
  const bytes = k => {
    const bin = atob(store[k].textContent.trim()), a = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) a[i] = bin.charCodeAt(i);
    return a;
  };
  const type = k => store[k].getAttribute('data-type');
  const urlFor = u => { const k = keyOf(u); return k ? (made[k] || (made[k] = URL.createObjectURL(new Blob([bytes(k)], { type: type(k) })))) : u; };
  const setFor = v => String(v).split(',').map(c => { const t = c.trim().split(/\s+/); t[0] = urlFor(t[0]); return t.join(' '); }).join(', ');
  const htmlFor = s => (typeof s === 'string' && s.indexOf('=') > -1)
    ? s.replace(/(\s)(src|poster|srcset|href|xlink:href)(\s*=\s*)(["'])(.*?)\4/gi,
        (m, sp, n, eq, q, v) => sp + n + eq + q + (n.toLowerCase() === 'srcset' ? setFor(v) : urlFor(v)) + q)
    : s;

  const prop = (proto, name, conv) => {
    const d = Object.getOwnPropertyDescriptor(proto, name);
    if (d && d.set) Object.defineProperty(proto, name, { configurable: true, enumerable: d.enumerable, get: d.get, set(v) { d.set.call(this, conv(v)); } });
  };
  prop(HTMLImageElement.prototype, 'src', urlFor);      prop(HTMLImageElement.prototype, 'srcset', setFor);
  prop(HTMLSourceElement.prototype, 'src', urlFor);     prop(HTMLSourceElement.prototype, 'srcset', setFor);
  prop(HTMLScriptElement.prototype, 'src', urlFor);
  prop(Element.prototype, 'innerHTML', htmlFor);        prop(Element.prototype, 'outerHTML', htmlFor);
  const method = (proto, name, change) => { const o = proto[name]; if (o) proto[name] = function (...a) { return o.apply(this, change(a)); }; };
  const nativeSet = Element.prototype.setAttribute;
  method(Element.prototype, 'setAttribute', a => {
    const n = String(a[0]).toLowerCase();
    if (n === 'src' || n === 'poster' || n === 'href' || n === 'xlink:href') a[1] = urlFor(a[1]); else if (n === 'srcset') a[1] = setFor(a[1]);
    return a;
  });
  method(Element.prototype, 'insertAdjacentHTML', a => { a[1] = htmlFor(a[1]); return a; });
  method(XMLHttpRequest.prototype, 'open', a => { a[1] = urlFor(a[1]); return a; });
  const fetch0 = window.fetch;
  window.fetch = function (input) {
    const k = keyOf(input && input.url ? input.url : input);
    return k ? Promise.resolve(new Response(bytes(k), { status: 200, headers: { 'Content-Type': type(k) } })) : fetch0.apply(this, arguments);
  };

  // a safety net for anything that sets an address in a way not covered above
  const fix = el => {
    for (const n of ['src', 'poster', 'href', 'xlink:href']) {
      const v = el.getAttribute && el.getAttribute(n);
      if (v) { const u = urlFor(v); if (u !== v) nativeSet.call(el, n, u); }
    }
    const ss = el.getAttribute && el.getAttribute('srcset');
    if (ss) { const u = setFor(ss); if (u !== ss) nativeSet.call(el, 'srcset', u); }
  };
  new MutationObserver(list => list.forEach(m => {
    if (m.type === 'attributes') fix(m.target);
    else m.addedNodes.forEach(n => { if (n.nodeType === 1) { fix(n); n.querySelectorAll('[src],[srcset],[poster],[href],[*|href]').forEach(fix); } });
  })).observe(document.documentElement, { subtree: true, childList: true, attributes: true, attributeFilter: ['src', 'srcset', 'poster', 'href', 'xlink:href'] });
})();
'''


def main():
    ap = argparse.ArgumentParser(description='Build the Artasy website into one html file.')
    ap.add_argument('--out', default=str(WEB / 'dist' / 'Artasy-website.html'))
    out = Path(ap.parse_args().out)

    used = set()                    # files already written into the page or the css as data addresses (so they are not kept twice)

    def local(ref):                 # the file a reference points to, if it is one of ours
        ref = ref.strip().strip('\'"').split('?')[0].split('#')[0]
        if not ref or re.match(r'^([a-zA-Z][a-zA-Z0-9+.-]*:|//)', ref):
            return None
        return ref if (WEB / ref).is_file() else None

    def uri(rel):
        path = WEB / rel
        if path.suffix.lower() not in MIME:
            sys.exit('build_single.py does not know the file type of %s: add it to MIME' % rel)
        used.add(rel)
        return 'data:%s;base64,%s' % (MIME[path.suffix.lower()], base64.b64encode(path.read_bytes()).decode('ascii'))

    page = (WEB / 'index.html').read_text(encoding='utf-8')

    # 1. pictures written straight into the page (the first screen)
    def one(m):
        rel = local(m.group('v'))
        if not rel or rel.endswith('.js'):
            return m.group(0)
        return '%s%s=%s%s%s' % (m.group('sp'), m.group('n'), m.group('q'), uri(rel), m.group('q'))

    def many(m):                    # srcset: "address 1100w, address 1920w"
        parts = []
        for cand in m.group('v').split(','):
            bits = cand.split()
            rel = local(bits[0]) if bits else None
            parts.append(' '.join(([uri(rel)] if rel else bits[:1]) + bits[1:]))
        return '%s%s=%s%s%s' % (m.group('sp'), m.group('n'), m.group('q'), ', '.join(parts), m.group('q'))

    page = re.sub(r'(?P<sp>\s)(?P<n>src|poster)=(?P<q>["\'])(?P<v>[^"\']+)(?P=q)', one, page)
    page = re.sub(r'(?P<sp>\s)(?P<n>srcset)=(?P<q>["\'])(?P<v>[^"\']+)(?P=q)', many, page)

    # 2. the fonts travel inside the css, so their preload lines go
    page = re.sub(r'[ \t]*<link rel="preload"[^>]*href="([^"]+)"[^>]*>[ \t]*\n?', lambda m: '' if local(m.group(1)) else m.group(0), page)

    # 3. the css, with its fonts and pictures as data addresses
    css = (WEB / 'style.css').read_text(encoding='utf-8')
    css = re.sub(r'url\(([^)]+)\)', lambda m: 'url("%s")' % uri(local(m.group(1))) if local(m.group(1)) else m.group(0), css)
    page, n = re.subn(r'<link rel="stylesheet" href="style\.css[^"]*">', lambda m: '<style>\n%s\n</style>' % css, page)
    if n != 1:
        sys.exit('the page no longer has the <link> to style.css that build_single.py replaces')

    # 4. the files the scripts load by themselves (pictures, sounds, the QR library) go in blocks, before the first script
    blocks, size = [], 0
    for path in sorted(WEB.rglob('*')):
        rel = path.relative_to(WEB).as_posix()
        if (not path.is_file() or rel.split('/')[0] in SKIP_DIRS or rel.startswith('fonts/') or rel in used
                or path.name in SKIP_FILES or path.name.startswith(('.', 'OFL-'))):
            continue
        if path.suffix.lower() not in MIME:
            sys.exit('build_single.py does not know the file type of %s: add it to MIME' % rel)
        blocks.append('<script type="application/x-asset" data-path="%s" data-type="%s">%s</script>\n'
                      % (html.escape(rel), MIME[path.suffix.lower()], base64.b64encode(path.read_bytes()).decode('ascii')))
        size += path.stat().st_size

    # 5. the scripts, written into the page
    first = [True]

    def script(m):
        rel = local(m.group(1))
        if not rel:
            return m.group(0)
        js = (WEB / rel).read_text(encoding='utf-8')
        if rel == 'app.js':
            js, k = re.subn(r"new URL\('get\.html', location\.href\)\.href", lambda _: "'%s'" % SMART, js)
            if k != 1:
                sys.exit('app.js no longer has the QR address line that build_single.py changes: update tools/build_single.py')
        js = js.replace('</script', '<\\/script').replace('<!--', '<\\!--')
        head = ''
        if first[0]:
            head, first[0] = ''.join(blocks) + '<script>' + LOADER + '</script>\n', False
        return head + '<script>\n' + js + '\n</script>'

    page = re.sub(r'<script src="([^"]+)"></script>', script, page)
    if first[0]:
        sys.exit('the page has no local <script src> to put the files before')

    # 6. the licence of the fonts, kept with them
    lic = '\n\n'.join(p.read_text(encoding='utf-8') for p in sorted((WEB / 'fonts').glob('OFL-*.txt')))
    page = page.replace('</body>', '<script type="text/plain" id="licenses">\n%s\n</script>\n</body>' % lic.replace('</script', '<\\/script'), 1)
    page = page.replace('<head>', '<head>\n  <!-- Artasy website in one file, built %s by tools/build_single.py from the folder of the site. -->' % datetime.date.today().isoformat(), 1)

    left = re.findall(r'\s(?:src|srcset|href|poster)="((?:img|audio|fonts|vendor)/[^"]*)"', page[:page.find('<script type="application/x-asset"')])
    if left:
        print('WARNING: the page still points to files outside it:', left)

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    print('%s: %.1f MB (%d files kept in blocks, %.1f MB; %d written into the page and css)' % (out, out.stat().st_size / 1048576, len(blocks), size / 1048576, len(used)))


if __name__ == '__main__':
    main()
