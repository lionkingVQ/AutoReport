# Bộ công cụ XU HƯỚNG THỊ TRƯỜNG (market-trends)

> **Loại:** Vận hành (spec + hướng dẫn dùng)
> **Cập nhật:** 22/08/2026 | **Nguồn:** build + live-test 20–21/08/2026, soát lại + vá 22/08/2026 (tách dòng truy vấn từ khoá, khoá ghi song song, chặn locale đoán, chỉ mục lan nhãn, ngưỡng hội tụ)
> **Phạm vi:** PRODUCT-AGNOSTIC. Bộ này đo *một thị trường đang quan tâm gì*, không đo *cái gì liên quan tới sản phẩm nào*. Nó không biết sản phẩm nào tồn tại.

---

## 0. Nguyên tắc — đọc trước khi dùng hoặc sửa

1. **Báo cáo đúng như thị trường đang là.** Thị trường đang sốt một kỳ World Cup thì bảng đứng đầu là thể thao. Đang nóng chuyện chiến sự thì đứng đầu là xung đột. Đang có bão thì đứng đầu là thiên tai. **Không có bước nào lọc bỏ chủ đề vì "không liên quan tới sản phẩm"** — việc nối tín hiệu về một sản phẩm là việc của tầng phân tích phía sau.
2. **"0 dòng" là LỖI, không phải "không có tin"** — và **0 dòng ở MỘT thị trường cũng là lỗi**, không chỉ khi cả lượt chạy trắng. Mọi puller trả mã thoát ≠ 0 nếu có thị trường nào không ra dòng nào (trước đây chỉ xét tổng, nên 19/20 thị trường trắng vẫn thoát 0 và lịch chạy tự động không thấy gì).
3. **Dòng do TRUY VẤN TỪ KHOÁ (`--query`) không phải dòng của thị trường.** Bảng tin đầu trang là mẫu do thị trường tạo ra; truy vấn từ khoá là mẫu do người chạy tự gõ. Bước gộp **loại chúng theo mặc định** và chỉ hiện lại bằng `--include-probe`, khi đó chúng nằm ở ô nguồn RIÊNG (hậu tố `__search`) và không bao giờ cộng chung. Đo trên dữ liệu 21/08: 973/5.249 dòng thô (18,5%) là dòng truy vấn, đủ để một ô nhảy từ 5,7% lên 66,0%; 442 dòng trong đó mang từ khoá của một sản phẩm/ngành cụ thể — tức bảng "thị trường quan tâm gì" đang đọc lại chính câu hỏi của người chạy.
4. **Mọi tỷ lệ in kèm mẫu số.** Mẫu số dưới 30 thì chỉ ghi số tuyệt đối, không ghi phần trăm.
5. **Không cộng hai bảng khác dân số.** Mỗi nguồn có cơ chế lấy mẫu riêng; tỷ trọng chủ đề luôn tính RIÊNG theo từng nguồn và trình song song. Chỉ hợp nhất ở tầng **kết luận** (chủ đề nào xuất hiện ở nhiều nguồn), không hợp nhất ở tầng **số**.
6. **Hội tụ đa nguồn xét ở tầng CHỦ ĐỀ, không ở tầng tên mục.** Đã đo: tên xu hướng của hai nền tảng gần như không bao giờ trùng chữ, vì một bên là truy vấn tìm kiếm còn bên kia là cụm hội thoại. Đặt luật hội tụ ở tầng tên sẽ lọc sạch 100% dữ liệu.
7. **Chỉ thư viện chuẩn của Python** (ngoại lệ duy nhất: Playwright cho nhánh TikTok, import muộn nên thiếu nó không làm hỏng phần còn lại). Người khác `git pull` về là chạy được.
8. **Mọi CSV đọc/ghi bằng `utf-8-sig`.** Thiếu BOM thì cột đầu thành `﻿market` và mọi lệnh lọc theo thị trường trả rỗng **mà không báo lỗi**.
9. **Ghi CSV có KHOÁ, và ghi nguyên tử.** `trendkit.write_signals` đọc–gộp–ghi trong một khoá file (`.lock`) rồi thay file bằng `os.replace`. Không có khoá thì hai lượt chạy song song đè nhau: đo thật 3 tiến trình ghi 1.200 dòng khác nhau → file cuối còn 800 dòng, **mất 33%**, không một dòng lỗi nào. Nhờ khoá này mà chạy nhiều thị trường song song mới an toàn — và đó là cách duy nhất để kéo hàng chục thị trường xong trong ngày.

---

## 1. Bản đồ bộ công cụ

```
config/market_sources.json          ← khai báo NGUỒN theo THỊ TRƯỜNG (báo bản địa, subreddit, ghi đè tham số)
config/topic_taxonomy_universal.json ← bộ luật CHỦ ĐỀ PHỔ QUÁT (18 nhóm, đa ngôn ngữ)
config/markets.json §views.listening ← thị trường nào thuộc nhánh xu hướng
        │
        ▼
scripts/trendkit.py                  ← LÕI: gọi mạng · bóc RSS · lược đồ tín hiệu · phân loại · ghi CSV/manifest
        │
        ├── scripts/news_pull.py               tin báo (Google News theo nước/chủ đề/từ khoá + RSS từng toà soạn)
        ├── scripts/wikipedia_trends_pull.py   lượt xem bách khoa mở (số TUYỆT ĐỐI, danh sách dài)
        ├── scripts/youtube_trends_pull.py     bảng video thịnh hành theo nước
        ├── scripts/reddit_trends_pull.py      bảng nóng cộng đồng
        ├── scripts/gdelt_pull.py              tỷ trọng chủ đề trên báo chí (có mẫu số thật)
        ├── scripts/tiktok_trends_pull.py      hashtag/video thịnh hành theo nước
        ├── scripts/google_trends_pull.py      (đã có trước) bảng "đang lên" + mức quan tâm + từ khoá liên quan
        └── scripts/x_trends_pull.py           (đã có trước) bảng trending của X
        │
        ▼
scripts/market_trends_build.py        ← GỘP + gán nhãn chủ đề + viết báo cáo
        │
        ├── Audited/market-trends/signals_classified_<kỳ>.csv
        ├── Audited/market-trends/topic_share_<kỳ>.csv
        └── Reports/Research/<market|global>/<YYYY>/<MM>/..._market-trends_<kỳ>.md
```

**Phạm vi: `global`** — bộ này đo XÃ HỘI của một thị trường, không thuộc sản phẩm nào. Họ dữ liệu `Market Trends` khai `scope: global` trong `config/data_scopes.json`, hai vùng kết quả (`Audited/market-trends`, `Reports/Research`) khai trong `global_output_dirs` của cùng file — nên tất cả nằm ở GỐC repo, không vào `products/<MÃ>/`. Script lấy đường dẫn qua bộ giải (`raw_dir` / `shared_audited_dir` / `shared_reports_dir`), không gõ cứng: đổi phạm vi là đổi khai báo, không sửa script. Báo cáo sinh ra VẪN khai trường `Sản phẩm` — ghi rõ *Không thuộc sản phẩm nào*.

Dữ liệu thô: `Raw Data/Market Trends/<nguồn>/` (mỗi thư mục có manifest riêng ghi bản đồ năng lực của từng lượt chạy).

---

## 2. Lược đồ tín hiệu — một dòng = một quan sát

Mọi nguồn, bất kể hình dạng gốc, đều ép về đúng bộ cột này (`trendkit.SIGNAL_COLS`):

| Cột | Nghĩa |
|---|---|
| `market` | mã thị trường (hoặc `WORLD`) |
| `source` / `source_detail` | nguồn và nhánh trong nguồn (mục tin, mã ngôn ngữ, tên subreddit, loại bảng…) |
| `observed_at` / `date_utc` | lúc mình quan sát / ngày của tín hiệu |
| `rank` | thứ hạng trong bảng (rỗng nếu nguồn không xếp hạng) |
| `item_raw` / `item_norm` | tên gốc giữ nguyên chữ bản địa / khoá chuẩn hoá để gom cụm liên nguồn |
| `context_text` | câu dài đi kèm (tiêu đề tin, mô tả) — **đây mới là nơi phân loại chủ đề thực sự chạy** |
| `volume_value` / `volume_type` | số đo và loại đơn vị (`pageviews`, `views`, `score`, `articles`, `bucket`, `hours_on_board`, `none`) |
| `lang`, `url`, `extra_json` | ngôn ngữ, đường dẫn, phần riêng của từng nguồn |

Sau khi gộp, `market_trends_build.py` thêm: `topic_primary`, `topic_secondary`, `topic_source` (`direct` = đo trực tiếp, `inherited` = lan từ tiêu đề tin cùng thị trường), `topic_inherit_evidence` (số phiếu của nhãn lan, ví dụ `4/7`), `is_noise`, `pause_signal`, `polarising`, `taxonomy_version`, và hai cột **dẫn xuất về nguồn gốc**: `probe` (1 = dòng do truy vấn từ khoá sinh ra) + `source_view` (ô nguồn dùng cho mọi bảng tổng hợp; dòng probe mang hậu tố `__search`). Nhờ hai cột này, đọc lại bảng ba tháng sau vẫn tách được mẫu-do-thị-trường khỏi mẫu-do-người-chạy.

---

## 3. Bộ luật chủ đề — 18 nhóm phổ quát

Thiên tai/thời tiết · Chiến tranh/xung đột · Thể thao · Chính trị/chính quyền · Tội phạm/pháp lý · **Thanh toán/ví điện tử/tài chính tiêu dùng** · Kinh tế/tài chính · Sức khoẻ · **Ô tô/xe máy/xe điện** · Công nghệ/AI · Giải trí · Tôn giáo/lễ hội · Giáo dục · **Nhà đất/giá nhà/thuê nhà** · Xã hội/dân sinh · Tiêu dùng/du lịch · Doanh nghiệp/thương hiệu · Khoa học/môi trường (+ `OTHER`). Thứ tự trên đúng bằng thứ tự trong file — đọc theo luật khớp-trước-thắng.

- Mẫu là biểu thức đa ngôn ngữ trong **một luật**, nên **không có bước dịch nào trong đường ống**. Mức phủ khai trong `languages` của chính file bộ luật, và **KHÔNG được khai theo cảm giác**: `python scripts/trendkit.py` ĐO bằng `taxonomy_script_coverage()` — ngôn ngữ đếm được bằng hệ chữ (ja/zh/ko/th/vi) phải có **mọi nhóm ≥2 nhánh và trung vị ≥4 nhánh** mới được `full`, cộng **≥2 câu `examples` viết bằng chính tiếng đó**. Khai quá tay là tự-kiểm báo đỏ ngay.
- Trạng thái đo 22/08/2026: `full` = **en · vi · ja · zh · id · ko** (ja 330 nhánh · zh 286 · vi 203 · ko 88); `partial` = **th** (55 nhánh, nhóm mỏng nhất chỉ 1 → hạ từ `full` xuống sau khi đo). **es · pt · fr đã BỎ khỏi danh sách**: cộng lại chỉ ~21 nhánh trên 18 nhóm (1,7% từ điển) và 8/8 tiêu đề chuẩn tiếng Bồ rơi vào `OTHER` — để trong `partial` là ru ngủ, bỏ ra thì cảnh báo "CHƯA PHỦ NGÔN NGỮ" nổ đúng lúc.
- **Phủ ngôn ngữ là giới hạn thật của việc mở thị trường mới, và nó được CẢNH BÁO chứ không im lặng.** `trendkit.declaration_warnings()` in cảnh báo lúc chạy **và ghi thẳng vào manifest**. Tỷ lệ `OTHER` **không còn được viết cứng ở đâu cả** — mỗi báo cáo tự tính cho đúng lượt chạy của nó và in ngay ở đầu trang (số cũ chép tay lệch tới 17 điểm phần trăm vì đo trên dữ liệu còn lẫn dòng truy vấn từ khoá). "Chạy được cho thị trường mới" và "đo được cho thị trường mới" là hai việc khác nhau: đọc `OTHER%` trong chính báo cáo để biết mình đang ở đâu.
- Thứ tự có ý nghĩa: **khớp trước thắng**. Nhóm thiên tai đặt đầu bảng vì đó là nhóm có giá trị vận hành cao nhất (tín hiệu hoãn lịch truyền thông) và không được để nhóm khác nuốt.
- Hai cờ chạy độc lập với nhãn chủ đề: `pause_signal` (tang thương/thảm hoạ/xung đột → cân nhắc hoãn lịch đăng) và `polarising` (dễ gây chia rẽ).
- `OTHER` là **kết quả hợp lệ**, không phải lỗi. Với nguồn chỉ cho một cái tên trơ (bách khoa mở, video thịnh hành), tỷ lệ `OTHER` cao là bình thường — bước lan nhãn từ tiêu đề tin bù được một phần, phần còn lại phải nhận là chưa phân loại được.
- **Lan nhãn có bốn hàng rào** (trước đây gần một nửa nhãn lan dựa trên đúng một phiếu): chỉ lan cho **nguồn tên-trơ** (bách khoa mở, video, hashtag, bảng trend — một tiêu đề tin đã có ngữ cảnh riêng, không được mượn nhãn của tiêu đề khác); nhãn thắng phải có **≥2 phiếu** và **≥60%** số câu khớp; tên trong `defaults.label_inherit.stoplist` của `config/market_sources.json` (tên nền tảng, cổng thông tin) và **tên của chính thị trường đó** bị loại; tên bắt đầu bằng `@` bị loại. Cột `topic_inherit_evidence` ghi số phiếu để người đọc thấy nhãn nào mỏng.
- **Hội tụ đa nguồn có ngưỡng.** Một nguồn chỉ được tính là "ủng hộ" khi có **≥3 dòng** (hoặc ≥1% số mục của chính nó); dòng lan nhãn và dòng truy vấn từ khoá **không được bỏ phiếu**. Trước đây "4 nguồn độc lập cùng đẩy" có thể chỉ là 2+2+2+1 = 7 dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng — mà đó lại là dòng KẾT LUẬN của báo cáo.

- Mỗi nhóm mang kèm `examples` — vài câu tin mẫu **nằm ngay trong bộ luật**. `python scripts/trendkit.py` chạy hết các câu đó và bắt buộc chúng rơi đúng nhóm; nhóm nào không có ví dụ thì tự-kiểm **báo đỏ**. Đây là hàng rào của bài học 21/08/2026: hai nhóm thêm sau (xe cộ, nhà đất) từng viết `\b` một gạch trong JSON — JSON dịch thành ký tự backspace nên `cars`, `condo`, `landlord`, `KPR` **không bao giờ khớp**, mà bộ ca kiểm viết tay lúc đó không có ca nào của hai nhóm đó nên vẫn PASS.

Mở rộng bộ luật = thêm token vào `config/topic_taxonomy_universal.json`. **Cấm** thêm token của một sản phẩm/thương hiệu cụ thể vào file này; nhu cầu đó thuộc `config/keyword_taxonomy.json`. Hệ quả đã đo của luật cấm này: một đợt tin do **một doanh nghiệp cụ thể** gây ra chỉ được bắt ~53% (bài nào gọi tên doanh nghiệp mà không dùng từ vựng ngành thì nằm ở `OTHER`) — muốn theo một thương hiệu cụ thể thì dùng `news_pull.py --query`, đừng nhét tên nó vào bộ luật.

**Thêm một NHÓM CHỦ ĐỀ mới (ví dụ ô tô, nhà đất, game, giao đồ ăn) = sửa đúng một file config, KHÔNG đụng script.** Thêm một phần tử vào `topics[]` với `code` + `label_vi` + `pattern`, đặt đúng vị trí (khớp-trước-thắng), rồi bump `version`. Nhãn báo cáo, cột `topic_share`, và truy vấn GDELT của nhóm mới tự sinh theo. Ba cái bẫy đã mắc thật, nay có cổng kiểm bắt ngay lúc nạp (`trendkit.TaxonomyInvalid`):

1. **`"\b"` trong JSON là KÝ TỰ BACKSPACE, không phải word-boundary.** Phải viết `"\\b"`. Viết sai thì regex vẫn biên dịch được và **không bao giờ khớp** — nhóm mới rỗng mà không có một dòng lỗi nào. Đã xảy ra với đúng 7 token của hai nhóm thêm sau (`\bcars?\b`, `\bscooter\b`, `\bev sales`, `\blandlord`, `\btenant`, `\bcondo\b`, `\bkpr\b`).
2. **Cờ inline có phạm vi phải viết `\b(?-i:AI)\b`, không viết `(?-i:\bAI\b)`.** Chuỗi `i:\\` bị `scripts/agnostic_census.py` đếm nhầm là đường dẫn tuyệt đối ⇒ cổng commit chặn vì "tăng token riêng-sản-phẩm".
3. **Token quá chung sẽ ăn cả ngôn ngữ khác.** `\bai\b` (không phân biệt hoa thường) biến mọi câu tiếng Việt có chữ "ai" thành tin công nghệ. Token ngắn phải neo bằng chữ hoa hoặc bằng từ đi kèm.

---

## 4. Cái gì lấy được, cái gì không — đo thật 20–21/08/2026

| Nguồn | Cho gì | Giới hạn cứng phải nhớ |
|---|---|---|
| **Google News RSS** | Tin đầu bảng theo nước · theo 8 mục chủ đề · theo từ khoá; kèm tên toà soạn ⇒ đếm được "top trang báo" | **Trần 100 bài/truy vấn** — truy vấn 1 NGÀY cũng trả 100. Chạm trần thì tự cắt lát nhỏ hơn; vẫn 100 thì ghi `≥100, không đo được` |
| **RSS từng toà soạn** | Chiều sâu theo từng báo bản địa | Feed đổi/chết bất kỳ lúc nào → `--check-sources` in bảng sống/chết kèm lỗi nguyên văn |
| **Wikipedia pageviews** | **Số lượt xem TUYỆT ĐỐI** + danh sách dài (tới 1.000 mục/ngày) + lịch sử nhiều năm | Cắt theo **NGÔN NGỮ, không theo NƯỚC**. Chuỗi theo bài bắt buộc `agent=user` — `all-agents` thổi **+27% đến +44%** vì bot. Bảng top đầy trang hệ thống ⇒ phải lọc nhiễu |
| **YouTube trending** | Bảng video thịnh hành theo nước | Nghiêng mạnh về nhạc và giải trí ⇒ đọc như "văn hoá đại chúng đang tiêu thụ gì", không phải "xã hội đang lo gì". Là đọc trang công khai ⇒ đổi giao diện là parser trả 0 dòng |
| **Reddit** | Bảng nóng cộng đồng | `reddit.com` trả **403** từ môi trường này ⇒ tự tụt cấp sang PullPush → Arctic Shift. Lệch mạnh về người dùng tiếng Anh/đô thị/phương Tây. Bộ sắp xếp `controversial` chọn mẫu **bằng xung đột** ⇒ cấm dùng cho bất kỳ chỉ số cảm xúc nào |
| **GDELT** | Tỷ trọng chủ đề trên báo chí theo ngày — chỉ số **có mẫu số thật** | **1 truy vấn / 5 giây** ⇒ lượt quét chủ đề mất vài phút. Truy vấn CJK ngắn bị từ chối. % là % trong kho GDELT, không phải % báo chí của nước đó |
| **TikTok Creative Center** | Hashtag + video thịnh hành theo nước, có lượt xem | Khẩu độ khách ẩn danh bị ép còn **3 hashtag + 4 video/nước** dù bảng công bố `totalCount=100`. Creator/song là tập **dẫn xuất**, không phải bảng độc lập. Cửa sổ 7/30/90 là cửa sổ **trượt**, không phải kỳ đóng ⇒ không trừ hai lần kéo ra "tăng trưởng" |
| **Google Trends** | Bảng "đang lên" + mức quan tâm theo thời gian + từ khoá liên quan | RSS trả **đúng 10 mục/nước/lượt**. Chỉ số 0–100 **tương đối trong cùng một lượt gọi**, tối đa 5 từ khoá, **hai nước không so trực tiếp được**. Bảng "đang lên" **không có kho lưu trữ** — ngày nào không chạy là mất vĩnh viễn |
| **X trends** | Hạng + số giờ trụ bảng | **Không có số lượt nhắc** (cột lượng rỗng 100%). Một số nước X không phát hành trend. Hai trang tổng hợp chỉ **chép lại** từ X ⇒ tính là MỘT nguồn |

**Chặn, đã chứng minh — đừng hứa:** tìm nội dung công khai trên Facebook · Group của người khác · Threads theo từ khoá · TikTok Research API · thư viện quảng cáo đối thủ ngoài EU/UK. Rào là **vùng và loại tổ chức**, không phải quyền hay tiền.

---

## 5. Chạy thế nào

```bash
python scripts/trendkit.py                                  # tự kiểm lõi, không chạm mạng

# kéo dữ liệu (mỗi puller dùng chung: --markets --dry-run --check-sources --pause)
python scripts/news_pull.py --markets VN,JP,TW,ID,US
python scripts/wikipedia_trends_pull.py --markets VN,JP,TW,ID,US
python scripts/youtube_trends_pull.py --markets VN,JP,TW,ID,US
python scripts/reddit_trends_pull.py --markets VN,US --world
python scripts/tiktok_trends_pull.py --markets VN,JP --kinds hashtag,video
python scripts/gdelt_pull.py --markets VN,JP --mode topics --timespan 7d
python scripts/google_trends_pull.py --trending --markets VN,JP,TW,ID,US
python scripts/x_trends_pull.py --markets VN,JP,ID,US

# gộp + báo cáo
python scripts/market_trends_build.py --days 7
python scripts/market_trends_build.py --since 2026-08-17 --until 2026-08-21   # dựng lại ĐÚNG một kỳ cũ
python scripts/market_trends_build.py --days 7 --include-probe                # xem cả dòng truy vấn từ khoá
python scripts/market_trends_build.py --days 7 --requested-by "Leader MKT - Tên"
python scripts/news_pull.py --markets BR --allow-guessed-locale --dry-run     # dò thị trường CHƯA khai
```

Bốn hành vi cần biết trước khi đọc số:

- **Thị trường chưa khai trong `config/markets.json` thì puller DỪNG**, không chạy bằng locale đoán. Muốn dò thị trường mới thì thêm `--allow-guessed-locale` (manifest ghi rõ ô nào lấy bằng giá trị đoán). Lý do: bản trước chỉ cảnh báo rồi ghi tiếp, và bảng bách khoa mở của "thị trường mới" trùng khít **200/200 dòng** với bảng tiếng Anh của Mỹ — dữ liệu giả sống mãi trong `Raw Data/` trong khi cảnh báo trôi mất cùng cửa sổ terminal.
- **Lượt gộp có `--markets` ghi ra file riêng** (`..._<kỳ>__VN-JP.csv`), không đè bảng toàn cảnh; mã thị trường sai chính tả thì dừng với mã thoát 2, mã đúng mà không có dữ liệu thì vẫn dựng phần còn lại nhưng trả mã thoát 1.
- **Bước gộp chỉ nạp dòng trong cửa sổ** (lọc ngay lúc đọc, bỏ hẳn file mà tên đã nói là cũ hơn cửa sổ). Trước đây nạp cả kho rồi mới lọc: đo 1.918 byte/dòng ⇒ 20 thị trường × 1 năm ≈ **13,7 GB** chỉ để nạp.
- **`--requested-by`** (hoặc biến môi trường `MARKET_TRENDS_REQUESTED_BY`) điền trường "Yêu cầu bởi" của báo cáo theo chuẩn báo cáo của repo.

Soi độ phủ: `python scripts/refresh_data.py --check` (nhóm `market_trends` có 5 dòng riêng, ngân sách trễ 2 ngày — vì bảng ảnh chụp không lấp lại được ngày đã mất).

**Nhịp khuyến nghị:** máy kéo **hằng ngày**, người đọc **hằng tuần**. Bảng ảnh chụp (Google/YouTube/TikTok) không có kho lưu trữ nên bỏ một ngày là mất một ngày vĩnh viễn. Repo hiện **chưa có hạ tầng lịch chạy** — cần một máy trực đặt lịch, hoặc một tác nhân chạy theo giờ; chạy tay hằng ngày là phương án chắc chắn đứt.

---

## 6. Đọc báo cáo cho đúng

Mỗi báo cáo thị trường có 5 mục: **Chốt** → tỷ trọng chủ đề theo từng nguồn (song song, kèm mẫu số) → mục nổi nhất theo từng nguồn → hội tụ đa nguồn ở tầng chủ đề → tín hiệu nên hoãn lịch → ghi chú phương pháp.

Bốn cách đọc sai thường gặp:

1. **Cộng tỷ trọng của hai nguồn.** Không được — hai dân số khác nhau. Muốn một con số duy nhất thì phải nói rõ đó là "số mục quan sát được", không phải "tỷ lệ người".
2. **Đọc số của bách khoa mở như số của một quốc gia.** Nó là số của một cộng đồng ngôn ngữ.
3. **Trừ hai lần kéo của TikTok/Google Trends để ra tăng trưởng.** Cả hai là cửa sổ trượt hoặc ảnh chụp, không phải kỳ đóng.
4. **Đọc `OTHER` cao là "hệ chạy sai".** Với nguồn chỉ cho tên trơ thì `OTHER` cao là trung thực; cột `topic_source` cho biết nhãn nào là đo trực tiếp, nhãn nào là suy ra.
5. **Đọc ô nguồn có hậu tố `__search` như tiếng nói của thị trường.** Đó là kết quả của một truy vấn ai đó tự gõ — nó chỉ trả lời "báo có viết về cái tôi hỏi không", không trả lời "thị trường đang bận chuyện gì". Mặc định báo cáo đã loại chúng; thấy hậu tố này nghĩa là báo cáo được dựng với `--include-probe`.

Bộ này **chỉ mô tả cái gì đang được quan tâm**. Nó không kết luận *vì sao*, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.

---

## 7. Chạy cho một sản phẩm / một thị trường khác

Đúng tinh thần [`add-new-product.md`](add-new-product.md): **sửa khai báo, đừng sửa engine.**

| Việc | Ở đâu | Bắt buộc? |
|---|---|---|
| Thêm thị trường vào nhánh xu hướng | `config/markets.json` → `views.listening.codes` | Có |
| Khai thị trường mới (mã ISO-2 + `locale` + `name_en` + `aliases`) | `config/markets.json` → `markets[]` | **Có — nay là CỔNG CHẶN.** Thiếu khai báo thì puller **DỪNG** với hướng dẫn cụ thể, không còn lặng lẽ chạy bằng `locale` đoán là `en` (bản cũ đã cho ra 50 tiêu đề tiếng Anh mang nhãn Ấn Độ, và một bảng bách khoa mở trùng khít 200/200 dòng với bảng của Mỹ — trạng thái vẫn OK). Cố ý dò thị trường mới thì thêm `--allow-guessed-locale`. `name_en`/`aliases` còn cần cho `gdelt_pull.py` tra mã nước (mã GDELT ≠ ISO-2: JP→JA, VN→VM, PH→RP, KR→KS) |
| Báo bản địa + subreddit của thị trường đó | `config/market_sources.json` → `markets.<CODE>` | Không — thiếu thì công cụ vẫn chạy bằng tham số **suy ra** và ghi rõ `dùng mặc định suy ra` |
| Ghi đè tham số suy ra sai (ví dụ `hl` của thị trường đa ngôn ngữ) | `config/market_sources.json` → `markets.<CODE>.google_news` | Không |
| Mở rộng bộ luật chủ đề cho ngôn ngữ mới | `config/topic_taxonomy_universal.json` | Nên làm — không có token tiếng bản địa thì `OTHER` sẽ cao |
| **Thêm một NHÓM CHỦ ĐỀ mới** (ô tô, nhà đất, thanh toán, game, giao đồ ăn…) | `config/topic_taxonomy_universal.json` → thêm một phần tử vào `topics` | Có, nếu muốn nhóm đó hiện ra thành dòng riêng trong báo cáo |
| **Đổi sang NGÀNH nghiên cứu khác** (tài chính tiêu dùng, FMCG, du lịch…) | vẫn chỉ là `config/topic_taxonomy_universal.json` — thêm 1-3 nhóm cho ngành đó | Có. Tầng KÉO dữ liệu không cần đổi gì (đo thật: `--query` tiếng bản địa, GDELT, bách khoa mở đều chạy nguyên trạng cho ngành mới) |

**Thêm một nhóm chủ đề — làm đúng 5 bước, không đụng `scripts/`:**

1. Viết `pattern` đa ngôn ngữ. Trong JSON, ranh giới từ phải viết **`\b` hai gạch**; một gạch là ký tự backspace và mẫu sẽ im lặng không khớp gì (`trendkit.py` có cổng bắt lỗi này).
2. **Chọn vị trí trong `topics` — thứ tự là khớp-trước-thắng.** Đặt trước nhóm nào thì lấy dữ liệu của nhóm đó; đặt sau thì nhường. Ghi lý do vào `priority_note` như các nhóm hiện có.
3. Thêm 2-4 câu vào `examples` (một câu Latin, một câu chữ bản địa). Không có ví dụ = tự-kiểm báo đỏ.
4. `python scripts/trendkit.py` → phải PASS.
5. `python scripts/market_trends_build.py --days 7` rồi **đếm số dòng đổi nhãn**: nhóm mới lấy bao nhiêu từ `OTHER` (đúng ý), lấy bao nhiêu từ nhóm cũ (phải kiểm từng ca). Đo thật lần thêm nhóm thanh toán: 240 dòng đổi nhãn — 211 từ `OTHER`, 29 chia cho 8 nhóm cũ, không nhóm nào bị rỗng.

**Việc CÒN LẠI phải làm bằng tay khi đổi ngành:** nghĩ từ vựng ngành bằng từng thứ tiếng của từng thị trường. Đó là toàn bộ công thật sự — khoảng 1-2 giờ cho một nhóm phủ 9 thứ tiếng, cộng thời gian đọc lại 20-30 dòng mẫu để bắt token quá rộng (đo thật: `ngân hàng số` khớp cả `ngân hàng số dư` → phải chặn bằng negative lookahead).

**Không phải đụng** bất cứ file nào trong `scripts/`. Bộ này không chứa tên sản phẩm, tên thương hiệu, hay từ khoá ngành nào — nếu phải sửa script để chạy cho thị trường/sản phẩm khác thì đó là **thiếu sót của engine**, phải sửa engine để đọc từ khai báo.

---

## 8. Giới hạn scale thật — đo 21–22/08/2026

Bộ này chạy êm ở **5–10 thị trường**. Bảng dưới ghi mốc vỡ, nguyên nhân, và cách đi vòng — số đo trên máy thật, không phải ước lượng cảm tính.

| Hạng mục | Êm tới | Vỡ ở đâu | Vì sao | Cách đi vòng |
|---|---|---|---|---|
| Trần lượt gọi của `news_pull.py` | ~10 thị trường | 20 thị trường cần 221 lượt, 50 thị trường 450 lượt — trần mặc định 120 | Cắt lát theo ngày nở theo số truy vấn × thị trường | Nâng `--max-requests`, chia lượt chạy theo nhóm thị trường; mã thoát ≠ 0 nay báo ngay thị trường bị rơi |
| GDELT | ~10 thị trường/lượt | 20 thị trường ≈ 360 lượt × 6s ≈ **36 phút**; 50 thị trường ≈ 90 phút | Nguồn giới hạn 1 truy vấn/5–6 giây, kèm 429 theo tải | Chạy nền theo nhóm nhỏ, giãn `--pause`, không gộp vào lượt chạy đồng bộ |
| Reddit | ~5 thị trường | ~6 phút/thị trường ⇒ 20 thị trường ≈ **2 giờ** | Hạn mức RSS 20–75 giây/lượt | Chạy riêng theo lịch thưa hơn các nguồn khác |
| Chạy song song nhiều thị trường | — | Trước bản vá: mất **33% dòng** khi 3 tiến trình ghi cùng file | Đọc–gộp–ghi cả file không có khoá | **Đã vá** (khoá `.lock` + ghi nguyên tử) ⇒ song song đã an toàn |
| Bước lan nhãn của lượt gộp | ~10 thị trường × 7 ngày | Trước bản vá: 20 thị trường × 7 ngày ≈ 49 phút; × 30 ngày ≈ **15 giờ** | So từng tên với từng câu ngữ cảnh (bình phương) | **Đã vá** (chỉ mục nghịch đảo + chỉ lan cho nguồn tên-trơ), kết quả không đổi |
| Bộ nhớ của lượt gộp | ~10 thị trường × 30 ngày | Trước bản vá: 20 thị trường × 1 năm ≈ **13,7 GB** | Nạp cả kho rồi mới lọc cửa sổ | **Đã vá** (lọc ngay lúc đọc + bỏ file cũ hơn cửa sổ) |
| Dung lượng git | 5 thị trường ≈ 1,28 GB/năm | 20 thị trường ≈ **5,1 GB/năm** | CSV + manifest đều được git theo dõi, mỗi ngày một bản mới | Gitignore manifest hoặc gộp 1 manifest/ngày; nén CSV theo tháng (**chưa làm**) |
| Từ điển chủ đề | 6 ngôn ngữ `full` | Thị trường nói ngôn ngữ ngoài danh sách ⇒ `OTHER` 65–100% | Bộ luật không có nhánh tiếng đó | Viết nhánh cho đủ 18 nhóm (≈180 token, 3–5 giờ/ngôn ngữ) rồi nâng mức trong `languages` |

---

## 9. Trạng thái hiện tại và việc còn lại

**Đã chạy thật, có dữ liệu trên đĩa (21/08/2026):** tin báo · bách khoa mở · video thịnh hành · cộng đồng · TikTok · bảng Google Trends · bảng X. Bước gộp đã cho ra bảng tín hiệu đã gán nhãn và báo cáo cho từng thị trường.

**Còn lại:**
- Đặt lịch chạy tự động hằng ngày + cảnh báo khi thiếu ngày (mục 5) — đây là việc chặn quan trọng nhất, vì mất ngày là mất vĩnh viễn.
- Mở rộng bộ luật chủ đề cho các ngôn ngữ mới khi thêm thị trường; theo dõi tỷ lệ `OTHER` như một chỉ số sức khoẻ của từ điển.
- Nhánh TikTok phụ thuộc cấu trúc trang công khai ⇒ chạy `--check-sources` khi thấy 0 dòng, và coi 0 dòng là lỗi parser chứ không phải "không có xu hướng".
- Vế **đọc ngược chiến dịch của thương hiệu lớn ra insight cấp thị trường** đã được thiết kế nhưng chưa dựng thành công cụ — đó là hạng mục tiếp theo, không thuộc bộ này.
- **Chưa làm, xếp theo ưu tiên:** (1) gitignore/gộp manifest + nén CSV theo tháng trước khi vượt 10 thị trường (git phình 5 GB/năm ở mốc 20 thị trường); (2) khai `tz` (múi giờ IANA) cho từng thị trường + thêm cột `date_local` — nay mọi mốc là UTC nên "hôm nay" của hai thị trường lệch nhau có thể tới 12 giờ trong cùng một bảng; (3) `--query-pack` để khai bộ từ khoá ngành theo thị trường vào config (nay bộ từ khoá sống trong lịch sử dòng lệnh của người chạy nên lượt quét ngành không tái lập được); (4) tách trạng thái `NOT_FOUND` khỏi `FAIL` ở nhánh bách khoa mở (bài không tồn tại trong một ngôn ngữ là bình thường, không phải lỗi); (5) đưa bảng host theo vùng của TikTok xuống khai báo; (6) gọi `report_lint` cho báo cáo do script sinh (nhánh này hiện đi vòng qua cổng chất lượng của repo vì file không do Claude ghi).
