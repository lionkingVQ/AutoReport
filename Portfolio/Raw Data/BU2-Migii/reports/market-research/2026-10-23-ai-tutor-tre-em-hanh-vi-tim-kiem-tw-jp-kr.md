---
title: Hành vi tìm kiếm "AI tutor cho trẻ em" tại Đài Loan, Nhật Bản (Google Trends) và Hàn Quốc (Naver DataLab)
date: 2026-10-23
role: bo
product: chung
method: agent-reach (Exa) để xác minh brand · Google Trends (pytrends, geo=TW/JP, 5 năm theo tuần + 12 tháng) · Naver DataLab 검색어트렌드 (10/2021–09/2026 theo tháng, tách giới/thiết bị/tuổi)
status: Nghiên cứu khám phá — dữ liệu chỉ số tương đối, CHƯA phải quyết định của BO
---

# Hành vi tìm kiếm "AI tutor cho trẻ em" — TW, JP, KR (10/2021–10/2026)

**Ngày báo cáo:** 2026-10-23
**Phân tích bởi:** Claude Code (agent-reach + Google Trends + Naver DataLab)
**Nguồn dữ liệu:**
- Google Trends, geo `TW` và `JP`, khung `today 5-y` (tuần, 24/10/2021 → 18/10/2026; tuần cuối chưa đủ) và `today 12-m`. Kèm related queries.
- Naver DataLab, KR, theo tháng 10/2021 → 09/2026; tách giới, thiết bị (mobile/PC) và 11 nhóm tuổi.
- Raw: [[data/raw/google-trends/2026-10-23-ai-tutor-tre-em-tw-jp.json]], [[data/raw/naver-datalab/2026-10-23-ai-tutor-tre-em-kr.json]]. Từ khoá thay thế (mục 5): [[data/raw/google-trends/2026-10-23-ai-tutor-tre-em-tu-khoa-thay-the-tw-jp.json]], [[data/raw/naver-datalab/2026-10-23-ai-tutor-tre-em-tu-khoa-thay-the-kr.json]].
- Script tái lập: `scripts/ai_tutor_kids_search_trends.py` (chế độ `gt`, `nv`, `alt-gt`, `alt-nv`).

**Quy ước:**
- **[TT]**: số đọc trực tiếp từ Google Trends/Naver.
- **[SL]**: suy luận.
- "Y5" là trung bình 10/2025–10/2026; "Y4" là 10/2024–09/2025. Với Naver, "FY26" là 10/2025–09/2026.
- Mọi chỉ số đều **tương đối (0–100), chuẩn hoá trong từng lần so sánh**. Không phải số lượt tìm kiếm tuyệt đối. Muốn so hai từ ở hai bảng khác nhau phải đi qua một từ "cầu nối" có mặt ở cả hai (cách quy đổi ghi ở mục 6).

---

## 0. Chốt

- **"AI tutor cho trẻ em" chưa thành một nhu cầu tìm kiếm ở cả 3 thị trường.** 15/16 từ khoá chung trong danh sách đầu vào gần như không có volume; chỉ `AI 數學` (TW) có dữ liệu đều [TT]. Ví dụ:
  - TW: `AI 家教` chỉ có dữ liệu 6/262 tuần, `AI 學習 兒童` 1/262 tuần.
  - JP: `AI 教材 子供` 0/262 tuần, `AI 英語 幼児` 2/262 tuần. `AI 家庭教師` ≈ 0,2% `家庭教師`.
  - KR: `AI 과외` ≈ 0,2, `AI 영어 과외` ≈ 0,1–0,3 và `초등 AI 수학` ≈ 0, trên cùng thang mà `인공지능 수학` = 51.

  Phụ huynh vẫn tìm **theo tên thương hiệu và kênh học** (gia sư, học liệu, tablet). Họ không tìm theo khái niệm "AI".
- **Thứ tăng thật là "AI làm hộ bài/học hộ". Người tìm là học sinh hoặc người lớn tự học, không phải phụ huynh** [TT + SL]:
  - TW `AI 數學` tăng **+76% YoY**, lên đỉnh mùa khai giảng (09/2026). TW `AI 英文` tăng **×5,2 trong 5 năm**, đạt khoảng 69% volume `家教`.
  - KR `AI 수학 문제 풀이` (AI giải toán) đi từ 0 lên **20 điểm** chỉ trong 2 năm, đỉnh vào mùa thi giữa kỳ (04/2026).
  - JP `AI 勉強` tăng **+93% YoY**. Nhưng related query cho thấy động lực là **học về AI** (`生成AIパスポート` +499.500%), không phải dùng AI để học.
- **Gia sư và học liệu truyền thống đều giảm tìm kiếm, và brand cho trẻ có gắn AI cũng không cứu được xu hướng này** [TT]:

  | Thị trường | Từ khoá | Biến động |
  |---|---|---|
  | TW | `家教` | −25% (5 năm) |
  | JP | `家庭教師` | −32% (5 năm) |
  | KR | `과외` | −49% (5 năm) |
  | KR | `학습지` | −34% YoY |
  | KR | `밀크T`, `아이스크림 홈런` | −74% (5 năm) |
  | KR | `엘리하이` | −40% (5 năm) |
  | JP | `すらら` | −19% YoY |
  | JP | `Z会` | −17% YoY |

  Ngoại lệ duy nhất là **キュビナ (Qubena)** +15% YoY. Nhưng đây là nền tảng nhà trường giao (top query: `キュビナ ログイン`; query tăng nhanh nhất: `キュビナ ゴミ`/`ひどい`), tức học sinh bị bắt dùng, không phải phụ huynh chọn mua.
- **Hàn Quốc: cú sốc chính sách đã qua.** `AI 디지털교과서` lên đỉnh 04/2025 rồi rơi **−77%** ở FY26 [TT]. Thời điểm này trùng với việc AIDT bị hạ từ "sách giáo khoa" xuống "tài liệu giáo dục" giữa năm 2025 [SL, cần đối chiếu nguồn chính thức]. Cả rổ từ khoá AI-học-tập ở KR cũng **−31% YoY**.
- **Từ khoá thay thế cùng intent (mục 5) cho thấy nhu cầu có thật, nhưng người dùng gõ khác đề bài** [TT]:
  - **TW:** phụ huynh/học sinh tìm *công cụ giải bài* (`數學 解題` = 36% `家教`, +37% YoY; `Question AI` đi từ 0 lên 8%) và *thiết bị học* (`學習機` +14%).
  - **JP:** tìm *học theo cá nhân với người dạy*: `個別指導` = 68% `家庭教師` (+10%), `オンライン家庭教師` +26%.
  - **KR:** tìm *sản phẩm cụ thể*. `똑똑수학탐험대` (toán AI tiểu học miễn phí của Bộ GD) = 84% `과외`; `콴다` = 91% nhưng −57%; các brand học liệu `구몬` 154%, `눈높이` 118%.
  - Thuật ngữ "cá nhân hoá/thích ứng" (`適性學習`, `アダプティブラーニング`, `個別最適化`) ≈ 0. `Lingokids` = 0 ở cả 3 thị trường.
- **⚠️ Lệch chiến lược:** [[STRATEGY_4M_2026-2028]] chọn **luyện thi chứng chỉ cho người lớn** (JLPT/HSK/TOPIK + TOEIC/IELTS), không có phân khúc K-12/phụ huynh. Báo cáo này chỉ để **tham khảo**, không làm căn cứ mở phân khúc mới. Phần dữ liệu **khớp với Migii** là nhóm người lớn tự học bằng AI (mục 4).

---

## 1. Kết luận theo thị trường

| | 🇹🇼 Đài Loan | 🇯🇵 Nhật Bản | 🇰🇷 Hàn Quốc |
|---|---|---|---|
| Từ khoá "AI tutor trẻ em" trong danh sách | ~0 volume (4/5 từ core; trừ `AI 數學`) | ~0 volume (`AI 家庭教師` ≈ **0,2%** `家庭教師`, dù đã ×2 YoY) | ~0 volume với `AI 과외`, `AI 영어 과외`, `초등 AI 수학`, `인공지능 학습지`, `AI 스마트 학습` |
| Từ khoá AI đang tăng | `AI 數學` +76% YoY, `AI 英文` +18% YoY | `AI 勉強` +93%, `AI 家庭教師` ×2 (nền rất thấp) | `AI 수학 문제 풀이` +26% YoY (×31 từ FY24); `인공지능 수학` +21% |
| Ai đang tìm [SL] | Học sinh (đỉnh tháng 9, đáy tháng 2), người lớn tìm tool AI | Người lớn học về AI (cert) và học tiếng Anh với AI | Học sinh THPT (môn 인공지능 수학), học sinh dùng AI giải bài |
| Phụ huynh tìm gì | Nền tảng trường giao: `因材網`, `PaGamO`, `均一` (đều giảm) | Brand học liệu: `進研ゼミ` (+6%), `スマイルゼミ`, `Z会`, `チャレンジタッチ` | Brand tablet tiểu học: `엘리하이` > `홈런` > `밀크T` > `스마트올` (đều giảm) |
| Hàm ý | Chưa có danh mục "AI 家教" để đấu thầu từ khoá | AI đi vào qua trường học (GIGA), không qua phụ huynh | Thị trường lớn nhưng co lại; brand đã gắn AI cũng không tăng search |

---

## 2. 🇹🇼 Đài Loan — Google Trends (geo=TW)

### 2.1 Từ khoá đầu vào gần như không có volume [TT]

| Từ khoá | Số tuần có dữ liệu / 262 | Y4 | Y5 | Ghi chú |
|---|---|---|---|---|
| `AI 數學` | 105 | 29,65 | **49,36** | Từ duy nhất có volume đều. Đỉnh 13/09/2026 |
| `AI 家教` | 6 | 0 | 1,55 | Bằng ~3% `AI 數學`. Related query duy nhất là `gemini ai` (rising +426.250%) |
| `AI 英文家教` | 2 | 0 | 0,53 | Chỉ lẻ tẻ (10/2025) |
| `人工智慧 學習 平台` | 1 | 0 | 0 | |
| `AI 學習 兒童` | 1 | 0 | 0,04 | |
| `AtreGo` | 0 | 0 | 0 | **Không xác minh được brand này** (Exa và Google Trends đều không có kết quả) |

### 2.2 Quy mô so với gia sư truyền thống (bảng cầu nối) [TT]

| Từ khoá | Y1 (21–22) | Y3 (23–24) | Y4 | Y5 | YoY | So với `家教` (Y5) |
|---|---|---|---|---|---|---|
| `因材網` (nền tảng học thích ứng của Bộ GD) | 49,98 | 42,43 | 51,40 | 37,71 | −27% | 136% |
| `家教` | 37,12 | 28,75 | 29,90 | 27,71 | −7% (−25% 5 năm) | 100% |
| `AI 英文` | 3,62 | 13,43 | 16,10 | **19,00** | +18% (×5,2 5 năm) | 69% |
| `ChatGPT 學習` | 0,02 | 2,02 | 3,92 | 2,22 | −43% | 8% |
| `AI 數學` | 0 | 0,23 | 1,21 | **2,13** | +76% | 8% |

- **[SL]** `AI 英文` có related query là `ai 圖片`, `ai 工具`. Đây chủ yếu là người tìm **tool AI** (dịch, tạo ảnh, tiếng Anh), không phải tìm gia sư tiếng Anh AI cho trẻ.
- **[SL]** `AI 數學` theo mùa học. Theo tháng (12 tháng gần nhất): T2/2026 = 30 (nghỉ Tết), T9/2026 = 79 (khai giảng), T10 = 69. Người tìm khả năng cao là **học sinh dùng AI giải toán**.
- Gia sư mất dần nhu cầu tìm kiếm. Top related query của `家教` là các trang việc làm gia sư (`1111 家教`, `104 家教`) và `線上 家教`, `AmazingTalker`. Phụ huynh TW tìm **sàn gia sư online**, chưa tìm "AI 家教".

### 2.3 Brand/nền tảng [TT]

| | Y1 | Y4 | Y5 | YoY |
|---|---|---|---|---|
| `PaGamO` | 38,32 | 52,60 | 39,31 | −25% |
| `因材網` | 24,76 | 25,42 | 18,67 | −27% |
| `均一` | 27,34 | 18,62 | 16,80 | −10% |

Cả ba là nền tảng **nhà trường giao bài**: tìm nhiều trong năm học, rơi mạnh T7–T8. Chúng không đại diện cho nhu cầu phụ huynh tự chi tiền.

---

## 3. 🇯🇵 Nhật Bản — Google Trends (geo=JP)

### 3.1 Từ khoá đầu vào [TT]

| Từ khoá | Số tuần có dữ liệu / 262 | Ghi chú |
|---|---|---|
| `AI 家庭教師` | 20 | Từ duy nhất có tín hiệu. Trong nhóm core: 7,0 (Y4) → **12,93** (Y5), đỉnh 19/04/2026 (đầu năm học). Quy đổi ≈ **0,2% volume `家庭教師`** |
| `AI プログラミング 子供` | 4 | Lẻ tẻ, không có xu hướng |
| `AI 英語 小学生` | 3 | |
| `AI 学習タブレット` | 2 | Phụ huynh tìm `タブレット学習` (không có "AI"), từ này đi ngang ~1,3 |
| `AI 英語 幼児` | 2 | |
| `AI 英会話 子供` | 1 | |
| `AI 教材 子供` | 0 | |
| `Risapoke` | 2 | **Không xác minh được brand** (Exa không thấy; có thể nhầm với tên khác) |
| `atama plus` | 66 | Chỉ ≈ 1% `すらら`. atama plus bán B2B qua juku nên người dùng cuối hầu như không tìm tên này |

### 3.2 Quy mô so với gia sư/học liệu (bảng cầu nối) [TT]

| Từ khoá | Y1 | Y4 | Y5 | YoY | So với `家庭教師` (Y5) |
|---|---|---|---|---|---|
| `家庭教師` | 42,96 | 30,77 | 29,11 | −5% (−32% 5 năm) | 100% |
| `AI 学習` | 1,90 | 7,02 | 7,75 | +10% | 27% |
| `スマイルゼミ` | 10,44 | 8,85 | 7,80 | −12% | 27% |
| `AI 勉強` | 0,02 | 1,58 | **3,05** | **+93%** | 10% |
| `キュビナ` | 0,92 | 1,77 | 2,04 | +15% | 7% |

**Đọc kỹ related queries, vì "AI + 学習/勉強" ở JP không có nghĩa là "AI tutor":**
- `AI 学習` → top `機械学習` (machine learning), `生成AI 学習`, `AI 学習 禁止`, `AI 学習 著作権`. Phần lớn là tranh luận "AI học dữ liệu của tôi", không phải học tập [TT].
- `AI 勉強` → rising `生成AIパスポート` **+499.500%**, `生成AI 資格`, `NotebookLM`, `Perplexity`. Người lớn **học để thi chứng chỉ AI** [TT].
- `AI 英会話` (≈ 8% `家庭教師`, −12% YoY) → rising `chatgpt 英会話` +274.400%, `gemini 英会話`, `speak 料金`, `praktika`, `cambly ai`, `abceed`. Đây là **người lớn luyện nói với AI**, và ChatGPT/Gemini đang thay thế app chuyên dụng [TT/SL].

### 3.3 Brand học liệu cho trẻ [TT]

| Brand | Y1 | Y4 | Y5 | YoY |
|---|---|---|---|---|
| `進研ゼミ` (Benesse) | 52,42 | 39,81 | **42,20** | **+6%** |
| `Z会` | 61,28 | 47,46 | 39,58 | −17% |
| `スマイルゼミ` | 42,78 | 36,40 | 32,11 | −12% |
| `チャレンジタッチ` (Benesse) | 37,36 | 25,62 | 25,20 | −2% |
| `すらら` (AI adaptive) | 21,52 | 16,62 | 13,53 | −19% |

- **[SL]** Ở JP, brand học liệu có thương hiệu lâu năm (Benesse) giữ volume tốt hơn brand định vị "AI adaptive" (すらら). Tại thời điểm này, "AI" chưa phải lý do phụ huynh Nhật tìm kiếm.
- `キュビナ` là trường hợp tăng duy nhất. Nhưng top query là `キュビナ ログイン` (=100), còn rising là `キュビナ ゴミ` +107.550%, `キュビナ ひどい` +105.950%, `キュビナ 世田谷区 ログイン`. Đây là **học sinh bị trường giao dùng (GIGA School) rồi phàn nàn**, không phải phụ huynh chủ động chọn.

---

## 4. 🇰🇷 Hàn Quốc — Naver DataLab

### 4.1 Từ khoá đầu vào sau khi bóc tách [TT]

Nhóm từ khoá nguyên bản có chứa từ rộng, nên phải bóc tách từng từ mới thấy đâu là volume thật:

| Nhóm (gộp biến thể) | FY25 | FY26 | YoY | Thực chất do từ nào kéo (bóc tách) |
|---|---|---|---|---|
| "초등 AI 수학" | 46,86 | 51,32 | +10% | **`인공지능 수학`** (51,4, +21%). `초등 AI 수학` ≈ 0, `AI 수학` 7,9 (−33%) |
| "AI 영어 과외" | 45,66 | 26,43 | **−42%** | **`AI 영어 회화`** (35,4, −42%). `AI 영어 과외` và `AI English` ≈ 0 |
| "AI 과외" | 16,57 | 12,68 | −23% | **`AI 튜터`** (17,2, −24%). `AI 과외` chỉ ≈ 0,2 |
| "인공지능 학습지" | 0,31 | 0,09 | — | ≈ 0 |
| "AI 스마트 학습" | — | — | — | Không có dữ liệu sau 01/2022 |

- **[SL]** `인공지능 수학` là **tên môn tự chọn ở THPT Hàn** (chương trình sửa đổi 2015, áp dụng từ 2021), không phải "toán AI cho tiểu học". Theo nhóm tuổi, cụm "toán AI" chiếm áp đảo ở **13–18 tuổi** (36,5 so với 0,46 của AI tiếng Anh) và ở 45–49 tuổi (phụ huynh có con THPT). Đỉnh 07/2026 (=100) trùng mùa thi cuối kỳ I.
- **AI giải bài là hành vi mới:** `AI 수학 문제 풀이` (gộp `AI 수학 문제`/`수학 문제 AI`/`AI 수학 풀이`) đi từ 0,64 (FY24) lên 15,84 (FY25) rồi **20,02 (FY26, +26%)**. Đỉnh 04/2026 = 46,9 (mùa thi giữa kỳ).
- **AI tiếng Anh là của người lớn:** nhóm "AI 영어" mạnh nhất ở 30–44 tuổi và 55–60+ tuổi. Đỉnh 01/2024 rồi giảm 2 năm liền. **[SL]** Đây là `AI 영어 회화` (Speak, ChatGPT voice), không phải gia sư tiếng Anh cho trẻ.

### 4.2 Quy mô so với gia sư và brand (bảng cầu nối) [TT]

| | FY22 | FY24 | FY25 | FY26 | YoY | 5 năm |
|---|---|---|---|---|---|---|
| `엘리하이` (Megastudy, tiểu học) | 54,03 | 47,81 | 38,27 | 32,39 | −15% | −40% |
| `과외` (gộp 과외/초등·수학·영어 과외) | 28,36 | 22,50 | 19,03 | 14,53 | −24% | −49% |
| `아이스크림 홈런` (i-Scream Edu) | 32,18 | 13,85 | 11,25 | 8,45 | −25% | −74% |
| `밀크T` (**천재교육** — Chunjae) | 18,91 | 9,76 | 7,82 | 5,00 | −36% | −74% |
| Rổ AI-học-tập (`AI 과외`, `AI 학습지`, `AI 맞춤 학습`, `AI 수학`, `AI 영어`, `AI 튜터`, `인공지능 학습`) | 1,70 | 2,13 | 2,01 | **1,38** | **−31%** | −19% |

- Rổ AI-học-tập chỉ bằng **≈ 10% `과외`** và **≈ 4% `엘리하이`**.
- Bối cảnh: `AI 디지털교과서` (gộp AIDT/AI 교과서) có FY24 = 11,6, **FY25 = 58,9** (đỉnh 04/2025), rồi **FY26 = 13,5 (−77%)**. Mối quan tâm "AI trong giáo dục" ở KR là **sóng chính sách**, không phải nhu cầu tự thân, và sóng đã qua.
- `학습지` −34% YoY, −57% trong 5 năm. **[SL]** Đây là nền giảm chung của tìm kiếm giáo dục tư cho trẻ ở KR (sinh suất thấp), nên đọc mức giảm của từng brand phải trừ đi nền này.

### 4.3 Ai đang tìm (Naver tách theo nhân khẩu) [TT]

> Mỗi phân khúc (giới, thiết bị, tuổi) được Naver chuẩn hoá riêng, nên chỉ so **cơ cấu bên trong** một phân khúc, không so tuyệt đối giữa các phân khúc.

- **Tuổi, brand tablet tiểu học:** `엘리하이` bằng 91% `메가스터디` ở **35–39 tuổi** (29,9 so với 33,0), trong khi ở 45+ chỉ còn 2–8%. Nhóm 0–12 tuổi cũng tìm brand nhiều (엘리하이 = 메가스터디 = 11,5). **[SL]** Đó là trẻ tự gõ tên app để đăng nhập. → **Phụ huynh ra quyết định nằm ở 30–44 tuổi, đỉnh 35–39.**
- **Tuổi, tỷ lệ "AI" so với "과외":** 0–12 tuổi 17%, 30–34 tuổi 16%, nhưng **35–49 tuổi chỉ 6–9%** và 55–60+ tuổi 27–28%. Nhóm phụ huynh có con đi học là **nhóm ít tìm "AI" nhất** so với gia sư truyền thống.
- **Giới:** trong phân khúc nữ, `엘리하이` bằng 12% `메가스터디`; trong phân khúc nam chỉ 5%. Tương tự, `학습지`/`과외` ở nữ là 44%, ở nam là 25%. → Người tìm học liệu cho trẻ **lệch về mẹ**.
- **Thiết bị:** `과외` chủ yếu tìm trên mobile. `AI 디지털교과서` thì PC > mobile (**[SL]** giáo viên/nhà trường).

---

## 5. Từ khoá thay thế cùng intent (bổ sung 23/10/2026)

**Mục tiêu:** tìm cách phụ huynh **thật sự** gõ khi có cùng nhu cầu với đề bài ("cho con học cá nhân hoá/có AI hỗ trợ"). Mỗi thị trường thử 5 cụm × 4 từ:
- **A.** Học cá nhân hoá / gia sư online
- **B.** App & thiết bị cho trẻ
- **C.** Kỹ năng và giải bài
- **D.** App AI / app học
- **E.** Brand

**Cách đọc:**
- Cột **"% neo"** là quy mô so với từ neo nằm **trong cùng lô truy vấn**: TW `家教`, JP `家庭教師`, KR `과외` (gộp 4 biến thể, giống bảng 4.2). Vì neo nằm cùng lô nên các con số so được trực tiếp với nhau và với các bảng cầu nối 2.2, 3.2, 4.2.
- Google Trends: Y5 so với Y4. Naver: FY26 so với FY25.

### 5.1 🇹🇼 Đài Loan (neo `家教` = 100%) [TT]

| Cụm | Từ khoá | % neo | YoY | 5 năm | Ghi chú |
|---|---|---|---|---|---|
| C | **`數學 解題`** | **35,8%** | **+37%** | **×13,5** | Related: `數學 解題 工具` (rising +52.050%). Người tìm **công cụ giải toán**, cùng hành vi với `AI 數學` |
| E | `Cool English` | 100% | −27% | +25% | Nền tảng tiếng Anh miễn phí của Bộ GD, do trường giao, đỉnh 01/2026 |
| E | `Duolingo` | 45% | −2% | ×3,1 | Chủ yếu người lớn [SL] |
| E | `何嘉仁` | 34% | −13% | −28% | Chuỗi trung tâm tiếng Anh trẻ em |
| D | `AmazingTalker` | 28% | −26% | −33% | Sàn gia sư online (người thật) |
| A | **`學習 APP`** | 11,2% | **+10%** | +66% | |
| D | **`Question AI`** | 8,4% | **từ ~0** (Y4 0,08 → Y5 4,31) | — | App AI giải bài tập, đỉnh 28/06/2026 (mùa thi cuối kỳ). **App AI duy nhất có volume ở TW** |
| B | **`學習機`** (máy học) | 8,2% | **+14%** | +27% | Đỉnh 20/09/2026 (khai giảng). Thiết bị học cho trẻ |
| A | `線上家教` | 5,8% | +11% | −24% | |
| C | `AI 口說` / `英文 口說 練習` | 0,9% / 0,7% | −16% / −32% | | |
| B | `平板 學習` | 0,4% | +58% | | Nền rất thấp |
| A | `適性學習`, `個人化學習` | ≤ 0,1% | | | Thuật ngữ ngành, phụ huynh không dùng |
| B/C/D/E | `兒童 學習 APP`, `兒童 英文 APP`, `拍照 解題`, `Photomath`, `Gauth`, `Lingokids` | ≈ 0 | | | |

### 5.2 🇯🇵 Nhật Bản (neo `家庭教師` = 100%) [TT]

| Cụm | Từ khoá | % neo | YoY | 5 năm | Ghi chú |
|---|---|---|---|---|---|
| A | **`個別指導`** | **68%** | **+10%** | +8% | Đỉnh 12/2025 (mùa thi chuyển cấp). Nhu cầu "cá nhân hoá" có thật, nhưng là **người dạy** |
| E | `Duolingo` | 49% | −5% | +173% | Chủ yếu người lớn [SL] |
| D | `スタディサプリ` | 33% | −25% | −50% | App học video (Recruit) |
| B | `勉強アプリ` | 22% | −6% | −7% | Related: `英語 勉強アプリ`, `韓国語 勉強アプリ`, `ITパスポート`, `勉強時間 アプリ`. Người tự học là **học sinh cấp 2 và người lớn**, không phải phụ huynh |
| E | `ペッピーキッズクラブ` | 6,2% | +5% | +41% | Trung tâm tiếng Anh trẻ em (người dạy) |
| A | **`オンライン家庭教師`** | 4,8% | **+26%** | −20% | Related rising: `中学受験 家庭教師`, `おすすめ`, `料金`. Động lực là thi chuyển cấp |
| D | `RISU` | 2,6% | −12% | −27% | Tablet toán thích ứng |
| C | `プログラミング 子供` | 1,5% | −40% | −57% | Hết sóng |
| C | `宿題 AI` | 0,4% | +467% | — | Mới xuất hiện từ 2025, nền rất thấp. Tín hiệu sớm giống `Question AI` ở TW |
| C | `オンライン英会話 子供` | 0,2% | −74% | −97% | |
| A/B/C/D/E | `アダプティブラーニング`, `個別最適化`, `子供 英語 アプリ`, `知育アプリ`, `タブレット学習 小学生`, `ChatGPT 宿題`, `デキタス`, `Photomath`, `ワールドワイドキッズ`, `Lingokids` | ≈ 0 | | | |

### 5.3 🇰🇷 Hàn Quốc (neo `과외` = 100%) [TT]

Cột "Tuổi lệch" là 3 nhóm tuổi có tỷ lệ từ khoá / `과외` cao nhất (Naver chuẩn hoá theo từng nhóm tuổi).

| Cụm | Từ khoá (gộp biến thể) | % neo | YoY | 5 năm | Tuổi lệch | Ghi chú |
|---|---|---|---|---|---|---|
| D | `스픽` (Speak) | 229% | **−46%** | ×2,2 | 30–34, 55–59, 25–29 | **Người lớn** nói tiếng Anh với AI. Đỉnh 01/2024 |
| B | `화상·전화영어` | 173% | −33% | −45% | 30–34, 25–29, 35–39 | Người lớn đi làm |
| E | `구몬` | 154% | −12% | −26% | 30–34, 35–39 | Brand học liệu lớn nhất, đỉnh 01/2026 |
| D | `말해보카` | 143% | −2% | ×3,2 | 30–34, 55–59 | App từ vựng/nói, người lớn |
| D | **`리틀팍스`** | 136% | −22% | −51% | **35–39**, 0–12, 40–44 | **Brand tiếng Anh trẻ em có volume lớn nhất**: phụ huynh tìm, trẻ dùng |
| E | `눈높이` | 118% | −20% | −44% | 35–39, 30–34, 0–12 | |
| C | **`콴다` (QANDA)** | 91% | −57% | −45% | **0–12, 13–18** | App AI giải bài của Hàn. Đỉnh 04/2025 rồi giảm mạnh |
| E | `빨간펜` | 87% | −23% | −40% | 30–34, 35–39 | |
| C | **`똑똑수학탐험대`** | **84%** | −16% | **×3,4** | **0–12**, 35–39, 30–34 | **Toán AI tiểu học miễn phí của Bộ GD**. Đây chính là "초등 AI 수학" mà phụ huynh và trẻ thực sự tìm |
| A | `홈스쿨링` (gồm `엄마표 공부/영어/수학`) | 36% | −39% | −68% | 60+, 30–34, 35–39 | Sóng COVID đã hết |
| A | `맞춤형 학습` | 12% | −50% | −66% | 55–59, 60+ | Không phải phụ huynh |
| D | `호두잉글리시` | 8,6% | −17% | −90% | 0–12, 35–39 | |
| A | `초등 인강` | 7,6% | −20% | −44% | **30–34** | |
| C | `수학 풀이 앱` | 5,3% | −72% | +66% | 0–12 | |
| E | `와이즈캠프` | 4% | −49% | −98% | | Rơi đột ngột sau 2022, chưa rõ nguyên nhân |
| A/B/C | `스마트 학습지`, `유아 학습 앱`, `초등 태블릿`, `초등 학습 앱`, `노리 수학` | ≤ 1% | | | | |

### 5.4 Nhận định từ bộ từ khoá thay thế

1. **Nhu cầu cùng intent có tồn tại, nhưng người dùng gõ bằng ngôn ngữ khác hẳn đề bài** [TT/SL]:

   | Thị trường | Người dùng gõ | Đề bài dùng |
   |---|---|---|
   | TW | **công cụ giải bài** (`數學 解題` 36% `家教`, `Question AI`) và **thiết bị học** (`學習機`) | "AI 家教" |
   | JP | **gia sư/học thêm theo cá nhân** (`個別指導` 68%, `オンライン家庭教師` +26%) | "AI 家庭教師" |
   | KR | **sản phẩm cụ thể**: app nhà nước (`똑똑수학탐험대`), app giải bài (`콴다`), brand học liệu (`구몬`, `눈높이`) | "AI 과외" |

2. **Từ khoá "cá nhân hoá/thích ứng" là ngôn ngữ của ngành, không phải của phụ huynh.** `適性學習`, `個人化學習`, `アダプティブラーニング`, `個別最適化` đều ≈ 0. `맞춤형 학습` có volume, nhưng do người 55+ tìm và đang −50%.
3. **Từ khoá tăng trưởng nằm ở "AI làm bài tập", và người tìm là học sinh.** TW `數學 解題` +37%, `Question AI` đi từ 0 lên. JP `宿題 AI` +467% (nền thấp). Ở KR, sóng này đã lên đỉnh rồi giảm: `콴다` −57%, `수학 풀이 앱` −72%. **[SL]** Có thể ChatGPT/Gemini đã thay thế app giải bài chuyên dụng ở KR, và TW/JP có thể đi theo sau 1–2 năm.
4. **AI miễn phí do nhà nước/nhà trường cung cấp (`똑똑수학탐험대`, `Cool English`, `因材網`, `キュビナ`) chiếm phần lớn nhu cầu "AI cho trẻ".** Đây là lực cản lớn cho một sản phẩm thu phí trực tiếp từ phụ huynh [SL].
5. **App tiếng Anh AI có volume lớn nhưng người dùng là người lớn**: KR `스픽` 229% `과외`, `말해보카` 143%; JP và TW `Duolingo` 45–49%. Nhóm tuổi lệch là 25–34 và 55–59. `Lingokids` = 0 ở cả 3 thị trường. Đây là phần **khớp với tệp người lớn tự học của Migii**. Nhưng `스픽` −46% YoY xác nhận "AI nói chuyện" đang bị ChatGPT/Gemini thay thế (cùng xu hướng JP ở mục 3.2).

---

## 6. Phương pháp và giới hạn

- **Google Trends:**
  - Truy vấn `AI 家教` khớp mọi chuỗi chứa cả "AI" và "家教", không theo thứ tự.
  - Giá trị 0 nghĩa là dưới ngưỡng ẩn danh của Google, không có nghĩa là không ai tìm.
  - Quy đổi chéo bảng theo chuỗi cầu nối. Ví dụ `AI 家庭教師` / `家庭教師` ≈ (0,76/40,71 [brands]) × (13,53/32,11 [brands2]) × (7,80/29,11 [bridge]) ≈ 0,2%. Mỗi khâu đều có sai số làm tròn, nên chỉ dùng để xác định bậc độ lớn.
- **Naver DataLab:**
  - Mỗi nhóm gộp tối đa 20 biến thể.
  - Chỉ số được chuẩn hoá theo tháng cao nhất trong cùng truy vấn.
  - FY = T10 → T9.
  - Dữ liệu 10/2026 chưa đủ tháng nên không đưa vào.
- **Brand không xác minh được:** `AtreGo` (TW) và `Risapoke AI` (JP) không có kết quả trên Exa lẫn Google Trends. Cần nguồn gốc của 2 tên này trước khi theo dõi tiếp.
- **Sửa lại danh sách từ khoá đầu vào:**
  - `AI 英语 과외` đang trộn chữ Hán giản thể với tiếng Hàn. Đã thay bằng `AI 영어 과외`.
  - MilkT thuộc **천재교육 (Chunjae Education)**, không phải "Tymk".
  - MegaStudy chủ yếu là luyện thi THPT/người lớn; brand tiểu học của họ là **엘리하이**.
- **Không có volume tuyệt đối.** Muốn ước tính số lượt tìm/tháng cần Google Keyword Planner hoặc Naver 검색광고 키워드도구 (cần tài khoản quảng cáo).

---

## 7. Đề xuất

| # | Đề xuất | Lý do | Mức ưu tiên |
|---|---|---|---|
| 1 | **Không dùng "AI tutor cho trẻ" làm hướng sản phẩm/marketing ở TW/JP/KR** khi chưa có quyết định chiến lược của BO | Lệch [[STRATEGY_4M_2026-2028]]. Search demand gần 0 và nhóm phụ huynh mục tiêu là nhóm ít tìm "AI" nhất (KR 35–49 tuổi) | [Rec] |
| 2 | Nếu BO vẫn muốn theo dõi phân khúc trẻ em: **dùng bộ từ khoá có volume thật** (đã kiểm chứng ở mục 2–5) thay cho danh sách gốc, kèm 1 từ neo mỗi thị trường. Chi tiết ở bảng dưới | Danh sách gốc toàn từ dưới ngưỡng, theo dõi sẽ chỉ ra số 0 | [Rec] |
| 3 | **Phần khớp với Migii:** người lớn luyện nói với AI (JP `AI 英会話`, KR `AI 영어 회화`) có volume và đối thủ rõ (Speak, Praktika, Cambly AI, ChatGPT). Dùng làm input cho định vị AI Speaking của Migii TOEIC/IELTS (Trục 2) | Cả 2 từ đều **giảm 12–42% từ đỉnh 2024**, và ChatGPT/Gemini đang thay thế. Chỉ "AI nói chuyện" thì không còn là điểm khác biệt. Khớp phát hiện #3 của [[2026-10-19-language-exam-prep-ai-tutor-brand-promise-2027]] | [SL/Rec] |
| 4 | Theo dõi **"AI làm bài tập"** (TW `Question AI`, `數學 解題`; JP `宿題 AI`) như tín hiệu sớm về hành vi học sinh dùng AI | Đang tăng ở TW/JP, trong khi KR đã qua đỉnh. Hữu ích để hiểu kỳ vọng của người học trẻ với AI, nhưng không phải tệp phụ huynh trả tiền | [Hyp] |
| 5 | Ghi nhận tín hiệu **JP `生成AIパスポート`** (thi chứng chỉ AI, rising +499.500%) là một kỳ thi mới có nhu cầu luyện thi | Nằm ngoài danh mục ngôn ngữ, chỉ để tham khảo. Cần BO quyết nếu muốn đánh giá thêm | [Hyp] |

**Bộ từ khoá theo dõi đề xuất (thay danh sách gốc)**

| Thị trường | Từ neo | Intent "AI hỗ trợ học" | Intent "cá nhân hoá" | Brand/sản phẩm đại diện |
|---|---|---|---|---|
| 🇹🇼 TW (Google Trends) | `家教` | `數學 解題`, `AI 數學`, `Question AI` | `線上家教`, `學習 APP`, `學習機` | `因材網`, `PaGamO`, `Cool English` |
| 🇯🇵 JP (Google Trends) | `家庭教師` | `AI 家庭教師`, `宿題 AI`, `AI 英会話` | `個別指導`, `オンライン家庭教師` | `進研ゼミ`, `スマイルゼミ`, `キュビナ` |
| 🇰🇷 KR (Naver DataLab) | `과외` (gộp) | `똑똑수학탐험대`, `콴다`, `AI 튜터` | `초등 인강`, `홈스쿨링` | `엘리하이`, `구몬`, `리틀팍스` |
