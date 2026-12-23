# Analysis Integrity — 8 cổng bắt buộc trước khi kết luận

> Reference dùng chung cho MỌI skill/agent phân tích số. Tự chứa (fan-out agent không nạp CLAUDE.md vẫn dùng được).
> File này KHÔNG nói về format báo cáo (đó là [`report-structure-v2.md`](report-structure-v2.md)) — nó nói về **quy trình phân tích**: lấy dữ liệu gì, được kết luận gì, và cái gì bị cấm gọi là sự thật.
> Sinh ra từ 13 lần Leader MKT phải chỉnh lại quy trình phân tích trong một phiên (21–22/08/2026). Mỗi cổng ghi kèm lỗi thật đã xảy ra để wording không trượt khỏi root cause.

---

## Cách dùng

Tám cổng dưới đây là **điều kiện xuất bản**, không phải gợi ý. Trước khi viết bất kỳ câu kết luận (chat, report, dashboard, artifact), soát đúng cổng liên quan. Cổng nào chưa qua → **chưa được viết câu đó**, làm cho qua trước.

| Cổng | Chặn lỗi gì | Câu hỏi tự đặt |
|---|---|---|
| [1](#cổng-1--suy-ra-được-không) | Khai "không có dữ liệu" khi có | Trường này suy ra được từ cột nào đang có? |
| [2](#cổng-2--tầng-bằng-chứng) | Gọi suy diễn là hành động đã làm | Câu này là **bản ghi** hay **suy diễn**? |
| [3](#cổng-3--tự-kiểm-trước-khi-hỏi) | Dừng ở giả thuyết, đẩy việc kiểm cho người đọc | Dữ liệu trên đĩa có kiểm được giả thuyết này không? |
| [4](#cổng-4--preflight-trước-khi-cộng) | Số phồng, cộng trùng, trộn độ hạt | Hai file này có cùng độ hạt, đơn vị, phạm vi, snapshot? |
| [5](#cổng-5--phạm-vi-báo-cáo) | Đưa vào bảng thứ không thuộc mục đích report | Dòng này có cùng mục tiêu với chỉ số đang tối ưu? |
| [6](#cổng-6--dữ-kiện-lịch-và-dữ-kiện-kb-theo-năm) | Neo phân tích vào một dữ kiện sai | Mốc này lấy từ nguồn CÓ NGÀY, kiểm hôm nay chưa? |
| [7](#cổng-7--đã-kiểm-phải-đo-thứ-người-đọc-thấy) | Báo "đã kiểm" dựa trên dấu hiệu gián tiếp | Em đã đo chính thứ người đọc nhìn thấy chưa? |
| [8](#cổng-8--kỷ-luật-trước-khi-đụng-dữ-liệu-uauserinstall) | Phân tích trên dữ liệu chưa hiểu định nghĩa, chưa lọc dị thường | Em đã đọc định nghĩa cột và quét dị thường của năm nền chưa? |

---

**Cổng nào đã có kiểm bằng máy (chỉ nhắc, `scripts/report_lint.py`, cụm ở `config/report_lint.json` → `analysis_gates`):** cổng 1 → W18 (câu phủ định dữ liệu không kèm địa chỉ dữ liệu) · cổng 2 → W14 (nhãn hành động) và W19 (khẳng định mạnh thiếu bằng chứng) · cổng 3 → W13 (đẩy việc kiểm cho người đọc) · cổng 6 → W21 (thứ không khớp ngày) · nhãn 🟢 Verified → W20. Cổng 4, 5, 7, 8 cần phán đoán ngữ cảnh nên vẫn chỉ dựa vào việc soát tay trước khi kết luận. Lời chỉnh mới của Leader được `scripts/correction_capture_hook.py` nhắc đưa thành luật/cổng — lỗi phát hiện được bằng máy thì thêm check chứ đừng thêm câu chữ.

---

## Cổng 1 — Suy ra được không

**Lỗi thật:** khai "Play Console không lấy được lượt xem trang theo từng thị trường", "Google Ads không tách được nền tảng", "phải snapshot giá thầu hằng ngày mới phân tích được việc cắt từ khoá" — cả ba đều sai: dữ liệu nằm sẵn trên đĩa hoặc suy ra được từ cột đang có.

**Vì sao cổng cũ không đỡ được:** mọi cổng data-gap hiện có (P0 Rule 3, §Report completeness, data-registry, pre-analysis-checklist) kiểm ở **hạt FILE** — "file có tồn tại không". Lỗi lại xảy ra ở **hạt CỘT** và **hạt SUY RA**: file có trên đĩa, registry đọc đủ, mà vẫn kết luận thiếu.

**Cổng — trước khi viết bất kỳ câu phủ định về dữ liệu** ("không có", "không tách được", "cần thêm dữ liệu", "cần snapshot mới làm được", "nền tảng X không có tầng Y"), làm đủ 3 bước và **dán bằng chứng vào cùng dòng**:

1. **Liệt kê CỘT, không chỉ liệt kê file.** Mở header thật của file liên quan (`python -c "import csv,sys; print(next(csv.reader(open(p,encoding='utf-8-sig'))))"`). Bảng registry chỉ ghi thư mục/kỳ/dung lượng — nó không biết trong file có cột gì.
2. **Hỏi suy-ra-được:** trường đang cần có tính được từ cột đang có không? Ba đường hay bị bỏ:
   - **Quy ước đặt tên** — token trong tên campaign/ad group/creative (nền tảng, thị trường, loại campaign, chiến dịch). Suy diễn hợp lệ, **phải dán nhãn là suy diễn** (xem cổng 2), và bị nguồn breakdown thật ghi đè khi có.
   - **Chuỗi theo ngày** — bật/tắt/đổi mức chi/đổi giá thầu đều đọc được từ chuỗi ngày của chính chỉ số đó (chi theo ngày, giá thầu theo ngày, thứ hạng theo ngày). Đây là **quan sát**, không phải bản ghi (cổng 2).
   - **Lịch sử cài đặt** — file lịch sử thay đổi của kênh, cột `*Modified`/`modificationTime`/giá thầu trong bản xuất portfolio, sổ hành động `knowledge-base/actions/`.
3. **Vét đường lấy trước khi đề xuất làm tay.** Thứ tự bắt buộc: CSV có sẵn → script trong `scripts/` → MCP/API đã nối → gọi skill `extractor`. **Chỉ khi cả bốn đường đã thử và fail** mới được nói tới xuất tay từ giao diện, và phải kèm lỗi nguyên văn của từng đường.

**Phát biểu phủ định về NỀN TẢNG** (kiểu "store X không có tầng chỉ số Y") nặng hơn: chỉ viết sau khi có **ít nhất hai** trong ba bằng chứng, kèm ngày kiểm — (a) header thật của bản xuất tương ứng, (b) phản hồi thật của API/MCP phân biệt được "không tồn tại" với "không có quyền", (c) tài liệu chính thức của nền tảng. Viết trong ngoặc, viết trong plan, viết như tiền đề của một công thức phễu — vẫn tính là phát biểu.

---

## Cổng 2 — Tầng bằng chứng

**Lỗi thật:** bảng "hành động đã triển khai" ghi "Đổi ngân sách −34,1%" và "Tắt campaign `<tên campaign>`" — cả hai đều **suy từ chi tiêu**, không có bản ghi cài đặt nào. Kênh tìm kiếm thường không tiêu hết ngân sách đặt ra; chi giảm không phải hành động. Cùng họ: gọi ngày không có chi là "lỗi dữ liệu" khi đó là gián đoạn thanh toán.

**Cổng — mọi phát biểu về một THAY ĐỔI phải mang đúng một trong bốn nhãn, không được lẫn:**

| Tầng | Nguồn | Được viết là | Ví dụ |
|---|---|---|---|
| **T1 — Bản ghi cài đặt** | lịch sử thay đổi của kênh (có giá trị cũ → mới + người thực hiện), cột giá thầu/`*Modified` trong bản xuất, log đẩy store, ghi chú phát hành của store | "đã triển khai" | `tCPA 9.000 → 10.800` · `Bid từ khoá X 25 → 40` · `Mở bản 6.8.38 (10%)` |
| **T2 — Quan sát từ chỉ số** | chuỗi chi/lượt theo ngày, cơ cấu chi trong kênh | "quan sát", "chi tiêu đổi", "ngừng chi" — **CẤM** "đã tắt", "đã đổi ngân sách", "đã kill" | `Chi tiêu đổi −34,1%` · `Ngừng chi từ 08/07` |
| **T3 — Lời kể** | user/PIC trả lời trong chat, sổ hành động không có giá trị cũ→mới | "theo [vai] xác nhận" + vẫn phải đối chiếu T1 nếu có nguồn T1 | "Team báo đã tăng ngân sách" |
| **T4 — Suy diễn có dán nhãn** | quy ước đặt tên, phân bổ theo tỉ trọng, proxy | "suy từ [nguồn]" | nền tảng suy từ tên campaign |

Bốn mệnh lệnh:
1. **Bảng "đã triển khai" chỉ nhận T1.** T2/T4 xuống một khối riêng, tiêu đề nói rõ *không phải hành động*. T3 chỉ vào bảng khi không có nguồn T1 cho việc đó, và ghi rõ là lời kể.
2. **Mỗi dòng có cột nguồn bản ghi.** Không có cột đó thì bảng không được gọi là "đã triển khai".
3. **Không thăng cấp bằng chứng.** Một câu trả lời có/không trong chat (T3) không biến thành T1; chi giảm (T2) không biến thành "đã tắt" (T1).
4. **Chi = 0 không mặc định là lỗi dữ liệu.** Thứ tự xét: gián đoạn thanh toán / nền tảng ngừng phân phối / hết ngân sách theo ngày → rồi mới tới lỗi dữ liệu. Khi có ngày chi = 0 trong kỳ: chuẩn hoá theo **ngày có chi** rồi mới so kỳ, và ghi rõ trong methodology.

---

## Cổng 3 — Tự kiểm trước khi hỏi

**Lỗi thật:** viết "giả thuyết: có thể team đã cắt nhóm từ khoá — cần kiểm tra thêm" trong khi chi theo ngày từng từ khoá và lịch sử giá thầu đều nằm sẵn trên đĩa, kiểm được ngay trong lượt đó.

**Vì sao lỗi vẫn xảy ra dù CLAUDE.md P0 Rule 6 đã cấm outsource nguyên nhân:** chính skill runtime ra lệnh ngược — "hỏi user về TẤT CẢ anomaly trước khi viết report" + cấp sẵn nhãn "[CẦN XÁC NHẬN VỚI PIC]". Khi rule chung và rule skill đánh nhau, rule skill thắng vì nó ở ngay trong quy trình đang chạy.

**Cổng — trước khi viết chữ "giả thuyết", "có thể", "cần kiểm tra", "cần xác nhận", hoặc mở AskUserQuestion về nguyên nhân:**

1. **Chạy phép thử trên đĩa trước.** Với mỗi anomaly, dò ĐỦ ba nguồn: (a) lịch sử thay đổi cài đặt của kênh/store; (b) chuỗi theo ngày ở tầng dưới (campaign → nhóm quảng cáo → từ khoá / nguồn traffic → thị trường); (c) sổ hành động `knowledge-base/actions/` + sự kiện mùa vụ đã verify.
2. **Chỉ phần dư mới được thành câu hỏi.** Đã tìm ra nguyên nhân bằng số → viết nguyên nhân kèm số, KHÔNG viết giả thuyết. Còn dư → câu hỏi phải hỏi **cái không có trong dữ liệu** (ví dụ "quyết định dừng là chủ đích hay do hết ngân sách"), KHÔNG hỏi "theo anh do A hay B".
3. **Ngưỡng hỏi user (biến động lớn không giải thích được) chỉ mở sau khi bước 1 đã cạn** — và câu hỏi phải kèm cái mình đã loại trừ bằng số.
4. **Giả thuyết chỉ hợp lệ khi nêu được TRƯỜNG DỮ LIỆU CÒN THIẾU + nguồn lấy nó.** "Cần kiểm tra thêm" trơ trọi = chưa làm xong việc, không phải caveat.
5. **Độ sâu trong báo cáo dừng ở mức chỉ đường**: "hụt ở [tầng] [tên đơn vị], [số]" — đủ để người đọc biết đi đâu double-check. Toàn bộ phân rã chi tiết là việc của quá trình phân tích, không đổ lên báo cáo.

---

## Cổng 4 — Preflight trước khi cộng

**Lỗi thật (bốn cái trong một phiên):** (1) cộng từ file đã phồng gấp ~2 lần; (2) glob khớp hai bản chụp trùng kỳ → cộng trùng; (3) trộn file theo-ngày với file tổng-tháng → nhóm từ khoá phồng gấp 4; (4) chia tổng xuống các thị trường **chia đều** thay vì theo tỉ trọng chi → sinh thị trường ảo và CPI sai.

**Vì sao cross-check ±2% không bắt được:** nó chỉ kiểm tính nhất quán nội bộ. Tử và mẫu cùng sai một hướng thì tính lại vẫn khớp.

**Cổng — trước khi cộng/join/gộp bất kỳ hai file, khai 5 thuộc tính cho TỪNG file** (ghi vào methodology, không cần in ra báo cáo):

| Thuộc tính | Cách kiểm | Bẫy |
|---|---|---|
| **Độ hạt** | đếm số mốc thời gian phân biệt (`period_start`/`date`) | file tổng-kỳ trông giống file theo-ngày; đặt ngưỡng tối thiểu (ví dụ ≥10 mốc mới coi là theo-ngày) |
| **Snapshot** | nhiều file cùng kỳ khớp một glob | chọn **một** bản chụp mới nhất, KHÔNG glob rồi cộng hết |
| **Đơn vị tiền** | đọc cột `currency` từng file | cộng thẳng hai tệ khác nhau |
| **Phạm vi** | tập app / tập thị trường / đã lọc quảng cáo chưa | file "đã làm sạch" có thể đang phồng — đối chiếu tổng với một nguồn cắt độc lập trước khi tin |
| **Trạng thái đã xử lý** | nguồn đã trừ/đã gán chưa | xử lý hai lần (trừ thứ đã trừ, tách thứ đã tách) |

Hai mệnh lệnh kèm theo:
- **Phân bổ theo tỉ trọng, không chia đều.** Mọi phép chia một tổng xuống nhóm (thị trường, nền tảng, placement, creative) phải theo tỉ trọng của một chỉ số quan sát được (chi, hiển thị, lượt xem) và **ghi rõ dùng tỉ trọng gì**. Chia đều chỉ hợp lệ khi có bằng chứng phân bố thật là đều.
- **Khoá so-sánh-được.** Hai dòng chỉ được xếp chung một bảng xếp hạng khi khớp cả bốn: định nghĩa chuyển đổi × đơn vị tiền × nguồn attribution × độ hạt. Lệch bất kỳ chiều nào → tách bảng, KHÔNG xếp hạng, KHÔNG tính số gộp.
- **Đơn vị tiền là DỮ LIỆU.** Mặc định giữ nguyên tệ của nguồn. Quy đổi chỉ khi (a) người yêu cầu nói rõ, hoặc (b) cần một hình/bảng gộp — và khi quy đổi thì **bắt buộc** nêu tỷ giá + ngày + nguồn tỷ giá, không bịa rate, không âm thầm đổi ở bảng chi tiết.

---

## Cổng 5 — Phạm vi báo cáo

**Lỗi thật:** báo cáo tối ưu kênh paid gộp cả campaign mục tiêu tương tác/branding (nên không có lượt cài), so sánh chéo giữa các kênh, và đối chiếu số kênh với sổ nội bộ — trong khi mục đích của report là **tối ưu từng kênh**, không phải kiểm tra số có khớp nhau.

**Cổng — khai mục đích report TRƯỚC khi chọn dòng đưa vào bảng:**

1. **Lọc theo MỤC TIÊU, không chỉ lọc theo tiền.** Báo cáo tối ưu một chỉ số chỉ nhận đơn vị (campaign/nhóm/nguồn) có mục tiêu chính là chỉ số đó. Đơn vị mục tiêu khác (tương tác, branding, video view, reach) → **khối riêng hoặc caveat + route về bộ phận sở hữu**, KHÔNG vào bảng chỉ số chính, KHÔNG vào phần chốt, KHÔNG nhận đề xuất tăng/giảm ngân sách theo chỉ số không phải mục tiêu của nó. Cổng trọng số tiền không thay được cổng này: campaign branding chi nhiều vẫn qua cổng tiền.
2. **Không so chéo khi mục đích là tối ưu từng kênh.** Mỗi kênh so với chính nó ở kỳ trước. Xếp hạng chéo kênh chỉ làm khi được yêu cầu rõ và khi đã qua khoá so-sánh-được (cổng 4).
3. **Không đối chiếu với sổ nội bộ trong report tối ưu kênh.** Đó là việc của báo cáo hợp nhất/kiểm số, mục đích khác. Khi cần biết độ lệch giữa số kênh tự báo và sổ nội bộ: nêu ở caveat methodology, không biến thành nội dung phân tích.
4. **Độ hạt của số phải khớp Scope khai ở header.** Lát một thị trường thì mọi số trong đó phải ở hạt thị trường đó; số cấp toàn cầu **không được dùng làm proxy** — hoặc bỏ, hoặc đặt ở khối riêng có nhãn "toàn app".
5. **Mỗi dòng (thị trường × nền tảng × tính năng/loại/nguồn) chỉ so với CHÍNH LỊCH SỬ của nó.** Mỗi tổ hợp có baseline riêng (vd CR của paywall mở từ một tính năng bị khoá khác CR của tính năng khác), nên so chéo thị trường, nền tảng hay tính năng không chứng minh được dòng nào có vấn đề. Đánh giá từng dòng bằng tuần liền trước, chuỗi theo ngày trong kỳ, lịch sử dài hơn của chính nó khi dữ liệu có. Mỗi dòng vấn đề chỉ nói về MỘT thị trường; KHÔNG viết "thấp hơn [thị trường khác] X%", "thấp hơn trung vị các thị trường khác", "bước rớt nhiều nhất" (xếp bước này hơn bước kia), và không đặt luật tự động gắn cờ dòng theo trung vị của nhóm khác. Chia người dùng của CHÍNH một thị trường theo thiết bị hoặc phiên bản app để chẩn đoán trong cùng dòng thì được. (Xếp hạng chéo theo yêu cầu rõ vẫn theo mục 2 — mục này cấm dùng so chéo làm căn cứ gắn cờ một dòng là có vấn đề.) *Nguồn: Leader MKT, 20/10/2026, báo cáo in-app (paywall/funnel) — bản nháp đầu đặt thị trường này cạnh thị trường kia và tính năng này cạnh tính năng kia: "tại sao lại so sánh cross market, và cross feature luôn, đương nhiên là có những feature sẽ có CR cao hơn rồi".*
6. **Không kết luận XU HƯỚNG từ số blended nhiều thị trường/nguồn — tách trước, kết luận sau.** Trước khi viết "giảm/tăng/đang chững/rủi ro" cho một chỉ số theo tuần của cả app, tách tối thiểu theo (a) thị trường trọng điểm so với phần còn lại và (b) nguồn user (paid so với organic) rồi mới đọc. Tuần mốc có đợt paid đột biến không dùng làm baseline; đặt thêm một mốc không có đợt đó. Số blended chỉ được đứng ở phần chốt/Executive Summary khi kèm bảng tách ngay dưới và nhãn "blended". Số "lần đầu" bị cắt đầu kỳ (user cũ tính như mới ở các tuần đầu) thì nêu rõ tuần nào bị lệch. *Nguồn: Leader MKT, 10/11/2026, báo cáo chất lượng user Color Peek (AA) — "đà giảm 28% người mở Peek lần đầu" là số toàn app; tách ra thì US không giảm (164 → 169), phần giảm dồn vào Indonesia + Việt Nam sau đợt cài `cpc` kết thúc; yêu cầu: "đừng để số blended làm sai lệch đánh giá".*

---

## Cổng 6 — Dữ kiện lịch và dữ kiện KB theo năm

**Lỗi thật:** dùng ngày kỳ thi ghi trong KB làm mốc chuẩn hoá mùa vụ; ngày đó rơi vào thứ Hai trong khi kỳ thi luôn tổ chức Chủ nhật — sai một ngày, kéo lệch cả phần "khử mùa vụ".

**Cổng:**

1. **Mốc lịch phải lấy từ nguồn CÓ NGÀY** (trang chính thức của kỳ thi/lịch nghỉ lễ quốc gia), kiểm tại thời điểm dùng. KB ở mức tháng ("cao điểm T5–T6") **không phải** nguồn ngày.
2. **Kiểm số học ngày–thứ.** Sự kiện có quy luật thứ trong tuần (kỳ thi Chủ nhật, nghỉ lễ theo thứ) → tính thứ của ngày trước khi dùng. Lệch quy luật = dữ kiện sai, không phải ngoại lệ.
3. **Dữ kiện đổi theo năm** (ngày thi, lịch nghỉ, lịch tuyển sinh) phải ghi kèm năm + `valid_until`. Dùng lại dữ kiện năm cũ cho năm mới = lỗi.
4. **KB trái nguồn chính thức → nguồn chính thức thắng**, và phải sửa/flag KB ngay lượt đó, kèm ngày và nguồn.

---

## Cổng 7 — "đã kiểm" phải đo thứ người đọc thấy

**Lỗi thật:** báo "đã tách xong 2 tab, đã kiểm" trong khi trang thật vẫn hiện chồng cả hai khối — phần kiểm chỉ đọc *dấu hiệu gián tiếp* (thuộc tính đã gắn đúng chưa, chữ hai khối có khác nhau không) chứ không **đo cái người đọc nhìn thấy** (khối đó có chiếm chỗ trên trang hay không). Cùng họ: chẩn đoán sai gốc lỗi rồi đi sửa chỗ khác, nên Leader phải hỏi *"có hiểu yêu cầu của anh không vậy?"*.

**Cổng — trước khi viết "đã kiểm / đã xong / đã verify" cho một thứ có hình:**

1. **Đo đầu ra, không đo đầu vào.** Dấu hiệu gián tiếp (thuộc tính/lớp đã set, biến đã gán, hàm đã gọi, log không lỗi) **không phải bằng chứng**. Bằng chứng là **giá trị cuối cùng người đọc nhận**: khối có chiếm chỗ thật không, con số render ra bao nhiêu, đường kẻ có vẽ không, tooltip hiện nội dung gì.
2. **Kiểm đúng cái vừa sửa, ở đúng lát/trạng thái người đọc sẽ mở** — không kiểm ở lát mặc định rồi suy ra các lát còn lại.
3. **Một phát biểu "đã kiểm" phải nói ĐO GÌ.** "Đã kiểm hai tab khác nhau" là vô nghĩa; "khối B chiếm 0 chiều cao khi chọn tab A" là kiểm được.
4. **Kiểm cả trạng thái người dùng đổi** (bấm/chọn/lọc/đổi tab), không chỉ lần tải đầu.

Áp cho mọi output có hình: artifact/dashboard, chart, ảnh store, bảng render. Với báo cáo số: tương đương = **tính lại từ số thô trong chính báo cáo**, không tin số đã ghi.

---

## Cổng 8 — Kỷ luật trước khi đụng dữ liệu UA/User/install

**Lỗi thật (13/04):** một báo cáo phải viết lại nhiều vòng vì ba việc bị bỏ qua cùng lúc — không đọc định nghĩa cột trước khi diễn giải, không quét dị thường của năm nền trước khi so cùng kỳ, và biến đổi lại dữ liệu vốn đã được làm sạch. Không cái nào crash; chúng chỉ làm mọi con số lệch.

**Cổng — làm đủ 5 bước TRƯỚC khi viết dòng phân tích đầu tiên:**

1. **Đọc định nghĩa cột của chính sản phẩm** trước khi diễn giải bất kỳ cột nào: `knowledge-base/data-notes/metric-definitions.md` (cột nào là *lượt cài*, cột nào là *người dùng hoạt động*, cột nào gộp nhiều nguồn), `knowledge-base/data-notes/pre-analysis-checklist.md`, và phương pháp của nền tảng trong `knowledge-base/methodology/`. Đọc theo PHÉP ĐỔI GỐC — xem [product-scope-protocol.md](product-scope-protocol.md).
2. **Quét dị thường của NĂM NỀN trước mỗi phép so cùng kỳ** — bằng lệnh, không bằng mắt:
   `python scripts/anomaly_scan.py --product <MÃ> --year <năm nền> --metric <cột>`.
   Ngày nào vượt trung vị nhiều lần gần như chắc là hiện vật (mua theo lô, sự kiện một lần), không phải nhu cầu thật. ĐỌC DÒNG *"Cửa sổ thực đã đọc"* trong kết quả — đó mới là lát thật, đừng tin tên năm; có cảnh báo `⚠️ THỦNG GIỮA` thì tập quý đang thiếu ở giữa và mọi trung vị tính từ đó đều lệch. Danh sách dị thường đã biết + lượng cần trừ nằm trong checklist của sản phẩm, **không gõ cứng con số vào skill**.
3. **Chuẩn hoá độ dài kỳ khi so liền kỳ.** Tháng 31 ngày so với tháng 28 ngày phải dùng trung bình ngày, không dùng tổng thô. Ghi rõ cách chuẩn hoá trong phần phương pháp của báo cáo.
4. **Không xử lý lại dữ liệu đã được làm sạch.** Nguồn đã tách sẵn User Organic thì KHÔNG trừ thêm phần trả phí lần nữa; cột đã đối chiếu sẵn thì KHÔNG tách thêm. Trừ hai lần là con số âm thầm hụt.
5. **"Không có dữ liệu" phải verify bằng quét theo ngày + đối chiếu chéo**, không kết luận từ việc thư mục trông trống — nhiều thứ nằm sẵn trong bảng theo ngày dưới dạng cụm bất thường. Đây là Cổng 1 áp cho dữ liệu UA.

Cổng này là **điều kiện vào** của mọi phân tích UA/install/User. Bỏ qua nó thì các cổng 2–7 chỉ đang kiểm một con số vốn đã sai từ đầu.

---

## Đối chiếu cổng ↔ lỗi đã xảy ra (để wording không trượt)

| Lần Leader chỉnh | Cổng |
|---|---|
| "có chắc chắn PlayStore không có tầng Impression không?" | 1 |
| "tại sao không lấy số được theo từng thị trường" · "kiểm tra API hoặc MCP trước xem có pull được không đã, chưa dùng UI export vội" | 1 |
| "google ads hoàn toàn có thể tách được platform theo tên campaign" | 1 + 2 (T4) |
| "việc đổi ngân sách này có chắc là đổi ngân sách không, hay nhìn spend để nói?" | 2 |
| "ngày không có spend không phải lỗi data mà là lỗi thanh toán" | 2 |
| "giả thuyết này kiểm định được luôn, tại sao lại yêu cầu user kiểm định" | 3 |
| "output chỉ cần đến mức 'hụt tại [tầng], [tên], [số]'" | 3 |
| số kênh phồng / cộng trùng snapshot / trộn file tháng với file ngày / chia đều theo thị trường | 4 |
| "không so sánh cross network, không so với sổ nội bộ" | 5 |
| "mục tiêu campaign có thể là engagement — những campaign đó không tính vào paid ads report" | 5 |
| "tại sao lại so sánh cross market, và cross feature luôn, đương nhiên là có những feature sẽ có CR cao hơn rồi" (báo cáo in-app, 20/10/2026) | 5 |
| ngày kỳ thi trong KB sai thứ trong tuần | 6 |
| "đã tách 2 tab, đã kiểm" nhưng trang thật vẫn hiện chồng (kiểm bằng dấu hiệu gián tiếp) | 7 |
| công cụ khoá cứng vào một sản phẩm: phát hiện đúng nhưng dừng lại hỏi thay vì tự sửa | CLAUDE.md §Surgical Edits, ngoại lệ có tên |
| báo cáo UA viết lại nhiều vòng: không đọc định nghĩa cột, không quét dị thường năm nền, xử lý lại dữ liệu đã sạch (13/04) | 8 |

---

## File liên quan

- [`report-structure-v2.md`](report-structure-v2.md) — hình thức báo cáo (5 khối, header, checklist pre-output)
- [`data-sourcing-contract.md`](data-sourcing-contract.md) — ai được pull dữ liệu, gọi Extractor thế nào
- [`kb-reading-protocol.md`](kb-reading-protocol.md) — đọc KB trước khi phân tích
- [`knowledge-base/methodology/process-incidents.md`](../../../knowledge-base/methodology/process-incidents.md) — sổ sự cố quy trình
- `knowledge-base/data-notes/pre-analysis-checklist.md` (tri thức riêng sản phẩm — đọc theo PHÉP ĐỔI GỐC, xem [product-scope-protocol.md](product-scope-protocol.md)) — checklist 7 bước trước phân tích UA/install
