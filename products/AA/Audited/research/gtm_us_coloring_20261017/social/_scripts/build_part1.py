# Dựng social_presence_by_app.csv từ dữ liệu thô (_raw) + các số liệu đã đọc (hardcode, có nguồn). Văn bản tiếng Việt có dấu.
import sys, json, csv, re, pathlib, datetime as dt, statistics, collections
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT / "_raw"
READ = "2026-10-17"
CUT = "2026-07-18"


def jl(p):
    p = pathlib.Path(p)
    out = []
    if p.exists():
        for l in p.read_text(encoding="utf-8").split(chr(10)):
            if not l.strip():
                continue
            try:
                out.append(json.loads(l))
            except Exception:
                pass
    return out


APPS = [
    ("Lake", "1", "Lake d.o.o.", "1183717726"), ("Pigment", "1", "Pixite Inc.", "1062006344"), ("Infinity Coloring Book", "1", "Infinitefy OU", "6752579720"),
    ("Color Pop: AI Coloring Book", "1", "MWM", "1517805311"), ("Recolor", "1", "Sumoing Ltd", "1027352017"), ("Colorfy", "1", "Wildlife Studios, Inc", "1009442510"),
    ("Cozy Home: Comfy Coloring Book", "1", "Abovegames LTD", "6741319460"), ("Color Goods", "1", "Dewela Lda", "6745823845"), ("Colora: Adult Coloring Book", "1", "AF10 S.r.l.", "6755427681"),
    ("Happy Color", "2", "X-FLOW LTD", "1407852246"), ("Zen Color", "2", "OAKEVER GAMES PTE. LTD.", "1557392270"), ("Pixel Art - Color by Number", "2", "Easybrain Ltd", "1274972321"),
    ("Paint by Number Coloring Game", "2", "OAKEVER GAMES PTE. LTD.", "1420058690"), ("Finch", "3", "Finch Care Public Benefit Corporation", "1528595748"),
    ("Calm", "3", "Calm.com, Inc.", "571800810"), ("Headspace", "3", "Headspace Inc.", "493145008")]
META = {a[0]: a for a in APPS}
rows = []


def add(app, platform, handle, status, followers, fnote, posts_total, posts_90d, cadence, mix, top, gch, link, last, notes, source, tier, conf):
    g = META[app]
    rows.append({"app": app, "group": g[1], "publisher": g[2], "ios_app_id": g[3], "platform": platform, "handle_or_url": handle, "official_status": status, "followers": followers, "followers_note": fnote,
                 "posts_total": posts_total, "posts_90d": posts_90d, "cadence_per_week_90d": cadence, "content_mix_90d": mix, "top_posts": top, "giveaway_challenge_hashtag": gch, "link_in_bio_or_site": link,
                 "last_post_date": last, "notes": notes, "source": source, "date_read": READ, "tier": tier, "confidence": conf})


NF = "NOT FOUND"
# ---------- Instagram (Graph API business_discovery, dữ liệu công khai) ----------
IG = {"Lake": "lakecoloring", "Pigment": "pigment_app", "Color Pop: AI Coloring Book": "colorpop.ai", "Recolor": "recolorapp_official", "Happy Color": "happycolor_official", "Zen Color": "zencolor.app",
      "Pixel Art - Color by Number": "pixelartcolor", "Colora: Adult Coloring Book": "colora_app", "Finch": "finchcare", "Calm": "calm", "Headspace": "headspace"}
GCH_NOTE = {
    "Lake": "Trong 90 ngày: không thấy giveaway/thử thách; có series cố định 'Did you know?', 'Book of the Week', 'Meet <artist>'; hashtag thương hiệu #lakecoloring/#lakecoloringapp. Lịch sử (2017–2022, ngoài cửa sổ 90 ngày): giveaway 3 gói năm cùng artist, bài hợp tác với artist, bài quảng cáo #광고 có mã giảm giá",
    "Pigment": "CÓ: 'Coloring Challenge' hằng tháng, có bài công bố người thắng (winners #2026JulyChallenge 29/07; challenge tháng 10 'Make it Spooky!' 05/10; winners 'Orchards & Ocher' 05/10); hashtag thương hiệu #PigmentApp",
    "Color Pop: AI Coloring Book": "Không thấy giveaway/thử thách; hashtag #colorpopai; bài hằng ngày 'Free printable coloring page on colorpop.ai'",
    "Recolor": "Không thấy (IG ngừng đăng từ 08/2023); lịch sử: sự kiện 'Rate the Recolor Event - PATHWAYS!' (08/2023)",
    "Happy Color": "Không thấy giveaway; có hợp tác IP (Godzilla 17/09, Batman: Caped Crusader 31/07) và bài tương tác 'birth month in color'; hashtag #happycolor/#happycolorapp",
    "Zen Color": "Không thấy trong 90 ngày (IG không đăng từ 17/10/2025)",
    "Pixel Art - Color by Number": "Không thấy trong 90 ngày (IG không đăng từ 22/12/2025); lịch sử: 'bonus pack' theo mùa",
    "Colora: Adult Coloring Book": "Không thấy (chỉ 4 reel từ 15/09); nội dung ngôi thứ nhất của người sáng lập",
    "Finch": "CÓ cơ chế tương tác: 'Micropet Madness' (05/10) – bình chọn bằng bình luận, micropet thắng thành quà tặng trong app; không thấy giveaway tiền/quà",
    "Calm": "Không phân tích thêm (nhóm 3)", "Headspace": "Không phân tích thêm (nhóm 3)"}
for app, user in IG.items():
    p = RAW / "ig_bd" / f"{user}.json"
    if not p.exists():
        continue
    d = json.loads(p.read_text(encoding="utf-8"))
    media = d.get("media_all", [])
    w = [x for x in media if (x.get("timestamp") or "")[:10] >= CUT]
    ts = sorted(x["timestamp"][:10] for x in media if x.get("timestamp"))
    last = ts[-1] if ts else None
    mix = collections.Counter(("REELS" if x.get("media_product_type") == "REELS" else "FEED") for x in w)
    likes = [x["like_count"] for x in w if isinstance(x.get("like_count"), int)]
    cms = [x["comments_count"] for x in w if isinstance(x.get("comments_count"), int)]
    top = sorted(w, key=lambda x: x.get("like_count") or 0, reverse=True)[:4]
    topt = " || ".join(f"{x['timestamp'][:10]} | {x.get('media_product_type')} | {x.get('like_count')} like/{x.get('comments_count')} bình luận | {x['permalink']} | {(x.get('caption') or '')[:60]!r}" for x in top)
    cad = round(len(w) / (90 / 7), 1)
    mixs = f"REELS {mix.get('REELS', 0)} / FEED {mix.get('FEED', 0)}" + (f" | like trung vị {statistics.median(likes)}, bình luận trung vị {statistics.median(cms)}" if likes else "")
    notes = f"followers {d.get('followers_count'):,}; tổng bài {d.get('media_count')}; bài mới nhất {last}; bio: {(d.get('biography') or '')[:90]!r}"
    if app == "Color Pop: AI Coloring Book":
        notes += ". Tài khoản có 31 bài, đều trong 33 ngày gần nhất (từ 14/09/2026) → khoảng 1 bài/ngày, toàn bài hình; follower 14,9k nhưng like trung vị 3 (T4: lệch giữa quy mô follower và tương tác, không kết luận)"
    if app == "Colora: Adult Coloring Book":
        notes += ". 4 reel từ 15/09 đến 29/09/2026, like trung vị 184 trên 614 follower (T4: tương tác cao bất thường so với quy mô; Meta Ads Mỹ của Colora bắt đầu 21/09/2026 theo bản ghi Ad Library, chưa có bằng chứng boost)"
    if app == "Finch":
        notes += ". Reel 16/07/2026 'Send this to the ones who brighten up your life' đạt 701.641 like (bài viral nhất trong mẫu)"
    status = "chính thức (website/store link hoặc bio khớp)" if app != "Colora: Adult Coloring Book" else "chính thức (bio link getcolora.com khớp sellerUrl)"
    add(app, "Instagram", f"@{user}", status, d.get("followers_count"), "followers_count từ Graph API business_discovery", d.get("media_count"), len(w), cad, mixs, topt, GCH_NOTE.get(app, ""), d.get("website"), last, notes,
        f"https://www.instagram.com/{user}/ (Graph API business_discovery, đọc {READ})", "T2", "Cao")
add("Colora: Adult Coloring Book", "Instagram", "@didiplums (tài khoản người sáng lập, KHÔNG phải tài khoản app)", "founder-led (bio + newsletter 13/03/2026)", 69032, "followers_count từ Graph API business_discovery", 236, NF, NF, "", "",
    "Bio: 'Spooky Nights OUT NOW', '20+ Free Color...'; đại diện bởi The Bright Agency (theo bio)", "https://linktr.ee/didiplums", NF,
    "Người sáng lập Didi Plums là nghệ sĩ/creator sách tô màu (IG 69,0K, TikTok 32,2K); app Colora có IG riêng @colora_app (614 follower).", f"https://www.instagram.com/didiplums/ (Graph API business_discovery, đọc {READ})", "T2", "Cao")
add("Infinity Coloring Book", "Instagram", "@infinitycoloringbook", "KHÁC THỰC THỂ (không phải app của Infinitefy OU)", 4, "business_discovery", 7, 0, 0, "", "", NF, "https://apps.apple.com/us/app/infinity-coloring-book/id6752816594", "2025-10-13",
    "Tài khoản này trỏ tới app id6752816594 (khác id 6752579720 của Infinitefy OU) và chỉ 4 follower → KHÔNG dùng làm kênh chính thức của app mục tiêu. Website infinitefy.pro không có liên kết mạng xã hội.", "https://www.instagram.com/infinitycoloringbook/ (Graph API) ; https://infinitefy.pro/", "T2", "Cao")
for app, note in [("Cozy Home: Comfy Coloring Book", "Đã thử: cozyhomecoloring, cozyhome.coloring, cozyhomeapp, abovegames (không có kết quả phù hợp); abovegames.com không có liên kết mạng xã hội"),
                  ("Color Goods", "Đã thử: colorgoods, colorgoods.app, color.goods, colorgoodsapp; colorgoods.com chỉ có email liên hệ"),
                  ("Colorfy", "business_discovery không đọc được @colorfyapp (có thể là tài khoản cá nhân); kết quả tìm kiếm công khai ghi khoảng 19K follower (T3); chưa xác nhận là chính thức"),
                  ("Paint by Number Coloring Game", "oakevergames.com liên kết instagram.com/oakever_games nhưng Graph API trả 'Invalid user id' (không phải tài khoản chuyên nghiệp) → không đọc được số liệu")]:
    add(app, "Instagram", NF, "NOT FOUND (không thấy ≠ không chạy)", NF, "", NF, NF, "", "", "", NF, "", "", note, "business_discovery + website nhà phát hành", "T2", "Trung bình")
# ---------- TikTok ----------
tt_prof = {}
for r in jl(RAW / "tt" / "tt_videos.jsonl") + jl(RAW / "tt" / "tt_videos2.jsonl"):
    if r.get("profile") and r.get("stats"):
        tt_prof[r["profile"]] = r
for f in (RAW / "tt").glob("profile_*.json"):
    j = json.loads(f.read_text(encoding="utf-8"))
    if j.get("stats") and j["handle"] not in tt_prof:
        tt_prof[j["handle"]] = {"profile": j["handle"], "stats": j["stats"], "verified": j.get("verified"), "createTime": j.get("createTime"), "signature": j.get("signature"), "bioLink": j.get("bioLink")}
TT = {"Lake": "lakecoloringapp", "Pigment": "pigment_app", "Color Pop: AI Coloring Book": "colorpopai", "Happy Color": "happy_color_official", "Finch": "finchcare", "Calm": "calm", "Headspace": "headspace"}
TT_NOTE = {"Lake": "Handle lấy từ bài viết của creator (tag @lakecoloringapp) + bio link lakecoloring.com. Tài khoản nhỏ nhưng nhiều creator bên thứ ba gắn thẻ (xem third_party_creator_sample.csv)",
           "Pigment": "Bio 'Share with #PigmentApp!' khớp IG; tài khoản nhỏ (740 follower)",
           "Color Pop: AI Coloring Book": "Tài khoản tạo 18/11/2025, 51 video, 536k like → tăng trưởng nhanh trong chưa đầy 1 năm (T2); tài khoản cũ @colorpop.ai (1.389 follower, 0 video, tạo 04/05/2023) không còn dùng",
           "Happy Color": "verified; bio link happycolorapp.com/link/start_color?s=tt; tài khoản tạo 30/07/2025", "Finch": "verified; bio 'THE #1 fun self care app'; link linktr.ee/finchcare", "Calm": "verified", "Headspace": "verified"}
for app, h in TT.items():
    pr = tt_prof.get(h)
    if not pr:
        continue
    st = pr["stats"]
    add(app, "TikTok", f"@{h}", "chính thức (bio/website khớp)", st.get("followerCount"), "thống kê hồ sơ từ trang công khai (TikTok làm tròn)", st.get("videoCount"), NF, NF, "", "NOT FOUND (lưới video cần đăng nhập: grid rỗng, yt-dlp lỗi 'Failed to parse JSON')",
        NF, pr.get("bioLink") or "", NF, f"tổng like {st.get('heartCount'):,}; tạo {pr.get('createTime')}; verified={pr.get('verified')}. " + TT_NOTE.get(app, ""), f"https://www.tiktok.com/@{h} (Playwright, đọc {READ})", "T2",
        "Cao" if app in ("Finch", "Calm", "Headspace", "Happy Color", "Color Pop: AI Coloring Book") else "Trung bình")
fol = None
for r in jl(RAW / "tt" / "tt_videos2.jsonl"):
    if r.get("author") == "didiplums" and r.get("author_followers"):
        fol = r["author_followers"]
        break
add("Colora: Adult Coloring Book", "TikTok", "@didiplums (tài khoản người sáng lập, KHÔNG phải tài khoản app)", "founder-led (newsletter 13/03/2026: 'I built the perfect app for us'; bio TikTok: Colora App OUT NOW)", fol if fol else NF, "authorStats từ trang video", NF, NF, NF, "",
    "xem third_party_creator_sample.csv (nhóm founder-led)", "Meta Ads Mỹ của Colora từ 21/09/2026", "https://getcolora.com", NF,
    "Colora không có tài khoản TikTok chính thức tìm thấy (đã thử getcolora, coloraapp: 0 follower). Kênh chính = tài khoản YouTube/TikTok/IG của người sáng lập Didi Plums (tìm kiếm + newsletter beehiiv).",
    "https://didiplums.beehiiv.com/p/what-if-there-was-a-place-made-only-for-color-lovers ; https://www.tiktok.com/@didiplums", "T3", "Trung bình")
for app, note in [("Recolor", "Đã thử: recolor_app (16 follower, không hoạt động), recolorapp, recolorapp_official (không tồn tại)"),
                  ("Colorfy", "Đã thử: colorfy (24 follower, cá nhân), colorfyapp (2 follower). Tài khoản @colorfyjr (312,2K follower, tạo 08/2023) là creator Brazil (bio 'Meu livro de colorir', link bán sách) dùng app Colorfy → KHÔNG phải kênh thương hiệu (đọc 17/10/2026)"),
                  ("Infinity Coloring Book", "Đã thử: infinitycoloringbook (không tồn tại)"),
                  ("Cozy Home: Comfy Coloring Book", "Đã thử: cozyhomecoloring (29 follower, 9 video, bio về marker/ASMR, tạo 28/07/2025 → nhiều khả năng là tài khoản creator, không phải app)"),
                  ("Color Goods", "Đã thử: colorgoods (1 follower, không liên quan), colorgoodsapp (không tồn tại)"), ("Zen Color", "Đã thử: zencolor (341 follower, 2 video, không liên quan rõ ràng)"),
                  ("Pixel Art - Color by Number", "Chưa thấy; chỉ thử easybrainteam (không tồn tại)"), ("Paint by Number Coloring Game", "Đã thử: oakever_games (không tồn tại)")]:
    add(app, "TikTok", NF, "NOT FOUND (không thấy ≠ không chạy)", NF, "", NF, NF, "", "", "", NF, "", "", note, "Playwright dò hồ sơ (trang công khai)", "T2", "Trung bình")
# ---------- YouTube ----------
oc = json.loads((RAW / "yt" / "official_channels.json").read_text(encoding="utf-8")) if (RAW / "yt" / "official_channels.json").exists() else {}
YTMAP = {"Lake": "Lake", "Pigment": "Pigment", "Color Pop: AI Coloring Book": "Color Pop", "Recolor": "Recolor", "Happy Color": "Happy Color", "Finch": "Finch", "Calm": "Calm", "Headspace": "Headspace", "Cozy Home: Comfy Coloring Book": "Cozy Home"}
for app, k in YTMAP.items():
    ch = (oc.get(k) or {}).get("chosen") or []
    if not ch:
        note = "Trang @ColorPopTutorials (liên kết trên colorpop.ai) không có tab video; kênh MWM (7.010 subs) là kênh công ty, không riêng Color Pop" if app.startswith("Color Pop") else "chưa thấy kênh"
        add(app, "YouTube", NF, NF, NF, "", NF, NF, "", "", "", NF, "", "", note, "yt-dlp tìm kênh + liên kết website", "T2", "Trung bình")
        continue
    v = ch[0]
    n90 = v.get("videos_90d_in_first40")
    top = " || ".join(f"{t['date']} | {t['views']} view | https://www.youtube.com/watch?v={t['id']} | {(t['title'] or '')[:60]!r}" for t in v["top"][:3])
    status = "chính thức (website/store liên kết)" if app in ("Color Pop: AI Coloring Book", "Recolor") else "chính thức (kênh trùng tên app, mô tả khớp)"
    if app == "Pigment":
        status = "chính thức (kênh Pixite – nhà phát hành; video Pigment/Zinnia chung kênh)"
    gch = "CÓ: 'Pigment Creativity Challenge' hằng tháng (tháng 9 'Orchards & Ocher', tháng 10 'Make it SPOOKY!')" if app == "Pigment" else ""
    cadence = round(n90 / (90 / 7), 1) if n90 < 15 else "≥1,2 (chặn dưới, RSS chỉ có 15 video)"
    add(app, "YouTube", f"{v['channel']} ({v['url']})", status, v.get("subs"), "channel_follower_count (yt-dlp)", NF, f"{n90} trong 15 video mới nhất (RSS)", cadence,
        "Shorts/video ngắn và tutorial (tiêu đề + #shorts)" if app in ("Lake", "Finch") else "", top, gch, "", v.get("newest"), f"trung vị view {v.get('median_views_first40')} trên 15 video mới nhất; mô tả: {v.get('desc')[:80]!r}",
        f"{v['url']} (yt-dlp + RSS feed, đọc {READ})", "T2", "Cao")
for app, note in [("Colorfy", "Chỉ thấy kênh fan ('Colorfy Coloring', 4 subs, mô tả: không sở hữu app) → không tính là chính thức"),
                  ("Colora: Adult Coloring Book", "Kênh người sáng lập @DidiPlums không có tab video khi đọc bằng yt-dlp (có thể chỉ Shorts/Live); không thấy kênh của app"),
                  ("Infinity Coloring Book", "Không tìm thấy kênh"), ("Color Goods", "Không tìm thấy kênh"), ("Zen Color", "Không tìm thấy kênh Zen Color/Oakever"),
                  ("Pixel Art - Color by Number", "Easybrain có kênh công ty ~52,9K subs (không riêng Pixel Art, không dùng làm kênh app)"), ("Paint by Number Coloring Game", "Không tìm thấy kênh")]:
    add(app, "YouTube", NF, "NOT FOUND (không thấy ≠ không chạy)", NF, "", NF, NF, "", "", "", NF, "", "", note, "yt-dlp tìm kênh (lọc loại kênh)", "T2", "Trung bình")
# ---------- Pinterest ----------
PIN = {"Pigment": ("pigment_app", 4326), "Lake": ("lakecoloring", 68), "Happy Color": ("happycolorapp", 1397), "Finch": ("finchcare", 62), "Calm": ("calm", 60632), "Headspace": ("headspace", 15520),
       "Color Pop: AI Coloring Book": ("colorpopai", 540), "Recolor": ("recolorapp", 55100)}
for app, (h, n) in PIN.items():
    extra = "Hồ sơ 156 pin, 49 board (tiêu đề 'Free Printable Coloring Pages')" if app.startswith("Color Pop") else "Không đọc được monthly views (không hiện trong trang công khai)"
    add(app, "Pinterest", f"https://www.pinterest.com/{h}/", "chính thức (tên/handle khớp; chưa đối chiếu liên kết hai chiều)" if app not in ("Calm", "Headspace", "Finch") else "chính thức (tên khớp)", n, "follower_count trong trang công khai", NF, NF, "", "", "", NF, "", "",
        extra, f"https://www.pinterest.com/{h}/ (HTTP GET + Playwright, đọc {READ})", "T2", "Trung bình")
for app in ["Colorfy", "Infinity Coloring Book", "Cozy Home: Comfy Coloring Book", "Color Goods", "Colora: Adult Coloring Book", "Zen Color", "Pixel Art - Color by Number", "Paint by Number Coloring Game"]:
    add(app, "Pinterest", NF, "NOT FOUND (chưa thấy tài khoản khớp; đã thử một số handle)", NF, "", NF, NF, "", "", "", NF, "", "", "colorfy/coloraapp/pixelartcolor trả tài khoản không liên quan (follower ~0–1)", "Pinterest dò hồ sơ", "T2", "Thấp")
# ---------- Facebook ----------
FB = {"Lake": ("lakecoloring", 4038), "Color Pop: AI Coloring Book": ("colorpopapp", 1593), "Recolor": ("recolorapp", 120378), "Pigment": ("pigmentapp", 86094), "Paint by Number Coloring Game": ("PaintByNumber.coloringbook", 1681675), "Calm": ("calm", 2206999)}
for app, (h, n) in FB.items():
    add(app, "Facebook", f"https://www.facebook.com/{h}", "chính thức (website/store liên kết)" if app in ("Lake", "Color Pop: AI Coloring Book", "Recolor", "Paint by Number Coloring Game") else "chính thức (tên khớp)", n,
        "og:description của trang công khai (facebookexternalhit)", NF, NF, "", "", "", NF, "", "", "Không đọc được nhịp đăng (không có API công khai)", f"https://www.facebook.com/{h} (HTTP GET, đọc {READ})", "T2", "Trung bình")
for app, note in [("Happy Color", "facebook.com/happycolorbynumber (từ website xflowgames.com) – kết nối bị đặt lại khi đọc"), ("Headspace", "kết nối bị đặt lại khi đọc"), ("Finch", "trang trả về không có og:description"),
                  ("Colorfy", "thử 'colorfy', 'Colorfy' không có og:description")]:
    add(app, "Facebook", "NOT FOUND (blocked)", NF, NF, "", NF, NF, "", "", "", NF, "", "", note, "HTTP GET (facebookexternalhit UA)", "T2", "Thấp")
# ---------- X ----------
for app, h in [("Lake", "lakecoloring"), ("Recolor", "recolor_app"), ("Headspace", "Headspace"), ("Color Pop: AI Coloring Book", "MWMcompany (công ty MWM)"), ("Colorfy", "wildlifestudios (công ty Wildlife)")]:
    add(app, "X (Twitter)", f"@{h}", "chính thức (liên kết trên website)", NF, "", NF, NF, "", "", "", NF, "", "", "Không có bộ đếm công khai không cần đăng nhập; endpoint syndication trả rỗng. Ưu tiên thấp cho tập trò chơi tô màu.", f"website nhà phát hành ({READ})", "T1", "Thấp")
cols = ["app", "group", "publisher", "ios_app_id", "platform", "handle_or_url", "official_status", "followers", "followers_note", "posts_total", "posts_90d", "cadence_per_week_90d", "content_mix_90d", "top_posts", "giveaway_challenge_hashtag", "link_in_bio_or_site", "last_post_date", "notes", "source", "date_read", "tier", "confidence"]
with (OUT / "social_presence_by_app.csv").open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
print("social_presence rows", len(rows), "| platforms", collections.Counter(r["platform"] for r in rows))
