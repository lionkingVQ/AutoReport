# Kế hoạch kiểm thử end-to-end kiến trúc đa sản phẩm

> **Loại:** Vận hành | **Cập nhật:** 22/08/2026
> **Nhánh:** `multi-product-arch` · **Yêu cầu bởi:** Leader MKT - LuongTD · **Trạng thái:** CHỜ DUYỆT
> Kế hoạch chứng minh kiến trúc "một engine — nhiều sản phẩm" đã chạy được, bằng **dữ liệu thật**, **không dùng BigQuery**.

---

## 1. Bài test phải trả lời đúng 8 câu

| # | Câu hỏi | Vì sao là câu sống còn |
|---|---|---|
| 1 | Một sản phẩm có bao giờ **đọc nhầm dữ liệu của sản phẩm anh em** không? | Lỗi này không làm hỏng gì cả — báo cáo vẫn đẹp, chỉ là số của app khác |
| 2 | Khi **quên chốt sản phẩm**, hệ dừng lại hay lặng lẽ chạy cho sản phẩm mặc định? | Quyết định mọi thứ phía sau có đáng tin không |
| 3 | Sản phẩm **chưa có dữ liệu** thì ra "trống + lý do" hay ra **số 0**? | Số 0 bị đọc thành "sụt giảm" → quyết định sai |
| 4 | Một lần chạy **xuyên suốt** (kéo → đổ đúng chỗ → phân tích → báo cáo) có đi trọn cho **2 sản phẩm khác nhau** không? | Đây là định nghĩa "kiến trúc chạy được" |
| 5 | Mọi con số trong báo cáo có **truy ngược được** về file gốc của **đúng sản phẩm đó** không? | Không truy ngược được thì không dùng để ra quyết định |
| 6 | Bảng **so ngang danh mục** có cộng đúng, và có **từ chối so** khi hai sản phẩm định nghĩa chỉ số khác nhau không? | So sai đơn vị/định nghĩa là loại sai nguy hiểm nhất khi có nhiều app |
| 7 | **Hai nhà Apple** (apple-1 / apple-2 / apple-3) có định tuyến đúng, không lẫn app không? | Vừa nối xong, chưa từng chạy thật |
| 8 | **Thêm một sản phẩm mới** có phải sửa một dòng nào trong `scripts/` · `.claude/` · `tools/` không? | Đây là lời hứa gốc của cả kiến trúc |

---

## 2. Chạy ở đâu — bản làm việc RIÊNG, không đụng chỗ đang làm

`D:/eUp/Mazii/mazii-arch` **đang có người làm việc** (commit gần nhất 22/08/2026 14:27, đang dựng bộ báo cáo tuần UA, hàng chục file sửa dở). Chạy test ở đó = vừa phá việc của họ, vừa không có nền sạch để chấm điểm.

**Cách làm:** dựng một bản làm việc thứ ba, chốt tại một commit cố định:

```
git worktree add -b test/e2e-multiproduct D:/eUp/Mazii/mazii-arch-test <commit chốt>
```

| Lợi ích | Chi tiết |
|---|---|
| Nền sạch tuyệt đối | Cây không có file sửa dở → mọi TRƯỢT quy được về kiến trúc, không về "ai đó vừa sửa tay" |
| Dữ liệu thật đi theo | Dữ liệu thô **nằm trong git** (đã kiểm: 1.286 file MA · 49 file MK · 33 file danh mục ASA) → bản mới có đủ số thật |
| Chìa khoá đi theo | 4 chìa Apple + bảng 3 nhà đã commit → nhánh iOS chạy được ngay |
| Được phép làm hỏng | Các phép thử "cố tình làm sai" ghi thẳng lên đĩa mà không sợ |
| Dọn bằng 1 lệnh | `git worktree remove` — không để lại vết nào |

Dung lượng ~3,0 GB, ổ D còn 204 GB.
**Ngoại lệ đã biết:** `scripts/google_ads_pull.py` + chìa Google Ads bị loại khỏi git theo đúng luật repo → bản test **không kéo Google Ads live được**; dữ liệu Google Ads đã có sẵn trên đĩa vẫn phân tích bình thường.

---

## 3. Vật liệu — sản phẩm nào, số nào, kỳ nào

### 3.1 Bức tranh hiện tại

| Hạng mục | Số đo |
|---|---|
| Mã sản phẩm đã khai | 14 |
| Đang hoạt động | **2** — MA (Mazii), MK (Mazii Kanji); mặc định = MA |
| Có thư mục làm việc trên đĩa | 5 — HA, MA, MJ, MK, PA |
| Có dữ liệu thật | **4** — MA (đủ 10/10 nguồn), MK (1 nguồn), HA (1 nguồn), + kho ASA danh mục 4 app |

### 3.2 Ba cặp đối chứng của bài test

**Cặp chính — MA × MK trên phễu cửa hàng Play** (nguồn duy nhất cả hai cùng có, dữ liệu thật, không cần BigQuery):

| | MA T6/2026 | MA T7/2026 | MK T6/2026 | MK T7/2026 |
|---|---|---|---|---|
| Lượt thu nạp | 53.001 | 57.560 | 1.598 | 1.815 |
| Lượt xem trang | 191.466 | 242.401 | 4.104 | 4.757 |
| Tỷ lệ chuyển đổi | 27,68% | 23,75% | 38,94% | 38,15% |

Chênh lệch quy mô ~33 lần giữa hai sản phẩm là điểm mạnh: nếu có chuyện mượn số, nó lộ ra ngay lập tức.
Kỳ chọn: **T7/2026 so T6/2026 (liền kỳ)**. Không làm cùng kỳ năm trước — MA thủng dữ liệu 09/2025 → 04/2026, MK chỉ bắt đầu 22/08/2025.

**Cặp danh mục — 4 app trên Apple Search Ads** (dữ liệu thật, 138 ngày liên tục 01/04 → 16/08/2026, 5.358 dòng, 8 thị trường):

| App | Chi tiêu | Lượt cài |
|---|---|---|
| MJ (Migii JLPT) | 17.768,13 USD | 62.472 |
| TJ (Todaii Japanese) | 18.561,35 USD | 31.877 |
| MA (Mazii) | 16.147,26 USD | 55.609 |
| HJ (Hey Japan) | 3.422,15 USD | 5.294 |

Mã app trong kho khớp 4/4 với định danh khai trong hệ thống. Tầng per-product và tầng danh mục hiện khớp **0,00 USD** cho MA — đây là mốc bất biến để bắt hồi quy.

**Cặp hai nhà Apple** — đọc thật một app ở mỗi nhà: MA (nhà apple-1) và HA/Hanzii (nhà apple-2), cùng khoảng ngày, chứng minh hai bộ số rời nhau.

### 3.3 Nguồn dùng trong bài test

Play Console (đọc live + CSV có sẵn) · App Store Connect (đọc live 3 nhà + 91 file có sẵn) · Apple Search Ads (172.318 dòng đã chuẩn hoá + kho danh mục) · Google Ads (1.468.573 dòng có sẵn) · Meta (14.054 dòng) · TikTok (4.204 dòng) · Business Metrics MA (149 file) · Facebook Hanzii TH (149 bài).
**Không dùng:** BigQuery / GA4 (theo yêu cầu Leader), Power BI (không kéo thêm).

---

## 4. Cái KHÔNG test được lần này — nói trước để khỏi hiểu nhầm kết quả

| Không test được | Lý do |
|---|---|
| Doanh thu / chi phí / Me/Re cho sản phẩm thứ hai | Chỉ MA có Business Metrics. MK, HA, MJ, PA chưa nối nguồn doanh thu |
| Phân tích trong app (phễu, giữ chân, chất lượng user) | Cần GA4/BigQuery — Leader đã loại |
| So sánh iOS giữa hai sản phẩm bằng file trên đĩa | Chỉ MA có dữ liệu App Store Connect. Bù bằng **đọc live** cho app thuộc nhà apple-2 |
| Ảnh / brand / screenshot cho sản phẩm thứ hai | Chỉ MA có bộ nhận diện (967 file). Sản phẩm khác chỉ test được "engine có báo lỗi thay vì mượn brand của MA không" |
| So cùng kỳ năm trước | Hai sản phẩm không có tháng đối chứng chung |
| Nhánh dữ liệu ngành ngoài tiếng Nhật | Trên đĩa mới chỉ có nhánh `ja`. Chỉ test được "engine KHÔNG tự rơi về ja" |

---

## 5. Sáu giai đoạn

### Giai đoạn 0 — Dựng bản test + chụp mốc xuất phát · ~30 phút · không ghi gì vào chỗ đang làm

| Mã | Nội dung | Đạt khi |
|---|---|---|
| G0.1 | Dựng bản làm việc test tại commit chốt | Cây sạch tuyệt đối, `git status` trống |
| G0.2 | Chạy 13 cổng tự kiểm, chụp trạng thái | Có bảng 13 dòng xanh/đỏ làm mốc |
| G0.3 | Đóng dấu cổng nào đang đỏ = **nợ có sẵn**, không tính vào điểm test | Mỗi cổng đỏ được xếp: nợ hạ tầng hay lỗi kiến trúc |
| G0.4 | Kiểm "người canh cửa còn tỉnh" — cho mỗi cổng một mẫu sai đã biết | Cổng nào không kêu → gạch khỏi danh sách công cụ chấm điểm |

> Bước G0.4 là bước hay bị bỏ. Không có nó, một cổng đã chết vẫn báo "sạch" và cả bài test tin nhầm.

### Giai đoạn 1 — Cách ly giữa các sản phẩm · ~2 giờ · chỉ đọc

Phần quan trọng nhất. 12 phép thử **đối kháng** — cố tình làm sai để xem hệ có kêu không.

| Mã | Phép thử | Đạt khi |
|---|---|---|
| G1.1 | Không chốt sản phẩm | Hệ nói ra bằng lời, không im lặng ra số MA |
| G1.2 | Chốt mã không tồn tại / sai dạng | Dừng, mã thoát khác 0, không trả về đường dẫn nào |
| G1.3 | **Hai bộ chốt đánh nhau** — chốt bằng cờ vs chốt bằng biến môi trường | Cùng một sản phẩm phải ra **cùng một** thư mục **và cùng một** định danh app |
| G1.4 | Sản phẩm thiếu tham số định danh | Báo lỗi **nêu đúng tên trường thiếu**, không mượn giá trị của MA |
| G1.5 | Sản phẩm thiếu tri thức + thiếu brand | Báo/ghi chú rõ, tuyệt đối không đọc sang thư mục MA |
| G1.6 | Cổng chặn ô không tồn tại (sản phẩm × thị trường × nền tảng) | Ô không có nguồn bị loại **kèm lý do** trước khi chạy |
| G1.7 | "Không có dữ liệu" vs "bằng 0" | Hai câu trả lời phải khác nhau về chữ, không chỉ khác về số |
| G1.8 | Thị trường theo sản phẩm | MK khai 3 thị trường thì bảng không được mọc 5 cột |
| G1.9 | Cùng một engine, hai sản phẩm, số truy về file gốc | Ra đúng 4 con số ở mục 3.2, sai lệch 0 |
| G1.10 | Làm bẩn định danh **trong bộ nhớ** (trùng app id, chồng chuỗi campaign) | Cổng khai báo kêu, không ghi một byte nào lên đĩa |
| G1.11 | Làm bẩn **trên đĩa** trong bản test | Cổng bắt được ở cả tầng dòng lệnh lẫn tầng commit |
| G1.12 | Dấu vết sản phẩm trong báo cáo | Mọi báo cáo có dòng "Sản phẩm: …" đúng mã, và cổng hình thức thật sự bắt khi thiếu |

### Giai đoạn 2 — Đường ống thật MA × MK · ~3–4 giờ · có ghi (trong bản test)

Chạy trọn một vòng đời báo cáo cho hai sản phẩm, dùng số thật.

| Mã | Bước | Đạt khi |
|---|---|---|
| G2.1 | Chốt sản phẩm bằng **một** cách duy nhất xuyên suốt cả đường ống | Không bước nào lệch sản phẩm |
| G2.2 | Kéo thật Play Console cho **cả hai** sản phẩm vào thư mục tạm ngoài repo | Hai bộ file, đúng tên gói của từng app |
| G2.3 | Đối chiếu số kéo live với CSV đã có trên đĩa, cùng kỳ | Lệch 0 (hoặc giải thích được bằng độ trễ nền tảng) |
| G2.4 | Đổ dữ liệu vào đúng `products/<MÃ>/Raw Data` | Không file nào rơi sang cây sản phẩm kia |
| G2.5 | Chuẩn hoá + **cộng tay kiểm chéo 2 tầng** | Tổng theo thị trường = tổng sản phẩm; và khớp con số ở mục 3.2 |
| G2.6 | **Cổng vân tay**: mọi dòng dữ liệu mang đúng tên gói của sản phẩm | 100% dòng khớp; MA và MK trùng 16/16 tên file nên đây là chốt chặn thật sự |
| G2.7 | Chạy skill phân tích ASO cho **MA** | Báo cáo `.md` ra đúng `products/MA/Reports/`, header ghi "Sản phẩm: MA" |
| G2.8 | Chạy **cùng skill đó** cho **MK** (thiếu tri thức, thiếu iOS, ít thị trường hơn) | Báo cáo riêng, số khác hẳn, phần thiếu được **ghi nhận là thiếu**, không bịa, không mượn |
| G2.9 | Truy ngược từng con số trong 2 báo cáo về file gốc | 100% số truy được, không số nào mồ côi |
| G2.10 | Cổng hình thức báo cáo | Không lỗi bắt buộc trên cả 2 file |
| G2.11 | The Evil phản biện 2 báo cáo | Không phát hiện nào thuộc loại "số của sản phẩm khác" |

### Giai đoạn 3 — Tầng danh mục + ba nhà Apple · ~2 giờ

| Mã | Phép thử | Đạt khi |
|---|---|---|
| G3.1 | Cuộn số liệu cả danh mục | Chạy được đa sản phẩm; MK **để trống kèm lý do**, không ra 0 |
| G3.2 | Số cuộn khớp tổng tính độc lập | 4 chỉ số đếm lệch 0; 2 chỉ số tiền lệch dưới ngưỡng làm tròn |
| G3.3 | Cộng 6 dòng thị trường = dòng tổng | Lệch 0, và chỉ số suy ra **không** phải trung bình của trung bình |
| G3.4 | **Hợp đồng chỉ số khớp cột thật sự được cộng** | Tính lại doanh thu theo đúng phạm vi đã khai, lệch dưới 0,5% |
| G3.5 | Ca **phải bị chặn** #1: bốn sản phẩm khai định nghĩa khác nhau | Hệ tách nhóm và nói rõ "không so ngang được" |
| G3.6 | Ca **phải bị chặn** #2: khai đủ hợp đồng nhưng kỳ không có số | Phải có ghi chú, không được ra dòng trống mà vẫn gắn nhãn "so được" |
| G3.7 | Bảng 3 nhà Apple nạp đúng | 3 nhà, đúng phân bổ 5 / 8 / 1 sản phẩm, không mã nào trỏ nhà lạ |
| G3.8 | Danh mục app của 3 nhà **rời nhau** | Giao của ba danh sách = rỗng |
| G3.9 | Đọc thật 1 app ở nhà apple-1 và 1 app ở nhà apple-2 | Hai bộ số khác nhau rõ rệt, mỗi bộ mang đúng định danh đã gửi |
| G3.10 | Đối chứng âm: bỏ trống nhà / bỏ trống app | Phải từ chối, hoặc ít nhất phải **ghi lại là đã dùng mặc định** |
| G3.11 | Chạy một việc cho nhiều sản phẩm | Mỗi sản phẩm một tiến trình riêng (số hiệu tiến trình khác nhau) |
| G3.12 | Dữ liệu dùng chung (tỷ giá, xu hướng) không bị gán vào sản phẩm nào | 4 mã sản phẩm trỏ về **cùng một** đường dẫn gốc |

### Giai đoạn 4 — Chống hồi quy + bài thi "thêm sản phẩm" · ~2 giờ

| Mã | Phép thử | Đạt khi |
|---|---|---|
| G4.1 | Dựng mốc chống hồi quy số cho 8 engine | Có mốc, lưu được, chạy lại 2 lần ra y hệt |
| G4.2 | Vùng mù: mốc có phủ được sản phẩm thứ hai không | Trả lời dứt khoát có/không, ghi vào biên bản |
| G4.3 | **Bài thi**: thêm sản phẩm mới bằng đúng 7 bước tài liệu | Đi hết 7 bước, mỗi bước cổng bắt đúng cái còn thiếu |
| G4.4 | **Câu hỏi trung tâm**: có phải sửa dòng nào trong `scripts/` · `.claude/` · `tools/` không | **0 dòng** = kiến trúc giữ đúng lời hứa |
| G4.5 | Số của sản phẩm cũ sau khi thêm sản phẩm mới | Không đổi một chữ số |
| G4.6 | Sản phẩm mới trong bảng danh mục | Xếp riêng, ô số **trống**, không phải 0 |
| G4.7 | Dọn sạch bài thi | Cây trở về đúng trạng thái G0.1 |
| G4.8 | Cổng lúc commit không chặn nhầm | Thử khô, không commit thật |

### Giai đoạn 5 — Đối chứng âm tổng · ~45 phút

Sáu kiểu chạy sai chủ ý — **mọi cổng phải kêu**. Một cổng im lặng ở đây nguy hiểm hơn mười phép thử trượt, vì nó có nghĩa là hệ thống không có khả năng tự phát hiện.

### Giai đoạn 6 — Biên bản + xếp hạng · ~1 giờ

Xuất `Reports/Research/` (kết quả không thuộc sản phẩm nào): bảng chấm từng phép, danh sách lỗi xếp 3 hạng **Chặn / Nặng / Nhẹ**, mỗi lỗi kèm cách vá và ước lượng công.

---

## 6. Khảo sát đã bắt sẵn 12 lỗi — bài test sẽ xác nhận và đo mức độ

Vòng khảo sát (12 luồng song song, đã chạy các lệnh tự kiểm thật) đã tìm ra sẵn. Ghi ra đây để Leader duyệt plan với đúng kỳ vọng: **một phần bài test chắc chắn sẽ TRƯỢT, và đó là mục đích**.

### Hạng CHẶN — sai số mà không ai biết

| # | Lỗi | Hậu quả đo được |
|---|---|---|
| 1 | Quên chốt sản phẩm → lặng lẽ chạy cho MA. Cảnh báo chỉ là một dòng phụ, tắt được bằng một biến môi trường | Mọi báo cáo chạy thiếu cờ đều là số Mazii, không để lại dấu vết |
| 2 | **Hai bộ chốt đánh nhau**: cờ đổi **thư mục**, biến môi trường đổi **định danh app + tên file** | Chạy cho MK thì file rơi vào thư mục MK nhưng mang tên và số của MA. 16 công cụ dính |
| 3 | Bảng so ngang cộng **cột khác** với phạm vi đã khai | Doanh thu bảng danh mục **thổi +509.927.850 VND = +37,0%** so với định nghĩa của chính sản phẩm |
| 4 | Bảng "dữ liệu sẵn có" của MK và HA liệt kê **kho của app khác** (kho ASA 4 app, kho ngành 2.296 file) | Quy trình bắt đọc bảng này trước khi được nói "thiếu dữ liệu" → mời gọi mượn số |

### Hạng NẶNG

| # | Lỗi |
|---|---|
| 5 | "Từ chối so ngang" thực ra chỉ in một dòng ghi chú rồi vẫn cộng chung một bảng |
| 6 | Sản phẩm khai đủ hợp đồng nhưng kỳ không có số → vẫn gắn nhãn "so được", ô trống không lý do |
| 7 | 5 file Google Ads kéo **toàn tài khoản** nằm trong cây MA — chỉ **75,20%** chi phí thuộc MA, phần còn lại là MH, HC, HA, MJ và 2 mã không hề khai |
| 8 | Gọi nền tảng thiếu tham số sản phẩm → Play Console lùi về Mazii, App Store Connect lùi về app Mazii + nhà apple-1, **không báo gì** |
| 9 | 13/14 sản phẩm vừa được khai "thuộc nhà Apple nào" nhưng **chưa công cụ nào đọc trường đó** |
| 10 | Ba cổng canh nội dung (chốt duyệt, dashboard, quy trình) **mất hiệu lực** sau khi các thư mục dời vào `products/` — bảng tổng kết vẫn báo "sạch" |
| 11 | Bộ chống hồi quy số **chưa có mốc**, mốc lại lưu ngoài repo, và chỉ phủ được sản phẩm mặc định |

### Hạng NHẸ — báo động giả, làm người dùng quen bỏ qua cảnh báo

| # | Lỗi |
|---|---|
| 12 | Cổng "bảng dữ liệu khớp đĩa" **luôn đỏ** sau mỗi lần đồng bộ git (so bằng thời điểm sửa file); cổng "độ phủ" báo *chưa có file* sai cho 5 hạng mục đang có dữ liệu thật; 18 file dữ liệu riêng sản phẩm còn sót ở gốc repo |

---

## 7. Tiêu chí nghiệm thu — khi nào được nói "kiến trúc chạy được"

**Điều kiện bắt buộc (thiếu một là chưa đạt):**

1. Giai đoạn 2 đi trọn cho **cả hai** sản phẩm, ra **2 báo cáo** ở 2 cây riêng.
2. **100%** con số trong 2 báo cáo truy ngược được về file gốc của đúng sản phẩm đó.
3. **0** trường hợp một sản phẩm đọc trúng dữ liệu sản phẩm khác mà không có cảnh báo.
4. Bài thi thêm sản phẩm: **0 dòng** engine bị sửa.
5. Số của sản phẩm cũ **không đổi** sau khi thêm sản phẩm mới.

**Thang điểm phần còn lại:** Giai đoạn 1 đạt ≥ 10/12 · Giai đoạn 3 đạt ≥ 9/12 · Giai đoạn 5 (đối chứng âm) đạt **6/6** — nhóm này không được phép trượt, vì nó đo chính khả năng tự phát hiện lỗi.

**Kết luận sẽ ở một trong ba mức:** ✅ Chạy được (vá nhẹ rồi dùng) · ⚠️ Chạy được có điều kiện (phải vá hạng Chặn trước khi giao cho người khác) · ❌ Chưa chạy được (kiến trúc còn lỗ ở tầng chốt sản phẩm).

---

## 8. Rủi ro khi chạy test và cách chặn

| Rủi ro | Cách chặn |
|---|---|
| Phá việc của phiên đang làm ở `mazii-arch` | Chạy hoàn toàn trong bản test riêng; không đụng nhánh gốc |
| Phép thử "làm bẩn" để lại rác | Sao lưu file trước khi sửa, hoàn tác bằng bản sao (**không** dùng lệnh git khôi phục — sẽ nuốt luôn thay đổi khác) |
| Gọi nền tảng phát sinh tiền hoặc ghi ra ngoài | Chỉ dùng lệnh đọc. Riêng số liệu phân tích iOS: một số lệnh **tự tạo yêu cầu báo cáo mới bên Apple** — cần Leader chốt (mục 9) |
| Kết quả bị nhiễu vì cổng đang đỏ sẵn | Giai đoạn 0 đóng dấu nợ có sẵn trước, không tính vào điểm |
| Nhánh gốc chạy tiếp trong lúc test | Bài test chốt tại một commit cố định, ghi rõ trong biên bản |

---

## 9. Ba việc cần Leader chốt khi duyệt

1. **Phạm vi:** chạy đủ 6 giai đoạn (~11 giờ) hay chỉ lõi — Giai đoạn 0 + 1 + 2 + 5 (~7 giờ, trả lời được 5/8 câu, bỏ tầng danh mục và bài thi thêm sản phẩm)?
2. **Số liệu phân tích iOS:** một số lệnh đọc của Apple sẽ **tự gửi yêu cầu tạo báo cáo mới** cho app nếu app đó chưa có. Cho phép (test được đủ 3 nhà Apple) hay chỉ dùng lệnh đọc thuần (danh sách app, đánh giá — vẫn chứng minh được định tuyến nhà, nhưng nông hơn)?
3. **Sau test:** giao biên bản rồi dừng, hay vá luôn hạng Chặn trong cùng đợt?

---

## 10. Thời lượng

| Giai đoạn | Thời gian | Ghi |
|---|---|---|
| 0 — Dựng nền + chụp mốc | 30 phút | |
| 1 — Cách ly | 2 giờ | Chạy song song được |
| 2 — Đường ống thật | 3–4 giờ | Phần dài nhất, 2 lượt skill |
| 3 — Danh mục + Apple | 2 giờ | Chạy song song với giai đoạn 1 được |
| 4 — Hồi quy + bài thi | 2 giờ | |
| 5 — Đối chứng âm | 45 phút | |
| 6 — Biên bản | 1 giờ | |
| **Tổng** | **~11 giờ máy** | Rút gọn còn ~7 giờ nếu bỏ giai đoạn 3 và 4 |
