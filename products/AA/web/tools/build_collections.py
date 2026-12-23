#!/usr/bin/env python3
"""Build the collection data and images of the Artasy website from the admin dump.

Input : data/admin_collections.txt   (made with tools/admin_dump.js, see the README)
        data/picture_titles.json     (picture id -> title)
Output: collections-data.js          (story, artist and pictures of every collection)
        img/col/b<id>.webp, img/col/b<id>-s.webp   (banner: large for the pop-up, small for the card)
        img/col/p/<picture id>.webp                (the pictures, 512 px at most)

Images come from the public Artasy image server (data.artasy.net); downloads are cached in the temp folder, and
files already built are skipped unless you pass --force. Needs Pillow (pip install pillow).
"""
import concurrent.futures as cf
import io
import json
import os
import re
import sys
import tempfile
import urllib.request

from PIL import Image

WEB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CDN = 'https://data.artasy.net/uploads/'
CACHE = os.path.join(tempfile.gettempdir(), 'artasy_cdn_cache')
FORCE = '--force' in sys.argv


def plain(s):                                                     # the site uses a plain hyphen, never the long dashes
    return re.sub(r'\s*[–—]\s*', ' - ', s)


# Names of pictures that the page rewrites (nothing else of the admin text is changed, and artists' own words are never touched).
# The brand direction of 06/11/2026 keeps two things off the site: the word "healing" (medical and therapy words are banned) and any mention of children.
# The app keeps the original names; to show one as it is, delete its line here and run this tool again (it builds only the data file, nothing is downloaded).
TITLE_FIXES = {
    'Soft Healing Hour for Hugging Bears': 'Soft Hour for Hugging Bears',
    'Prosperity Child with Rooster and Lotus': 'Prosperity with Rooster and Lotus',
    'Cultural Gathering with Child and Stylized Nature': 'Cultural Gathering with Stylized Nature',
    'Vietnamese Mother and Child Portrait': 'Vietnamese Family Portrait',
    "A Child's Whimsical Outdoor Scene": 'A Whimsical Outdoor Scene',
    'Whimsical Teacup Child': 'Whimsical Teacup Dreamer',
    "Child's Dream on a Moonlit Petal": 'A Dream on a Moonlit Petal',
    "A Child's Whimsical Garden Adventure": 'A Whimsical Garden Adventure',
    'Child on a Snail in a Whimsical Mushroom Forest': 'A Snail Ride in a Whimsical Mushroom Forest',
    'A child reading in a whimsical night lantern': 'Reading in a whimsical night lantern',
}


def title(s):
    s = plain(s)
    return TITLE_FIXES.get(s, TITLE_FIXES.get(s.replace('’', "'"), s))


def read_dump(path):
    cols, pics, artists = [], {}, []
    for line in open(path, encoding='utf-8').read().split('\n'):
        p = line.split('|')
        if p[0] == 'C':
            cols.append({'id': int(p[1]), 'order': int(p[2]), 'name': p[3], 'banner': p[5], 'desc': '|'.join(p[6:])})
        elif p[0] == 'P':
            ids = [i for i in (p[2].split(',') if p[2] else []) if i]
            pics[int(p[1])] = list(dict.fromkeys(ids))           # the admin lists a few pictures twice
        elif p[0] == 'A':
            artists.append({'name': p[2], 'cols': [int(c) for c in p[3].split(',') if c], 'bio': p[4]})
    return cols, pics, artists


def fetch(url):
    path = os.path.join(CACHE, url.replace(CDN, '').replace('/', '_'))
    if not os.path.exists(path):
        os.makedirs(CACHE, exist_ok=True)
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                open(path, 'wb').write(urllib.request.urlopen(req, timeout=90).read())
                break
            except Exception:
                if attempt == 2:
                    raise
    return open(path, 'rb').read()


def flat(im):                                                     # transparent parts become white paper
    if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
        im = im.convert('RGBA')
        bg = Image.new('RGBA', im.size, (255, 255, 255, 255))
        bg.alpha_composite(im)
        return bg.convert('RGB')
    return im.convert('RGB')


def save(im, path, width=None, box=None, quality=80):
    if os.path.exists(path) and not FORCE:
        return
    im = im.copy()
    if width and im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    if box:
        im.thumbnail((box, box), Image.LANCZOS)
    im.save(path, 'WEBP', quality=quality, method=6)


def build_banner(c):
    if not FORCE and all(os.path.exists(os.path.join(WEB, 'img', 'col', 'b%d%s.webp' % (c['id'], s))) for s in ('', '-s')):
        return                                                    # already built: no download needed
    im = flat(Image.open(io.BytesIO(fetch(CDN + 'collections/banners/' + c['banner']))))
    save(im, os.path.join(WEB, 'img', 'col', 'b%d.webp' % c['id']), width=1200, quality=80)
    save(im, os.path.join(WEB, 'img', 'col', 'b%d-s.webp' % c['id']), width=640, quality=78)


def build_picture(pid):
    if not FORCE and os.path.exists(os.path.join(WEB, 'img', 'col', 'p', pid + '.webp')):
        return
    im = flat(Image.open(io.BytesIO(fetch(CDN + 'pictures/%s/image_full_color.png' % pid))))
    save(im, os.path.join(WEB, 'img', 'col', 'p', pid + '.webp'), box=512, quality=82)


def main():
    cols, pics, artists = read_dump(os.path.join(WEB, 'data', 'admin_collections.txt'))
    titles = json.load(open(os.path.join(WEB, 'data', 'picture_titles.json'), encoding='utf-8'))
    by_col = {c: a for a in artists for c in a['cols']}
    os.makedirs(os.path.join(WEB, 'img', 'col', 'p'), exist_ok=True)

    out = []
    for c in cols:
        ids = pics.get(c['id'], [])
        if not ids:                                              # an empty collection is not shown
            continue
        a = by_col.get(c['id'])
        out.append({'id': c['id'], 'order': c['order'], 'name': plain(c['name']), 'artist': plain(a['name']) if a else '',
                    'desc': plain(c['desc']), 'bio': plain(a['bio']) if a else '', 'pics': [[i, title(titles.get(i, ''))] for i in ids]})
    missing = [i for c in out for i, t in c['pics'] if not t]
    if missing:
        print('no title for', len(missing), 'pictures:', missing[:8])

    with cf.ThreadPoolExecutor(8) as ex:
        list(ex.map(build_banner, [c for c in cols if c['id'] in {o['id'] for o in out}]))
        list(ex.map(build_picture, sorted({i for c in out for i, _ in c['pics']})))

    head = ('/* Artasy collections: the story and the pictures behind each one.\n'
            ' * Generated by tools/build_collections.py from data/admin_collections.txt (the Artasy admin). Do not edit by hand. */\n')
    body = ',\n'.join(json.dumps(c, ensure_ascii=False, separators=(',', ':')) for c in out)
    open(os.path.join(WEB, 'collections-data.js'), 'w', encoding='utf-8').write(head + 'window.ARTASY_COLLECTIONS = [\n' + body + '\n];\n')
    print('%d collections, %d pictures' % (len(out), sum(len(c['pics']) for c in out)))


if __name__ == '__main__':
    main()
