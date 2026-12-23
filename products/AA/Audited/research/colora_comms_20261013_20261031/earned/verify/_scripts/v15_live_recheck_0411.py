#!/usr/bin/env python3
"""Kiem chung doc lap (earned) - doc lai TRUC TIEP ngay 2026-11-04 (khong dang nhap, khong AppTweak/Sensor Tower):
 A. trang tinh: Verge, MWM, App Store US, story Apple, ban tin Didi (archive/sitemap/feed), blog Ohuhu (Atom + sitemap), didiplums.com, Bright Agency
 B. duong doc lap bang feed/API cong khai: Verge WP REST search, Medium tag feed, Substack search API, Product Hunt Atom, Bluesky searchPosts,
    Mastodon tag timeline, TikTok oEmbed (bai Claire), Wayback availability (Product Hunt)
 C. IG embed @ohuhuart (like/binh luan hom nay)
Ket qua gop vao verify/recheck_20261104.json (khong luu ten/ten tai khoan nguoi dung thuong)."""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import time
import urllib.parse as up
import xml.etree.ElementTree as ET
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
AA = VERIFY.parents[4]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned_verify" / "static0411"
MEDIA.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
S = requests.Session()
S.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora|didi\s*plums|didiplums|ume\s*labs", re.I)
APPW = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora", re.I)
OUT: dict = {"read_date": "2026-11-04", "static": {}, "feeds": {}}
W0 = dt.datetime(2026, 10, 13, tzinfo=dt.timezone.utc)
W1 = dt.datetime(2026, 11, 1, tzinfo=dt.timezone.utc)


def get(name, url, **kw):
    try:
        r = S.get(url, timeout=kw.pop("timeout", 45), allow_redirects=True, **kw)
    except Exception as e:  # noqa: BLE001
        print(f"[{name}] EXC {type(e).__name__}: {str(e)[:140]}")
        return None
    (MEDIA / f"{name}.page").write_bytes(r.content)
    return r


def strip(page):
    page = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", page)
    t = re.sub(r"(?s)<[^>]+>", " ", page)
    return re.sub(r"\s+", " ", re.sub(r"&nbsp;|&#160;", " ", t))


def metas(page):
    out = {}
    for m in re.finditer(r'<meta[^>]+(?:property|name)="([^"]+)"[^>]+content="([^"]*)"', page):
        if any(t in m.group(1) for t in ("time", "date", "modified", "published")):
            out.setdefault(m.group(1), m.group(2))
    for m in re.finditer(r'"(datePublished|dateModified|dateCreated)"\s*:\s*"([^"]+)"', page):
        out.setdefault("ld_" + m.group(1), m.group(2))
    return out


def rec(sec, name, **kw):
    OUT[sec][name] = kw
    print(f"[{name}]", json.dumps(kw, ensure_ascii=False)[:600], flush=True)


def static_pages():
    urls = {
        "verge": "https://vergemagazine.co.uk/ohuhu-launches-2026-christmas-advent-calendar-with-72-art-markers-and-festive-diy-projects/",
        "mwm": "https://mwm.ai/apps/colora-coloring-community/6755427681",
        "appstore_us": "https://apps.apple.com/us/app/colora-adult-coloring-book/id6755427681",
        "apple_story": "https://apps.apple.com/us/story/id1681919189",
        "beehiiv_sitemap": "https://didiplums.beehiiv.com/sitemap.xml",
        "beehiiv_feed": "https://didiplums.beehiiv.com/feed",
        "beehiiv_rss": "https://didiplums.beehiiv.com/rss",
        "beehiiv_archive": "https://didiplums.beehiiv.com/archive?page=1",
        "ohuhu_atom": "https://ohuhu.com/blogs/news.atom",
        "ohuhu_sitemap": "https://ohuhu.com/sitemap_blogs_1.xml",
        "didiplums_home": "https://didiplums.com/",
        "didiplums_ohuhu": "https://didiplums.com/ohuhu",
    }
    for name, url in urls.items():
        r = get(name, url)
        if r is None:
            continue
        body = r.text
        t = strip(body)
        info = {"http": r.status_code, "len": len(body), "final": r.url[:120], "colora_word": len(re.findall(r"(?<![A-Za-z])colora(?![A-Za-z])", t, re.I)), "didi": len(re.findall(r"didi", t, re.I))}
        if "sitemap" in name or "atom" in name or "feed" in name or "rss" in name:
            locs = re.findall(r"<loc>([^<]+)</loc>\s*(?:<lastmod>([^<]+)</lastmod>)?", body)
            info["n_loc"] = len(locs)
            dated = sorted([(m, u) for u, m in locs if m], reverse=True)[:4]
            info["newest_lastmod"] = dated
            ent = re.findall(r"<entry>.*?</entry>", body, re.S)
            if ent:
                ds = []
                for e in ent:
                    pub = re.search(r"<published>([^<]+)</published>", e)
                    ttl = re.search(r"<title[^>]*>(.*?)</title>", e, re.S)
                    ds.append((pub.group(1) if pub else "", re.sub(r"<[^>]+>", "", ttl.group(1)).strip()[:70] if ttl else ""))
                info["n_entries"] = len(ent)
                info["entries_top5"] = sorted(ds, reverse=True)[:5]
                info["entries_in_window"] = [d for d in ds if d[0] and W0 <= dt.datetime.fromisoformat(d[0].replace("Z", "+00:00")) < W1]
            items = re.findall(r"<item>.*?</item>", body, re.S)
            if items:
                ds = []
                for e in items:
                    pub = re.search(r"<pubDate>([^<]+)</pubDate>", e)
                    ttl = re.search(r"<title[^>]*>(.*?)</title>", e, re.S)
                    ds.append((pub.group(1) if pub else "", re.sub(r"<[^>]+>|<!\[CDATA\[|\]\]>", "", ttl.group(1)).strip()[:70] if ttl else ""))
                info["n_items"] = len(items)
                info["items_top5"] = ds[:5]
        else:
            info["metas"] = {k: v[:70] for k, v in metas(body).items()}
        if name == "appstore_us":
            m = re.search(r'"ratingCount"\s*:\s*(\d+)', body) or re.search(r'(\d[\d,]*)\s*Ratings', t)
            v = re.search(r'"ratingValue"\s*:\s*([\d.]+)', body)
            info["ratingCount"] = m.group(1) if m else None
            info["ratingValue"] = v.group(1) if v else None
            i = t.find("not affiliated")
            info["not_affiliated_sentence"] = t[max(0, i - 40): i + 90] if i >= 0 else None
            info["has_editors_choice_text"] = bool(re.search(r"Editors.? Choice", t))
        if name == "mwm":
            for key in ("Color Pop", "AF10", "Ume Labs", "Downloads", "Total Ratings"):
                info["has_" + key.replace(" ", "_")] = key.lower() in t.lower()
            m = re.search(r"Total Ratings\s*([\d,]+)", t)
            info["total_ratings_text"] = m.group(1) if m else None
            m = re.search(r"Downloads\s*([\d.,]+[kKmM]?\+?)", t)
            info["downloads_text"] = m.group(1) if m else None
        if name == "verge":
            m = re.search(r"Priced at (£[\d.,]+)", t)
            info["price"] = m.group(1) if m else None
            info["comments_text"] = re.findall(r"(\d+)\s+Comments?", t)[:2]
        if name == "apple_story":
            apps = re.findall(r'"name"\s*:\s*"([^"]{3,70})"', body)
            info["n_names_in_json"] = len(apps)
        rec("static", name, **info)


def feeds():
    # Verge WP REST search
    for q in ("colora", "didi plums", "coloring app"):
        r = get(f"verge_wp_{q.replace(' ', '_')}", "https://vergemagazine.co.uk/wp-json/wp/v2/search?search=" + up.quote(q) + "&per_page=20&_fields=id,title,url,subtype")
        if r is not None:
            try:
                d = r.json()
                rec("feeds", f"verge_wp_search[{q}]", http=r.status_code, n=len(d) if isinstance(d, list) else None, sample=[(x.get("title"), x.get("url")) for x in (d if isinstance(d, list) else [])[:5]])
            except Exception:  # noqa: BLE001
                rec("feeds", f"verge_wp_search[{q}]", http=r.status_code, nonjson=r.text[:120])
    # Medium tag feeds
    for tag in ("colora", "coloraapp", "colora-app", "didiplums", "coloring-app", "adult-coloring"):
        r = get(f"medium_{tag}", f"https://medium.com/feed/tag/{tag}")
        if r is not None:
            items = re.findall(r"<item>.*?</item>", r.text, re.S)
            hits = [re.sub(r"<[^>]+>|<!\[CDATA\[|\]\]>", "", re.search(r"<title>(.*?)</title>", i, re.S).group(1))[:80] for i in items if WORD.search(i)]
            pubs = [re.search(r"<pubDate>([^<]+)</pubDate>", i).group(1) for i in items if re.search(r"<pubDate>", i)]
            rec("feeds", f"medium[{tag}]", http=r.status_code, n_items=len(items), newest=pubs[:1], oldest=pubs[-1:], word_hits=hits[:5])
    # Substack
    for q in ("colora", "colora app coloring", "didi plums"):
        r = get(f"substack_{q.replace(' ', '_')}", "https://substack.com/api/v1/post/search?query=" + up.quote(q) + "&page=0&includePlatformResults=true")
        if r is not None:
            try:
                d = r.json()
                res = d.get("results") or []
                rec("feeds", f"substack[{q}]", http=r.status_code, n=len(res), sample=[(x.get("title"), x.get("post_date")) for x in res[:4]])
            except Exception:  # noqa: BLE001
                rec("feeds", f"substack[{q}]", http=r.status_code, nonjson=r.text[:100])
    # Product Hunt Atom
    r = get("producthunt_feed", "https://www.producthunt.com/feed")
    if r is not None:
        ent = re.findall(r"<entry>.*?</entry>", r.text, re.S)
        pubs = sorted(re.findall(r"<published>([^<]+)</published>", r.text))
        rec("feeds", "producthunt_feed", http=r.status_code, n_entries=len(ent), oldest=pubs[:1], newest=pubs[-1:], word_hits=[1 for e in ent if WORD.search(e)])
    # Bluesky
    for q in ("colora app", "colora coloring", "didi plums"):
        u = "https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts?q=" + up.quote(q) + "&since=2026-10-13T00:00:00Z&until=2026-11-01T00:00:00Z&limit=100&sort=latest"
        r = get(f"bsky_{q.replace(' ', '_')}", u)
        if r is not None:
            try:
                d = r.json()
                posts = d.get("posts") or []
                hits = [{"at": p.get("indexedAt"), "text": ((p.get("record") or {}).get("text") or "")[:160]} for p in posts if WORD.search((p.get("record") or {}).get("text") or "")]
                rec("feeds", f"bluesky[{q}]", http=r.status_code, n=len(posts), word_hits=hits[:6], err=(d.get("error"), d.get("message")) if "error" in d else None)
            except Exception:  # noqa: BLE001
                rec("feeds", f"bluesky[{q}]", http=r.status_code, nonjson=r.text[:140])
    # Mastodon tag timelines
    for inst in ("mastodon.social", "mastodon.art"):
        for tag in ("colora", "coloraapp", "didiplums", "coloringapp", "digitalcoloring"):
            r = get(f"masto_{inst}_{tag}", f"https://{inst}/api/v1/timelines/tag/{tag}?limit=40")
            if r is None:
                continue
            try:
                d = r.json()
            except Exception:  # noqa: BLE001
                rec("feeds", f"mastodon[{inst}/{tag}]", http=r.status_code, nonjson=r.text[:100])
                continue
            if not isinstance(d, list):
                rec("feeds", f"mastodon[{inst}/{tag}]", http=r.status_code, resp=str(d)[:120])
                continue
            inw = [x for x in d if x.get("created_at") and W0 <= dt.datetime.fromisoformat(x["created_at"].replace("Z", "+00:00")) < W1]
            hits = [{"at": x.get("created_at"), "text": re.sub(r"<[^>]+>", " ", x.get("content") or "")[:160]} for x in d if WORD.search(re.sub(r"<[^>]+>", " ", x.get("content") or ""))]
            rec("feeds", f"mastodon[{inst}/{tag}]", http=r.status_code, n=len(d), newest=(d[0].get("created_at") if d else None), in_window=len(inw), word_hits=hits[:4])
    # TikTok oEmbed (bai Claire)
    for u in ("https://www.tiktok.com/@claire_colors/photo/7691545769190624542", "https://www.tiktok.com/@claire_colors/video/7691545769190624542"):
        r = get("tt_oembed", "https://www.tiktok.com/oembed?url=" + up.quote(u, safe=""))
        if r is not None:
            rec("feeds", "tiktok_oembed", url=u[-60:], http=r.status_code, body=r.text[:420])
    # Wayback availability: Product Hunt
    for u in ("producthunt.com/products/colora", "producthunt.com/search?q=colora"):
        r = get("wayback", "https://archive.org/wayback/available?url=" + up.quote(u, safe=""))
        if r is not None:
            rec("feeds", f"wayback[{u}]", http=r.status_code, body=r.text[:200])


def ig_embed():
    r = get("ig_embed", "https://www.instagram.com/p/DfEnWX4z8Kz/embed/captioned/")
    if r is None:
        return
    b = r.text
    t = strip(b)
    likes = re.findall(r"([\d,\.]+[KkMm]?)\s+likes", t)
    cm = re.findall(r"View all ([\d,\.]+[KkMm]?) comments", t) or re.findall(r"([\d,\.]+)\s+comments", t)
    fol = re.findall(r"([\d,\.]+[KkMm]?)\s+followers", t)
    rec("static", "ig_embed_ohuhuart_DfEnWX4z8Kz", http=r.status_code, likes=likes[:2], comments=cm[:2], followers=fol[:2], edited=re.findall(r"Edited\s*[·•]\s*\w+", t)[:2], len=len(b))
    # shortcode -> media id -> timestamp
    code = "DfEnWX4z8Kz"
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
    n = 0
    for ch in code:
        n = n * 64 + alphabet.index(ch)
    ms = (n >> 23) + 1314220021721
    rec("static", "ig_shortcode_decode", shortcode=code, media_id=n, utc=dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    tid = 7691545769190624542
    rec("static", "tiktok_id_decode", id=tid, utc=dt.datetime.fromtimestamp(tid >> 32, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))


if __name__ == "__main__":
    static_pages()
    ig_embed()
    feeds()
    (VERIFY / "recheck_20261104.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
    print("saved recheck_20261104.json")
