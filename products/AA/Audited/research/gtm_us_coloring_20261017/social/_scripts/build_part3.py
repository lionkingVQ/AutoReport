# Dựng creator_programs.csv + seeding_signals.csv. Văn bản tiếng Việt có dấu.
import sys, json, csv, re, pathlib, datetime as dt, statistics, collections, glob, itertools
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/social")
RAW = OUT / "_raw"
READ = "2026-10-17"
CUT = "2026-07-18"
NF = "NOT FOUND"


def jl(p):
    out = []
    p = pathlib.Path(p)
    if p.exists():
        for l in p.read_text(encoding="utf-8").split(chr(10)):
            if l.strip():
                try:
                    out.append(json.loads(l))
                except Exception:
                    pass
    return out


tt = {}
for fn in ["tt/tt_videos.jsonl", "tt/tt_videos2.jsonl"]:
    for r in jl(RAW / fn):
        if r.get("url") and r.get("author"):
            tt[r["url"]] = r
tt = list(tt.values())
geo = {}
for r in jl(RAW / "geo.jsonl"):
    if r["platform"] == "tiktok":
        geo[("tt", r["handle"])] = r
    else:
        geo[("yt", r["channel_id"])] = r
yt = {}
for fn in ["yt/app_videos.jsonl", "yt/app_videos2.jsonl"]:
    for r in jl(RAW / fn):
        if "error" not in r:
            yt[(r["app"], r["id"])] = r

# ----------------------------------------------------------------- creator_programs.csv
prog = []


def P(app, name, ptype, network, url, payout, cookie, fixed, req, apply, terms, status, source, tier, conf, notes):
    prog.append({"app": app, "program_name": name, "program_type": ptype, "platform_or_network": network, "program_url": url, "commission_or_payout": payout, "cookie_or_attribution_window": cookie,
                 "fixed_fee_or_bonus": fixed, "follower_requirements": req, "application_required": apply, "terms_observed": terms, "status": status, "source": source, "date_read": READ, "tier": tier, "confidence": conf, "notes": notes})


lake_codes = []
for r in tt:
    if re.search(r"lake", r.get("desc") or "", re.I):
        m = re.findall(r"(?:code|CODE)\s*[\"“”']?([A-Z0-9]{3,10})[\"“”']?", r.get("desc") or "")
        pct = re.findall(r"(\d{1,2})\s?% off", r.get("desc") or "")
        if m or pct:
            lake_codes.append((r["author"], r.get("author_followers"), r.get("createTime"), ",".join(m), ",".join(pct), r["url"]))
lake_codes.sort(key=lambda x: x[2] or "")
pig = []
for r in tt:
    if re.search(r"pigment", r.get("desc") or "", re.I) and re.search(r"code|% off|promo|discount", r.get("desc") or "", re.I):
        pig.append((r["author"], r.get("author_followers"), r.get("createTime"), r["url"], re.sub(r"\s+", " ", r.get("desc") or "")))
print("Lake code rows:", [(a, f, d, c, p) for a, f, d, c, p, u in lake_codes])
for a, f, d, u, t in pig:
    m = re.search(r"[^.!]*(?:code|% off|promo|discount)[^.!]*", t, re.I)
    print("   PIG CAPTION:", a, d, (m.group(0)[:200] if m else t[:200]))
lake_txt = "; ".join(f"@{a} ({f:,} follower, {d}): mã '{c}'" + (f" giảm {p}%" if p else "") for a, f, d, c, p, u in lake_codes if c) or NF
pig_txt = " ; ".join(f"@{a} ({f:,} follower, {d}): " + (re.search(r"[^.!]*(?:code|% off|promo|discount)[^.!]*", t, re.I).group(0).strip()[:150] if re.search(r"(?:code|% off|promo|discount)", t, re.I) else "") for a, f, d, u, t in pig[:3]) or NF
P("Lake", "Mã giảm giá theo creator (giảm 25% gói năm) – không có trang chương trình công khai", "creator promo-code / giống affiliate (quy tắc chưa công bố)", "không rõ (không thấy Impact/PartnerStack/Refersion/Rewardful)", "NOT FOUND (không có trang chương trình)",
  "NOT FOUND (hoa hồng); khách được giảm 25% gói năm", NF, NF, NF, NF,
  f"Mã theo mẫu '<TÊN>25' xuất hiện trong caption creator TikTok: {lake_txt}. Blog chính thức có mã BLOG25 (giảm 25% gói năm; bài cập nhật 26/02/2026 theo kết quả tìm kiếm).", "đang hoạt động (mã còn được dùng 09/2026)",
  "TikTok captions (xem seeding_signals S01); https://blog.lakecoloring.com/is-the-lake-coloring-app-free/ (đọc qua tìm kiếm)", "T2", "Cao (mã tồn tại) / Thấp (điều khoản)",
  "Cách đặt mã gần như mã theo nguồn (creator/blog) → có thể đo doanh thu theo nguồn; không có bằng chứng về hoa hồng hay phí cố định. Website lakecoloring.com (nav/footer) không nhắc affiliate/ambassador/partner (T1, đọc 17/10/2026).")
P("Lake", "Giveaway phối hợp với creator (3 gói năm)", "giveaway đồng tổ chức", "TikTok", "https://www.tiktok.com/@flourishplanner (video 13/08/2026)", "n/a", "n/a", "Quà tặng: 3 gói năm Lake (theo caption)", NF, NF,
  "Creator 740k follower đăng 'GIVEAWAY with @lakecoloringapp'; lịch sử IG: giveaway 3 gói năm cùng artist (2017), pack artist hợp tác (2022), bài quảng cáo #광고 (2022)", "đang hoạt động (bài 13/08/2026)",
  "TikTok @flourishplanner (13/08/2026); Instagram posts 2017-08-18 / 2022-10-28 / 2022-07-20 (hashtag lakecoloring)", "T2", "Cao", "Chỉ nhìn thấy một phía (bài của creator); không có bằng chứng bên trả phí.")
P("Lake", "Chia doanh thu cho artist (nguồn cung nội dung, không phải chương trình quảng bá)", "artist revenue-share", "Lake trực tiếp", "https://www.lakecoloring.com", "một phần phí thuê bao chia cho artist (tỷ lệ NOT FOUND)", "n/a", NF, "tác giả nội dung, không phải người quảng bá", "chọn lọc (artist do Lake chọn)",
  "Website: 'part of your subscription fee goes directly to them' (artists)", "đang hoạt động", "https://www.lakecoloring.com (WebFetch 17/10/2026) ; https://www.lakecoloring.com/about/#artists", "T1", "Cao",
  "Artist đồng thời là nguồn nội dung IG (Meet <artist>, Book of the Week) → vừa là nguồn nội dung vừa là kênh phân phối (T4).")
P("Pigment", "Mã giảm giá trong bài của creator (premium)", "creator promo-code", "không rõ", NF, "NOT FOUND (hoa hồng); khách được giảm (xem ghi chú)", NF, NF, NF, NF, pig_txt, "đang hoạt động/không rõ",
  "; ".join(u for a, f, d, u, t in pig[:3]) or "TikTok", "T2", "Trung bình",
  "Tóm tắt tìm kiếm nhắc 'Pigment … promo code 15% off premium' và hashtag #pigmentpartner; hashtag #pigmentpartner trên Instagram CHỈ trả bài không liên quan (Eucerin/phần mềm Pigment) → không dùng làm bằng chứng. Điều khoản chương trình không thấy.")
P("Pigment", "'Pigment Creativity Challenge' hằng tháng (cộng đồng)", "community challenge (UGC)", "Instagram + YouTube + hashtag #2026<Tháng>Challenge", "https://www.instagram.com/pigment_app/", "n/a", "n/a", "Phần thưởng NOT FOUND", "không", "tự do tham gia",
  "Challenge tháng 9 'Orchards & Ocher' (winners 05/10/2026), challenge tháng 10 'Make it SPOOKY!' (05/10/2026), winners tháng 7 (29/07/2026), tháng 5 (05/06/2026)", "đang hoạt động", "Instagram @pigment_app (Graph API) ; YouTube Pixite RSS", "T1", "Cao",
  "Có chu kỳ tháng rõ ràng → công cụ giữ chân + sinh UGC; phần thưởng/điều khoản không đọc được.")
P("Pigment", "Chức danh 'College Ambassador Program Coordinator' trên trang công ty Pixite", "ambassador (chưa rõ phạm vi)", "Pixite trực tiếp", "https://pixiteapps.com/company/", NF, NF, NF, NF, NF,
  "Chỉ là tên vị trí trong danh sách đội ngũ (qua kết quả tìm kiếm); không rõ thuộc Pigment hay app khác của Pixite", "không rõ", "https://pixiteapps.com/company/ (kết quả tìm kiếm, không mở được trang)", "T3", "Thấp", "Không dùng làm bằng chứng cho chương trình quảng bá của Pigment.")
P("Color Pop: AI Coloring Book", "Chiến dịch creator (có cờ isAd) – không có trang chương trình", "bài creator trả phí / kiểu Spark (suy luận)", "TikTok", NF, NF, NF, NF, "NOT FOUND (creator từ 107k đến 2,1M follower trong mẫu)", NF,
  "5 video có nhắc Color Pop trong caption của 5 creator (122k–2,1M follower; 3 tín hiệu Mỹ, 1 CA, 1 PH) từ 26/08 đến 02/10/2026 đều có isAd=true trong dữ liệu trang TikTok (thêm 1 video 20/08/2026 gán theo trang chủ đề), caption ngắn #colorpop/#colorpopai, một video ghi #ad; 1 trang đọc được (p1rc3y) hiện nhãn 'Paid partnership' (xem seeding_signals S04)",
  "đang hoạt động (quan sát 08–10/2026)", "TikTok video pages (tt_videos2.jsonl)", "T2", "Trung bình",
  "isAd=true là cờ của nền tảng (video bị đánh dấu quảng cáo); KHÔNG cho biết người trả tiền hay mức phí. Tìm kiếm cũng ghi 1 bài #ad (31/05) và 1 bài #colorpopai #ad (01/10) trên trang chủ đề TikTok (T3).")
P("Happy Color", "Không thấy chương trình creator/affiliate công khai", "không tìm thấy", "n/a", NF, NF, NF, NF, NF, NF, "Tìm kiếm + trang store chỉ có email hỗ trợ; website xflowgames.com không có liên kết", "không thấy", "WebSearch 17/10/2026; https://xflowgames.com/", "T3", "Trung bình",
  "Đáng ghi: hợp tác IP (Godzilla, Batman) là hình thức đối tác thương hiệu, không phải chương trình creator.")
for app in ["Recolor", "Colorfy", "Colora: Adult Coloring Book"]:
    P(app, "Không thấy chương trình creator/affiliate công khai", "không tìm thấy", "n/a", NF, NF, NF, NF, NF, NF,
      "Tìm kiếm 17/10/2026 không có kết quả của chính app" + ("; Colora do người sáng lập Didi Plums (creator) tự phát triển/quảng bá: newsletter 13/03/2026; trong app có 'Ohuhu Palette Generator' (tích hợp thương hiệu bút màu – T3)" if app.startswith("Colora") else ""), "không thấy", "WebSearch 17/10/2026", "T3", "Trung bình",
      "Tìm thấy 'ColourGo' (app khác) trả $0,32/install trên FlexOffers – không phải Recolor" if app == "Recolor" else "")
for app in ["Infinity Coloring Book", "Cozy Home: Comfy Coloring Book", "Color Goods", "Zen Color", "Pixel Art - Color by Number", "Paint by Number Coloring Game"]:
    checked = app in ("Infinity Coloring Book", "Cozy Home: Comfy Coloring Book", "Color Goods")
    P(app, "Chưa tra trang chương trình riêng", "chưa tra riêng", "n/a", NF, NF, NF, NF, NF, NF,
      "Website nhà phát hành (infinitefy.pro, colorgoods.com, abovegames.com): trang chủ không có mục creator/affiliate/ambassador" if checked else "chưa quét website riêng", "không thấy / chưa tra (ngân sách)", "Playwright đọc trang chủ 17/10/2026",
      "T1" if checked else "T4", "Thấp", "'Chưa tìm' không đồng nghĩa 'không có'.")
P("Finch", "Finch Guardians (tặng gói Plus cho người khác)", "pay-it-forward gifting (không phải affiliate)", "Finch trực tiếp", "https://finchcare.com/guardians", "n/a", "n/a", NF, "không", "tự nguyện",
  "Website có nút 'Become a Finch Guardian!'; một video review YouTube nói người dùng trả tiền để tài trợ gói Plus cho người khác ('sponsored by a guardian')", "đang hoạt động", "https://finchcare.com ; YouTube video ExMEDxS review 17/12/2025 (phụ đề)", "T3", "Trung bình",
  "Trang /guardians dựng bằng JS, không đọc được nội dung; diễn giải dựa trên phụ đề video – cần xác minh.")
P("Finch", "Nhãn #FinchPartner / #ad trên bài creator TikTok", "nhãn đối tác creator (chưa rõ chương trình)", "TikTok", NF, NF, NF, NF, "creator từ ~470 đến 732k follower có dùng #FinchPartner trong mẫu", NF,
  "Caption đã đọc: @renduh (732,4k follower) và @ryry.grows (473 follower) dùng #FinchPartner; @mscrystalreview đăng 'Fake Ad for Finch #techugc'; WebSearch riêng cho 'FinchPartner' không ra trang chương trình (xem seeding_signals S07)", "không rõ", "TikTok captions + WebSearch 17/10/2026", "T2", "Thấp",
  "Có tổng kết bên thứ ba (hồ sơ GrowthMentor) nói người tư vấn đã giúp thiết lập chiến lược TikTok và quảng cáo ban đầu của Finch – chưa đọc trực tiếp (T3).")
P("Calm", "Affiliate Program (Calm Help Center)", "affiliate", "không có (danh sách chờ)", "https://support.calm.com/hc/en-us/articles/360000077354-Affiliate-Program", "NOT FOUND (không hoạt động)", NF, NF, NF, "form quan tâm / danh sách chờ",
  "Trang hỗ trợ của hãng: 'Calm does not currently have an active affiliate program'; có Affiliate Waitlist/Interest Form; hướng dẫn chia sẻ bằng Guest Passes (30 ngày dùng thử Premium miễn phí); bài ghi cập nhật '5 months ago'", "không hoạt động (đọc trực tiếp)",
  "https://support.calm.com/hc/en-us/articles/360000077354-Affiliate-Program (WebFetch trả HTTP 403; đọc lại bằng trình duyệt tự động Playwright 17/10/2026)", "T1", "Cao",
  "Thư mục bên thứ ba liệt kê điều khoản cũ: $2,00/đăng ký, cookie 7 ngày (affililist.com, affsignal.com) – T3 lịch sử, không dùng làm điều khoản hiện hành.")
P("Headspace", "Headspace affiliate (liệt kê trên FlexOffers)", "affiliate", "FlexOffers (các thư mục khác nhắc Impact)", "https://flexoffers.com/affiliate-programs/headspace-affiliate-program", "12% đăng ký tháng; 8% đăng ký năm/quà tặng; $1,60/đăng ký sinh viên", "30 ngày", "n/a", "không nêu", "có (duyệt bởi đội affiliate Headspace)",
  "'Restrictions apply'; 'All other recurring subscriptions are excluded' (trang FlexOffers)", "đang hoạt động (theo thư mục)", "https://flexoffers.com/affiliate-programs/headspace-affiliate-program (đọc 17/10/2026)", "T3", "Trung bình",
  "Các thư mục khác ghi điều khoản khác (20%/45 ngày; 5–10%; 14–40% qua Impact) → mâu thuẫn, không có trang chính thức của Headspace để đối chiếu.")
P("ColourGo (app khác, tham chiếu category)", "Incent install affiliate (US)", "offer cài đặt có thưởng (incent) qua mạng affiliate", "FlexOffers", "https://www.flexoffers.com/affiliate-programs/colourgo-android-us-incent-affiliate-program/", "$0,32/install", NF, "n/a", NF, "đăng ký FlexOffers",
  "Chương trình incent cho app tô màu; EPC $0,00 (7/30/90 ngày); cập nhật 14/02/2025; trang không rõ Active/Deactivated", "không rõ", "https://www.flexoffers.com/affiliate-programs/colourgo-android-us-incent-affiliate-program/ (đọc 17/10/2026)", "T3", "Thấp",
  "Chỉ là điểm tham chiếu 'giá incent-install trong category' (không phải app mục tiêu).")
pcols = ["app", "program_name", "program_type", "platform_or_network", "program_url", "commission_or_payout", "cookie_or_attribution_window", "fixed_fee_or_bonus", "follower_requirements", "application_required", "terms_observed", "status", "source", "date_read", "tier", "confidence", "notes"]
with (OUT / "creator_programs.csv").open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=pcols)
    w.writeheader()
    w.writerows(prog)
print("creator_programs rows", len(prog))

# ----------------------------------------------------------------- seeding_signals.csv
sig = []


def S(sid, stype, scope, platform, obs, urls, dates, n, comm, interp, conf, caveat, source, tier):
    sig.append({"signal_id": sid, "signal_type": stype, "app_or_scope": scope, "platform": platform, "observation": obs, "evidence_urls": urls, "date_range": dates, "items_count": n, "commercial_evidence": comm,
                "interpretation_tier": interp, "confidence": conf, "caveat_or_alternative_explanation": caveat, "source": source, "date_read": READ, "tier": tier})


lk = [x for x in lake_codes if x[3]]
S("S01", "promo_code_pattern", "Lake", "TikTok + blog", f"Mã giảm giá theo mẫu '<TÊN>25' (25% gói năm) trong caption của {len(lk)} creator khác nhau: " + "; ".join(f"@{a}={c} ({d}, {f:,} follower)" for a, f, d, c, p, u in lk) + "; thêm mã BLOG25 trên blog chính thức.",
  " ; ".join(u for a, f, d, c, p, u in lk), f"{lk[0][2] if lk else ''}..{lk[-1][2] if lk else ''}", len(lk), "Có: mã giảm giá trong caption (bằng chứng thương mại ở mức 'mã theo nguồn'); KHÔNG có bằng chứng về phí/hoa hồng", "T2 (quan sát) → T4 (đây là cơ chế attribution theo creator)", "Cao (mã tồn tại) / Thấp (điều khoản)",
  "Mã có thể do affiliate trả hoa hồng, gifted kèm mã, hoặc chương trình ambassador; không phân biệt được.", "TikTok pages (tt_videos*.jsonl) + https://blog.lakecoloring.com/is-the-lake-coloring-app-free/", "T2")
fl = [r for r in tt if r["author"] == "flourishplanner"]
S("S02", "giveaway_with_creator", "Lake", "TikTok", "Creator 740k follower đăng giveaway cùng @lakecoloringapp (3 gói năm) ngày 13/08/2026; lịch sử Instagram: giveaway/hợp tác artist 2017–2022 (ngoài cửa sổ 90 ngày).", fl[0]["url"] if fl else "", "2026-08-13", 1,
  "Có: caption 'GIVEAWAY with @lakecoloringapp … giving away 3 yearly memberships'; KHÔNG thấy bằng chứng trả phí", "T2", "Cao (hành động) / Thấp (phí)", "Giveaway thường do thương hiệu tài trợ quà và có thể kèm phí đăng bài.", "TikTok video page (13/08/2026)", "T2")


def toks(s):
    s = (s or "").lower()
    s = re.sub(r"https?://\S+|@\w+|#\w+", " ", s)
    s = re.sub(r"[^\w\s]", " ", s)
    return set(w for w in s.split() if len(w) > 2)


pairs = []
rows_app = [r for r in tt if r.get("desc")]
for a, b in itertools.combinations(rows_app, 2):
    if a["author"] == b["author"]:
        continue
    ta, tb = toks(a["desc"]), toks(b["desc"])
    if len(ta) < 6 or len(tb) < 6:
        continue
    j = len(ta & tb) / len(ta | tb)
    if j >= 0.6:
        pairs.append((round(j, 2), a, b))
pairs.sort(key=lambda x: -x[0])
if pairs:
    ex = pairs[:4]
    S("S03", "near_identical_captions", "Pigment (mẫu 'Cozy vibes on my iPad … using Pigment app on iPad Pro with the Apple Pencil')", "TikTok",
      "Các caption gần như giống nhau giữa các tài khoản khác nhau: " + "; ".join(f"@{a['author']} ({a.get('author_followers'):,} follower, {a.get('createTime')}) ~ @{b['author']} ({b.get('author_followers'):,} follower, {b.get('createTime')}) [Jaccard {j}]" for j, a, b in ex),
      " ; ".join(a["url"] + " , " + b["url"] for j, a, b in ex[:2]), f"{min(a.get('createTime') for j,a,b in ex)}..{max(b.get('createTime') for j,a,b in ex)}", len(pairs), "Không có bằng chứng thương mại (chỉ giống caption)",
      "T2 (giống caption) → T4 (mẫu tái sử dụng: có thể do kịch bản/brief chung hoặc sao chép)", "Trung bình", "Có thể do creator nhỏ sao chép caption của creator lớn (bắt chước) thay vì brief từ thương hiệu.", "TikTok captions (tt_videos*.jsonl)", "T2")
cp = [r for r in tt if re.search(r"color ?pop", r.get("desc") or "", re.I) and r.get("isAd")]
cp.sort(key=lambda r: r.get("createTime") or "")
if cp:
    S("S04", "platform_ad_flag_cluster", "Color Pop: AI Coloring Book", "TikTok", f"{len(cp)} video của {len(set(r['author'] for r in cp))} creator (follower {min(r['author_followers'] for r in cp):,}–{max(r['author_followers'] for r in cp):,}) đăng trong {cp[0]['createTime']}..{cp[-1]['createTime']}, đều có isAd=true; caption ngắn/chung chung (#colorpop #colorpopai), plays {min(r['plays'] for r in cp):,}–{max(r['plays'] for r in cp):,} (rất thấp so với follower): " + "; ".join(f"@{r['author']} ({r['author_followers']:,} follower, {r['plays']:,} plays)" for r in cp) + ". Quốc gia (locationCreated): vrozix/p1rc3y/lindysimp = US, cedesugc = CA, jvckcreates = PH.",
      " ; ".join(r["url"] for r in cp), f"{cp[0]['createTime']}..{cp[-1]['createTime']}", len(cp), "Có: cờ isAd=true (nền tảng) + 1 bài ghi #ad; 1 trang đọc được (p1rc3y) hiện nhãn 'Paid partnership'; không biết bên trả tiền/mức phí",
      "T2 (cờ nền tảng) → T4 (chiến dịch creator trả phí, có thể đang chạy như Spark Ads)", "Trung bình", "isAd có thể nghĩa video đang được chạy như quảng cáo (Spark) hoặc được gắn nhãn thương mại; số view công khai có thể không gồm lượt hiển thị quảng cáo.", "TikTok video pages (isAd, itemStruct) + kiểm tra nhãn hiển thị", "T2")
lk_ad = [r for r in tt if re.search(r"lake", r.get("desc") or "", re.I) and r.get("isAd")]
if lk_ad:
    S("S10", "platform_ad_flag", "Lake", "TikTok", f"{len(lk_ad)} video nhắc Lake có isAd=true: " + "; ".join(f"@{r['author']} ({r['author_followers']:,} follower, {r['createTime']}, {r['plays']:,} plays" + (", có mã giảm giá" if re.search(r'code', r.get('desc') or '', re.I) else "") + ")" for r in lk_ad) + ". Gồm cả 1 video của tài khoản chính thức @lakecoloringapp (2022) → video tự nhiên cũng bị chạy như quảng cáo.",
      " ; ".join(r["url"] for r in lk_ad), f"{min(r['createTime'] for r in lk_ad)}..{max(r['createTime'] for r in lk_ad)}", len(lk_ad), "Có: cờ isAd=true (nền tảng); bên trả tiền/mức phí không rõ", "T2 (cờ nền tảng) → T4 (video creator được dùng làm quảng cáo/Spark hoặc gắn nhãn thương mại)", "Trung bình",
      "Chỉ 1 trang đọc được nhãn hiển thị ('Paid partnership' ở video Color Pop của @p1rc3y); các trang Lake yêu cầu đăng nhập nên không đọc được nhãn hiển thị.", "TikTok video pages (isAd, itemStruct)", "T2")
tiny = []
for r in tt:
    if re.search(r"lake", r.get("desc") or "", re.I) and (r.get("author_followers") or 0) < 1000 and (r.get("createTime") or "") >= "2026-08-01":
        g = geo.get(("tt", r["author"])) or {}
        tiny.append((r, g))
if tiny:
    S("S05", "new_small_accounts_same_app", "Lake", "TikTok", f"{len(tiny)} video từ {len(set(r['author'] for r, g in tiny))} tài khoản <1.000 follower đăng về Lake trong 08–10/2026: " + "; ".join(f"@{r['author']} ({r['author_followers']} follower, bài {r['createTime']}, tạo tk {g.get('createTime') or 'n/a'})" for r, g in tiny),
      " ; ".join(r["url"] for r, g in tiny), f"{min(r['createTime'] for r,g in tiny)}..{max(r['createTime'] for r,g in tiny)}", len(tiny), "Không có", "T2 (số lượng/thời điểm) → T4 (có thể là UGC tự nhiên của người dùng nhỏ hoặc micro-creator được mời)", "Thấp–Trung bình",
      "Tài khoản nhỏ cùng đăng về app yêu thích là hành vi tự nhiên; handle như @aifreecoloring/@no_ai_coloring trùng thông điệp 'No AI art' của Lake (T4, cần xác minh thêm).", "TikTok video pages + hồ sơ (creator_geo)", "T2")
    uniq = {}
    for r, g in tiny:
        if g.get("createTime"):
            uniq[r["author"]] = g["createTime"]
    cdt = collections.defaultdict(list)
    for a, d in uniq.items():
        cdt[d].append(a)
    same = [(d, v) for d, v in cdt.items() if len(v) >= 2]
    if same:
        S("S05b", "same_day_account_creation", "Lake", "TikTok", "Hồ sơ cho thấy các tài khoản nhỏ cùng đăng về Lake được tạo cùng ngày: " + "; ".join(f"{d}: " + ", ".join("@" + x for x in v) for d, v in same) + ". Ngoài ra @no_ai_coloring (303 follower) và @no.ai.coloring (0 follower) có handle gần giống nhau (khác dấu chấm/gạch dưới).",
          " ; ".join(r["url"] for r, g in tiny if r["author"] in sum([v for d, v in same], [])), ", ".join(d for d, v in same), len(sum([v for d, v in same], [])), "Không có", "T2 (ngày tạo tài khoản) → T4 (có thể do cùng một người vận hành nhiều tài khoản)", "Trung bình",
          "Cùng ngày tạo có thể trùng hợp; không chứng minh có người trả tiền hay thương hiệu đứng sau.", "TikTok hồ sơ công khai (createTime)", "T2")
S("S06", "engagement_vs_followers", "Colora: Adult Coloring Book", "Instagram", "4 reel (15/09–29/09/2026) có like trung vị 184 trên 614 follower (30%); reel 24/09 = 485 like. Trùng thời điểm Meta Ads Mỹ của Colora bắt đầu (21/09/2026) theo bản ghi Ad Library.", "https://www.instagram.com/reel/DdsHUK-K9Ba/ ; https://www.instagram.com/reel/DdUyqWzKSBw/", "2026-09-15..2026-09-29", 4,
  "Không có bằng chứng boost/ads cho từng bài", "T4", "Thấp", "Có thể là bài được dùng làm quảng cáo (like cộng dồn), cộng đồng của người sáng lập Didi Plums đẩy sang, hoặc đơn giản là nội dung tốt.",
  "Instagram Graph API business_discovery; products/AA/Raw Data/UA/Competitor Ads/colora-20261007/manifest.csv (ngoại lệ được phép)", "T2")
fin = [r for r in tt if re.search(r"finch", r.get("desc") or "", re.I) and re.search(r"#ad\b|#finchpartner|NOT an ad|Fake Ad|techugc|ugc", r.get("desc") or "", re.I)]
S("S07", "partner_label_hashtags", "Finch", "TikTok", "Tóm tắt tìm kiếm cho thấy bài gắn #ad và #FinchPartner; trong mẫu TikTok đã đọc có caption: " + "; ".join(f"@{r['author']} ({r.get('author_followers'):,} follower, {r.get('createTime')}): {re.search(r'#ad|#finchpartner|NOT an ad|Fake Ad|techugc|ugc', r.get('desc') or '', re.I).group(0)}" for r in fin) + ". Có tài khoản chuyên làm 'UGC creator' (video mẫu 'Fake Ad for Finch #techugc'); #FinchPartner xuất hiện ở cả tài khoản 473 follower lẫn 732k follower.",
  " ; ".join(r["url"] for r in fin), "2026-07..2026-10", len(fin), "Một phần: nhãn trong caption; không có trang chương trình", "T2/T3", "Trung bình", "'UGC creator' thường làm video theo brief để thương hiệu chạy ads; không chứng minh Finch là khách hàng.", "TikTok captions + WebSearch", "T2")
S("S08", "comment_to_vote_mechanic", "Finch", "Instagram", "Bài 05/10/2026 'Micropet Madness' có 63.569 bình luận (like 42.175): người dùng bình chọn bằng cách bình luận tên micropet; micropet thắng thành quà tặng trong app (Finchoween).", "https://www.instagram.com/p/DeHYFOLE_bl/", "2026-10-05", 1,
  "Không (cơ chế tương tác nội bộ, không thanh toán)", "T2", "Cao", "Số bình luận lớn là do cơ chế 'bình luận để bình chọn', không phải tương tác tự nhiên.", "Instagram Graph API business_discovery", "T2")
inf = [r for r in tt if re.search(r"\binfini\b|infinity coloring", r.get("desc") or "", re.I)]
if inf:
    S("S09", "formulaic_micro_account_series", "Infinity Coloring Book (app 'Infini')", "TikTok",
      f"{len(inf)} video của {len(set(r['author'] for r in inf))} tài khoản nhỏ ({', '.join('@' + a for a in sorted(set(r['author'] for r in inf)))}; {inf[0].get('author_followers')} follower) với caption công thức 'App: Infini …' trong {min(r['createTime'] for r in inf)}..{max(r['createTime'] for r in inf)}; plays {min(r['plays'] for r in inf):,}–{max(r['plays'] for r in inf):,}",
      " ; ".join(r["url"] for r in inf), f"{min(r['createTime'] for r in inf)}..{max(r['createTime'] for r in inf)}", len(inf), "Không có", "T2 (số lượng/mẫu caption) → T4", "Trung bình",
      "Có thể là người dùng thật hoặc micro-creator được thương hiệu mời; caption công thức là dấu hiệu mẫu/brief có sẵn. Chưa xác nhận 'Infini' = Infinity Coloring Book của Infinitefy OU (chỉ dựa trên tên + caption 'endless coloring book').", "TikTok video pages", "T2")
allitems = []
for f in glob.glob(str(RAW / "ig_hashtags" / "*.json")):
    d = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
    for edge, v in d["edges"].items():
        for x in v:
            x = dict(x)
            x["_tag"] = d["tag"]
            allitems.append(x)


def norm(c):
    c = (c or "").lower()
    c = re.sub(r"https?://\S+", "", c)
    c = re.sub(r"@\w+", "@", c)
    c = re.sub(r"#\w+", "#", c)
    c = re.sub(r"[^a-z0-9#@ ]+", " ", c)
    return re.sub(r"\s+", " ", c).strip()


groups = collections.defaultdict(list)
for x in allitems:
    n = norm(x.get("caption"))
    if len(n) >= 18:
        groups[n].append(x)
cl = [(k, v) for k, v in groups.items() if len({y["permalink"] for y in v}) >= 3]
cl.sort(key=lambda kv: -len({y["permalink"] for y in kv[1]}))
for i, (k, v) in enumerate([kv for kv in cl if re.search(r"android app link|happycolor official|tapcolorapp", kv[0])][:4], start=1):
    pl = sorted({y["permalink"] for y in v})
    ds = sorted({(y.get("timestamp") or "")[:10] for y in v})
    S(f"S1{i}", "identical_caption_cluster", "category (app khác / Happy Color)", "Instagram hashtag", f"{len(pl)} bài có caption giống nhau (không tính hashtag/mention) '{k[:70]}…' trong hashtag {sorted({y['_tag'] for y in v})}; tài khoản không lộ ra (API hashtag không trả username).",
      " ; ".join(pl[:3]), f"{ds[0]}..{ds[-1]}", len(pl), "Không có", "T2 (giống caption) → T4", "Trung bình" if "happycolor" in k else "Cao",
      "Cụm caption 'link in the description' + chuỗi hashtag là dấu hiệu đăng bài quảng bá tự động của app nhỏ; cụm happycolor official có thể là tài khoản repost ghi nguồn.", "Instagram Graph API hashtag top/recent media", "T2")
yy = []
for r in yt.values():
    if r["app"] in ("Lake", "Finch") and (r["sponsor_snips"] or "promo_code" in r["desc_flags"]):
        yy.append(r)
if yy:
    S("S20", "youtube_promo_or_giveaway_language", "Lake/Finch", "YouTube", "Phụ đề/mô tả có ngôn ngữ khuyến mại: " + "; ".join(f"{r['channel']} ({r['subs']} subs, {r['upload_date']}): {repr(' '.join((r['sponsor_snips'][0] if r['sponsor_snips'] else r['desc_head']).split()[:15]))}" for r in yy[:5]), " ; ".join(r["url"] for r in yy[:5]), "2020-2026", len(yy),
      "Một phần (mã giảm giá / mã do nhà phát triển cấp trong giveaway)", "T2", "Trung bình", "Đoạn phụ đề có thể thuộc nhà tài trợ khác của kênh, không phải app.", "yt-dlp subtitles + description (app_videos*.jsonl)", "T2")
scols = ["signal_id", "signal_type", "app_or_scope", "platform", "observation", "evidence_urls", "date_range", "items_count", "commercial_evidence", "interpretation_tier", "confidence", "caveat_or_alternative_explanation", "source", "date_read", "tier"]
sig.sort(key=lambda s: s["signal_id"])
with (OUT / "seeding_signals.csv").open("w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=scols)
    w.writeheader()
    w.writerows(sig)
print("seeding rows", len(sig))
