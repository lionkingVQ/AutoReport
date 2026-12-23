# Dựng báo cáo danh mục UA — quy trình đầy đủ

> **Đọc file này khi:** cần dựng báo cáo danh mục UA cho một kỳ, hoặc cần biết một con số trên trang
> đến từ đâu, hoặc cần đổi cấu trúc trang mà không làm vỡ cổng kiểm.
>
> **Khác gì các file kề bên:**
> [`.claude/rules/ua-portfolio-report.md`](../.claude/rules/ua-portfolio-report.md) là **luật khi sửa
> bộ dựng** (tự nạp khi Claude đụng `scripts/ua_portfolio/**`) — nó nói *đừng làm gì*.
> File này nói *làm thế nào*: thứ tự các bước, ai quyết cái gì, chỗ nào phải dừng lại hỏi người,
> và cách đọc kết quả cổng kiểm.
> Báo cáo **tuần** (tác nghiệp, từng lát sản phẩm × cửa hàng × thị trường) là việc khác:
> [`.claude/rules/ua-weekly-report.md`](../.claude/rules/ua-weekly-report.md).

---

## 0. Báo cáo này là gì, và KHÔNG phải gì

| | |
|---|---|
| **Người đọc** | Manager / CMO — người quyết ngân sách giữa các sản phẩm và giữa các thị trường |
| **Đơn vị phân tích** | **cả danh mục** (12 sản phẩm, 5 nhóm ngôn ngữ, 2 nền tảng, 13 thị trường) |
| **Câu hỏi trả lời** | danh mục đổi bao nhiêu · phần đổi đó nằm ở category nào → nước nào → sản phẩm nào → nền tảng nào → phần mua hay phần tự đến |
| **Phạm vi** | **CHỈ hoạt động UA** (pre-install). Không doanh thu, không ROAS, không lợi nhuận, không hành vi in-app |
| **KHÔNG phải** | báo cáo tác nghiệp từng campaign (→ báo cáo tuần) · báo cáo ASO một sản phẩm (→ `ua-aso-specialist`) · dashboard theo dõi hằng ngày (→ `scripts/ads-dashboard/`) |

Ba thứ được giao mỗi kỳ:

1. **trang tĩnh** `Portfolio/Reports/Visual/all_visual_ua_<YYYYMM>_portfolio_<kỳ>.html` — bản nội bộ,
   đọc tuần tự, in ra và chụp ảnh được, **tắt JavaScript vẫn đọc được**;
2. **bản artifact** `artifact_ua_portfolio_<YYYYMM>_<kỳ>.html` — bản phát hành, cắt nút đổi nền;
3. **sân node** `all_visual_ua_<YYYYMM>_portfolio-explore_<kỳ>.html` + artifact của nó — **hai
   tab**: tab *Sân node* chiếm trọn màn hình (mở ra chỉ có bốn node chỉ số; **bấm một node thì lớp
   con mới hiện ra**; cây **đổ xuống dưới**, mỗi bậc một hàng ngang, nối nhau bằng dây dày theo
   tỉ trọng và đậm màu theo mức độ vấn đề, trên nền kéo–thả phóng-thu được), tab *Số liệu & cách
   đọc* giữ mọi khối chữ;
4. **file bảng lớp 1** `all_visual_ua_<YYYYMM>_portfolio-explore-tables_<kỳ>.html` — năm bảng lớp 1,
   **không có một thẻ `<script>` nào**: bản đọc-hết-một-lượt cho người tắt JS và cho máy in.

Ba vai, hai cổng kiểm. Trang tĩnh là bản đọc-tuần-tự (hợp đồng cấu trúc, in được); sân node là bản
tra-cứu (người đọc tự chọn đường); file bảng là bản đọc-hết. **Cả ba đọc cùng một bộ lát** nên không
thể nói ba con số khác nhau — và có một phép kiểm riêng đòi đúng điều đó (`check_static_vs_js`, soi
file bảng).

---

## 1. Trước khi chạy: dữ liệu phải có sẵn trên đĩa

Bộ này **KHÔNG có đường ống dữ liệu riêng**. Nó đọc đúng ba file lát mà bộ báo cáo tuần sinh ra cho
kỳ đó:

```
Portfolio/Reports/UA/weekly/<kỳ>/ov_slices.json      # spine: lượt cài từ cửa hàng + chi đã ghép
Portfolio/Reports/UA/weekly/<kỳ>/paid_slices.json    # chi theo kênh (nguồn độc lập với spine)
Portfolio/Reports/UA/weekly/<kỳ>/aso_slices.json     # phễu cửa hàng
Portfolio/Reports/UA/weekly/<kỳ>/{paid_ops,aso_ops,paid_short}.json   # sổ bản ghi cài đặt của kỳ
Portfolio/Reports/UA/weekly/<kỳ>/usage_slices.json   # bốn chỉ số Prod Usage — CÓ THỂ VẮNG, xem ngay dưới
```

Khoá lát là `MÃSP|Store|ThịTrường`, **đúng ba phần**. Thiếu ba file lát thì `run.py` **tự gọi bộ tuần**
để dựng — không phải làm tay.

### Chặng `build_usage` — file lát thứ năm, và nó được phép VẮNG

```bash
python scripts/ua_weekly/build_usage.py --period 2026-08      # chạy riêng
python scripts/ua_weekly/run.py --week 2026-08-01:2026-08-31  # hoặc nằm trong chuỗi chặng của bộ tuần
```

Chặng này đọc kho thô `Product Performance Metrics` (hạt **THÁNG**) rồi ghi `usage_slices.json` — bốn
chỉ số **Prod Usage**: `Retention D1` · `Retention D7` · `DAU/MAU` · `Session/AU` (Leader MKT chốt
13/09/2026). Nó là nơi **duy nhất** trong cả hai bộ chạm kho thô ấy: trang danh mục không có đường ống
dữ liệu riêng, nên mọi thứ nó đọc phải đi qua một file lát.

Ba điều phải biết trước khi dựng một kỳ:

- **Kỳ phải PHỦ TRỌN một tháng dương lịch.** Bốn chỉ số này là tỉ lệ và nguồn chỉ tính được chúng cho
  một tháng trọn; một cửa sổ lệch ngày thì KHÔNG có số, và cộng các dòng ngày lại để bù là sai tới
  hàng chục lần. Kỳ lệch ngày → chặng dừng ở cổng 1 và chiều `Prod Usage` trên trang **khoá kèm lý do**.
- **Chặng nằm trong `run.SOFT_STAGES`**: nó trả mã lỗi mà bộ tuần **vẫn chạy tiếp**. Thiếu
  `usage_slices.json` thì `data.load_slices` trả `None`, chiều khoá, và **không một byte nào** của phần
  còn lại trên trang đổi.
- **Kho thô phải có hạt THÁNG**, không phải hạt ngày: `python scripts/powerbi_api_productperf.py
  --product <MÃ> --start <đầu tháng> --end <cuối tháng> --monthly` (đi qua skill `extractor`, đừng tự
  chạy lệnh pull). File ngày vẫn giữ nguyên vai trò của nó — đường xu hướng và mọi phép soi theo ngày —
  nó chỉ **không dựng được** con số của một kỳ.

Luật số học của chiều này và **ba điều khoản cấm cộng** (ngang thị trường · Android+iOS · ngoại lệ duy
nhất là ngang sản phẩm): [`.claude/rules/ua-portfolio-report.md`](../.claude/rules/ua-portfolio-report.md) §59.

Bảng thị phần hiển thị ASA nằm ở `Portfolio/Audited/asa-category/` và mang **token nhóm ngôn ngữ**
trong tên file (`sov_by_category_ZH_<kỳ>.csv`). Nhóm nào chưa kéo thì trang **nói ra tên nhóm và số
tiền nhóm đó đã chi**, chứ không mượn số nhóm khác.

Cần kéo thêm dữ liệu → **không tự chạy script pull**, đi qua skill `extractor` (hợp đồng ở
[`.claude/skills/_shared/data-sourcing-contract.md`](../.claude/skills/_shared/data-sourcing-contract.md)).

### Kỳ và hai kỳ đối chiếu

| Khái niệm | Cách giải |
|---|---|
| **kỳ này** | `--period 2026-07` tự đổi thành `2026-07-01:2026-07-31`; hoặc truyền thẳng khoảng ngày |
| **liền kỳ** (`pop`) | **ĐÚNG số ngày liền trước**, không phải tháng dương lịch trước — để hai kỳ cùng độ dài |
| **cùng kỳ năm trước** (`yoy`) | cùng ngày dương lịch, năm trước |

> **Luật số học quan trọng nhất của cả bộ:** mọi phép so kỳ **chỉ tính trên những lát CÓ SỐ Ở CẢ HAI
> KỲ** (tập ghép), và **luôn in kèm số lát ghép được** làm mẫu số. Cộng thô cả hai kỳ rồi chia là so
> hai rổ khác nhau: đo trên chính kỳ tháng 7/2026, cách cộng thô cho ra *iOS +317% cùng kỳ* chỉ vì
> báo cáo phân tích của Apple giữ khoảng 7 tháng nên tháng 7/2025 chỉ có một sản phẩm có số.

---

## 2. Sổ chữ của kỳ — phần DUY NHẤT người phải viết

```bash
python scripts/ua_portfolio/run.py --period 2026-07 --new
```

Lệnh này tạo `Portfolio/Reports/Visual/_notes/ua-portfolio_<kỳ>.json` rồi thoát. **Mọi câu chữ riêng
của kỳ sống ở đây, không sống trong `.py`.** Sửa code để thêm một câu của kỳ = phá khuôn.

| Trường | Luật | Cổng chặn |
|---|---|---|
| `hero_statement` | một câu 8–14 từ, điều quan trọng nhất của kỳ | `check_readable` |
| `hero_lead` | **≤240 ký tự, ≤2 câu**. Số chốt xuống `hero_keys`, đừng viết thành đoạn | `check_readable` + `visual_lint` P1 |
| `hero_keys` | 3–5 ô, mỗi ô **một con số + một mệnh đề** | `check_readable` |
| `hero_bang` | phép so nhiều chiều, mỗi ô có mẫu số | — |
| `quyet_dinh` | **bốn ô có nhãn**: `viec` · `so` · `quyet` · `biet_dung`, mỗi ô ≤300 ký tự. Tối thiểu 3 dòng | `check_readable` |
| `canh_bao` | `nhan` đứng đầu để quét mắt, rồi `noi_dung` | `check_readable` |
| `data_gaps` | khoảng trống dữ liệu **cụ thể**: thiếu trường nào từ nguồn nào | — |
| `cate` | **BẮT BUỘC ở mọi mục** `quyet_dinh`/`canh_bao`/`data_gaps`: list mã nhóm (`["KO"]`) hoặc `["ALL"]` cho mục cấp danh mục | `check_readable` |
| `yeu_cau_boi` | đúng dạng `Vị trí - Tên`, lấy từ `config/team-roster.md` | `check_notes` |

Trường `cate` là thứ làm cho ngăn **Tiếng Đức** không còn hiện nguyên văn câu *"Nhóm tiếng Hàn đảo
65,8 điểm phần trăm…"*. Ngăn một category chỉ hiện mục của mình + mục cấp danh mục (có chip), rồi nói
ra *"còn N việc thuộc category khác — xem ở ngăn Tất cả"*.

Chương **Cách đọc** cố tình **KHÔNG lọc** theo category: định nghĩa chỉ số, độ hạt hai nền tảng và
luật tập lát ghép đúng là chung cho mọi ngăn. Chỉ `data_gaps` và khối *"Phạm vi của category đang
xem"* là sinh riêng.

---

## 3. Dựng trang

```bash
# bản nội bộ + bản artifact + cổng kiểm ba tầng (mặc định)
python scripts/ua_portfolio/run.py --period 2026-07 --artifact

# bỏ tầng mở trình duyệt (nhanh, dùng khi đang sửa)
python scripts/ua_portfolio/run.py --period 2026-07 --artifact --fast

# bỏ hẳn cổng kiểm — CHỈ khi gỡ lỗi, KHÔNG giao bản này đi
python scripts/ua_portfolio/run.py --period 2026-07 --no-gate

# sân node + file bảng lớp 1 (file riêng, artifact riêng)
python scripts/ua_portfolio/run.py --period 2026-07 --interactive --artifact
```

`run.py` đi năm bước, in số bước ra đầu dòng:

| Bước | Việc | File |
|---|---|---|
| `[1]` | giải kỳ + hai kỳ đối chiếu | `period.py` |
| `[2]` | lấy lát của bộ tuần (tự dựng nếu chưa có) | `data.load_slices` / `data.build_weekly` |
| `[3]` | gộp + nhận định | `data.rollups` · `analysis.reasons_for` · `analysis.asa_*` |
| `[4]` | dựng HTML | `blocks.document` · `page.CSS/JS` · `render.*` |
| `[5]` | cổng kiểm ba tầng | `gate.run` |

### Tầng số: chuỗi biến đổi của một con số

```
ov_slices.json  (lát: MÃSP|Store|ThịTrường, mỗi trường = {cur, pop, yoy})
      │
      ├─ common.paired_sum(slices, keyf, want_lang, lang_map)
      │     · lọc lát theo nhóm ngôn ngữ
      │     · gộp theo keyf → một Ô
      │     · MỖI Ô giữ CẢ HAI bản: cộng thô (chỉ để biết quy mô) và cộng trên TẬP GHÉP
      │     · bốn cặp tỉ số (RATIO_PAIRS) cộng riêng, chỉ trên lát có ĐỦ CẢ HAI trường Ở CẢ HAI KỲ
      │
      ├─ data.rollups(ov, lang) → 11 bảng gộp, mỗi bảng chỉ khác nhau ở MỘT lambda keyf
      │     head · platform · market · platform_market · product · platform_product
      │     · platform_market_product · lang · lang_market · market_product · platform_lang
      │
      ├─ common.d_paired(row, field, other)  → % chênh TRÊN TẬP GHÉP (None khi không ghép được)
      ├─ common.mix / cpi / cost_per_user / organic_leverage → tỉ số, tử-mẫu cùng tập lát
      ├─ data.split_total  → Δtổng = Δmua + Δtự đến
      └─ data.decompose    → Δmua = phần do CHI + phần do GIÁ   (tầng 0 của "vì sao")
```

**Thêm một chiều phân rã = thêm một lambda vào `data.rollups`.** Không phải viết hàm gộp mới —
`paired_sum` nhận `keyf` tổng quát. Đây là lý do bảng nào cũng dùng chung một luật số học.

### Bốn tầng bằng chứng cho câu "vì sao"

| Tầng | Nghĩa | Nguồn |
|---|---|---|
| **0** | phân rã số học — luôn có, không phải giả thuyết | `data.decompose` / `split_total` |
| **1** | có **bản ghi** cài đặt, kèm cột nguồn | `paid_ops.json` / `aso_ops.json` của bộ tuần |
| **2** | quan sát, không bản ghi (mùa vụ đã verify ngày, dấu hiệu từ chi tiêu) | suy từ chỉ số |
| **3** | **chưa quy được** — nói thẳng cần trường nào từ nguồn nào | — |

Hai luật siết chặt tầng 1, đều là lỗi đã trả giá:

- **bản ghi phải CỤ THỂ**: bản ghi cấp danh mục (`*|*|*|Kênh`) khớp mọi ô, nhận nó làm lý do thì
  thị trường nào cũng hiện đúng ba dòng giống nhau — nhìn như đã giải thích mà chưa nói gì. Số bản
  ghi cấp danh mục bị loại được **đếm và nói ra** dưới bảng (đếm **một lần cho mỗi nền tảng**, không
  cộng qua từng thị trường).
- **bản ghi phải THUỘC SẢN PHẨM CÓ MẶT TRONG Ô**: tập sản phẩm cho phép dựng **từ chính bảng gộp**
  `platform_market_product`, không từ sổ khai. Bản ghi của sản phẩm ngoài nhóm bị **bỏ hẳn**, không
  được dán nhãn "cấp danh mục" — khoá `MA|Android|*` đã gán cho MA rồi, dán nhãn mơ hồ lên nó chính
  là **mượn số ở cột chữ**. Số dòng bị bỏ vì thuộc sản phẩm khác được in ra, và nó **khác nhau theo
  từng ngăn**.

Hệ quả thật của luật thứ hai trên kỳ tháng 7/2026: **29 ô của bốn ngăn ZH/KO/DE/MULTI mất sạch bằng
chứng** và chuyển sang nhãn tầng 3. Đó là **sự thật của kỳ** (sổ bản ghi kỳ này chỉ có app `MA`), và
là một phát hiện quản trị — không phải trang xuống cấp. Nó đi kèm một việc cần quyết cấp danh mục:
*ai phải ghi sổ bản ghi cài đặt cho các nhóm còn lại*.

### Mẫu số mỏng và độ phủ — hai tín hiệu KHÁC nhau

Cả hai đều in ra, **chỉ một cái chặn `%`**:

| Điều kiện | Trang hiện gì | Chip |
|---|---|---|
| `n_pair == 0` | `—` + *"không ghép được lát nào ở kỳ đối chiếu"*, **không quy về 0** | `không so được` |
| `n_pair ≤ 2` | vẫn in `%` kèm `(n=… lát ghép)`, **nhưng không được dùng để sinh nhận xét** | `mẫu mỏng · n=1` |
| **độ phủ < 60%** | **chặn `%`**, in mức chênh tuyệt đối trên phần ghép | `phủ 41%` |
| `total_cur` dưới ngưỡng | số tuyệt đối, không `%` | `nền quá nhỏ` |
| `Paid Share > 100,5%` | in kèm *"kênh tự báo nhiều hơn tổng cửa hàng"* | chip warn |

> Bảng trên là luật **PHÁT HIỆN**, và nó không đổi. Từ 06/09/2026 bốn chip ngưỡng ấy **không còn lên
> mặt node của trang bổ** (rule §58) — chúng vẫn chặn `%` đúng như cũ và vẫn in ở **khối đọc tab
> Appendix** cùng ở **trang tĩnh**. Đổi chỗ hiện, không đổi phép đo.

**Vì sao không chặn theo `n`:** ở tầng Project, **156/156 ô** có `n < 5` — ngưỡng theo `n` sẽ xoá
sạch đúng cái tầng vừa được yêu cầu thêm vào. `n` ở đây là *số lát gộp vào ô*, ở lá luôn bằng 1; nó
**không phải cỡ mẫu thống kê**. Thứ thật sự làm `%` nói dối là **độ phủ** — chính nó đã đẻ ra
"iOS +317% cùng kỳ".

---

## 4. Cấu trúc trang tĩnh — khai ở ĐÚNG MỘT chỗ

Bảng khai nằm trong `scripts/ua_portfolio/blocks.py`: `PARTS` · `STRUCTURE` · `STRUCTURE_EXTRA` ·
`STRUCTURE_EMPTY` · `CMP` · `CMP_CHAPTERS` · `TOC_SHORT`. Hàm dựng pane **tự đối chiếu lại** với bảng
khai (`_assert_structure` — dừng ngay khi lệch cả danh sách chương lẫn thứ tự PHẦN), và `gate.py` đọc
chính bảng đó. Mục lục bên trái là **bản sao thứ hai** của cấu trúc nên cũng bị kiểm.

### Ba PHẦN — luật bố cục quan trọng nhất

**Toàn bộ phép so liền kỳ đứng trước → toàn bộ phép so cùng kỳ năm trước đứng sau → phần không phụ
thuộc phép so.** Bản trước xen kẽ hai phép so trong TỪNG chương nên người đọc phải đổi trục thời gian
liên tục — đọc ba dòng lại phải nhớ "đang so với cái gì".

**Hai phần phải ĐỐI XỨNG**: thêm hình cho phần liền kỳ thì phải thêm cho phần cùng kỳ — trừ khi hình
đó không phụ thuộc kỳ đối chiếu (cơ cấu Paid/Organic của kỳ này), lúc đó vẽ ở phần đầu và phần sau
**trỏ sang**, đừng vẽ lại.

### Sáu tầng phân rã (Leader MKT chốt 25/08/2026)

Thứ tự bổ, lặp **nguyên vẹn** ở cả hai phần so kỳ:

```
Tổng danh mục → Category → Country → Project → Platform → tỉ trọng Paid/Organic
```

**Tab Tổng quan — 15 chương:**

| Phần | Chương | Tầng |
|---|---|---|
| 1 · liền kỳ | 01 Danh mục đổi bao nhiêu · 02 Category nào kéo danh mục · 03 Nước nào cộng vào / trừ đi · 04 Sản phẩm nào kéo trong từng nước · 05 Hai nền tảng góp phần thế nào · 06 Tiền mua và phần tự đến | 1→6 |
| 2 · cùng kỳ | 07…12 — đúng sáu tầng đó, đổi kỳ đối chiếu | 1→6 |
| 3 · không so | 13 Thị phần trong ngách · 14 Việc cần quyết · 15 Cách đọc, thuật ngữ & giới hạn | — |

**Hai tab nền tảng — 10 chương (+1 chỉ ở iOS):** tầng Platform đã bị chính cái tab cố định nên còn
5 tầng, và Country + Project gộp một chương (mỗi dòng đã mang cột *Sản phẩm kéo*).

| Phần | Chương |
|---|---|
| 1 · liền kỳ | A `{plat}` trong kỳ · B Category nào kéo `{plat}` · C Thị trường nào tăng giảm, do sản phẩm nào, **vì sao** · D Tiền mua và phần tự đến |
| 2 · cùng kỳ | E–H — bốn tầng đó, đổi kỳ đối chiếu |
| 3 · không so | I Vị thế trong ngách · J Phối hợp đa sản phẩm · **K Từ khoá cần biết** (chỉ iOS) |

**Chương G (cùng kỳ) KHÔNG có cột "vì sao"** — sổ `*_ops.json` chỉ có bản ghi **của kỳ này**; không
tồn tại bản ghi tháng 7/2025. Dựng cột đó là **bịa bằng chứng**, và `chapter-lead` của G nói thẳng
điều đó.

Ba giới hạn dữ liệu **phải nói ra trên trang**, không sửa được ở tầng báo cáo này:

- rổ `Other` gộp **204 nước = 21,2% lượt cài** — không bổ nhỏ được (muốn bổ phải sửa `TOP_N`/`CAP`
  ở bộ tuần rồi dựng lại kỳ, là một việc di trú riêng);
- **39,3% chi** (507,6/1.292,4 triệu VND) nằm **ngoài spine** — theo nhóm: ZH 77,0% · KO 60,8% ·
  DE 54,3% · JA 16,7%. Chỗ nào cửa hàng chưa phát hành số thì lát đó không tồn tại và tiền đã chi ở
  đó biến khỏi mọi chỉ số, kể cả "chi mỗi user". `data.unpaired_spend` tính phần đó từ **spine paid
  — nguồn độc lập** — và cổng đòi trang phải in ra con số;
- iOS chỉ ghép được **5/24 lát** cho phép so cùng kỳ.

---

## 5. Sân node (trang bổ tương tác)

Điểm vào riêng, **không đụng trang tĩnh** (trang tĩnh phải giữ luật *tắt JS vẫn đọc được*):

```bash
python scripts/ua_portfolio/run.py --period 2026-07 --interactive --artifact
python scripts/ua_portfolio/explore.py --period 2026-07 --check      # chỉ kiểm số, không dựng trang
```

| Quyết định thiết kế | Vì sao |
|---|---|
| **Nhúng 180 lát LÁ, không nhúng cây gộp sẵn** | đo thật: payload lá **34,9 KB**; cây gộp sẵn 127 KB–1,7 MB vì phải liệt kê mọi đường bổ người đọc tự chọn. Gộp trong JS thì **một hàm gộp duy nhất** sinh mọi ô — chỉ cần chứng minh một hàm đúng |
| Đặt trong `<script type="application/json">` | `visual_lint` **cắt bỏ** khối này trước khi soi, nên payload miễn nhiễm với phép đếm mã màu / font / đoạn văn |
| Giữ **nguyên thứ tự khoá** của `ov_slices` | để tổng bên JS trùng **từng bit** với tổng bên Python |
| Điểm đầu đúng **4 chỉ số lõi** | Total User · Paid User · Organic User · Spend. CPI và Cost per User vẫn hiện trong thẻ khi hover, chỉ không làm điểm đầu |
| Chữ phân tích **sinh tự động từ số** | đúng mọi kỳ, không ai phải viết lại; bảng mẫu câu khai **một chỗ** (`explore_blocks.NOTE_TPL`) rồi nhúng nguyên vẹn cho JS điền số — viết template hai lần là hai bản sẽ trôi khỏi nhau |
| Người đọc chọn chiều bổ ở **từng bước** | bấm một node → thanh *"Bổ tiếp"*, không cố định một đường |
| **Mở trang chỉ có bốn node chỉ số** | Leader MKT chốt 25/08/2026: chưa bấm thì màn hình không hiện gì thêm. Trạng thái "đã bấm chưa" nằm ở hash (`o=0\|1`) nên Back và link gửi đi đều về đúng chỗ |
| **Dây nối dày theo tỉ trọng** trong ô cha | đó là chỗ duy nhất trang mã hoá tương quan giữa cha và con — nên nó có chú giải riêng, và cổng đỏ khi mọi dây bằng nhau. Dây **không** mã hoá hướng tăng/giảm: với chi tiêu thì giảm là tốt |
| **Một lớp thế giới, một phép biến đổi** | SVG dây và node HTML chịu chung `translate+scale`, nên không thể trôi khỏi nhau ở một mức phóng nào đó không ai thử tới |
| **Bảng lớp 1 sang file riêng** | bày sẵn năm bảng trên sân là đúng phần bị trả lại ("vẫn quá bừa bãi"); chúng không bị bỏ mà chuyển sang `…portfolio-explore-tables_…`, và cổng (4)(5) soi chính file đó |
| **Hai tab, sân chiếm trọn màn hình** | mọi khối chữ dọn sang tab hai; header còn **một hàng** (tên + khoảng ngày · PoP/YoY · nút phóng · hai tab); chiều cao sân đặt bằng JS theo chỗ trống thật — đo được **91%** khung nhìn ở 1440×900, cổng đòi ≥75% |
| **Control của phép bổ nằm TRÊN sân** | đường đang đứng là dải **dọc** góc trên-trái; ô chọn chiều là `<select>` đặt **giữa hai bậc**, một ô mỗi khe, nằm trong lớp thế giới nên phóng to cùng cây. Đổi ô ở khe *g* = cắt cây từ khe đó xuống |
| **Chiều thứ sáu: Team** | 5 nhóm khai ở `keyword_taxonomy.json` → `team_groups`, cùng khuôn với nhóm ngôn ngữ. Trả lời "ai chịu trách nhiệm" thay vì "thị trường tiếng nào"; sản phẩm chưa khai team thì **bị bỏ** khỏi phép gộp, không dồn vào "khác" |
| **Thanh lọc cho mọi chiều, gom về một sidebar** | cột trái sân, ngay dưới đường-đang-đứng, một ô cho mỗi chiều đang có; gấp lại được ở ≤760px. Lọc chỉ đổi thứ hiện ra, KHÔNG đổi phép gộp — nên khi lọc, chip `{k}/{n} ô` phải hiện, và cổng đỏ nếu thiếu |
| **Mặt node ba dòng ngang cấp** | `PoP/YoY` · `CPI Ads` · `CPI Tổng` cùng cỡ chữ, thường trực (không phải khối bung ra khi rê chuột). Bỏ chip "đóng góp %" (đã có sắc độ) và "mẫu mỏng"; giữ ba cảnh báo nói về độ tin của số |
| **Mặt node bỏ chip NGƯỠNG** (`cfg.face_chips`, mặc định cả trang từ 06/09/2026) | **cả ba sân** bỏ `nền quá nhỏ` · `mẫu mỏng` · `phủ x%` · `không so được` · `chi vượt doanh thu` · `Me/Re phủ x%`; giữ chip **CƠ CHẾ** (`chưa đo được chi phí/doanh thu/số đơn` · `không sinh đơn` · `mẫu số rỗng` · `gói không bán ra`) và chip `chưa chấm được màu`. Cảnh báo độ tin KHÔNG mất khỏi trang — khối đọc ở tab Appendix giữ nguyên dải chip đầy đủ. Rule §58 ghi cái giá đo được |
| **Chênh của tỉ trọng đọc bằng % tương đối** (`cfg.pct_delta`, mặc định cả trang từ 06/09/2026) | `Me/Re +15,2%` thay cho `+4,0 điểm` — cùng thang với mọi chỉ số khác. Hôm nay chỉ sân Business có chỉ số tỉ trọng in ra mức đổi, nên đây là phép đổi luật chứ không phải đổi số ở hai sân kia |
| **Cả cụm Mix-vs-Rate đổi theo** (`mrOne.base`, 06/09/2026) | node cha đọc `%` mà node con đọc `điểm` thì **cộng con lại không ra cha**. Nay `mix` · `rate` · `sum` · câu của lớp · khối đọc cùng chia cho mức nền của node cha ở kỳ đối chiếu, nên `−5,7% + −7,2% = −12,8%` và câu của lớp `−17,1% = −17,1%`. Phép (19) đọc NGƯỢC về điểm trước khi đối chiếu — `tol` giữ nguyên 0,006, **không nới** |
| **Nút đổi nền đi cùng bản artifact** | người xem đổi sáng/tối ngay trên trang; `to_artifact` không cắt gì nữa nhưng vẫn đòi mốc `@themebtn` còn nguyên |
| **Từ vựng rút gọn** | `CPI Ads` / `CPI Tổng` (đổi trong sổ khai, cả họ báo cáo UA theo) · `PoP` / `YoY` thay cụm sáu chữ · tên trang = tên báo cáo + khoảng ngày, bỏ chữ mô tả cơ chế |
| **Cây đổ xuống dưới**, node cha canh theo đứa con đã chọn | mỗi bậc một hàng ngang; chuỗi node đang đứng thành một sống dọc. Đổ sang phải thì trên màn rộng-thấp mỗi bậc chỉ nhét được 5–6 ô trong khi thừa cả nghìn pixel bề ngang |
| **Mặt node bỏ mẫu số**, câu trên node còn `CPI · Cost per User` | node là chỗ liếc mắt; mẫu số ở lại **dòng ô-đang-đứng của tab hai** và file bảng — luật §8 cấm phần trăm không có mẫu số *ở đâu cả*, không cấm thôi lặp nó trên từng ô |
| **Sắc độ = phần đóng góp vào mức thay đổi** | ≥40% đỏ đậm · ≥15% đỏ vừa · còn lại đỏ nhạt · ngược chiều xấu là xanh. Với **Spend thì chi tăng mới là đỏ** — thang "âm là đỏ" sẽ tô đỏ đúng nhánh đang tiết kiệm |
| **Bộ lọc = danh sách tick, ô bỏ tick GỘP thành `Others`** | sidebar cột trái, mỗi chiều một khối gấp được kèm ô search riêng. Bỏ tick **không giấu** ô đi mà cộng chúng thành một node `Others` viền đứt — nhờ vậy **tổng các node con vẫn bằng ô cha**, và cổng đối soát đúng phép cộng đó. **`Others` của bộ lọc ≠ ô `Other` của nguồn** (một thị trường THẬT, nhãn *"Thị trường khác"*, 12 lát gộp 201 nước): node gộp mang mã dành riêng `explore.OTHER_CODE`, khai một chỗ rồi gửi kèm gói nhúng, và cổng dừng ngay nếu một giá trị thật đụng mã hoặc đụng nhãn đó |
| **`Paid–Organic` chỉ tách khi đang xem `Total User`** | Paid + Organic = Total, nên tách từ Paid/Organic/Spend cho ra hai node con cộng lại **lớn hơn** node cha. Khoá kèm lý do; và khi tách hợp lệ thì vẫn in phần lệch (kỳ 7/2026: **+404 user**) chứ không làm tròn cho khớp |
| **Nhãn chrome tiếng Anh** | `Decompo` · `Appendix` · `Fit` · `Filter` · `All`/`None` · `Dark/Light Mode`. Tên chỉ số và mọi chữ mô tả con số vẫn tiếng Việt |
| **Tương phản ĐO chứ không đọc token** | cổng (11) mở trình duyệt, đóng dấu **cả hai nền**, đo ~20 chỗ với nền hiệu dụng thật rồi áp WCAG AA. Bắt được dây nối **1,12:1** (vô hình) và delta giá **3,99:1** mà `visual_lint` không thấy vì nó soi CSS tĩnh |
| **Mặt node: số chính kèm % cùng hàng** | bỏ tiền tố `PoP`/`YoY` (đã là hai nút trên header); dưới đó `CPI Ads ±x%` · `CPI Tổng ±x%`. Mọi mức đổi tô màu theo NGHĨA — user giảm là đỏ, còn **chi tăng** mới là đỏ |
| **Chiều thứ năm: `Prod Usage`** (Leader MKT chốt 13/09/2026) | bốn chỉ số dùng-sản-phẩm (`Retention D1` · `Retention D7` · `DAU/MAU` · `Session/AU`) mở được ở **cả ba sân**, ngay tại ô đang đứng: *"đôi khi xem theo thị trường mà nhìn thấy các chỉ số Prod luôn thì cũng tốt"*. Nó **không có `root`** — không tách con số đang xem mà nói thêm một chuyện khác về đúng ô ấy, nên điều kiện mở là **DỮ LIỆU** chứ không phải chỉ số |
| **Loại chiều thứ NĂM (`usage`), vì bốn loại cũ đều đòi một phép cộng khép** | `cut` hứa `Σ con = cha` · `metric` hứa `Σ trường con = trường cha` · `factor` hứa `Σ đóng góp = Δ cha` · `book` hứa `Σ(mix+rate) = Δ tỉ số`. Bốn tỉ số Prod Usage **không cộng lại thành gì** — chúng là bốn phép đo song song của cùng một ô. Khai nó là `metric` thì module dừng lúc nạp; né bằng `resid:True` thì trang in một "phần dư" bịa |
| **Node con của chiều này là LÁ, `share:null`** | "bổ Retention D1 theo Country" chính là đi bậc Country rồi mở lại chiều này ở node ấy — một đường đã có. `leaf:true` nói ra điều đó thay vì để cú bấm im lặng không làm gì (§44); không có tỉ trọng để khoe vì bốn con số không chia nhau một cái tổng |
| **Kỳ đối chiếu của riêng `Prod Usage` là THÁNG DƯƠNG LỊCH** | trang so `PoP` bằng đúng số ngày liền trước, mà nguồn chỉ tính được tỉ lệ cho một tháng trọn — mẫu số thật không có trong file (suy ngược phân số: mẫu số của `R7 Rate1` ra **2** trong khi `New User1` của đúng ô ấy là **162**). Trang **in câu ấy ra** và hai kỳ đối chiếu của chiều này không trộn với hai kỳ của phần còn lại |
| **Ô gộp một phần thị trường in `—`, KHÔNG in `≈`** | đo lại bằng đúng mẫu số của nguồn trên 13 sản phẩm kỳ 08/2026: cộng ngang thị trường làm `Retention D1` lệch **+2,5%..+316%** và `Retention D7` lệch **+5,7%..+1.310%**. Ở biên độ đó một dấu `≈` là mời người đọc tin một con số sai gấp mười bốn lần. Node **phủ đủ** thị trường thì lấy thẳng dòng `Total` của Power BI (phần Leader chốt, vẫn giữ) |
| **Hai rổ `Other` / `OtherCore`, không rổ nào suy ra được từ rổ kia** | `Other` là "phần còn lại CỦA MỘT BỘ MÃ": gói lá sân UA đi theo **15 mã** (view `product_perf`), gói `uab` đi theo **11 mã** (view `core`), lệch đúng **IN · MM · MX · PH** = 5,71% lượt cài của kỳ. Cộng rổ này ra rổ kia là đúng phép cộng vừa bị cấm, nên **chính nguồn** tính sẵn cả hai rổ |
| Trạng thái ở **URL hash** | `#i=total&c=pop&p=cat:JA!mkt:JP` — gửi link cho Leader là gửi đúng chỗ mình đang đứng, và `history.pushState` biến nút Back của trình duyệt thành nút quay lui miễn phí |

**BA LOẠI CHIỀU, KHÔNG PHẢI MỘT.** `cut` **cắt tập lát** (thêm một bậc breadcrumb) · `metric`
**đổi trường** trên đúng tập lát đang đứng · `factor` **bổ MỨC ĐỔI của một chỉ số thành các nhân tử
NHÂN với nhau** (`Transfer = User Tổng × %CR_Tổng × ARPPU`, sân Business). Ba luật cộng khác nhau
nên chúng là ba mã khác nhau, không phải một cờ boolean.

Chiều `factor` **không phá luật gốc của sân** (*Σ node con = node cha*): node cha ở đó là **Δ của
node cha**, và phép phân rã LMDI cho tổng **khít từng đồng** (kỳ 2026-07: ΔTransfer −1.335.086.676
ở PoP). Cả ba nhân tử bổ tiếp được — `User Tổng` là TỔNG nên bổ như chiều cắt lát, `%CR_Tổng` và
`ARPPU` là TỈ SỐ nên bổ bằng **Mix-vs-Rate đối xứng** (`Σ(mix + rate) = Δ tỉ số`, kiểm bằng phép
cộng). Node của một tỉ số **in cả hai phần**, không in mỗi tổng — nghịch lý Simpson.

**CÂY DOANH THU BA NHÁNH, MỖI NHÁNH MỘT CÁCH ĐỌC** (Leader MKT chốt 28/08/2026). `Transfer`
(IAP + Mobile) phân rã **đủ ba** nhân tử · `Web` chỉ **hai** (`Số đơn Web × ARPPU_Web` — nguồn không
đo user Web nên nó **không có** `%CR_Tổng`, và bịa một mẫu số cho đủ ba là dựng lại đúng lỗi vừa
sửa) · `Admob` **không phân rã được** vì nó không sinh một đơn nào, nên node của nó mang chip
*không sinh đơn* và chiều `Nhân tử` ở đó khoá **kèm câu riêng**.

Node cha đổi từ `Re` sang `Transfer` vì công thức cũ khép về mặt số học nhưng **ba thừa số không
cùng một phạm vi**: `Re` gồm `Admob` (MA kỳ 7/2026: 27,5% doanh thu, **0 đơn**) · `Số đơn` gồm đơn
Web trong khi `User Tổng` không có user Web (CR danh mục phồng **4,8%**, riêng MA **5,8%**) · và
`ARPU` của nguồn thực ra là ARPPU-có-Admob. Chi tiết, số đo, và **sáu** cổng canh nó (phép 18–21 +
22–25): [`.claude/rules/ua-portfolio-report.md`](../.claude/rules/ua-portfolio-report.md) §42–§44.

**MỘT NGÕ CỤT PHẢI NÓI RA LÀ NGÕ CỤT** (§44). Ở bậc sâu nhất, trang **vẫn dựng ô chọn chiều** và
neo nó **DƯỚI** node đang đứng, ba khối chữ đổi sang bản *"hết chiều để bổ"* kể rõ còn chiều nào và
vì sao khoá, và phép xếp **chừa chỗ cho sidebar** để không node nào bị che. Trang tự nói còn một bậc
rồi không đưa ra bậc đó là cách chắc chắn nhất để người đọc kết luận sản phẩm hỏng — và đó đúng là
điều đã xảy ra ngày 28/08/2026.

**Năm chiều CỦA SÂN UA, và chúng cũng KHÔNG cùng loại.** `Category`/`Country`/`Project`/`Platform`
**cắt tập lát**; `Paid-Organic` **đổi chỉ số đang xem** trên đúng tập lát hiện tại, không thêm bậc
breadcrumb — vì Paid User và Organic User đã là hai trong bốn điểm đầu. Sân UA **không có chiều
`factor`**: `Paid + Organic = Total` là một phép CỘNG, đã có `mix` lo.
Nút chiều không hợp lệ thì `disabled` **kèm
chữ lý do**, không bao giờ biến mất.

**Hàm gộp JS phải tái tạo `common.paired_sum` từng dòng.** Bẫy phải viết đúng ngay:
`isFinite(null)` trả `true` trong JS — chỉ `typeof x === 'number'` mới tương đương
`isinstance(x, (int, float))` bên Python.

**Mẫu câu bị chặn từ nhân quả.** `NOTE_TPL` tự kiểm lúc nạp module: mọi mẫu phải có `{n}`, ≤2 mệnh
đề, ≤240 ký tự, và **không được chứa** "do" / "vì" / "khiến" / "dẫn đến" / "nguyên nhân" — thẻ chỉ
mô tả **tỉ trọng và mức đổi**, không quy nhân quả. Mục *Cách đọc* của trang bổ nói thẳng: *đây là
phép bổ số, không phải phép truy nguyên nhân*.

---

## 6. Nghiệm thu — ba tầng cổng, rồi mắt người

```bash
python scripts/ua_weekly/build_usage.py   --period 2026-08            # 6 cổng của chặng Prod Usage
python scripts/ua_portfolio/gate.py       --period 2026-07 --no-dom   # tầng khuôn + dữ liệu
python scripts/ua_portfolio/gate.py       --period 2026-07            # + tầng trang thật
python scripts/ua_portfolio/selftest.py   --period 2026-07            # 82/82 phép đục lỗ (--fast: 74)
python scripts/ua_portfolio/explore_gate.py     --period 2026-07      # 39/39 trên BA sân (ua + biz + arppu)
python scripts/ua_portfolio/explore_selftest.py --period 2026-07      # 219/219 (--fast: 63) — MỘT lần mỗi pha
python scripts/visual_lint.py --html <trang> --shots <thư mục ảnh>
```

Sáu cổng của `build_usage` chạy **trước khi ghi** file lát, lệch là dừng sạch — không có bản "ghi tạm
rồi sửa sau": kỳ phủ trọn tháng dương lịch · mỗi sản phẩm có đủ độ cắt (3 nền tảng × rổ/tổng) · mọi mã
thị trường đã khai đều có mặt trong kho thô · dòng `App` **nằm giữa** Android và iOS ở mọi ô có cả hai
(nếu không thì một trong ba dòng đọc sai độ cắt) · `DAU/MAU1` của nguồn bằng đúng `DAU1/MAU1` của chính
dòng đó trong 1e-9 · gói nhúng dưới trần 160 KB. Kỳ lệch ngày dừng ở cổng 1 là **đúng**, không phải lỗi
cần gỡ: chiều `Prod Usage` khoá kèm lý do và phần còn lại của trang không đổi.

Mốc của kỳ tháng 7/2026 (đo lại 02/09/2026): trang tĩnh **800.757 byte** · artifact **798.155** ·
trang bổ **440.829** · artifact bản bổ **440.603** · bảng lớp 1 **91.961** · `visual_lint`
**41 pass / 0 warn / 0 fail** (trang tĩnh) và **30 pass / 0 warn / 0 fail** (trang bổ + bảng
lớp 1). Con số cũ ở dòng này là mốc bản v3 ngày 25/08 và đã đứng nguyên qua ba lượt dựng — nó
nói trang bổ nặng 111.597 byte trong khi file trên đĩa nặng gấp gần bốn lần, tức tài liệu nói
ngược thứ đang nằm trong repo. Dựng lại trang thì đo lại dòng này.

**Đo lại 05/09/2026, sau khi thêm sân ARPPU** — trang bổ nay dựng được BỐN bộ sân, nên một con số
duy nhất không còn mô tả được nó:

| Bộ sân | trang bổ | artifact | bảng lớp 1 |
|---|---|---|---|
| đủ bộ (ua+biz+arppu) | **552.159** | 551.933 | 105.013 |
| `--stages ua` | 354.618 | 354.392 | 78.866 |
| `--stages biz` | 454.352 | 454.126 | 105.017 |
| `--stages arppu` | 452.045 | 451.819 | 105.019 |

> Đo lại **05/09/2026 lượt hai**, sau khi sân Business dọn mặt node (§58 của rule): trang nặng lên
> vài nghìn byte chứ không nhẹ đi, và đó là đúng — thứ thêm vào là **lời khai** (`face_chips` ·
> `pct_delta` ở cả ba bảng khai) cộng chú thích của chúng, còn thứ bớt đi là vài chuỗi chip trên
> mặt node. Bảng khai nặng hơn dải chip.

`visual_lint` **30 pass · 0 warn · 0 fail** trên từng trang. Bản đủ bộ nặng hơn mốc 02/09 vì nó
mang thêm một sân, KHÔNG phải vì gói lá phình: gói phát MỘT bản mỗi `pack` nên trang ba sân chỉ
nhúng **182.827 byte** gói cho 2 `pack`.

> **Đừng chạy `visual_lint` trên FILE ARTIFACT rồi đọc kết quả như lỗi.** Nó báo
> `28 pass · 1 warn · 1 fail` (`G10 lang` · `G3c theme-color`) và **cả hai đều ĐÚNG THEO THIẾT
> KẾ**: bản artifact là một *mảnh trang* bắt đầu bằng `<title>`, còn `<!doctype html>` ·
> `<html lang="vi">` · `<head>` do nơi phát hành bọc vào lúc đăng. Cổng đúng cho bản artifact
> là `explore_gate.check_artifact_x` — nó MỞ bản đó trong trình duyệt và đòi 0 lỗi JS. Xem
> `.claude/rules/ua-portfolio-report.md` §Nghiệm thu trước khi giao.

| Tầng | Kiểm gì |
|---|---|
| **khuôn** | chương đúng tên / thứ tự / số lần cho từng category · tiêu đề đúng tên báo cáo · khối 5 trường **có giá trị** (soi giá trị, không soi nhãn) · dropdown đủ option, option không có dữ liệu bị vô hiệu hoá **kèm lý do** |
| **dữ liệu** | đối soát số **in trên trang** với tổng cộng tay từ file lát · mẫu số · trống-khác-0 · hai khối so kỳ đúng thứ tự và có nhận xét mang mẫu số · chi chưa ghép được phải nói ra · số giả định phải mang chip · **bất biến cộng**: cả danh mục = tổng các nhóm |
| **trang thật** | bấm từng tab · đổi từng category · gõ thanh tìm · Escape · Enter bằng bàn phím · 390px không cuộn ngang · **tắt JavaScript vẫn đọc được** · bản **artifact** mở lên không chết JS |

`selftest.py` là tầng bảo vệ cho chính cổng: nó **đục lỗ có chủ ý** rồi đòi cổng phải kêu **đúng
chỗ**. Mỗi lỗi đã từng xảy ra có một phép kiểm riêng, và mỗi phép kiểm có một phép đục lỗ chứng minh
nó **biết đỏ**. Ngoài ra có các **phép DƯƠNG** chứng minh luật thật sự chạy — thứ bắt được lỗi tệ
nhất: một phép kiểm im lặng vì nó không bao giờ khớp gì (regex `visual_lint` P1 từng viết `</>` thay
vì `</\1>` nên **không khớp gì suốt**, trong khi luật tin rằng nó đang canh; luật bật nhãn tầng 3
từng **chưa bao giờ bật** vì nó đo "ai dịch" rồi lấy kết quả đó thay cho "vì sao").

**Cổng xanh chưa phải xong.** Bắt buộc **soi lát ảnh** ở 1440px và 390px, đủ ba tab × ít nhất hai
nhóm ngôn ngữ, và 3 đường bổ của trang tương tác. Lỗi thị giác chỉ hiện ra ở đó: dấu tiếng Việt rời
ra và lệch chỗ ("Vị thê ́ trong ngách" — font `Zen Old Mincho` không có glyph dấu tiếng Việt), nhãn
chồng nhau, hàng cao vọt vì ô xuống dòng.

> Chạy `visual_lint` trên **file artifact** sẽ báo `[FAIL] G10 lang` — đó là **đúng**, không phải
> lỗi: file artifact là một **mảnh trang** (bắt đầu bằng `<title>`), phần `<!doctype html><html
> lang="vi">` do nơi phát hành bọc vào lúc đăng. Cổng đúng cho bản artifact là `gate.check_artifact`
> / `explore_gate.check_artifact_x` — chúng **mở bản artifact trong trình duyệt** và đòi 0 lỗi JS.

**Bị chặn thì sửa, không nới cổng.** Cổng đỏ vì trang nói sai → sửa trang. Cổng đỏ vì cổng sai →
sửa cổng **rồi thêm một phép đục lỗ** chứng minh phiên bản mới biết đỏ.

### 6b. Cổng đỏ hàng loạt? Hỏi "trang có cùng bản với dữ liệu không" TRƯỚC

Trang bổ nhúng sẵn **toàn bộ lát lá** rồi gộp bằng JS, còn cổng lấy `common.paired_sum` chạy trên
**file lát hôm nay** làm oracle. Vì vậy một **file HTML cũ** trên đĩa làm cổng đỏ ở gần như mọi
phép, và mọi dòng lỗi đều có dạng *"trang nói một số, Python nói số khác"* — đọc lên **y hệt** lỗi
phép gộp.

Đã trả giá 26/08/2026: `config/markets.json` nở thêm ba thị trường lõi (CN · FR · HK) nên bộ lát kỳ
2026-07 đi từ **180 → 216 lát**, trang trên đĩa vẫn là bản cũ, cổng ra **123 lỗi trên 11/11 phép**.
Phần lệch ở hai thẻ con `Other` là **7.816** và **5.316** — đúng bằng tổng Total User của ba nước
vừa tách khỏi rổ. Dựng lại trang: **11/11 xanh**, không sửa một dòng phép gộp nào.

Nay cổng tự nói ra, **trước mọi phép khác**:

```
✗ TRANG TRÊN ĐĨA LÀ BẢN CŨ — 180 lát so với 216 lát; chiều mkt: thiếu CN, FR, HK
     dựng lại: python scripts/ua_portfolio/run.py --period <kỳ> --interactive
     mọi phép so số dưới đây đang đo bản cũ, đừng đọc chúng như lỗi phép gộp
```

Thấy dòng này thì **dựng lại rồi chạy lại cổng**; chỉ khi nó KHÔNG hiện mà cổng vẫn đỏ thì mới đi
tìm lỗi phép gộp. Và **không bao giờ nới ngưỡng cổng cho hết đỏ** — bất biến *"tổng các lát ghép =
tổng gộp"* vẫn đúng: đo trên 216 lát, `ads` ghép **216/216 ở cả 16 thị trường** cho cả PoP lẫn YoY;
phần `total` chỉ ghép 165/216 ở YoY đã có §8/§17 canh bằng độ phủ.

---

## 7. Giao hàng

1. cổng ba tầng xanh cả hai trang · `visual_lint` 0 FAIL cả hai · đã soi ảnh;
2. `python scripts/ua_portfolio/run.py --period <kỳ> --artifact` và `--interactive --artifact`;
3. bản `.md` của báo cáo nộp theo cấu trúc chung
   ([`_shared/report-structure-v2.md`](../.claude/skills/_shared/report-structure-v2.md));
4. **qua phản biện The Evil** trước khi trình leadership:
   `Workflow({ scriptPath: '.claude/workflows/the-evil.js', args: { report_path: '<đường dẫn>' } })`;
5. sửa xong bộ dựng thì chạy lại thứ sinh tự động trước khi commit: `gen_skill_readme.py` ·
   `data_registry_scan.py` · `agnostic_census.py` · `pointer_lint.py`.

---

## 8. Bảng tra sự cố

| Hiện tượng | Nguyên nhân đã biết | Chỗ sửa |
|---|---|---|
| `[khuôn] pane … lệch cấu trúc` | đổi chương trong hàm dựng mà không đổi `STRUCTURE` (hoặc ngược lại) | `blocks.STRUCTURE` + `TOC_SHORT` + `CMP_CHAPTERS` cùng lúc |
| `[khuôn] chương X khai khối so kỳ '…' nhưng nằm ở phần '…'` | `CMP_CHAPTERS` và `STRUCTURE` trôi khỏi nhau | khai lại cho khớp; chương không mang khối "chỉ số + Δ" thì **đừng** khai vào `CMP_CHAPTERS` |
| Tắt JS thì trang trắng | `.reveal{opacity:0}` vô điều kiện | phải là `html.js .reveal{…}` + `classList.add('js')` ở câu đầu của JS |
| JS bật đúng class mà chương vẫn trong suốt | **luật ẩn thắng luật hiện vì độ ưu tiên**: `html.js .reveal{opacity:0}` (0,2,1) đè `.reveal.in{opacity:1}` (0,2,0) | cặp ẩn/hiện phải **cùng mức**: `html.js .reveal.in{…}` |
| Bản nội bộ tốt, **bản artifact chết JS** | phép cắt khớp **nguyên văn cả khối JS**, thêm một dòng là phép khớp trượt **im lặng** → `btn` null → mọi JS phía sau chết | cắt bằng **mốc** `/* @themebtn:start\|end */` và **báo lỗi khi thiếu mốc**; bọc khối nút trong `if(btn)` |
| Sáu ngăn ngôn ngữ hiện **bảng ASA giống hệt nhau** | đọc chung một file không mang token nhóm | `analysis._asa_read` chỉ đọc file của nhóm đang xem; `gate.check_no_borrow` canh cả ba bảng ASA |
| Ngăn "Tất cả" toàn dòng của một nhóm | cap cắt trước khi chia hạn ngạch → nhóm đầu tiên chiếm hết | **vòng hạn ngạch chạy TRƯỚC**: mỗi nhóm có số lấy ≥2 dòng của chính nó, rồi mới lấp phần còn lại |
| "nhóm này không chi kênh X" mà thực tế có chi | tên kênh trong lát là **tên người đọc** ("Apple Search Ads"), so chuỗi `asa` ra 0 | bảng tra `data.CHANNEL_ALIASES` |
| Số của cả danh mục **bằng đúng** số của một nhóm | **che biến**: `want` dùng cho tập sản phẩm bị gán đè bằng alias kênh trong vòng lặp → từ lát thứ hai luôn `continue` | tách tên biến; cổng có **bất biến cộng** `ALL == Σ nhóm` cho cả 4 kênh |
| Tỉ trọng mua ra 105,6% | cộng riêng từng trường rồi chia — tử số 24 lát, mẫu số 5 lát | `common.RATIO_PAIRS` + `_ratio`: tử và mẫu **cùng tập lát** |
| Lượt cài kênh tự báo **thật sự** nhiều hơn tổng cửa hàng | hai phép đo khác nhau (cửa hàng đếm thiết bị, kênh đếm lượt gán) | `render.mix_cell` gắn chip cảnh báo — **không** im lặng in ra như tỉ trọng bình thường |
| `Organic User` lệch khi đổi cách gộp | Organic là **số dư**, không bất biến (đo: +94 user trên 408.674) | đối soát cả bốn trường và **nói ra** phần lệch, đừng làm tròn cho khớp |
| Apple trả 429 hàng loạt khi kéo thị phần | Apple **chặn nhịp theo giờ** ở endpoint báo cáo tuỳ biến (đo: 15 lần 429; xoá báo cáo cũ **không** giải toả) | chờ theo thang **phút** rồi thử lại · in số chunk hỏng · kéo **một bản gộp** cho cả danh mục rồi lọc theo `app_code` |
| Apple từ chối cả chunk vì một mã nước | `INVALID_CONDITION_INPUT … values: TR` | bỏ đúng mã nước đó rồi chạy lại chunk, đừng mất cả nhóm |
| `import render` nạp sai module | bộ tuần có module **trùng tên** (`common`, `render`, `run`, `gate`, `selftest`) | `common.py` phải **append** `sys.path`, không insert |
| Thêm màu là cổng đỏ | trần **18 mã màu / 3 hue / 2 font** đã **kín** | mọi trạng thái mới dùng `color-mix`; muốn màu mới thì phải **thay** một màu |

---

## 9. Đổi cấu trúc trang mà không làm vỡ gì

Thứ tự bắt buộc — **tầng số trước, tầng khuôn sau, chữ của kỳ sau cùng**:

1. **chốt mốc**: `gate.py --no-dom` + `selftest.py --fast`, ghi lại số lỗi có sẵn và số phép đạt;
2. **tầng số**: thêm `keyf` vào `data.rollups` + đo số ô / mẫu số cùng kỳ / median **trước khi vẽ**;
3. **tầng khuôn**: `STRUCTURE` + `TOC_SHORT` + `CMP_CHAPTERS` cùng lúc, rồi viết lại hàm `pane_*`;
4. **neo chương**: sửa `gate.ASA_CHAP` và mọi neo chương trong `gate.py` / `selftest.py`;
5. **chữ của kỳ**: sổ ghi chú + `NOTES_TEMPLATE`;
6. **cổng mới**: mỗi lỗi vừa sửa được một phép kiểm riêng, mỗi phép kiểm được một phép đục lỗ;
7. **nghiệm thu**: cổng ba tầng + `visual_lint` + soi ảnh + cập nhật
   [`.claude/rules/ua-portfolio-report.md`](../.claude/rules/ua-portfolio-report.md).

Tách **bước đổi neo** khỏi **bước đổi luật** — để phân biệt "vỡ vì neo" với "vỡ vì luật" khi
`selftest` đỏ.

### Bốn thứ cố tình KHÔNG làm

- **không** thêm bảng `lang_market_product` — đã đo: trùng khít `market_product` vì `paired_sum` đã
  lọc theo nhóm **trước khi** gộp. Thêm = bảng thứ hai cùng số liệu, chờ ngày trôi khỏi nhau;
- **không** dựng cột "vì sao" cho phần cùng kỳ — không tồn tại bản ghi cài đặt của năm trước;
- **không** tách thị phần ngành theo category — vẫn là số giả định, bổ nó ra 5 nhánh = **nhân năm số
  bịa**;
- **không** dựng lại `fig_quadrant` (scatter bốn góc): ngưỡng chia góc là trung vị của **chính kỳ**
  nên một thị trường đổi khuyến nghị mà số của nó không đổi, và diện tích bong bóng mã hoá chi mà
  không có chú giải kích thước.
