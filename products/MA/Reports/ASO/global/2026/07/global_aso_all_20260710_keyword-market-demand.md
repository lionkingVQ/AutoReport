# BÁO CÁO NHU CẦU TÌM KIẾM THEO TỪ KHOÁ — Ngành học/tra cứu/dịch tiếng Nhật — JP/VN/TW/ID/US

**Ngày báo cáo:** 2026-07-10
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude (Marketing Intelligence Hub)
**Nguồn dữ liệu:** Google Ads Keyword Planner (`GenerateKeywordIdeas`, mạng GOOGLE_SEARCH), pull 2026-07-10; snapshot avg/tháng + breakdown 12 tháng (07/2025→06/2026). Seed = bộ từ khoá ngành học tiếng Nhật bản địa hoá 5 thị trường.
**Phân loại:** 1 script xác định `scripts/keyword_demand_classify.py` — mọi con số dưới đây **tái lập được** từ file `keyword-market-demand_consolidated_20260710.csv` (không dùng phân loại tay).
**Scope:** Cầu tìm kiếm Google web ngành học/tra cứu/dịch tiếng Nhật, 5 thị trường JP/VN/TW/ID/US, within-market (KHÔNG so sánh cross-market, KHÔNG dùng xếp hạng đầu tư/định vị — xem §0).

---

## 0. Báo cáo này LÀ gì / KHÔNG là gì (đọc trước)

- **LÀ:** mô tả **cầu tìm kiếm trên Google web** cho ngành, theo từng thị trường — dùng để hiểu người ta gõ gì, ý định gì, mùa vụ nào; và là bộ **raw data keyword** để tra cứu.
- **KHÔNG là:** (1) bảng **xếp hạng thị trường** để phân bổ ngân sách — volume tuyệt đối **không so sánh được** cross-market (seed + mức lọc + trần API 10k khác nhau; chưa chuẩn hoá per-capita); (2) khuyến nghị **định vị/đầu tư** — cầu web ≠ install/CR/ARPPU thật. Muốn ra quyết định phải cross-ref data in-store + Business Metrics của Mazii (ngoài phạm vi báo cáo này).
- *(Bản này là bản đã sửa sau 2 vòng phản biện The Evil — §6.)*

---

## 1. Fact robust (chính xác, tái lập từ file)

### 1.1 Brand demand — "mazii" (lượt search/tháng trên Google web)

| Thị trường | Volume "mazii" | Đọc |
|---|---:|---|
| **VN** | **59.200** | Lớn hơn **mọi** từ khoá generic của thị trường VN (head "mazii" 40.500 + biến thể) → brand là tài sản search mạnh nhất |
| JP | 0 | Không có brand demand |
| TW | 0 | Không có brand demand |
| ID | 0 | Không có brand demand |
| US | 20 | Gần như vô hình |

### 1.2 Tỷ trọng cầu "ít addressable" — người tìm chính công cụ Google Translate + tra 1 cụm/địa danh

> Đây là phần cầu **khó chuyển thành user app học/từ điển** (họ muốn dịch tức thì free, hoặc tra 1 lần). Đo đồng đều cả 5 thị trường trên cùng bộ luật.

| Thị trường | GT-tool-seeker | Tra cụm/địa danh 1 lần | Tổng "ít addressable" |
|---|---:|---:|---:|
| **US** | 20,2% | 15,1% | **~35%** |
| **VN** | 12,3% | 0,2% | ~12,5% |
| ID | 0,2% | 4,3% | ~4,5% |
| TW | 0% | 0% | ~0% |
| JP | 0% | 0% | ~0%¹ |

¹ JP không có GT-tool, nhưng cầu web JP **phần lớn là hành vi tra cứu kiểu người bản ngữ** (suy luận 🟡 từ nội dung + độ lớn, KHÔNG đo được quốc tịch): tín hiệu người-học-L2 (jlpt + 日本語能力試験 ~243k + "học tiếng Nhật" 18k ≈ 1,8% tổng) rất nhỏ so với tra Kanji (漢字 3,94M) / 手書き 598k / 四字熟語 412k / 漢検 (kỳ thi kanji cho người Nhật) 139k. ⇒ "không phải tệp Mazii" (người nước ngoài học).

### 1.3 Noise đã loại (đồng đều 5 thị trường, tái lập)
Loại khỏi phân tích: từ khoá người lớn (ID ~271k, gồm dạng viết tắt "b\*\*\*\*"), tiếng Hàn/TOEIC/Migii (khác ngành). Volume loại: JP 317k · ID 271k · TW 0,5k · VN 0,3k · US 5k.

---

## 2. Người ta gõ gì — Top từ khoá thật theo thị trường

> Đây là bằng chứng robust nhất (từ khoá + volume có thật trong file, không qua phân loại). Đọc để hiểu **ý định thị trường**.

**VN** — brand mạnh + dịch + nhập môn bảng chữ:

| Từ khoá | Volume/th | Cạnh tranh | |
|---|---:|:---:|---|
| mazii (+ mazii net) | 40.500 (+14.800) | LOW | **BRAND** |
| dịch tiếng nhật | 27.100 | LOW | |
| bảng chữ cái tiếng nhật | 22.200 | **HIGH** | |
| google dịch tiếng nhật | 18.100 | LOW | GT-tool |
| hiragana / katakana | 14.800 mỗi | MEDIUM | |
| cách viết chữ nhật | 12.100 | LOW | |

**JP** — phần lớn là tra Kanji kiểu bản ngữ (suy luận 🟡, tín hiệu người-học-L2 chỉ ~1,8%; không phải tệp Mazii):

| Từ khoá | Volume/th | |
|---|---:|---|
| 漢字検索 (tra kanji) | 301.000 | native lookup |
| 漢字 | 246.000 | |
| 四字熟語 (thành ngữ 4 chữ) | 201.000 | |
| 手書き漢字 (viết tay) | 165.000 | |
| jlpt | 135.000 | tệp người học L2 |
| 日本語→英語 翻訳 | 135.000 | dịch |

**TW** — luyện thi + kana + lớp học; dịch/từ điển ≈ 0:

| Từ khoá | Volume/th | |
|---|---:|---|
| 五十音 (bảng kana) | 33.100 | nhập môn |
| jlpt / 日檢 / 日語檢定 | 27.100 / 14.800 / 14.800 | luyện thi |
| 日文學費 (học phí lớp) | 27.100 | lớp chính quy |
| 日語 | 6.600 | |

**ID** — nhập môn bảng chữ + dịch/utility (đã loại noise người lớn):

| Từ khoá | Volume/th | |
|---|---:|---|
| bahasa jepang (head chung) | 165.000 | |
| translate indonesia jepang | 165.000 | dịch |
| hiragana / katakana | 135.000 / 90.500 | nhập môn |
| jlpt | 49.500 | |
| belajar bahasa jepang | 27.100 | học |

**US** — gần như toàn dịch + tìm công cụ Google Translate + tra địa danh:

| Từ khoá | Volume/th | |
|---|---:|---|
| english the japanese / japan to english | 673.000 / 550.000 | dịch (head broad) |
| osaka in japanese | 301.000 | tra địa danh 1 lần |
| google translate … japanese | 246.000 (×nhiều) | GT-tool |

*Đối thủ brand US (tham chiếu): WaniKani ~19k · Duolingo ~12k · Jisho ~3,6k. Mazii ~0.*

### 2.1 JP — tách cầu bản ngữ vs người nước ngoài học

Vì cầu web JP (14,4M/th) phần lớn không phải tệp Mazii, tách 4 nhóm (suy luận 🟡 từ **nội dung keyword**, KHÔNG đo được quốc tịch):

| Nhóm | Volume/th | % | Gồm gì |
|---|---:|---:|---|
| **Người học L2 (rõ ràng)** | 274.410 | 1,9% | `jlpt` · `日本語能力試験` (kỳ thi năng lực) · N1–N5 · `日本語+học/文法/会話/初級/アプリ` · romaji |
| **Kana (mơ hồ)** | 354.100 | 2,5% | `hiragana`/`katakana`/`五十音` — gồm cả trẻ em Nhật tập viết lẫn người nước ngoài mới học |
| **Bản ngữ rõ (đã loại)** | 2.663.260 | 18,5% | `四字熟語` (thành ngữ 4 chữ) · `手書き漢字` (tra kanji viết tay) · `難読漢字` (kanji khó đọc) · `国語辞典` (từ điển quốc ngữ Nhật) · `漢検` (kỳ thi kanji cho người Nhật) |
| **Tra cứu chung (nghiêng bản ngữ)** | 11.083.390 | 77,1% | `翻訳`/`辞書`/`漢字` chung, không có dấu hiệu người học → mặc định nghiêng bản ngữ |

**Cách tách (bộ luật minh bạch chạy trên keyword JP):** GIỮ nếu có dấu hiệu học-L2 rõ (JLPT/học/ngữ pháp/romaji); LOẠI nếu là hành vi chỉ/chủ yếu người Nhật (`漢検` chỉ người Nhật thi, tra kanji viết tay/khó đọc, từ điển quốc ngữ, thành ngữ 4 chữ); `Kana` để **riêng** vì mơ hồ; phần tra cứu chung volume khổng lồ (~77%) vượt xa quy mô người học ở Nhật nên mặc định nghiêng bản ngữ.

**Ví dụ bị LOẠI (bản ngữ):** `四字熟語` 201.000 · `手書き漢字` 165.000 · `難読漢字` 74.000 · `国語辞典` 49.500.
**Kết luận:** cầu web JP thực sự thuộc người nước ngoài học tiếng Nhật chỉ **~1,9%–4,4%** (274k rõ, tối đa ~628k nếu tính cả kana) trên 14,4M ⇒ **KHÔNG dùng volume web JP để định UA/định vị Mazii**. Biểu đồ tương tác: dashboard tab **"JP: bản ngữ vs người học"**.

---

## 3. Cơ cấu theme (directional — auto-tag, KHỚP file, KHÔNG headline)

> ⚠️ Phân loại bằng bộ luật regex minh bạch → có bucket **"Other" lớn** (từ khoá head/mơ hồ không gán được) nên chỉ đọc **định hướng**, không đọc như số chính xác. % tính trên phần addressable, within-market (KHÔNG so cross-market).

### 3.0 Mỗi theme gồm keyword kiểu gì (định nghĩa + ví dụ thật từ data)

| Theme | Gán vào khi keyword chứa… | Ý định người dùng | Ví dụ thật (thị trường · lượt/tháng) |
|---|---|---|---|
| **Dịch** | dịch · translate · 翻訳 · terjemah | Dịch câu/từ nhanh | `dịch tiếng nhật` (VN · 27.100) · `translate indonesia jepang` (ID · 165.000) · `日本語→英語 翻訳` (JP · 135.000) |
| **Từ điển** | từ điển · 辞書/辞典 · 字典 · kamus · dictionary · jisho | Tra nghĩa / cách dùng từ | `辞書` (JP · 110.000) · `国語辞典` (JP · 49.500) · `kamus bahasa jepang` (ID · 27.100) |
| **JLPT/Luyện thi** | jlpt · 日檢 · 日語檢定 · 漢検 · 能力試験 · N1–N5 | Luyện/đăng ký thi năng lực | `jlpt` (JP · 135.000) · `日檢` (TW · 14.800) · `kanji n5` (ID · 9.900) |
| **Kanji** | kanji · 漢字 · hán tự · chữ hán | Tra/học Hán tự | `漢字検索` (JP · 301.000) · `漢字` (JP · 246.000) · `漢字手書き` (JP · 165.000) |
| **Kana/Bảng chữ** | hiragana · katakana · 五十音 · bảng chữ cái · huruf · alphabet | Nhập môn hệ chữ (người mới) | `hiragana` (ID · 135.000) · `bảng chữ cái tiếng nhật` (VN · 22.200) · `五十音` (TW · 33.100) |
| **Ngữ pháp/Học** | học · belajar · learn/study · 文法/grammar · từ vựng · giáo trình · 会話 · minna/genki · 學費 | Học bài bản / ngữ pháp / lớp | `belajar bahasa jepang` (ID · 27.100) · `語彙` (từ vựng, JP · 49.500) · `日文學費` (học phí lớp, TW · 27.100) |
| **AI** | chatgpt · gpt · gemini · **deepl** · ai + (dịch/luyện/nói/tutor/会話…) | Dùng công cụ AI cho tiếng Nhật | `chatgpt 日本語` (JP · 33.100) · `deepl translate japanese` (US · 49.500) · `ai dịch tiếng nhật` (VN · 20) |
| **Brand Mazii** | chứa `mazii` | Tìm thẳng Mazii | `mazii` (VN · 40.500) · `mazii net` (VN · 14.800) · `từ điển mazii` (VN · 590) |
| **Khác** | head-term chung / mơ hồ / luật đơn giản chưa gán được (KHÔNG phải 1 nhóm nhu cầu) | Không rõ ý định | `tiếng nhật` (VN) · `bahasa jepang` (ID · 165.000) · `四字熟語` (thành ngữ, JP · rơi Khác vì không chứa 漢字) |

*Ưu tiên gán: Brand → AI → JLPT → Từ điển → Dịch → Kanji → Kana → Ngữ pháp/Học → Khác (1 keyword vào đúng 1 theme, theo dấu hiệu gặp trước). Cờ phụ tách riêng: `is_gt_tool` (tìm chính Google Translate) và `is_phrase_lookup` (tra cụm/địa danh 1 lần) — vẫn nằm trong theme Dịch nhưng đánh dấu để biết phần "ít addressable" (§1.2). Luật đầy đủ: `scripts/keyword_demand_classify.py`.*

| Thị trường | Dịch | Từ điển | JLPT | Kanji | Kana/Bảng chữ | Ngữ pháp/Học | AI | Brand | Khác |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| JP | 37,5% | 9,9% | 2,2% | 25,1% | 2,4% | 0,6% | 0,3% | 0% | 22,1% |
| VN | 22,8% | 0,6% | 7,7% | 6,7% | 15,2% | 11,9% | 0,0% | 11,0% | 23,9% |
| TW | 0,0% | 0,5% | 21,6% | 1,6% | 0% | 6,3% | 0% | 0% | 69,9%² |
| ID | 28,3% | 2,8% | 6,1% | 6,2% | 26,2% | 4,6% | 0,0% | 0% | 25,8% |
| US | 36,9% | 0,4% | 2,2% | 4,7% | 10,6% | 3,6% | 1,2% | 0,0% | 40,4% |

² TW "Other" cao vì nhiều head-term 日語/日文 + tên trung tâm không khớp luật đơn giản — đọc §2 (top keyword) đáng tin hơn bảng này cho TW.
³ **AI**: nhóm từ khoá AI-tiếng-Nhật (AI dịch/luyện nói, ChatGPT/DeepL tiếng Nhật…) hiện **rất nhỏ**: US 1,2% (~89k/th, phần lớn là **DeepL** — công cụ dịch AI); JP 0,3% (chatgpt 日本語 ~33k); VN/TW/ID ≈ 0. **Dưới ước lượng** mức thay thế thật (đa số user chuyển sang AI qua từ khoá generic "ChatGPT/DeepL" không kèm "tiếng Nhật" → không lọt seed) — cần đo bằng survey/in-app, xem [[project_mazii_v68_regression]].

**Đọc định hướng (bám §2, không bám § này):** VN/ID/US nghiêng **dịch + nhập môn bảng chữ**; TW nghiêng **luyện thi + lớp học** (không dịch/tra); JP **phần lớn là tra cứu Kanji kiểu bản ngữ** (suy luận từ nội dung + độ lớn, tín hiệu người-học-L2 chỉ ~1,8% — xem chú thích ¹). Nhu cầu "học bài bản / ngữ pháp / từ vựng" nhỏ ở mọi thị trường.

---

## 4. Xu hướng 12 tháng (07/2025 → 06/2026)

> Dashboard: [`Reports/Visual/keyword-trend-dashboard_20260710.html`](../../../Visual/keyword-trend-dashboard_20260710.html). Số tháng của Keyword Planner làm tròn + nhiễu → đọc **mùa vụ (nhiều tháng)**, không đọc từng tháng lẻ. 12 tháng = 1 chu kỳ ⇒ "mùa vụ" vs "xu hướng" chỉ **tương đối** (chưa có YoY nhiều năm).

**Hình dạng (robust ở cấp market-total, không cần phân loại theme):**

| Thị trường | Đỉnh | Đáy | Ghi chú |
|---|---|---|---|
| JP | T1/2026 | T8/2025 | Phẳng (±8%) |
| VN | T3/2026 | T12/2025 | Nhích lên đầu Q2 |
| TW | T3/2026 | T2/2026 | Dao động mạnh theo lịch thi |
| ID | T8/2025 | T3/2026 | Đỉnh mùa T8 → hạ → **3 tháng gần đi ngang ~1,9M** (không rơi tiếp) |
| US | T11–T1 | T6/2026 | Đỉnh đầu năm → hạ (cùng kiểu mùa vụ với ID) |

**Mùa vụ đáng chú ý (quan sát — cần kiểm chứng in-store trước khi hành động):**
- **Sóng JLPT, đỉnh khác nhau theo thị trường:** JP đỉnh T8 (621.880) & T1 (469.710); ID đỉnh T8 (297.690); **TW đỉnh T3 (95.230)** > T8 > T1. ⇒ Nếu làm ASO organic thì canh **đúng đỉnh từng market**. ⚠️ Không "front-run ASA JLPT": đổ paid vào đỉnh mùa = CPI đấu giá cao nhất; "jlpt" generic hút tệp app luyện thi chuyên (Migii) → CR thấp trên app từ điển.
- **Hiệu ứng đầu năm:** cầu dịch/tra cứu nhích lên quanh T12–T3 (VN "dịch" +117% T12→T3). Tín hiệu thời điểm content/campaign — nhưng là cầu web, phải soi install thật theo tháng của Mazii.
- **VN brand có mùa:** "mazii" 47k (T12/T1) → 85.710 (T3). ⚠️ Không bật ASA Brand "mazii" để "thu hoạch" — brand đã thắng organic gần tuyệt đối → paid chỉ cannibalize organic (KB [[asa-cannibalization]] + kill-switch).

---

## 5. Caveat + data gap + file

**Caveat:**
1. **Google WEB search, KHÔNG phải in-store App Store/Play** → proxy mức quan tâm + ý định, KHÔNG bằng install-intent / ranking ASO. Cầu trong store (đặc biệt JLPT qua app chuyên thi) bị dưới ước lượng.
2. **Không so sánh volume cross-market** (mức lọc/seed/trần 10k khác nhau; chưa per-capita). Chỉ dùng **within-market**.
3. **Chưa validate với thước đo giá trị:** cột `competition`/`top_page_bid` (proxy WTP) chưa dùng; **chưa** đối chiếu cầu với install/CR/ARPPU thật của Mazii (Business Metrics, ASC, Play Console) — bắt buộc làm trước mọi quyết định.
4. **Bỏ kênh discovery phi-Google:** tệp mobile-first (ID/VN) tìm app qua TikTok/YouTube/App Store search — không trong data này.
5. **Phân loại theme là directional** (bucket Other lớn); độ tin cao nhất nằm ở §1 (fact chính xác) + §2 (top keyword thật), không ở §3.
6. GKP làm tròn volume theo bậc; JP & US chạm trần 10.000 từ khoá (cắt đuôi).

**Data gap:** in-store keyword volume toàn universe (cần Asodesk/AppTweak trả phí); segment người Việt/nước ngoài **đang ở JP** (chưa pull JP × tiếng Việt); YoY nhiều năm.

**File bàn giao (mọi số report khớp các file này):**
- Script phân loại (audit tái lập, 8 theme + AI, minh bạch regex): `scripts/keyword_demand_classify.py`
- Raw snapshot chính (5 file) + **nhóm AI** (5 file `..._ai_...`): `Raw Data/Market Metrics/2026/kw Volume/MA_kwSearchVol_gkp_{market}[_ai]_2026-07-10.csv`
- Raw trend 12 tháng chính + AI (long-format): `MA_kwTrend_gkp_{market}[_ai]_2026-07-10.csv`
- Consolidated (31.282 dòng, cột `theme`+`is_brand`+`is_ai`+`is_gt_tool`+`is_phrase_lookup`+`is_noise`+`addressable`): `Reports/ASO/global/2026/07/keyword-market-demand_consolidated_20260710.csv`
- Theme-share (khớp §3, 9 theme): `keyword-market-demand_theme-share_20260710.csv` · Trend theo theme: `keyword-market-trend_12m_bytheme_20260710.csv`
- **Dashboard tương tác (dark, 4 tab: Cơ cấu theme + guide định nghĩa / Xu hướng 12 tháng / Nhóm AI / JP bản ngữ-vs-người học):** `Reports/Visual/keyword-trend-dashboard_20260710.html`
- Công cụ pull tái dùng: `scripts/google_ads_pull.py --preset keyword_ideas [--monthly] --seeds-file <json>`

---

## 6. The Evil — 2 vòng phản biện & xử lý

Bản nháp đầu bị chấm **Flawed (3/10)** 2 vòng. Gốc lỗi qua 2 vòng: (a) **suy thẳng từ % web sang xếp hạng đầu tư + định vị** (vượt data); (b) **3 hệ số theme lệch nhau** (§3 dùng số agent lọc tay không có trong file; CSV bàn giao cho số khác — user mở file ra số ngược report).

**Đã xử lý ở bản này:**
- Bỏ hẳn **xếp hạng volume cross-market** + câu "focus VN" (over-reach data không đỡ) → §0 nêu rõ report KHÔNG dùng để xếp hạng/định vị.
- **1 script phân loại xác định** cho tất cả → §1/§2/§3 + CSV + dashboard cùng nguồn, tái lập được; bỏ số agent-lọc-tay không audit được.
- Hạ theme-% xuống **directional** (bucket Other lộ ra), đôn **fact chính xác (§1) + top keyword thật (§2)** lên làm xương sống.
- Áp **cùng bộ lọc noise + GT-tool + phrase-lookup đồng đều 5 thị trường** (sửa lỗi "chỉ deflate JP/US") — GT-tool US 35%, VN 12,5% đo đồng nhất.
- Bỏ "front-run ASA JLPT" (sai tháng TW + cannibalize organic) → chỉ còn quan sát mùa vụ + cảnh báo KB kill-switch.
- Mọi hàm ý còn lại đều gắn điều kiện **"cần kiểm chứng với data in-store/install/CR"**.

*Full critique: workflow `the-evil` runs `wf_a3d77322-c63` (vòng 1) + `wf_a73541b8-ae0` (vòng 2).*
