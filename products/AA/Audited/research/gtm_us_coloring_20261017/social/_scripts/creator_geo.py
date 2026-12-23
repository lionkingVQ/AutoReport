# Xac dinh tin hieu quoc gia cua creator (TikTok user.region; YouTube About 'Location') + ngay tao tai khoan TikTok. Chi doc trang cong khai.
import sys, json, re, pathlib, time, datetime as dt
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT / "_raw"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"


def jl(p):
    out = []
    if p.exists():
        for l in p.read_text(encoding="utf-8").splitlines():
            try:
                out.append(json.loads(l))
            except Exception:
                pass
    return out


tt_auth = {}
for fn in ["tt/tt_videos.jsonl", "tt/tt_videos2.jsonl"]:
    for r in jl(RAW / fn):
        if r.get("author") and r.get("url"):
            tt_auth[r["author"]] = r.get("author_followers") or 0
TINY = ["aifreecoloring", "no_ai_coloring", "coloring_with_tay", "coloringwithhai", "mandyshues", "taylor_coloring", "jaydee.160", "colorwithchicle", "mscrystalreview", "paperless_planner", "bibiche4534", "amiradreamcosy", "flashcolor6", "ladytrailerlife"]
handles = [h for h, f in sorted(tt_auth.items(), key=lambda kv: -kv[1]) if f >= 5000 or h in TINY]
handles = [h for h in handles if h not in ("lakecoloringapp", "finchcare", "happy_color_official", "pigment_app", "colorpopai")]
yt = {}
for fn in ["yt/app_videos.jsonl", "yt/app_videos2.jsonl"]:
    for r in jl(RAW / fn):
        if r.get("subs") and r["subs"] >= 20000 and r.get("mentions_any") and not r.get("official_guess"):
            yt[r["channel_id"]] = (r["channel"], r["subs"])
cats = json.loads((RAW / "yt" / "category_channels.json").read_text(encoding="utf-8"))
WANT = ["Sarah Renae Clark", "Color with Kendi", "papernroses", "Grace & Lottie", "Rinchii", "Chloe Rose Art", "HalieKStudio", "sinem", "Dawn Nicole", "The Savvy Professor", "Siakula", "heylittlemoon", "Cozy K", "HappyDownloads",
        "Flourish Planner", "AllAroundAudrey", "AndromalicPlay1337", "viyaura", "Cozy Study Corner", "Genevieve", "Julie Erin", "Studio Mochi", "Elcara", "Color S'more", "ColorMeDelirious", "Cozy Study", "amity_sensei", "love, ches"]
for c in cats:
    if any(w.lower() in (c["channel"] or "").lower() for w in WANT):
        yt[c["channel_id"]] = (c["channel"], c.get("subs"))
print("tiktok handles", len(handles), "| youtube channels", len(yt), flush=True)
from playwright.sync_api import sync_playwright
out = open(RAW / "geo.jsonl", "a", encoding="utf-8")
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True)
    ctx = b.new_context(user_agent=UA, locale="en-US", viewport={"width": 1280, "height": 900})
    for h in handles:
        page = ctx.new_page()
        rec = {"platform": "tiktok", "handle": h}
        try:
            page.goto(f"https://www.tiktok.com/@{h}", wait_until="domcontentloaded", timeout=45000)
            page.wait_for_timeout(3500)
            content = page.content()
            m = re.search(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', content, re.S)
            d = json.loads(m.group(1)) if m else {}
            ui = (((d.get("__DEFAULT_SCOPE__") or {}).get("webapp.user-detail") or {}).get("userInfo")) or {}
            u = ui.get("user") or {}
            rec.update({"region": u.get("region"), "language": u.get("language"), "createTime": dt.datetime.fromtimestamp(u["createTime"], dt.timezone.utc).strftime("%Y-%m-%d") if u.get("createTime") else None,
                        "nickname": u.get("nickname"), "verified": u.get("verified"), "signature": (u.get("signature") or "")[:140].replace("\n", " "), "followers": (ui.get("stats") or {}).get("followerCount"), "videos": (ui.get("stats") or {}).get("videoCount"),
                        "bioLink": (u.get("bioLink") or {}).get("link")})
        except Exception as e:
            rec["error"] = str(e)[:120]
        page.close()
        out.write(json.dumps(rec, ensure_ascii=False) + "\n")
        out.flush()
        print("TT", h, rec.get("region"), rec.get("createTime"), rec.get("followers"), rec.get("videos"), (rec.get("signature") or "")[:50], flush=True)
        time.sleep(0.8)
    for cid, (name, subs) in yt.items():
        page = ctx.new_page()
        rec = {"platform": "youtube", "channel_id": cid, "channel": name, "subs": subs}
        try:
            page.goto(f"https://www.youtube.com/channel/{cid}/about", wait_until="domcontentloaded", timeout=45000)
            page.wait_for_timeout(3500)
            try:
                page.click("button:has-text('Accept all')", timeout=1500)
            except Exception:
                pass
            txt = page.evaluate("() => document.body.innerText")
            m = re.search(r"(?:Location|Country)\s*\n?\s*([A-Za-z .,'-]{3,40})", txt)
            j = re.search(r"Joined\s+([A-Za-z]{3,9} \d{1,2}, \d{4})", txt)
            rec.update({"location": m.group(1).strip() if m else None, "joined": j.group(1) if j else None, "len": len(txt)})
            if not m:
                rec["snippet"] = txt[:160].replace("\n", " | ")
        except Exception as e:
            rec["error"] = str(e)[:120]
        page.close()
        out.write(json.dumps(rec, ensure_ascii=False) + "\n")
        out.flush()
        print("YT", name, rec.get("location"), rec.get("joined"), rec.get("error") or "", flush=True)
        time.sleep(0.8)
    b.close()
print("DONE")
