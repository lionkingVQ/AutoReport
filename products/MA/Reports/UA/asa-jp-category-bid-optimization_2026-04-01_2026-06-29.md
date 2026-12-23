# ASA Campaign Analysis — JP_MA_Trungdt_Category (Bid & Spend Optimization)

> **Report Date:** 30/06/2026
> **Period:** 01/04/2026 → 29/06/2026 (90 ngày, daily) · momentum: last 14d (16–29/06) vs prev 14d (02–15/06) · trend: weekly buckets
> **Nguồn dữ liệu:** Apple Ads (Search Ads) Campaign Management API v5 — read-only (pull `scripts/asa_pull.py --campaign-deep 1552026758`)
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** Claude (UA / Paid Ads)
> **Yêu cầu bởi:** Leader MKT - LuongTD

---

## 0. Định nghĩa số dùng trong report
- **CPI (tap)** = spend / tapInstalls (install từ lượt chạm — chỉ số mình **kiểm soát được bằng bid**). Đây là CPI chính dùng để ra quyết định bid.
- **CPI (total)** = spend / totalInstalls (gồm cả view-through + re-download — luôn thấp hơn, dùng tham khảo).
- **avgCPT** = giá thực trả mỗi lượt chạm. **Bid** = giá trần (max CPT) mình đặt.
- Campaign: ID `1552026758`, JP, iOS Search Results, **MANUAL_CPT**, **daily budget $100**, tạo 04/2024.

---

## 1. Tổng quan kỳ (90 ngày)
| Chỉ số | Giá trị |
|---|---|
| Spend | $3.243 (~$36/ngày) |
| Taps | 6.727 · tapInstalls 3.363 · totalInstalls 4.114 |
| CPI (tap) | **$0,96** · CPI (total) $0,79 |
| avgCPT | $0,48 · CR (tapInstall/tap) 50% |

## 2. Spend có chạm trần budget không? → **KHÔNG.**
| | avg/ngày | Số ngày chạm trần ($100) |
|---|---|---|
| Cả kỳ | $36,04 | **0 / 90** |
| Prev 14d | $35,62 | 0 / 14 |
| Last 14d | $32,97 | 0 / 14 |

**Max chi 1 ngày cao nhất = $56,88.** Campaign chỉ dùng ~**36% budget**, chưa bao giờ chạm trần.

**Tại sao không tiêu hết budget? — DELTA-RCA (đã sửa lỗi cơ chế đấu giá)**

> **Sửa lỗi:** Bản trước kết luận "bid không phải nút thắt" dựa trên avgCPT $0,48 ≪ bid trần $55. **Lập luận đó SAI.** ASA là đấu giá **giá-nhì**, thắng slot theo **(bid × relevance)**. Nếu đối thủ đặt bid trần cao hơn (vd $70 > $55 của mình) thì **họ chiếm hiển thị, mình không show** ở keyword đó — dù cả hai cuối cùng chỉ trả <$1 (giá-nhì). avgCPT thấp **chỉ mô tả các auction mình ĐÃ thắng** (trả giá-nhì rẻ); các auction mình **THUA là vô hình** (không hiển thị, không tốn tiền, không vào CPT). → **Không thể suy ra impression share từ khoảng cách avgCPT–bid.**

Nhánh MECE:
- `[config/budget]` Budget cap → **LOẠI** (cứng: 0/90 ngày chạm $100, dùng 36%, max ngày $56,88).
- `[bid vs đối thủ → impression share]` Bid trần thua đối thủ ở keyword volume cao → mất hiển thị → **NHÁNH KHẢ DĨ MẠNH** (không còn bị loại). Bid trần $55 **chưa chắc** đủ thắng các keyword cạnh tranh — không quan sát được bid đối thủ.
- `[env/relevance]` Relevance/ad rank thấp → thua dù bid ngang → **khả dĩ** (ad rank = bid × relevance).
- `[state/supply]` Hết nhu cầu search thực của bộ keyword → **khả dĩ**.
- `[Other]` Keyword set hẹp / match type (222 cấu hình, ~59 có spend) → **khả dĩ**.

**Chốt (RC-6):** Chỉ **budget** bị loại chắc chắn. **Bid KHÔNG bị loại** — là đòn bẩy hợp lệ để giành impression đang mất vào tay đối thủ. Phân định bid-vs-relevance-vs-supply cần **impression-share report** hoặc **test nâng bid có kiểm soát + theo dõi CPI**.

### 2b. Impression-share (đã pull — bằng chứng cứng phân định nhánh)
Nguồn: ASA Custom Reports — Impression Share, JP, WEEKLY/LAST_4_WEEKS, org-level (gộp mọi camp Mazii JP). 255 search term của Mazii.

**Phân bố thị phần hiển thị của Mazii (JP):**
| Mức share | Số term | |
|---|---|---|
| ~0 (≤0,1) | **97 (38%)** | gần như không hiển thị |
| Yếu (0,1–0,5) | 66 | |
| TB (0,5–0,7) | 24 | |
| Mạnh (≥0,7) | 68 | chủ yếu là term **brand/niche pop thấp** (mazii kanji, nihongo dictionary, kanjijo) |

**→ LOẠI nhánh "supply hết":** có **rất nhiều search term phổ biến (pop 3–4)** mà Mazii share ~0 → nhu cầu search tồn tại, mình **không bắt được** (không phải hết cầu).

**Nhưng phải lọc — phần lớn term "đang thua" KHÔNG nên đuổi** (sai intent / brand người khác):
- **Sai intent (bàn phím/gõ chữ):** キーボード, japanese keyboard, タイピング, simeji, atok, しめじ — đúng cụm leak CPI đã nêu §5. Share ~0 ở đây là **tốt**, không cần giành.
- **Brand app khác / app chị em:** mijii jlpt, riki nihongo (Migii — app của chính eUp), classi, irodori, metamoji, shirabe jisho — relevance thấp, không nên cạnh tranh nội bộ.

**Headroom — nhưng phải soi thêm CR ở mức keyword (xem §8):** các term JP-script generic `辞書`/`漢字`/`漢字検索` tuy share ~0 + phổ biến, **nhưng khi mình THẮNG thì CR thấp (32–38%) → CPI $1,2–1,4** (cao hơn blended). Tức "giành thêm" các term này = mua traffic kém chất → **KHÔNG phải target nâng bid tốt** (dù share thấp). Lý do: 辞書/漢字 generic thường là người tìm từ-điển-quốc-ngữ/Hán-tự bản địa, không khớp app học JLPT của mình. Coverage-gap `単語帳` (pop4) đáng test nhưng nhỏ.

**Chốt phân định:** Underspend là **đa nhân quả** — (a) outbid/low-relevance ở **một nhóm term category liên quan** (headroom thật, vừa phải) + (b) phần lớn "thua" là term off-intent/brand không nên đuổi. **KHÔNG phải supply hết, KHÔNG phải budget.** Tách bid-vs-relevance ở nhóm (a) = test nâng bid trên đúng các term đó, xem share có lên không.

## 3. CPI toàn camp đang tăng hay giảm? → **GIẢM (cải thiện) ~18%.**
| Tuần | Spend | tapInstalls | **CPI (tap)** | CPI (total) | avgCPT |
|---|---|---|---|---|---|
| W14 (đầu 04) | $172 | 165 | 1,04 | 0,85 | 0,59 |
| W17 | $287 | 260 | 1,11 | 0,89 | 0,49 |
| W19 | $251 | 228 | 1,10 | 0,86 | 0,47 |
| W22 | $154 | 198 | 0,78 | 0,63 | 0,43 |
| W25 | $270 | 308 | 0,88 | 0,74 | 0,47 |
| W26 (cuối 06) | $189 | 238 | **0,79** | 0,61 | 0,42 |

CPI (tap) từ ~$1,05 (tháng 4) **xuống ~$0,80–0,88** (tháng 6). Phân rã (đẳng thức CPI(tap) = avgCPT / CR): CR giữ ~50% (gần như không đổi) → toàn bộ mức giảm CPI là do **avgCPT giảm** ($0,59 → $0,42, −29%) = **fact (proven)**. *Vì sao* avgCPT giảm (cạnh tranh mỏng đi / relevance cải thiện) = **giả thuyết, chưa verify**. **CPI hiện tại đang ở vùng tốt nhất 90 ngày.**

## 4. Ad group nào hiệu quả / kéo CPI? (cả kỳ, xếp theo spend)
| Ad group | Spend | tapInstalls | **CPI(tap)** | CR | avgCPT | bid trần | cpaGoal |
|---|---|---|---|---|---|---|---|
| KW Từ điển | $997 | 1.070 | 0,93 | 57% | 0,53 | 20 | 1,4 |
| KW Học từ vựng | $722 | 744 | 0,97 | 53% | 0,51 | 38 | 1,4 |
| Best - EN | $518 | 557 | 0,93 | 47% | 0,44 | 10 | 1,3 |
| Best - zh | $261 | 235 | 1,11 | 40% | 0,44 | 10 | 0,8 |
| KW Dịch | $242 | 286 | **0,84** ✅ | 64% | 0,54 | 30 | 1,4 |
| **Best - JP** | $199 | 116 | **1,72** ⚠️ | **20%** | 0,34 | 10 | 0,8 |
| KW Kanji | $192 | 190 | 1,01 | 52% | 0,52 | 30 | 1,0 |
| Best - VN | $113 | 165 | **0,68** ✅ | 60% | 0,41 | 10 | 1,2 |

- **Hiệu quả nhất:** `Best - VN` (CPI $0,68), `KW Dịch` ($0,84). Hai trụ lớn `KW Từ điển` + `KW Học từ vựng` ổn (~$0,93–0,97) và đang **cải thiện** (last14: 0,74 và 0,88).
- **Kéo CPI lên rõ nhất:** `Best - JP` — CPI **$1,72**, CR chỉ **20%**. Đây là keyword category bằng **tiếng Nhật bản địa** hút nhiều tap nhưng sai intent (người tìm "bàn phím/nhập liệu", không phải từ điển). avgCPT rẻ ($0,34) nhưng CR tệ → CPI cao. **Đây là điểm rò rỉ CPI lớn nhất camp.**

## 5. Keyword — thắng & rò rỉ
**Top hiệu quả (rẻ + nhiều install, nên scale):** `nihongo dictionary` (CPI $0,65, 445 install, bid $55) · `translate japanese` ($0,73) · `nihongo` ($0,73) · cụm romaji EN nói chung rẻ và convert tốt.

**Rò rỉ CPI (spend cao, CPI cao — sai intent, nên chặn/giảm):**
| Keyword | Spend | taps | tapInstalls | CPI(tap) | CR | Vấn đề |
|---|---|---|---|---|---|---|
| 日本語入力 | $65 | 301 | 31 | **2,09** | 10% | intent "nhập liệu/bàn phím" |
| japanese keyboard | $58 | 181 | 43 | 1,35 | 24% | intent bàn phím |
| 日文字典 | $59 | 125 | 45 | 1,30 | 36% | — |
| kana | $31 | 60 | 23 | 1,33 | 38% | — |

`japanese dictionary` (spend $553, CPI $1,13) và `japanese grammar` ($1,28) chi nhiều, CPI trên mức blended — nhưng nguyên nhân là **CR**, không phải trả giá đắt (avgCPT $0,55–0,61 << bid $30–50). Đòn bẩy ở đây là **relevance/CPP**, không phải bid.

---

## 6. Khuyến nghị — tăng spend mà giữ CPI

> **Insight cốt lõi (ĐÃ SỬA):** Nâng max CPT bid **LÀ** một đòn bẩy hợp lệ để tăng spend. Đấu giá ASA = **giá-nhì + thắng theo (bid × relevance)**: đối thủ bid trần cao hơn → họ chiếm slot, mình không hiển thị ở keyword đó. Bid trần $55 của mình **chưa chắc** thắng các keyword volume cao (không quan sát được bid đối thủ; avgCPT thấp chỉ phản ánh các auction đã thắng, không phản ánh phần thua). **Tradeoff:** thắng thêm auction cạnh tranh → CPT/CPI **biên** nhích lên → phải nâng bid **từng bước + theo dõi CPI**, không nâng đại trà. Cùng với đó: **mở rộng độ phủ keyword + dọn intent rác + cải thiện relevance** (hạ "giá vào cửa").

**A. Tăng spend — 3 đòn bẩy (chạy song song):**
1. **Nâng bid ở các term EFFICIENT (CPI thấp) — không phải ở mọi term share thấp.** Chi tiết per-keyword ở §8. Target nâng: term romaji EN convert tốt còn dư share (`kanji study`, `japanese flashcards`, `learn japanese easily`, `translate japanese`, `japanese learning`) + cụm VN nhỏ (`từ điển nhật việt`, `từ vựng tiếng nhật`). Nâng **từng bước (+25–40%)**, theo dõi 5–7 ngày: share/taps tăng → đang bị outbid; không đổi → relevance trần (sửa metadata/CPP). Ngưỡng chặn CPI tap ≤ $1,1. **Lưu ý:** các term efficient nhất (`nihongo dictionary`) đã **share 0,9–1,0 = thống trị** → nâng bid vô ích. **KHÔNG nâng** cụm off-intent (キーボード/タイピング/simeji/atok) hay brand Migii (mijii jlpt/riki).
2. **Nhân bản cụm romaji EN rẻ nhất**: thêm biến thể (`japanese dict`, `nihongo translator`, `japanese vocabulary`, `jp dictionary`, `nihongo grammar`…) vào `KW Từ điển` / `Best - EN`. Vùng CPI thấp nhất, còn dư địa volume.
3. **Bật 1 ad group Search Match (discovery) có kiểm soát:** bid ~$0,6–0,8 + **negative keywords** (`keyboard`, `入力`, `kana`), theo dõi 2 tuần → keyword convert tốt tách ra bid riêng.

> Đòn bẩy 1 vs 2-3 không loại trừ nhau: 1 giành thêm phần thị phần ở keyword ĐÃ có; 2-3 mở keyword MỚI. Mục tiêu nâng spend ~$36 → ~$55–70/ngày (vẫn dưới trần $100).

**B. Giữ/giảm CPI (dọn rò rỉ — làm song song):**
3. **`Best - JP`:** giảm defaultBid $10 → ~$5 **và** siết keyword/match (loại các term bản địa hút sai intent). Hoặc tách riêng để cô lập. Đây là nguồn kéo CPI lớn nhất (CR 20%).
4. **Chặn intent "bàn phím/nhập liệu":** thêm negative `keyboard`, `入力`; pause/giảm bid `日本語入力`, `japanese keyboard`, `kana`. Giảm ngay ~$1,5–2/install ở các term này.
5. **`japanese dictionary` / `japanese grammar`:** không đụng bid (đang trả rẻ); cải thiện CPI qua **CR** — kiểm tra CPP/screenshot cho intent từ điển/ngữ pháp.

**C. KHÔNG hạ đại trà bid trần (sửa khuyến nghị cũ):** Vì giá-nhì, bid trần $20–55 **không** làm mình trả đắt (vẫn trả giá-nhì ~$0,48) nhưng **bảo vệ impression share** — nếu hạ về $2–3, mình sẽ THUA các auction có "giá vào cửa" > $3 và mất hiển thị. Chỉ hạ bid **có chọn lọc** ở các term intent-rác/CPI cao (mục B), không hạ ở term hiệu quả.

**Kỳ vọng:** A nâng spend từ ~$36 → ~$55–70/ngày; B kéo blended CPI(tap) từ ~$0,85 xuống ~$0,75–0,80. Spend tăng ~70–90% mà CPI vẫn cải thiện nhẹ.

---

## 7. Caveat
- Hành động trên cần thực thi trong UI Apple Ads (API hiện ở quyền **read-only**, không đổi bid được) → chuyển **UA (TrungDT)** thực thi.
- **Root-cause underspend đã phân định** (xem §2b, có impression-share): đa nhân quả — outbid/low-relevance ở nhóm term category liên quan (headroom thật, vừa phải) + phần lớn "thua" là off-intent/brand không nên đuổi. KHÔNG phải supply hết, KHÔNG phải budget. Còn lại 1 nhánh chưa tách trong nhóm headroom: *bid* vs *relevance* → test nâng bid (A1) sẽ tách (share lên = bid; không lên = relevance).
- **Impression-share là org-level** (gộp mọi camp Mazii JP — brand/JLPT/category), không tách riêng `JP_MA_category`. Một term "mình đã bid" có thể được camp khác phủ. Hướng hành động không đổi, nhưng khi setup nên kiểm tra term thuộc camp nào.
- Data impression-share: WEEKLY/LAST_4_WEEKS, share dạng khoảng decile (vd 0,0–0,1), `searchPopularity` thang 1–5. Term <10 impression/ngày bị Apple loại khỏi report (nên nhiều long-tail không xuất hiện).

---

## 8. Keyword theo theme + chiến lược bid (chi tiết per-keyword: `asa-jp-category-bid-actions.csv`)

**Quy tắc bid (minh bạch, áp cho 54 keyword có taps ≥10/90 ngày):** anchor target CPI(tap) ~$0,90. CPI ≤0,70 → **TĂNG +40%**; 0,70–0,90 → **+25%**; 0,90–1,15 → **GIỮ**; >1,15 → **GIẢM −30%** (đa phần do CR thấp → song song sửa CPP). Off-intent → **PAUSE + negative**. Brand app khác/Migii → **GIẢM/pause**. Term đã share ≥0,7 → **GIỮ** (đang thống trị, nâng vô ích).

| Theme | #kw | Spend 90d | CPI | Hành động chính |
|---|---|---|---|---|
| Từ điển / Dictionary | 10 | $1.122 | 0,95 | GIỮ 2 trụ `japanese dictionary` / `nihongo dictionary`; GIẢM cụm JP-script generic `辞書`/`日文字典`/`dictionary` (CR thấp, CPI 1,2–2,0) |
| Học tiếng Nhật (chung) | 18 | $936 | 0,86 | TĂNG cụm romaji `nihongo`/`learn japanese`/`japanese learning`/`learn japanese easily`; GIẢM cụm `日本語`/`日本語検定` generic (CPI 1,3–1,5) |
| Kanji | 6 | $296 | 1,08 | TĂNG `kanji study` (0,85); GIẢM `漢字`/`kanji lookup`/`漢字検索` (CR 34–38%) |
| Dịch / Translate | 8 | $272 | 0,88 | TĂNG `translate japanese`/`japanese translator`/`translate japan`; GIẢM `translate`/`翻译` (CR thấp) |
| Ngữ pháp / Grammar | 2 | $201 | 1,24 | GIẢM `japanese grammar` ($195, CPI 1,28); TĂNG `ngữ pháp tiếng nhật` (VN, 0,65) |
| Kana | 4 | $198 | 1,07 | GIỮ `katakana`; GIẢM `hiragana practice`/`kana` (CPI 1,26–1,33) |
| Từ vựng / Vocabulary | 3 | $73 | 0,89 | GIỮ `vocabulary japanese`; TĂNG `từ vựng tiếng nhật` (VN, 0,45) |
| Off-intent (bàn phím/gõ) | 2 | $123 | 1,66 | **PAUSE** `日本語入力` (CPI 2,09, CR 10%) + `japanese keyboard`; thêm negative `keyboard`/`入力`/`タイピング` |

**Top moves đáng tiền nhất (xếp theo tác động):**
1. **CẮT** (giảm CPI + free budget): pause `日本語入力` + `japanese keyboard`, thêm negative bàn phím. Bỏ ~$123/90d ở CPI $1,66.
2. **GIẢM −30%** nhóm relevant-nhưng-CR-thấp: `japanese grammar` ($195), `漢字` family, `dictionary`/`辞書`/`日文字典` JP-generic, `hiragana practice`, `japanese english`. Kéo blended CPI xuống.
3. **TĂNG +25–40%** nhóm efficient còn room: `kanji study`, `japanese flashcards`, `translate japanese`, `learn japanese easily`, `japanese learning`, `japanese lessons` + cụm VN (`từ điển nhật việt`, `từ vựng tiếng nhật`, `ngữ pháp tiếng nhật`).
4. **GIỮ + theo dõi 2 trụ doanh số:** `japanese dictionary` ($553, 17% spend camp, share 0,6–0,7 → có thể test **+15%** để giành nốt share, chốt CPI ≤ $1,2 + cải thiện CR qua CPP); `nihongo dictionary` (share 0,9–1,0 đã thống trị → giữ).

**Net kỳ vọng:** blended CPI(tap) ~$0,85 → **~$0,75–0,80** (nhờ cắt/giảm nhóm CPI cao); spend **+15–25%** từ raise nhóm efficient + giành nốt share `japanese dictionary`. ⚠️ **Để tăng spend mạnh hơn (gấp rưỡi+) phải MỞ keyword mới + cải thiện relevance** — trên bộ keyword hiện tại camp đã khá bão hòa (term efficient nhất đã thống trị share; term share thấp đa phần CR kém hoặc off-intent).
- CPI lead theo **tap-through**; nếu team chốt đọc theo total-install, trừ ~18% mọi con số CPI ở trên.
