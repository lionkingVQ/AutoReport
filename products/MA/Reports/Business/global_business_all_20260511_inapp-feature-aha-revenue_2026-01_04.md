# In-App Feature Analysis — Aha Moment & Revenue Drivers (5 thị trường × 2 OS)

> **Report Date:** 11/05/2026 | **Period:** 01/01/2026 – 30/04/2026 (4 tháng) | **So sánh:** N/A (báo cáo single-period đầu tiên về tracking feature)
> **Nguồn dữ liệu:** Firebase event export (`Inapp_<OS>_<Country>_0101-300426.xlsx`, 10 files), event taxonomy theo [`knowledge-base/product/feature-gating.md`](../../knowledge-base/product/feature-gating.md)
> **Phân tích bởi:** Performance Leader
> **Yêu cầu bởi:** Performance - DucND

---

## TL;DR

1. **Aha moment toàn cầu duy nhất:** `DictScr_Word_Result_Success` (tra cứu từ vựng thành công). Xuất hiện top-1 Avg Event ở 9/10 (country × OS), cả FO lẫn RU. Đây là **anchor activation event** — mọi market đều cần user trải nghiệm thành công action này trước khi nghĩ tới mua.
2. **Revenue feature CR cao nhất (FO):** `SettingScr_Voice_Clicked` + `TransScr_AITransModel_Clicked` + `AI_ChatbotScr_Show`. CR FO 2–4.5% — gấp 5–20× CR trung bình tổng. Đây là các **value-discovery gate**: user click vào → thấy locked → mua nhanh.
3. **Revenue volume contribution:** `CameraTransScr_Show`, `ListTestScr_Show`, `Home/Dict/TransScr_WriteTrans_Clicked` mang volume Purchase lớn nhất sau tra cứu — feature locked với daily cap chính là đường dẫn doanh thu.
4. **Khác biệt FO vs RU:** FO mua từ "thử-và-thấy-locked" (CR-driven), RU mua từ "dùng-mãi-thành-thói-quen" rồi cần unlimit (frequency-driven). Aha framework phải khác cho 2 segment.
5. **Phân hoá market:** Taiwan = high-CR low-volume (paywall FO Adr 3.4%, iOS 2.4%), Japan = volume engine (49.8k FO iOS, 387k RU iOS), Indo = top-funnel bự nhưng paywall CR FO Adr chỉ 0.74% → leakage activation. Vietnam = CR thấp (0.37–0.50% FO) nhưng community-driven. US = quá nhỏ để kết luận.

---

## 1. Phương pháp luận

### Định nghĩa user dùng
- **Aha moment** (theo định nghĩa anh chốt): event có **Avg Event/FO cao** trước khi user mua. Lý thuyết: user mua thường đã dùng event X nhiều lần → event X là "khoảnh khắc giá trị" thuyết phục họ.
- **Revenue feature** (suy ra từ data): event có **%CR cao** (tỷ lệ user dùng → mua) **và/hoặc** **Time to Purchase ngắn** (event xảy ra gần thời điểm mua).
- Cả 2 metric đều cần xem cùng với **Purchase volume** để loại trừ noise (event hiếm dùng nhưng CR cao = sample size nhỏ).

### Composite Aha Score
```
aha_score = 0.5 × z(Avg_Event) + 0.3 × z(CR) + 0.2 × z(-Time_to_Purchase)
```
Áp dụng per (country × OS × segment FO/RU), filter `Purchase ≥ 5` để đảm bảo statistical relevance, loại trừ system events (`Upg_Scr_Show`, `PaywallScr_Show`, `notification_receive`, `SignInScr_Show`, `ad_impression`).

### Caveats
- US iOS dữ liệu mỏng (450 FO, 24 purchase tổng) — kết luận US chỉ tham khảo.
- Tracking gaps: `DictScr_AIMode_Show` thiếu Android, `DictScr_Word_AI_Clicked` thiếu iOS, `StudyScr_ItemDiscovery_Clicked` thiếu Android (xem [feature-gating.md](../../knowledge-base/product/feature-gating.md)).
- Time to Purchase = thời gian từ event đến purchase. Không phân biệt "event là cause" hay "event chỉ là chạy song song với journey mua". Correlation, không phải causation.
- `Avg Event/FO` được tính trên TẤT CẢ FO (không chỉ purchasing FO). Nên đây là proxy "engagement intensity của cohort có purchase", không phải "trung bình lần dùng trước khi mua của riêng người mua".

---

## 2. Paywall Baseline (single source of truth cho CR conversion)

> ⚠️ **Đính chính (11/05/2026):** Phiên bản đầu báo cáo dùng `Upg_Scr_Show` làm "paywall baseline". **Sai semantic.** Theo product logic Mazii (Performance DucND xác nhận):
> - `Upg_Scr_Show` **auto-fire mỗi session entry** (ngày thường — bypass intent). Ngày sale → popup riêng.
> - `PaywallScr_Show` **trigger-fire khi hit locked feature** (cap OCR, JLPT đề 16, AI cap, locked click) — đây mới là paywall design metric.
>
> Bảng dưới đây trình **CẢ HAI** event để rõ semantic. Xem [`knowledge-base/data-notes/metric-definitions.md §5`](../../knowledge-base/data-notes/metric-definitions.md) để biết chi tiết.

### 2.1. `PaywallScr_Show` — Paywall do feature-gate trigger (metric đúng cho paywall design)

| Country | OS  | Total FO | Purchase FO | %CR FO | Total RU | Purchase RU | %CR RU |
|---------|-----|---------:|------------:|-------:|---------:|------------:|-------:|
| Indo    | Adr | **40,502** | 56        | **0.14%** | 35,792 | 203 | 0.57% |
| Indo    | iOS | 2,646    | 17          | 0.64%  | 4,407   | 42  | 0.95% |
| Japan   | Adr | 6,916    | 44          | 0.64%  | 37,210  | 292 | 0.78% |
| Japan   | iOS | 10,806   | 132         | 1.22%  | 107,032 | 954 | 0.89% |
| Taiwan  | Adr | 2,478    | 27          | **1.09%** | 4,555  | 79  | **1.73%** |
| Taiwan  | iOS | 2,484    | 46          | **1.85%** | 5,218  | 120 | **2.30%** |
| US      | Adr | 671      | 16          | 2.38%* | 1,243   | 18  | 1.45% |
| US      | iOS | 181      | 1           | 0.55%* | 418     | 10  | 2.39% |
| Vietnam | Adr | 7,431    | 32          | 0.43%  | 17,070  | 164 | 0.96% |
| Vietnam | iOS | 6,050    | 37          | 0.61%  | 32,977  | 311 | 0.94% |

*US sample nhỏ — không kết luận tỷ lệ.

**Kết luận đúng từ Paywall metric:**
1. **Taiwan iOS CR Paywall FO 1.85% + RU 2.30% — cao nhất toàn dataset.** Willingness Taiwan confirmed mạnh hơn nữa so với version cũ.
2. **Indo Adr 40,502 FO hit paywall (96% Indo Adr FO active)** → 56 mua → CR **0.14%**. Leakage nặng hơn 5× so với phiên bản cũ (0.74% từ Upg). Đây là số gây sốc nhất dataset.
3. **Japan iOS Paywall CR FO 1.22% + RU 0.89%** — gần đồng nhất với Upg (1.52%/0.72%) → Japan iOS user behavior nhất quán hơn các market khác.

### 2.2. `Upg_Scr_Show` — Màn nâng cấp auto-fire (session-driven, KHÔNG đo paywall)

> Metric này = "% user mua trong kỳ" broad funnel, confounded bởi session frequency. Trình ở đây để so sánh nhưng KHÔNG dùng làm baseline paywall.

| Country | OS  | Total FO | %CR FO | Total RU | Avg Event/RU | Diễn giải Avg |
|---------|-----|---------:|-------:|---------:|-------------:|---------------|
| Indo    | Adr | 13,734 | 0.74% | 47,319 | ~7 | RU mở app ~7 lần/4 tháng |
| Japan   | Adr | 4,755  | 2.10% | 96,729 | 28.23 | RU JP Adr ~7 sessions/tháng |
| Japan   | iOS | 17,596 | 1.52% | 356,127 | — | Volume max — Japan iOS có RU base lớn nhất |
| Taiwan  | iOS | 4,394  | 2.44% | 23,504 | — | |
| Vietnam | iOS | 7,481  | 1.23% | 145,243 | — | |

**Lưu ý semantic:**
- Upg CR FO 0.74% Indo Adr ≠ "0.74% Indo FO mua khi thấy paywall". Đúng là "0.74% Indo FO đã mở app đủ nhiều để gặp Upg screen, có mua trong kỳ".
- Cross-market so sánh Upg CR vi phạm Checklist 2.1 không chỉ vì pricing — còn vì **session frequency khác nhau per market**.

---

## 3. Aha Moment — FO (User mới)

> "Trước khi mua, FO user thường lặp lại event nào nhiều nhất?"

### Top 5 Aha Candidates per Country × OS

#### Indo
| OS  | #1 Event | Avg/FO | %CR | T2P |
|-----|----------|-------:|----:|-----|
| Adr | **CameraTransScr_Show** | 9.36 | 0.25% | 57m |
| Adr | ComScr_Show | 8.01 | 0.30% | 90m |
| iOS | **DictScr_Word_Result_Success** | 5.74 | 0.52% | 40m |
| iOS | DetailSearchScr_Show | 4.27 | 0.63% | 18m |

**Đọc:** Indo Adr aha = OCR (Camera dịch) + Community. iOS = tra cứu sâu + ngữ cảnh detail. Indo Adr có TA dùng OCR rất mạnh → match với behavior "chụp ảnh sách/poster Nhật". Trùng với insight chung Indo: visual-first.

#### Japan
| OS  | #1 Event | Avg/FO | %CR | T2P |
|-----|----------|-------:|----:|-----|
| Adr | **ComScr_Show** | 6.74 | 0.59% | 19m |
| Adr | DictScr_Word_Result_Success | 7.01 | 0.23% | 46m |
| iOS | **DictScr_Word_Result_Success** | 6.15 | 0.34% | 47m |
| iOS | DetailSearchScr_Show | 4.03 | 0.59% | 52m |

**Đọc:** Japan Adr aha = Community (Cộng đồng hỏi-đáp tiếng Nhật). User Nhật-học hỏi nhau trong community → tin app → mua. Community là moat khó copy.

#### Taiwan
| OS  | #1 Event | Avg/FO | %CR | T2P |
|-----|----------|-------:|----:|-----|
| Adr | **ComScr_Show** | 7.16 | 0.75% | 45m |
| Adr | DictScr_Word_Result_Success | 6.46 | 0.50% | 50m |
| iOS | **DictScr_Word_Result_Success** | 5.77 | 0.86% | 74m |
| iOS | CameraTransScr_Show | 2.07 | **4.55%** | 48m |

**Đọc:** Taiwan iOS có **CameraTransScr CR 4.55% FO** — cao nhất toàn bộ dataset. User Taiwan iOS thử Camera dịch → thấy 3 lần/ngày → mua ngay. Đây là feature-gate hoạt động tốt nhất.

#### US
| OS  | #1 Event | Avg/FO | %CR | T2P |
|-----|----------|-------:|----:|-----|
| Adr | DictScr_Word_Result_Success | 6.25 | 0.88% | 24m |
| Adr | StudyScr_Show | 4.58 | 0.51% | 4m  |
| Adr | DictScr_Gram_Result | 2.68 | **1.80%** | 10m |
| iOS | *(insufficient data)* | — | — | — |

**Đọc:** US Adr aha = **ngữ pháp** (DictScr_Gram_Result CR 1.80%). Khác hẳn các market khác — user Mỹ có nhu cầu hiểu cấu trúc câu, không chỉ từ vựng. Insight đáng đầu tư nếu mở rộng US.

#### Vietnam
| OS  | #1 Event | Avg/FO | %CR | T2P |
|-----|----------|-------:|----:|-----|
| Adr | **ComScr_Show** | 7.67 | 0.62% | 85m |
| Adr | DictScr_Word_Result_Success | 6.93 | 0.20% | 73m |
| iOS | **DictScr_Word_Result_Success** | 6.08 | 0.16% | 86m |
| iOS | Home/Dict/TransScr_WriteTrans_Clicked | 5.53 | 0.20% | 144m |

**Đọc:** Vietnam aha = Community + tra từ + viết tay. CR FO Vietnam thấp nhất trong nhóm Tier-1 → free-rider behavior cao. Community gắn bó nhưng không trả tiền.

### Pattern xuyên markets (FO Aha)
| Pattern | Markets/OS có | Ý nghĩa |
|---------|---------------|---------|
| **DictScr_Word_Result_Success top-3** | 9/10 (trừ Indo Adr) | Activation anchor toàn cầu |
| **ComScr_Show top-3** | JP-Adr, TW-Adr, VN-Adr (4/5 Android) | Community = aha mạnh ở Android — khác biệt vs iOS |
| **CameraTransScr top-3** | Indo-Adr, TW-iOS, US-Adr | OCR aha cho user dùng visual context |
| **SettingScr_Voice_Clicked** | JP, VN, TW iOS | Niche aha — đổi giọng đọc nhỏ nhưng CR cao |

---

## 4. Aha Moment — RU (Returning User)

> "User quay lại nhiều lần, dùng event nào với tần suất cao trước khi mua?"

### Pattern thấy rõ
RU aha **gần như đồng nhất across markets**: `DictScr_Word_Result_Success` thống trị tuyệt đối với Avg Event/RU từ 34 đến 115. Đây là **daily-use anchor** — user quay lại để tra từ, lặp lại 50-100+ lần/người trong 4 tháng.

| Country × OS | Top RU Aha | Avg Event/RU | %CR RU |
|--------------|------------|-------------:|-------:|
| Indo Adr     | DictScr_Word_Result_Success | 43.9 | 0.49% |
| Indo iOS     | DictScr_Word_Result_Success | 51.8 | 0.74% |
| Japan Adr    | DictScr_Word_Result_Success | **85.4** | 0.31% |
| Japan iOS    | DictScr_Word_Result_Success | **114.9** | 0.51% |
| Taiwan Adr   | DictScr_Word_Result_Success | 66.6 | 0.59% |
| Taiwan iOS   | DictScr_Word_Result_Success | 57.0 | 0.79% |
| Vietnam Adr  | DictScr_Word_Result_Success | 79.4 | 0.41% |
| Vietnam iOS  | DictScr_Word_Result_Success | 64.3 | 0.32% |

**Reframe insight:**
RU không có "aha moment" giống FO. RU đã pass aha. RU rơi vào **habit zone** — dùng app gần như daily, và mua xảy ra khi:
1. **Friction-based trigger** (RU): hit usage limit (OCR 3 lần/ngày, JLPT 15 đề, AI 3 lần/ngày) → frustration → mua.
2. **Discovery-based trigger** (RU): `SettingScr_Voice_Clicked` CR 1.7–3.2% — RU vào Settings tình cờ thấy "đổi giọng nhỏ", thấy locked, mua.

**→ Implication cho Performance team:**
- FO funnel cần optimize aha hit time (đưa user đến `DictScr_Word_Result_Success` thành công trong session 1).
- RU funnel cần optimize **frustration → paywall** flow: tăng visibility của locked feature trong khi user đang dùng (in-context paywall thay vì paywall riêng).

---

## 5. Revenue Drivers — Feature nào sinh doanh thu

Phân loại theo 2 chiều:

### 5.1. Revenue Volume Drivers (Tổng Purchase lớn)
Feature có nhiều purchase nhất sau paywall — quan trọng vì đại diện doanh thu thực:

| Feature | Markets có Purchase FO ≥ 20 | Loại gate |
|---------|------------------------------|-----------|
| `DictScr_Word_Result_Success` | All markets/OS (JP iOS = 144) | Free — anchor |
| `StudyScr_Show` | JP iOS (155), TW iOS (53), JP Adr (30) | Free |
| `ListTestScr_Show` (JLPT đề) | JP iOS, TW iOS, Indo iOS (28), TW Adr | **Locked sau 15 đề** |
| `CameraTransScr_Show` (OCR) | Indo Adr (9), TW Adr | **Locked sau 3 lần/ngày** |
| `Home/Dict/TransScr_WriteTrans_Clicked` | JP iOS (28), VN iOS (11) | Free |
| `ComScr_Show` (Community) | JP Adr (25), TW iOS (49), VN Adr (26) | Free |

**Hai feature lock có volume thực sự lớn:** ListTestScr (JLPT) + CameraTransScr (OCR). Đây là 2 revenue engine cần monitor closest. Hai feature free đem volume nhờ traffic lớn: tra từ + study.

### 5.2. Revenue CR Champions (Tỷ lệ chuyển đổi cao)
Feature CR FO cao nhất per market (xếp theo %CR FO, filter Purchase ≥ 5):

| Country × OS | Top-1 CR | %CR FO | Đặc tính |
|--------------|----------|-------:|----------|
| Indo Adr     | SettingScr_Widget_Clicked | 1.28% | Niche feature, locked |
| Indo iOS     | **AI_ChatbotScr_Show** | 2.55% | AI gate, locked |
| Japan Adr    | **SettingScr_Voice_Clicked** | 1.85% | Đổi giọng locked |
| Japan iOS    | **SettingScr_Voice_Clicked** | 3.64% | Idem — cao nhất JP iOS |
| Taiwan Adr   | AI_ChatbotScr_Show | 1.75% | AI gate |
| Taiwan iOS   | **CameraTransScr_Show** | 4.55% | OCR cap-hit |
| US Adr       | CameraTransScr_Show | 2.59% | OCR cap-hit |
| Vietnam Adr  | StudyScr_ItemSpecialized | 0.72% | Chuyên ngành |
| Vietnam iOS  | SettingScr_Widget_Clicked | 3.29% | Widget locked |

**Pattern rõ ràng:** Locked feature có CR cao **gấp 3–10×** paywall trung bình. Đặc biệt:
- **Settings (Voice / Widget):** user click vào → thấy locked → mua. Đây là **"low-volume, high-CR" gate** — đáng tăng visibility (banner "Đổi giọng AI" trong onboarding cho user iOS).
- **AI features (Chatbot, TransModel):** đường ngắn nhất đến gói AI. CR FO 1.7–3.6% iOS, Indo iOS 2.55%.
- **CameraTrans (OCR):** Taiwan iOS CR 4.55% là số ấn tượng nhất dataset — user TW iOS chụp ảnh dịch là mua.

### 5.3. Time-to-Purchase Triggers (Event gần với purchase nhất)
Event với T2P ngắn nhất + Purchase ≥ 5 (proxy "event ngay trước khi mua"):

| Country × OS | Top Trigger | T2P | Ý nghĩa |
|--------------|-------------|----:|---------|
| Indo Adr     | CameraTransScr_Show | 57m | OCR cap → mua trong 1 giờ |
| Indo iOS     | DetailSearchScr_Show | 18m | Detail page = decision moment |
| Japan Adr    | StudyScr_Show | **11m** | Study page → mua nhanh nhất |
| Japan iOS    | PracticeDia_Quiz_Clicked | 26m | Practice locked → mua nhanh |
| Taiwan Adr   | NotebookDetailScr_Show | **13m** | Sổ tay đầy → mua |
| Taiwan iOS   | TransScr_AITransModel | 47m | AI model gate |
| US Adr       | StudyScr_Show | **4m** | Study CTA → mua ngay |
| Vietnam Adr  | DetailSearchScr_Show | **6m** | Detail page → mua |
| Vietnam iOS  | SettingScr_Widget_Clicked | **9m** | Widget locked → mua nhanh nhất VN iOS |

**Observation:** Các trigger có T2P < 15 phút (Japan Adr Study, Taiwan Adr Notebook, US Adr Study, VN Adr DetailSearch, VN iOS Widget) là **"hot moment"** — paywall xuất hiện ngay sau action này có conversion cao. Đây là vị trí lý tưởng để A/B test paywall mới (timing + offer phù hợp).

---

## 6. So sánh FO vs RU — Aha Framework khác nhau

| Chiều | FO (New User) | RU (Returning User) |
|-------|--------------|---------------------|
| **Aha definition** | "Khoảnh khắc thấy giá trị lần đầu" | "Cảm thấy mất gì khi không có Premium" |
| **Top event** | Dict_Word + Community + Detail (đa dạng) | Dict_Word **một mình thống trị** (Avg 34-115) |
| **Mua từ đâu?** | CR-driven: click vào locked feature → mua (Settings, AI, Camera) | Frequency-driven: dùng nhiều ngày → hit cap → mua |
| **T2P trung bình** | 15-90 phút | 40-200 phút (chậm hơn) |
| **Top CR champion** | AI_Chatbot, Settings_Voice/Widget, Camera | Settings_Voice (3.2% RU iOS JP), AI_TransModel (3.6% RU iOS TW) |
| **Optimization lever** | **Aha-hit speed**: đưa user đến Dict success trong session 1; visible AI/Settings sớm | **Friction visibility**: in-context paywall khi hit cap, không paywall riêng |

**Đề xuất 2 flow phân biệt:**
1. **FO Activation Flow** — onboarding tour qua: Tra từ (Dict) → Camera trial → Glimpse AI/Voice (locked badge). Mục tiêu: aha trong 5 phút đầu.
2. **RU Retention-to-Revenue Flow** — không reset paywall. Khi user RU hit cap (OCR/JLPT/AI cap), show **in-line upgrade banner trong context** thay vì full-screen paywall. T2P < 15 phút markets cho thấy in-context conversion cao.

---

## 7. Insight cấp market

### Japan
- **Quy mô:** lớn nhất (49.8k FO iOS, 387k RU iOS — gấp 8-16× các market khác về RU iOS).
- **Aha mạnh nhất:** Dict + Community (Adr). Community Adr là moat — không reproduce ở iOS.
- **Revenue lever:** Settings_Voice iOS CR 3.64% là cú đánh chuẩn nhất. AI_TransModel iOS CR 2.53% với volume 35 purchase = scalable.
- **Action:** Tối ưu Settings_Voice CTA cho FO iOS (banner trong Settings hint "Có 9 giọng AI"). Tăng Community visibility cho FO Adr.

### Taiwan
- **Paywall CR cao nhất dataset** (FO iOS 1.85%, RU iOS 2.30%) — validated qua data + 5 interview TW (Bao, Yến, Nicole, Liu, Weber, 08-12/05/2026).
- **Mental model (post-interview):** TW user = **"Utility toolkit users"** — mỗi người pick 1-2 features từ menu Mazii theo use case cá nhân, không follow learning journey app design. **5 hooks khác nhau** xuất hiện trong 5 interview:
  - Bao: Notebook sync cross-platform
  - Yến: community comments dưới từ vựng (mẹo ghi nhớ)
  - Nicole: Quiz w/ progress save
  - Liu: community wordlists có cấu trúc N4
  - Weber: daily vocab drill cho mục tiêu N1
- **Data signature (xác nhận):**
  - Sổ tay heavy: AddToNotebook Avg/FO **3.63** (top), Penetration FO **30.48%** (top), Avg/RU 34.46 (top tied JP)
  - Study + News browse: StudyScr pen 127%, JLPT item pen 47.63% (top), News RU Avg 4.49 (top)
  - **PracticeDia LOW**: Flashcard FREE Avg/RU **3.52 — thấp nhất** dataset → TW lưu nhưng không drill active
- **Aha framework recalibrated:** F0 north star "3 từ session 1" vẫn áp dụng, **NHƯNG** interview F1 finding: 5/5 TW user có aha YẾU hoặc trễ trong first session. Hook feature không được present đúng — Bao thử News rồi đóng, Nicole làm Quiz rồi đóng. Onboarding cần dẫn user đến hook theo segment.
- **Revenue lever (refined):**
  - **Trad Chinese localization fix** (Weber switched to EN interface vì lỗi dịch; Yến gặp "blur → 注音") — market-specific blocker
  - **AI feature discoverability** (3/5 không hiểu AI làm gì) — AI là differentiator nhưng ẩn
  - **Audio quality fix** (3/5 gặp friction: TTS chậm/im, voice recognition sai, mobile vs desktop parity)
- **Competitive risk:** 4/5 JTBD đang lấp bằng external apps (Yến → ChatGPT cho ngữ pháp; Bao → Google Sheets cho organize ngữ pháp; Liu → Readle cho reading; Nicole gap → Speaking; Weber gap → AI ngữ cảnh). **Mazii không là primary learning platform của bất kỳ TW user nào trong sample.**
- **Action:** F11 (TW market-specific bundle — Trad localization + AI discoverability + Audio quality). Original "TW high-tier offer test" hoãn — không phải lever ưu tiên theo interview.

### Indo
- **Top funnel lớn nhất Adr** (42.3k FO Adr — gấp 2.5× Japan Adr) nhưng **CR FO Adr chỉ 0.74%** = gấp 3× thấp hơn Japan Adr (2.10%).
- **Leakage cực mạnh:** funnel rộng nhưng monetization yếu. Lý do nghi: pricing không khớp WTP Indo (cần check `pricing-elasticity` report đã có cho VN/JP).
- **Aha:** Camera_Adr 9.36 avg events — engagement OCR rất cao nhưng CR chỉ 0.25%. → Indo user OCR vì free 3 lần/ngày là đủ, không có driver lên Premium.
- **Action:** **Test pricing point thấp hơn cho Indo** (gói lite ~30-50% giá hiện tại). Trùng với khuyến nghị Strategic.
- **AI_Chatbot iOS CR 2.55%** = signal AI gate vẫn convert mạnh nếu reach đúng user iOS.

### Vietnam
- **CR FO thấp:** Adr 0.50%, iOS 0.37% (xếp gần cuối).
- **Aha:** Community + viết tay (WriteTrans). VN user-base có habit Community mạnh nhất Avg 7.67.
- **Issue:** ComScr_Adr CR FO 0.62% — community engagement cao mà conversion thấp = "free community user trap".
- **Action:** Re-evaluate Community như channel monetization. Possible: gated community feature cho Premium (post nhiều, AI hỗ trợ giải đáp) thay vì Community hoàn toàn free.
- **VN iOS SettingScr_Widget CR 3.29%** = niche nhưng cao — đẩy widget visibility iOS.

### US
- **Volume quá nhỏ** (450 FO iOS, 1.159 Adr) — không kết luận tỷ lệ.
- Tín hiệu duy nhất đáng note: **Ngữ pháp (DictScr_Gram_Result CR 1.80% Adr)** — khác biệt vs Asian markets (chỉ từ vựng).
- **Action:** Nếu mở rộng US, content/copy focus "grammar explanation" thay vì "vocabulary lookup".

---

## 8. Action Items đề xuất (cho Performance team)

### Priority 1 — Test ngay (impact cao, effort thấp)
1. **In-context paywall cho RU hit cap** — không full-screen. Áp dụng cho 3 locked: OCR cap, JLPT đề thứ 16, AI cap. Hypothesis: RU T2P > 40 phút cho thấy full-screen paywall không trigger ngay.
2. **Settings_Voice CTA visibility (Japan iOS)** — CR 3.64% nhưng Avg Event chỉ 1.08 (user vào 1 lần). Tăng surface area (banner Home, badge sample voice trong Settings preview).
3. **Indo pricing test** — gói lite 30-50% giá, test trên cohort FO Indo Adr. Hypothesis: Indo CR thấp do pricing > WTP, không do feature mismatch.

### Priority 2 — Aha optimization
4. **Onboarding flow rebuild** dựa trên FO aha: Dict_Word_Success → Camera trial → AI/Voice glimpse. Target: aha trong 5 phút đầu. Owner: Growth Strategist (per-funnel-specialist).
5. **Community gating cho Vietnam** — A/B test: community read miễn phí, post/comment yêu cầu Premium. Hypothesis: VN community user đang free-ride.

### Priority 3 — Tracking gaps
6. **Bổ sung tracking** cho 3 gap đã biết: `DictScr_AIMode_Show` Android, `DictScr_Word_AI_Clicked` iOS, `StudyScr_ItemDiscovery_Clicked` Android. Số liệu AI hiện thiếu = không thấy được full revenue picture AI tier.

---

## 9. Câu hỏi mở để hỏi ngược team

1. **Cohort definition FO:** "User mới" trong dữ liệu này = first_open trong period 01/01–30/04, hay = active first time trong period (đã install trước đó)? Ảnh hưởng đến cách đọc CR FO.
2. **Purchase event:** Có phân biệt purchase Premium vs AI tier không? Hiện CR FO tính tổng — không tách được revenue per tier.
3. **Time to Purchase semantics:** Là time TỪ event tới purchase, hay time TỪ first_open tới purchase rồi gắn với event gần nhất? Hai cách đọc khác nhau.
4. **Returning User churn:** RU paywall view nhưng chưa mua — họ đã mua từ trước rồi quay lại (đã Premium) hay free user quay lại? Cần segment thêm.

---

## 10. Caveats & Limitations

- **Sample period 4 tháng** — đủ pattern nhưng không thấy seasonality (JLPT mùa thi 7/12). Q3-Q4 chắc chắn pattern khác.
- **Avg Event/FO** là average toàn FO cohort, không chỉ purchasing FO. Không thay thế được số liệu "trung bình lần dùng trước khi mua của riêng người mua".
- **T2P measurement** chưa rõ semantic chính xác (xem Q3 mục 9).
- **Correlation ≠ causation.** Settings_Voice CR cao có thể vì user đã có ý định mua nên explore Settings, không phải Settings_Voice trigger mua.
- **US data mỏng** — không kết luận tỷ lệ. Mọi tỷ lệ US chỉ là directional.
- **Cross-market comparison cần normalize** theo lifecycle stage. Japan có RU pool to vì app launch sớm hơn — RU CR thấp không hẳn = monetization yếu.

---

## 11. Avg Event/User — Core Retention & Aha-Engagement Index

> **Định nghĩa user yêu cầu:** `Avg Event/User` đọc theo 2 chiều:
> - **Tính năng core (retention cao)** = Avg Event/RU lớn → user quay lại dùng nhiều lần.
> - **Tính năng dễ sử dụng / engage cao (aha moment)** = Avg Event/FO lớn → user mới hấp thụ ngay từ session 1-2.
>
> Tính: weighted average `sum(Total_Event) / sum(Total_User)` qua tất cả 10 (country × OS). Loại system events (paywall, notification, ads, signin).

### 11.1. ALL MARKETS — Top 10 Avg Event/FO (aha-engagement)
| Rank | Event | Avg/FO | Total FO | Ghi chú |
|-----:|-------|-------:|---------:|---------|
| 1 | `HomeScr_TodayQuiz_Clicked` | **7.77** | 1,041 | Niche (1k users) — engagement vô địch nhưng reach quá nhỏ |
| 2 | `DictScr_Word_Result_Success` | **6.06** | 134,050 | **Core aha** — reach lớn nhất + engagement cao |
| 3 | `ComScr_Show` | **5.36** | 53,180 | Community — aha social-driven |
| 4 | `CameraTransScr_Show` | 4.73 | 14,275 | OCR — engaged users |
| 5 | `Home/Dict/TransScr_WriteTrans_Clicked` | 4.44 | 40,810 | Viết tay tra cứu |
| 6 | `StudyScr_Show` | 4.07 | 101,904 | Study hub — broad reach |
| 7 | `TransScr_Show` | 3.82 | 74,301 | Dịch văn bản |
| 8 | `DictScr_Word_Trans_Result` | 3.73 | 69,328 | Tra dịch (sentence) |
| 9 | `ListTestScr_Show` | 3.69 | 78,220 | JLPT — locked feature, vẫn engage trước cap |
| 10 | `DetailSearchScr_Show` | 3.63 | 52,877 | Tra chi tiết |

**Đọc:** Top-3 thật sự có cả reach + engagement là **DictScr_Word_Result_Success** + **ComScr** + **CameraTransScr**. Đây là 3 entry-point cần Performance/Funnel team priority cho onboarding — user FO chạm 3 event này nhiều = đã activated.

### 11.2. ALL MARKETS — Top 10 Avg Event/RU (core retention)
| Rank | Event | Avg/RU | Total RU | Ghi chú |
|-----:|-------|-------:|---------:|---------|
| 1 | `DictScr_Word_Result_Success` | **91.00** | 762,432 | **Core retention #1** — RU dùng ~91 lần/người/4 tháng (≈22 lần/tháng) |
| 2 | `DictScr_Word_Trans_Result` | 39.47 | 652,272 | Tra dịch câu |
| 3 | `DictScr_Show` | 38.75 | 798,822 | Vào màn tra (≈9 lần/tháng) |
| 4 | `QuickSearchScr_Show` | 37.11 | 35,491 | Bubble Search (Android only) — niche power-feature |
| 5 | `Home/Dict/TransScr_WriteTrans_Clicked` | 34.59 | 396,593 | Viết tay tra cứu |
| 6 | `AddToNotebook` (sổ tay add) | 30.26 | 61,630 | RU thêm từ vào sổ tay rất tích cực |
| 7 | `HomeScr_TodayQuiz_Clicked` | 23.15 | 11,658 | Thử thách mỗi ngày — RU dùng 23 lần/4 tháng |
| 8 | `DetailSearchScr_Show` | 21.68 | 426,259 | Tra chi tiết |
| 9 | `DictScr_Gram_Result` | 21.38 | 209,801 | Tra ngữ pháp |
| 10 | `NotebookDetailScr_Show` | 19.99 | 62,396 | Xem chi tiết sổ tay |

**Đọc:** Mazii là **dictionary-first product**. 5/10 top events là Dict family. Core retention chính = tra cứu (từ + câu + chi tiết + viết tay + sổ tay add). Đây là moat đã có. Mọi nỗ lực growth không được làm vỡ flow này.

### 11.3. FO→RU Engagement Multiplier (Habit Formation Index)
Feature có Avg/RU / Avg/FO cao = user dùng càng quay lại càng dùng nhiều → đây là **habit-forming feature**.

| Event | Avg/FO | Avg/RU | Multiplier | Loại signal |
|-------|-------:|-------:|----------:|-------------|
| `DictScr_Show` | 2.53 | 38.75 | **×15.3** | Vào màn tra → habit |
| `DictScr_Word_Result_Success` | 6.06 | 91.00 | **×15.0** | Aha + habit (combo hoàn hảo) |
| `AddToNotebook` | 2.30 | 30.26 | **×13.2** | **Sổ tay habit-form mạnh nhất** — FO chỉ thử, RU dùng rất nhiều |
| `QuickSearchScr_Show` | 2.89 | 37.11 | ×12.8 | Bubble Search Android — power user feature |
| `DictScr_Word_Trans_Result` | 3.73 | 39.47 | ×10.6 | Tra dịch câu |
| `NotebookDetailScr_Show` | 2.49 | 19.99 | ×8.0 | Xem sổ tay habit |
| `Home/Dict/TransScr_WriteTrans_Clicked` | 4.44 | 34.59 | ×7.8 | Viết tay |
| `DictScr_Gram_Result` | 2.92 | 21.38 | ×7.3 | Ngữ pháp |
| `DetailSearchScr_Show` | 3.63 | 21.68 | ×6.0 | Tra chi tiết |
| `PracticeDia_Flashcard_Clicked` | 1.51 | 6.81 | ×4.5 | Luyện flashcard — habit-form vừa |

**Insight quan trọng:** **`AddToNotebook` có multiplier ×13.2 nhưng Avg/FO chỉ 2.30** = FO ít người thử thêm vào sổ tay, nhưng ai đã thử thì RU dùng rất nhiều. → **Lever lớn**: nếu Onboarding bắt FO add vào sổ tay sớm (CTA "Lưu từ vừa tra vào sổ tay"), tỷ lệ RU+habit có thể tăng. Đây là feature đang dưới-thử nghiệm ở giai đoạn FO.

### 11.4. Per Market — Avg Event/FO top 5 (sum 2 OS)

| Country | #1 Event | Avg/FO | #2 | Avg/FO |
|---------|----------|-------:|-----|-------:|
| **Indo** | `CameraTransScr_Show` | **8.75** | `ComScr_Show` | 7.35 |
| **Japan** | `HomeScr_TodayQuiz_Clicked` | 11.54* | `DictScr_Word_Result_Success` | 6.39 |
| **Taiwan** | `DictScr_Word_Result_Success` | 6.07 | `AddToNotebook` | 3.63 |
| **US** | `ComScr_Show` | 5.91 | `DictScr_Word_Result_Success` | 5.73 |
| **Vietnam** | `DictScr_Word_Result_Success` | 6.37 | `WriteTrans_Clicked` | 5.10 |

*Japan TodayQuiz: 214 users (sample nhỏ — directional only).

**Đọc per market:**
- **Indo:** OCR + Community = 2 entry point cao nhất FO. Khác biệt vs Japan-centric markets. → Onboarding Indo nên dẫn user qua OCR + Community trong session 1.
- **Japan:** Tra từ + viết tay (FO Avg/FO Japan WriteTrans = 5.12 cao nhất trong nhóm). Habit kanji-writing là moat Japan.
- **Taiwan:** Dict + AddToNotebook = học thuật + có hệ thống. TW user có mindset "build vocab list".
- **US:** Community + Dict — small sample nhưng Community xếp trên dictionary.
- **Vietnam:** Dict + WriteTrans — same pattern Japan (cùng học tiếng Nhật).

### 11.5. Per Market — Avg Event/RU top 3 (sum 2 OS)

| Country | #1 Event | Avg/RU | #2 | #3 |
|---------|----------|-------:|-----|-----|
| **Japan** | `DictScr_Word_Result_Success` | **108.08** | DictScr_Show 48.46 | Word_Trans 47.08 |
| **Vietnam** | `DictScr_Word_Result_Success` | 67.98 | QuickSearch 40.82 | AddToNotebook 31.40 |
| **Taiwan** | `DictScr_Word_Result_Success` | 60.91 | AddToNotebook 34.46 | WriteTrans 24.19 |
| **Indo** | `DictScr_Word_Result_Success` | 45.29 | QuickSearch 26.16 | Word_Trans 24.38 |
| **US** | `DictScr_Word_Result_Success` | 40.66 | AddToNotebook 31.71 | QuickSearch 28.13 |

**Đọc cross-market:**
- **Japan RU tra từ 108 lần/4 tháng = 27 lần/tháng = ~1 lần/ngày**. Daily-use habit thực sự. → Japan có chỉ số retention cao nhất qua proxy này.
- **Indo RU chỉ 45 lần** = ~11 lần/tháng = ~3 lần/tuần. **Indo retention thua Japan 2.4×** ở chính core feature. Khớp với insight CR FO Adr Indo thấp (mục 2) → vấn đề Indo là **retention + monetization đồng thời**, không chỉ pricing.
- **AddToNotebook RU đứng top-3 ở Taiwan/US/Vietnam** — sổ tay là core feature ngoài tra từ. Japan/Indo không thấy top-3 vì Avg/RU thấp hơn → 2 market này under-leverage feature sổ tay.

### 11.6. Reframe khuyến nghị từ Avg Event/User lens

| Insight | Action gắn với owner |
|---------|----------------------|
| `DictScr_Word_Result_Success` Avg/FO 6.06 + Avg/RU 91 → **core anchor toàn product**. | Funnel Specialist: đảm bảo FO đến event này trong 60s đầu. Mọi onboarding screen phải shortcut về tra từ. |
| `AddToNotebook` multiplier ×13.2 nhưng FO chưa biết feature. | Funnel + IAM: thêm CTA "Lưu vào sổ tay" trong card kết quả tra từ; push noti D2 "Bạn đã có N từ trong sổ tay" cho user đã add ≥1. |
| `ComScr` Avg/FO 5.36 (rank 3) + Vietnam/Indo/JP Adr top — chưa monetize. | Monet: thử gated Community Premium (post nhiều, AI giải đáp) — nhất là VN nơi Community engagement cao nhưng CR thấp. |
| `CameraTransScr` Avg/FO Indo 8.75 (rank 1 Indo) — chính là aha Indo. | Funnel Indo: onboarding screen đầu "Chụp 1 chữ để dịch ngay". |
| `QuickSearchScr` (Bubble Android) Avg/RU 37 nhưng Avg/FO chỉ 2.89 — chưa setup. | Funnel Android: prompt setup bubble trong session 2-3 (sau khi FO đã tra ≥3 lần). |
| Japan RU Dict 108 vs Indo RU Dict 45 — gap 2.4×. | Performance Leader: đào sâu vì sao Indo retention core thấp (UX onboarding? language barrier? offline cache?). |

---

## 12. Mở rộng — Tier 2 & Tier 3 Features (ranks 4–15)

> Section §11 chỉ điểm Top 3. Tier 2 (ranks 4–8) là feature đang chạy tốt nhưng có dư địa scale. Tier 3 (ranks 9–15) là niche / under-promoted — có lever đặc thù. Mỗi feature dưới đây gắn 1 action cụ thể.

### 12.1. Aha-Engagement Tier (Avg Event/FO ranks 4–15, all markets)

| Rank | Event | Avg/FO | FO users | CR_FO | Tier | Proposal |
|-----:|-------|-------:|---------:|------:|------|----------|
| 4 | `CameraTransScr_Show` | 4.73 | 14,275 | 0.41% | **T2** | **Onboarding Indo:** đưa Camera vào step 2 onboarding (đã thấy Indo Avg/FO = 8.75). Test screen "Chụp 1 chữ để dịch ngay" trước khi vào Home. |
| 5 | `WriteTrans_Clicked` | 4.44 | 40,810 | 0.17% | **T2** | **CR_FO thấp (0.17%) so với engagement cao** — feature dùng nhiều nhưng không đẩy lên paid. Đề xuất: thêm CTA "AI sửa nét viết tay" (locked) sau khi user write 3 lần liên tiếp → trigger paywall AI. |
| 6 | `StudyScr_Show` | 4.07 | 101,904 | 0.42% | **T2** | Volume bự + CR ổn. Pageview cao = entry hub. Optimize Study card recommendation: surface locked content (JLPT đề > 15) ngay trong feed. |
| 7 | `TransScr_Show` | 3.82 | 74,301 | 0.36% | **T2** | Volume bự thứ 2 sau Dict. Đề xuất: trong TransScr surface CTA `AI_TransModel` (CR FO 1.6–3.3% — xem §5.2). Đường ngắn từ free trans → AI tier. |
| 8 | `DictScr_Word_Trans_Result` | 3.73 | 69,328 | 0.31% | **T2** | Tra dịch câu. Khác `Word_Result_Success` (tra từ). Đề xuất: detect query câu dài ≥ 5 từ → suggest AI translation (locked). |
| 9 | `ListTestScr_Show` (JLPT) | 3.69 | 78,220 | **0.47%** | **T2 — revenue** | **CR cao thứ 2** của Tier 2 + 366 purchases. Locked sau đề 15. Đề xuất: hiển thị progress bar "Đã làm X/15 đề free" trên ListTestScr — tạo cảm giác cạn kit, đẩy purchase trước khi user discover cap đột ngột. |
| 10 | `DetailSearchScr_Show` | 3.63 | 52,877 | 0.41% | **T2** | Detail page = T2P ngắn (xem §5.3 — VN Adr 6m, Indo iOS 18m). Đây là **decision moment** trước purchase. Đề xuất: thử variant paywall ngay sau khi user xem Detail 3-5 lần. |
| 11 | `DictScr_Kanji_Result` | 3.42 | 48,003 | 0.31% | T3 | Tra Kanji. Đề xuất: surface `WriteScr` (locked, luyện viết Kanji) làm CTA dưới mỗi kết quả Kanji. Cross-sell within learning context. |
| 12 | `DictScr_Gram_Result` | 2.92 | 31,301 | 0.32% | T3 | Đặc biệt US (CR FO 1.80% — xem §3). Đề xuất: A/B test surface `DetailGramCheck` (AI sửa ngữ pháp, locked AI) trong gram result. |
| 13 | `QuickSearchScr_Show` (Bubble) | 2.89 | 4,112 | 0.36% | T3 — **under-promoted** | Avg/FO 2.89 nhưng RU multiplier **×12.8** (xem §11.3). Setup tỷ lệ thấp = lever lớn. Đề xuất: in-app prompt "Bật Bubble Search?" cho user Android sau session 2 đã tra ≥ 3 lần. |
| 14 | `DictScr_Show` (vào màn tra) | 2.53 | 149,599 | 0.25% | T3 — pageview | Reach lớn nhất (150k FO) nhưng Avg/FO chỉ 2.53. Đây là entry, không phải engaged action — đánh giá riêng. |
| 15 | `NotebookDetailScr_Show` | 2.49 | 20,255 | 0.41% | T3 | **CR_FO 0.41% + T2P Taiwan Adr = 13m** (xem §5.3). Sổ tay đầy → mua. Đề xuất: notification "Sổ tay sắp đầy (450/500 từ)" cho FO khi đạt 80% cap. |
| 16 | `AddToNotebook` | 2.30 | 18,496 | 0.43% | T3 — **habit lever** | Multiplier **×13.2** (xem §11.3). FO chưa biết feature. Đề xuất: auto-suggest "Lưu từ này?" sau khi user tra cùng 1 từ ≥ 2 lần. |
| 17 | `DictScr_Ex_Result` | 2.18 | 23,523 | 0.38% | T3 | Tra ví dụ. Đề xuất: cross-link sang `NewsScr` ("Đọc câu này trong báo") để tăng touchpoint locked NewsScr. |
| 18 | `DictScr_AIMode_Show` | 2.04 | 8,220 | 0.39% | T3 — **AI gate** | Locked AI cap 3 lần/ngày. ⚠️ Android tracking gap. Đề xuất: fix tracking trước; tăng visibility từ Dict result page. |

### 12.2. Core Retention Tier (Avg Event/RU ranks 4–15, all markets)

| Rank | Event | Avg/RU | RU users | CR_RU | Tier | Proposal |
|-----:|-------|-------:|---------:|------:|------|----------|
| 4 | `QuickSearchScr_Show` (Bubble) | 37.11 | 35,491 | 0.37% | **T2 — power feature** | RU dùng 37 lần/4 tháng nhưng chỉ 35k RU users (5% của Dict). Power user habit cực mạnh, base quá nhỏ. Đề xuất: re-onboard Bubble cho mọi user Android FO trong week 2. |
| 5 | `WriteTrans_Clicked` | 34.59 | 396,593 | 0.21% | **T2** | Reach bự (≈50% Dict reach) + Avg 34.6. Vietnam Avg/RU = 28.98 (top 4 VN). Đề xuất: VN/JP — surface "AI sửa nét viết" (chưa tồn tại?) hoặc bán pack Kanji practice. |
| 6 | `AddToNotebook` | 30.26 | 61,630 | 0.44% | **T2 — habit lever** | Chỉ 8% RU dùng sổ tay nhưng ai dùng thì add 30 lần/4 tháng. **CR cao nhất Tier 2** (0.44%). Đề xuất: lifecycle email D14 "Bạn có 0 từ trong sổ tay — thử lưu để ôn tập?" cho RU chưa add. |
| 7 | `HomeScr_TodayQuiz_Clicked` | 23.15 | 11,658 | 0.26% | **T2 — daily hook** | RU click Today Quiz 23 lần/4 tháng (~5 lần/tháng). Habit-form daily content. Đề xuất: tăng visibility Today Quiz card (hiện có vẻ lép vế trên Home). Đẩy push notification D+1 reminder. |
| 8 | `DetailSearchScr_Show` | 21.68 | 426,259 | 0.38% | **T2** | Reach lớn thứ 4. T2P Vietnam Adr 6m + Indo iOS 18m. Decision moment + retention strong. Đề xuất: A/B test in-context paywall trên DetailSearch (không full-screen). |
| 9 | `DictScr_Gram_Result` | 21.38 | 209,801 | 0.16% | **T2** | Reach 200k+ + Avg 21. **CR_RU 0.16% — thấp nhất Tier 2** = under-monetized despite high retention. Đề xuất: gate "Chi tiết ngữ pháp + ví dụ AI" cho Premium — paywall trong gram result. |
| 10 | `NotebookDetailScr_Show` | 19.99 | 62,396 | **0.64%** | T3 — **highest CR** | **CR_RU 0.64% — cao nhất trong top 15.** Sổ tay đầy = trigger mua mạnh. Đề xuất: push noti "Sổ tay 480/500 — gần đầy" khi RU đạt 96% cap. |
| 11 | `DictScr_Kanji_Result` | 17.10 | 389,521 | 0.23% | T3 | Reach 390k — top 4 reach overall. Đề xuất Japan/Vietnam: gate "Học Kanji theo cấp + tips phân tích" cho Premium. |
| 12 | `TransScr_Show` | 15.30 | 229,482 | 0.56% | T3 | **CR_RU 0.56% — cao thứ 2 Tier 3.** Đề xuất: paywall AI translation model ngay trong Trans flow (đã đề xuất §12.1 row 7 cho FO, đồng bộ với RU). |
| 13 | `DetailGramCheck_Clicked` (AI sửa ngữ pháp) | 9.36 | 1,571 | 0.13% | T3 — **AI gate** | Reach chỉ 1.5k RU = 0.2% RU base. Đây là AI feature lock. Đề xuất: cross-promote từ `Gram_Result` (rank 9, RU 210k) → `DetailGramCheck`. Funnel size 1000× lớn hơn. |
| 14 | `CameraTransScr_Show` | 8.89 | 155,713 | 0.15% | T3 | OCR — locked cap 3/ngày. CR_RU thấp (0.15%) trong RU = RU đã quen cap, không trigger nữa. Đề xuất: thay cap "3/ngày" bằng "5 free → unlock unlimited" trong week 1 chỉ trial. |
| 15 | `StudyScr_Show` | 7.13 | 240,820 | **0.73%** | T3 — **highest CR overall** | **CR_RU 0.73% — cao nhất trong cả top 15 RU.** Study hub trigger mua mạnh nhất. Đề xuất: Study page hero card → surface "Premium content" (CPP-style cross-sell). |
| 16 | `PracticeDia_Flashcard_Clicked` | 6.81 | 39,306 | **0.75%** | T3 — **highest CR** | **CR_RU 0.75% — cao nhất Tier RU.** Flashcard practice (free) → user nhận thấy giá trị → mua. Đề xuất: thêm CTA "Practice Quiz/Test" (locked Premium) ngay sau khi user hoàn thành 1 Flashcard set. |
| 17 | `DictScr_Ex_Result` | 6.10 | 211,921 | 0.16% | T3 | Tra ví dụ. Reach lớn. Đề xuất: thêm filter "Ví dụ N3-N1" (gated Premium) — phân tầng chất lượng ví dụ. |
| 18 | `VoiceReScr_Show` | 5.56 | 154,372 | 0.11% | T3 | Voice search. CR_RU thấp. Đề xuất Taiwan (Avg/RU 14.06 — cao): surface `SettingScr_Voice_Clicked` (CR 3.6% iOS JP) trong VoiceReScr. |

### 12.3. Đặc thù per market — Features ngay sau Top 3

#### Indo (sau Camera + Community + Dict)
| Rank | FO event | Avg/FO | Notes |
|-----:|----------|-------:|-------|
| 4 | `DictScr_Word_Result_Success` | 5.13 | Vẫn cao nhưng xếp sau Camera/Community |
| 5 | `StudyScr_Show` | 4.95 | Volume bự nhất Indo (46k FO) |
| 6 | `TransScr_Show` | 4.76 | Visual translation behavior |
| 7 | `ListTestScr_Show` | 4.54 | JLPT engagement Indo > average |

**Proposal Indo:** Onboarding flow re-order = Camera → Community → Study → JLPT (giữ Dict luôn available). Indo FO không phải dictionary-first như Japan. Test full-screen banner "Mazii không chỉ là từ điển — chụp ảnh, dịch, học JLPT" cho FO Indo.

#### Japan (sau Dict + Community + Detail)
| Rank | FO event | Avg/FO | Notes |
|-----:|----------|-------:|-------|
| 4 | `QuickSearchScr_Show` | 4.34 | Bubble — chỉ 673 FO! |
| 5 | `DetailSearchScr_Show` | 4.12 | High CR (0.49%) |
| 6 | `Word_Trans_Result` | 3.78 | |
| 7 | `NotebookDetailScr_Show` | 3.69 | **CR_FO 0.65% — cao nhất Japan T2** |

**Proposal Japan:** `NotebookDetailScr` CR FO 0.65% + RU Avg 23.27 → sổ tay là driver thứ 2 sau Dict. **Surface AddToNotebook trong onboarding ngày 1** + push noti D7 "Sổ tay của bạn đang trống — bắt đầu lưu từ ngay". Bubble Search reach quá nhỏ (673 FO/49k) — fix discoverability gấp.

#### Taiwan (sau Dict + AddToNotebook + Community)
| Rank | FO event | Avg/FO | Notes |
|-----:|----------|-------:|-------|
| 4 | `DetailSearchScr_Show` | 3.44 | **CR 0.80% — cao nhất Taiwan T2** |
| 5 | `StudyScr_Show` | 3.31 | CR 0.80% |
| 6 | `Word_Trans_Result` | 3.21 | CR 0.85% |
| 7 | `QuickSearchScr_Show` | 2.86 | Tiny (218 FO) |
| 8 | `ListTestScr_Show` | 2.71 | CR 0.90% |

**Proposal Taiwan:** Mọi T2 event Taiwan đều có CR 0.8-0.9% (cao gấp 4-5× các market khác). **TW là market high-CR phổ cập** — không cần feature cụ thể nào trigger paywall mạnh hơn. Đề xuất: tăng frequency paywall touchpoint (mỗi feature gate kích hoạt paywall 1 lần / 7 ngày thay vì hard limit). Test offer cao-tier (gói AI) cho TW.

#### US (sau Community + Dict + Study)
| Rank | FO event | Avg/FO | Notes |
|-----:|----------|-------:|-------|
| 4 | `DetailSearchScr_Show` | 3.90 | CR 0.71% |
| 5 | `TransScr_Show` | 3.79 | |
| 6 | `WriteTrans_Clicked` | 3.73 | |
| 7 | `Word_Trans_Result` | 3.55 | |
| 8 | `ListTestScr_Show` | 3.54 | **CR 0.81%** |
| 9 | `AddToNotebook` | 3.46 | **CR 1.15% — cao nhất US T2** |

**Proposal US:** Small sample nhưng **AddToNotebook CR 1.15%** là số nổi bật nhất US — gấp 2-3× ngưỡng US khác. US user có học thuật habit (lưu từ + ngữ pháp). Đề xuất: nếu mở rộng US, content priority = Vocab Builder + Grammar Explainer (không phải Camera/Community như Indo).

#### Vietnam (sau Dict + WriteTrans + Community)
| Rank | FO event | Avg/FO | Notes |
|-----:|----------|-------:|-------|
| 4 | `DictScr_Kanji_Result` | 3.91 | |
| 5 | `Word_Trans_Result` | 3.78 | |
| 6 | `StudyScr_Show` | 3.58 | CR 0.39% |
| 7 | `DictScr_Gram_Result` | 3.55 | |
| 8 | `DetailSearchScr_Show` | 3.45 | |
| 9 | `QuickSearchScr_Show` | 3.28 | Tiny (644 FO) |
| 10 | `TransScr_Show` | 3.12 | |

**Proposal Vietnam:** VN FO Tier 2 distribute đều 3.1-3.9 — không có feature nào đột phá ngoài top 3. CR_FO VN T2 toàn ≤ 0.4%. Vấn đề VN là **monetization broad-based weakness**, không phải feature-specific. Đề xuất: bundle approach — "VN trial 14 ngày unlock all Premium" thay vì gate per-feature, để user nhận giá trị tổng thể trước khi quyết định.

### 12.4. Per market — Retention Tier 2 (RU rank 4–10)

| Country | Feature đáng chú ý | Avg/RU | Insight |
|---------|--------------------|-------:|---------|
| **Indo** | `TransScr_Show` | 21.30 | RU dùng nhiều, CR 0.50%. Bundle Trans + AI sang gói Premium Indo. |
| **Indo** | `CameraTransScr_Show` | 13.72 (rank 10) | RU vẫn dùng Camera nhiều — không stop sau cap. → User tự reset bằng cách next day. **Lever:** test gating mạnh hơn (xem ad → unlock 1 lần extra) thay vì hard cap. |
| **Japan** | `QuickSearchScr_Show` | **44.91** | Power feature JP Adr. User Bubble Search là user retention cao nhất. Recruit them as Premium ambassador. |
| **Japan** | `AddToNotebook` | 31.17 | Sổ tay habit JP mạnh — chỉ 7.7% RU dùng. Lever lớn. |
| **Taiwan** | `Word_Trans_Result` | 23.44 (CR 0.57%) | Top CR_RU sau Top 3 TW. Surface AI Translation trong Trans flow. |
| **Taiwan** | `NotebookDetailScr_Show` | 15.61 (**CR 0.99%**) | **CR cao nhất TW RU T2.** Sổ tay TW = revenue trigger. Push noti "Sổ tay đầy". |
| **US** | `Word_Trans_Result` | 21.70 | High retention nhưng CR thấp. Cần product fit study. |
| **Vietnam** | `WriteTrans` | 28.98 | Top 2 retention VN. Lever AI writing assistance (chưa có?). |
| **Vietnam** | `NotebookDetailScr_Show` | 22.33 (**CR 0.81%**) | **CR cao nhất VN RU T2.** Match TW pattern. |

### 12.5. Tổng hợp proposal mở rộng (P2-P3, sau §8)

**P2 — Tier 2 feature optimization (impact trung-bình, effort trung-bình):**
7. **JLPT progress bar visibility** — surface "X/15 đề free" trên ListTestScr (rank 9 FO, CR 0.47%). Tạo cảm giác cạn kit trước khi user discover cap đột ngột.
8. **Trans → AI_TransModel funnel** — trong TransScr (RU 229k, rank 12) surface AI model upgrade CTA. Hiện đường này chưa được khai thác.
9. **Detail page paywall variant** — DetailSearchScr (RU 426k, rank 8) test in-context paywall sau xem detail 3-5 lần. T2P proven < 20 phút.
10. **Today Quiz daily push** — TodayQuiz Avg/RU 23 nhưng reach chỉ 11.6k (1.5% RU). Push notification D+1 daily reminder. Habit-form daily content.

**P3 — Niche/Under-promoted (impact cao per-user, scale nhỏ):**
11. **Bubble Search re-onboarding Android** — Avg/RU 37 nhưng reach 35.5k (4.7% RU). In-app prompt "Bật Bubble" cho user Android sau session 2.
12. **Notebook fill push** — NotebookDetail CR_RU 0.64% (highest top-15). Push noti tại 80%, 96% cap. Trigger ngay khi gần đầy.
13. **Flashcard → Quiz/Test upsell** — Practice_Flashcard CR_RU 0.75% (highest Tier 3). Sau khi finish 1 Flashcard set → CTA "Test bản thân (Premium)".
14. **AddToNotebook auto-suggest** — feature chưa được FO thử (Avg/FO 2.30 + multiplier ×13.2). Auto-suggest "Lưu từ này?" sau khi tra cùng 1 từ ≥ 2 lần.
15. **Gram_Result paywall (AI grammar check)** — Gram RU 210k (rank 9) → DetailGramCheck RU 1.5k. Funnel 134× cần cross-promote. Đây là **structural finding** (discoverability gap trong cùng surface Grammar), không dựa trên claim competitive uniqueness. Claim "AI grammar correction = differentiator" trong KB chưa verify đầy đủ vs Bunpo (có AI Voice Call + Snap) và Todaii (có AI Chat + Pronunciation) — xem [PA-002 trong kill-questions.md](../../knowledge-base/data-notes/kill-questions.md).

**P3 — Market-specific (impact lớn cho 1 market):**
16. **Indo onboarding reorder** — Camera → Community → Study (FO Avg Camera 8.75 > Dict 5.13).
17. **TW high-tier offer test** — TW T2 CR đều 0.8-0.9%. Test gói AI cao-tier cho TW iOS (CR FO Camera 4.55% + AI 3.33%).
18. **VN bundle trial 14 ngày** — VN feature-specific gate weak. Switch sang time-trial unlock-all để user nhận tổng giá trị.
19. **Japan AddToNotebook activation** — JP AddToNotebook RU 31.17 + chỉ 7.7% RU dùng. Onboarding day 1 surface CTA "Lưu từ vào sổ tay".
20. **US Vocab Builder positioning** — US AddToNotebook CR FO 1.15% (cao nhất US T2) + Grammar CR 1.80%. Vocab + Grammar product fit US, không phải Camera/Community.

---

*Báo cáo này cần qua phản biện The Evil trước khi trình leadership theo CLAUDE.md.*

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Sharp** — báo cáo nội bộ Performance team với 20 proposals chuẩn bị handoff, chưa đến leadership nên không cần Brutal nhưng impact đủ lớn để cần sàng lọc nghiêm | Góc phản biện: **Logic & Data + Blind Spots + Pre-mortem** | Bỏ qua: Feasibility (proposals chưa có timeline/resource cụ thể nên feasibility chưa testable), Second-order Effects (gói gọn vào Pre-mortem) | Ngày: 11/05/2026 | Domain checklist: growth-monetization

### Tổng quan
- **Số lỗ hổng:** 3 Critical, 5 Major, 4 Minor
- **Đánh giá tổng thể:** **Reasonable (6/10)** — phân tích có cấu trúc tốt, data scan kỹ, caveat ghi đầy đủ trong §10 — nhưng **caveat lại mâu thuẫn với strength của các kết luận §3-§12.5**. Report tự thừa nhận "correlation ≠ causation" rồi vẫn đi tới 20 proposals dựa trên correlation. Đây là điểm yếu xuyên suốt cần xử lý trước khi handoff.
- **Tóm tắt 1 dòng:** Aha framework đang được drive bởi **selection bias** (user vào Settings/AI = user đã có ý định mua), không phải feature-driven conversion — cần cohort-only analysis trước khi prioritize bất kỳ proposal nào dưới P3.

### Chi tiết phản biện

#### [CRITICAL] §3-§12: Avg Event/FO bị dùng sai semantic cho aha framework
- **Góc:** Logic & Data (Checklist 1.5 — CR denominator)
- **Vấn đề:** Định nghĩa anh chốt = "Aha = Avg Event/FO cao trước khi mua". Nhưng dataset trả về `Avg Event/FO` được tính trên **TOÀN BỘ FO cohort** (~6.06 cho Dict_Word/users) — không phải Avg Event của riêng purchasing FO. Report tự ghi caveat §1 và §10 nhưng vẫn dùng metric này làm anchor cho 15 ranking + 20 proposal. Caveat ≠ giải quyết. Một feature có thể có Avg/FO cao đơn giản vì **tất cả FO đều dùng nhiều** (Dict tra từ), không có dấu hiệu cụ thể nào nó "dẫn đến mua".
- **Tại sao nghiêm trọng:** Toàn bộ proposal P1-P3 mở rộng (16 trên 20) dựa trên ranking sai semantic. Ví dụ: AddToNotebook proposal "auto-suggest sau khi tra ≥ 2 lần" giả định feature drive habit → conversion. Nhưng dữ liệu chỉ cho biết user vào sổ tay có purchase rate 0.43% — không cho biết người mua **vì** vào sổ tay hay vào sổ tay **vì** đã decide mua.
- **Gợi ý:** Trước khi handoff, **request data export cohort-split** từ Firebase: `Avg Event/User` chia 2 nhóm — purchasing-FO vs non-purchasing-FO. Nếu purchasing-FO có Avg Event/AddToNotebook = 10 còn non-purchasing = 2 → causal signal. Nếu cùng 2-3 → selection effect. Hoãn proposal P3 #14, P2 #10, P3 #11 đến khi có data.

#### [CRITICAL] §5.2 + §11.6: Settings/AI/Camera CR cao có khả năng là selection-effect, không phải feature-driven
- **Góc:** Logic & Data (Checklist 4.3)
- **Vấn đề:** `SettingScr_Voice_Clicked` CR FO Japan iOS = 3.64% với chỉ ~274 FO (10/274). Settings là màn user **chủ động navigate vào** — đại đa số FO không bao giờ đụng. User vào Settings tìm "Voice" là user đã: (a) hoàn thành onboarding, (b) explore product, (c) có nhu cầu nâng cao. Đây là **profile high-intent**, không phải feature driving purchase. Tương tự AI_Chatbot (Indo iOS CR 2.55%), AI_TransModel, SettingScr_Widget.
- **Tại sao nghiêm trọng:** Proposal P1 #2 ("Settings_Voice CTA visibility JP iOS") sẽ push **traffic mass** vào Settings_Voice. Nếu CR cao chỉ là vì self-selection, traffic tăng 10× sẽ kéo CR về baseline 0.5-0.7% — gain tổng purchase < 5%, không phải 7× như implied.
- **Gợi ý:** Trước khi rollout P1 #2, chạy A/B test nhỏ (1 tuần, 10% traffic): banner Settings_Voice trên Home cho user iOS. Đo lift purchase tuyệt đối, không phải CR%. Predicted lift cần ghi rõ trong proposal (vd: "expect +15-30 purchases/tháng" thay vì "CR 3.64% là số nổi bật"). Áp dụng cùng cho mọi proposal dựa trên "feature CR cao".

#### [CRITICAL] §7 + §8 P1#3: "Indo CR thấp = pricing problem" — fallacy đa nguyên nhân
- **Góc:** Blind Spots + Checklist 4.3
- **Vấn đề:** Report kết luận "Indo paywall CR FO Adr 0.74% → leakage activation, nghi pricing > WTP" và đề xuất P1 #3 "test pricing 30-50% giá hiện tại". Nhưng CR thấp có **≥ 4 nguyên nhân khả dĩ**:
  1. Pricing > WTP (giả thuyết hiện tại)
  2. **Audience quality**: Indo top funnel 42k FO Adr — nhiều nhất dataset, có thể UA channel kéo low-intent traffic (Facebook lookalike vs intent-based)
  3. **Localization**: copy/UI/onboarding có bản dịch Indo tốt không? Content tiếng Nhật-Anh-Việt — Indo user gặp friction language
  4. **Product-market mismatch**: Indo Avg/RU Dict = 45 vs Japan 108 → Indo user core feature ít dùng = retention vấn đề, không chỉ monetization. Báo cáo có chính ý này ở §11.5 (Indo thua Japan 2.4× retention) nhưng vẫn ghi P1 = pricing test.
- **Tại sao nghiêm trọng:** Test pricing giảm 30-50% là quyết định 1-chiều khó undo (cannibalization current Premium price, train Indo user expect discount — Cobra Effect §4.2). Nếu vấn đề là (2)/(3)/(4) thì pricing giảm tổn thất revenue **mà không fix root cause**.
- **Gợi ý:** Trước test pricing, request UA Leader segmentation: Indo install source breakdown — channel nào CPI thấp + CR thấp = audience quality issue (không phải pricing). Nếu majority installs từ broad targeting/lookalike → fix UA trước. Pricing test nên xếp xuống P2 sau khi rule out audience.

#### [MAJOR] §2 Bảng paywall baseline: CR FO Indo Adr 0.74% so sánh trực tiếp với Japan Adr 2.10% — vi phạm Checklist 2.1
- **Góc:** Logic & Data
- **Vấn đề:** Pricing JP gói Premium ≠ pricing Indo. Sức mua khác. Currency khác. So CR raw cross-market không hợp lệ. Đặc biệt khi từ comparison này drive xếp hạng "Indo = leakage cực mạnh".
- **Gợi ý:** Cộng cột `Revenue/FO` (price × CR) hoặc `Purchase/100 FO` tuyệt đối thay vì CR%. Hoặc rephrase: "Indo CR Adr thấp hơn JP 2.8× **after normalizing for pricing tier**" (cần thêm step normalize).

#### [MAJOR] §3 Aha JP Adr = ComScr (Community) — bỏ qua giải thích thay thế
- **Góc:** Blind Spots
- **Vấn đề:** "Community là moat Japan" dựa trên ComScr Avg/FO 6.74 + CR 0.59%. Nhưng giải thích thay thế: user JP Adr có thể vào Community vì **tìm câu trả lời mà Dict không có** (rare kanji, slang, regional). ComScr cao không phải vì Community là feature aha — mà vì gap product. Nếu fix gap (mở rộng Dict/AI tra cứu), ComScr engagement có thể giảm mà CR vẫn tăng.
- **Gợi ý:** Cross-ref `ComScr_Show` với `DictScr_Word_Result` outcome — user vào Community sau khi tra từ không thành công? Nếu yes → Community = patch cho gap, không phải feature standalone.

#### [MAJOR] §5.3 Time-to-Purchase semantic chưa xác định, dùng cho proposal P2 #9
- **Góc:** Logic & Data
- **Vấn đề:** Mở câu hỏi #3 §9 tự thừa nhận "T2P semantics chưa rõ" — có thể là (a) thời gian từ event đến purchase trong cùng session, hoặc (b) thời gian từ first_open đến purchase gắn với event gần nhất. Hai semantic dẫn đến hai cách diễn giải khác hẳn. Vẫn ghi P2 #9 ("Detail page paywall variant — T2P proven < 20 phút"). T2P "proven" gì khi semantic chưa rõ?
- **Gợi ý:** Hoãn P2 #9 cho đến khi xác định T2P semantic với data team. Nếu (b) → T2P chỉ là proxy cho "event xảy ra gần cuối session", không có insight về paywall timing.

#### [MAJOR] §8 P1 #1 "In-context paywall thay full-screen" — bỏ qua cannibalization risk (Checklist 3.7)
- **Góc:** Blind Spots + Second-order
- **Vấn đề:** Đề xuất replace full-screen paywall bằng in-context banner. Nhưng full-screen có 1 ưu thế: **block-attention**. In-context có thể được user ignore (banner blindness). Tổng purchase có thể giảm dù in-context CR per-view cao hơn. Báo cáo không phân tích trade-off này.
- **Gợi ý:** Pre-mortem riêng cho proposal này (xem section dưới). Thiết kế A/B với 3 arms: full-screen / in-context / both (in-context first, full-screen sau N trigger).

#### [MAJOR] §12.5 Proposal #14 "AddToNotebook auto-suggest" — multiplier ×13.2 confounded
- **Góc:** Logic & Data
- **Vấn đề:** Multiplier RU/FO ×13.2 không có nghĩa "FO chưa biết feature" — có thể nghĩa "feature dành cho power user, FO chưa tới giai đoạn". So sánh đúng phải là **same-cohort over time** (FO tuần 1 vs FO tuần 4 cùng cohort), không phải FO-aggregate vs RU-aggregate. RU là pool đã sống sót qua D7+ → bias selection mạnh.
- **Gợi ý:** Request data D1/D7/D30 cohort retention với feature usage. Nếu cohort retention curve cho thấy AddToNotebook usage jump giữa D7 và D14 → onboarding sớm hợp lý. Nếu jump chỉ ở D30+ → push sớm = friction unwelcome.

#### [MINOR] §6 Bảng FO vs RU — "T2P trung bình 15-90 phút FO vs 40-200 phút RU"
- **Góc:** Logic & Data
- **Vấn đề:** Không phải "trung bình" mà là "range across events". Một event có T2P 90 phút không đồng nhất với "FO mua sau 90 phút".
- **Gợi ý:** Đổi wording: "T2P range across top events".

#### [MINOR] §8 P1 #2 ghi "Avg Event chỉ 1.08" cho SettingScr_Voice JP iOS
- **Góc:** Logic & Data
- **Vấn đề:** Avg Event 1.08 = user vào màn 1 lần. Đây là metric expected cho 1 settings screen — không phải "low engagement cần boost". Mọi settings screen sẽ có Avg ~1-2. So sánh với Dict (Avg 6) là apples-to-oranges.
- **Gợi ý:** Bỏ rationale "Avg Event chỉ 1.08"; giữ "CR 3.64%" làm lý do duy nhất (sau khi đã xử lý critical #2).

#### [MINOR] §11.5 "Japan tra từ ~1 lần/ngày" — số học sai
- **Góc:** Logic & Data
- **Vấn đề:** 108 lần / 4 tháng = 27 lần/tháng = **0.9 lần/ngày** chỉ khi user active mọi ngày. Avg RU không hiển nhiên = daily active. Có thể user active 12 ngày/tháng × 2.25 lần/ngày = 27. Ghi "1 lần/ngày" là statement quá mạnh.
- **Gợi ý:** Đổi "~1 lần/ngày" → "~27 lần/tháng (frequency cao tương đương daily-use)".

#### [MINOR] §10 Caveats có nhưng caveat "Indo retention thua Japan 2.4×" không liên kết được với P1 #3 (pricing test) ở §8
- **Góc:** Blind Spots
- **Vấn đề:** §10 đề cập "cross-market cần normalize theo lifecycle stage" + "Japan launch sớm hơn". Caveat này trực tiếp invalidate logic P1 #3 nhưng không được flag ở §8. Reader đọc §8 trước có thể miss caveat.
- **Gợi ý:** Move caveat lifecycle stage lên §7 Insight Indo, không đợi §10.

### Pre-mortem: 3 kịch bản thất bại

1. **P1 #1 In-context paywall RU rollout → tổng purchases/tháng giảm 15-25%** (Xác suất: **Cao**)
   - **Nguyên nhân:** Full-screen paywall có block-attention. In-context banner bị ignore do banner blindness (RU đã quen UI). CR per-view tăng nhưng tổng view giảm mạnh hơn → tổng purchases giảm. Đặc biệt nguy hiểm với Japan iOS (RU 356k, purchase 2,561 — 30% tổng revenue dataset). Nếu giảm 20% = mất ~512 purchases/4 tháng.
   - **Dấu hiệu cảnh báo sớm:** Tuần 1 post-rollout: total paywall views/day tăng (banner xuất hiện nhiều hơn), nhưng total purchases/day **không tăng tương ứng** hoặc giảm. Watch metric tuyệt đối, không phải CR%.

2. **P1 #3 Indo pricing test 30-50% → cannibalize hiện tại + train Indo user expect discount, Q3 revenue Indo drop 30%+ không bounce back** (Xác suất: **Cao**)
   - **Nguyên nhân:** Cobra Effect §4.2. Indo user thấy lite tier 50% giá → expect mãi giá đó. Khi promo end, churn về free. Đồng thời Premium hiện tại Indo cannibalize (user đã ý định mua full giá chuyển sang lite). Đặc thù Indo: word-of-mouth mạnh — "Mazii giảm 50%" lan nhanh, hard to retract.
   - **Dấu hiệu cảnh báo sớm:** Cohort install tuần 1-2 post-launch: % chọn lite > 60% (cannibalize cao). Sau end promo: D30 retention cohort thấp hơn baseline 5%+ (user tự churn vì hết discount).

3. **P3 #14 AddToNotebook auto-suggest "sau khi tra 2 lần" → annoyance spike, D7 retention Indo/VN giảm** (Xác suất: **Trung bình**)
   - **Nguyên nhân:** Indo/VN FO chưa hình thành habit Dict (Avg/FO 5-6). Auto-suggest popup sau khi tra 2 lần xuất hiện quá sớm khi user còn đang explore. Mỗi popup = friction. Indo TA nhạy với mobile UX friction (data dùng mạng yếu, mỗi popup = thêm load).
   - **Dấu hiệu cảnh báo sớm:** D3-D7 retention cohort post-rollout giảm 3%+ ở Indo Adr. Session length giảm. Uninstall rate trong 7 ngày tăng.

### Cognitive Bias Check

- ⚠️ **Confirmation bias** — §11.6 và §12 chọn metric Avg Event/User vì user yêu cầu, nhưng không challenge nó. Đã có metric phù hợp hơn cho "aha"? VD: % của purchasing-FO trigger event ít nhất 1 lần (penetration metric).
- ⚠️ **Anchoring bias** — Settings_Voice CR 3.64% trở thành anchor xuyên báo cáo (nhắc 4 lần). Reader (và chính báo cáo) tự thuyết phục Settings_Voice = lever lớn dù sample chỉ ~274 FO.
- ⚠️ **Availability heuristic** — Taiwan top-CR được nhắc nhiều vì số "đẹp", nhưng Taiwan volume = 5,863 FO (Adr+iOS) tương đương 11% Japan volume. Impact tuyệt đối có thể nhỏ.
- ⚠️ **Local optima** — 20 proposals đều ở mức feature-level optimization. Không đặt câu hỏi: "Liệu vấn đề thật sự là feature gating, hay là **product positioning** Mazii là dictionary-first với 91 Avg/RU Dict, mà đang cố monetize qua features khác?". Có thể local optimum là feature tweak; global optimum là pricing tier cho heavy-dict user (vd: "Pro Dictionary" $X/năm cho user tra > 50 từ/tháng).

### Kill Question

> **Trong 500 dòng data hiện tại, không tách được `Avg Event/User` cho cohort purchasing-FO vs non-purchasing-FO. Nếu request export thêm và phát hiện rằng purchasing-FO không dùng các "aha feature" (AddToNotebook, Settings_Voice, AI_Chatbot) nhiều hơn non-purchasing-FO — thì 12/20 proposals dựa trên Avg Event/FO sẽ trở thành noise. Anh sẽ chấp nhận release proposals với caveat "pending cohort verification", hay hoãn đến khi có data?**

---

### Hành động đề xuất sau phản biện (theo phân loại CLAUDE.md)

**MINOR (4 issues) — em tự sửa trước khi handoff:**
- §6 wording T2P range
- §8 P1 #2 bỏ rationale Avg Event 1.08
- §11.5 sửa "1 lần/ngày" → "~27 lần/tháng"
- §10 move caveat lifecycle stage lên §7

**MAJOR + CRITICAL (3 + 5) — cần anh quyết định:** xem AskUserQuestion bên dưới.

---

## 13. Final Proposal Shortlist — ICE-ranked (10 proposals, post-Evil + corrections)

> **Quyết định 11/05/2026 (Performance DucND):**
> - **Cắt scope** post-Evil — chỉ giữ proposals có evidence ngoài Avg Event/FO ranking và cross-market CR comparison.
> - **Bổ sung F0 + F9** sau khi DucND chỉ ra gap: aha duy nhất toàn app (`DictScr_Word_Result_Success`) không có action attached — đây là PA-003 over-cutting pattern.
> - **Reframe F2 + F3** sau correction:
>   - F2: JLPT cap = 3 đề/level (không phải 15 đề aggregate)
>   - F3: Sổ tay có **2 paywall layer** — cap 500 từ + PracticeDia (Quiz/Test/Speak-Write) locked Premium
> - **Đính chính §2** dùng `PaywallScr_Show` thay vì `Upg_Scr_Show` (xem [`metric-definitions.md §5`](../../knowledge-base/data-notes/metric-definitions.md)).
>
> Kill Question KQ-001 (cohort split purchasing vs non-purchasing FO) ghi vào KB tracking, không block release.

### ICE Scoring (Impact × Confidence × Ease, scale 1-10)

| Rank | ID | Proposal | I | C | E | **ICE Avg** | Multi | Owner |
|-----:|----|----------|--:|--:|--:|------------:|------:|-------|
| 1 | **F4** | Gram → DetailGramCheck cross-promote | 8 | 8 | 8 | **8.0** | 512 | per-funnel-specialist |
| 1 | **F0** | Aha Activation — North Star "3 từ trong phiên đầu" | 10 | 9 | 5 | **8.0** | 450 | per-funnel + Data team |
| 3 | F3 | Notebook + Practice multi-trigger (a+b+c) | 8 | 7 | 6 | **7.0** | 336 | per-iam + per-monet |
| 3 | F1 | Tracking gaps fix (+ JLPT level param) | 4 | 10 | 7 | **7.0** | 280 | Data team |
| 5 | **F9** | Failed Search Recovery flow | 7 | 7 | 6 | **6.7** | 294 | per-funnel-specialist |
| 5 | **F11** | **TW market-specific bundle (Trad + AI + Audio)** | 8 | 8 | 4 | **6.7** | 256 | Content + Engineering + per-funnel |
| 7 | F7 | Anticipatory paywall timing A/B 3 arms | 8 | 6 | 5 | 6.3 | 240 | per-monet + per-iam |
| 7 | **F10'** | **Upg_Scr_Show smart firing (session-aware)** | 7 | 6 | 5 | **6.0** | 210 | per-monet + per-iam |
| 7 | F8 | Trans → AI_TransModel A/B 5% | 5 | 6 | 7 | 6.0 | 210 | per-funnel + per-monet |
| 9 | F2 | JLPT per-level progress bar | 6 | 6 | 5 | 5.7 | 180 | per-funnel + per-monet |
| 9 | F6 | VN bundle 14-day trial unlock-all | 7 | 5 | 5 | 5.7 | 175 | per-monet-specialist |
| 11 | F5 | US Vocab + Grammar positioning | 3 | 4 | 5 | 4.0 | 60 | strategic-consultant |

### Chi tiết proposals

#### F4 — `Gram_Result` → `DetailGramCheck` cross-promote (ICE 8.0)
- **Evidence:** Funnel size mismatch structural — 210k RU Gram → 1.5k RU GramCheck = ratio 134×. Cùng surface Grammar detail. Discoverability gap.
- **Action:** Surface CTA card "Sửa lại bằng AI" trong `Gram_Result` detail page.
- **Success metric:** DetailGramCheck RU 1.5k → 10k+ (6.7×) trong 1 tháng; Purchase AI tier +X% lift.
- **Caveat:** Claim "differentiator" chưa verify đầy đủ (PA-002). Proposal dựa structural finding, không phụ thuộc competitive claim.

#### F0 — Aha Activation Flow: North Star "3 từ trong phiên đầu" (ICE 8.0) — NEW
- **Evidence:** `DictScr_Word_Result_Success` top-1 Avg ở 9/10 cohort, RU Avg 91 (≈ 22 lần/tháng). Aha duy nhất xuyên product. **Không contested** bởi The Evil — chỉ contested việc dùng Avg/FO ranking để xếp cross-feature.
- **North Star activation criterion:** "Activated FO" = trigger `DictScr_Word_Result_Success` **≥ 3 lần trong session 1**. Grounded vào product reality của Mazii, không phải convention 60s generic.
- **Sub-actions:**
  - **F0a** Define + baseline measurement: Request Data team đo baseline % "3-words FO" per market × OS. Cần Firebase session ID + event count per session.
  - **F0b** Onboarding flow audit: giảm screens giữa first_open → search bar visible, auto-focus search, skip optional permissions đến sau first search, suggest recent/popular searches để giảm friction đạt 3 lookups.
  - **F0c** Aha-hit cohort retention: D7/D30 retention của "3-words activated" vs "non-activated" → verify causal weight của activation criterion này.
- **Success metric:** % "3-words FO" per market×OS; Δ retention D7/D30 cohort activated vs non-activated.

#### F3 — Notebook + Practice multi-trigger (ICE 7.0) — REFRAMED
- **Evidence:** Sổ tay có **2 paywall layer**:
  - Cap 1: 500 từ/sổ tay (CR_RU NotebookDetail 0.64% — cao trong top-15)
  - Cap 2: PracticeDia Quiz/Test/Speak-Write locked Premium (Quiz RU 20k CR 0.77%, Test RU 14k CR 0.60%, Speak-Write RU 11k CR 0.72%) — T2P Japan iOS Quiz 26m, Test 32m, Speak-Write 29m
- **Sub-actions:**
  - **F3a** Push noti sổ tay 80% (400/500) và 96% (480/500) — cap 1 mechanical trigger
  - **F3b** In-context paywall ngay khi click PracticeDia_Quiz/Test/Speak-Write (cap 2) — T2P < 35m hot trigger, optimize UX để increase CR baseline 0.6-0.8% lên 1.0-1.2%
  - **F3c** Surface "Luyện sổ tay với AI" CTA trong `NotebookDetailScr` (RU 62k) — tăng touchpoint cap-2 từ inside notebook flow

#### F1 — Tracking gaps fix (ICE 7.0)
- **Evidence:** 3 events thiếu một OS:
  - `DictScr_AIMode_Show` thiếu Android
  - `DictScr_Word_AI_Clicked` thiếu iOS
  - `StudyScr_ItemDiscovery_Clicked` thiếu Android
- **Bổ sung scope:** Add `level` param vào `ListTestScr_Show` event (enable F2 per-level analysis).
- **Action:** Engineering ticket Data team — implement missing events + level param. 1-2 tuần.

#### F9 — Failed Search Recovery flow (ICE 6.7) — NEW
- **Evidence:** Counterpart implicit của Dict_Word_Success = silent failure khi search không có kết quả. User gần aha nhưng bị reject — moment cần intervention.
- **Action:** Khi user type query và `DictScr_Word_Result_Success` không fire trong 5s → surface fallback card: "Không tìm thấy? Thử: 📷 Camera dịch · 🎤 Voice · 💬 Hỏi cộng đồng".
- **Bonus:** Capture failed-query event → analyze top failed queries per market = product gap insight.
- **Success metric:** % failed-search recovered to alternate touchpoint; reduce search abandon rate.

#### F7 — Anticipatory paywall timing A/B 3 arms (ICE 6.3) — REFRAMED
- **Evidence:** Mazii paywall đã là in-context (fire tại lock touchpoint). Format không phải bottleneck. Lever còn lại = **khi nào fire paywall** trong workflow của user.
- **Hypothesis:** Tại cap-hit (lượt 4 OCR, đề 4 N3, lần 4 AI), user vừa bị chặn → frustrated → reject. Show paywall **trước** cap có thể preserve goodwill và CR cao hơn.
- **3 arms (10% traffic, 4 tuần):**
  - Arm A — control: paywall fire khi attempt lượt 4 (post-cap, current)
  - Arm B — anticipatory: paywall fire khi attempt lượt 3 (last free, before block)
  - Arm C — pre-emptive: paywall fire khi attempt lượt 2 (warning "đã dùng 2/3 hôm nay")
- **Critical:** Đo **total purchases/day tuyệt đối**, KHÔNG phải CR%. Banner blindness risk (Pre-mortem #1) — pre-emptive xuất hiện sớm có thể bị ignore. Watch metric tuyệt đối tuần 1.

#### F11 — TW market-specific bundle (ICE 6.7) — NEW from interview research
- **Evidence:** 5 interview TW (Bao, Yến, Nicole, Liu, Weber, 08-12/05/2026) — Tier A findings, 5/5 confirm 3 issue. Data signature pre-interview supported broader "TW academic mindset"; interview refines vào 3 specific blockers.
- **3 sub-action:**
  - **F11a — TradChinese localization fix:** Audit toàn bộ bản dịch Phồn thể + implement crowdsourced error reporting (Weber's suggestion — inline "Báo lỗi" button). Weber phải đổi sang EN interface vì lỗi dịch; Yến gặp "blur → 注音" trong Settings. Market-specific blocker P1 priority.
  - **F11b — AI feature discoverability + trial:** Thêm mô tả ngắn + demo GIF cho từng AI feature trong app. Trigger AI tooltip sau 3+ ngày sử dụng. Free user thử AI 5 lần/ngày trial (Weber: "không biết AI làm được gì"; 3/5 không hiểu AI).
  - **F11c — Audio quality fix:** Bỏ delay 5s phát âm; cải thiện voice recognition cho chữ số + chữ Hán; đồng bộ chất lượng mobile/desktop. 3/5 friction (Nicole học trên xe, Weber luyện nói).
- **Success metric:** TW Paywall CR FO iOS từ 1.85% → 2.50%+; TW AI tier % from sample (cần baseline trước); TW D7 retention cohort post-rollout vs control.
- **Caveat:** Bundle 3 sub-action có thể ship phases (F11a P1, F11b/c P2). Cần product team confirm capacity.

#### F10' — Upg_Scr_Show smart firing (session-aware) (ICE 6.0) — NEW
- **Evidence:** `Upg_Scr_Show` hiện auto-fire mỗi session entry (Japan Adr RU 28.23 lần/4 tháng = ~7 lần/tháng). Fatigue cao, CR per-view RU 0.6-0.8% — view quality thấp. Đồng thời fire session 1 block path FO đến north star "3 từ" (F0).
- **3 arms A/B test (10% traffic, 6 tuần):**
  - **Arm A — control:** Auto-fire mỗi session (current)
  - **Arm B — suppression session 1:** Suppress Upg_Scr_Show session 1 cho FO + RU return, fire bình thường session 2+. Volume drop ~15-20%, low-risk, bảo vệ F0 activation.
  - **Arm C — threshold:** Suppress đến khi session duration vượt median × 1.2. Volume drop ~80%, high-variance — cần CR uplift ≥ 5× để break-even.
- **Metrics:** Total purchases/day tuyệt đối + D7 retention per cohort (fatigue effect) + F0 activation rate (unblock effect Arm B) + ARPPU per arm (cannibalization).
- **Hypothesis ranking:** Arm B win nhất (modest gain low risk); Arm A baseline; Arm C high variance.
- **Math break-even Japan iOS:** Current 356k views × 0.72% = 2,561 purchases. Arm C (~71k views) cần CR 3.60% để break-even — cao hơn best PaywallScr_Show CR trong dataset (TW iOS 2.30%) → bar khó.
- **Conservative recommendation:** Nếu chỉ ship 1 arm sau test, ưu tiên Arm B (low-risk + unblock F0).

#### F8 — Trans → AI_TransModel A/B 5% (ICE 6.0) — REFRAMED
- **Evidence:** AI_TransModel CR có selection bias risk (Evil flag C2). A/B nhỏ verify lift thực trước scale.
- **Action:** Banner "Thử AI dịch" trong TransScr · 5% traffic · 2 tuần · JP iOS + TW iOS (2 market có CR ổn).
- **Predicted lift cần ghi trước test.**

#### F2 — JLPT per-level progress bar (ICE 5.7) — REFRAMED
- **Đính chính:** Gate = 3 đề free / level (N5/N4/N3/N2/N1), KHÔNG phải 15 đề aggregate.
- **Action:** Per-level progress bar UI "Bạn đã làm 2/3 đề free N3" trong header ListTestScr theo level.
- **Dependency:** F1 phải ship trước (add `level` param) để analytics đo được hiệu quả per-level.

#### F6 — VN bundle 14-day trial unlock-all (ICE 5.7)
- **Evidence:** VN feature CR đều ≤ 0.4% — feature-specific gate yếu broad-based. Defense move chuyển sang trial unlock-all.
- **Risk:** Cobra Effect — train user expect free. Cần limit (1 lần/user lifetime).

#### F5 — US Vocab + Grammar positioning (ICE 4.0)
- **Evidence:** US Grammar CR FO 1.80% + AddToNotebook 1.15% — pattern qualitative khác Asian markets.
- **Caveat:** Sample tiny. Chỉ kích hoạt nếu US expansion là priority Q3/2026+.

### Proposals hoãn (12 — chờ cohort-split data hoặc nguồn khác)

| Từ §8/§12.5 | Lý do hoãn | Unblock khi |
|-------------|------------|-------------|
| P1 #2 Settings_Voice CTA push JP iOS | C2: CR 3.64% có thể là self-selection | Cohort-split hoặc A/B push validate |
| P1 #3 Indo pricing test 30-50% | C3: pricing không phải root cause duy nhất | UA Leader Indo install source breakdown |
| P2 #4 Onboarding rebuild theo aha framework | C1: Avg/FO ranking sai semantic | Cohort-split data (lưu ý: F0 đã thay thế phần "onboarding for aha event không contested") |
| P2 #5 Community gating VN | M2: Community có thể là patch product gap | Cross-ref ComScr với Dict_Word miss rate (F9 enable) |
| P2 #9 Detail page paywall variant | M3: T2P semantic chưa rõ | Data team confirm T2P calculation |
| P2 #10 Today Quiz daily push | C1 + push fatigue chưa phân tích | Cohort-split + push frequency model |
| P3 #11 Bubble Search re-onboarding | M5: multiplier ×12.8 có selection bias | D1/D7/D30 cohort retention |
| P3 #13 Flashcard → Quiz/Test upsell | C2: CR 0.75% có selection bias | A/B small trước scale (F3b có thể replace) |
| P3 #14 AddToNotebook auto-suggest | M5: multiplier ×13.2 confounded | Cohort retention curve |
| P3 #16 Indo onboarding reorder Camera-first | C1 + selection bias Camera | Cohort-split Camera usage trước/sau D7 |
| P3 #17 TW high-tier offer test | C2 + cross-market CR | TW-specific pricing analysis |
| P3 #19 Japan AddToNotebook activation | M5 | Same as P3 #14 |

### Sprint Plan (ICE-ordered)

| Sprint | Proposal | Owner | Tuần |
|--------|----------|-------|------|
| **S1 — Foundation** | F1 tracking gaps + JLPT level | Data team | 1-2 |
| **S1 — Quick win** | F4 Gram → DetailGramCheck | per-funnel | 1-2 |
| **S1 — Foundation** | F0a-b Aha activation define + onboarding audit | per-funnel + Data | 1-3 |
| **S2 — High impact** | F3 Notebook + Practice (a/b/c) | per-iam + per-monet | 3-4 |
| **S2** | F9 Failed search recovery | per-funnel | 3-4 |
| **S2** | F0c Aha-hit cohort retention (sau F1) | per-funnel | 3-4 |
| **S3** | F2 JLPT per-level (đợi F1) | per-funnel + per-monet | 5-6 |
| **S3** | F7 Anticipatory paywall timing A/B | per-monet + per-iam | 5-6 |
| **S3** | F10' Upg_Scr_Show smart firing A/B (3 arms 6 tuần) | per-monet + per-iam | 5-10 |
| **S3** | F8 Trans → AI A/B 5% | per-funnel | 5-6 |
| **Parking** | F5 US, F6 VN bundle | strategic + per-monet | TBD |

### Tổng kết

- **11 proposals release** (F0-F9 + F10', ICE-ranked)
- **12 proposals KB tracking, hoãn** (cần cohort-split data)
- **Kill Question KQ-001** ghi vào `knowledge-base/data-notes/kill-questions.md`
- **3 Pattern Alert** (PA-001 event semantic, PA-002 competitive overclaim, PA-003 post-Evil over-cutting) — đề xuất update The Evil checklist

**Confidence sau corrections:** 10 proposals = **Reasonable–Solid (7-8/10)**. F0 + F4 = anchor proposals impact cao nhất. F2 + F5 + F6 lowest priority — chỉ ship khi top 4 đã có signal.
