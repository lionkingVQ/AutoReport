# Data Storytelling — Tầng kể chuyện và trung thực của biểu đồ

> Reference cho `visualizer` khi dựng bất kỳ chart nào, và cho `the-evil` khi phản biện bản visual.
> Nguồn phương pháp: chartosaur.com (playbook "Present With Data" + blog case study), Washington Post / The Economist / Redfin / NBC chart teardowns.

---

Tầng này trả lời câu **"chart nói gì"** — khác với `SKILL.md` trả lời câu "chart trông thế nào". Một chart đẹp mà tiêu đề sai hướng thì tệ hơn một chart xấu mà tiêu đề đúng.

## 1. Power title — tiêu đề nói KẾT LUẬN, không nói tên chỉ số

Tiêu đề chart là **câu insight đầu tiên** người xem đọc, và với phần lớn người xem là câu **duy nhất** họ đọc. Vì vậy:

| Sai | Đúng |
|---|---|
| "Reach theo tháng" | "Reach rơi một nửa từ T5, do tắt 2 pillar chính" |
| "CR theo thị trường" | "Indonesia là thị trường duy nhất CR còn tăng sau tăng giá" |
| "Doanh thu 2026" | "Doanh thu giữ mức, nhưng toàn bộ tăng trưởng đến từ 1 gói" |

**Luật:**

- Tiêu đề là **câu khẳng định**, 6–12 từ, nói ra kết luận.
- **Phụ đề** nói *đo cái gì, so với cái gì, đơn vị gì, kỳ nào*. Tiêu đề để kết luận, phụ đề để kiểm chứng.
- Mỗi chart **đúng 1 điểm chính**. Không nói được trong 1 câu → chart đang gánh 2 chuyện, tách ra.
- **Ranh giới trung thực:** power title chỉ được đi xa đúng bằng mức data đỡ được. Vượt qua là bắt đầu lừa người đọc. Câu tiêu đề nào nghe hay hơn mức số liệu cho phép → hạ xuống.
- **Ranh giới GIỌNG:** nói kết luận ≠ nói cho kêu. Thanh ghi mặc định là **nghiệp vụ** — khuôn `[chủ thể] + [chỉ số] + [hướng/mức CÓ SỐ] + [kỳ]`. Bảy thủ pháp văn vẻ bị cấm (nhân cách hoá · kịch tính hoá · từ vựng cảm xúc/thắng-thua · cường điệu + lượng từ mơ hồ · số viết bằng chữ · câu cụt/vế treo · tỉ lệ kể theo lối truyện) — chi tiết và cổng máy S9 ở [`../SKILL.md`](../SKILL.md) §2.0. Giọng cảm xúc chỉ mở khi chủ thể báo cáo là **người dùng**.

Ba ví dụ ở bảng trên đều đúng giọng nghiệp vụ. Ba ví dụ dưới là kiểu **sai giọng dù đúng kết luận** — lấy từ báo cáo Sản phẩm X T9/2026, chính chỗ luật này ra đời:

| Sai giọng (vẫn nói kết luận) | Đúng giọng |
|---|---|
| "Sản phẩm X đang mua iPad Mỹ, rồi mất 6 trên 10 người ngay ngày đầu" | "UAC Mỹ: 79% install là iPad; 69% rời app trong ngày đầu (T9/2026)" |
| "Sản phẩm X thắng ở những câu tìm gần như không ai gõ" | "49/53 vị trí Top 10 nằm ở từ khoá có lượt tìm dưới 100/tháng" |
| "Một trăm người cài, bốn người ở lại" | "Giữ chân D7 = 4,0% (n=2.480)" |

### Tiêu đề là một QUYẾT ĐỊNH KHUNG, không phải nhãn

Cùng một chart, đổi tiêu đề là đổi cái người ta thấy: "Vì sao chỉ số sụp?" đẩy mắt đi tìm đoạn giảm; "Chỉ số ổn định đến đâu?" đẩy mắt đi tìm đoạn phẳng. Nên tiêu đề phải qua bài test dưới.

## 2. Ba bài test bắt buộc trước khi chốt tiêu đề và mốc thời gian

### Test 1 — Viết tiêu đề NGƯỢC lại trước

Trước khi chốt hero statement và mọi chart title: **viết ra tiêu đề trái ngược**, rồi hỏi data có đỡ được nó không.

- Data **không** đỡ được → tiêu đề gốc là một *phát hiện*. Giữ.
- Data **cũng** đỡ được → tiêu đề gốc là một *lựa chọn khung*, không phải phát hiện. Phải hoặc đổi tiêu đề trung tính hơn, hoặc show cả hai mặt.

Ghi cả 2 tiêu đề vào design plan ở Bước 1 của SKILL.md.

### Test 2 — Chất vấn cửa sổ thời gian

**Vì sao chart bắt đầu ở đúng mốc đó?** Câu trả lời "vì nhìn gọn hơn" hoặc "vì data có từ đó" **bị loại**. Phải có lý do nội dung: đầu chu kỳ kinh doanh, mốc đổi giá, mốc ra tính năng, cùng kỳ năm trước.

- Điểm đầu chuỗi **không được là một ngày bất thường** — bắt đầu ở đỉnh/đáy dị biệt sẽ bẻ toàn bộ đường xu hướng. Kiểm bằng `scripts/anomaly_scan.py` trước khi chốt mốc.
- Đổi mốc bắt đầu mà kết luận đổi theo → nêu rõ trong phụ đề, đừng chọn im lặng cái mốc có lợi.

### Test 3 — Nêu giả định ra tiếng trước khi phân tích

Viết ra giả định ban đầu ("em nghĩ reach giảm vì đổi pillar") **trước** khi mở data. Nếu kết luận cuối trùng khít giả định ban đầu và không có bước nào phản chứng → nghi ngờ chính mình, không phải nghi ngờ data.

## 3. Trước khi gọi một cú giảm là "vấn đề" — loại 7 khả năng

Một cái dốc xuống trên chart **không tự động là chuyện phải xử lý**. Bảy khả năng dưới phải loại xong mới được viết ngôn ngữ vấn đề:

| # | Khả năng | Cách loại |
|---|---|---|
| 1 | **Mùa vụ** | So cùng kỳ năm trước, không so tháng liền kề |
| 2 | **Nhiễu tự nhiên** | Chỉ số vốn nhảy ±5%/tuần thì tuần này nhảy 7% không phải câu chuyện. Xem biên độ dao động lịch sử trước |
| 3 | **Sự cố một lần** | Một ngày xấu lẻ, tự về mức cũ ngay sau đó |
| 4 | **Cả thị trường cùng giảm** | Đối thủ cũng giảm → chuyện của ngành, không phải của mình |
| 5 | **Nhu cầu bị kéo về trước** | Sale/deadline kỳ trước hút đơn về sớm → kỳ này rỗng một cách nhân tạo |
| 6 | **Đổi cách đo** | Đổi cửa sổ attribution, đổi tracking, nền tảng đổi cách tính |
| 7 | **Data chưa đầy** | Ngày cuối chuỗi còn đang điền — Play Console thường trễ nhiều ngày |

Chưa loại hết mà đã viết "sụt", "mất đà", "báo động" là chạy trước data. Khả năng 7 đặc biệt hay dính: **cắt bỏ những ngày cuối chưa chốt số**, hoặc tô nhạt + ghi "chưa đủ ngày".

## 4. Discovery hay Direction — chọn một, không phục vụ cả hai

Cùng một bộ data, hai loại người xem hỏi hai câu khác nhau, và **không có thiết kế nào trả lời tốt cả hai**:

| | **Direction** (Editorial / Overview) | **Discovery** (Deep Dive) |
|---|---|---|
| Người xem hỏi | "Cái này có đáng làm không, đi hướng nào?" | "Con số chính xác của hạng mục X là bao nhiêu?" |
| Tiêu đề | Power title, nói kết luận | Tiêu đề mô tả: đo cái gì trên tập nào |
| Mã hoá | Một mẫu hình chung, hạng mục lẻ là phụ | Từng điểm đọc được, trích dẫn được |
| Nhãn số | Chỉ nhãn ở điểm có ý nghĩa | Số đầy đủ, bảng đi kèm |
| Ghi chú phương pháp | Ngắn, ở footer | Đầy đủ, ngay cạnh chart |
| Màu | Dẫn mắt về 1 chỗ | Phân biệt hạng mục |

Chọn xong thì **cam kết hẳn**, đừng làm bản lai — bản lai không ai dùng được.

## 5. Dẫn mắt (guide the eye)

- **Xám hoá phần còn lại, tô màu đúng cái đang nói.** Bảy đường cùng màu = không đường nào quan trọng. Bảy đường xám + một đường màu = người xem biết nhìn đâu trong 1 giây.
- **Dữ liệu thô để mờ, đường tổng hợp để đậm.** Giữ điểm raw ở opacity thấp (bằng chứng vẫn còn đó) và để đường trung bình/xu hướng chiếm ưu thế thị giác. Không xoá bằng chứng, chỉ hạ nó xuống.
- **Nhãn inline cạnh đường, không legend box.** Mắt không phải đi tra đối chiếu.
  *Ngoại lệ:* khi buộc phải có key (màu mang nghĩa hai chiều, ví dụ xanh = lợi cho bên mua / đỏ = lợi cho bên bán), đặt key **ngay dưới tiêu đề** — người xem biết luật mã hoá TRƯỚC khi mắt tới các điểm dữ liệu.
- **Đường tham chiếu phải được gán nghĩa ngay trên chart.** Không để trơ mốc `1.0`; ghi thẳng "1.0 = mức trung bình". Thang số trừu tượng mà không neo nghĩa thì người xem bỏ qua.
- **Trục nên bỏ phép tính trong đầu.** Đừng bắt người xem tự trừ. Nếu ý nghĩa là "bao lâu trước/sau một mốc", hãy ghi thẳng "3 tháng trước khi tăng giá / 3 tháng sau" thay vì để số âm.
- **Gridline:** mặc định bỏ. *Ngoại lệ:* chart về phân bố/độ phân tán (beeswarm, strip, scatter dày) thì giữ gridline **opacity thấp** — bỏ hẳn làm người xem mất mốc đọc. Nhãn trục có thể đặt **trên đầu gridline** thay vì bên trái để tiết kiệm bề ngang cho màn nhỏ.

## 6. Annotation — đặt chú thích ĐÚNG CHỖ câu chuyện xảy ra

- Chú thích nằm **ngay tại đoạn đường làm cái việc đó**, không nằm ở caption xa bên dưới. Đoạn đi lên có chú thích giải thích vì sao lên; đoạn rơi có chú thích giải thích vì sao rơi.
- Tiêu chuẩn đạt: **người không biết đọc scatter/beeswarm vẫn nắm được câu chuyện** chỉ nhờ tiêu đề + chú thích trên chart.
- Tối đa 2 chú thích/chart, cho đỉnh hoặc đáy. Nhiều hơn là đang viết bài trong chart.
- Chú thích phải nói **nguyên nhân hoặc hệ quả**, không nói lại con số đã có trên trục.

## 7. Small multiples — chia nhỏ thay vì nhồi một chart

Nhiều hơn 4 series trên một chart → chuyển sang **small multiples**: một lưới chart nhỏ cùng kiểu, mỗi ô một hạng mục.

- **Bắt buộc dùng chung một thang trục** cho mọi ô. Mỗi ô một thang riêng là cái bẫy đã bắt cả những bản viz tốt — hai ô nhìn giống nhau nhưng biên độ chênh 3 lần.
- Sắp xếp theo **giá trị hoặc theo mức biến động**, không theo alphabet.
- Ô nào là câu chuyện chính → tô màu, các ô còn lại xám (mục 5).
- Mỗi ô: nhãn ngắn + 1 số chốt. Không trục, không nhãn lặp lại 12 lần.

## 8. Khi nào BẢNG thắng CHART

Không phải data nào cũng cần vẽ. Dùng bảng khi:

- Người xem cần **tra số chính xác**, không cần thấy hình dạng.
- Ít hàng (≤12) và nhiều cột chỉ số **khác đơn vị nhau** — chart sẽ phải bịa trục.
- Có nhiều loại nội dung cùng lúc: số, trạng thái, ghi chú, đường link.
- Cần trích dẫn lại từng dòng ở nơi khác.

**Bảng + sparkline** là dạng lai tốt cho báo cáo định kỳ: mỗi hàng một chỉ số, sparkline nhỏ cho hướng đi, số ở cột cạnh cho mức. Lưu ý: **sparkline cho hướng, không cho độ lớn** — luôn phải có cột số bên cạnh, đừng để sparkline đứng một mình.

Bảng vẫn phải theo craft: `tabular-nums`, số căn phải, nhãn căn trái, hairline chia dòng, không kẻ ô đầy đủ.

## 9. Mười kỹ thuật bóp méo — cấm dùng, và phải soi khi đọc chart người khác

| # | Kỹ thuật | Cơ chế | Bản trung thực |
|---|---|---|---|
| 1 | **Cắt trục** | Trục giá trị không từ 0 → chênh 1% trông như chênh 100% | Bar/area luôn từ 0. Line được cắt nhưng phải ghi rõ |
| 2 | **Hai trục y** | Hai thang khác nhau ghép lại tạo tương quan giả | Một thang duy nhất, hoặc index cả hai về 100 tại kỳ gốc |
| 3 | **Chọn cửa sổ thời gian** | Bắt đầu ở một điểm dị biệt làm xu hướng biến mất | Mở rộng kỳ; chất vấn mốc bắt đầu (mục 2) |
| 4 | **Cherry-pick bằng phương pháp đo khác nhau** | So A đo cách này với B đo cách khác rồi kết luận A hơn | Cùng điều kiện đo. **Rủi ro cao trong repo này**: các nguồn số có định nghĩa khác nhau — trộn chúng trong một chart so sánh là dính đúng lỗi này |
| 5 | **Gridline lệch khoảng** | Khoảng gridline không đều → tỉ lệ bị bóp | Khoảng đều, đếm lại số vạch khớp thang |
| 6 | **Small multiples khác thang** | Mỗi ô một thang, mắt tưởng cùng biên độ | Dùng chung thang (mục 7) |
| 7 | **Diện tích thay chiều dài** | Bubble/hình khối mã hoá giá trị bằng diện tích, mắt đọc sai gấp nhiều lần | Dùng chiều dài (bar) hoặc vị trí (dot); bubble phải có legend kích thước |
| 8 | **Cắt lấy khúc đẹp** | Chỉ vẽ 6 kỳ cuối đang đi lên của một chuỗi đã đi xuống nhiều năm → trông như đà tăng | Vẽ cả chuỗi, **tô nền vùng đang được nói** để vừa nhấn vừa không che bối cảnh |
| 9 | **Bỏ bớt hạng mục** | Rút một cột ra khỏi bộ so sánh (thường là cột phá vỡ kết luận) | Giữ đủ bộ; nếu buộc phải lược thì vẽ **cột bóng gạch chéo** để người xem biết có thứ bị lược |
| 10 | **Trục kéo quá cao** | Trục lên 800 khi data nằm 100–135 → mức tăng 35% trông phẳng lì | Trục vừa với biên độ data. Đây là **mặt ngược của lỗi 1**: kéo trục quá rộng cũng là bóp méo, chỉ theo hướng làm nhẹ đi. Với bar vẫn phải từ 0; với line/index thì chọn khoảng khít với dữ liệu |

Kỹ thuật số 4 là kỹ thuật **khó bắt nhất** vì chart vẫn vẽ đúng — cái sai nằm ở chỗ hai con số không so được với nhau. Trước mỗi chart so sánh, hỏi: **hai số này có được đo cùng một cách không?**

Lỗi 1 và lỗi 10 là một cặp: **trục quá chật thì phóng đại, trục quá rộng thì che lấp.** Cả hai đều làm người xem cảm nhận sai mức thay đổi. Trục đúng là trục khít với biên độ thật của dữ liệu, và với bar/area thì mốc dưới phải là 0.

### Quy ước vẽ khi cú giảm có nguyên nhân đã biết

Sau khi loại 7 khả năng ở mục 3, nếu nguyên nhân là **mùa vụ hoặc một sự kiện đã biết**, đừng chỉ ghi chú bằng chữ — **tô nền dọc vùng thời gian đó** (dải màu nhạt, opacity thấp) kèm nhãn ngắn ("Tết", "tắt 2 pillar", "đổi cách đo"). Người xem thấy ngay cú giảm nằm trong vùng có lời giải thích, và không đọc nó thành vấn đề vận hành.

## 10. Tín nhiệm — thứ làm mất lòng tin lặng lẽ

Mỗi chart phải trả lời được, ngay trên hoặc sát nó:

- **Nguồn** — file/hệ thống nào ra số này (link tương đối clickable).
- **Đơn vị** — trục có đơn vị, không để số trơ. `%` và số tuyệt đối không dùng lẫn.
- **Kỳ** — chính xác từ ngày nào đến ngày nào, kèm "số đến ngày X" nếu nguồn còn trễ.
- **n** — cỡ mẫu khi vẽ tỉ lệ. `n < 30` thì ghi ngay cạnh chart.
- **Cách tính** — chỉ số derive (CPI, CR, Me/Re, ARPPU) ghi công thức trong phụ đề hoặc footnote.
- **Chính tả** — sai chính tả trên chart làm mất lòng tin nhanh hơn sai số liệu, vì nó là thứ ai cũng thấy.

## 11. Chuyển động: trang trí hay là chính data?

Phân biệt hai loại, đừng lẫn:

- **Chuyển động trang trí** (reveal khi cuộn, số đếm lên, đường vẽ vào) — thuộc núm Motion ở SKILL.md, có thể tắt hết mà không mất thông tin.
- **Chuyển động là mã hoá** — khi thứ cần kể chính là *diễn biến theo thời gian* và bản tĩnh không kể được (dòng chảy theo giờ, lan theo ngày). Lúc đó animation là data, không phải hiệu ứng.

Chuyển động dạng mã hoá chỉ đạt khi: nền tối giản, không có gì khác cạnh tranh chú ý; ưu tiên **mẫu hình chung** thay vì chính xác từng đơn vị; có thể tạm dừng và tua; và **luôn kèm một bản tĩnh** cho người mở bằng máy yếu hoặc bật giảm-chuyển-động.

---

## Checklist rút gọn — chạy trước khi giao bản visual

**Câu chuyện**
- [ ] Đã khai thanh ghi (`nghiep-vu` mặc định / `dien-giai` chỉ khi chủ thể là người dùng) và toàn bộ chữ trên trang theo đúng thanh ghi đó
- [ ] Mỗi chart có power title dạng câu khẳng định 6–12 từ, nói kết luận
- [ ] Phụ đề nói đo gì / so với gì / đơn vị / kỳ
- [ ] Đã viết tiêu đề ngược lại và data không đỡ được nó
- [ ] Mốc bắt đầu có lý do nội dung, và không phải ngày dị biệt
- [ ] Với mỗi cú giảm được gọi là vấn đề: đã loại 7 khả năng ở mục 3
- [ ] Đã chọn Discovery **hoặc** Direction, không lai

**Thị giác dẫn hướng**
- [ ] Đúng một thứ được tô màu trong mỗi chart, phần còn lại xám
- [ ] Dữ liệu thô mờ, đường tổng hợp đậm
- [ ] Nhãn inline, không legend box (hoặc key nằm dưới tiêu đề nếu buộc phải có)
- [ ] Đường tham chiếu được gán nghĩa ngay trên chart
- [ ] Chú thích nằm tại chỗ câu chuyện xảy ra, ≤2 cái, nói nguyên nhân/hệ quả
- [ ] > 4 series → đã chuyển small multiples dùng chung thang

**Trung thực**
- [ ] Bar/area trục từ 0; line cắt trục thì ghi rõ
- [ ] Không hai trục y
- [ ] Gridline khoảng đều (hoặc đã bỏ)
- [ ] Mọi số trong một chart so sánh đều đo cùng một cách
- [ ] Không mã hoá giá trị bằng diện tích mà thiếu legend kích thước
- [ ] Kỳ đã normalize độ dài; ngày chưa chốt số đã cắt hoặc tô nhạt

**Tín nhiệm**
- [ ] Mỗi chart có nguồn, đơn vị, kỳ
- [ ] `n` ghi rõ khi vẽ tỉ lệ, cảnh báo khi n < 30
- [ ] Chỉ số derive có công thức
- [ ] Đã đọc lại chính tả toàn bộ nhãn và tiêu đề
