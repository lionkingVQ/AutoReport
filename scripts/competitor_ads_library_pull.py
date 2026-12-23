#!/usr/bin/env python3
"""Kéo video quảng cáo đối thủ từ Meta Ad Library + TikTok Creative Center (Top Ads), tải về máy.

Cả hai nguồn đều CÔNG KHAI, không cần đăng nhập/token — chạy bằng Playwright Chromium có sẵn.
  * Meta  : facebook.com/ads/library (lọc video, đang chạy) → đọc thẻ quảng cáo → tải mp4.
  * TikTok: ads.tiktok.com Creative Center Top Ads → bắt JSON danh sách quảng cáo → tải mp4 720p.

Ví dụ:
  python scripts/competitor_ads_library_pull.py --product <MÃ> \
      --meta "<từ khoá hoặc tên đối thủ>:<MÃ NƯỚC>" --tiktok "<từ khoá>:<MÃ NƯỚC>" \
      --must-match "<regex lọc nhiễu>" --meta-count 10 --tiktok-count 10

Đầu ra: products/<MÃ>/Raw Data/UA/Competitor Ads/<nhãn>/{meta,tiktok}/*.mp4 + manifest.csv
Lưu ý: link video là link ký tên có hạn (vài giờ) — tải ngay trong lúc chạy.
"""
import argparse
import csv
import datetime as dt
import json
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import product  # noqa: E402

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

META_CARD_JS = r"""
() => {
  const out = [];
  const seen = new Set();
  const leaves = [...document.querySelectorAll('span,div')].filter(
    e => e.children.length === 0 && /^Library ID:/.test((e.textContent || '').trim()));
  for (const leaf of leaves) {
    let el = leaf, card = null;
    for (let i = 0; i < 25 && el.parentElement; i++) {
      const p = el.parentElement;
      const n = ((p.innerText || '').match(/Library ID:/g) || []).length;
      if (n !== 1) break;
      el = p; card = p;
    }
    if (!card) continue;
    const id = (leaf.textContent.match(/\d{6,}/) || [''])[0];
    if (!id || seen.has(id)) continue;
    seen.add(id);
    const v = card.querySelector('video');
    out.push({
      library_id: id,
      video_src: v ? (v.currentSrc || v.src) : null,
      poster: v ? v.poster : null,
      text: card.innerText.slice(0, 1500),
      link: (card.querySelector('a[href*="facebook.com/"]') || {}).href || null,
    });
  }
  return out;
}
"""


def slug(s, n=40):
    s = re.sub(r"[^\w\-]+", "_", s, flags=re.U).strip("_")
    return s[:n] or "x"


def download(url, dest, referer=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **({"Referer": referer} if referer else {})})
    with urllib.request.urlopen(req, timeout=120) as r, open(dest, "wb") as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
    return dest.stat().st_size


def probe_duration(path):
    ff = ROOT / "tools" / "bin" / ("ffprobe.exe" if sys.platform == "win32" else "ffprobe")
    try:
        out = subprocess.run([str(ff), "-v", "error", "-show_entries", "format=duration",
                              "-of", "default=nw=1:nk=1", str(path)],
                             capture_output=True, text=True, timeout=30).stdout.strip()
        return round(float(out), 1)
    except Exception:
        return None


def parse_meta_card(c):
    t = c["text"]
    lines = [l.strip() for l in t.split("\n") if l.strip()]
    started = next((re.sub(r"^Started running on\s*", "", l) for l in lines if l.startswith("Started running on")), "")
    adv = ""
    for i, l in enumerate(lines):
        if l == "Sponsored" and i > 0:
            adv = lines[i - 1]
            break
    body = ""
    if "Sponsored" in lines:
        body = " ".join(lines[lines.index("Sponsored") + 1:])[:400]
    return {"advertiser": adv, "started": started, "copy": body}


def pull_meta(pw, specs, must, want, outdir, rows, per_adv):
    browser = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    pg = browser.new_context(viewport={"width": 1400, "height": 2000}, locale="en-US",
                             user_agent=UA).new_page()
    got_adv = {}
    for spec in specs:
        q, country = spec.rsplit(":", 1)
        if len([r for r in rows if r["source"] == "meta"]) >= want:
            break
        url = ("https://www.facebook.com/ads/library/?active_status=active&ad_type=all"
               f"&country={country}&media_type=video&q={urllib.parse.quote(q)}&search_type=keyword_unordered")
        print(f"[meta] {q!r} / {country}", flush=True)
        try:
            pg.goto(url, wait_until="domcontentloaded", timeout=60000)
            pg.wait_for_timeout(7000)
            for _ in range(5):
                pg.mouse.wheel(0, 3500)
                pg.wait_for_timeout(2200)
            cards = pg.evaluate(META_CARD_JS)
        except Exception as e:
            print(f"  lỗi tải trang: {e}", flush=True)
            continue
        print(f"  {len(cards)} thẻ", flush=True)
        for c in cards:
            if len([r for r in rows if r["source"] == "meta"]) >= want:
                break
            if not c["video_src"] or any(r["ad_id"] == c["library_id"] for r in rows):
                continue
            info = parse_meta_card(c)
            hay = (c["text"] + " " + q).lower() if not must else c["text"].lower()
            if must and not re.search(must, hay, re.I):
                continue
            if got_adv.get(info["advertiser"], 0) >= per_adv:
                continue
            fn = outdir / "meta" / f"meta_{country}_{slug(info['advertiser'], 25)}_{c['library_id']}.mp4"
            fn.parent.mkdir(parents=True, exist_ok=True)
            try:
                size = download(c["video_src"], fn)
            except Exception as e:
                print(f"  tải lỗi {c['library_id']}: {e}", flush=True)
                continue
            got_adv[info["advertiser"]] = got_adv.get(info["advertiser"], 0) + 1
            rows.append({"source": "meta", "market": country, "query": q, "advertiser": info["advertiser"],
                         "ad_id": c["library_id"], "started": info["started"], "copy": info["copy"],
                         "duration_s": probe_duration(fn), "size_mb": round(size / 1e6, 2),
                         "ad_link": f"https://www.facebook.com/ads/library/?id={c['library_id']}",
                         "file": str(fn.relative_to(ROOT))})
            print(f"  ✓ {info['advertiser']} · {c['library_id']}", flush=True)
    browser.close()


def pull_tiktok(pw, specs, must, want, outdir, rows, per_adv, period):
    browser = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    pg = browser.new_context(viewport={"width": 1400, "height": 1400}, locale="en-US",
                             user_agent=UA).new_page()
    caps = []

    def on(r):
        if "/top_ads/v2/list" in r.url and "keyword=" in r.url:
            try:
                caps.append(r.json())
            except Exception:
                pass
    pg.on("response", on)
    got_adv = {}
    for spec in specs:
        q, region = spec.rsplit(":", 1)
        if len([r for r in rows if r["source"] == "tiktok"]) >= want:
            break
        print(f"[tiktok] {q!r} / {region}", flush=True)
        caps.clear()
        try:
            pg.goto("https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en"
                    f"?period={period}&region={region}", wait_until="networkidle", timeout=60000)
            pg.wait_for_timeout(3000)
            try:
                pg.mouse.click(1014, 406)  # đóng popup quảng bá nếu có
            except Exception:
                pass
            inp = pg.locator("input").first
            inp.fill(q)
            inp.press("Enter")
            pg.wait_for_timeout(9000)
        except Exception as e:
            print(f"  lỗi tải trang: {e}", flush=True)
            continue
        mats = [m for j in caps for m in ((j.get("data") or {}).get("materials") or [])]
        print(f"  {len(mats)} quảng cáo", flush=True)
        for m in mats:
            if len([r for r in rows if r["source"] == "tiktok"]) >= want:
                break
            vi = m.get("video_info") or {}
            url = (vi.get("video_url") or {})
            url = url.get("720p") or next(iter(url.values()), None)
            adv = m.get("brand_name") or ""
            hay = f"{m.get('ad_title','')} {adv}"
            if not url or any(r["ad_id"] == m["id"] for r in rows):
                continue
            if must and not re.search(must, hay, re.I):
                continue
            if got_adv.get(adv, 0) >= per_adv:
                continue
            fn = outdir / "tiktok" / f"tiktok_{region}_{slug(adv, 25)}_{m['id']}.mp4"
            fn.parent.mkdir(parents=True, exist_ok=True)
            try:
                size = download(url, fn, referer="https://ads.tiktok.com/")
            except Exception as e:
                print(f"  tải lỗi {m['id']}: {e}", flush=True)
                continue
            got_adv[adv] = got_adv.get(adv, 0) + 1
            rows.append({"source": "tiktok", "market": region, "query": q, "advertiser": adv,
                         "ad_id": m["id"], "started": "", "copy": (m.get("ad_title") or "")[:400],
                         "duration_s": probe_duration(fn) or vi.get("duration"),
                         "size_mb": round(size / 1e6, 2),
                         "ad_link": f"https://ads.tiktok.com/business/creativecenter/topads/{m['id']}/pc/en",
                         "file": str(fn.relative_to(ROOT)),
                         "likes": m.get("like"), "ctr_band": m.get("ctr")})
            print(f"  ✓ {adv} · {m['id']}", flush=True)
    browser.close()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True)
    ap.add_argument("--meta", action="append", default=[], help='"từ khoá:MÃ_NƯỚC" (lặp được)')
    ap.add_argument("--tiktok", action="append", default=[], help='"từ khoá:MÃ_NƯỚC" (lặp được)')
    ap.add_argument("--must-match", default="", help="regex: chỉ nhận quảng cáo có chữ khớp (lọc nhiễu)")
    ap.add_argument("--meta-count", type=int, default=10)
    ap.add_argument("--tiktok-count", type=int, default=10)
    ap.add_argument("--per-advertiser", type=int, default=3)
    ap.add_argument("--period", type=int, default=180, help="TikTok Top Ads: 7/30/180 ngày")
    ap.add_argument("--label", default="")
    a = ap.parse_args()

    from playwright.sync_api import sync_playwright
    label = a.label or f"ja-competitors_{dt.date.today():%Y%m%d}"
    outdir = product.raw_dir("UA", "Competitor Ads", label, code=a.product, ensure=True)
    rows = []
    with sync_playwright() as pw:
        if a.meta:
            pull_meta(pw, a.meta, a.must_match, a.meta_count, outdir, rows, a.per_advertiser)
        if a.tiktok:
            pull_tiktok(pw, a.tiktok, a.must_match, a.tiktok_count, outdir, rows, a.per_advertiser, a.period)
    cols = ["source", "market", "query", "advertiser", "ad_id", "started", "duration_s", "size_mb",
            "likes", "ctr_band", "copy", "ad_link", "file"]
    with open(outdir / "manifest.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(json.dumps({"out": str(outdir), "meta": sum(r["source"] == "meta" for r in rows),
                      "tiktok": sum(r["source"] == "tiktok" for r in rows)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
