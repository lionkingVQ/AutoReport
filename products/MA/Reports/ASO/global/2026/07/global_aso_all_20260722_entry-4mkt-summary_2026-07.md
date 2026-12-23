# ASO Entry 4 thị trường mới (TH/KR/MM/NP) — Tổng hợp trình duyệt (v2, đã sửa sau phản biện)

> **Report Date:** 22/07/2026 | **Period:** Entry (baseline iOS 2025→03/2026 + Android T4-T6/2026)
> **Nguồn:** Research (JTBD/SDT + PMF/HVU) + ASO landscape + audit listing Play live 12/07 — workflow aso-entry-4mkt (16 agents)
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** ua-aso-specialist + researcher
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Scope:** ASO organic entry (metadata + screenshot) cho 4 thị trường mới TH/KR/MM/NP, iOS + Android. KHÔNG gồm paid UA, pricing, in-app.

> ⚠️ **DRAFT — chờ Leader duyệt.** Bản v1 đã qua phản biện The Evil (verdict **Flawed 3/10**); v2 này sửa các lỗi Critical/Major. Chi tiết phản biện + cách xử ở §6. 8 file chi tiết đính kèm (mỗi thị trường: 1 research + 1 đề xuất ASO) — các file này giữ confidence tier cẩn thận hơn bản tổng hợp.

---

## 0. Bối cảnh

KHÔNG phải "audit funnel đang chạy", cũng KHÔNG phải greenfield: Play **đã publish listing** 4 locale (ko-KR/th/my-MM/ne-NP, mỗi locale 8 screenshot, live 12/07/2026); TH+KR đã có **giá riêng** (฿/₩). Nhưng **data nội bộ rất mỏng** (chỉ spillover organic; chưa có Business Metrics/market-share/keyword-volume). ⇒ Nhiệm vụ: **audit listing đang live + nâng cấp bằng research** — và phần lớn quyết định phụ thuộc các xác nhận NGOÀI quyền đội ASO (§1).

> 🎯 **DIRECTIVE GTM (Leader chốt 22/07) — GOVERNING:** 4 thị trường đang GTM → hero ASO = **key feature = DICTIONARY (tra từ Nhật)**, KHÔNG chạy lối "nghiên cứu đối thủ → tìm blue-ocean → lấp ngách". Dictionary là sản phẩm lõi, dựng nhận diện "đây LÀ từ điển tiếng Nhật" trước; JLPT / kanji / cộng đồng là **bổ trợ**, không lead. Directive này **thay thế** hướng "lead JLPT" trong bản v1 và trong 4 proposal chi tiết (phần hero của proposal sẽ re-align theo dictionary khi finalize metadata).

## 1. QUYẾT ĐỊNH THEN CHỐT (rẻ, làm TRƯỚC — nó định đoạt cả 4 thị trường)

**App có UI + nghĩa từ điển Nhật→bản ngữ (Thái/Hàn/Miến/Nepali) hay KHÔNG?** Kho từ điển lõi ~170K là **JA→EN**; dựng 4 bộ nghĩa JA→bản ngữ là dự án content cỡ lớn, **nhiều khả năng CHƯA có**. Screenshot bản ngữ đang live ≠ bằng chứng nghĩa thật.

- **Nếu CÓ** → được phép dùng angle "từ điển Nhật-[bản ngữ]".
- **Nếu KHÔNG** (khả năng cao) → mọi định vị dựa "từ điển bản ngữ" **sụp ở cả 4 nước**. Định vị phải rơi về **lõi không phụ thuộc ngôn ngữ**: **JLPT N5-N1 + mock exam, luyện kanji, OCR camera, offline, đa nền tảng**. Cả 4 đề xuất đã được viết để lead bằng lõi này (an toàn dù gate âm), cụm "từ điển bản ngữ" chỉ để ở keyword field + [CẦN verify].

→ **Route Product xác nhận gate này TRƯỚC** (1 câu hỏi, rẻ). Đừng đổ công render/scale khi chưa biết. Đây là điều kiện tiên quyết chung, có **owner + deadline** (§5).

## 2. Bốn thị trường — sự thật có phân tầng tin cậy

> Ký hiệu: ✅ verified · 🟡 directional/mỏng · ⚠️ chưa verify. Số spillover là **tín hiệu THỤ ĐỘNG** (search Apple cross-country / traffic trước khi listing localized go-live), **KHÔNG phải cầu bản địa chủ động** — không so sánh trực tiếp giữa các nước vì khác nền tảng/cửa sổ.

| TT | Hiện trạng & tín hiệu | Cơ hội (đã hạ tông) | Blocker phải xử trước khi push |
|--|--|--|--|
| **TH** Thái Lan | 🟡 iOS spillover 8.325 install/15th; Android CR Search ~61% (pre-listing). Đã có giá ฿ | Base người học lớn (194K ✅) **nhưng nghiêng học đường/anime**, KHÔNG phải cohort đi-Nhật như VN; khe JLPT under-served ở app localize Thái. ARPU $20.39 ⚠️ (chưa rõ per-payer hay per-install) | **Billing lỗi** (review "trả tiền còn ads/không lên Premium") → **KHÔNG kéo install vào funnel thu tiền tới khi Product fix**. Incumbent từ điển Nhật-Thái (J-Doradic/JTDic) đã có |
| **KR** Hàn Quốc | 🟡 iOS spillover 1.902/15th (nhỏ). Đã có giá ₩. ASO score baseline ~42 | Pool học lớn nhất (555K ✅, #3 TG) | **Naver 사전 thống trị** job tra từ (free) → KHÔNG đấu từ điển; **product regression** (ads/paywall, review 3★) — KR kỳ vọng UX cao, phải ổn định trải nghiệm free trước |
| **MM** Myanmar | 🟡 Android organic ~3.032 install/2th (≈1.500/th — vẫn NHỎ so SOM; bỏ so "vượt Nhật" vì JP iOS-heavy/bão hoà). iOS nhỏ | Sân trống ở tầng **all-in-one**; cầu lao động SSW/TITP đi Nhật | **Migii = ĐỐI THỦ** (Leader chốt 22/07 — đã có listing JLPT-prep tiếng Miến) → cạnh tranh trực diện, khác biệt hoá bằng execution (all-in-one/UX/no-ads), KHÔNG né. **Chưa có pricing tier.** UI/nghĩa Miến ⚠️ chưa verify — với lao động English-thấp, bản ngữ CHÍNH LÀ sản phẩm → verify trước khi push |
| **NP** Nepal | 🟡 iOS spillover 2.438/15th; Android organic ~478 install/2 cửa sổ | Người học in-country: ✅ **233K (12/2024)** là số verify được — *(brief 300K cư dân/64K du học/+71% là ⚠️ chưa verify VÀ là Nepali ĐANG Ở NHẬT = scope storefront JP, không phải cầu in-country NP)* | **Migii = ĐỐI THỦ** (có UI Nepali) + tầng JLPT-prep bản ngữ đã có Ikigai "JLPT in Nepali" ~83K DL → "sân trống" chỉ đúng ở tầng **all-in-one**; phải khác biệt hoá vs Migii/Ikigai, KHÔNG phải quick-win sạch |

**Cảnh báo kênh (cho MM/NP):** segment lao động SSW/TITP phần lớn được **trung tâm/nghiệp đoàn chỉ định app**, không tự tìm store → **ASO organic đơn lẻ chỉ chạm phần nhỏ**; cần kết hợp partnership/institutional. Đừng kỳ vọng ASO đủ để bắt segment này.

**Cảnh báo nền tảng:** MM/NP là thị trường Android-share cao, iOS rất thấp → **ưu tiên Android**, hoãn/giảm scope iOS ASO cho MM/NP tới khi có tín hiệu (tránh nhân đôi việc render iOS ROI thấp).

## 3. Khuyến nghị (đã sửa — bỏ "đẩy TH+MM trước")

Phản biện chỉ ra: xếp "đẩy TH+MM trước vì tín hiệu nhanh" là sai — (a) dựa tiền đề tự mâu thuẫn (TH monetization "sẵn sàng" vs billing gãy; MM "sân trống" vs Migii đã ở đó); (b) so bằng metric khác nền tảng; (c) "tín hiệu nhanh" = install ở đúng 2 thị trường monetization yếu nhất, và traction đó **tự xuất hiện trước ASO** (không chứng minh ASO thêm giá trị). Vì vậy:

1. **KHÔNG greenlight push reach cho thị trường nào lúc này.** Trước hết chạy **các xác nhận rẻ** (§1 language gate + billing TH + ranh giới Migii MM/NP) — chúng định đoạt việc còn lại.
2. **Chuẩn bị bộ asset hero = DICTIONARY** (tra từ Nhật — key feature, GTM), JLPT/kanji/OCR bổ trợ. Phần wording nghĩa bản ngữ vẫn gate §1 (nếu app chỉ có nghĩa Nhật→Anh thì thể hiện chức năng tra từ, không hứa "từ điển Nhật-[bản ngữ] đầy đủ" tới khi Product xác nhận).
3. **Tách tín hiệu install vs tín hiệu doanh thu.** Nếu mục tiêu là doanh thu, TH/MM (install-nhanh nhưng monetization yếu) KHÔNG phải nơi ưu tiên.
4. **Test có điều kiện falsify trước khi đổ budget render:** A/B **listing localized vs EN/hiện tại** — nếu CR hero mới ≤ CR baseline sau ~2 tuần/≥1.000 impression → định vị đó SAI, đổi hướng. Đây là off-ramp cho mọi positioning (data đang mỏng, bắt buộc có đường lùi).
5. **Sau khi blocker của thị trường nào được gỡ** (gate ngôn ngữ + blocker riêng) → thị trường đó vào hàng render trước. Không cố định thứ tự bây giờ.

## 4. Deliverable đính kèm (8 file — giữ confidence tier + evidence chi tiết)

**Research (hành vi/mục đích/painpoint):** [TH](../../../Research/th/2026/07/th_research_all_20260722_jp-learner-behavior_2026-07.md) · [KR](../../../Research/kr/2026/07/kr_research_all_20260722_jp-learner-behavior_2026-07.md) · [MM](../../../Research/mm/2026/07/mm_research_all_20260722_jp-learner-behavior_2026-07.md) · [NP](../../../Research/np/2026/07/np_research_all_20260722_jp-learner-behavior_2026-07.md)

**Đề xuất ASO (metadata bản ngữ + screenshot brief, chưa render):** [TH](../../../th/2026/07/th_aso_all_20260722_entry-proposal_2026-07.md) · [KR](../../../kr/2026/07/kr_aso_all_20260722_entry-proposal_2026-07.md) · [MM](../../../mm/2026/07/mm_aso_all_20260722_entry-proposal_2026-07.md) · [NP](../../../np/2026/07/np_aso_all_20260722_entry-proposal_2026-07.md)

**Brief SẢN XUẤT (mới 22/07 — dictionary-hero, 8 screenshot, metadata đầy đủ + brief Copywriter + brief Designer):** [TH](../../../th/2026/07/th_aso_all_20260722_production-brief_2026-07.md) · [KR](../../../kr/2026/07/kr_aso_all_20260722_production-brief_2026-07.md) · [MM](../../../mm/2026/07/mm_aso_all_20260722_production-brief_2026-07.md) · [NP](../../../np/2026/07/np_aso_all_20260722_production-brief_2026-07.md) — đây là bản dùng để sản xuất (thay phần metadata/screenshot JLPT-led trong bản đề xuất cũ).

*Lưu ý còn tồn: bản đề xuất MM có mâu thuẫn nội bộ về trạng thái localize của Migii (cần chốt); hero positioning mỗi nước hiện chỉ 1 phương án — nên bổ sung ≥1 alternative + evidence khi đi vào chi tiết.*

## 5. Sau khi anh duyệt — có OWNER + thứ tự

| # | Việc | Owner | Khi nào |
|--|--|--|--|
| 1 | **Xác nhận app có UI + nghĩa từ điển Nhật→bản ngữ 4 nước** (gate §1) | Product | TRƯỚC tiên (rẻ, quyết cả gói) |
| 2 | Fix billing/restore TH | Product | Trước khi kéo install TH |
| 3 | Ổn định trải nghiệm free KR (ads/paywall) | Product | Trước khi đổ reach KR |
| 4 | ~~Chốt ranh giới Migii~~ → **Leader đã chốt (22/07): Migii = ĐỐI THỦ.** Việc còn lại: audit listing Migii (Nepali/Miến) để khác biệt hoá | UA/ASO | Khi vào render |
| 5 | Định pricing tier MM/NP | Business | Trước monetization MM/NP |
| 6 | Clarify ARPU TH $20.39 per-payer vs per-install | Business | Trước khi dùng làm căn cứ |
| 7 | Pull text metadata Play đang live (so khớp trước khi đề xuất ghi đè) | UA/ASO | Khi vào render |
| 8 | QA render Zawgyi/Unicode tiếng Miến | Design/QA | Trước ship MM |

Duyệt xong (và gate §1 rõ) → chuẩn bị bộ asset lõi language-invariant → A/B listing → **designer-aso render** (chưa có ảnh UI localized th/ko/my/ne → cần capture) + **copywriter chốt metadata bản ngữ** (cần người bản địa soát, đặc biệt Miến/Nepali).

## 6. Phản biện The Evil (verdict Flawed 3/10) & cách đã xử

5 Critical + 7 Major. Đã sửa trong v2:

- **TH "monetization sẵn sàng" vs billing gãy** (5/5 góc) → bỏ khỏi căn cứ ưu tiên; billing-fix thành điều kiện tiên quyết (§2, §3, §5).
- **MM "sân trống" vs Migii đã ở đó** → khôi phục điều kiện ranh giới Migii cho MM (không chỉ NP); áp cùng bộ lọc rủi ro cho cả 4 (§2).
- **So ưu tiên bằng metric khác nền tảng + spillover đọc thành cầu chủ động** → ghi rõ spillover là tín hiệu thụ động, không so trực tiếp; bỏ khuyến nghị "đẩy TH+MM trước" (§2, §3).
- **Gói phụ thuộc ≥5 xác nhận ngoài quyền ASO; gate từ điển nhiều khả năng âm** → nâng gate ngôn ngữ thành quyết định #1 rẻ-làm-trước + fallback language-invariant + gán owner/deadline (§1, §5).
- **MM push screenshot Miến vào UI chưa verify + Zawgyi** → verify + QA font trước push (§2, §5).
- **Majors đã sửa:** bỏ "vượt Nhật" (base-rate); flag ARPU per-payer/per-install; NP dùng 233K verified + tách cohort in-Japan khỏi cầu in-country; hero "đi Nhật+JLPT" không áp đồng loạt (TH có base học đường/anime); cảnh báo kênh SSW/TITP (agency-mediated); thêm falsifiability + A/B measurement; weighting platform (MM/NP Android-first).

## 7. Giới hạn khi SẢN XUẤT screenshot (4 script mới)

> Đã kiểm engine render thật (HTML/CSS → Playwright/Chromium) + font trên máy. Xếp theo mức chặn.

**A. Font & render (chữ bản ngữ)**
1. **Font THƯƠNG HIỆU không phủ 4 script.** Font bundle trong repo (Montserrat, M+ Rounded 1c, Neulis) chỉ có Latin/Việt + Nhật — KHÔNG có glyph Thai / Hangul / Miến / Devanagari (Nepali). ⇒ caption bản ngữ sẽ rơi về font hệ thống (khác phong cách brand) → **off-brand typography**, không đồng nhất bộ. Fix: bổ sung Noto Sans Thai/KR/Myanmar/Devanagari (miễn phí OFL) vào bộ font + wire fallback.
2. **RÀO CẢN "thiếu font" là THẬT — nhưng ở môi trường khác, không phải máy anh.** Máy anh (Win 11) tình cờ có sẵn font hệ thống cho cả 4 (Leelawadee/Malgun/Myanmar Text/Nirmala) nên render KHÔNG lỗi. Nhưng font đó **KHÔNG bundle trong repo** → máy team khác pull về, hoặc chạy tự động/headless/máy Linux, **thiếu font → chữ Nepali/Miến thành ô vuông rác (□□□)** ngay trên ảnh. Vi phạm zero-setup. Fix bắt buộc trước khi render production: **bundle 4 font Noto vào repo** để render giống nhau mọi máy (việc build — giao Codex, ~30 phút).
3. **Ngắt dòng Thai + Miến:** 2 script này KHÔNG có dấu cách giữa từ; CSS đang `word-break: keep-all` → caption dễ tràn 1 dòng hoặc ngắt sai chỗ. ⇒ caption TH/MM phải **đặt ngắt dòng thủ công (\n)** bởi người đọc được script.
4. **Miến (shaping phức tạp):** chữ Miến xếp chồng/ghép — cần font shaping đúng (Myanmar Text/Noto Myanmar qua HarfBuzz, Chromium làm được). *Đính chính v2:* Zawgyi vs Unicode **KHÔNG ảnh hưởng ảnh PNG** (ảnh là bitmap, không phụ thuộc font máy user) — chỉ ảnh hưởng **text metadata sống** (title/short-desc) trên máy user Zawgyi. Với screenshot: chỉ cần render Unicode chuẩn (đúng chuẩn hiện hành ở Myanmar).

**B. Ảnh giao diện app (chặn lớn nhất)**
5. **CHƯA có ảnh UI app bản ngữ th/ko/my/ne.** Kho `app-ui/` chỉ có vi/ja/zh-TW/id/en. Khung máy trong screenshot cần ảnh màn hình app thật → nếu dùng ảnh UI tiếng Anh/Việt dưới caption tiếng Thái/Hàn = lệch, thiếu chuyên nghiệp/gây hiểu nhầm. Cần **capture UI localized** — mà cái này phụ thuộc **gate §1** (app có locale đó không). App không có UI ngôn ngữ đó → KHÔNG capture được → chỉ ra bản nháp bố cục, không dùng ship.

**C. Đúng & tự nhiên (không tự verify được)**
6. **Caption bản ngữ cần người bản địa soát TRƯỚC khi nướng vào PNG.** Chữ do AI sinh (Thai/Hàn/Miến/Nepali) có thể sai ngữ pháp/không tự nhiên/hàm ý xấu; một khi thành PNG là đóng băng, ai cũng thấy. Chưa có reviewer bản địa trong team → là dependency.

**D. Cạnh tranh (Migii = đối thủ)**
7. Migii đã có listing bản ngữ (Nepali, Miến) → screenshot của mình **đối đầu trực tiếp** trên cùng store. Cần **audit screenshot Migii** để khác biệt hoá (execution: all-in-one/UX/no-ads), không trùng mô-típ.

**Tóm tắt chặn:** #5 (ảnh UI localized, gắn gate §1) và #2 (bundle font để render bền mọi máy) là 2 rào cản bắt buộc gỡ trước khi render production; #1/#3/#6 là chất lượng phải xử trong lúc làm; #7 là định hướng thiết kế.

---

*Số liệu baseline là market-entry, data mỏng → không ép PoP/YoY. Chi tiết caveat trong từng file.*
