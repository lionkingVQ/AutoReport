# Chart Transformations — Vẽ CÁI CẦN QUYẾT, không vẽ chỉ số thô

> Reference cho `visualizer` ở Bước 2 (chốt câu chuyện), và cho `the-evil` khi phản biện bản visual.
> Nguồn phương pháp: bộ carousel dạy dựng chart của @chartosaur trên Instagram (tháng 3–8/2026 — tải 15 carousel, đọc trực tiếp 27 slide) + playbook "Present With Data".

---

Đây là phần **có giá trị nhất** của tầng kể chuyện, và là phần visualizer trước đây thiếu hoàn toàn.

Luật gốc: **"Show the data" hầu như luôn là câu trả lời tệ nhất.** Vẽ đúng con số người ta đưa cho em = đẩy toàn bộ việc suy luận sang người xem. Việc của visualizer là **biến đổi** số thô thành thứ mà người xem cần để quyết.

Mọi cặp dưới đây theo một khuôn duy nhất:

```
Show the data   →   Show the [thứ người xem thật sự cần]
```

Ở Bước 2, với **mỗi** chart, phải trả lời: *người xem cần thấy cái gì để quyết?* rồi chọn một biến đổi bên dưới. Nếu câu trả lời là "cần thấy số" thì gần như chắc chắn em chưa nghĩ đủ.

---

## A. Hai mươi tư biến đổi

### 1. Show the data → **Show the focus**
10 cột đuôi dài → **top 4 + một cột `Khác` màu xám**.
Sáu cột bé xíu không mang thông tin gì ngoài "chúng nhỏ". Gộp lại, và tô xám để nói rõ "đây là phần còn lại".

### 2. Show the data → **Show the point**
Đường cắt qua mốc 0 (hoặc mốc ngưỡng) → **xám phần trước khi cắt, tô đỏ + đầu mũi nhọn phần sau khi cắt**.
Câu chuyện không phải cả đường — mà là **thời điểm nó vượt ngưỡng**. Cho mắt thấy đúng khoảnh khắc đó.

### 3. Show the data → **Show the excess**
Cột nhiều màu → **cột xám hết + đường ngưỡng có nhãn ("Ngân sách", "Mục tiêu") + CHỈ phần vượt tô đỏ, ghi số ngay trên phần vượt**.
Người xem không cần biết chi bao nhiêu; họ cần biết **vượt bao nhiêu**. Vẽ đúng phần chênh.

### 4. Show the data → **Show the performance**
Cột màu cầu vồng → **bullet chart**: một thanh đen mảnh = thực tế, các dải xanh nhạt phía sau = ngưỡng kém/đạt/tốt, một vạch = mục tiêu.
Trả lời "có đạt không" thay vì "bằng bao nhiêu".

### 5. Show the data → **Show the context** (bảng)
Bảng số trơ → **bảng + tô nền ô theo mức (conditional highlight) + thêm một cột `Xu hướng 5 kỳ` dạng sparkline**.
Giữ nguyên khả năng tra số chính xác, thêm hình dạng để mắt bắt được bất thường.

### 6. Show the forecast → **Show its confidence**
Đường dự báo nét gãy trơ trọi → **dải fan hai lớp (khoảng tin cậy trong + ngoài) quanh đường dự báo**.
Dự báo vẽ như một đường chắc chắn là nói dối về độ chắc chắn. Bắt buộc dùng khi chart có phần tương lai.

### 7. Show the data → **Show the leaders**
Ba đường chồng nhau → **chia thành các thời kỳ, mỗi thời kỳ chỉ tô màu đường đang dẫn đầu (kèm tô nhạt vùng dưới nó), các đường khác xám mờ, biên thời kỳ là đường dọc nét gãy có nhãn năm**.
Khi câu chuyện là "ai dẫn đầu và đổi ngôi lúc nào", đừng để người xem tự dò điểm giao.

### 8. Show the data → **Show the movers**
Bar group 2 kỳ → **slope chart**: hai trục dọc, mỗi hạng mục một đường nối, **nhãn tên + số ở CẢ HAI đầu** ("Apples 8" → "45 Apples").
Bar group buộc mắt so 8 chiều cao; slope chart cho thấy ngay ai lên ai xuống, và ai đổi hạng.

### 9. Show the data → **Show each story**
4+ đường rối như mì → **small multiples**: mỗi ô một hạng mục được tô màu, **các hạng mục khác vẽ mờ xám làm nền tham chiếu trong CÙNG ô**.
Mẹo quan trọng: giữ các đường khác dạng bóng mờ trong từng ô — người xem vừa thấy câu chuyện riêng, vừa thấy nó so với cả nhóm. Bắt buộc **dùng chung một thang** cho mọi ô.

### 10. Show the data → **Show the density**
Scatter chồng chấm thành cục đen → **hexbin (hoặc 2D density)**.
Khi hàng nghìn điểm đè nhau, chấm không còn nói được "chỗ nào đông". Đổi sang mã hoá mật độ.

### 11. Show the average → **Show the box plot**
Bốn cột trung bình cao bằng nhau → **box plot**: median, hộp tứ phân vị, râu, điểm ngoại lai.
Bốn nhóm có trung bình y hệt nhau vẫn có thể phân bố hoàn toàn khác. Trung bình che mất chuyện đó.

### 12. Show the average → **Show the beeswarm**
→ **beeswarm**: mỗi quan sát một chấm, dàn ngang để không đè nhau.
Dùng khi n vừa phải (≈20–200) và điều quan trọng là **hình dạng cụm** (ví dụ: nhóm B thực ra là hai cụm tách rời, trung bình rơi vào chỗ trống ở giữa — nơi không có ai).

### 13. Show the average → **Show the ECDF**
→ **đường phân phối tích luỹ**.
Dùng khi câu hỏi là dạng ngưỡng: *bao nhiêu phần trăm dưới mức X?* ECDF trả lời trực tiếp, box plot thì không.

### 14. Show the average → **Show the density**
→ **đường density xếp lớp (ridge/overlay)**.
Dùng khi cần so **hình dạng** nhiều nhóm cùng lúc, và cần thấy phân phối nhiều đỉnh.

> **Luật rút ra từ nhóm 11–14 (bắt buộc):** khi vẽ trung bình của một tập có phân tán, phải **kèm phân tán** (box / beeswarm / ECDF / density / khoảng), hoặc ít nhất ghi khoảng và n. Chart chỉ có 4 cột trung bình = FAIL, trừ khi đã kiểm và phân tán thật sự hẹp.

### 15. Show the average → **Show the histograms**
→ **small multiples histogram**, mỗi nhóm một ô, chung thang.
Dùng khi cần thấy *hình dạng đầy đủ* của từng nhóm, không chỉ tóm tắt 5 số như box plot.

### 16. Show the average → **Show the variability**
Một chấm/hạng mục → **box plot theo từng hạng mục** trên cùng một trục.
Dùng khi câu hỏi là "hạng mục nào ổn định, hạng mục nào thất thường" — biên độ chính là câu chuyện.

### 17. Show the data → **Show the zone** ⭐
Chart có gridline trung tính → **nền chia thành dải ngưỡng CÓ TÊN** (`Cao` / `Bình thường` / `Thấp` / `Nguy hiểm` / `Báo động`), thang màu tăng dần theo mức nghiêm trọng, đường dữ liệu vẽ đơn sắc đậm nằm trên.
Người xem không chỉ thấy giá trị mà thấy **nó đang ở vùng nào**. Dải ngưỡng làm mốc neo tốt hơn gridline trơ rất nhiều. Mượn nghĩa màu ai cũng biết: **đỏ = nguy hiểm**. Chú thích dải đặt **ngay dưới tiêu đề**, trước khi mắt tới dữ liệu.
Đây là biến đổi đáng dùng nhất cho các chỉ số có ngưỡng vận hành (CR, retention, CPI, tỉ lệ crash).

### 18. Show the data → **Show the point** (dạng lưỡng cực)
100% stacked bar cho thang đánh giá (rất hài lòng → rất không hài lòng) → **diverging stacked bar** căn theo một trục trung tâm: phần tiêu cực đổ sang trái, tích cực sang phải.
Stacked thường buộc mắt so từng đoạn giữa; diverging cho thấy ngay bên nào nặng hơn.

### 19. Show the data → **Show the point** (so mục tiêu)
Cột nhiều màu → **xám hết + đường `Mục tiêu` có nhãn, chỉ cột VƯỢT mục tiêu tô màu**.
Khác biến đổi 4 (bullet, cho từng hạng mục có ngưỡng riêng): dạng này cho một mục tiêu chung, và câu hỏi là "ai qua vạch".

### 20. Show the data → **Show the meaning** ⭐
Scatter có nhãn hạng mục → **chia bốn góc và ĐẶT TÊN nghĩa cho từng góc** (`Ngôi sao` / `Được đánh giá quá cao` / `Ngọc thô` / `Nên cắt`), tô nền nhạt từng góc.
Scatter trần buộc người xem tự dịch "trên-phải nghĩa là gì". Đặt tên góc = dịch hộ họ. Rất phù hợp cho ma trận chi phí × hiệu quả, reach × ER, giá × giữ chân.

### 21. Show the data → **Show the difference**
Hai đường cắt nhau → **tô vùng chênh lệch giữa hai đường, ĐỔI MÀU khi đổi dấu** (một màu khi A vượt B, màu khác khi B vượt A).
Khi câu hỏi là "khoảng cách", đừng để người xem tự trừ hai đường bằng mắt.

### 22. Show the data → **Show the crop context** ⭐
Cần nhấn một đoạn của chuỗi dài → **thumbnail định vị toàn chuỗi phía trên** (vùng bị loại tô xám), rồi chart chi tiết đoạn đang nói bên dưới.
Đây là cách **trung thực** để làm việc mà kỹ thuật bóp méo số 8 làm gian: vẫn nhấn được đoạn muốn nói, nhưng người xem thấy ngay nó là một phần của cái gì. Mỗi lần đổi cửa sổ, thumbnail đổi theo và tiêu đề đổi theo.

### 23. Show the forecast → **Show forecast vs reality**
Bó dự báo nhiều kỳ (mỗi kỳ một đường) + **một đường thực tế đậm màu khác**.
Bốn thủ pháp làm nó đọc được: **(a) mốc neo chung** — mọi đường dự báo cùng kết thúc ở một mốc thời gian; **(b) chú thích tổng kết đặt trong khoảng trống của chart**, không đẩy xuống caption ("trung bình, số thực tế cao hơn 3 lần dự báo 5 năm"); **(c) đơn vị gắn vào vạch trục trên cùng** (`600 GW`) thay vì nhãn trục riêng — ít rối, vẫn tra được; **(d) nét gãy cho dự báo, nét liền cho thực tế** — tách bằng kiểu nét, không chỉ bằng màu.
Dùng khi so KPI kế hoạch với thực tế nhiều kỳ liên tiếp.

### 24. Show the mix → **Show the ternary path**
Cơ cấu 3 phần cộng lại đúng 100% (ví dụ tỉ trọng 3 nguồn doanh thu, 3 nguồn install) → **biểu đồ tam giác**, mỗi thời điểm một điểm, nối thành **đường đi theo thời gian** (`start` → `now`).
Cách đọc: mỗi đỉnh là một thành phần = 100%; cạnh đối diện đỉnh đó là nơi thành phần đó = 0; muốn đọc một thành phần thì đi theo gridline song song với cạnh đối diện. Ba giá trị luôn cộng lại 100.
Cũng dùng được như **vùng phân loại** (chia tam giác thành các vùng có tên) hoặc **scatter** (mỗi hạng mục một điểm).
⚠️ Đây là loại chart **làm nhiều người bối rối** — chỉ dùng khi (a) ba phần thật sự cộng lại 100%, và (b) trong bản Deep Dive có chỗ giải thích cách đọc. Bản Direction thì dùng 100% stacked area an toàn hơn.

---

## A2. Bốn thủ pháp neo và định hướng (áp cho mọi biến đổi)

Rút từ các case study được chấm cao nhất:

1. **Mốc neo mạnh** — chỉ số dạng index phải ghi rõ *đây là index* trong phụ đề, và **gán nhãn nghĩa cho mốc gốc ngay trên chart** (`1.0 = mức trung bình`). Thang trừu tượng không neo thì người xem bỏ qua.
2. **Nhãn hướng ở hai đầu trục** — ghi thẳng `NHIỀU HƠN ↑` / `ÍT HƠN ↓` tại hai đầu, để không ai phải đoán chiều nào là tốt. Đặc biệt cần khi chỉ số có thể hiểu ngược (nhượng bộ nhiều = tốt cho bên mua, xấu cho bên bán).
3. **Màu chia đôi tại mốc neo** — trên mốc một màu, dưới mốc màu khác. Mắt phân loại trước khi đọc số.
4. **Giải thích đơn vị mã hoá ngay trên chart** — `Mỗi bong bóng là một thị trường`, `Kích thước = lượng install`. Một dòng, đặt cạnh chỗ nó áp dụng, tiết kiệm cho người xem cả đoạn caption.

---

## B. Ba biến đổi riêng cho DASHBOARD

Dashboard là nơi visualizer sai nhiều nhất, vì cái sai trông rất "gọn gàng".

### D1. Show the number → **Show the context**
Tile chỉ có `$1.8M` → thêm **một so sánh** vào MỌI tile:
- `82% của mục tiêu` + đường mục tiêu nét gãy có nhãn trên sparkline
- `▲ 18% so với cùng kỳ năm trước`
- cột kỳ này chồng lên **cột bóng xám của kỳ trước**
- thanh bullet có vạch `Mục tiêu`

Một con số trơ không nói được là tốt hay xấu. **Tile không có ít nhất một so sánh = tile vô dụng.**

### D2. Show them evenly → **Show what's related**
Lưới 3×3 chín tile bằng nhau → **gom thành các vùng có tên** (`Doanh thu` / `Người dùng` / `Hiệu năng`), mỗi vùng có khung riêng và **một tile lớn dẫn đầu vùng**.
Lưới đều = nói với người xem rằng chín thứ này quan trọng như nhau, và không thứ nào liên quan thứ nào. Cả hai đều sai.

### D3. Show everything → **Show what matters**
Tám tile bằng nhau (gồm cả tile vô nghĩa kiểu `Dung lượng 62%`, `Tuổi trung bình 34`) → **một tile hero to + 3 tile phụ**, bỏ hẳn tile vanity.
Trước khi giữ một tile, hỏi: *ai sẽ làm gì khác đi vì con số này?* Không trả lời được → cắt.

---

## C. Bốn mẫu tương tác (chỉ cho cấp độ Deep Dive)

Bản visual sống trên màn hình, nên được dùng chuột. Bốn mẫu đáng làm:

| Mẫu | Làm gì | Khi nào |
|---|---|---|
| **Range brush** | Dải tổng quan mỏng phía trên + kéo khung chọn khoảng → chart chi tiết bên dưới đổi theo | Chuỗi thời gian dài, cần vừa thấy toàn cảnh vừa soi một đoạn |
| **Hover reveal** | Trỏ vào một điểm để hiện chi tiết của điểm đó | Beeswarm / scatter / strip nhiều điểm, không thể nhãn hết |
| **Drag to summarize** | Khoanh một vùng trên scatter → hiện thống kê của riêng nhóm vừa khoanh | Scatter dày, người xem muốn tự cắt nhóm |
| **Time slider** | Kéo thanh thời gian, các chấm di chuyển | Bubble chart theo thời gian (mã hoá bằng chuyển động — xem SKILL.md §Motion) |

**Luật kèm theo:** mọi tương tác phải có **bản tĩnh mặc định đọc được** — người mở bằng máy yếu, người bật giảm-chuyển-động, người xuất PDF vẫn phải nắm được câu chuyện mà không cần chạm chuột. Tương tác là *thêm*, không phải *điều kiện* để hiểu.

---

## D. Quy trình dùng ở Bước 2

Với mỗi chart trong bản visual:

1. Viết ra **câu hỏi quyết định** người xem đang có (một câu, có động từ).
2. Chọn **một biến đổi** ở mục A (hoặc B nếu là dashboard tile). Ghi tên biến đổi vào design plan.
3. Nếu không biến đổi nào khớp → viết lý do vì sao dữ liệu thô đã là câu trả lời đúng. Lý do phải cụ thể hơn "cho đơn giản".
4. Đặt **power title** nói kết luận của chart SAU biến đổi (xem [`data-storytelling.md`](data-storytelling.md) §1).

Bảng đối chiếu nhanh:

| Người xem cần biết | Biến đổi |
|---|---|
| Ai đáng chú ý trong danh sách dài | Show the focus (1) |
| Chuyện xảy ra lúc nào | Show the point (2) |
| Vượt/thiếu bao nhiêu so với kế hoạch | Show the excess (3) |
| Có đạt mục tiêu không | Show the performance (4) |
| Vừa tra số vừa thấy xu hướng | Show the context — bảng + sparkline (5) |
| Tương lai chắc đến đâu | Show its confidence (6) |
| Ai đang dẫn, đổi ngôi khi nào | Show the leaders (7) |
| Ai lên ai xuống giữa 2 kỳ | Show the movers (8) |
| Từng hạng mục diễn biến ra sao | Show each story (9) |
| Đám đông tập trung ở đâu | Show the density (10) |
| Trung bình có đại diện được không | Box / beeswarm / ECDF / density (11–14) |
| Hình dạng đầy đủ từng nhóm | Show the histograms (15) |
| Hạng mục nào ổn định, hạng mục nào thất thường | Show the variability (16) |
| Chỉ số đang ở vùng an toàn hay báo động | **Show the zone (17)** — nền dải ngưỡng có tên |
| Bên nào nặng hơn trong thang đánh giá | Diverging stacked bar (18) |
| Ai qua vạch mục tiêu | Show the point — so mục tiêu (19) |
| Hạng mục này thuộc loại nào | **Show the meaning (20)** — bốn góc có tên |
| Khoảng cách giữa hai chỉ số | Show the difference (21) |
| Muốn nhấn một đoạn mà không che bối cảnh | **Show the crop context (22)** — thumbnail định vị |
| Kế hoạch có sát thực tế không | Show forecast vs reality (23) |
| Cơ cấu 3 phần dịch chuyển thế nào | Ternary path (24) — chỉ ở Deep Dive |
| Con số này tốt hay xấu | D1 — thêm so sánh |
| Nhìn vào đâu trước | D2 + D3 — gom vùng, một hero |
