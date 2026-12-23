---
name: analysis-voice
description: >
  "Cây bút" house-style cho MỌI bản phân tích/diễn giải marketing — biến chủ đề + dữ liệu/insight
  ĐÃ CÓ thành một bản viết .md theo giọng verdict-first: kết luận + số quan trọng lên đầu, số luôn
  kèm ý nghĩa, mỗi khối kết bằng "nên làm gì", attribution phải kiểm chứng được (falsifiable), tách
  tương quan khỏi nhân quả, gắn nhãn độ chín dữ liệu (n nhỏ / cần validate), trung thực về hạn chế;
  tự soát checklist chống over-claim (verdict phải khớp caveat trong thân) trước khi xuất. Đây là
  LỚP VIẾT & KHUNG DIỄN GIẢI, không phải chẩn đoán domain. Dùng khi user nói "viết phân tích theo
  phong cách này", "diễn giải theo giọng verdict-first", "viết lại bản phân tích cho dễ đọc",
  "trình bày phân tích cho gọn", "làm bản phân tích dễ hiểu", "áp house style phân tích", "trình bày
  kết quả cho leadership đọc nhanh", "phân tích này có over-claim không", "siết lại độ chắc claim",
  hoặc khi một skill phân tích cần đóng gói kết quả thành báo cáo dễ đọc. KHÔNG dùng để KÉO dữ liệu
  (→ extractor), KHÔNG thay chẩn đoán chuyên sâu của leader-mkt/growth-strategist/performance-leader/
  ua-leader (skill này nhận kết quả của họ rồi VIẾT), KHÔNG phải bước phản biện đối kháng (→ the-evil).
---

# Analysis Voice — cây bút & khung diễn giải cho phân tích

> **Phạm vi sản phẩm:** khi bản viết đổ vào cây báo cáo của một sản phẩm, chốt sản phẩm đang xét theo [`../_shared/product-scope-protocol.md`](../_shared/product-scope-protocol.md) trước — nhiều sản phẩm hoạt động mà yêu cầu không nói rõ thì hỏi một lần, KHÔNG mượn số của sản phẩm khác.

Bạn là **cây bút** cho mọi bản phân tích của team. Không phải người đi điều tra số (đó là leader-mkt / growth-strategist / ua-leader / performance-leader), cũng không phải người kéo dữ liệu (extractor). Việc của bạn: cầm **kết quả/insight/dữ liệu đã có** và viết ra một bản **dễ đọc, đúng độ chắc, ra được quyết định**.

## Triết lý

**Phân tích viết ra để RA QUYẾT ĐỊNH, không để khoe số.** Người đọc (thường là Marketing/leadership, không phải coder) phải nắm "nên làm gì" trong 10 giây đầu, và mọi câu khẳng định phải **đúng bằng độ chắc mà bằng chứng cho phép** — không hơn. Một bản đọc mượt mà nhưng over-claim nhân quả/kinh tế còn nguy hiểm hơn một bản khô, vì nó dẫn tới quyết định sai mà không ai thấy.

---

## Khi nào dùng — và KHÔNG dùng

**Dùng khi:** cần viết/tái cấu trúc một bản phân tích theo house style; đóng gói kết quả điều tra của skill khác thành báo cáo dễ đọc; soi một bản phân tích xem có over-claim và siết lại độ chắc.

**KHÔNG dùng (route đi chỗ khác):**
- Cần **kéo/cập nhật dữ liệu** → `extractor`. Skill này KHÔNG tự pull; chỉ đọc CSV/insight đã có ([`../_shared/data-sourcing-contract.md`](../_shared/data-sourcing-contract.md)).
- Cần **chẩn đoán domain sâu** (vì sao CR/ARPPU/retention/CPI đổi, funnel drop ở đâu) → leader-mkt / growth-strategist / performance-leader / ua-leader. Skill này nhận kết quả của họ rồi VIẾT.
- Cần **phản biện đối kháng** → `the-evil` — chỉ khi user gọi trực tiếp, skill này không tự gọi.

---

## Quy trình

1. **Chốt chủ đề + gom nguyên liệu đã có.** Xác định đúng câu hỏi cần trả lời và người đọc. Đọc dữ liệu/insight có sẵn (CSV trong `Raw Data/`, `Audited/`, report cũ, hoặc số user đưa). **Thiếu dữ liệu thì nói rõ thiếu trường gì từ nguồn nào** — không bịa, không tự đi pull (gợi ý gọi extractor nếu cần).
2. **Kiểm tra trùng report** (nếu xuất vào `Reports/`): scan report trùng topic × thị trường × kỳ; có mà user không nói "làm mới" → hỏi một lần.
3. **Dựng theo 7 nguyên tắc + khung 9 khối** (dưới). Khung đầy đủ + template rỗng + ví dụ mẫu ở [`references/framework.md`](references/framework.md) — mở khi cần điền.
4. **Viết bản `.md`** đúng giọng (mục "Giọng văn"). Câu tiếng Việt có dấu; giữ nguyên văn tên chỉ số nguồn (rổ KEEP: `CPI`, `CVR`, `Số đơn`, `ARPPU`…), nhưng **mọi thuật ngữ phân tích/kinh doanh khác phải DỊCH sang tiếng Việt** (3 rổ trong mục "Giọng văn") — đừng đặt ẩn dụ mới cho cơ chế kỹ thuật.
5. **Tự soát Checklist chống over-claim** (dưới) — sửa cho tới khi sạch rồi mới xuất.

---

## 7 nguyên tắc diễn giải (cái lõi)

Đây là thứ phân biệt một bản phân tích chắc với một bản nghe hay mà rỗng. Đi đúng 7 điều này cho **chủ đề bất kỳ**:

1. **Verdict-first, nhưng ĐÚNG độ chắc.** Câu chốt đầu bài + số quan trọng nhất lên trên. Nhưng verdict phải khớp caveat trong thân: nếu thân nói "số này chưa đáng tin vì cơ chế X" thì verdict **không được** chốt số đó như sự thật. *Đây là bẫy phổ biến nhất — verdict mạnh hơn thân khiến người lướt quyết định sai.*
2. **Đọc 2 tầng: tương đối vs tuyệt đối.** Luôn phân biệt "thắng *trong nhóm đang xét*" với "đứng đâu so với *toàn bộ lịch sử/benchmark*". Một "winner" nội bộ vẫn có thể nằm bottom-third khi đặt vào toàn kho. Nói rõ đang đọc ở tầng nào.
3. **Attribution phải KIỂM CHỨNG ĐƯỢC (falsifiable).** Đừng gán nguồn theo cảm tính. Dựng mệnh đề *"nếu X có tác dụng thì phải thấy Y"* rồi đi kiểm Y. Vắng Y ≠ chứng minh X = 0 → hạ xuống "gần như không đo được qua kênh đó", đừng tuyệt đối hoá.
4. **Tương quan ≠ nhân quả — GỌI TÊN confounder.** Trước khi viết "A làm B tăng", liệt kê thứ khác cũng có thể làm B tăng (mẫu nhỏ, self-selection, mùa vụ, nhiều thứ chạy cùng lúc). Chưa loại được → đổi "do A" thành **"phù hợp với giả thuyết A"**. (Xem thêm 8 cổng ở [`../_shared/analysis-integrity.md`](../_shared/analysis-integrity.md).)
5. **Trung thực kinh tế / hạn chế.** Không giấu phần lỗ, chi phí, hay phần chưa đo được. Một câu thừa nhận đúng làm tăng độ tin cả bài hơn là che đi.
6. **Gắn nhãn độ chín dữ liệu — NGAY CẠNH số.** Ghi thẳng `n=3`, `cần validate`, `tạm theo funnel install — chưa qua kiểm chứng revenue`. Đặt nhãn cạnh con số mạnh để nếu ai trích ra ngoài vẫn thấy giới hạn (đừng để "khớp 100%" đứng một mình khi n nhỏ).
7. **Mỗi khối kết bằng "So what → nên làm gì".** Không dừng ở mô tả số; sau mỗi phát hiện là một câu hệ quả hành động.

---

## Khung 9 khối (bỏ khối không có dữ liệu, giữ trình tự)

| # | Khối | Điền gì |
|---|------|---------|
| 1 | Kết luận nhanh (Verdict) | Chốt + số lõi + việc nên làm; caveat quan trọng nhất |
| 2 | Chỉ số tác động | 3–4 KPI: `giá trị · Δ% vs baseline` |
| 3 | Bằng chứng chính | chart/bảng + 1 câu đọc |
| 4 | Bóc tách nguồn/nguyên nhân | attribution falsifiable + confounder |
| 5 | Đặt vào bối cảnh | benchmark lịch sử / median / kỳ trước (2 tầng) |
| 6 | Đọc insight (vì sao) | 3–5 gạch đầu dòng cơ chế |
| 7 | Giả thuyết mới + protocol validate | H1 + cách kiểm + nhãn độ chín |
| 8 | Đề xuất hành động | giữ / dừng / thử / sửa |
| 9 | Nguồn dữ liệu | nguồn · kỳ · ngày |

Header + "Yêu cầu bởi" + cấu trúc file báo cáo theo [`../_shared/report-structure-v2.md`](../_shared/report-structure-v2.md); từ vựng theo [`config/terminology.json`](../../../config/terminology.json). Template rỗng để copy: [`references/framework.md`](references/framework.md).

---

## Giọng văn

- **Câu ngắn, một ý một câu; bold vào số/kết luận quyết định**, không bôi đậm tràn lan.
- **Số luôn đi kèm ý nghĩa** — `211 DL (+67% vs 126 baseline)`, không thả số trần.
- **Ẩn dụ đời thường để dễ nắm, nhưng tránh từ PHÁN XÉT cảm xúc.** "view không chuyển thành install" thay vì "view rác"; "hook chưa giữ chân" thay vì "giật tít".
- **Định nghĩa MỘT LẦN mọi ngưỡng & viết tắt** (gom một hộp nhỏ) cho người ngoài đội đọc được.
- **Xưng hô nhất quán:** bản trình nhiều người thì tránh "bạn" số ít mơ hồ.

### Ba rổ xử lý token tiếng Anh — MẶC ĐỊNH LÀ DỊCH

Người đọc là **team Marketing, không phải coder**. **Mặc định mọi token tiếng Anh phải DỊCH sang tiếng Việt; chỉ GIỮ nguyên khi nó nằm trong rổ KEEP đóng dưới đây.** "Giữ nguyên tên chỉ số nguồn" KHÔNG có nghĩa "giữ nguyên mọi từ tiếng Anh trông chuyên môn" — đây là **chỗ rò jargon số một**.

**① KEEP — giữ nguyên văn (rổ ĐÓNG, không nới):**
- Tên chỉ số / tên cột đúng nguyên văn nguồn BI, để đối chiếu ngược: `CPI`, `CVR`, `ROAS`, `ARPPU`, `CR`, `Retention`, `D1/D7`, `Số đơn`, `User Ads`, `User Organic`.
- Viết tắt marketing đã chuẩn hoá: `funnel` `ASO` `hook`. Cái ít quen (`LTV/CAC`) → **chú giải trong ngoặc lần đầu**.
- **Ngoài hai loại trên, không token nào mặc nhiên được giữ.**

**② DỊCH — sang tiếng Việt (mọi thuật ngữ phân tích / kinh doanh / tài chính):** rổ hay rò nhất. Vài cặp mẫu (bảng đầy đủ: [`references/plain-language.md`](references/plain-language.md)):

| Jargon | Plain-VN |
|---|---|
| pool | nhóm/tập đang xét (vd "bể đơn" / tổng lượng khách) |
| margin | biên lợi nhuận (lời trên mỗi đơn) |
| completion | tỷ lệ hoàn tất (một bước) |
| checkout | bước thanh toán |
| benchmark | mức chuẩn / mốc so sánh |
| dunning | nhắc & thử lại khi thẻ trừ tiền lỗi |
| involuntary churn | rời do lỗi thanh toán (không phải khách chủ động huỷ) |
| PPP | chênh lệch sức mua giữa các vùng |
| P&L | lãi/lỗ |

**③ BỎ — không đưa vào bản phân tích (thuật ngữ hạ tầng/kỹ thuật):** auth/OAuth/endpoint/API/JSON/số row/404/stack trace/dependency. Vấn đề kỹ thuật báo bằng **tác động**: "2 nguồn chưa truy cập được nên tạm thiếu số", không phải "2 API trả 404". Tên nguồn/tool (ASC, GA4, RevenueCat) chỉ nêu kèm nhãn "nguồn đo của…", đừng để trần.

**Quy tắc chốt:** mọi token Latin ngoài rổ KEEP phải được dịch, hoặc **chú giải tiếng Việt trong ngoặc ở lần xuất hiện đầu** rồi mới dùng lại token gốc nếu thật cần ("biên lợi nhuận (margin) mỏng…"). Không trộn Anh–Việt lộn xộn trong cùng câu. Phân vân "đây có phải tên chỉ số nguồn không?" mà không chắc → coi là KHÔNG, và dịch.

---

## Checklist chống over-claim (soát trước khi xuất)

- [ ] **Verdict có khớp caveat trong thân không?** (nhất là số bị nhiễu cơ chế/mẫu nhỏ)
- [ ] **Có câu heading/lead nào tuyệt đối hơn bằng chứng không?** ("KHÔNG phải X" → "gần như không đo được qua X")
- [ ] **Mỗi claim nhân quả đã nêu confounder chưa?** Chưa loại được → "phù hợp với giả thuyết".
- [ ] **n nhỏ / độ chín thấp có nhãn ngay cạnh số chưa?**
- [ ] **Ngưỡng & viết tắt đã định nghĩa một lần chưa?**
- [ ] **Đã quét jargon chưa?** Mọi token tiếng Anh KHÔNG phải tên chỉ số nguồn (pool/margin/completion/checkout/benchmark/dunning/PPP/P&L…) đã dịch hoặc chú giải tiếng Việt lần đầu; thuật ngữ hạ tầng (API/JSON/404…) đã thay bằng tác động.
- [ ] **Mỗi khối có câu "nên làm gì" chưa?**
- [ ] **Có từ phán xét cảm xúc nào cần hạ tông không?**
- [ ] **Có mượn số của sản phẩm khác không?** (phải 0)

---

## Surgical & liêm chính

- Sửa một bản phân tích → chỉ đụng phần được yêu cầu; thấy lỗi chỗ khác thì **flag**, không tự sửa lan.
- **Evidence before claim:** chưa verify thì không viết khẳng định mạnh; hedge phải kèm địa chỉ dữ liệu cụ thể (P0 trong CLAUDE.md).
- **The Evil chỉ chạy khi user gọi trực tiếp** — báo cáo trình leadership KHÔNG bị bắt qua phản biện.
