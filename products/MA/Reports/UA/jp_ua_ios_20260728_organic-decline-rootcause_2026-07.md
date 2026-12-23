# JP iOS — Vì sao User Organic giảm? Root-cause (tháng 7/2026 YoY)

> **Report Date:** 28/07/2026 (**v2 — sửa sau phản biện The Evil**, xem §Changelog)
> **Period:** Tháng 7/2026 (day-matched **01–20/07** cho ASC funnel) YoY
> **Market × Platform:** JP × iOS
> **Scope:** Organic install decline (KHÔNG phải Re/doanh thu). Nối tiếp report cannibalization cùng ngày.
> **Nguồn:** ASC iOS 4-source funnel (Impression/PPV/Install API), BusMetrics (Power BI)
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** UA Leader (leader-mkt hub) | **Yêu cầu bởi:** Leader MKT - LuongTD

---

## TL;DR (đã hạ claim sau The Evil)

**Điều VỮNG:** organic install mất tập trung ở **App Store search** — install search **−20% YoY** trong khi app hiện ra trong search **+42% nhiều hơn**. → **KHÔNG phải mất visibility/ranking đơn giản** (visibility tăng). Đây là điểm chắc chắn, đo được day-matched.

**Điều KHÔNG phải:** em từng gọi đây là **"conversion collapse −44%"** — **overclaim**. ~**61%** con số "CR −44%" chỉ là mẫu số impression phồng (+42%), không phải conversion tệ đi.

**Điều ĐỊNH VỊ được (tách 2 tầng — StoreSearch PPV dùng được, chỉ Browse/AppReferrer hỏng):**
- Impression **+42%** nhưng **PPV (lượt mở trang) phẳng −5%** → phần impression tăng **KHÔNG ra tap = low-intent (dilution)**; impression-tăng KHÔNG phải cầu tăng.
- **PPV ≈ phẳng** (proxy intent thật) trong khi **install −20%** → drop nằm ở tầng **PPV→Install (quyết định trên trang)**: người mở listing rồi tải ít hơn. *(Directional: install/PPV >100% do PPV undercount → không phải số chốt.)*
- → **Không phải mất cầu/ranking; là tầng quyết-định-trên-trang.** Nguyên nhân TRONG tầng đó (review/rating, ads-ép/AI-gate, hay đối thủ so sánh lúc quyết định) **chưa tách được** — cần §5.

**Confidence:** WHAT (install −20% dù impr +42%; drop ở tầng page-decision) = 🟡; nguyên nhân cụ thể trong tầng = ⚠️ Assumption. AI substitution: **yếu cho JP** (evidence VN/TW Q2; PPV phẳng phản bác demand-loss).

---

## Changelog v1 → v2 (The Evil verdict v1 = Flawed 3/10)

| Sửa | v1 (sai/overclaim) | v2 |
|---|---|---|
| Headline | "CR sập −44% → conversion collapse" | "install −20% dù impression +42%"; CR −44% có ~61% là artifact mẫu số |
| Dilution | "FALSIFIED cho T7" (dùng so 20 ngày vs 31 ngày) | **Khôi phục — LIVE**: impression +42% day-matched → dilution low-intent là ứng viên thật |
| Ranking | "FALSIFIED" | impression ≠ ranking → "unlikely nhưng chưa loại hẳn, cần keyword rank" |
| AI substitution | "nhánh trội" | hạ ngang các nhánh; evidence VN/TW không JP; impression-rise phản bác |
| Tầng rớt | ngầm định ở listing (route Product) | **không định vị được** (PPV lỗi) → không route Product chắc |
| PoP T6 | +39% (chia sai /30) | full T6 → −15% |

## 1. Điều VỮNG — tách theo source, day-matched 01–20/07

| Source | Bản chất | Impression 25→26 | Install 25→26 |
|---|---|---|---|
| **StoreSearch** | search chủ động (high intent) | 59.083 → 84.147 (**+42%**) | 3.075 → 2.448 (**−20%**) |
| **Browse** | Apple đẩy editorial (low intent) | 88.332 → 106.799 (+21%) | **0 → 0** (hiển thị chay, không ra install) |
| **AppReferrer** | spillover social | (không cấp) | 47 → 112 (+138%) |
| **WebReferrer** | link web | (không cấp) | 6 → thiếu file |

**Đóng góp Δ organic install (store-level):** StoreSearch **−627** = gần như toàn bộ; AppReferrer +65; Browse 0. → Mức organic giảm đo-được-ở-store là câu chuyện của **SEARCH**.

**Hai fact không confound (dùng làm nền):** (1) install search **−20%**; (2) impression search **+42%**. → app hiện ra nhiều hơn nhưng tải ít hơn. Chấm hết phần chắc chắn.

## 2. Vì sao KHÔNG được gọi "conversion collapse"

CR = Install/Impression = 5,20% → 2,91% (−44% tương đối). Phân rã log:
- Do **install giảm** (−20%): **~39%** của mức CR drop — tín hiệu thật.
- Do **impression tăng** (+42%): **~61%** của mức CR drop — **artifact mẫu số**, không phải conversion tệ đi.

→ "CR −44%" **cường điệu**. 

**Tách 2 tầng (StoreSearch PPV dùng được), day-matched 01-20:**

| Tầng | 2025 | 2026 | YoY |
|---|---:|---:|---:|
| Impression | 59.083 | 84.147 | +42% |
| PPV (mở trang) | 2.353 | 2.226 | **−5%** |
| Install | 3.075 | 2.448 | **−20%** |
| Tap-through (PPV/Impr) | 3,98% | 2,65% | −34% |
| Page-conv (Install/PPV) | 130,7% | 110,0% | −16% *(>100% = PPV undercount, directional)* |

**Đọc:** Impr +42% mà PPV chỉ −5% → impression tăng **không ra tap** = **dilution low-intent** (tap-through rate rớt vì mẫu số phồng, không phải tap ít đi về tuyệt đối). PPV (intent thật) **phẳng**; install −20% → drop ở tầng **PPV→Install (quyết định trên trang)**. Không phải mất cầu (PPV phẳng), không phải mất ranking (impr tăng).

## 3. DELTA-RCA — vì sao install search −20% (đã tách tầng)

| Nhánh | Verdict (sau khi tách 2 tầng) |
|---|---|
| **Dilution** (impression +42% low-intent) *(state)* | **XÁC NHẬN** ở tầng trên — PPV phẳng dù impr +42%. Giải thích phần lớn "CR −44%". Nhưng KHÔNG giải thích install −20% (tầng sau). |
| **Mất ranking/visibility** *(state)* | **Unlikely** — impr +42%, PPV không sụt. Chưa loại hẳn (impr ≠ ranking; cần keyword-rank JP T7). |
| **Tap-through loss** (ít người mở trang) *(env)* | **Largely falsified** — PPV (tuyệt đối) chỉ −5%, gần phẳng → không phải ít tap đi. |
| **Page-conversion** (mở trang rồi tải ít hơn: review/rating, ads-ép/AI-gate, đối thủ lúc quyết định) *(code/product + env)* | **NƠI DROP** — install −20% vs PPV −5%. Tầng cần đào; nguyên nhân trong tầng (product vs competitor) chưa tách. |
| **AI substitution / demand** *(env)* | **Yếu cho JP** — PPV phẳng phản bác demand-loss; evidence chỉ VN/TW Q2. |

**RC-6:** ĐÃ định vị **tầng** (page-decision, PPV→Install) + loại 3 nhánh (dilution ở tầng trên; tap-through; demand-loss). **Chưa tách** nguyên nhân TRONG tầng: product (review/ads/AI-gate) vs cạnh tranh (đối thủ thắng lúc so sánh). Điểm dừng = §5. *(Caveat: install/PPV >100% do PPV undercount → localization directional, không phải chốt cứng.)*

## 4. Reconcile BM vs ASC (giữ nguyên — không bị The Evil bác)

BM User Organic giảm −1.468 (1-22) nhưng ASC store-level chỉ −568 (1-20). Chênh ~−800 KHÔNG ở Browse/AppReferrer (Browse=0, AppReferrer tăng) → nhiều khả năng **re-install organic** (ít user cũ cài lại) + khác biệt attribution MMP vs store-level. *Cần tách NU/RU organic để định lượng — chưa làm.*

## 5. Việc cần làm (để thật sự chốt — thứ tự ưu tiên)

1. **Sửa/pull lại PPV StoreSearch** (tách Impression→PPV→Install) → định vị tầng rớt là tap-through hay page-conversion. **Đây là việc quyết định routing** — làm trước.
2. **Keyword rank JP tháng 7** (trực tiếp, không suy từ impression) → loại/nhận nhánh ranking.
3. **Competitor JP tháng 7** (Sensor Tower/ASA) → nhánh tap-through/cạnh tranh.
4. **Re-verify review JP tháng 7** (không dùng Q2 VN/TW) → nhánh page-conversion/AI.
5. **Tách NU vs Re-install organic** → mảnh ~−800 ngoài search.

→ **CHƯA route Product** cho tới khi #1 cho biết rớt ở tầng nào. Route sớm = rủi ro Product điều tra listing/regression trong khi gốc ở tap-tier (ASO/UA).

## 6. Caveat

- CR −44% có ~61% là artifact mẫu số → KHÔNG dùng làm bằng chứng "conversion tệ đi".
- "Không mất ranking" chỉ suy từ impression (≠ ranking) → chưa chắc, cần keyword rank.
- Kết luận suy từ StoreSearch (đo được), chưa verify ~40% phần giảm ở organic-ngoài-search.
- Nhánh AI/friction dựa review Q2 VN/TW + JP-T7 mẫu 5 bài → ⚠️ Assumption cho JP.
