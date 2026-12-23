# BÁO CÁO NGHIÊN CỨU — Hoạt động truyền thông đối thủ (9 app) | 12/08–12/09/2026

**Sản phẩm:** Mazii (MA)
**Ngày báo cáo:** 2026-09-16
**Yêu cầu bởi:** Campaign Holder - AnhBTN
**Phân tích bởi:** researcher (fan-out 6 luồng research-scout) + phản biện The Evil
**Kỳ nghiên cứu:** 12/08/2026 – 12/09/2026 (32 ngày)
**Cập nhật:** 2026-09-18 — bổ sung đo **từng kênh** cho Bunpo (YouTube + IG `bunpo_learnjapanese`) và MOJi辞書 (Bilibili + Weibo) theo yêu cầu "check từng kênh theo các hạng mục đã chốt" của Campaign Holder (xem §3.4, §3.8).
**Nguồn dữ liệu:** IG post-level qua Graph API (`products/MA/Raw Data/Social Data/Graph Voice/competitor_media_20260916.csv`, `competitor_profiles_20260916.csv`, `competitor_media_20260918.csv`) · YouTube post-level qua `yt-dlp` (`.../competitor-comms/youtube_bunpo_learnjapanese_20260918.tsv`) · Bilibili post-level qua `bilibili-api-python` (`.../competitor-comms/bilibili_mojidic_allposts_20260918.tsv`, `bilibili_mojidic_20260918.tsv`, `mojidic_cn_manifest_20260918.json`) · baseline owned Mazii (proxy 13/07–10/08 từ `Graph Harvest/posts_*`) · bản đồ kênh (`.../competitor-comms/channel_inventory_20260916.csv`) · web research công khai · KB `knowledge-base/vertical/ja/competitors.md`
**Scope:** 3 trục **Owned + Earned + Booking** + phát hiện **campaign trong kỳ**. KHÔNG gồm paid ads (Meta Ad Library) và store/ASO metrics (theo chốt của Campaign Holder). 9 đối thủ được yêu cầu: Takoboto, MOJi辞書 (MOJisho), Yomiwa, Jdict, Nihongo, MARU (hiragana), MigiiJLPT, Todaii, Bunpo. **HeyJapan** thêm vào như bối cảnh (ngoài danh sách 9 nhưng data trên đĩa + hoạt động mạnh).

> **GIỚI HẠN ĐO — đọc trước tiên (quyết định cách đọc cả báo cáo).** Dữ liệu đối thủ trong kỳ chỉ đo được trên **MỘT mặt phẳng: Instagram** (kéo qua business_discovery — chỉ đọc account IG Business công khai). Vì vậy "ai đăng nhiều trên IG" **KHÔNG** đồng nghĩa "ai dẫn dắt truyền thông": đối thủ sân nhà thật của Mazii sống ở kênh khác **chưa đo được** — Jdict (Facebook), MOJi (Weibo/RED), Bunpo (blog SEO), MARU (TikTok), **MochiKanji (chưa đo lần nào)**. Kết luận đáng tin nhất của báo cáo là **playbook chi tiết của các tài khoản đang hoạt động TRÊN IG**, KHÔNG phải bức tranh cạnh tranh đầy đủ. Mọi phát biểu "eUp mạnh nhất / áp lực nội bộ" phải đọc kèm caveat này.
>
> **Quan hệ eUp (dữ kiện, không phải tư thế định sẵn):** Migii, Todaii, HeyJapan cùng nhà eUp với Mazii → KB quy định đo như đối thủ nhưng phối hợp phân phối như nội bộ. Vế "phối hợp/phân vai" chỉ áp **sau khi leadership xác nhận** (xem §4), không dùng làm lăng kính đọc §1–§3.

---

## 0. Chốt

- **Giới hạn quyết định mọi thứ dưới đây:** báo cáo chỉ đo được trên IG. Trên IG, các tài khoản còn đăng trong kỳ là Todaii (86 bài), HeyJapan (50), Migii ID (31), Migii global (7) — đều là app nhà eUp (vốn native IG). Đây là **hệ quả của việc chỉ đo IG**, KHÔNG phải bằng chứng eUp dẫn dắt truyền thông thị trường.
- **Kết luận đáng tin nhất (playbook trên IG):** Migii mở campaign mùa thi December sớm — **"JLPT Arena · Road to JLPT December"** (gamified: thi thử IRT + leaderboard + comment-to-win, 5 vòng, ~$1.000; incentive **tiền mặt ở ID**, Premium ở global). Todaii chạy IG ~18,8 bài/tuần (100% EN) + khuyến mãi -50% (IGEN50) always-on; reach dồn vào 2 REELS viral (đọc theo **median 147**, không phải TB 1.836).
- **Vùng tối rơi đúng chỗ sát sườn Mazii nhất:** đối thủ sân nhà VN — **Jdict (FB) và MochiKanji (chưa đo)** — nằm ngoài tầm đo; 3 app đo chắc nhất lại phục vụ thị trường ít trùng Mazii nhất (Todaii=EN toàn cầu, Migii ID=Indonesia, HeyJapan=KR/TW). → Báo cáo này **chưa** trả lời được "ai đang cạnh tranh truyền thông với Mazii ở VN".
- **Cần làm TRƯỚC khi ra quyết định ngân sách:** (1) **đo blind spots** — Jdict FB, MochiKanji, TikTok/blog — ở kênh thật của họ; (2) **verify số Mazii VN IG** (hiện chỉ 15 bài dạng burst, chưa có mẫu số/reach, đo proxy ngoài kỳ) + kéo baseline Mazii **đúng kỳ**; đối chiếu dữ liệu cầu sẵn có (`community/`, `research_voice/`) xem người học Việt có còn ở IG không.
- **eUp portfolio (chỉ áp SAU khi leadership xác nhận):** nếu Migii/Todaii/HeyJapan là nội bộ → mùa December phân vai/cross-promo, tránh trùng ngân sách; nếu không → khung cạnh tranh thật.

---

## 1. Ai thực sự làm truyền thông trong kỳ

Trên **kênh đo được post-level (Instagram)**, hoạt động dồn vào 4 kênh — tất cả thuộc nhà eUp. Nhóm từ điển thuần không thấy hoạt động owned trên IG, **nhưng đó chưa phải kết luận chắc** vì kênh chính của họ chưa đo được (§5).

| # | Đối thủ | Quan hệ | Kênh owned chính | Hoạt động IG trong kỳ | Campaign trong kỳ |
|---|---|---|---|---|---|
| 1 | **Todaii** | eUp | IG (157K) + FB + YouTube | **86 bài** (~18,8/tuần) | 2 minigame JLPT + đẩy AI "Tomo Chat" |
| 2 | **HeyJapan** | eUp | IG (61K) + đa thị trường KR/TW | **50 bài** (~11/tuần) | Content anime/relatable |
| 3 | **Migii** | eUp | IG global + IG ID + FB + TikTok | **38 bài** (7 global + 31 ID) | ✅ JLPT Arena — Road to JLPT December |
| 4 | **Bunpo** | Ngoài | Video ngắn `bunpo_learnjapanese` (YouTube + IG + TikTok) + blog SEO | **YouTube 18 Shorts (14,5 triệu view) + IG 17 Reels**; kênh cũ `bunpo__app` dormant | ❌ (content engine video viral; bỏ trống mùa JLPT) |
| 5 | **Jdict** (VN) | Ngoài | FB `jdict.net` (~11K) + web | Không quan sát được (FB = vùng mù) | ❌ |
| 6 | **Yomiwa** | Ngoài | IG/FB/X/YouTube | IG tĩnh; kênh khác = vùng mù | ❌ (ra 5 bản iOS/kỳ — tín hiệu sản phẩm) |
| 7 | **Takoboto** | Ngoài | FB tĩnh (~1,4K) | Không quan sát được | ❌ |
| 8 | **MOJi辞書** | Ngoài | **Bilibili (chính)** + Weibo/RED/WeChat (TQ) | **Bilibili 38 bài** (30 graphic-text + 8 video; 95.782 view video) | ✅ 晒分季 khoe điểm + đếm ngược JLPT T12 + khoá học |
| 9 | **Nihongo** | Ngoài | Blog founder + X | Im trong kỳ; ra v1.35 ngày 14/09 (sau kỳ) | ❌ |
| 10 | **MARU** (hiragana) | Ngoài | Không có kênh riêng (IG dormant) | UGC TikTok organic | ❌ (comms ở platform MaruMori) |

> **Chỉnh so với note nhanh hôm qua:** (a) "chỉ 3 app làm owned" là **sai** — thực tế 4 kênh eUp (gồm HeyJapan bị bỏ sót) hoạt động mạnh; (b) "6 app từ điển không chạy owned" hạ xuống **"không quan sát được trên IG"** — kênh chính của họ chưa đo được. **3 mốc sát biên kỳ:** MaruMori Anniversary Sale 11/08 (trước 1 ngày) · MOJi cập nhật app 17/08 (bản store) · Nihongo v1.35 14/09 (sau kỳ 2 ngày).

---

## 2. Số Owned in-period (IG) + baseline Mazii

Số đối thủ = dữ liệu cứng Graph API in-period. Baseline Mazii = **proxy 13/07–10/08** (dữ liệu owned Mazii chưa phủ đúng kỳ — xem §5). *Engagement = like + comment công khai, **không phải reach**.*

| Kênh | Nhà | Follower | Bài | Cadence | Eng TB | Eng median |
|---|---|---:|---:|---|---:|---:|
| Todaii `@todaiijapanese` | eUp | 157.563 | 86 (in-period) | ~18,8/tuần | 1.836 | 147 |
| HeyJapan `@heyjapan_us` | eUp | 61.310 | 50 (in-period) | ~11/tuần | 435 | 56 |
| Migii ID `@migii.indonesia` | eUp | 26.999 | 31 (in-period) | ~7,0/tuần | 310 | 159 |
| Migii global `@studyjlptwithmigii_app` | eUp | 34.387 | 7 (in-period) | ~1,6/tuần | 86 | 33 |
| **Mazii FB (chính)** | — | — | 45 (proxy 28d) | ~11,2/tuần | 197 | — |
| **Mazii VN FB** | — | — | 27 (proxy 28d) | ~6,8/tuần | 118 | — |
| **Mazii JP IG** | — | — | 52 (proxy 28d) | ~13,0/tuần | 116 | — |
| **Mazii TW IG** | — | — | 19 (proxy 28d) | ~4,8/tuần | 1.087 | — |
| **Mazii VN IG** | — | — | 15 (proxy 28d) | ~3,8/tuần | **1** | — |

**Đọc nhanh (đã tránh nhầm lẫn engagement vs reach):**
- **Todaii eng TB 1.836 nhưng median chỉ 147** — **2 REELS viral chiếm ~80% tổng engagement**. Nên "REELS eng gấp ~18 lần FEED" là **trung bình bị outlier kéo, không phải pattern lặp lại được**; đọc theo median (147) sát thực tế hơn. Content viral của Todaii dựa vào **câu chuyện văn hoá + nhạc/anime** bằng tiếng Anh.
- **Migii**: kênh ID (31 bài, ER 1,15%) khoẻ hơn hẳn kênh global (7 bài, ER 0,25%); bài educational/meme thắng bài promo (từ vựng top 2.509 eng vs bài Arena 5–28 eng).
- **Mazii**: FB (chính + VN) nhịp và tương tác ổn. **VN IG eng TB 1 — CẦN VERIFY, chưa dùng ra quyết định:** con số từ 15 bài (mà ~15/19 bài cả đời tài khoản dồn vào đúng cửa sổ proxy → là đợt burst mới, không phải nền dài hạn), **không có mẫu số follower, không có reach**, và đo **ngoài kỳ**. Chưa loại được các giải thích khác (lỗi pull, kỳ trũng, người học Việt đã rời IG). Đây là số của Mazii, không phải đối thủ.

---

## 3. Hồ sơ từng đối thủ — đẩy hoạt động gì · thông điệp · tính năng · campaign

> Mỗi đối thủ theo 4 câu hỏi: (1) đẩy hoạt động truyền thông nào · (2) thông điệp gì · (3) đẩy tính năng nào · (4) có chạy campaign không. Ô "chưa đo được" = kênh chính nằm ngoài IG (§5), KHÔNG phải "không có".

### 3.1 Todaii — eUp · IG 157K + FB + YouTube (đo được: IG)
- **Đẩy hoạt động:** IG ~18,8 bài/tuần (86 bài/kỳ, 100% tiếng Anh, global); reach dồn vào REELS cảm xúc/nhạc/anime (median 147; 2 REELS viral ~80% eng). Khuyến mãi **-50% mã IGEN50** gắn 84/86 bài, mã tách theo kênh (IGEN50/FBEN50/IGBEN50) + lead magnet "Onomatopoeia Handbook". **TikTok `@todaiijapanese` + YouTube đều dormant** (TikTok bài cuối 04/2026; YouTube ngưng 12/2024) → Todaii dồn lực vào IG.
- **Thông điệp:** "học tiếng Nhật qua nội dung thật, hấp dẫn mỗi ngày" — storytelling văn hoá/con người + nhạc J-pop/anime; CTA "Download Todaii to practice Japanese reading".
- **Tính năng đẩy:** **AI "Tomo Chat"** (luyện nói/chat quanh tin tức, sửa lỗi) — đổi nhãn gói "AI Premium" → "TOMO Premium" từ ~10/09; nhắc kèm "Difference Comparison lessons", "Vocabulary Handbook".
- **Campaign:** ✅ CÓ — 2 minigame bám chu kỳ **kết quả JLPT tháng 7**: "Score Prediction Challenge" (23–27/08, 15 winners) + "JLPT Dump Checklist" (29/08–04/09, 32 participants). Chưa mở campaign JLPT December riêng.

### 3.2 HeyJapan — eUp · IG 61K + KR/TW (đo được: IG) · *ngoài danh sách 9, thêm vì data on-disk*
- **Đẩy hoạt động:** IG ~11 bài/tuần (50 bài/kỳ, 45 FEED + 5 REELS, eng TB 435, bài top 11.294). Đa thị trường KR/TW/US.
- **Thông điệp:** anime/pop-culture relatable — "cute vs yakuza Japanese", "soft boy vs red flag Japanese", nhân vật Tanjiro/Bakugo.
- **Tính năng đẩy:** không thấy đẩy tính năng cụ thể qua caption trong kỳ (chủ yếu content reach); KB: super-app khoá học.
- **Campaign:** ❌ không thấy campaign riêng trong kỳ.

### 3.3 Migii — eUp · IG global+ID + FB + TikTok (đo được: IG)
- **Đẩy hoạt động:** IG **ID mũi nhọn** (31 bài, ER 1,15%), global cầm chừng (7 bài). **TikTok `@migiijlpt`: 7 bài in-period bằng tiếng Việt** ("Tiếng Nhật tại nhà hàng/quầy thuốc/nơi công cộng", ~1,6/tuần) nhưng reach thấp (view TB 236, like TB 16). Mạng lưới: IG TW, FB `Migii.JLPTsensei` (~29K), FB VN `Migii.JLPTApp`, FB community group. **Booking = affiliate mã-theo-KOL** (WA60 @jclass.id, KONNIE @konnichiwajapan, KIEU2410 bio ID) + endorsement giáo viên + PR báo VN (thanhnien.vn).
- **Thông điệp:** educational/relatable "save-worthy" (từ vựng theo chủ đề, meme học tập); kênh ID dùng slang bản địa; bài promo chỉ đóng vai CTA (eng thấp).
- **Tính năng đẩy:** **JLPT Arena** (feature thi thử IRT trong app + Global Leaderboard).
- **Campaign:** ✅ CÓ (đậm nhất kỳ) — **"JLPT Arena · Road to JLPT December"**: 3 giai đoạn / 5 vòng 09→12, comment-to-win + Lucky Number, prize ~$1.000; incentive **ID = tiền mặt (~Rp 20 triệu)**, global = Premium.

### 3.4 Bunpo — ngoài eUp · thương hiệu video ngắn `bunpo_learnjapanese` (đo được: YouTube + IG + TikTok)
> Kênh kiểm trong kỳ: IG `bunpo__app` · IG `bunpo_learnjapanese` · YouTube `@bunpo_learnjapanese` · TikTok `@bunpo_learnjapanese`.

- **Hoạt động:** đã **bỏ kênh cũ `bunpo__app`** (đa ngôn ngữ, ngưng từ 09/2025), dồn lực sang thương hiệu mới **`bunpo_learnjapanese`** — cỗ máy **video ngắn giải trí ~4–5 bài/tuần, phát đồng loạt cùng nội dung trên YouTube Shorts + IG Reels + TikTok**.
- **Điểm nóng số liệu (theo từng kênh):**
  - **IG `bunpo__app`** (18.784 follower): **0 bài trong kỳ** — bài cuối 09/2025, dormant.
  - **IG `bunpo_learnjapanese`** (110.465 follower · 142 bài tổng): **17 Reels** · 71.641 like · 1.109 comment. *(IG không công khai view/plays qua API.)*
  - **YouTube `@bunpo_learnjapanese`** (kênh chỉ có tab Shorts): **18 Shorts · 14.521.481 view · 460.759 like**. **1 clip viral "Me Speaking English to Japanese People" (24/08) = 13,6 triệu view = 93,8%** tổng kỳ; bỏ outlier còn 17 shorts ≈ 898K view, trung vị ~34K/short.
  - **TikTok `@bunpo_learnjapanese`**: cùng nội dung/cùng lịch; bản scrape 16/09 mới bắt 1 phần (7 bài / 1,3 triệu view — **số sàn, chưa đủ**).
- **Thông điệp:** câu chủ đạo mọi bài **"🇯🇵 Love Japan? Start speaking Japanese! (Link in bio)"** (yêu Nhật → bắt đầu nói được); bài bán hàng định vị **"app GIẢI THÍCH ngữ pháp, không chỉ luyện máy móc — lộ trình từ số 0, tất cả trong một app"**.
- **Nội dung:** (a) skit hài "relatable" về Nhật & người nước ngoài nói tiếng Nhật (nhóm kéo view viral); (b) micro-lesson (phát âm sai Kowai/Kawaii, đồng âm, phương ngữ Kanto–Kansai, "How to say I LOVE YOU"). Hashtag cố định #japan #japanese #learnjapanese #bunpo.
- **Tính năng đẩy:** Grammar (giải thích) · Kanji · Listening · **Real AI conversations (nhấn mạnh nhất)** · all-in-one cho người mới.
- **Campaign:** ❌ KHÔNG có campaign JLPT-season (dù overlap JLPT) — thay vào đó là **content engine video ngắn viral** chạy đều đặn đa nền tảng.

### 3.5 Jdict (VN) — ngoài eUp · FB (~11K) + web (đo được: hạn chế; FB = vùng mù)
- **Đẩy hoạt động:** kênh chính FB `jdict.net` + web + blog (server chập chờn); trang chủ không banner/chiến dịch. **FB post-level chưa bóc được** → cadence không kết luận chắc.
- **Thông điệp:** (từ earned/listicle VN) "gọn nhẹ, tra offline/Kanji viết tay, hợp người mới".
- **Tính năng đẩy:** extension Chrome bản cuối 19/01 (trước kỳ) — không cập nhật trong kỳ.
- **Campaign:** ❓ không quan sát được (FB = vùng mù).

### 3.6 Yomiwa — ngoài eUp · IG/FB/X/YouTube đều tĩnh
- **Đẩy hoạt động:** owned dormant toàn bộ; website không blog/social. Earned nhờ OCR moat, không nhờ marketing.
- **Thông điệp:** (earned) OCR offline / nhận diện kanji khi du lịch Nhật.
- **Tính năng đẩy:** *(tín hiệu sản phẩm, không phải comms)* ra **5 bản iOS trong kỳ** (6.1.1→6.1.5) chuyển sang học gamified: XP/streak/quest, tab Grammar ~1.000 điểm, SRS. Đáng theo dõi ở tầng sản phẩm.
- **Campaign:** ❌ không.

### 3.7 Takoboto — ngoài eUp · solo dev, không truyền thông chủ động
- **Đẩy hoạt động (Owned ≈ 0):** kênh sở hữu duy nhất là **1 FB page** (`facebook.com/Takoboto-257922567700189`, ~1.405 like) — cực nhỏ so với **1,6 triệu tải Android**, gần như bỏ không. Website `takoboto.jp` chỉ là trang tải app (không blog/tin tức); không có X/YouTube/IG chính thức. **Không có bản cập nhật app trong kỳ** (v2.1.7 ra 03/06/2026, trước kỳ). Gốc: solo dev Ondrej Benovsky (Kobe, không gọi vốn) → không có bộ máy marketing.
- **Thông điệp (do cộng đồng gán, không phải tự nói):** từ điển **offline 200K+ từ**, tra kanji theo **bộ thủ**, chia động từ, pitch accent, thứ tự nét, **mining/export Anki**. Reddit gọi là công cụ tra cứu "essential".
- **Tính năng đẩy:** ❌ không chạy chiến dịch giới thiệu tính năng nào (tính năng chỉ nổi qua review/UGC) — trái ngược Migii (AI Predictor/Arena) hay Yomiwa (5 bản iOS gamified).
- **Campaign:** ❌ không minigame/mã giảm/booking/đợt đẩy nào trong kỳ.
- **Earned (điểm mạnh "truyền thông" duy nhất):** word-of-mouth organic — 96 bài Reddit 2015–2026 nằm trong resource-guide kinh điển (khen offline + Anki; chê định nghĩa tiếng Anh mơ hồ). **NHƯNG 0 bài trong kỳ 12/08–12/09** → hiện diện nền evergreen, không phải hoạt động trong kỳ.

### 3.8 MOJi辞書 — ngoài eUp · Bilibili (chính) + Weibo (đo được: Bilibili post-level + Weibo hồ sơ)
> Kênh kiểm trong kỳ: Bilibili space `6697975` · Weibo `@mojidic` (uid 2443041732). RED/WeChat vẫn là vùng mù.

- **Hoạt động:** đăng **~1 bài/ngày** trên Bilibili, trục chính là **content luyện thi JLPT**. Chạy **2 tuyến khuyến mãi song song**: **(1) tuyến JLPT miễn phí/nhận quà** (chiến dịch 晒分季 + đếm ngược & nhắc hạn đăng ký JLPT tháng 12 + livestream miễn phí "宵寒"); **(2) tuyến bán khoá trả phí** (入门特训营 19.9 tệ + 提分特训营).
- **Điểm nóng số liệu (theo từng kênh):**
  - **Bilibili** (space 6697975): **38 bài** trong kỳ = **30 bài graphic-text (图文) + 8 video** · **95.782 view** *(chỉ đo được ở 8 video; bài graphic-text Bilibili không công khai view)* — **2 clip song ngữ Trung–Nhật ăn trend chiếm 82%** view. Bài graphic-text đều ~130–200 like/bài; tổng cả kỳ 8.362 like · 506 comment · 14 share.
  - **Weibo `@mojidic`**: chỉ lấy được **hồ sơ** — 30.361 follower · 6.293 bài tổng · tài khoản chính thức (tick giáo dục 教育博主). **Chi tiết bài trong kỳ bị tường đăng nhập** (timeline đòi cookie đăng nhập).
- **Thông điệp:** trục **"备考 · 提分"** (luyện thi – tăng điểm); góc *"đừng cày đề mù, phương pháp mới quan trọng"*. Định vị: từ điển chính thức **"triệu người dùng cùng xây, giải nghĩa chi tiết"**; tagline **"渡辞海"** (vượt biển từ).
- **Nội dung:** mẹo học JLPT hàng ngày (viết 五十音, phân biệt katakana シ/ツ/ソ/ン, lượng từ, ngữ pháp そうだ/ようだ/らしい, đề mô phỏng N1/N2) + chiến dịch 晒分季 khoe điểm + livestream + **video song ngữ Trung–Nhật ăn trend** (lớp kéo reach) + cộng đồng **MOJi圈**.
- **Tính năng đẩy:** **MOJi AI 日语学习中心** (viết/nói/ngữ pháp/đọc sâu — 07/09) · **tra từ xuyên app** (copy tiếng Nhật là tra, không cần chuyển app — 24/08) · **đề mô phỏng chẩn đoán N1/N2 · MOJiTest** (10/09) · **MOJi AI 识图 nhận diện ảnh** tạo flashcard (13/08) · lõi **từ điển 详解词条** + cộng đồng **MOJi圈**.
- **Campaign:** ✅ CÓ (đậm) — **晒分季 "khoe điểm JLPT nhận quà"** (26/08→05/09, gắn ngày công bố kết quả JLPT tháng 7; quà: khoá 1-1 ￥199 · hội viên nửa giá · 150 MO点 · coupon ￥50–200 · ốp chứng chỉ ￥39.9) + **đếm ngược/hạn đăng ký JLPT tháng 12** + **livestream miễn phí 宵寒**; song song là **tuyến bán khoá trả phí (特训营)**.

### 3.9 Nihongo — ngoài eUp · blog founder + X (iOS)
- **Đẩy hoạt động:** blog founder tần suất rất thấp (**không bài trong kỳ**) + X `@Nihongo_App`. Indie, cạnh tranh bằng chất lượng + tối ưu App Store.
- **Thông điệp:** founder-led, indie, chất lượng.
- **Tính năng đẩy:** **v1.35** (Liquid Glass design, Shortcuts, Spotlight, iOS 26) — ra **14/09, SAU kỳ 2 ngày**.
- **Campaign:** ❌ không (launch nhẹ ngay sau kỳ).

### 3.10 MARU (hiragana) — ngoài eUp · không kênh riêng, UGC TikTok
- **Đẩy hoạt động:** không có kênh sở hữu riêng (IG `marumori.io` dormant từ 01/2024); lớn bằng **UGC TikTok organic** (review/tutorial).
- **Thông điệp:** (UGC) "app học hiragana/katakana miễn phí yêu thích", đồ hoạ đẹp.
- **Tính năng đẩy:** app update tháng 8 (thêm Kanji theo yêu cầu + tối ưu tốc độ đọc).
- **Campaign:** ❌ app MARU không; platform **MaruMori** cùng nhà có Anniversary Sale 11/08 + N2 drop 24/08 (KHÔNG phải app MARU hiragana).

---

## 4. Khuyến nghị cho Mazii

> Vì dữ liệu là **IG-only + baseline Mazii là proxy ngoài kỳ**, hành động đầu tiên là **ĐO cho đủ**, chưa phải rót ngân sách theo kết luận thiếu nền. Các khuyến nghị hành động đều **gated** (chỉ chạy sau khi có dữ liệu). Mỗi việc kèm **"Sai nếu…"**.

| # | Ưu tiên | Khuyến nghị | Cơ chế → kết quả | Sai nếu… |
|---|:---:|---|---|---|
| 1 | P1 | **Đo blind spots đúng chỗ sát sườn Mazii:** Jdict (FB), MochiKanji, + kênh thật nhóm ngoài (TikTok/blog) — liệt kê URL rồi đẩy qua `social_extract.py` | Không đo được đối thủ sân nhà VN thì mọi khuyến nghị "phòng thủ VN" là đoán | Đối thủ VN thật không hoạt động truyền thông đáng kể (blind spot = trống thật) |
| 2 | P1 | **Verify số Mazii VN IG + kéo baseline owned Mazii ĐÚNG kỳ**; đối chiếu `community/` + `research_voice/` xem người học Việt còn ở IG không | Tách "không ai thấy" (phân phối) vs "thấy mà không tương tác" (nội dung) — hai gốc bệnh, hai loại tiền | "eng TB 1" là lỗi đo → bỏ khỏi kết luận |
| 3 | P2 | **Học CƠ CHẾ đo được của đối thủ IG** (đã đo chắc): mã khuyến mãi tách-theo-kênh + lead magnet + minigame leaderboard — kiểm Mazii đã có chưa rồi mới áp | Mã theo kênh → attribution; leaderboard/comment-to-win → UGC rẻ; áp vào funnel Mazii, đo tới install/Re | Mazii đã có sẵn các cơ chế này |
| 4 | P2 · gated | **[Sau §4.1]** Đo được Jdict/MochiKanji yếu tiếng Việt → đào sâu sân tiếng Việt (Mazii đã sở hữu FB VN + từ điển sâu); nếu họ mạnh → hướng khác | Chỉ hành động phòng thủ VN khi thấy mối đe doạ thật, không dựa vùng mù | §4.1 cho thấy đối thủ VN đang đẩy mạnh → cần phản ứng khác |
| 5 | P2 · gated | **[Sau khi leadership xác nhận eUp nội bộ]** Mùa JLPT December: phân vai với Migii Arena (Mazii vai tra cứu/ôn từ vựng-ngữ pháp) + cross-promo, tránh trùng ngân sách | Nếu là nội bộ, trùng campaign = tự cạnh tranh ngân sách nhà | Leadership coi Migii là đối thủ thật → khung cạnh tranh |
| 6 | P3 | **Theo dõi tín hiệu sản phẩm** đối thủ ngoài: Yomiwa pivot gamified (5 bản iOS/kỳ), Bunpo blog SEO | Có thể ăn mòn khác biệt "Mazii = học sâu"; phản ứng ở tầng sản phẩm/nội dung | Không chuyển thành ranking/rating dịch chuyển |

> **Không dùng "có AI" làm điểm khác biệt** (Todaii đẩy Tomo Chat, Yomiwa gamified → feature-parity). Nhưng lưu ý: đây là **quan sát nhất quán với chính sách KB đã có**, KHÔNG phải kết luận rút từ data kỳ này — data kỳ này chỉ cho thấy đối thủ CÓ AI, không đo được AI có/không tạo khác biệt.

---

## 5. Độ phủ dữ liệu & Vùng mù (Gaps)

Báo cáo dựng trên **IG post-level (`meta_organic_voice.py`) + TikTok cả kênh (`yt-dlp --impersonate`, đã cài `curl_cffi`) + web research**. Cập nhật độ phủ sau khi Campaign Holder yêu cầu check đủ kênh: **TikTok giờ liệt kê được cả kênh theo kỳ** (Migii/Bunpo/Todaii đã đo — hé lộ Bunpo có video 1,1 triệu view mà IG-only đã giấu). **Vùng mù còn lại:** FB page + X timeline (yt-dlp chỉ hỗ trợ bài lẻ, không liệt kê trang/timeline) và Weibo/RED (chưa có công cụ).

### Bản đồ độ phủ theo đối thủ × kênh
*(✅ đo post-level · 🟡 mới liếc web, chưa bóc bài · ❌ vùng mù — kênh chính bị chặn/không có công cụ · — không có kênh)*

| Đối thủ | IG | FB | TikTok | YouTube | X | Blog/Web | Weibo/RED |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Todaii | ✅ | 🟡 | ✅ dormant | ✅ dormant | — | — | — |
| HeyJapan | ✅ | 🟡 | 🟡 | 🟡 | — | — | — |
| Migii | ✅ | 🟡 | ✅ | 🟡 | — | — | — |
| Bunpo | ✅ | 🟡 | ✅ **viral** | ✅ **viral** | 🟡 | ✅ | — |
| Jdict | — | ❌ | 🟡 | — | — | ✅ | — |
| Yomiwa | ✅ dormant | 🟡 | 🟡 | 🟡 | — | ✅ | — |
| Takoboto | — | 🟡 | — | — | — | ✅ | — |
| MOJi辞書 | — | — | 🟡 | — | 🟡 | ✅ | ❌ |
| Nihongo | — | — | — | — | 🟡 | ✅ | — |
| MARU | ✅ dormant | — | 🟡 UGC (không có kênh chính thức) | — | — | ✅ | — |

**IG + TikTok + YouTube giờ đo được post-level** (TikTok qua `yt-dlp --impersonate`). **Vùng mù còn lại = FB page (Jdict — đối thủ VN sát sườn) + X timeline (Nihongo) + Weibo/RED (MOJi)** — yt-dlp chỉ hỗ trợ bài lẻ, không liệt kê trang/timeline. Phát hiện nhờ check TikTok: **Bunpo có video 1,1 triệu view** — IG-only đã che mất.

> **Cập nhật độ phủ 18/09/2026 (check từng kênh theo yêu cầu Campaign Holder):**
> - **Bunpo YouTube `@bunpo_learnjapanese`** nay đo post-level qua `yt-dlp` — **18 Shorts / 14,5 triệu view trong kỳ** (cùng series với TikTok viral; 1 clip 24/08 = 13,6 triệu). IG `bunpo_learnjapanese` (khác kênh cũ `bunpo__app` dormant) cũng active: 17 Reels/kỳ.
> - **MOJi辞書 — kênh chính là Bilibili** (space 6697975), **KHÔNG phải "vùng mù TQ" như bản trước**: nay đo được post-level (**38 bài/kỳ**) qua `bilibili-api-python` (vượt chặn 412 bằng WBI + buvid activation; bảng ở §3.8). Bilibili chưa có cột riêng trong bản đồ trên — coi như tương đương cột "kênh chính đã đo ✅". **Weibo `@mojidic`** chỉ lấy được **hồ sơ** (30.361 follower, 6.293 bài tổng); timeline đòi cookie đăng nhập → vẫn mù ở mức bài. RED/WeChat chưa có công cụ.
> - Công cụ mới thêm: `bilibili-api-python` (đã ghi vào `requirements.txt` → zero-setup lần sau). Raw: `.../competitor-comms/{youtube_bunpo_learnjapanese_20260918.tsv, bilibili_mojidic_allposts_20260918.tsv, bilibili_mojidic_20260918.tsv, mojidic_cn_manifest_20260918.json}` + `Graph Voice/competitor_media_20260918.csv`.

| Kênh / trục | Trạng thái | Ảnh hưởng kết luận |
|---|---|---|
| **Baseline owned Mazii đúng kỳ** | Dữ liệu owned Mazii chỉ tới 10/08 → dùng proxy 13/07–10/08 | Số Mazii ở §2 là **trước kỳ**, không cùng cửa sổ với đối thủ |
| **Nhóm từ điển trên kênh chính** (Jdict FB, Yomiwa FB, MOJi Weibo/RED/WeChat) | FB tường chặn; Weibo/RED chưa có công cụ | "Ít owned" = **chỉ đúng trên IG**; kênh thật chưa đo → không dùng để "size cơ hội" |
| **TikTok** (Migii ✅, Bunpo ✅, Todaii ✅) | Đã đo qua `yt-dlp --impersonate` (curl_cffi). Anon cap ~12–45 video/kênh | Đã có nhịp + engagement in-period; MARU không có TikTok chính thức (UGC) |
| **FB page + X timeline** (Jdict FB, Nihongo X, Yomiwa/MOJi) | yt-dlp chỉ hỗ trợ bài lẻ; FB page walled; x.com 402 | Kênh chính Jdict (FB) vẫn mù — cần scraper riêng |
| **Earned/UGC + hashtag feed** (#JLPTArena…) | Dataset hiện scoped-Mazii | Chưa định lượng share-of-voice earned |

### Note — phương pháp & liêm chính
- **Phương pháp:** fan-out 6 luồng research-scout → mỗi luồng đọc IG post-level + web → confidence ✅/🟡/⚠️ + "So What". Baseline Mazii tính từ `Graph Harvest/posts_*` (cửa sổ 13/07–10/08). Đã qua phản biện **The Evil** (cường độ cao) và sửa 5 lỗi Critical: (1) khung portfolio eUp thay cho "đánh nhau", (2) thêm HeyJapan (data on-disk), (3) hạ "không chạy owned"→"không quan sát trên IG", (4) thêm baseline Mazii, (5) khuyến nghị leverage lợi thế riêng + kèm "Sai nếu…".
- **Công cụ đã bổ sung:** `yt-dlp --impersonate` + `curl_cffi` (đã thêm vào `requirements.txt` → zero-setup lần sau) liệt kê được cả kênh **TikTok/YouTube** theo kỳ. **Vùng mù còn lại cần scraper riêng:** FB page (Jdict) + X timeline (Nihongo) + Weibo/RED (MOJi); và pull baseline owned Mazii đúng kỳ.
- **Nguồn:** như header. Bản đồ kênh: `products/MA/Raw Data/Social Data/competitor-comms/channel_inventory_20260916.csv`.
