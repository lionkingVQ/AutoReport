---
title: Zuoyebang (作业帮) — 5 nhóm tính năng AI và flow người dùng (答疑追问, 全科批改, 作文批改, AI精准练, AI超级老师)
date: 2026-10-29
role: bo
product: chung
method: agent-reach (Jina Reader; Exa bị giới hạn lượt, B站 API chặn) + WebSearch · App Store TQ (id803781859, v14.55.0), 小米应用商店 · bài ra mắt sản phẩm (多知, 腾讯新闻, 中国日报, 环球网/搜狐, 光明网, DoNews, 南方+) · bài trải nghiệm (知乎, 搜狐, 36氪) · Huxiu 7/2026 · bằng sáng chế chấm bài văn (2020)
data: "[[2026-10-28-ai-tutor-trung-quoc-mo-hinh-kinh-doanh]]"
status: Market intelligence. Chưa phải quyết định của BO
---

# Zuoyebang (作业帮): 5 nhóm tính năng AI và flow người dùng

> **Câu hỏi:** 5 nhóm tính năng AI của Zuoyebang chạy theo flow nào? Chúng nối với nhau ra sao, được bán thế nào, và Migii nên lấy gì để làm Error Notebook, Smart Weakness Engine, AI Writing Coach và lộ trình cá nhân?
>
> Báo cáo này đi sâu từ [[2026-10-28-ai-tutor-trung-quoc-mo-hinh-kinh-doanh]] (mục 4, Zuoyebang). Phần mô hình kinh doanh đã có ở đó và không nhắc lại.

> **⚠️ Liên hệ chiến lược:** Zuoyebang là K-12, người trả tiền là phụ huynh, và 3/5 tính năng nằm trên **máy học**. Theo [[STRATEGY_4M_2026-2028]] (100% B2C app, người học trưởng thành), phần cứng, kiểm soát của phụ huynh và nội dung theo trường **nằm ngoài phạm vi**. Báo cáo chỉ lấy **logic sản phẩm**: chẩn đoán, lọc phần đã nắm, truy nguyên nhân sai, kế hoạch tự điều chỉnh, chấm theo rubric.

**Quy ước:**
- **[TT]**: đọc trực tiếp từ nguồn (mô tả trên store, bài báo, đánh giá người dùng).
- **[QC]**: tuyên bố trong bài PR hoặc bài ra mắt của Zuoyebang, chưa được kiểm chứng độc lập. Ví dụ: "hiệu quả học tăng 42%", "trúng 92% dạng đề thi vào cấp 3".
- **[SL]**: suy luận của người viết.

**Giới hạn:** Người viết **không dùng thử trực tiếp** app hay máy học. Flow dưới đây được dựng lại từ mô tả trên store, bài ra mắt và bài trải nghiệm. Thứ tự màn hình và nhãn nút có thể khác bản thật. Nhiều bài "trải nghiệm thực tế" trên 搜狐/知乎 có giọng giống bài quảng cáo, nên chỉ dùng làm nguồn mô tả flow, không dùng làm bằng chứng về hiệu quả.

---

## TL;DR

1. **App và máy học là hai sản phẩm khác nhau.** App 作业帮 (miễn phí + VIP ¥19/tháng) có 答疑 + hỏi tiếp, chấm toàn môn, chấm bài văn và 错题本. **AI精准练** và **AI超级老师** chỉ có trên **máy học**. App đóng vai phễu, đồng thời cung cấp dữ liệu học tập cho máy: máy học có thể nhập dữ liệu khoảng 6 tháng gần nhất từ app để chẩn đoán [TT].
2. **5 tính năng là 5 trạm trên cùng một vòng dữ liệu**, không phải 5 tính năng rời: **chấm bài → câu sai vào 错题本 → chẩn đoán điểm yếu → luyện chính xác → kế hoạch 1–2 tuần → chấm bài**. Giá trị nằm ở chỗ dữ liệu sai chảy liên tục qua các trạm, không nằm ở chất lượng riêng của từng tính năng [SL].
3. **Trọng tâm năm 2026 đã chuyển từ "biết sai ở đâu" sang "vì sao sai".** Bản 2025 lọc phần đã nắm và đẩy câu chưa làm. Bản 2026 (超级精准学) chạy 3 bước 错因诊断 → 错因定位 → 错因清零, và **truy ngược về kiến thức tiền đề** bị hổng [TT/QC].
4. **Kế hoạch học là kế hoạch ngắn (1–2 tuần), sửa lại mỗi ngày**, không phải lộ trình cố định vài tháng. Kế hoạch đi kèm cơ chế giữ nhịp: nhắc cả học sinh và phụ huynh, sao thưởng hằng ngày, chứng nhận khi xong một giai đoạn [TT].
5. **"Hỏi tiếp" không còn là lợi thế.** Huxiu (7/2026) cho rằng chính khả năng giảng từng bước và cho hỏi tiếp của Doubao/DeepSeek đã kéo app 作业帮 từ #2 xuống #6 nhóm Giáo dục miễn phí trên App Store. Zuoyebang phản ứng bằng cách đưa "hỏi tiếp" vào **máy học** (dùng giọng nói, hỏi lại để gợi mở, hỏi được ở mọi màn hình), nơi LLM chung không có mặt [TT/SL].
6. **Bài học cho Migii:** đưa logic "lọc phần đã nắm + truy nguyên nhân sai về điểm ngữ pháp/từ vựng tiền đề" vào **Error Notebook**. Neo kế hoạch ngắn hạn vào **ngày thi** (NSM exam-readiness). Chấm bài viết theo rubric chính thức cho **TOPIK 쓰기 và HSK 书写**. Không bán "giải bài" vì phần này LLM đã làm miễn phí (chi tiết ở mục 8).

---

## 1. Bản đồ: tính năng nào nằm ở đâu

| Nhóm tính năng | App 作业帮 (điện thoại) | Máy học AI (P50 / T60 / X70 Ultra / Z100) | Ghi chú |
|---|---|---|---|
| **AI 答疑 + hỏi tiếp** | ✅ Chụp 1 câu, cả trang hoặc bài văn → lời giải → "智能追问薄弱点" + gợi ý kiến thức liên quan [TT, App Store] | ✅ Đối thoại bằng giọng nói, hỏi lại để gợi mở; từ 7/2026 có **"随时问"** hỏi được ở mọi màn hình [TT] | App: giảng giải bằng video và hỏi đáp với người là quyền lợi VIP |
| **Chấm toàn môn (全科批改)** | ✅ "AI秒批": chấm bài tập, toán nhẩm, bài văn [TT] | ✅ Chấm 1 trang hoặc nhiều trang; từ 2026 có thêm "拍试卷快诊" (chụp cả đề để chẩn đoán nhanh) [TT] | Đây là đầu vào dữ liệu chính của cả hệ thống |
| **Chấm bài văn (作文批改)** | ✅ Tiểu học và THCS; đánh giá 6 chiều, nhận xét, sửa câu, bình câu hay, gợi ý ý, nhuận sắc [TT] | ✅ Văn Trung + văn Anh (chọn vùng để chấm) [TT] | App có thêm "AI写作" viết hộ (mâu thuẫn với mục đích chấm) |
| **AI精准练** | ❌ (app chỉ có "AI校内同步" gợi ý bài theo chương và 错题本 luyện câu tương tự) | ✅ Một trong "十大金牌练习" (10 nhóm luyện tập); có 3 mức khó [TT] | Đi cùng "AI通关练" (luyện qua màn) |
| **AI超级老师** | ❌ | ✅ Ra mắt 7/2025 (P50), nâng cấp 7–8/2026 (Z100, X70 Ultra, 口袋AI老师) [TT] | Tính năng chủ lực để bán máy |

**Nhận xét [SL]:** Zuoyebang cố tình để app ở mức "công cụ + VIP rẻ" và đưa phần **cá nhân hoá sâu** (chẩn đoán, kế hoạch, luyện chính xác) lên máy học giá 2.000–4.000 RMB. Lý do là ở app, các tính năng này cạnh tranh trực tiếp với LLM miễn phí. Trên máy học, chúng lại là lý do để phụ huynh trả tiền cho phần cứng.

---

## 2. AI 答疑 + hỏi tiếp (追问)

### 2.1 Flow trên app
```
Chụp ảnh (1 câu / cả trang / bài văn)
  → OCR + tìm trong kho 1,9 tỷ câu (App Store ghi "19亿题库"; máy học: 24亿 năm 2025, 31亿 năm 2026)
  → Đáp án + lời giải theo bước, có thể nhiều cách giải
  → [Hỏi tiếp] AI hỏi vào chỗ yếu ("智能追问薄弱点") + gợi ý kiến thức liên quan
  → Video giảng câu gốc / câu tương tự (độ phủ video 93%)  ← thường bị khoá VIP
  → (VIP) Hỏi đáp với người: "VIP专属问答特权"
```
[TT: mô tả App Store, 小米应用商店]

### 2.2 Flow trên máy học (bản 2025–2026)
```
Học sinh chỉ tay vào câu / chụp ảnh / hỏi bằng giọng nói
  → AI KHÔNG đưa đáp án ngay; hỏi lại theo kiểu Socratic:
      "Đề bài cho em biết những gì?" → "Thử áp công thức … xem"
  → Giảng theo bước (có hình động cho hình học)
  → Video giảng điểm kiến thức → luyện câu tương tự
  → Ghi vào hồ sơ học tập (dùng cho 精准练 và 超级老师)
```
[TT: bài trải nghiệm T60 trên 搜狐; bài ra mắt Z100 trên 光明网]

- **"随时问" (7/2026):** gọi AI超级老师 khi đang làm bài tập, đọc, viết, xem bài giảng, thậm chí khi đang mở **app bên thứ ba** cài từ kho ứng dụng [TT]. Nói cách khác, AI là một lớp phủ trên toàn bộ hệ điều hành của máy, không gắn với một màn hình cụ thể.
- **"口袋AI老师" (8/2026):** thiết bị nhỏ để nghe và hỏi khi ra ngoài, đồng bộ dữ liệu học tập và nhiệm vụ với máy học [TT].

### 2.3 Cách thu tiền và điểm gây khó chịu
- VIP liên tục tháng **¥19**, tháng lẻ ¥25, có gói quý và gói năm; **¥1 cho một video giảng**; "学币" (xu học) mua lẻ ¥1–28 [TT, App Store].
- Đánh giá trên App Store: *"Mua thẻ năm 300 tệ mà mỗi tháng chỉ được hỏi 2 câu, hỏi thêm phải trả tiền"*; *"Đang xem tới đoạn quan trọng thì bắt mở VIP"* [TT]. **Paywall đặt giữa đoạn giảng và hạn mức hỏi đáp không ghi rõ là nguồn khó chịu lớn nhất** [SL].

---

## 3. Chấm toàn môn (全科批改)

### 3.1 Flow
```
Chụp 1 trang / nhiều trang bài đã làm (hoặc chọn ảnh từ thư viện)
  → OCR chữ viết tay + so với kho đề / model chấm
  → Trả kết quả trong "vài giây": tô đỏ câu sai
  → Mỗi câu sai: lời giải + video câu gốc (原题精讲) + câu tương tự
  → Câu sai tự vào 错题本 (sổ câu sai), gắn nhãn kiến thức
  → Dữ liệu chuyển sang 精准学 / 精准练 trên máy học
```
[TT: App Store, 36氪 (4/2026), 知乎 (2023)]

- **Môn được chấm:** toán nhẩm, bài tập toán, Trung, Anh, Lý, Hoá… của tiểu học, THCS, THPT [TT].
- **Quy mô:** 140 triệu lượt chấm bằng AI trên máy học năm 2024 [TT, đã có trong báo cáo 28/10].
- **Điểm yếu được ghi nhận** [TT]:
  - Chữ viết quá ẩu thì OCR nhận sai (36氪).
  - Chấm toán nhẩm và bài toán có lời văn khá chính xác; chấm tiếng Anh thỉnh thoảng sai (知乎, đánh giá X58).
  - Gợi ý câu tương tự có lúc **đẩy nhầm sang môn khác** (知乎, X58).
  - Phụ huynh phản ánh "chấm chính xác" như quảng cáo khác thực tế (Huxiu).

**Nhận xét [SL]:** Chấm bài là **cửa nạp dữ liệu sai miễn phí và tần suất cao nhất**. Người dùng tự mang dữ liệu đến (chụp bài làm ở trường), Zuoyebang không phải tự sinh đề để biết học sinh yếu gì. Mọi tầng cá nhân hoá phía sau đều chạy trên dữ liệu này.

---

## 4. Chấm bài văn (作文批改)

### 4.1 Flow
```
Chọn khối lớp / thể loại / bài văn theo đơn vị SGK  ← rubric chọn theo đây
  → Chụp bài văn viết tay
  → OCR + loại nhiễu quanh chữ viết
  → Đánh giá 6 chiều + điểm
  → Nhận xét toàn bài
  → Sửa từng câu (lỗi chữ, ngữ pháp)
  → Bình câu hay (佳句赏析)
  → Gợi ý cách triển khai ý (思路点拨)
  → Nhuận sắc toàn bài (全文润色) → bản viết lại
```
[TT: App Store; bằng sáng chế 2020 của 小船出海 (công ty liên kết của Zuoyebang)]

- **6 chiều đánh giá:** App Store không ghi tên. Bằng sáng chế 2020 chấm theo **ngôn ngữ, nội dung, chủ đề, chọn chất liệu, bố cục, tu từ**. Bằng sáng chế còn mô tả bước nhận diện **biện pháp tu từ, câu hay, trích dẫn thơ/thành ngữ** [TT bằng sáng chế; SL rằng 6 chiều trên app là 6 chiều này].
- **Rubric gắn với nội dung học** (khối lớp × thể loại × đơn vị bài) chứ không dùng một thang chung [TT]. Đây là chi tiết đáng chú ý nhất.
- **Văn Anh:** chọn vùng để chấm, nhưng báo cáo viết khá sơ sài; đánh giá trên 知乎 xếp sau 学而思 về khoản này [TT].
- **Mâu thuẫn trong cùng một sản phẩm:** app vừa có "AI写作" (viết cả bài, viết mở bài/kết bài) vừa có chấm bài văn. Đánh giá App Store phàn nàn khu "作文圈" (cộng đồng bài văn) đầy bài do AI viết và bài đạo văn [TT].

---

## 5. AI精准练 (luyện tập chính xác)

### 5.1 Bản 2025 (P50, 7/2025)
```
Chẩn đoán năng lực (bài test đầu vào khoảng 5+ câu
                   + dữ liệu chấm bài + dữ liệu nhập từ app ~6 tháng)
  → Đối chiếu với knowledge graph theo chương trình mới
  → TỰ ĐỘNG LỌC các điểm kiến thức đã nắm và câu hỏi gắn với chúng
  → ĐẨY: câu trọng tâm chưa làm + câu hay xuất hiện + câu vừa sức
  → Làm bài → sai thì xem video giảng → câu biến thể
  → Câu sai vào 错题本 (gắn mức nắm: chưa hiểu / hiểu sơ / hiểu hẳn)
  → Cập nhật lại bản đồ kiến thức → vòng sau
```
[TT: 多知, 中国日报, 知乎 (đánh giá X58 và trải nghiệm 20 ngày), 搜狐 (X70 Ultra)]

- **3 mức khó:** cơ bản, nâng cao, vượt khó [TT].
- **Mỗi lỗi sai thường đi kèm 5–10 câu biến thể**, mỗi câu có video khoảng 3 phút [TT, 搜狐 X70 Ultra; nguồn có màu quảng cáo].
- **Bài test đầu vào ngắn:** Zuoyebang dùng khoảng 5+ câu, iFlytek khoảng 15, 学而思 10–12 [TT, 知乎]. Nhờ vậy học sinh bắt đầu nhanh, nhưng đánh giá này cho rằng **chẩn đoán kém chính xác hơn** iFlytek. Năm 2025, AI精准学 trên X58 **chỉ có môn toán** [TT].

### 5.2 Bản 2026 (超级精准学, 7–8/2026)
```
错因诊断 (chẩn đoán nguyên nhân sai)
  → 错因定位 (định vị nguyên nhân: 3 cấp, tới từng ô điền / từng bước làm bị mất điểm)
  → 错因追根溯源 (truy ngược về kiến thức TIỀN ĐỀ bị hổng)
  → 1对1 giảng lại điểm tiền đề
  → 错因清零 (luyện đến khi hết lỗi)
```
[TT: DoNews, 光明网 — bài ra mắt; "độ chính xác chẩn đoán cao nhất ngành" là QC]

- **"认知地图" (bản đồ nhận thức):** không chỉ chỉ ra *chỗ nào chưa biết* mà còn *vì sao chưa biết*. Có 3 loại nguyên nhân: **khái niệm còn mơ hồ / gặp dạng bài lạ / thói quen tính toán gây mất điểm** [TT, 环球网].
- **Bản địa hoá:** có "本地精准练" và "本地易错题" theo đề của **369 thành phố cấp địa khu** [TT/QC].

**Nhận xét [SL]:** Nâng cấp quan trọng nhất là từ *"bạn sai câu này → làm thêm câu giống vậy"* lên *"bạn sai câu này **vì** hổng điểm X ở lớp dưới → học lại X"*. Muốn làm được, mỗi câu trong kho đề phải được gắn nhãn tới **từng bước giải** và knowledge graph phải có **quan hệ tiền đề**. Phần khó và tốn kém là gắn nhãn dữ liệu, không phải model.

---

## 6. AI超级老师 (siêu giáo viên AI)

### 6.1 Diễn tiến theo thời gian
| Thời điểm | Phiên bản | Thêm gì |
|---|---|---|
| 4/2023 | "AI老师1对1" (máy học thế hệ 1) | Đánh giá đầu vào từ 3 nguồn: **lịch sử học tập**, **chụp bài tập hoặc đề không có sẵn trong hệ thống**, **bài test đầu vào** → lập mục tiêu và thời khoá biểu cá nhân → nhắc cả học sinh lẫn phụ huynh → **sao thưởng hằng ngày, chứng nhận khi xong giai đoạn** [TT] |
| 7/2025 | "AI超级老师" (P50) | Giao tiếp bằng giọng nói, đa phương thức; **kế hoạch 1–2 tuần, sửa lại theo mức hoàn thành mỗi ngày**; điều phối tài nguyên trên toàn máy. Lý do làm (theo Zuoyebang, sau hơn 3.000 lần khảo sát): không tìm ra điểm yếu, muốn tiến bộ nhưng không biết dạy, tài nguyên quá nhiều không biết dùng [TT] |
| 7/2026 | Z100 | "**随时问**" (hỏi ở mọi màn hình); "**同步领学**" (dẫn học theo bài trên lớp); "**作业托管**" (phụ huynh giao bài từ xa, AI kèm làm bài và giải đáp); 超级精准学 chẩn đoán 1-1 + 3 cấp nguyên nhân sai [TT] |
| 8/2026 | Ra mắt sản phẩm cao cấp (Z100, X70 Ultra) | Nhân vật ảo giống người thật (biểu cảm, giọng, cảm xúc); **chủ động hỏi lại**; "**AI王牌密训**" (lộ trình 1-1 **cập nhật mỗi tuần** theo giai đoạn học); phòng thí nghiệm Lý–Hoá AI; 口袋AI老师 [TT]. Các tuyên bố "hiệu quả học tăng hơn 42%", "đỗ kỳ thi giáo viên giả lập 13 môn", "đạt trình độ giáo viên đặc cấp" là QC (Viện CAICT cấp chứng nhận, không có báo cáo gốc công khai) |

### 6.2 Flow vòng lặp hằng ngày (dựng lại)
```mermaid
flowchart TD
    A[Chẩn đoán đầu vào<br/>lịch sử app + chụp bài/đề + test ngắn] --> B[Bản đồ nhận thức<br/>chỗ chưa biết + vì sao chưa biết]
    B --> C[Kế hoạch 1–2 tuần<br/>bám tiến độ trên lớp + điểm yếu cá nhân + trọng tâm khối lớp]
    C --> D[Nhiệm vụ hôm nay<br/>bài giảng ngắn 10–20 phút + 精准练 + ôn câu sai]
    D --> E[Học sinh làm bài<br/>kẹt thì hỏi 随时问, AI hỏi lại để gợi mở]
    E --> F[Chấm + phân tích nguyên nhân sai]
    F --> G{Hoàn thành?}
    G -- Có --> H[Sao thưởng / chứng nhận giai đoạn<br/>báo cáo cho phụ huynh]
    G -- Chưa / sai nhiều --> I[Điều chỉnh kế hoạch ngày mai]
    H --> I
    I --> D
    F --> B
```
[SL: dựng lại từ 中国日报 2023, 多知/环球网 2025, 光明网/DoNews 2026]

### 6.3 Điểm thiết kế đáng chú ý
- **Kế hoạch ngắn và tự sửa:** chu kỳ 1–2 tuần, sửa mỗi ngày; lộ trình khoá học cập nhật mỗi tuần. Zuoyebang không hứa một lộ trình dài, vì lộ trình dài dễ vỡ khi học sinh bỏ một ngày [SL].
- **Kế hoạch đi theo 2 trục:** (1) tiến độ trên lớp (bên ngoài quyết định) và (2) điểm yếu cá nhân [TT]. Với Migii, trục (1) tương ứng **ngày thi và cấu trúc đề**.
- **Có 2 người nhận thông tin:** học sinh làm, phụ huynh nhận báo cáo và giao bài. Với người lớn tự học, "phụ huynh" có thể thay bằng **chính người học ở vai trò người lập kế hoạch**, hoặc bạn học/nhóm học (Study Squad trong chiến lược HSK) [SL].
- **Hỏi lại thay vì đưa đáp án:** dùng để phân biệt với LLM chung (đưa đáp án ngay) và để thuyết phục phụ huynh rằng "con không chép đáp án" [SL].

---

## 7. Năm tính năng nối thành một vòng dữ liệu

```mermaid
flowchart LR
    APP[App 作业帮<br/>chụp câu hỏi / chấm bài<br/>MAU ~99 triệu, 9/2025] -- dữ liệu ~6 tháng --> DX
    HW1[Chấm bài trên máy<br/>1 trang / nhiều trang / chụp đề] --> CT[错题本<br/>gắn nhãn kiến thức + mức nắm]
    APP --> CT
    CT --> DX[Chẩn đoán<br/>bản đồ nhận thức + nguyên nhân sai]
    DX --> PL[AI超级老师<br/>kế hoạch 1–2 tuần]
    PL --> PR[AI精准练 / 通关练<br/>lọc phần đã nắm, đẩy câu chưa làm]
    PR --> QA[答疑 + 随时问<br/>hỏi lại, video, câu biến thể]
    QA --> CT
    PR --> CT
```

| Trạm | Đầu vào | Đầu ra | Ai trả tiền |
|---|---|---|---|
| 答疑 / hỏi tiếp | Câu hỏi học sinh chụp | Lời giải, câu tương tự, **tín hiệu điểm yếu** | Miễn phí → VIP ¥19/tháng, ¥1/video |
| Chấm toàn môn | Bài làm thật ở trường | Câu sai có nhãn → 错题本 | Miễn phí (phễu) |
| Chấm bài văn | Bài văn viết tay | Điểm 6 chiều + bản sửa | Miễn phí hoặc VIP (app); có sẵn trong máy học |
| AI精准练 | 错题本 + bản đồ kiến thức | Chuỗi câu được cá nhân hoá | Có sẵn trong máy học |
| AI超级老师 | Toàn bộ dữ liệu trên | Kế hoạch + nhiệm vụ ngày + báo cáo cho phụ huynh | **Máy học 2.000–4.000 RMB** + khoá học bán thêm |

**Nhận xét [SL]:** Ba trạm miễn phí hoặc giá rẻ (答疑, chấm bài, chấm văn) **gom dữ liệu**. Hai trạm trả phí (精准练, 超级老师) **dùng dữ liệu đó**. Lợi thế của Zuoyebang không nằm ở model riêng (họ ghép model riêng với DeepSeek) mà ở **dữ liệu sai thực tế từ khoảng 99 triệu MAU của app, đã gắn nhãn theo kiến thức**.

---

## 8. Bài học cho Migii

### 8.1 Đối chiếu với kế hoạch đã duyệt

| Kế hoạch Migii (đã duyệt) | Tương đương ở Zuoyebang | Nên lấy | Không nên lấy |
|---|---|---|---|
| **Error Notebook** — SRS từ vựng/ngữ pháp sai (Trục 0, Q2–Q3/2026) | 错题本 + AI精准练 | (a) Câu sai **tự vào sổ**, không bắt người học bấm lưu. (b) Gắn **mức nắm 3 bậc** cho mỗi lỗi. (c) **Lọc điểm đã nắm** khỏi phiên ôn. (d) Mỗi lỗi đẩy **câu biến thể cùng điểm ngữ pháp/từ vựng**, không lặp lại đúng câu cũ | In sổ câu sai ra giấy, phần cứng |
| **HSK Smart Weakness Engine** (Q3/2026) | 超级精准学 (truy nguyên nhân sai) | **Truy về kiến thức tiền đề**: ví dụ sai câu đọc hiểu N2 vì không biết mẫu ngữ pháp N3 → đẩy bài học mẫu N3 đó. Muốn vậy, kho đề phải gắn nhãn *từng câu → điểm ngữ pháp/từ vựng → điểm tiền đề* | Tự huấn luyện model; độ sâu "tới từng ô điền" ngay từ đầu |
| **Daily Mission / Daily Quest** (3 nhiệm vụ/ngày) | Nhiệm vụ ngày trong kế hoạch 超级老师 + sao thưởng | Nhiệm vụ ngày **lấy từ kế hoạch** (không chọn ngẫu nhiên). **Sửa lại hằng ngày** theo mức hoàn thành hôm trước. Có "chứng nhận giai đoạn" sau mỗi 1–2 tuần | Báo cáo cho phụ huynh, kiểm soát thời gian dùng máy |
| **HSK Max: Gia sư AI + lộ trình cá nhân** ($8,99/tháng) | AI超级老师 + AI王牌密训 (cập nhật mỗi tuần) | Kế hoạch **neo vào ngày thi** (JLPT tháng 7/12, TOPIK, HSK) và chia thành **các chặng 1–2 tuần**, mỗi chặng có mục tiêu điểm theo kỹ năng. Đây là cách cụ thể hoá NSM exam-readiness | Nhân vật ảo giống người thật (đắt, chưa chứng minh được hiệu quả) |
| **HSK AI Writing Coach** (Q3/2026) | 作文批改 | **Rubric chọn theo cấp độ × dạng đề × tiêu chí chấm chính thức**. Đầu ra theo thứ tự: điểm theo tiêu chí → sửa từng câu → câu hay/mẫu nên dùng → gợi ý ý → bản viết lại. Áp dụng cho **TOPIK II 쓰기 (câu 51–54)** và **HSK 书写**. JLPT không thi viết | Tính năng "AI viết hộ" trong cùng app (làm hỏng mục đích chấm, dễ bị lạm dụng) |
| **Ôn: mock test + AI score prediction** (đã có) | Chẩn đoán đầu vào + 拍试卷快诊 | **Khởi động chẩn đoán bằng dữ liệu có sẵn**: Zuoyebang nhập dữ liệu ~6 tháng từ app. Migii đã có lịch sử mock test và đề, nên có thể bỏ qua bài test đầu vào dài với người dùng cũ. Người mới: test ngắn 5–10 câu, chấp nhận độ chính xác thấp rồi tự hiệu chỉnh dần | — |

### 8.2 Ba nguyên tắc thiết kế nên lấy
1. **Thu dữ liệu ở bước miễn phí, dùng dữ liệu ở bước trả phí.** Ví dụ ở Migii: làm đề miễn phí → câu sai tự vào Error Notebook (miễn phí xem). **Phân tích nguyên nhân + lộ trình khắc phục** là Premium. Cách này khớp với gợi ý ở báo cáo 28/10: "định vị Error Notebook là lý do nâng cấp Premium" [SL].
2. **Kế hoạch ngắn, sửa liên tục.** Kế hoạch 1–2 tuần sửa hằng ngày chịu được việc người học bỏ ngày tốt hơn lộ trình 3 tháng. Đây cũng là điều kiện để Daily Mission có nội dung thật, giúp đạt mục tiêu D30 ≥ 2,5% và DAU/MAU ≥ 10% [SL].
3. **Bán "vì sao sai và học gì tiếp", không bán "đáp án".** "Giải thích câu này" đã là tính năng miễn phí của LLM chung. Phần LLM chung chưa làm được là **dữ liệu sai của chính người học + nhãn kiến thức theo cấu trúc đề JLPT/TOPIK/HSK + ngày thi** [SL].

### 8.3 Cảnh báo
- **⚠️ Paywall gây khó chịu:** chặn giữa đoạn giảng và hạn mức hỏi không rõ ("thẻ năm mà mỗi tháng chỉ hỏi được 2 câu") là nguồn đánh giá 1 sao của Zuoyebang. Nếu Migii giới hạn số lượt chấm bằng AI hoặc số lượt hỏi gia sư AI, **phải hiện rõ hạn mức trước khi mua** và hiện số lượt còn lại [SL].
- **⚠️ Không quảng cáo độ chính xác khi chưa đo được.** Zuoyebang bị phụ huynh phản ánh "chấm chính xác" khác thực tế. Với AI chấm 쓰기/书写, nên công bố **độ lệch so với giám khảo người** trên một bộ mẫu trước khi dùng con số trong marketing [SL].
- **⚠️ Câu biến thể do AI sinh cần người duyệt.** Lỗi gợi ý câu tương tự sai môn và vụ đề vật lý "nhảy lầu" (báo cáo 28/10) cho thấy kho đề lớn mà không kiểm duyệt là rủi ro thương hiệu [TT/SL].
- **⚠️ Ngoài phạm vi, không theo:** phần cứng, báo cáo và kiểm soát cho phụ huynh, nhân vật ảo, bản địa hoá theo thành phố, khoá học có giáo viên đứng lớp. Tất cả xung đột với "100% B2C app" và cơ cấu chi phí trong [[STRATEGY_4M_2026-2028]].

### 8.4 Việc nên làm tiếp (để BO cân nhắc)
1. **Kiểm tra dữ liệu (Product):** kho đề Migii (JLPT trước, vì có doanh thu lớn nhất) đã gắn nhãn câu → điểm ngữ pháp/từ vựng chưa? Đã có quan hệ tiền đề giữa các điểm chưa? Đây là điều kiện để làm "truy nguyên nhân sai". Nếu chưa có, đây là việc đầu tiên trước khi làm Smart Weakness Engine.
2. **Viết lại spec Error Notebook** theo 4 điểm (a)–(d) ở mục 8.1 trước khi bước vào phần Q3.
3. **Thử nghiệm kế hoạch theo chặng 1–2 tuần neo vào ngày thi** trong HSK Depth Pilot, đo D30 so với nhóm Daily Quest ngẫu nhiên.
4. **Dùng thử trực tiếp** app 作业帮 (cần tài khoản TQ) để xác nhận flow ở mục 2–4. Báo cáo này chưa làm được bước đó.

---

## 9. Khoảng trống dữ liệu

| Không tìm thấy / chưa xác minh | Lý do |
|---|---|
| Tên chính xác 6 chiều chấm văn trên app hiện tại | Store không ghi; chỉ có bằng sáng chế 2020 |
| Thuật toán "lọc phần đã nắm" (ngưỡng nào thì coi là đã nắm, có dùng SRS không) | Không có tài liệu kỹ thuật công khai |
| Giá bán Z100, X70 Ultra, 口袋AI老师 | Bài ra mắt không ghi giá |
| Tỷ lệ dùng thật của AI超级老师 / 精准练 | Chỉ có câu "nhu cầu mạnh", "mức dùng hằng ngày cao nhất" (QC) |
| Báo cáo gốc của CAICT về "hiệu quả tăng 42%" | Chỉ thấy trích dẫn lại trong bài PR |
| App có dùng DeepSeek trong 答疑 không | Mới xác nhận được trên máy học ("小帮", đầu 2025); với app chưa có nguồn trực tiếp |
| Video demo flow thật (B站, 小红书) | B站 search API chặn bot; 小红书 chưa có backend agent-reach |

---

## Nguồn

**Mô tả sản phẩm và giá**
- [App Store TQ — 作业帮 (id803781859)](https://apps.apple.com/cn/app/id803781859) · [小米应用商店 — 作业帮 v14.55.0](https://app.mi.com/details?id=com.baidu.homework)

**Bài ra mắt sản phẩm (PR)**
- 2023: [中国日报 4/2023 — AI老师1对1](http://cn.chinadaily.com.cn/a/202304/27/WS644a0665a310537989371ec3.html)
- 2025: [多知 7/2025 — P50 và AI超级老师](http://www.duozhi.com/industry/insight/2025071617459.shtml) · [腾讯新闻 7/2025](https://news.qq.com/rain/a/20250717A090I300) · [中国日报 7/2025](https://cn.chinadaily.com.cn/a/202507/21/WS687dfbeda310028a84abef19.html) · [环球网/搜狐 — 认知地图](https://www.sohu.com/a/916064375_99900743)
- 2026: [光明网 7/2026 — Z100, 随时问, 超级精准学](https://jyj.gmw.cn/2026-07/13/content_38883432.htm) · [DoNews 8/2026 — AI超级老师, 王牌密训, 口袋AI老师](https://www.donews.com/news/detail/1/6673260.html) · [南方+/搜狐 8/2026](https://m.sohu.com/a/1064374082_100116740) · [新浪财经 8/2026](https://finance.sina.com.cn/tech/2026-08-17/doc-ininqxuv7870322.shtml) · [中新网 8/2026](https://www.chinanews.com.cn/cj/2026/08-18/10679412.shtml)

**Bài trải nghiệm (có thể là bài quảng cáo)**
- 知乎: [So sánh 3 máy học (X58, 2025)](https://zhuanlan.zhihu.com/p/1943456478565478567) · [Trải nghiệm 20 ngày](https://zhuanlan.zhihu.com/p/625166273) · [Mở hộp + trải nghiệm](https://zhuanlan.zhihu.com/p/633149807)
- 搜狐: [T60](https://www.sohu.com/a/1054546052_122645258) · [Đánh giá chuyên sâu 2026](https://www.sohu.com/a/1083691215_122645060) · [2 tháng dùng](https://www.sohu.com/a/1086599819_122645258) · [X70 Ultra vs 小猿 T6](https://www.sohu.com/a/1091943151_122471764)
- [36氪 4/2026 — 1 tuần dùng app](https://ai.36kr.com/note-detail/3568010593719891)

**Phân tích và bối cảnh**
- [Huxiu 7/2026 — 作业帮掉队](https://www.huxiu.com/article/4871959.html) · [搜狐 2020 — bằng sáng chế chấm bài văn](https://www.sohu.com/a/423412326_120388781)

**Liên quan trong vault**
- [[2026-10-28-ai-tutor-trung-quoc-mo-hinh-kinh-doanh]] · [[2026-10-29-fenbi-lich-su-chien-luoc-canh-tranh]] · [[2026-10-26-gauth-knowunity-id-ph]] · [[STRATEGY_4M_2026-2028]] · [[migii-hsk-strategy-2026]]
