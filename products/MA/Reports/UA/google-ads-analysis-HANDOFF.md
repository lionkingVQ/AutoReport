# Handoff — Phân tích hiệu quả Google Ads Mazii (JP deep-dive)

> **Loại:** Handoff / Analysis state
> **Cập nhật:** 26/06/2026 | **Nguồn:** phiên Claude với Leader MKT - LuongTD
> Đọc file này để tiếp tục phân tích Google Ads. Phần KẾT NỐI/PULL data ở `config/google-ads-setup-HANDOFF.md`.

---

## 0. Mục tiêu & scope đã chốt
Đánh giá **hiệu quả Google Ads Mazii 2025→nay** + **creative (text asset) theo theme**, đề xuất cải thiện.
- **Thị trường:** JP (deep-dive), VN, ID, TW. **Android only** (iOS chỉ 67 install).
- **Network:** chỉ phân tích nguồn ≥5% spend → **Search, Display, YouTube** (loại Search Partners).
- **Thước đo:** dừng ở **CPI/install** (không nối tới doanh thu).
- **Creative:** chỉ **text asset** (headline + description) — KHÔNG phân tích video/ảnh (giai đoạn này).
> **Sản phẩm:** Mazii (MA)

## 1. Trạng thái
| Phần | Trạng thái |
|---|---|
| Kết nối Google Ads API (OAuth, account 637) | ✅ xong (xem `config/google-ads-setup-HANDOFF.md`) |
| Pull data MA (JP/VN/ID/TW, full history) | ✅ xong — CSV trong `Raw Data/UA/Paid Ads/Google Ads/` |
| Bước 0 (nền đo lường) | ✅ xong (xem §3) |
| Bước 1–2 (CPI trend + network) — 4 market | ✅ xong |
| Bước 3 (creative theme text) — phân loại + quý-hoá | ✅ xong cho **JP**; VN/ID/TW mới có mức overall, **chưa quý-hoá** |
| Bước 4 (change history) | ✅ parse xong (518 record) |
| JP deep-dive (CPI decomposition + theme theo quý) | ✅ xong |
| **Report** `.md` | ✅ đã viết + sửa 2 vòng theo phản biện LuongTD |
| Skill Paid Ads Specialist (capability creative-theme) | ✅ bổ sung xong (`references/google-ads.md` + analyzer wired) |
| **The Evil phản biện** | ⏳ **PENDING** — chạy nền trên bản report CŨ (trước các sửa cannibalization + quý-hoá). Khi tiếp tục: chạy lại `Workflow .claude/workflows/the-evil.js` trên report hiện tại, đối chiếu finding |

**Report:** `Reports/UA/global_ua_googleads_20260626_effectiveness-creative_2025-2026H1.md`

## 2. Data files (nguồn chuẩn = API account 637)
Trong `Raw Data/UA/Paid Ads/Google Ads/`:
- `campaign_daily_*_MA_2025-01-01_2026-06-25.csv` — spend/install/CPI theo ngày×campaign
- `campaign_network_daily_*_MA_JP-VN-ID-TW_*.csv` — **TÁCH network** (Search/Display/YouTube) — dùng cho CPI/CTR/CPM theo network
- `geo_daily_*`, `device_daily_*` — theo quốc gia / thiết bị
- `ad_performance_*` — cấp ad
- `asset_performance_*` (180k dòng) — asset×ngày×campaign + fieldType(HEADLINE/DESC) + performanceLabel + impr/click/conv/cost
- `asset_content_*_snapshot.csv` — nội dung text asset (textAsset.text), youtube title, image url → **nguồn phân loại theme**
- `conversion_action_*_snapshot.csv` — config conversion (1.200 action)
- `change_history_*_MA_2026-05-28_2026-06-26.csv` — đổi tCPA/budget API (CHỈ 30 ngày)
- **`Báo cáo lịch sử thay đổi.csv`** (thư mục GỐC repo) — change history UI **full 2025→6/2026** (LuongTD export tay; 518 record sau parse)

**Pull thêm data:** LuongTD tự chạy (định kỳ) — `scripts/google_ads_pull.py` (local, gitignore). Presets: campaign_daily, campaign_network_daily, geo_daily, device_daily, keyword, search_terms, ad_performance, asset_performance, age_range, gender, conversion_action, change_history, asset_content. Filter `--project MA --country JP,VN,ID,TW`.

## 3. QUYẾT ĐỊNH PHƯƠNG PHÁP ĐÃ CHỐT (đừng làm lại từ đầu)
1. **`paid_ads_gg_cleaned.csv` SAI số tuyệt đối (nhân bản ~7×)** — chỉ CPI/CTR đúng. Dùng API `Google Ads/` làm chuẩn. (Chi tiết: `knowledge-base/data-notes/google-ads-data.md`.)
2. **"conversions" = First open = INSTALL** → CPI = cost/install đúng nghĩa.
3. **MA = 100% App campaign (UAC)** → KHÔNG có keyword/search-terms/demographics (Google không mở). Lever: asset / cấu trúc / tCPA / budget / geo.
4. **Tách network bắt buộc** — KHÔNG dùng CTR/CPI blended (Search ~6% vs Display/YouTube ~1-2% là 2 thế giới). Loại network <5% spend.
5. **KHÔNG dùng performanceLabel của Google** (hộp đen) — đánh giá bằng **CTR/install-per-impr TỰ TÍNH**.
6. **Cost/conv theo asset = Google PHÂN BỔ** (double-count) → spend-theo-theme = phân bổ tổng spend sạch theo %impression (định hướng). CTR là chỉ số asset-level tin cậy nhất.
7. **CPI decomposition** `CPI = CPM÷(CTR×CVR)` (đẳng thức) để tách nguyên nhân; nếu CTR blended đổi → test CTR **trong từng network** để phân biệt mix-shift vs creative.
8. **QUÝ-HOÁ, đừng gộp cả năm** — số cả năm giấu diễn biến trong năm (vd Từ điển JP giảm DẦN từ 25Q4, không phải đổi 1 phát).
9. **App campaign nên CONSOLIDATE — KHÔNG tách campaign theo theme** (cannibalization + chia learning; Google khuyến nghị gộp). Điều khiển theme bằng **bộ asset trong cùng campaign**. Chỉ tách khi khác mục tiêu/geo, cannibalization thấp. *(Đây là sửa bias: tách-để-đo-lường KHÔNG đáng.)*

## 4. Phát hiện chính (chi tiết trong report)
- **CPI tăng YoY:** JP +25%, ID +21%, VN +15%, TW ~đi ngang. JP tăng đều mọi quý +51% (5.497→8.309).
- **JP — vì sao CPI tăng:** **CPM +27%** (đấu giá) + **mix dịch sang Display** (Search 47%→35%, Display 53%→62%; Display CPI ~9.100 > Search ~5.800). **KHÔNG phải creative mệt** (Search CTR phẳng ~4,5%).
- **JP theme theo quý:** Từ điển (hero) **giảm dần từ 25Q4** 30,6%→1,3%; 25Q4 pha Dịch (45,8%); 2026 ramp JLPT (→46,6%). Theme đảo liên tục, chưa có chiến lược ổn định. (Shift theme KHÔNG phải nguyên nhân CPI — chỉ là phân bổ đáng test lại.)
- **Theme hiệu quả khác nhau theo market:** JP→Dịch; ID→Từ điển+JLPT (CTR 7-8%); VN→Từ điển (CTR 11%); TW→mọi theme yếu (<2,5%). "Đọc/Tin tức" dở (CTR 0,2%, dồn TW) — đã cắt 2026.
- **Network:** Search hiệu quả nhất mọi market; Display/YouTube đắt 1,5-2×.
- **Quản trị:** VN bị vọc creative 160 lần dù spend nhỏ; JP ít đổi cấp campaign.

## 5. CÒN LẠI (next steps)
1. **The Evil** trên report hiện tại → đối chiếu + sửa (PENDING).
2. **Quý-hoá VN/ID/TW** (theme + CPI decomposition) như đã làm cho JP — mới có mức overall.
3. **Verify giả thuyết tCPA→Display** (CPI tăng do tCPA đặt cao đẩy volume rẻ sang Display?) bằng change-history tCPA + CPM theo placement.
4. **Theo dõi test "thêm asset Từ điển ở JP"** (khuyến nghị §6.4) sau 4-6 tuần — nếu LuongTD triển khai.
5. (khác) 26Q2 còn ~18% (copy mới chưa vào taxonomy) — bổ sung keyword nếu muốn 26Q2 sạch hơn.
6. Cân nhắc nối CPI → kết quả kinh doanh (CR/ARPPU/LTV) nếu sau muốn đánh giá "hiệu quả thật" (hiện chốt dừng ở CPI).

## 6. Artifacts đã đổi phiên này
- `Reports/UA/global_ua_googleads_20260626_effectiveness-creative_2025-2026H1.md` (report)
- `.claude/skills/ua-paid-ads-specialist/references/google-ads.md` (+ method creative-theme; sửa "đừng tin label")
- `.claude/agents/ua-paid-ads-analyzer.md` (wired đọc google-ads.md + đọc CSV Google Ads + "thiếu data → báo chưa có")
- `knowledge-base/data-notes/google-ads-data.md` (mới — cảnh báo gg_cleaned 7× + gotcha đo lường)
- `scripts/google_ads_pull.py` (local/gitignore — thêm presets network/asset/change/conversion)
- Memory: `project_google_ads_integration.md`
- Phân tích chi tiết = Python ad-hoc trên các CSV (theo method trong `references/google-ads.md`); KHÔNG lưu script riêng — re-run được từ method.

## 7. Cách tiếp tục
1. Đảm bảo data CSV trong `Raw Data/UA/Paid Ads/Google Ads/` còn mới (LuongTD pull lại nếu cần period mới).
2. Mở report + handoff này → chạy The Evil → quý-hoá VN/ID/TW → verify tCPA hypothesis.
3. Phân tích theo đúng method ở `references/google-ads.md` (tách network, theme CTR tự tính, quý-hoá, consolidate).
