---
paths:
  - "scripts/ua_portfolio/**"
  - "Portfolio/Reports/Visual/_notes/ua-portfolio_*"
  - "Portfolio/Audited/ua-portfolio/**"
---

# Báo cáo danh mục UA — luật khi đụng vào bộ dựng

> Path-scoped rule — tự nạp khi Claude đụng `scripts/ua_portfolio/**`. Đây là báo cáo **cấp danh mục**
> cho Manager/CMO, khác hẳn báo cáo tuần (tác nghiệp, từng lát sản phẩm × cửa hàng × thị trường):
> [`.claude/rules/ua-weekly-report.md`](ua-weekly-report.md).

> **Quy trình dựng đầy đủ** (thứ tự các bước, ai quyết cái gì, cách đọc kết quả cổng):
> [`docs/how-to-build-ua-portfolio-report.md`](../../docs/how-to-build-ua-portfolio-report.md).
> File này chỉ nói *đừng làm gì*.

Một lệnh chạy tất cả:

```bash
python scripts/ua_portfolio/run.py --period 2026-07 --new       # tạo sổ ghi chú của kỳ
python scripts/ua_portfolio/run.py --period 2026-07 --artifact  # dựng trang + cổng kiểm 3 tầng
python scripts/ua_portfolio/selftest.py --period 2026-07        # 82 phép đục lỗ, cổng phải đỏ đúng chỗ

python scripts/ua_portfolio/run.py --period 2026-07 --interactive --artifact  # sân node + file bảng lớp 1
python scripts/ua_portfolio/explore_gate.py --period 2026-07                  # 39 phép trên BA sân (ua + biz + arppu)
python scripts/ua_portfolio/explore_gate.py --period 2026-07 --no-dom         # 7–11 giây — dùng khi ĐANG SỬA
python scripts/ua_portfolio/explore_selftest.py --period 2026-07              # 219 phép đục lỗ
python scripts/ua_portfolio/explore_selftest.py --period 2026-07 --fast       # 50–57 giây — dùng khi ĐANG SỬA
```

**Cổng KHÔNG chỉ có 39 phép của `explore_gate`.** SÁU phép nữa chạy **lúc NẠP MODULE**
`explore_blocks` — trước cả khi có một trang để soi, nên chúng là chỗ chặn rẻ nhất và sớm nhất:
`_assert_dim_home` (mỗi họ trường của tầng số phải có nhà trong bảng chiều) · `_assert_pkg_why`
(sáu lý do khoá khác nhau, không còn chỗ điền bỏ trống) · `_assert_gap_chip` + `_checked_cfg`
(chip lý do của ô `—` không rỗng, ở CẢ hằng số lẫn dây nối gửi sang JS) · `_assert_book_mark`
(nhãn sổ nội bộ mang chữ phân biệt và không đọc trùng nhãn sân UA) · `_assert_pkg_scope` (sổ của
một sản phẩm không đọc sang nhánh sản phẩm khác — đo trên dữ liệu thật) · `_assert_usage_decl`
(bốn chỉ số `Prod Usage` đủ nhãn + đơn vị, năm lý do khoá khác nhau đôi một, hai mẫu câu còn đủ
chỗ điền — §59). Nhóm **M** của `explore_selftest` là 14 đòn chứng minh năm phép đầu biết đỏ, nhóm
**P** là 3 đòn cho phép thứ sáu. Chúng sinh ra sau một vòng nghiệm thu độc lập 03/09/2026 trong đó
**8 đòn đi lọt trọn 34 phép + 175 đòn cũ** — xem §48 · §49.

**Ba file, ba vai, hai cổng.** Trang tĩnh là bản đọc-tuần-tự (hợp đồng cấu trúc, in được, **tắt JS
vẫn đọc được**); **sân node** (`…portfolio-explore_…`) là bản tra-cứu — người đọc bấm tới đâu cây mở
tới đó; **file bảng lớp 1** (`…portfolio-explore-tables_…`) là bản đọc-hết-một-lượt, **không có một
thẻ `<script>` nào**, dành cho người tắt JS và cho máy in. Cả ba đọc **cùng một bộ lát**, và
`explore_gate.check_static_vs_js` đòi đúng điều đó — không file nào được nói một con số khác.

---

## Năm mươi chín điều phải nhớ trước khi sửa bất cứ gì

1. **KHÔNG có đường ống dữ liệu riêng.** Bộ này đọc đúng ba file lát mà bộ báo cáo tuần sinh ra cho
   kỳ đó (`ov_slices.json`, `paid_slices.json`, `aso_slices.json`) rồi gộp lên. Nhờ vậy hai báo cáo
   **không thể nói hai con số khác nhau**. Muốn đổi cách đo lượt cài → sửa ở `scripts/ua_weekly/`,
   chỗ này tự theo. Thêm một đường đọc CSV thô ở đây = phá đúng thứ đang bảo vệ.

2. **Cấu trúc trang khai ở ĐÚNG MỘT chỗ**: `TIERS` / `PLAT_TIERS` / `TIER_SHORT` (tên sáu tầng phân
   rã) rồi từ đó **sinh ra** `STRUCTURE` và `TOC_SHORT`, cạnh `PARTS` / `STRUCTURE_EXTRA` /
   `STRUCTURE_EMPTY` / `CMP` / `CMP_CHAPTERS` trong `scripts/ua_portfolio/blocks.py`. Tên tầng gõ
   **một lần**: hai phần so kỳ dùng chung đúng danh sách đó nên chúng không thể trôi khỏi nhau.
   Mỗi mục của `STRUCTURE` là **bộ ba** `(số chương, tên chương, phần)`. Hàm dựng pane tự đối chiếu
   lại với bảng khai (`_assert_structure`, dừng ngay khi lệch **cả danh sách chương lẫn thứ tự
   PHẦN**) và `gate.py` đọc chính bảng đó. `CMP_CHAPTERS` khai TAY (chương nào mang khối so kỳ,
   loại nào) và module tự bắt khớp với `STRUCTURE` lúc nạp — vì chương B, C của tab nền tảng cũng
   thuộc phần liền kỳ nhưng không mang khối "chỉ số + Δ".

3. **BỐ CỤC LÀ BA PHẦN, và đây là luật quan trọng nhất của trang** (Leader MKT chốt 25/08/2026):
   **toàn bộ phép so liền kỳ đứng trước** → **toàn bộ phép so cùng kỳ năm trước đứng sau** → phần
   không phụ thuộc phép so (thị phần · việc cần quyết · cách đọc). Bản 23/08 xen kẽ hai phép so
   trong TỪNG chương nên người đọc phải đổi trục thời gian liên tục.
   Trong mỗi phần so kỳ là **đúng một phép phân rã SÁU TẦNG** (Leader MKT chốt 25/08/2026):
   **tổng danh mục → Category → Country → Project → Platform → tỉ trọng Paid/Organic**. Tab Tổng
   quan 15 chương (01–06 liền kỳ · 07–12 cùng kỳ · 13–15 không so); hai tab nền tảng 10 chương
   (A–D · E–H · I–J) vì tầng Platform đã bị chính cái tab cố định và Country+Project gộp một chương,
   cộng chương **K** *Từ khoá cần biết* chỉ ở iOS. **Tên chương lặp lại giữa hai phần là CÓ Ý** —
   cùng một cách bổ, khác kỳ đối chiếu.
   **Chương G (cùng kỳ) KHÔNG có cột "vì sao"**: sổ `*_ops.json` chỉ có bản ghi **của kỳ này**,
   không tồn tại bản ghi của năm trước — dựng cột đó là **bịa bằng chứng**, và `chapter-lead` của
   chương đó nói thẳng điều đó.
   Mỗi chương mang **đúng một** khối `cmp_block` với nhãn kỳ đối chiếu, bảng hai cột (*số kỳ
   này* + *Δ*) và **nhận xét riêng sinh từ số** (`cmp_note`). Ô tỉ số của kỳ đối chiếu in **MỨC**
   kèm chữ "mức kỳ đối chiếu" — chênh của một tỉ trọng là *điểm*, không phải %.
   Cổng kiểm ba lớp cho luật này: `_assert_structure` (lúc dựng) · `gate.check_parts` (thứ tự phần
   + chương nằm đúng phần) · `gate.check_data` phép (7) (mỗi chương đúng một khối, đúng loại).
   **Hai phần phải ĐỐI XỨNG**: thêm hình cho phần liền kỳ thì phải thêm cho phần cùng kỳ, trừ khi
   hình đó không phụ thuộc kỳ đối chiếu (cơ cấu Paid/Organic của kỳ này) — lúc đó vẽ ở phần đầu và
   phần sau trỏ sang, đừng vẽ lại.

4. **Tên báo cáo là cấu trúc** (`REPORT_NAME`): `<h1>` luôn là `UA Portfolio Report — <kỳ>`, câu
   nhận định của kỳ xuống `p.finding` ngay dưới. Kèm **khối 5 trường bắt buộc** (`META_FIELDS`) ngay
   dưới tiêu đề; cổng soi **giá trị**, không soi nhãn.

5. **Nhãn chỉ số lấy từ sổ khai, không tự dịch.** `scripts/metric_labels.py` đọc
   `config/portfolio_metrics.json` (`label_en` + `label_vi`) và là nguồn duy nhất cho **cả** báo cáo
   tuần và báo cáo danh mục. **Khoá trong sổ khai là TÊN CỘT Business Metrics** — 6 script khác tra
   theo khoá đó, đổi khoá là lỗi im lặng; chỉ được THÊM `label_en`. `report_lint` có phép W16 chặn
   nhãn bị dịch.

6. **Biểu đồ phải trả lời một câu hỏi quyết định, và mọi mã hoá phải có chú giải.**
   `render.legend()` in chú giải ngay dưới tiêu đề; trục có nhãn hướng; mốc neo mang nghĩa; **cắt
   danh sách thì phải nói ra**. `fig_quadrant` (scatter bốn góc) **đã bỏ** 23/08/2026 — ngưỡng chia
   góc là trung vị của chính kỳ nên một thị trường đổi khuyến nghị mà số của nó không đổi, và diện
   tích bong bóng mã hoá chi mà không có chú giải kích thước. Đừng dựng lại.

7. **Chữ của kỳ nằm ngoài code**: `Portfolio/Reports/Visual/_notes/ua-portfolio_<kỳ>.json`
   (hero, quyết định, cảnh báo, khoảng trống dữ liệu). Sửa `.py` để thêm một câu của kỳ = phá khuôn.
   Cổng kiểm đòi sổ này ĐẦY: thiếu hero, sai dạng "Vị trí - Tên", dưới 3 dòng quyết định là đỏ.

8. **SO KỲ CHỈ TRÊN TẬP LÁT GHÉP, và phần trăm luôn kèm mẫu số.** Cộng thô hai kỳ rồi chia là so hai
   rổ khác nhau — đo 23/08/2026 trên chính kỳ tháng 7: cách cộng thô cho iOS "+317% cùng kỳ" chỉ vì
   App Store Connect giữ khoảng 7 tháng. Mọi phép so đi qua `common.d_paired`, mọi ô ghi
   `(n=… lát ghép)`.

9. **Tỉ số phải có tử và mẫu trên CÙNG tập lát** (`common.RATIO_PAIRS` + `_ratio`). Cộng riêng từng
   trường rồi chia cho ra "tỉ trọng mua 105,6%" — đã dính khi soi trang. Còn khi lượt cài các kênh
   tự báo **thật sự** nhiều hơn tổng của cửa hàng thì ô mang chip cảnh báo (`render.mix_cell`),
   không im lặng in ra như một tỉ trọng bình thường.

10. **Bản ghi làm "vì sao" phải CỤ THỂ, và phải THUỘC SẢN PHẨM CÓ MẶT TRONG Ô.**
   *Cụ thể*: bản ghi cấp danh mục (`*|*|*|Kênh`) khớp mọi ô nên nếu nhận nó làm lý do thì thị trường
   nào cũng hiện đúng ba dòng giống nhau — nhìn như đã giải thích mà chưa nói gì.
   `analysis._specificity` lọc theo độ cụ thể, xếp cụ-thể-trước rồi mới-trước; số bản ghi cấp danh
   mục được **đếm MỘT LẦN cho mỗi nền tảng** (`analysis.count_global`) — bản cũ cộng qua từng thị
   trường nên in **80** trong khi số đúng là **16**.
   *Thuộc sản phẩm có mặt*: `_match()` bản cũ tách mã sản phẩm ra khỏi khoá rồi **vứt đi**, chỉ so
   nền tảng + thị trường. Sổ bản ghi kỳ 7/2026 chỉ có app `MA`, nên ngăn ZH/KO/DE/MULTI trên Android
   có **15/15 dòng** gán cho `MA` — ngăn Tiếng Đức hiện *"Sản phẩm kéo TG −680"* cạnh *"vì sao: có
   bản ghi MA"*. Nay `records()` nhận `allow_products`, tập cho phép dựng **từ chính bảng gộp**
   `platform_market_product` (không từ sổ khai), và bản ghi của sản phẩm ngoài nhóm bị **BỎ HẲN** —
   không được dán nhãn "cấp danh mục", vì khoá `MA|Android|*` đã gán cho MA rồi; dán nhãn mơ hồ lên
   nó chính là **mượn số ở cột chữ**. Số dòng bị bỏ được in ra và **khác nhau theo từng ngăn**.
   Hệ quả thật: **29 ô của bốn ngăn ZH/KO/DE/MULTI mất sạch bằng chứng** và chuyển sang nhãn tầng 3.
   Đó là sự thật của kỳ, không phải trang xuống cấp — và **luật bật nhãn tầng 3 cũng phải sửa**:
   luật cũ `if not tier1 and not enough` đo *"ai dịch"* (tầng 0, số học) rồi lấy nó thay cho *"vì
   sao"*, nên nhãn tầng 3 **chưa bao giờ bật**. Luật đúng: `if not tier1 and (not tier2 or not enough)`.

11. **Chạy xong phải xanh cổng ba tầng** (`run.py` tự gọi `gate.py` ở bước [5]):
   **khuôn** — chương đúng tên/thứ tự/số lần cho từng category, tiêu đề đúng tên báo cáo, khối 5
   trường có giá trị, dropdown đủ option và option không có dữ liệu phải bị vô hiệu hoá kèm lý do;
   **dữ liệu** — đối soát số **in trên trang** với tổng cộng tay từ file lát, mẫu số, trống-khác-0,
   hai khối so kỳ đúng thứ tự và có nhận xét mang mẫu số, chi chưa ghép được phải nói ra, số giả
   định phải mang chip;
   **trang thật** — bấm từng tab, đổi từng category, gõ thanh tìm, Escape, Enter bằng bàn phím,
   390px không cuộn ngang, **và tắt JavaScript vẫn đọc được**.
   Sửa gì trong bộ này cũng chạy lại `selftest.py` — nó đục lỗ có chủ ý rồi đòi cổng phải kêu
   **đúng chỗ**. Phải 0 phép không đạt.

12. **BẢN ARTIFACT phải tự chứng minh — bản nội bộ xanh KHÔNG bảo đảm nó chạy.** `run.to_artifact()`
   là một *biến đổi* của trang (cắt nút đổi nền và cắt khối JS của nút), nên nó có thể chết JS trong
   khi bản nội bộ vẫn tốt. Đã dính 24/08/2026: phép cắt khớp **nguyên văn cả khối JS**, thêm một
   dòng vào giữa khối là phép khớp trượt **im lặng** — nút bị bỏ mà `getElementById('tt')` vẫn còn,
   `btn` là null, câu gán `textContent` ném lỗi và **mọi đoạn JS phía sau chết theo**: không bấm
   được tab, 98 chương ở dưới trong suốt. Ba luật từ đó: cắt bằng **mốc** `/* @themebtn:start|end */`
   và **báo lỗi khi thiếu mốc** (không bao giờ `str.replace` im lặng) · khối nút bọc trong `if(btn)`
   · `gate.check_artifact` mở **bản artifact** trong trình duyệt, cuộn hết trang rồi đo `opacity`
   thật của từng chương, bấm sang tab iOS, và đòi 0 lỗi JS.

13. **CHỮ CỦA KỲ PHẢI ĐỌC ĐƯỢC, không chỉ đầy đủ.** Bản 23/08 có đủ mọi trường mà vẫn bị trả lại vì
   nhồi 6 câu + 8 con số vào một đoạn ở hero, và mỗi việc cần quyết là một đoạn 4–6 câu. Khuôn bây
   giờ: `hero_lead` **trần 240 ký tự, ≤2 câu** · số chốt xuống `hero_keys` (3–5 ô, mỗi ô một con số
   + một mệnh đề) · phép so nhiều chiều xuống `hero_bang` (bảng nhỏ, mỗi ô có mẫu số) · việc cần
   quyết là **bốn ô có nhãn** (`viec` · `so` · `quyet` · `biet_dung`, mỗi ô trần 300 ký tự) · cảnh
   báo có `nhan` đứng đầu để quét mắt. `gate.check_readable` chặn cả sáu điều; `visual_lint` phép
   **P1** đo độ dài đoạn văn của **mọi** trang (WARN >520 ký tự, FAIL >900) nên lỗi này không lọt
   sang báo cáo khác.

14. **Dữ liệu ASA đọc THEO NHÓM NGÔN NGỮ, không dùng chung.** File kết quả của
   `asa_category_sov.py` mang **token nhóm** (`sov_by_category_ZH_<kỳ>.csv`), và
   `analysis._asa_read` chỉ đọc file của nhóm đang xem; ngăn "Tất cả" là phép GỘP các nhóm rồi
   **xếp theo chi** — kèm luật *mọi nhóm có số phải có ít nhất một dòng*, không thì nhóm nhỏ biến
   mất khỏi bảng. Bản 23/08 đọc chung một file không mang tên nhóm nên **sáu ngăn hiện cùng 12
   dòng của bốn app tiếng Nhật** — vi phạm luật KHÔNG MƯỢN mà không ai thấy vì ngăn nào cũng có số.
   `gate.check_no_borrow` canh cả ba bảng ASA (thị phần ở tab Tổng quan, thị phần ở tab iOS, bảng
   từ khoá): hai nhóm khác nhau không được có bảng giống hệt nhau.

15. **"Chưa kéo được" KHÁC "bằng 0", và trang phải nói rõ cái nào.** `data.channel_spend` đọc chi
   thật của nhóm từ spine paid (nguồn độc lập) để chọn câu: *không chi đồng nào trên kênh này* hay
   *có chi mà chưa kéo được số*. Bảng rỗng không nhãn bị đọc thành "nhóm này không có thị phần" —
   trong khi nhóm tiếng Trung đang tiêu 38% ngân sách ASA của danh mục. Ngưỡng chi để lọc dòng là
   **tương đối theo nhóm** (2% chi của nhóm, trần 200 USD): ngưỡng cứng hợp với nhóm tiêu 12.000
   USD sẽ xoá sạch nhóm tiêu 2.000 USD.

16. **Hạn ngạch nhóm PHẢI chạy TRƯỚC khi cắt trần.** `asa_keywords` bản cũ gộp theo `(market, kw)`
   rồi duyệt `for group in (brand, bigspend, items)` với `cap=20` — nhóm lớn nhất riêng phần brand
   đã 23 dòng nên `break` ngay ở nhóm đầu và ngăn **"Tất cả" ra 20/20 dòng của ĐÚNG MỘT nhóm**, `<tbody>`
   MD5 **trùng khít** ngăn của nhóm đó. Nay khoá gộp là `(nhóm, market, kw)`, **vòng hạn ngạch chạy trước**
   (mỗi nhóm có số lấy ≥2 dòng chi lớn nhất của chính nó) rồi mới lấp phần còn lại theo luật cũ.
   Cùng luật đó cho mọi bảng gộp-nhiều-nhóm: `check_all_pane_union` đòi ngăn Tất cả có ít nhất một
   dòng của **mỗi nhóm có số**, và `check_no_borrow` **không còn bỏ qua ngăn ALL** — chính ngoại lệ
   `if code == "ALL": continue` là lý do cổng không bắt được bảng 20/20 dòng.

17. **MẪU SỐ MỎNG và ĐỘ PHỦ là hai tín hiệu KHÁC nhau — cả hai đều in ra, chỉ một cái chặn `%`.**
   `n_pair == 0` → `—` + chip *không so được*, **không quy về 0** · `n_pair ≤ 2` → vẫn in `%` kèm
   `(n=… lát ghép)` + chip *mẫu mỏng*, nhưng **không được dùng để sinh nhận xét** · **độ phủ < 60%
   → CHẶN `%`**, in mức chênh tuyệt đối trên phần ghép + chip *phủ 41%* · nền dưới ngưỡng
   (`_th.min_users`, **không gõ cứng**) → số tuyệt đối + chip *nền quá nhỏ*.
   **Không chặn theo `n`**: đã đo, ở tầng Project **156/156 ô** có `n < 5` — ngưỡng `n` sẽ xoá sạch
   đúng cái tầng vừa được yêu cầu thêm vào. `n` ở đây là *số lát gộp vào ô*, ở lá luôn bằng 1; nó
   **không phải cỡ mẫu thống kê**. Thứ làm `%` nói dối là **độ phủ** — chính nó đẻ ra "iOS +317%".
   Chip kế thừa token `--ink-3`/`--ink-2`, **không thêm mã màu** (trần 18 đã kín).
   **BỐN CHIP NGƯỠNG NÀY KHÔNG CÒN LÊN MẶT NODE của trang bổ từ 06/09/2026** (§58) — luật phát hiện
   ở trên KHÔNG đổi một chữ (chúng vẫn được tính, vẫn chặn `%`, vẫn in ở khối đọc tab Appendix và ở
   trang tĩnh); thứ đổi là CHỖ HIỆN RA trên sân node.

18. **Sổ chữ của kỳ phải mang trường `cate`.** Mọi mục `quyet_dinh` / `canh_bao` / `data_gaps` khai
   `cate`: list mã nhóm (`["KO"]`) hoặc `["ALL"]`. Ngăn một category chỉ hiện mục của mình + mục cấp
   danh mục (có chip), rồi nói ra *"còn N việc thuộc category khác — xem ở ngăn Tất cả"*. Thiếu
   `cate` là **cổng đỏ** (`check_readable`). Trước đó chương "Việc cần quyết" và "Cách đọc" **trùng
   khít MD5 ở cả 6 ngăn**: người đọc ngăn của nhóm nhỏ thấy nguyên văn câu nhận định của **một nhóm khác** ("… đảo 65,8 điểm
   phần trăm…").
   Chương **"Cách đọc" cố tình KHÔNG lọc** — định nghĩa chỉ số, độ hạt hai nền tảng và luật tập lát
   ghép **đúng là chung**; chỉ `data_gaps` và khối *"Phạm vi của category đang xem"* sinh riêng.
   Cũng **không** ép số bản ghi cấp danh mục khác nhau giữa các ngăn: bản ghi `*|*|*` không mang mã
   sản phẩm nên không thể quy về category.

19. **Sân node: nhúng LÁ, gộp bằng JS, và cổng phải soi CHÍNH HÀM ĐANG CHẠY.**
   Nhúng **180 lát lá** (đo thật: 34,9 KB) chứ không nhúng cây gộp sẵn (127 KB–1,7 MB, vì phải liệt
   kê mọi đường bổ người đọc tự chọn) — gộp trong JS thì **một hàm gộp duy nhất** sinh mọi ô, chỉ
   cần chứng minh một hàm đúng. Đặt trong `<script type="application/json">` (visual_lint **cắt bỏ**
   khối này trước khi soi nên miễn nhiễm phép đếm mã màu/font/đoạn văn), **giữ nguyên thứ tự khoá**
   của `ov_slices` để tổng JS trùng từng bit với tổng Python.
   Hàm gộp JS phải tái tạo `common.paired_sum` **từng dòng**. Bẫy: `isFinite(null)` trả `true` trong
   JS — chỉ `typeof x === 'number'` mới tương đương `isinstance(x, (int, float))`.
   `explore_gate.check_js_agg` chạy `window.__UAX.aggAll()` qua Playwright rồi so với `paired_sum`
   trên **toàn bộ không gian ô**, đối soát `organic` ở **mọi ô** vì Organic là số dư nên **không bất
   biến** khi đổi cách gộp.
   Năm chiều **không cùng loại**: Category/Country/Project/Platform **cắt tập lát**; `Paid-Organic`
   **đổi chỉ số đang xem** trên đúng tập lát hiện tại, không thêm bậc breadcrumb — vì Paid User và
   Organic User đã là hai trong bốn điểm đầu. Nút chiều không hợp lệ thì `disabled` **kèm chữ lý do**,
   không bao giờ biến mất.
   Mẫu câu khai **một chỗ** (`explore_blocks.NOTE_TPL`) rồi nhúng nguyên vẹn cho JS điền số; module
   tự kiểm lúc nạp: có `{n}`, ≤2 mệnh đề, ≤240 ký tự, và **không chứa từ nhân quả** ("do", "vì",
   "khiến", "dẫn đến", "nguyên nhân") — node chỉ mô tả tỉ trọng và mức đổi. Câu phân tích **luôn nằm
   trong DOM**, chỉ thu gọn thị giác (không `title=`, không tooltip dựng bằng JS) nên trình đọc màn
   hình nghe đúng câu người dùng chuột thấy.

20. **SÂN NODE — bốn luật màn hình, Leader MKT chốt 25/08/2026.** Bản 24/08 bày sẵn cùng lúc: một
   lưới thẻ con, năm bảng lớp 1 gấp ở cuối, một dải năm thẻ tag và hai đoạn dẫn — bị trả lại nguyên
   văn *"vẫn quá bừa bãi"*. Khuôn bây giờ:
   - **Màn hình mở trang chỉ có BỐN node chỉ số**, không lớp con, không dây. Lớp con sinh ra **sau
     cú bấm đầu tiên**; trạng thái "đã bấm chưa" nằm ở hash (`o=0|1`) nên nút Back và link gửi đi
     đều về đúng chỗ. `check_canvas_x` đo `d0` ngay khi nạp và đỏ nếu có node con nào.
   - **CÂY ĐỔ XUỐNG DƯỚI, không đổ sang phải** (chốt vòng ba): mỗi bậc là một HÀNG NGANG, bậc sau
     nằm dưới bậc trước, dây đi từ đáy node cha xuống đỉnh node con. Bản đổ ngang đọc như một cái
     cây lật nghiêng, và trên màn hình rộng-thấp thì mỗi bậc chỉ nhét được 5–6 ô theo chiều dọc
     trong khi thừa cả nghìn pixel bề ngang.
   - **Node cha canh theo ĐÚNG ĐỨA CON ĐÃ CHỌN**, không canh giữa cả dải con — chuỗi node đang
     đứng xếp thành một SỐNG DỌC, mỗi bậc xoè ra hai bên từ đó. Canh giữa cả dải thì mỗi bậc lệch
     vài trăm pixel và tới bậc thứ tư hàng gốc đã trôi hẳn khỏi khung. Bậc CUỐI (chưa chọn gì) vẫn
     canh giữa dải, cắt theo phần lọt khung.
   - **Node nối nhau bằng DÂY, dày theo tỉ trọng của ô con trong ô cha** — đó là chỗ duy nhất trang
     mã hoá tương quan, nên nó phải có chú giải và cổng đòi **không được mọi dây bằng nhau**. Chú
     giải sống ở **tab Appendix** (`KEY_FULL`), không nổi trên sân: bản ngắn nổi ở đáy sân chiếm một
     dải ngang suốt thời gian đọc để giải thích ba thứ mà xem một lần là nhớ (bỏ 25/08/2026). Dây **không** mã hoá hướng tăng/giảm: với chi tiêu thì giảm là tốt, một bảng màu
     xanh-lên-đỏ-xuống sẽ nói ngược ở đúng nhánh Spend.
   - **Một lớp thế giới, một phép biến đổi.** SVG dây và node HTML nằm chung `#uax-world` và chịu
     chung `translate+scale`; trộn hai hệ toạ độ là cách chắc chắn nhất để dây trỏ vào chỗ trống ở
     một mức phóng nào đó không ai thử tới.
   - **Đổi bề ngang là XẾP LẠI**, không phải chỉ kẹp khung nhìn: node hẹp lại ở 390px (224 → 152px)
     nên mọi toạ độ cũ sai bề rộng — bản đầu tiên bị **sân trống trơn** sau khi resize. `render`
     chạy lại sau một nhịp chống dội, và cổng đo *"có node nào nằm trong khung không"* ở cả 1440px
     lẫn 390px.
   Thêm một bậc thì **canh lại cả cây**; cùng một bậc thì chỉ nhích tối thiểu — và không canh lại
   khi phép canh đòi thu nhỏ dưới **0,62** (chữ trong node hết đọc được), lúc đó đưa node cha về
   ~22% bề ngang rồi canh giữa theo chính node cha. Phép xếp lớp đặt node cha vào giữa **phần dải
   con lọt khung** chứ không phải giữa cả dải: lớp Country có 13 ô, dải con cao gấp đôi khung, canh
   giữa cả dải là đẩy node cha xuống tận đáy — người đọc thấy các ô con mà không thấy mình đang
   đứng ở đâu.

21. **HAI TAB, và sân node chiếm TRỌN màn hình** (Leader MKT chốt 25/08/2026, vòng hai).
   Tab *Sân node* chỉ có: thanh kỳ đối chiếu + đường đang đứng + nút phóng, rồi tới sân. Tab *Số
   liệu & cách đọc* giữ toàn bộ khối chữ: câu nhận định của kỳ, đoạn dẫn, khối 5 trường, dòng
   ô-đang-đứng, câu của cả lớp, chú giải bản đầy đủ, *Cách đọc*, *Giới hạn*, chân trang.
   Ba hệ quả bắt buộc:
   - **`h1` co lại còn một dòng** (`clamp(19px,2vw,27px)`) và câu nhận định xuống tab hai. Bản
     trước đó có `h1` cỡ báo in xuống hai dòng + nhận định + đoạn dẫn = 440px, sân chỉ còn 350px.
   - **Chiều cao sân đặt bằng JS** theo chỗ trống thật của khung nhìn, không dùng `vh` cứng: đầu
     trang cao thấp khác nhau tuỳ độ dài câu nhận định của kỳ. `check_canvas_x` đòi sân ≥ **55%**
     khung nhìn.
   - **Control của phép bổ ở lại trên sân** vì chúng là CONTROL, không phải chữ — bỏ sang tab kia
     thì không còn cách nào đổi chiều bổ. (Vị trí cuối cùng của từng control xem mục 22.)
   Cổng: `check_shell_x` đòi đúng hai `data-tab` (`node`/`info`), đòi sân **không** nằm trong
   `#pane-info`, và đòi `#uax-cur` **phải** nằm trong đó.

22. **MỌI CONTROL CỦA PHÉP BỔ NẰM TRÊN SÂN, header còn đúng MỘT hàng** (chốt vòng bốn).
   - **Đường đang đứng = dải DỌC neo góc trên-trái sân** (`.nvrail`). Cây đọc từ trên xuống thì
     đường đi cũng phải đọc từ trên xuống; bản nằm ngang trên thanh công cụ bắt mắt đọc trái→phải
     trong khi cây đọc trên→dưới. Dấu nối là `↓`, không phải `→`.
   - **Tầng trên cùng của dải là ĐIỂM ĐẦU của đường bổ** (`#uax-metric`) — không có nó thì dải đọc
     là "Cả danh mục → Tiếng Nhật → Mazii" mà không nói đang đọc con số nào, trong khi Total User và
     Spend là hai câu chuyện khác hẳn. Nó **không phải nút** (bấm vào không có chỗ nào để đi; đổi
     chỉ số là bấm node ở hàng gốc) và **không mang class `crumb`** — cổng đếm bậc bổ theo `.crumb`,
     thêm nó vào là lệch phép đếm. Nền nhạt hơn ô đang-đứng: trong một dải dọc chỉ được có MỘT thứ
     nổi nhất, và thứ đó là chỗ mình đang đứng. `check_canvas_x` đổi điểm đầu rồi đòi nhãn này
     **đổi theo** — một nhãn đứng yên còn tệ hơn không có nhãn.
     **NÓ IN ĐIỂM ĐẦU, KHÔNG IN CHỈ SỐ ĐANG XEM** (Leader MKT chốt 05/09/2026: *"khi bấm transfer
     thì điểm khởi đầu cũng bị đổi thành transfer luôn, đáng lẽ vẫn phải là Revenue"*). Đây là dải
     **ĐƯỜNG ĐI**: đọc từ trên xuống nó trả lời *xuất phát từ đâu → qua những bậc nào*, mà một dải
     có `Transfer` ở đỉnh RỒI `Revenue mix: Transfer` ở bậc ngay dưới thì nói cùng một thứ hai lần
     và **mất hẳn tên của chỗ xuất phát**. Cài bằng `L[rootOf(st)]` chứ KHÔNG bằng một chuỗi đóng
     băng (`L[ROOTS[0][0]]`): đường bổ bắt đầu từ `Orders` hay `ME tổng` thì đỉnh phải in đúng hai
     chỉ số ấy — đóng băng là làm phép (10) đỏ, và đó cũng đúng là đòn E41 của bộ đục lỗ.
     Chỉ số ĐANG XEM không mất khỏi trang: bậc cuối của chính dải này nói ra nó, khối đọc ở tab
     Appendix in `{chỉ số} · ô đang đứng`, và mặt node mang nhãn của nó.
     **Bản tĩnh `_stage()` in `ML.en(roots[0])` ở đúng ô này, và phép (29) KHÔNG soi dải này** — hai
     bộ dựng lệch nhau ở đây thì không cổng nào bắt hộ, nên sửa một bên là phải sửa bên kia.
   - **Ô chọn chiều bổ = `<select>` đặt GIỮA HAI BẬC**, một ô mỗi khe, **nằm trong lớp thế giới**
     nên phóng to thu nhỏ cùng cây. Ô ở khe thứ *g* quyết định phép bổ từ bậc *g* xuống *g+1*, nên
     đổi nó là **CẮT cây từ khe đó xuống** (`path.slice(0, g)` + `pend` mới). Dùng `<select>` gốc:
     điện thoại bung bộ chọn của hệ điều hành, bàn phím có sẵn mũi tên, trình đọc màn hình biết đây
     là chọn-một-trong-nhiều — ba thứ một danh sách `div` phải dựng lại và luôn dựng thiếu.
     Lựa chọn không hợp lệ `disabled` **kèm lý do ngay trong nhãn** (`Category — đã bổ ở bậc trên`),
     không chỉ trong `data-why`. `check_drill_dom` đọc **cả hai dạng** (`select option` hoặc
     `button[data-d]`) và so lý do bằng phép CHỨA, không phải phép BẰNG.
   - **Khe dọc giữa hai bậc phải chừa chỗ cho ô chọn** (`gapV` 76px, mobile 54px) — ô không tham
     gia phép xếp cây vì nó không phải node.
   - **Header một hàng**: tên báo cáo + khoảng ngày · PoP/YoY · ba nút phóng · hai tab. Sân đo được
     **91%** khung nhìn ở 1440×900 và **84%** ở 390×800.

23. **TỪ VỰNG: `CPI Ads` / `CPI Tổng` / `PoP` / `YoY`** (Leader MKT chốt 25/08/2026).
   - `CPI` → **`CPI Ads`** đổi trong `config/portfolio_metrics.json` (`derived.CPI.label_en`), và
     `Cost per User` → **`CPI Tổng`** đổi trong `scripts/metric_labels.UA_ONLY`. **KHOÁ không đổi**
     — khoá là tên cột Business Metrics và 6 script khác tra theo nó; chỉ nhãn hiển thị đổi. Vì cả
     họ báo cáo UA đọc chung sổ khai này nên **báo cáo tuần cũng đổi theo** — đó là chủ ý: một chỉ
     số không được có hai tên ở hai trang.
   - `so liền kỳ` / `so cùng kỳ năm trước` → **`PoP`** / **`YoY`**. Khoảng ngày cụ thể KHÔNG mất:
     nó ở khối 5 trường, chân trang, thuộc tính `title` của hai nút, và câu dẫn từng bảng của file
     bảng lớp 1.
   - **Tên trang bỏ chữ mô tả cách trang chạy**: `UA Portfolio Report · 01/07/2026–31/07/2026`.
     "bản bổ tương tác" là chữ nói về cơ chế, không phải thông tin phân tích.

24. **CHIỀU THỨ SÁU: TEAM** — `config/keyword_taxonomy.json` → `portfolio_categories.team_groups`,
   **cùng khuôn với `language_groups`** (`{mã: {label, apps}}`), đọc qua `common.team_groups()` /
   `team_of_product()`. Năm nhóm: Mazii (MA·MK·PA) · Hanzii (HA) · Hey (HJ·HKR·HC) · Todaii
   (TJ·TG·TS) · khác (MJ·MH·MTK·EZ).
   - Nhóm TEAM trả lời *"ai chịu trách nhiệm"*, nhóm NGÔN NGỮ trả lời *"thị trường tiếng nào"* —
     hai câu hỏi khác nhau trên cùng tập sản phẩm, nên hai bảng khai khác nhau. Đứng cạnh nhau
     trong `DIMS` để người đọc thấy ngay là có hai đường, chọn một.
   - **Sản phẩm chưa khai team thì bị BỎ khỏi phép gộp theo team, KHÔNG dồn vào "khác"** — cùng
     luật với nhóm ngôn ngữ. Dồn vào là gán số của người này cho người kia ngay ở tầng gộp.
   - Thêm chiều phải sửa **năm chỗ và chỉ năm chỗ**: sổ khai · `common` (đọc nhóm) · `data.rollups`
     (bảng gộp, để bảng lớp 1 có sẵn) · `explore.CUT_DIMS` + `META_KEY` + gói lá · bảng khai giao
     diện (`explore_blocks.DIMS`/`ROLL_OF`/`META_OF`) và bản sao của nó ở cổng
     (`explore_gate.DIMS`/`CUT_DIMS`/`DIM_LEVEL`). `combos()` đọc `META_KEY` nên **không** phải sửa
     danh sách gõ cứng lần nữa — bản cũ gõ cứng bốn chiều và ném `KeyError` ngay khi thêm chiều thứ
     năm, đó là lý do nó được viết lại.

25. **THANH LỌC cho MỌI chiều, gom về MỘT SIDEBAR** ở cột trái sân, ngay dưới đường-đang-đứng.
   Bậc Country 13 ô và Project 12 ô: một hàng dài hơn ba màn hình thì *xem được* nhưng không
   *đọc được*. Bản đầu rải mỗi khe một ô lọc — mỗi lần đổi bộ lọc phải đi tìm đúng cái khe, mà khe
   thì trôi theo cây; sidebar đứng yên và liệt kê **mọi chiều đang có** (`check_canvas_x` đối chiếu
   danh sách `data-find` với `CUT_DIMS`, thiếu một chiều là đỏ). Ở ≤760px sidebar **gấp lại** bằng
   `details` gốc — năm ô lọc cộng đường đi cao gần 380px thì che mất nửa sân, đúng thứ nó sinh ra
   để tránh; JS chỉ đặt trạng thái BAN ĐẦU theo bề ngang rồi thôi.
   - Lọc **chỉ đổi thứ HIỆN RA**, không đổi phép gộp: tỉ trọng và mức đóng góp vẫn tính trên toàn
     bộ ô của bậc. Vì vậy khi đang lọc, trang **phải nói ra** — chip `{k}/{n} ô` là chỗ nói, và
     `check_canvas_x` đỏ nếu lọc mà không có chip, hoặc lọc mà số node không đổi, hoặc xoá bộ lọc
     mà không trả lại đủ node.
   - **Ô đang đứng luôn hiện** dù không khớp bộ lọc — lọc mất chính chỗ mình đang đứng thì cây đứt
     làm hai và đường bổ trỏ vào chỗ trống.
   - Bộ lọc khai theo **CHIỀU** và **KHÔNG nằm trong địa chỉ trang**: nó là kính lúp để nhìn,
     không phải chỗ đang đứng. Gửi link là gửi đường bổ, không gửi kính lúp.
   - Đếm theo **bậc đang hiện** của chiều đó nếu có (số ô thật đang bị giấu), không có bậc nào
     thì đếm trên toàn bộ danh sách giá trị của gói lá.
   - Mỗi lần tick là cả sân vẽ lại, nên phải **trả con trỏ về đúng ô vừa chạm** (`REFOCUS`) và
     **trả chỗ cuộn** của sidebar lẫn từng danh sách — không thì tick ô thứ 11 xong bị ném về ô thứ
     nhất rồi phải cuộn lại. Mọi ô nhập trong sidebar phải `stopPropagation` phím, không thì gõ "0"
     là cây nhảy về vừa-khung giữa chừng.

26. **MẶT NODE: HÀNG SỐ CHÍNH + N DÒNG TỈ SỐ IN ĐỦ BA CON SỐ, và chỉ còn cảnh báo NẶNG**
   (Leader MKT chốt 25/08/2026 · cấu trúc dòng tỉ số đổi 01–02/09/2026).
   Node in: **tên** · **số chính KÈM mức đổi trên CÙNG MỘT HÀNG** · rồi **các dòng tỉ số khai ở
   `node_lines` của sân** · rồi **dải chip**. Số dòng tỉ số là **THEO SÂN, đọc từ bảng khai** —
   đừng gõ một con số vào code, vào cổng hay vào luật:

   | Sân | `node_lines` | Mặt node in |
   |---|---|---|
   | `uax` (UA) | `cpi` · `cpu` | `CPI Ads 3.588 = 784,7 tr / 218.694 · −5,0%`<br>`CPI Tổng 1.252 = 784,7 tr / 626.934 · +1,2%` |
   | `uab` (Business) | `mere` | `Me/Re 28,9% = 1.925,6 / 6.661,1 tr · +4,0 điểm` |

   - **MỖI DÒNG TỈ SỐ IN CẢ TỬ LẪN MẪU MÀ PHÉP CHIA THẬT SỰ ĐÃ DÙNG** (01/09/2026). Không phải mức
     gộp in trên chính node đó — xem §40 để biết hai con số ấy khác nhau tới mức nào. Hai vế cùng
     đơn vị thì đơn vị in một lần ở cuối; khác đơn vị thì mỗi vế mang đơn vị của nó.
   - **SÂN BUSINESS CÒN MỘT DÒNG.** Mỗi dòng nay là bốn con số, nên hai dòng trên một mặt node là
     tám con số chồng nhau — vừa cao gấp đôi vừa mời người đọc trừ chúng cho nhau. `Me/Re đủ`
     (cộng thô cả node) **rời mặt node sang KHỐI ĐỌC** `#<ns>-cur`; nó không biến mất khỏi trang,
     nó đổi nhà. Danh sách dòng của khối đọc = `node_lines` **rồi tới** `read_lines`, nối ở đúng
     một chỗ (`_read_names` bên Python · `readNames()` bên JS).
   - **`mere` PHẢI Ở VỊ TRÍ 0** của `node_lines`: `ratioChips()` chỉ đọc `LINES[0]` để chọn chip
     `nocost`/`norev`/`cover`. Đảo thứ tự là tắt cả ba chip mà không một con số nào đổi.
   - **BẬC CẤM ÁP CHO CẢ HAI CHỖ IN.** Dòng bị `BLOCK_FULL` chặn phải in `— (không quy được)` ở
     **mặt node lẫn khối đọc** — cái chắn nằm ở chỗ TRA (`blockedAt` bên JS · `_blocked_at` bên
     Python), không ở chỗ GỌI. Xem §40.
   - **Bỏ tiền tố `PoP`/`YoY` trên node**: kỳ đối chiếu đã là hai nút trên header, in lại ở từng
     node là lặp một thứ KHÔNG ĐỔI giữa các node — mà mặt node chỉ có vài dòng.
   - **Phần trăm NGANG CẤP THẬT với số chính**: cùng cỡ, cùng độ đậm, cùng khoảng chữ. Để nó nhỏ
     hơn là xếp nó xuống hàng hai bằng thị giác trong khi nội dung thì không — mức đổi mới là thứ
     người đọc báo cáo so-kỳ tìm trước tiên. Chỗ hẹp thì **số chính co lại**, phần trăm không co;
     ở 390px hạ cỡ CẢ HAI một nhịp (16px) chứ không hạ riêng cái nào, không thì lại hết ngang cấp.
   - Dòng tỉ số mang luôn phép so kỳ, vì một con số đứng một mình thì không nói được gì; và
     **VỚI GIÁ, RẺ HƠN LÀ TỐT** — giảm tô xanh, tăng tô đỏ, ngược với mọi dòng khác của trang. Đó
     là chỗ dễ sai nhất. **Đơn vị của chênh lệch đọc từ `kind`**: chênh của một MỨC GIÁ là phần
     trăm tương đối (`CPI Ads −5,0%`); chênh của một TỈ TRỌNG đọc theo **lời khai của sân**
     (`cfg.pct_delta`, **mặc định `rel`** từ 06/09/2026) — xem §58.
   Hai chỉ số giá trước đó nằm trong khối chữ chỉ hiện khi trỏ chuột: điện thoại
   không có chuột, bản in thì mất hẳn. Khối chữ bung ra **bỏ hoàn toàn** khỏi node.
   - **Bỏ chip "đóng góp x%"**: phần đóng góp đã được mã hoá bằng sắc độ node và màu dây, in thêm
     một con số là nói hai lần cùng một chuyện.
   - **Bỏ chip "mẫu mỏng"** theo yêu cầu — nó vẫn còn ở dòng ô-đang-đứng của tab hai, tức vẫn có
     đúng một chỗ khai chính thức.
   - **DẢI CHIP MẶT NODE LÀ MỘT LỜI KHAI THEO SÂN** (`cfg.face_chips`) — điều khoản cũ *"KHÔNG bỏ
     ba cảnh báo còn lại (`nền quá nhỏ` · `phủ x%` · `không so được`) và `kênh tự báo > cửa hàng`"*
     **ĐÃ BỊ ĐẢO CHO SÂN BUSINESS** ngày 05/09/2026 — xem §58. Lý do của điều khoản cũ (*chúng nói
     con số trên node có đáng tin không, mà thứ đó không có chỗ nào khác nói hộ*) **vẫn đúng**, và
     nay thứ nói hộ là **khối đọc ở tab Appendix** — nó GIỮ NGUYÊN dải chip đầy đủ. Sân UA và sân
     GIÁ không đổi một chip nào.
     Chip mang **nhãn loại** (phần tử thứ ba của `chips`) để nơi hiển thị lọc theo loại, không phải
     đoán theo chuỗi chữ — và từ 05/09/2026 nhãn loại ấy là **hợp đồng**, không còn là tiện ích:
     `face_chips` lọc theo nó, `_checked_cfg` dừng sạch khi lời khai có mã lạ.

27. **SÂN KHÔNG ĐƯỢC CƯỚP `pointerdown` CỦA CONTROL** — lỗi "không click được filter" (25/08/2026).
   Sân bắt `pointerdown` để kéo nền, và bản đầu chỉ chừa `button`. Bấm vào ô lọc hay ô chọn chiều
   là sân gọi `setPointerCapture`, nhích tay 3px là cả cây bị kéo đi, ô không nhận tiêu điểm.
   Luật: bỏ qua `pointerdown` đặt trên `button, select, input, textarea, label, summary, a, option`
   và mọi thứ trong `.nvrail` / `.nvpick`; con lăn trên sidebar là để CUỘN SIDEBAR; phím của sân
   (mũi tên · +/− · 0) chỉ ăn khi tiêu điểm ở CHÍNH sân; Escape trong một control là của control.
   **VÌ SAO CỔNG KHÔNG THẤY:** mọi phép kiểm trước đó điều khiển ô lọc và ô chọn bằng JS
   (`i.value=…; dispatchEvent`, `sel.value=…`) — đúng chỗ mà `pointerdown` không bao giờ chạy.
   Nay `check_canvas_x` **bấm chuột thật rồi nhích 4px** vào cả hai control, đòi tiêu điểm rơi vào
   `INPUT`/`SELECT` và `transform` của lớp thế giới KHÔNG đổi. Bài học chung: control nào cổng chỉ
   chạm bằng JS thì control đó chưa được kiểm.
   Sidebar lọc gấp sẵn ở **<520px** (không phải <760): khung nhúng artifact thường rộng 700–1100 và
   ở đó vẫn thừa chỗ — gấp sẵn khiến người xem tưởng trang không có bộ lọc.

28. **NÚT ĐỔI NỀN ĐI CÙNG BẢN PHÁT HÀNH** (đổi luật 25/08/2026). Trước đó `to_artifact` **cắt** nút
   đổi nền với lý do "bản phát hành theo nền của nơi nhúng" — đúng kỹ thuật, sai nhu cầu: người xem
   muốn đổi nền ngay trên trang chứ không đi đổi cài đặt cả tài khoản. Nay `to_artifact` **không
   cắt gì**, nhưng **vẫn đòi mốc `@themebtn` và markup nút còn nguyên** — mất mốc nghĩa là ai đó
   vừa tháo nút, dừng còn hơn phát hành một nút không chạy. `check_artifact_x` đổi chiều theo: đòi
   `#tt` CÓ MẶT và **bấm thật** rồi đo `data-theme` có đổi không. `check_canvas_x` đòi sân ≥ **75%** khung
   nhìn và đòi số HÀNG toạ độ bằng số bậc (cây đổ xuống nên phép "các bậc có chồng nhau không" đo
   theo trục Y — giữ phép đo theo trục X của bản đổ ngang thì nó luôn xanh).
   **Đầu trang gộp thành MỘT thanh**: tên báo cáo và hai tab cùng một hàng (~46px). Ba vòng trước
   đầu trang lần lượt 440px → 234px → 161px; mỗi vòng đều bị trả lại vì sân "vẫn chưa full màn
   hình". Thanh *Bổ tiếp* cũng ra khỏi sân thành một hàng riêng: cây đổ xuống nên ĐÁY sân là chỗ
   hàng con mới hiện ra — mọi lớp phủ ở đó đều che đúng thứ người đọc đang nhìn.

29. **MẶT NODE KHÔNG CÒN MẪU SỐ, và câu trên node rút còn hai chỉ số.** Node in: tên · số · mức đổi
   · chip đóng góp · (khi trỏ vào) `CPI … · Cost per User …`. Bỏ `(n=… lát ghép)`, bỏ chip đếm lát,
   bỏ câu tỉ trọng dài.
   **Mẫu số KHÔNG bị xoá khỏi báo cáo** — nó ở lại nguyên vẹn trong dòng ô-đang-đứng của tab hai và
   trong file bảng lớp 1, tức vẫn có đúng một chỗ chính thức để đối chiếu. Luật §8 cấm *phần trăm
   không có mẫu số ở đâu cả*, không cấm *thôi lặp lại mẫu số trên từng ô của cây*. `check_shell_x`
   canh chỗ ở đó: mất `#uax-cur` khỏi tab hai là đỏ.
   `check_notes_x` theo đó đổi: `{n}` bắt buộc với **mẫu có tỉ lệ** (`%`, `{d}`, `{share}`,
   `{cover}`, `{abs}`), không bắt buộc với mẫu chỉ in số tuyệt đối như `extra`.

30. **SẮC ĐỘ = MỨC ĐỘ VẤN ĐỀ, và hướng "xấu" đọc theo NGHĨA.** Node và dây nối tô đậm dần theo
   **phần đóng góp vào mức thay đổi của lớp** — ≥40% đỏ đậm, ≥15% đỏ vừa, còn lại đỏ nhạt; đi ngược
   chiều xấu thì xanh; đứng yên hoặc chưa ghép được kỳ thì xám. Ô gốc không có phần đóng góp thì
   xếp bậc theo chính mức đổi (≥15% / ≥5%).
   **Với Spend thì chi TĂNG mới là đỏ.** Một thang "âm là đỏ" sẽ tô đỏ đúng cái nhánh đang tiết
   kiệm được tiền — cùng loại lỗi với ô màu chú giải của trang tĩnh.
   Mọi sắc độ pha bằng `color-mix` từ `--neg`/`--pos`: trần **18 mã màu / 3 hue** của `visual_lint`
   đã kín, thêm một mã mới là phải bỏ một mã đang dùng. `check_canvas_x` đỏ khi **mọi node cùng một
   mức độ** — lúc đó phép mã hoá đã chết mà trang vẫn trông bình thường.

31. **BẢNG LỚP 1 SỐNG Ở FILE RIÊNG** `all_visual_ua_<YYYYMM>_portfolio-explore-tables_<kỳ>.html`.
   Chúng **không bị bỏ** — bản đọc-không-cần-JS là bắt buộc, và cổng (4) `check_nojs_x` cùng cổng
   (5) `check_static_vs_js` soi **chính file đó**. Nhưng bày chúng trên sân node là quay về đúng bản
   đã bị trả lại, nên `check_shell_x` đỏ khi trang bổ còn `data-dim=`, và cũng đỏ khi trang bổ
   **không trỏ tới** file bảng. File bảng **không có `<script>`**; `visual_lint` có ngoại lệ hẹp cho
   đúng loại trang đó (phép G8 không áp khi trang trống sạch `<script`).


32. **BỘ LỌC LÀ DANH SÁCH TICK, và ô bỏ tick được GỘP chứ không GIẤU** (Leader MKT chốt 25/08/2026).
   Checkbox chứ không phải ô gõ chữ: 13 nước mà phải gõ tay thì lọc đến bao giờ. Ô không được tick
   **không biến mất** — chúng cộng lại thành một node `Others` (viền đứt) đứng cuối bậc.
   - **Điều khoản gốc: TỔNG CÁC NODE CON VẪN BẰNG Ô CHA.** Giấu hẳn thì tổng hụt mà người đọc vẫn
     tin bậc đó là toàn bộ — đúng loại sai lệch không ai thấy bằng mắt. `check_canvas_x` bỏ tick vài
     ô rồi **cộng số in trên các node con** và so với ô cha (lệch >1,5 là đỏ); `explore_selftest` có
     phép đục lỗ dựng lại đúng bản "giấu thay vì gộp".
   - **Cộng hàng gộp là hợp lệ**: mọi khoá trong hàng của `agg` đều là TỔNG hoặc ĐẾM, nên cộng hàng
     của n ô cho ra ĐÚNG hàng mà `agg` trả về nếu gộp thẳng n ô đó. Nhờ vậy `Others` không cần một
     đường số thứ hai — nếu không cộng được thì phải thêm nhánh "lọc theo TẬP" vào `agg`, tức thêm
     một đường mã mà cổng chưa soi.
   - **Ô đang nằm trên đường bổ bị KHOÁ tick**; **bấm node `Others` = tick lại cả rổ** (nó không
     phải một giá trị của chiều nên không có bậc nào để bổ).
   - Mỗi chiều một khối **gấp được** kèm **ô search riêng** (search lọc DANH SÁCH TICK, không lọc
     canvas) và mỗi hàng tick có nút **`only`** — một cú bấm giữ đúng ô đó, bỏ tick mọi ô còn lại.
     Không có nó thì muốn xem một sản phẩm phải bỏ tick 11 ô kia, đúng thứ bộ lọc sinh ra để tránh.
     Hàng tick là `div` CHỨA một `label` (không phải chính `label`): nút nằm trong `label` thì bấm
     nó cũng lật luôn ô tick. Ghi trạng thái gấp/mở CHỈ khi người đọc tự bấm — bắt sự kiện `toggle` thì lần mở tự
     động cũng bị ghi như lựa chọn của họ.

33. **TƯƠNG PHẢN MÀU PHẢI ĐO, KHÔNG ĐƯỢC ĐỌC BẢNG TOKEN** — cổng (11) `check_contrast_x`.
   Trang pha màu bằng `color-mix` (sắc độ mức độ vấn đề), chồng lớp trong suốt (sidebar, chú giải),
   và đổi `stroke-opacity` theo tỉ trọng — ba thứ làm màu THẬT khác hẳn màu khai. Cổng mở trình
   duyệt, **đóng dấu cả hai nền**, đo màu đã tính trên ~20 chỗ người đọc nhìn, tự dò **nền hiệu
   dụng** bằng cách chồng ngược lên cây, rồi áp ngưỡng WCAG AA (chữ nhỏ 4,5:1 · chữ to và **nét vẽ**
   3:1).
   Lượt đo đầu (25/08/2026) bắt được đúng hai lỗi mà mắt và `visual_lint` đều bỏ qua:
   - **dây nối mảnh 1,12:1** ở CẢ hai nền — nó lấy `--hair-2` (màu đường kẻ) làm gốc. Đường kẻ cố
     tình mờ để không tranh chỗ, còn dây nối **là nội dung**: đổi sang `--ink-3` và **giải ra** đáy
     độ mờ 0,74 (cần ≥0,65 ở nền tối, ≥0,72 ở nền sáng để chạm 3:1). Tỉ trọng vẫn đọc được vì nó mã
     hoá bằng ĐỘ DÀY (1,2 → 6,6px);
   - **delta giá 3,99:1 (tối) / 4,04:1 (sáng)** vì nó nằm trên nền ĐÃ PHA của node. Sửa bằng
     `color-mix(--pos|--neg 74%, var(--ink))`: nền tối thì `--ink` sáng nên màu sáng lên, nền sáng
     thì ngược lại — một công thức đúng cho cả hai nền.
   **BẪY CỦA CHÍNH PHÉP ĐO:** Chrome trả `color-mix()` dưới dạng `color(srgb 0.98 0.97 0.95 / .88)`
   — ba số **0–1**, không phải 0–255. Bản đo đầu tiên đọc nhầm thang và báo 14 lỗi giả ở nền sáng.
   Bản đo SAI còn tệ hơn không đo: nó bảo người sửa đi vá những chỗ vốn đang đúng.
   `visual_lint` có phép tương phản riêng nhưng soi CSS **tĩnh** — không chạy được `color-mix`,
   không biết nền cha trong suốt, không thấy `stroke-opacity`. Hai phép bổ nhau, không thay thế.

34. **NHÃN CHROME TIẾNG ANH, NHÃN NỘI DUNG TIẾNG VIỆT** (Leader MKT chốt 25/08/2026).
   `Decompo` · `Appendix` · `Fit` · `Filter` · `All` / `None` · `Dark Mode` / `Light Mode` · `search…`
   — chữ nào gọi tên một NÚT BẤM thì tiếng Anh. Tên chỉ số, câu nhận định, chú giải và mọi chữ mô tả
   CON SỐ vẫn tiếng Việt (luật §Audience của `CLAUDE.md` chỉ cho giữ nguyên văn **thuật ngữ**, không
   cho dịch nội dung). Nhãn nút đổi nền nói **chế độ SẮP SANG**, không phải chế độ đang ở.
   **MỘT NGOẠI LỆ ĐÃ CHỐT, và nó là ngoại lệ chứ không phải cửa mở**: nhãn node chưa-quy-được của
   chiều `cat` là **`no Cate`** (Leader MKT chốt 05/09/2026) — xem §58. Bốn chiều còn lại giữ
   nguyên câu tiếng Việt đầy đủ vì chúng nói ra một LÝ DO mà cái tên ngắn không nói được. Không
   cổng máy nào canh điều khoản này (phép (13) đọc oracle từ chính `UNATTR_LABEL` nên nó xanh với
   bất kỳ chuỗi nào) — nó chỉ sống bằng lời chốt, nên đừng suy rộng ra các nhãn khác.

35. **`Paid–Organic` CHỈ TÁCH ĐƯỢC KHI ĐANG XEM `Total User`** (Leader MKT phát hiện 25/08/2026).
   Paid + Organic = Total, nên đứng trên `Paid User` mà vẫn tách ra Paid/Organic thì **hai node con
   cộng lại LỚN HƠN node cha** — cây nói một điều số học sai, mà cả hai con số đều có thật nên mắt
   không bắt được. Cùng lỗi với `Spend` (mọi đồng chi đều là paid, không có nửa organic nào).
   Nay `dimState` khoá chiều này khi `st.i !== 'total'`, **kèm lý do ngay trong nhãn**; và nếu chiều
   đang chờ hết hợp lệ vì người đọc vừa đổi chỉ số điểm đầu thì `render` **rơi về chiều hợp lệ đầu
   tiên** thay vì vẽ một bậc sai. Muốn xem nửa kia thì bấm node chỉ số ở hàng gốc — đó mới là chỗ
   đổi chỉ số.
   **VÀ KHI TÁCH HỢP LỆ THÌ VẪN PHẢI NÓI PHẦN LỆCH.** Đo kỳ 7/2026: Paid + Organic = 627.338, hơn
   Total User **+404 user** — lượt cài kênh tự báo và lượt cài cửa hàng là HAI phép đo khác nhau.
   Câu dưới sân nói thẳng con số lệch; làm tròn cho khớp là bịa, im lặng thì người đọc tự cộng hai
   node con rồi thấy vênh và mất tin cả trang.
   `check_canvas_x` đổi chỉ số sang Paid rồi đòi lựa chọn `Paid–Organic` phải `disabled` kèm lý do
   đọc được; `explore_selftest` có phép đục lỗ bỏ đúng câu chặn đó.

36. **RỔ GỘP CỦA BỘ LỌC ≠ Ô "OTHER" CỦA NGUỒN — mã dành riêng, nhãn đọc khác nhau**
   (26/08/2026). Chiều Country có một giá trị **THẬT** mang mã `Other`, nhãn *"Thị trường khác"*
   (kỳ 2026-07: **12 lát**, gộp **201 nước = 19,7% lượt cài**) — đó là rổ gom của chính nguồn dữ
   liệu. Chiều Team cũng có một giá trị thật mang mã `OTHER`, nhãn *"Team khác"* (**53 lát**). Node
   mà **bộ lọc** sinh ra từ các ô bỏ tick (§32) là một khái niệm khác hẳn, và nó phải:
   - **mang mã DÀNH RIÊNG** `explore.OTHER_CODE = "__others__"`, khai **một chỗ ở tầng số** rồi gửi
     kèm gói nhúng (`meta.other_code`). JS đọc `DATA.meta.other_code`, **cổng đọc `X.OTHER_CODE`** —
     không tầng nào được gõ lại chuỗi đó. Gõ lại là mở đường cho hôm nào Python phải đổi mã (vì một
     giá trị thật mới trùng) mà JS hoặc cổng vẫn giữ mã cũ, rồi đụng lại đúng chỗ vừa tránh; cổng
     gõ mã riêng của nó thì đếm ra 0 node gộp và **báo xanh vì không thấy gì**;
   - **mang nhãn ĐỌC RA KHÁC** mọi nhãn thật của mọi chiều. Hai ô cùng tên đứng cùng một bậc thì
     người đọc không có cách nào biết ô nào là rổ nào — cả hai con số đều đúng nên không phép cộng
     nào bắt được.
   Ba cổng: `explore.assert_other_code_free` (dừng lúc dựng gói khi một giá trị thật mang mã dành
   riêng — quét **MỌI chiều**, không riêng Country: ngày mai một sản phẩm cũng có thể tên "Other")
   · `explore_blocks._assert_other_label` (dừng khi nhãn đụng nhau) · `explore_gate._check_other_code`
   (gói phải khai mã, và **trang không được gõ cứng mã đó ngoài gói**). Khối *Giới hạn* gọi thẳng ô
   của nguồn bằng nhãn của nó và nói rõ *"không phải node `Others` mà bộ lọc sinh ra"*.

37. **CỔNG ĐỎ THÌ HỎI "TRANG CÓ CÙNG BẢN VỚI DỮ LIỆU KHÔNG" TRƯỚC KHI HỎI "PHÉP GỘP SAI Ở ĐÂU"**
   (26/08/2026 — mất trọn một lượt điều tra ở đúng chỗ này). `config/markets.json` nở thêm ba thị
   trường lõi (**CN · FR · HK**) nên bộ lát kỳ 2026-07 đi từ **180 → 216 lát**: ba nước đó tách
   khỏi ô `Other` của nguồn thành ô riêng. HTML trên đĩa vẫn là bản dựng trước đó, nên cổng đem
   **hàm gộp của trang cũ** so với **`paired_sum` của dữ liệu mới** và ra **123 lỗi trên 11/11
   phép**. Đo lại từng con số của lượt đó:

   | Chỗ lệch | Trang cũ (180 lát) | Dữ liệu mới (216 lát) | Lệch |
   |---|---|---|---|
   | `ads_n` / `ads_pair_yoy` | 180 | 216 | 36 = 3 nước × 12 lát |
   | `ads_cur` | 218.664 | 218.694 | 30 |
   | `ads_yoy` | 196.196 | 206.270 | 10.074 |
   | thẻ con `Other`, đường `mkt:JP` | 110.745 | 102.929 | **7.816** |
   | thẻ con `Other`, đường `cat:JA→mkt:JP` | 59.282 | 53.966 | **5.316** |

   **7.816 và 5.316 đúng bằng tổng Total User của CN+FR+HK** (toàn danh mục / trong nhóm tiếng
   Nhật) — tức toàn bộ phần lệch là *ba nước rời khỏi rổ*, không một đồng nào là lỗi phép gộp.
   Dựng lại trang rồi chạy lại: **11/11 xanh, 0 lỗi**, không sửa một dòng phép gộp nào.
   Hai kết luận đóng lại:
   - **Bất biến "tổng lát ghép = tổng gộp" KHÔNG lỗi thời.** Độ phủ thị trường hai kỳ vẫn **đối
     xứng**: đo trên 216 lát, `ads` có `pair_pop = pair_yoy = 216/216` ở **cả 16 thị trường**. Phần
     `total` chỉ ghép **165/216** ở YoY (độ phủ 87,5%) là chuyện của tầng iOS đã có §8/§17 canh —
     **không có phần dư nào phải khai thêm**, và **không được nới ngưỡng cổng**.
   - **Cổng phải tự gọi tên tình trạng này.** `explore_gate.stale_note` so gói nhúng của trang với
     `explore.leaf_payload` hôm nay rồi in **trước mọi phép khác**: *"TRANG TRÊN ĐĨA LÀ BẢN CŨ —
     180 lát so với 216 lát; chiều mkt: thiếu CN, FR, HK"* kèm lệnh dựng lại, và dòng tổng kết ghi
     *"TẤT CẢ phần còn lại đo trên BẢN CŨ"*. Bản cũ chỉ nói điều đó ở **một dòng trong 123** — dòng
     đó chìm nghỉm, và 122 dòng còn lại đọc lên y hệt lỗi phép gộp. **Một cổng chỉ đúng chưa đủ; nó
     phải dẫn người sửa tới đúng việc.**

38. **BA TAB: `UA` · `Business` · `Appendix`** (Leader MKT chốt 26/08/2026). Tab `Decompo` đổi nhãn
   thành **`UA`** và mã pane `node` → `ua`; thêm sân node thứ hai cho số kinh doanh. Ba nhãn khai ở
   **một chỗ** (`explore_blocks.TABS` + `DEFAULT_TAB`) rồi sinh ra cả nút lẫn pane — trước đó hai
   nhãn viết THẲNG trong markup, khác mọi nhãn chrome còn lại vốn đều là hằng.
   - **Hai sân riêng, hai bộ id (`#uax-*` / `#uab-*`), MỘT hàm gộp.** `mountStage(ns)` bọc nguyên
     khối cũ nên mọi biến cấp module tự thành biến của từng sân. Giữ `window.__UAX` cho sân UA để
     cổng không phải đổi đường vào; thêm `window.__UAB`.
     **Không dùng chung một sân đổi bộ chỉ số**: cổng (2) lấy `aggAll` làm oracle, mà một sân dùng
     chung nghĩa là kết quả `aggAll` phụ thuộc tab nào đang mở — oracle không được phụ thuộc việc
     ai vừa bấm gì.
   - **Sân Business khởi sinh trong pane `hidden`**: gắn DOM và mở cửa `aggAll` NGAY, nhưng **hoãn
     `render()` đầu tiên tới `onShow()`**. Render lúc pane ẩn thì `layout()` đo `offsetHeight = 0`
     và sân ra **trống trơn**.
   - **Tab vào hash** (`#t=biz&i=re&…`): chỉ sân đang hiện mang trạng thái; thiếu `t` thì về `ua`
     nên mọi link đã phát hành mở ra đúng thứ hôm qua nó mở; `i` không thuộc bộ điểm đầu của tab đó
     thì rơi về điểm đầu đầu tiên, không nổ.

39. **TAB BUSINESS: ba điểm đầu, hai chiều cơ cấu, và node CHƯA QUY ĐƯỢC.**
   Điểm đầu `Revenue` · `ME tổng` · `Số đơn` — đều **cộng được**. **`Me/Re` KHÔNG làm điểm đầu**:
   bổ một tỉ số theo tổng thì các phần không cộng lại thành cái tổng (cùng lý do đã loại `CPI`).
   *(Câu này là một ĐIỀU KIỆN, không phải một danh sách cấm — bản đầy đủ ở cuối mục, viết lại
   05/09/2026 sau khi sân `ARPPU` đưa một tỉ số lên hàng điểm đầu một cách hợp lệ.)*
   ~~**Cố tình KHÔNG có chỉ số user nào** ở tab này~~ — **ĐIỀU KHOẢN NÀY ĐÃ BỊ ĐẢO 27/08/2026**,
   xem §42. `User Tổng` của Business Metrics nay LÀ một trong ba nhân tử của `Re`, nên nó có mặt
   trên trang; cách chặn đổi từ *bỏ hẳn chỉ số* sang *mang nó vào rồi dựng cổng canh cái tên*
   (nhãn `User Tổng (sổ nội bộ)`, phép (21) đỏ khi nhãn đọc trùng chỉ số của sân UA). Ba dòng đối
   chiếu vẫn phải in trong khối *Giới hạn* kèm câu *"hai phép đo khác nhau, không trừ nhau"*, và
   nay có **ba** dòng chứ không hai: `User Tổng` **1.065.181** so với `Total User` **626.934** =
   **1,70 lần** · `Spend` **784.738.053** so với `ME` **1.930.596.603** = **2,46 lần**.
   `Me/Re` vẫn **KHÔNG làm điểm đầu**: bổ một tỉ số theo tổng thì các phần không cộng lại thành cái
   tổng — luật đó không đổi. Nhân tử tỉ số bổ được là nhờ phép Mix-vs-Rate, một phép cộng KHÁC
   (xem §42), không phải nhờ nới luật này.

   **LUẬT ẤY LÀ MỘT ĐIỀU KIỆN, KHÔNG PHẢI MỘT DANH SÁCH CẤM** (viết lại 05/09/2026, sau khi sân
   `ARPPU` lên trang với một tỉ số ở hàng điểm đầu). Câu cũ đọc như *"tỉ số thì không được làm điểm
   đầu"*, và đọc thế là cấm nhầm lý do: thứ bị cấm chưa bao giờ là **loại của con số**, mà là
   **phép bổ không khép**. Điều khoản đúng, đọc được cả hai chiều:

   > Một **tỉ số** được làm điểm đầu **khi và chỉ khi** node con của nó là **đóng góp vào Δ** của
   > chính tỉ số ấy (Mix-vs-Rate / LMDI, §42), và **Σ đóng góp khép tuyệt đối** vào Δ của node cha.
   > Node con là **mức** của tỉ số ở từng ô thì **KHÔNG** — bốn mức không cộng lại thành mức thứ năm.

   Đo trên sân `ARPPU` kỳ 2026-07, cả năm chiều cắt lát: `ΔARPPU 33.759,7482 = mix + rate`, **phần
   dư 0,000000** ở mọi chiều (đo lại độc lập, không qua `explore`: `prod` cho `rate 30.090,0404 +
   mix 3.669,7078`; `mkt` cho `30.476,2779 + 3.283,4703`). Điều kiện thoả ⇒ `ARPPU` làm điểm đầu
   được, và `kidsOf` tự rẽ sang `mrOne` vì loại chiều đọc từ `meta.derived` chứ không so tên chỉ số
   — **không một nhánh mã nào phải thêm**.

   **`Me/Re` và `CPI` VẪN KHÔNG được làm điểm đầu ở hai sân cũ** — và điều đó KHÔNG đổi vì hai lý
   do tách bạch, đừng gộp chúng:
   - **Phạm vi sân là quyết định của Leader, không phải hệ quả của điều kiện trên.** Sân Business
     có **ba** điểm đầu (`Revenue` · `ME tổng` · `Số đơn`, chốt 26/08/2026), sân UA có **bốn**. Ai
     muốn thêm một điểm đầu vào hai sân ấy thì đó là một lượt chốt phạm vi mới, không phải một dòng
     bảng khai.
   - **Và điều kiện phải được ĐO trước, không được suy ra.** Sân `ARPPU` đủ điều kiện vì đã đo:
     phần dư 0,000000 ở cả năm chiều. Một tỉ số khác muốn lên hàng điểm đầu thì phải đưa ra CON SỐ
     ấy của chính nó trước; chưa đo mà đã đưa lên là dựng lại đúng cái bẫy §39 sinh ra để chặn.

   Sân `ARPPU` là ca đã đi trọn hai bước ấy: Leader chốt hai điểm đầu, số đo cho phần dư 0, và điểm
   đầu tỉ số có **oracle riêng theo loại** (§55) cùng **đơn vị riêng** (38f).
   - **Hai chiều `metric` mới**: `Revenue mix` (`IAP · Admob · Mobile · Web`, đẳng thức khớp
     **22.991/22.991 dòng**) và `Cost mix` (7 khoản chi, khít ở **mọi** tầng nhờ `me` của mỗi khối
     lát bằng tổng cấu phần trong chính khối đó). Cả hai **không thêm bậc breadcrumb** và cổng đòi
     lệch **bằng 0 tuyệt đối** — khác `Paid–Organic` (lệch `+404 user` phải nói ra) vì đây là **một
     phép đo được tách cột**, không phải hai phép đo.
   - **Node `__unattr__` "Chưa quy được"** — chi phí chung sống ở ba tầng hạt khác nhau, nên lát nào
     không có giá trị của một chiều thì **mang đúng mã dành riêng** ở chiều đó thay vì rỗng. Nhờ vậy
     phép lọc **không đổi một ký tự**, node tự hiện ra có số có dây, và **tổng node con bằng node
     cha chính xác ở mọi bậc** (đo cả 5 chiều, lệch lớn nhất **0,00**). Ba chỗ nó xuất hiện, đều là
     tiền thật của kỳ 2026-07: bổ theo Platform **727.916.299 đ = 27,4% chi phí** · theo Country
     **538.932.954 đ** · theo Category **19.831.830 đ** (Ezami chưa khai nhóm ngôn ngữ).
     Viền **chấm**, khác viền **đứt** của rổ `Others`; **0 mã màu mới**.
   - **Tab Business ĐỔI LUẬT §24 của tab UA**: sản phẩm chưa khai nhóm thì **GỘP vào `__unattr__`,
     KHÔNG BỎ**. Với lượt cài thì bỏ được vì tra lại được ở chiều khác; với **TIỀN** thì bỏ là tiền
     biến mất khỏi một chiều trong khi tổng ở chiều khác vẫn đủ — đúng lớp lỗi mà lượt tách file chi
     phí chung vừa gỡ.
   - **Ô tick `Transfer` ở sidebar** (khối `Merge`, tách hẳn khỏi các khối lọc). Nó **không phải bộ
     lọc** nên **không vào chip đếm `{k}/{n} ô`** nhưng **CÓ vào hash** (`g=`) — bộ lọc là *kính
     lúp*, cái này là *chỗ đang đứng*.
     **VAI CỦA NÓ ĐỔI TỪ 28/08/2026, và phải nói ra chứ đừng để nó thành một nút không làm gì.**
     Trước đó nó gộp hai node `IAP` và `Mobile` thành một; nay `transfer` cũng là một **TRƯỜNG lưu
     sẵn** và là node cha của đồng nhất thức, nên bậc `Revenue mix` đã in ra node `Transfer` sẵn.
     Cái ô tick còn lại làm **đúng một việc, và nó đáng giá**: bật lên thì `agg` **dựng lại**
     `transfer` từ `IAP + Mobile` **ở tầng lá** thay vì đọc trường đã lưu — hai đường đọc độc lập
     tới cùng một con số, bấm một cái là so được. Phép (24) buộc hai đường đó bằng nhau.
     **BẪY ĐÃ TRẢ GIÁ:** `transfer` nay vừa là TRƯỜNG vừa là mã nhóm, nên phép cộng ở `agg` phải
     **THAY** chứ không được **CỘNG THÊM** (`GSKIP`) — thiếu nó thì bật ô tích lên là
     `7.047.499.204` đọc ra `14.094.998.408`, **1,73 lần cả `Re`**, và nó nhân đôi im lặng vì cả
     hai đường đều có thật.
     **Chữ `Transfer` trên trang KHÁC cột `Transfer` trên đĩa** (trang: `IAP + Purchase Mobile` theo
     định nghĩa nghiệp vụ; cột: `Mobile + Web`, khớp 2.559/2.559 dòng). Bộ dựng **không bao giờ đọc
     cột đó**; khối *Giới hạn* in cả hai định nghĩa kèm số của kỳ.

40. **`Me/Re` và `Me/Re đủ` là HAI PHÉP CHIA KHÁC NHAU — và từ 01/09/2026 mặt node NÓI RA CẢ HAI VẾ
   của phép chia nó vừa làm.**

   **BÀI HỌC, viết thành một câu để lượt sau không phải học lại: một tỉ số in trần là một lời
   khẳng định người đọc không kiểm được; in kèm hai vế thì họ bấm máy tính là ra.** Trang này đã
   in `Me/Re 28,9%` cạnh `Revenue 8.130,1 tr` suốt nhiều lượt — hai con số cùng có thật, đứng cạnh
   nhau, và **không chia được cho nhau**. Không ai bắt được bằng mắt vì chẳng có gì trông sai cả.

   Chi phí chung sống trên những lát **KHÔNG CÓ DOANH THU** (Booking/Branding ở hạt sản phẩm × thị
   trường, Tool/Lương NS ở hạt sản phẩm, `re` chỉ có ở khối `cells`). Nên **mọi tỉ số ghép theo lát
   đều không bao giờ chạm tới chi phí chung** — ghép kiểu gì thì `Me/Re đủ` cũng thu về đúng `Me/Re`,
   và đó là chuyện đã xảy ra ở lượt vá đầu: hai dòng in y hệt nhau kể cả mức đổi.
   - **`Me/Re`** = tỉ số **GHÉP THEO LÁT**, tử số chỉ gồm chi quảng cáo. Kỳ 2026-07: **28,91%**
     = **1.925,6 / 6.661,1 tr**, độ phủ mẫu số **81,93%**.
   - **`Me/Re đủ`** = tỉ số **CỘNG THÔ CẤP NODE**, tử số gồm cả chi phí chung. Kỳ 2026-07:
     **32,70%** = **2.658,5 / 8.130,1 tr**. Nhãn phải mang chữ **(cộng thô)**; nó ở **KHỐI ĐỌC**
     `#<ns>-cur` từ 28/08/2026, và khối đọc có một câu **nói thẳng rằng hai dòng khác mẫu số**.
   - **HAI MẪU SỐ CÁCH NHAU 1.469,0 tr = 18,07% DOANH THU.** `232/400` lát có `Re` mà không có một
     dòng chi phí nào, nên phần đó rơi khỏi mẫu số của dòng ghép. Chia thô ra 23,75%, chia trên tập
     ghép ra 28,91% — cả hai đều có thật, và chúng trả lời hai câu hỏi khác nhau.

   **BẰNG CHỨNG 1 — MẪU SỐ THẬT KHÁC MỨC GỘP IN TRÊN CHÍNH NODE, ở mọi bậc Country:**

   | Country | Mẫu số THẬT của phép chia | Mức gộp `Re` in trên node | Độ phủ |
   |---|---|---|---|
   | **Other** | **275,2 tr** | **803,1 tr** | **34,27%** (lệch gần **3 lần**) |
   | DE | 113,5 tr | 195,4 tr | 58,09% |
   | ID | 262,3 tr | 374,4 tr | 70,07% |
   | HK | 158,8 tr | 201,5 tr | 78,79% |
   | US | 341,0 tr | 418,7 tr | 81,45% |
   | VN | 2.679,1 tr | 2.984,6 tr | 89,76% |
   | KR · TH · JP · TW | — | — | 91,17% · 92,19% · 94,28% · 95,94% |
   | CN · FR | không ghép được lát nào | 50,6 tr · 90,3 tr | in `—`, **không in 0** |

   **BẰNG CHỨNG 2 — ĐỘ PHỦ THEO SẢN PHẨM, bốn mã dưới `cover_min` 60:**

   | Sản phẩm | Mẫu số THẬT | Mức gộp `Re` | Độ phủ |
   |---|---|---|---|
   | **TS** | 0,36 tr | 2,0 tr | **17,81%** |
   | **MK** | 0 | 23,6 tr | **0%** → in `—` kèm chip *chưa đo được chi phí* |
   | **HKR** | 141,1 tr | 245,9 tr | **57,36%** |
   | **HJ** | 455,6 tr | 772,6 tr | **58,96%** |
   | (đối chứng) HA · EZ | 1.819,4 tr · 3,0 tr | 1.973,7 tr · 3,0 tr | 92,18% · 100,00% |

   Vì vậy: `ratio_cover()` cho độ phủ mẫu số với **mọi** cặp tỉ số nhân ba kỳ; độ phủ dưới
   `cover_min` thì **MẶT NODE CHẶN in phần trăm** (in mức tuyệt đối của TỬ SỐ và nói rõ đó là tử
   số), còn **KHỐI ĐỌC in đủ số kèm chip độ phủ** — hai chỗ nói hai điều khác nhau về cùng một con
   số, và đó là CHỦ Ý (§29): khối đọc là nơi cả tử lẫn mẫu đều có mặt nên con số tái lập được ngay
   tại chỗ. Phép (30) biến chủ ý ấy thành điều khoản.

   **VÌ SAO ΔME MỘT MÌNH KHÔNG ĐỌC ĐƯỢC — 5/12 sản phẩm cho kết luận NGƯỢC DẤU.** Leader bổ từ
   `ME tổng` xuống rồi không rút ra được gì: *"thấy ME tăng nhưng không thấy tương quan doanh thu"*.
   Đo lại kỳ 2026-07, PoP, trên tập lát ghép (`MK` không có ΔME nên còn 12 sản phẩm đo được):

   | | ΔME tổng | ΔRe | Δ`Me/Re` | Dấu ΔME nói |
   |---|---|---|---|---|
   | **Cả danh mục** | **−9,37%** | −16,90% | **+4,02 điểm (XẤU đi)** | "tốt" — **sai** |
   | **MA** | −12,69% | −21,46% | **+7,36 điểm (XẤU)** | "tốt" — **sai** |
   | **MJ** | −4,80% | −33,93% | **+6,75 điểm (XẤU)** | "tốt" — **sai** |
   | **HA** | −11,52% | −24,48% | **+5,77 điểm (XẤU)** | "tốt" — **sai** |
   | **HC** | +17,56% | +20,31% | **−6,95 điểm (TỐT)** | "xấu" — **sai** |
   | **TS** | +43,96% | −42,81% | −1.340,18 điểm | nền phủ **17,81%** — không đọc được |
   | (đúng dấu) HJ · TJ · TG · MTK · MH · HKR · EZ | — | — | — | — |

   Cùng phép đếm trên dòng cộng thô `Me/Re đủ` cũng ra **5/12** (đổi thành viên: `EZ` vào,
   `TS` ra). **Một mức chi không có mẫu số thì không nói được gì cả** — và `TS` là ca chứng minh
   ngược lại: có mẫu số nhưng mẫu số chỉ ghép được 17,81% thì con số cũng không đọc được, đúng lý
   do `cover_min` tồn tại.

   > **ĐÍNH CHÍNH số của lượt trước** (đo lại 02/09/2026): bản ghi tay lưu hành trong lượt sửa nói
   > *"7/13 sản phẩm"*, *"cả danh mục Me/Re xấu đi 2,64 điểm"*, *"MA chi −11,4%"* và
   > *"HKR chi +10,0% / thu +20,1%"*. **Không con số nào trong bốn con số ấy tái lập được.** Đo
   > lại: **5/12** · **+4,02 điểm** (dòng ghép) hoặc **+2,11 điểm** (dòng cộng thô) · MA
   > **−12,69%** · và `HKR` chi **GIẢM 6,11%** chứ không tăng, doanh thu **+18,52%**, `Me/Re`
   > **TỐT lên 5,13 điểm** — tức `HKR` **KHÔNG** phải ca nói ngược. Kết luận của lượt sửa (dòng tỉ
   > số phải in kèm hai vế) không đổi; chỉ có bằng chứng phải là bằng chứng đo được.

   - **BẬC CẤM ÁP CHO CẢ HAI CHỖ IN, và bảng khai phải ĐO ĐƯỢC.** `Me/Re đủ` chỉ được in ở bậc mà
     TỬ SỐ của nó còn đủ: `Σ tử số trên node con CÓ mẫu số` phải bằng tử số của node cha. Đo kỳ
     2026-07 (tử số cả danh mục 2.658,5 tr): `prod` · `cat` · `team` thiếu **0 đồng** → in bình
     thường; `plat` thiếu **727,9 tr = 27,38%** và `mkt` thiếu **538,9 tr = 20,27%** → **CẤM**, in
     `— (không quy được)`. Phép (31) đo lại ở **cả hai chiều**: bậc khai cấm mà không thiếu gì là
     **cấm oan**, bậc thiếu mà không khai là **để lọt**.
   - **`—` KHÁC `0%`.** `ME` trong nguồn không bao giờ là số 0 đo được. Sản phẩm không có chi phí
     thì `—` kèm chip *chưa đo được chi phí*; node không có doanh thu (`__unattr__`) thì `—` kèm
     chip *chưa đo được doanh thu* — hai nguyên nhân ngược nhau thì hai chip khác chữ.
   - Chỉ số **tăng là xấu** khai ở **một bảng** `BAD_WHEN_UP` rồi gửi sang JS, thay ba chỗ gõ cứng
     `field === 'spend'`. **Thiếu một khoá là `undefined`, và `undefined` rơi vào nhánh `d < 0` tức
     tô ĐỎ đúng cái nhánh đang tiết kiệm được tiền.**

   **BÀI HỌC THỨ HAI, của chính bộ cổng: cổng chỉ so MỘT PHẦN của mặt node thì phần còn lại trôi ra
   ngoài tầm soi.** Phép (29) bản đầu chỉ so các dòng `.xr` của hai bộ dựng. Đo lại khi mở rộng nó
   ra **toàn bộ `textContent` của mặt node**: bản Python in thừa một `<span class="xnote">` mang
   lại y nguyên dòng tỉ số vừa in ngay trên nó (**10 khối `.xnote`** trên trang thay vì 2, chuỗi
   `Me/Re 28,9% = 1.925,6 / 6.661,1 tr` in ra **10 lần** thay vì 6) · bản Python còn tiền tố
   `PoP`/`YoY` mà bản JS đã bỏ từ 25/08/2026 · và `.xchips` của bản Python **RỖNG** trong khi bản
   JS in `Me/Re phủ 82%` — tức **tắt JS là mất trắng** câu nói mẫu số chỉ ghép được 82% doanh thu,
   đúng lúc `Revenue 8.130,1 tr` vẫn đứng đó. Ba lỗi, không lỗi nào làm sai một con số, cả ba đều
   nằm ngay cạnh chỗ cổng đang soi.

   **HAI VIỆC ĐỂ LƯỢT SAU** (khai ra để khỏi phải phát hiện lại):
   1. **Tên khoá `me_ads` đo ra `me` hạt lát, không phải riêng chi quảng cáo.** Ở tầng lá `me_ads`
      được cộng từ `BUS_ADS_PARTS` (ME Ads Install + Non-Install + Thuế), nhưng cái tên gợi ra
      *"chi quảng cáo"* trong khi thứ nó thật sự đo là *"phần `ME` mà lát này có"*. Cùng lớp §36:
      một cái tên hứa nhiều hơn phép đo. Đổi tên là đụng gói nhúng + cổng + hai bộ dựng, nên để
      thành một lượt riêng — đừng đổi lẫn vào một lượt sửa khác.
   2. **MÀU CỦA NODE CHI PHÍ ĐANG NÓI NGƯỢC.** `ME tổng −9,37%` tô **XANH** (chi giảm = tốt, đúng
      `BAD_WHEN_UP`) trong khi `Me/Re` **XẤU đi 4,02 điểm** ở cùng node — và **5/12 sản phẩm đo
      được** có dấu ΔME nói ngược kết luận thật (`MA` xanh mà xấu · `HC` đỏ mà tốt). Màu đang mã
      hoá **mức chi**, còn kết luận nằm ở **tỉ số**. Chưa sửa trong lượt này vì đổi quy tắc màu là đổi cách
      đọc cả trang và phải có Leader chốt; dòng tỉ số in đủ hai vế ngay dưới con số là biện pháp
      tạm — người đọc thấy cả hai và tự đối chiếu được.

41. **BẢNG KHAI GỬI SANG JS PHẢI ĐƯỢC CỔNG SO BYTE — nếu không, nó là TIN SUÔNG** — phép (17)
   `check_decl_x` (27/08/2026). Gói `-data` đã được phép (1) canh từ đầu; năm bảng khai còn lại
   (`bad_up` · `block_full` · `thresh` · `derived_label` · `node_lines`) điều khiển **hành vi** của
   trang mà **không phép nào đọc tới**. Một vòng nghiệm thu bằng cách phá hoại chứng minh bốn đòn đi
   lọt hoàn toàn — cổng in `16/16 sạch` trong khi trang đã cư xử theo một luật KHÔNG có trong mã:
   - bỏ `"me"` khỏi `bad_up` thì **cả trang tô ĐỎ việc tiết kiệm chi phí**;
   - xoá `block_full` thì bậc nền tảng in `Me/Re đủ 24,8%`, **THẤP HƠN** `Me/Re` 27,7% của chính
     node đó — bất khả về định nghĩa, vì tử số thiếu trọn 727,9 triệu chi chung;
   - `cover_min` 60 xuống 0 thì Todaii Super in `Me/Re 1.279,9%` đo trên **17,8%** mẫu số;
   - tráo nhãn `mere` với `mere_full` thì hai con số ĐÚNG đứng dưới hai nhãn NGƯỢC nhau.
   Một phép so byte bịt cả bốn, và bịt luôn mọi bảng khai thêm sau này mà không ai nhớ soi.
   **Cùng họ: bảng khai RỖNG phải là ĐỎ, không phải XANH.** `check_merge_x` từng `return []` khi
   `MERGE_GROUPS` rỗng — xoá bảng khai là **tắt phép kiểm** mà cổng vẫn in dấu tích. Một phép kiểm
   không kiểm gì mà vẫn xanh còn tệ hơn không có phép nào: nó mua lòng tin bằng một dấu tích trống.
   **Và: phép đục lỗ có thể NGHỈ VIỆC TRONG IM LẶNG.** Phép "nút chiều biến mất" gỡ chiều `mkt` rồi
   gọi `max_paths=1`; khi bộ đường bổ đổi cách sinh, đường duy nhất còn lại không đi qua `mkt` nữa —
   phép còn đó, chữ còn đó, chỉ là nó thôi phá cái nó định phá. Nay nó **hỏi chính `drill_paths`**
   xem đường đầu tiên dùng chiều nào rồi mới gỡ chiều đó.

42. **CHIỀU NHÂN TỬ: `Transfer = User Tổng × %CR_Tổng × ARPPU`** — loại chiều THỨ BA, và luật cộng
   của nó khác hẳn hai loại kia (Leader MKT chốt 27/08/2026, **đổi node cha 28/08/2026**). `cut`
   cắt tập lát · `metric` đổi trường trên cùng tập lát · **`factor` bổ MỨC ĐỔI của một chỉ số thành
   các nhân tử NHÂN với nhau**.
   - **Đồng nhất thức khép vào node `Transfer`, KHÔNG vào `Re`** — xem §43 để biết vì sao bản cũ
     (`Re = User Tổng × %CR_Tổng × ARPU`) khép về mặt số học mà ba thừa số **không cùng một phạm
     vi**. Trên sân **không còn một bộ nhân tử nào đặt trên `Re`**: giữ hai bộ ba khép vào hai node
     cha khác nhau đứng cạnh nhau là §36 tái sinh. Kiểm bằng số, cả ba kỳ, ở phép (21c); kiểm
     PHẠM VI ở (21b2).
   - **CẢ BA NHÂN TỬ ĐỀU BỔ TIẾP ĐƯỢC.** `User Tổng` là một TỔNG → bổ như mọi chiều cắt lát, không
     cần cơ chế nào mới. `%CR_Tổng` và `ARPPU` là TỈ SỐ → bổ bằng Mix-vs-Rate. JS nhận loại từ
     **bảng số dẫn xuất** (`meta.derived` có cặp tử/mẫu của nó không), không so tên chỉ số.
   - **`User Tổng` (sổ nội bộ) KHÁC `Total User` (lượt cài cửa hàng)** — kỳ 2026-07: **1.065.181 so
     với 626.934 = 1,70 lần**, và trên trang này chúng cách nhau **đúng một cú bấm tab**. Đây là
     §36 đúng nghĩa, nên nhãn phải mang chữ phân biệt ngay trên nó (`User Tổng (sổ nội bộ)`), khối
     *Giới hạn* có dòng đối chiếu, và phép (21) đỏ khi hai nhãn đọc ra như nhau. **Điều này ĐẢO
     điều khoản "tab Business cố tình KHÔNG có chỉ số user nào" của §39** — luật cũ chọn cách né
     bằng cách bỏ hẳn chỉ số; luật mới chọn cách mang nó vào rồi dựng cổng canh cái tên.

   **VÌ SAO LMDI, KHÔNG PHẢI MỘT PHÉP PHÂN RÃ KHÁC.** Bản kế hoạch trước loại phép phân rã nhân tử
   với lý do *"phép nhân thì node con không cộng lại thành node cha"*. Lý do đó **sai**: node cha ở
   đây là **Δ của node cha**, không phải mức của nó. Với `L(a,b) = (a−b)/ln(a/b)` (trung bình loga)
   thì

   ```
   Σᵢ L(Re₁,Re₀)·ln(fᵢ₁/fᵢ₀) = L(Re₁,Re₀)·ln(Re₁/Re₀) = Re₁ − Re₀
   ```

   vì `Re = Πᵢ fᵢ` nên `ln(Re₁/Re₀) = Σᵢ ln(fᵢ₁/fᵢ₀)`. Đây là phép phân rã **CHÍNH XÁC**, không phần
   dư — nên **luật gốc của sân node (*Σ node con = node cha*) giữ nguyên**, chỉ đổi node cha thành
   mức đổi. Đo kỳ 2026-07 trên `Transfer`: Σ ba đóng góp **−1.335.086.676** khớp ΔTransfer
   **từng đồng** ở PoP; đồng nhất thức của cả danh mục
   `1.065.181 × 1,2389% × 534.063 = 7.047.499.204` = đúng `Transfer`, **không dư một đồng**.

   **CHỨNG MINH TRÊN KHÔNG ĐẾM SỐ NHÂN TỬ** — `Σᵢ ln(fᵢ₁/fᵢ₀) = ln(root₁/root₀)` đúng với **mọi** số
   nhân tử ≥ 1. Nhánh `Web` chỉ có **hai** (`Số đơn Web × ARPPU_Web`) và khép **lệch 0,000000 đồng**
   ở cả PoP (−76.800.647) lẫn YoY (−65.214.053). Vì vậy mọi phép đếm trong cổng phải đọc số nhân tử
   **từ chính nhánh**, không gõ cứng số ba: một phép đếm gõ cứng sẽ đỏ oan ở `Web` rồi bị nới ra, và
   nới xong thì nó không đếm gì nữa.

   **HAI LỐI TẮT BỊ CẤM — cả hai đều cho một tổng VẪN KHÍT mà số thì sai:**
   - **quy nhân tử hụt về `0`** — "đóng góp 0" nghĩa là *nhân tử này không đổi*, một phát biểu khác
     hẳn *không đo được*, và nó là con số đẹp nhất trang;
   - **lặng lẽ bỏ nhân tử khỏi phép nhân** — hai nhân tử còn lại nuốt trọn phần của nó, `Σ` vẫn
     bằng ĐÚNG ΔRe và ba phần trăm vẫn cộng thành 100%. **Không phép cộng nào bắt được**; thứ duy
     nhất bắt được là phép ĐẾM node so với bảng khai, và đó là điều khoản (a) của cổng (18).
   Vì lối tắt thứ hai vô hình với mọi phép cộng, hụt một nhân tử là **hụt CẢ CỤM**: không có bản
   "phân rã một phần", mọi node in `—` **kèm địa chỉ số vắng** (tên TRƯỜNG + tên KỲ, không phải tên
   nhân tử — *"Số đơn kỳ PoP bằng 0"* nói được phải đi tra ở đâu, *"%CR_Tổng chưa đo được"* thì
   không). **Điều kiện dùng:** cả sáu số (`Re` và ba nhân tử ở hai kỳ) phải DƯƠNG.

   **MIX-VS-RATE PHẢI ĐỐI XỨNG.** Bổ một TỈ SỐ theo một chiều cắt lát không phải là hiệu hai tổng:
   với `s` = tỉ trọng MẪU SỐ của ô và `p` = đơn giá `tử/mẫu` của ô,

   ```
   MIXᵢ = (s_i,mới − s_i,cũ)·(p_i,cũ + p_i,mới)/2      RATEᵢ = (s_i,cũ + s_i,mới)/2·(p_i,mới − p_i,cũ)
   ```

   Cộng lại thì mọi số hạng chéo triệt tiêu và còn đúng `s₁p₁ − s₀p₀`, nên `Σ (MIX + RATE) = Δ tỉ
   số` — **kiểm được bằng phép cộng, không phải bằng niềm tin**. Bản BẤT ĐỐI XỨNG (lấy `p_cũ` cho
   mix và `s_mới` cho rate) đẻ ra một phần dư, và khi đó **ai chọn kỳ gốc thì người đó chọn luôn
   kết quả** — đúng lớp lỗi mà một báo cáo so-kỳ không được phép có.

   **BẪY SIMPSON — node phải in CẢ HAI PHẦN, không in mỗi tổng.** Một tỉ số gộp PHẲNG không có
   nghĩa là không có gì đổi: RATE tăng mạnh ở mọi ô vẫn có thể bị MIX âm triệt tiêu hết, và bản chỉ
   in tổng sẽ nói *"không có gì xảy ra"* đúng lúc có hai chuyện lớn ngược chiều nhau. Kỳ 2026-07 có
   **34 ô** mà cơ cấu và đơn giá NGƯỢC DẤU (`%CR_Tổng` × Platform: `iOS` mix **+0,03** điểm còn rate
   **−0,19** điểm) — cổng (19) tìm đúng những ô đó làm **phép DƯƠNG**, và kỳ nào không có ô như vậy
   thì cổng **nói ra là chưa thử được** thay vì im lặng qua cửa.

   **PHẦN DƯ CÓ THẬT THÌ NÓI RA BẰNG MỘT CÂU KHÁC, không nối thêm vế.** Ô có tử số mà mẫu số rỗng
   thì đơn giá của nó không tồn tại và phần của ô rơi khỏi tổng: bản cũ bổ `%CR_Tổng` theo Platform
   hụt **0,0143 điểm** vì `Web` (628 đơn) và `NA` (1 đơn) không có `User Tổng`. Hai ô đó mang **chip
   riêng**, và câu của lớp đổi hẳn sang bản khác — nối thêm một vế vào câu *"cộng lại đúng bằng"*
   thì trang vừa nói khít vừa nói lệch trong cùng một đoạn, và người đọc tin vế nào tiện hơn.

   **TỪ 28/08/2026 PHẦN DƯ ĐÓ KHÔNG CÒN, VÀ ĐÓ LÀ BẰNG CHỨNG PHÉP SỬA §43 ĐÃ CHẠY.** Tử số đổi sang
   `orders_app` nên tử và mẫu về cùng phạm vi app: đo lại **10/10 ô** (`%CR_Tổng` và `ARPPU` × năm
   chiều) lệch lớn nhất **0,000008**, không ô nào có mẫu số rỗng. Đòn đục lỗ F9 (*giấu phần dư*) vì
   vậy **không còn gì để đục** — nó đổi thành **phép DƯƠNG CÓ ĐIỀU KIỆN**: còn phần dư thì vẫn đục
   và vẫn đòi đỏ, hết phần dư thì phải **chứng minh bằng số rằng nó hết**. Đục một trang không có
   phần dư rồi đòi cổng kêu là đòi cổng bịa — nó sẽ đỏ mãi rồi bị tắt đi.

   **MỘT PHÉP SO MƯỢN ĐỘ CHÍNH XÁC CỦA PHÉP IN THÌ CHỈ CHẶT TỚI CHỖ PHÉP IN DỪNG LẠI** — vá
   27/08/2026. Mặt node in tiền theo TRIỆU với một chữ số lẻ nên bước phân biệt nhỏ nhất là
   **0,05 triệu**. Bản đầu của bốn phép mới đọc số TỪ MẶT NODE, nên một sai lệch ĐỀU nhỏ hơn thế
   đi lọt trọn bộ: đòn phá nhân mọi đóng góp với **1,00001** (lệch 8.071 đ ở node lớn nhất, 16.320 đ
   ở tổng) cho ra **21/21 xanh** — DOM khớp, hai vế câu của lớp vẫn in cùng một chuỗi, ba phần trăm
   vẫn cộng 100,0.
   Nay `window.__UAB.lmdi(filters, kỳ)` phơi **con số THÔ** (chưa làm tròn, chưa đổi đơn vị) cạnh
   `aggAll`, và điều khoản **(18g)** so nó ở dung sai **1 đồng tuyệt đối** — chặt hơn bước làm tròn
   của trang bốn bậc độ lớn. Nó dựng lại trung bình loga TỪ CHÍNH `d` và tổng log-tỉ-số mà trang
   trả về, nên nó kiểm cả **phép chia phần giữa các nhân tử**, không chỉ kiểm tổng: lỗi nguy hiểm
   nhất của phép phân rã này là *chia sai phần mà tổng vẫn khít*. Đòn 1,00001 nay ra **6 lỗi**.
   Bài học chung, áp cho mọi phép kiểm sau này: **cổng đọc số từ chỗ người đọc nhìn thì chỉ chặt
   bằng chỗ đó**; muốn chặt hơn thì phải có một cửa trả số thô, đừng nới cách đọc.

   **CỔNG CỦA CHIỀU NÀY ĐỨNG RIÊNG, VÀ ĐÓ LÀ CHỦ Ý.** Oracle của phép (5) chỉ hiểu hai loại chiều —
   cắt lát (tra `META_KEY`) và đổi trường (`Σ trường`). Cột số của bảng nhân tử là **đóng góp vào
   một mức đổi**, không có đường nào đi qua oracle đó; khai một `parts` giả để nó xanh là **bảng
   khai nói dối để mua một dấu tích**. Nên `BIZ_FACTOR_DIMS` đứng ngoài `BIZ_DIMS`,
   `BIZ_DIMS_ALL = BIZ_DIMS + BIZ_FACTOR_DIMS` là thứ giao diện đọc, bảng lớp 1 của chiều nhân tử
   **vẫn được dựng** (2 bảng, PoP + YoY, đọc được khi tắt JS, hai dòng cuối là hai vế của phép
   kiểm) và mang móc riêng `data-factor`. Bốn phép mới canh đúng chỗ đó:

   | Phép | Canh gì | Phép DƯƠNG kèm theo |
   |---|---|---|
   | **(18)** `check_driver_x` | đủ ba node đúng thứ tự bảng khai · `Σ đóng góp = ΔTransfer` **lệch < 1 đồng** (đo bằng `explore.lmdi` trên **hàng gộp của chính trang**, `window.__UAB.agg`) · ba phần trăm cộng **100,0%** · câu của lớp in **hai vế ra cùng một chuỗi** · chiều bị khoá **kèm lý do thành chữ** khi đang xem chỉ số khác | ô thiếu điều kiện loga (kỳ 2026-07 có **1**: `plat=NA`) phải in `—` **kèm lý do** ở CẢ BA node, không node nào in `0` |
   | **(19)** `check_mixrate_x` | mỗi ô in **hai phần** · hai phần khớp `explore.mix_rate` · `Σ(mix+rate) = Δ tỉ số` · có phần dư thì **ô sinh ra nó phải mang chip** | tìm ô có mix và rate **ngược dấu** (34 ô ở kỳ này) rồi đòi trang in cả hai; không có ô nào thì **nói ra là chưa thử được** |
   | **(20)** `check_factor_sum_x` | bổ `User Tổng` theo **cả năm** chiều cắt lát, `Σ ô con = ô cha` **khít tuyệt đối** (1.065.181 — đây là phép ĐẾM, không phải tổng tiền đã làm tròn) · bấm node nhân tử **không thêm bậc breadcrumb** | ba ô có đơn hàng mà không có `User Tổng` (`plat=Web`, `plat=NA`, `mkt=__unattr__`) phải in `—`, không phải `0` |
   | **(21)** `check_factor_decl_x` | **bảng khai không rỗng** · `parts`/`root` khớp `explore.BUS_FACTORS`/`BUS_FACTOR_ROOT` · **(b2) node cha không mang khoản không sinh đơn** · **đồng nhất thức khép bằng số** cả ba kỳ **cho TỪNG NHÁNH** · nhãn không đọc trùng chỉ số sân kia · **bảng lớp 1 có mặt cho mỗi nhánh × mỗi kỳ**, hai dòng kiểm bằng nhau, và **nhánh khoá có LỜI KHAI** | — |
   | **(22)** `check_scope_x` | không lát Web nào mang `User Tổng` · `orders_app` vắng ở lát Web và bằng `Số đơn` ở lát app · `orders_app + đơn Web = Số đơn` **lệch 0 tuyệt đối** cả ba kỳ · in ra **cả hai** số `%CR_Tổng` | **`orders_app` PHẢI KHÁC `Số đơn`** khi kỳ có đơn Web (13.196 ≠ 13.824) — bằng nhau nghĩa là phép trừ CHƯA CHẠY; và **4/13 sản phẩm không có đơn Web thì hai trường PHẢI TRÙNG**, cổng khẳng định đúng điều đó |
   | **(23)** `check_branches_x` | `Revenue mix` bổ ra **đúng ba node** của bảng khai · mỗi nhánh có nhân tử bổ ra **đúng bộ của CHÍNH nó** (3 / 2) · `Σ đóng góp = Δ node cha của nhánh` lệch < 1 đồng · nhánh khoá `disabled` **kèm đúng câu đã khai** và node mang **chip nói cơ chế** | **`Web` không được có node `%CR_Tổng`** — và điều khoản này không tin vào tên: nó đếm lát vừa mang `web` vừa mang `User Tổng` (kỳ 2026-07: **0/48**) rồi CẤM mọi nhân tử chia cho `User Tổng` ở nhánh đó |
   | **(24)** `check_transfer_two_ways_x` | trường `transfer` (lưu sẵn) và ô tích gộp (`IAP + Mobile` cộng ở tầng lá) **đọc ra CÙNG MỘT SỐ**: 99 ô × kỳ, lệch **0 tuyệt đối**, và mặt node in **cùng một chuỗi** ở ba đường (điểm đầu · ô tích tắt · ô tích bật) | — |
   | **(25)** `check_deadend_x` | xem **§44** | ba lỗi giao diện, mỗi lỗi một điều khoản, đo ở **hai khổ máy** |

   **VÌ SAO (21) KHÔNG GỘP VÀO (17).** Phép so byte của (17) có đúng một điểm mù và nó chí mạng:
   **hai bảng khai RỖNG cũng bằng nhau từng byte**. Gỡ `BIZ_FACTOR_DIMS` đi thì `uab-cfg` mất khoá
   `factor_dims`, bản Python cũng mất, hai chuỗi vẫn khớp, (17) vẫn in dấu tích — trong khi chiều
   Nhân tử đã biến mất khỏi trang. Cùng họ với `check_merge_x` từng `return []` lúc `MERGE_GROUPS`
   rỗng (§41). Và gộp hai điều khoản vào một dòng tổng kết thì cổng in `20/21` trong khi đang thi
   hành 21 — **một con số tổng kết đếm thiếu là chỗ điều khoản trôi đi mà không ai thấy**.

   **BỐN CẠM BẪY CỦA CHÍNH BỘ CỔNG NÀY, đã trả giá trong lượt dựng:**
   - **`num_vn` không đọc được dấu trừ của trang.** `common.signed` in dấu trừ KIỂU CHỮ (U+2212),
     `num_vn` chỉ biết dấu ASCII — đọc `−807,1` ra **+807,1**, một phép so lệch dấu mà vẫn ra số
     đẹp. Vì vậy có `explore_gate.num_sign`; đừng dùng `num_vn` cho số có dấu.
   - **Về gốc sạch phải đi qua hash, và hash phải có `o=1`.** Bấm nút điểm đầu **KHÔNG xoá đường
     bổ** (cố ý — đổi chỉ số mà vẫn đứng nguyên chỗ), nên kịch bản sau thừa hưởng nhánh của kịch
     bản trước. Đi qua `window.__UAB.goto` thì phải kèm `o=1`: thiếu nó là về màn hình đầu (luật
     §20 — chỉ hàng node chỉ số, **không có ô chọn chiều**) và cổng báo "không có ô chọn chiều" ở
     mọi phép thay vì đo được điều nó định đo.
   - **Lý do trên node có NGOẶC LỒNG NHAU.** Lý do thật của kỳ là *"(User Tổng (sổ nội bộ) kỳ này
     chưa đo được)"* — chữ phân biệt của nhãn nằm trong một cặp ngoặc bên trong cặp ngoặc lý do.
     Biểu thức `\(([^)]*)\)$` **trượt ở đúng những dòng đang làm đúng**, rồi phép kiểm bị tắt đi vì
     "nó đỏ suốt".
   - **Dòng đóng góp có HAI con số.** `Đóng góp −807,1 tr 49,5%`: số đầu là tiền, số cuối là phần
     đóng góp. Lấy nhầm số đầu là đem một khoản tiền đi so với một phần trăm — và nó sẽ **luôn**
     lệch, tức phép kiểm đỏ mãi rồi bị tắt.

43. **BA LỖI PHẠM VI CỦA CÔNG THỨC CŨ, VÀ CÂY DOANH THU BA NHÁNH** (Leader MKT chốt 28/08/2026).
   `Re = User Tổng × %CR_Tổng × ARPU` **khép về mặt số học** — và đó chính là chỗ nguy hiểm: một
   đồng nhất thức khép không nói gì về việc ba thừa số có đo trên cùng một tập người hay không. Cả
   ba lỗi dưới đây đều **đo được trên đĩa**, không phải suy luận:

   | # | Lỗi | Số đo |
   |---|---|---|
   | 1 | **`Re` gồm `Admob`, mà `Admob` không sinh một đơn nào** | MA kỳ 2026-07: **333.718.312 đ = 27,5%** doanh thu, **0 đơn**. Cả danh mục: 698.441.291 đ = 8,6% của `Re`. Tử số mang một khoản mà mẫu số `Số đơn` **không hề đo** |
   | 2 | **`Số đơn` gồm đơn Web, `User Tổng` KHÔNG có user Web** | đã kiểm **4.426/4.426 dòng** Web của 9 sản phẩm: `User tổng` · `New User` · `Returning` · `User Ads` · `User Organic` · `%CR_Tổng` **rỗng tuyệt đối**. Hệ quả: CR danh mục **1,2978% → 1,2389%** (phồng **4,8%** tương đối); riêng MA **1,6636% → 1,5717%** (phồng **5,8%**) |
   | 3 | **`ARPU` của nguồn thực ra là ARPPU-CÓ-ADMOB** | `ARPU = Re / Số đơn`, không phải doanh thu trên mỗi user. Cái tên nói một chuyện, phép chia làm chuyện khác |

   `Transfer = IAP + Mobile` sửa **cả ba cùng lúc**, và đó đúng là đồng nhất thức mà skill
   `leader-mkt` quy định (`business-metrics-analytic-v2.md:165` · `revenue-scope.md:12`).

   **CÂY DOANH THU BA NHÁNH — mỗi nhánh MỘT CÁCH ĐỌC, và đó mới là thứ người đọc cần:**

   ```
   Re  (8.130,1 tr)
   ├─ Transfer = IAP + Mobile  (7.047,5 tr) → Nhân tử: User Tổng × %CR_Tổng × ARPPU   ← ĐỦ BA
   ├─ Web                        (384,2 tr) → Số đơn Web × ARPPU_Web   ← HAI, KHÔNG có %CR
   └─ Admob                      (698,4 tr) → KHÔNG phân rã được, mang chip *không sinh đơn*
   ```

   - **`Web` chỉ hai nhân tử, và con số thứ ba CỐ Ý KHÔNG TỒN TẠI.** Nguồn không đo user Web nên
     `Web` không có mẫu số để dựng `%CR_Tổng`. **Bịa một mẫu số cho đủ ba là dựng lại đúng lỗi số 2
     vừa sửa** — nên phép (23) không tin vào tên nhân tử mà **đếm lát**: nhánh nào không có lấy một
     lát vừa mang trường của nó vừa mang `User Tổng` thì mọi nhân tử chia cho `User Tổng` ở đó bị
     **cấm**. Đo kỳ 2026-07: `transfer` 268 lát có cả hai, `web` **0/48**.
     `ARPPU_Web` **507.926 đ/đơn** so với `ARPPU_Transfer` **418.373 đ/đơn** — Web **đắt hơn 21,4%**.
     **HAI CON SỐ ẤY LÀ CỦA `prod:MA`, KHÔNG PHẢI CỦA CẢ DANH MỤC** — chữ khai phạm vi bị rơi mất
     lúc viết dòng này (28/08/2026), và nó nằm trong một đoạn đang nói về cây doanh thu **cả danh
     mục** (`Re 8.130,1 tr`), nên người đọc lấy chúng làm số danh mục là chuyện đương nhiên. Đây là
     lỗi **phạm vi**, không phải lỗi số: đo lại 05/09/2026 trên đúng `bus_slices.json` của kỳ,
     `prod:MA` cho **đúng** `418.373,24` và `507.926,28` (2.083 đơn, 1.968 đơn app, 115 đơn Web),
     còn **cả danh mục** cho `ARPPU` **534.063,29** và `ARPPU_Web` **611.715,26** — Web đắt hơn
     **14,5%**, không phải 21,4%.
     **KHÔNG phải bản lát bị dựng lại làm số trôi**: file lát của kỳ không đổi một byte kể từ
     `ff6a8492` (kiểm bằng cách bổ lại từng commit — `aa39c0c8` và `21dbf4a1` chưa có trường
     `transfer`/`orders_app`; từ `ff6a8492` tới HEAD cả bốn con số đứng yên). Chữa bằng cách **thêm
     phạm vi**, không sửa số — sửa lặng lẽ một con số đúng thành một con số khác cũng đúng là xoá
     mất bằng chứng của chính cái bẫy này.
     Cùng cặp số ấy ở `scripts/metric_labels.py` có ghi *"Kỳ 2026-07 của MA"* — chỗ đó đúng từ đầu,
     và nó là bản đối chứng cho thấy chữ khai phạm vi rơi ở ĐÂY chứ không ở phép đo.
   - **`Admob` là ngõ cụt, và trang phải NÓI RA.** Node mang chip *không sinh đơn*, chiều `Nhân tử`
     ở đó khoá kèm câu **riêng** (`WHY["factor_noorders"]`), khác hẳn câu *"đứng sai chỗ"*
     (`factor_metric`) — câu kia **hứa** rằng đi tới đúng node là mở được. Không có chip thì `Admob`
     đứng cạnh hai nhánh kia trông y hệt chúng, người đọc bấm vào rồi tưởng trang hỏng: **đúng câu
     Leader hỏi ngày 28/08/2026**.

   **KHÔNG TÁCH `IAP` VỚI `Mobile`, VÀ ĐÂY LÀ HAI LÝ DO ĐỘC LẬP.**
   - **Luật của chính Leader đặt 18/04/2026** (`metric-definitions.md` §5, tiêu đề nguyên văn
     *"Transfer = IAP + Mobile gộp 1 nguồn (KHÔNG tách)"*): hai cái đó là **phương thức thanh
     toán**, không phải tín hiệu hành vi; drill-down theo payment method là việc của Product.
   - **Không nguồn nào trên đĩa có.** Power BI cắt theo `dim_platform` (iOS / Android / **Web**),
     **không có `dim_payment_method`**; menu đầy đủ 27 chỉ số có **đúng một** chỉ số đơn hàng, không
     biến thể theo kênh. `ARPPU` riêng cho IAP vì vậy **không tính được**, và một con số tính được
     bằng cách chia bừa là con số tệ nhất trang. (Hệ thống nội bộ có bộ lọc theo phương thức thanh
     toán nhưng đang chặn quyền — Leader chốt **không đi đường đó** trong lượt này.)

   **`transfer` LÀ MỘT TRƯỜNG Ở TẦNG LÁ, KHÔNG PHẢI PHÉP GỘP LÚC CHẠY** — và cùng lúc **vẫn còn ô
   tích gộp cùng tên**. Hai đường số cùng một chữ `Transfer` là đúng lớp lỗi §36, nên phép (24)
   buộc chúng đọc ra **cùng một con số**: 99 ô × kỳ, lệch **0 tuyệt đối**, và mặt node in cùng một
   chuỗi ở ba đường. Bẫy đã trả giá ngay trong lượt dựng: vòng `FIELDS` cộng trường `transfer` rồi
   vòng `extra` cộng lần nữa lên **cùng một khoá** — bật ô tích lên là `7.047.499.204` đọc ra
   `14.094.998.408`, tức **1,73 lần cả `Re`**, và nó nhân đôi im lặng vì cả hai đường đều có thật.
   Chỗ vá là `GSKIP` trong `agg`: ô tích thành đúng cái nó nên là — **một công tắc đổi đường đọc**,
   không phải một phép cộng thêm.

   **`orders_app` LÀ MỘT PHÉP TRỪ CÓ THẬT, và cổng phải khẳng định cả hai chiều.** Nó là `Số đơn`
   của lát **không phải Web**; `orders_web` là phần bù, **dựng lúc gói từ KHOÁ LÁT** (không đọc cột
   nào của đĩa, cũng không cộng được từ trường nào). Phép (22) canh cả hai mệnh đề, và mệnh đề thứ
   hai mới là chỗ dễ mất: **kỳ có đơn Web thì `orders_app` PHẢI KHÁC `Số đơn`** — bằng nhau nghĩa
   là phép trừ chưa chạy, và đó là dạng hỏng im lặng nhất của cả lượt sửa (mọi phép cộng vẫn khít,
   mọi bảng vẫn đầy, chỉ có `%CR_Tổng` phồng trở lại). **4/13 sản phẩm** không có đơn Web nào ở kỳ
   này (`EZ`, `HC`, `MK`, `TS`) — với chúng hai trường **phải trùng**, và cổng nói ra điều đó thay
   vì im lặng.

44. **BA LỖI GIAO DIỆN CỦA BẬC SÂU NHẤT — không lỗi nào làm sai một con số, cả ba làm trang NÓI SAI
   về chính nó** (đo 28/08/2026, sau câu Leader hỏi *"chỉ decomposition được 5 bước, có vẻ có lỗi gì
   đó"*). Đây là nhóm lỗi tốn kém nhất của cả bộ: nó không để lại dấu vết trong bất kỳ phép cộng
   nào, và kết quả của nó là **người đọc kết luận sản phẩm hỏng**.

   | # | Lỗi | Đo được | Vá |
   |---|---|---|---|
   | 1 | **NGÕ CỤT CÂM** — lớp chờ rỗng bị bỏ khỏi `levels`, mà số ô chọn chiều buộc chặt vào `levels.length-1` | bấm `Android` xong số ô chọn **vẫn là 4**; ô gần nhất nằm **PHÍA TRÊN** node vừa bấm 52px (1440×900) / 71px (988×596) và vẫn ghi `Platform (4)` — trông y như điều khiển của lớp đã mở. Ô **không bị đẩy khỏi khung: nó KHÔNG TỒN TẠI** | đẩy lớp rỗng vào `levels` và **neo ô chọn NGAY DƯỚI node đang đứng** |
   | 2 | **BA KHỐI CHỮ NÓI SAI** — hết chiều hợp lệ mà `pend` ở lại một chiều KHÔNG hợp lệ | `#uab-hint` in *"0 ô ở bậc Project… **Bấm một ô để bổ tiếp**"* · `#uab-status` in *"bậc tiếp theo Project (0 ô)"* · `#uab-class` in một lý do **SAI HẲN**: *"Kỳ so sánh không ghép được lát nào ở tầng này"* — kỳ so sánh ghép được bình thường, chỉ là hết chiều | `pend = null`, và ba khối đổi sang bản **"hết chiều để bổ"**, kể rõ **còn chiều nào và vì sao khoá** |
   | 3 | **NODE BỊ SIDEBAR CHE** — `.nvrail` (`z-index:8`) phủ lên `#uab-world`, phép xếp không chừa chỗ | node **`Team Hanzii`** nằm dưới thanh, cú bấm chuột thật **HẾT GIỜ 30 giây**, `elementFromPoint` trả `.nvchecks`; chỉ còn dải mép phải 28px (1440) / 103px (988) bấm được | `avoidRail` chừa chỗ **ngay trong phép canh**, đẩy ngang trước rồi mới đẩy dọc |

   **BÀI HỌC, và nó lớn hơn ba lỗi này:** *một ngõ cụt phải NÓI RA là ngõ cụt.* **Trang tự nói còn
   một bậc rồi không đưa ra bậc đó là cách chắc chắn nhất để người đọc kết luận sản phẩm hỏng** —
   chắc chắn hơn cả một con số sai, vì con số sai còn có thể tra lại, còn một điều khiển được hứa mà
   không tồn tại thì người đọc chỉ còn cách mất tin.

   **CỔNG (25) `check_deadend_x` CANH BỐN ĐIỀU KHOẢN, ĐO Ở HAI KHỔ MÁY** (1440×900 và 988×596):
   ô chọn của khe cuối **tồn tại** và số ô chọn **TĂNG** sau cú bấm cuối (đo: 4 → 5) · nó nằm
   **DƯỚI** đáy node đang đứng (`.nvnode.cur`) và dòng đang hiện của nó là *"Hết chiều để bổ"* ·
   ba khối chữ **mang** câu "hết chiều" và **không mang** ba câu sai cũ · `elementFromPoint` tại
   **tâm** mọi node nằm trong khung sân trả về **chính node đó**.

   **GIỚI HẠN KHAI RA, KHÔNG GIẤU:** sân **kéo theo tiêu điểm**, nên ở bậc sâu nhất phần lớn node đã
   trôi khỏi khung và `elementFromPoint` không soi được. Bản chỉ soi bậc cuối đo được **5/34** node
   ở khổ 988×596 — tức bỏ sót đúng những node Leader đã bấm hụt (`Team Hanzii` nằm ở một bậc GIỮA).
   Vì vậy phép soi che **chạy ở MỌI bậc** trên đường đi, ngay lúc mỗi bậc còn là tiêu điểm. Cổng
   **in ra con số đó** — một dấu tích không kèm số lượt đã soi là một dấu tích trống.

   **VÀ NÓ SOI CẢ HAI SÂN, KHÔNG RIÊNG SÂN BUSINESS** (sửa 28/08/2026, sau một vòng đục lỗ độc
   lập). Bản đầu của (25) gõ cứng `stage_of(label, "uab")` và `BIZ_CUT_DIMS` — đúng thứ mà đầu
   `explore_gate.py` cấm (*"không phép nào gõ lại một tiền tố id hay một mã tab"*). Cái giá đo
   được: đục bỏ `avoidRail` thì **sân Business vẫn sạch** (phép chừa chỗ trong `safeBox` một mình
   đã đủ ở sân đó) nên cổng im, trong khi ở **sân UA, khổ 988×596**, node `JP` của bậc `mkt` nằm
   HẲN dưới thanh. Phép đục lỗ G12 vì thế đã **chết lặng lẽ** — có đòn, có chữ, không còn răng.
   Số lượt soi sau khi sửa, bốn tổ hợp: `uax` **136/195** và `uab` **65/195** ở 1440×900 ·
   `uax` **60/195** và `uab` **24/195** ở 988×596, **0 lượt bị che** ở cả bốn.

45. **MÀU CỦA MỘT NODE CHI PHÍ LÀ MỘT KẾT LUẬN, MÀ KẾT LUẬN NẰM Ở TỈ SỐ CHỨ KHÔNG Ở MỨC CHI**
    (Leader MKT chốt 03/09/2026). Cổng **(34)** `check_sev_law_x`.

    **Bệnh.** `BAD_WHEN_UP` trả lời đúng câu hỏi *"trường này tăng lên thì tốt hay xấu"* — với một
    khoản chi thì tăng là xấu. Nhưng đó là câu trả lời về **tiền**, không phải về **hiệu quả**: chi
    ít đi mà thứ nó mua về rơi nhanh hơn thì đó là đang xấu đi, và ngược lại. Đo kỳ 2026-07, node
    `ME tổng` của cả danh mục: **`−9,4%` tô XANH** trong khi `Me/Re` **ở đúng node đó** xấu đi
    **`+4,0 điểm`** (mặt node in cả hai con số ấy, cách nhau một dòng).

    Trên nền so-kỳ-ghép, **5/12 sản phẩm đo được có dấu ΔME nói NGƯỢC dấu Δ`Me/Re`**:

    | sản phẩm | Δ`ME tổng` | Δ`Me/Re` | màu cũ | màu mới |
    |---|---:|---:|---|---|
    | *(ba sản phẩm)* | −4,80% · −12,69% · −11,52% | +6,75 · +7,36 · +5,77 điểm | XANH | ĐỎ |
    | *(một sản phẩm)* | +17,56% | −6,95 điểm | ĐỎ | XANH |
    | *(một sản phẩm, phủ 17,81%)* | +43,96% | −1.340 điểm | ĐỎ | **trung tính + chip** |

    Sân UA cùng một bệnh và nó lộ ngay ở node gốc: `Spend` in **`−9,2%`** cạnh **`CPI Ads −5,0%`**
    và **`CPI Tổng +1,2%`** — ba con số cho hai kết luận ngược nhau, và màu cũ mã hoá con số ĐẦU
    chứ không mã hoá kết luận. Ở bậc dưới hai luật tách hẳn: 3 ô có chi TĂNG 4,6…15,1% mà `CPI Ads`
    GIẢM 3,4…7,2% (đỏ → xanh), 3 ô khác có `CPI Ads` +23,9…+99,6% (bad1 → bad3). Tổng cộng
    **77/201 lượt node đổi màu · 55 node riêng biệt**, đo trên DOM và giống hệt nhau ở cả ba khổ
    1440×900 · 988×596 · 390×800.

    **Luật, khai một chỗ, không nhánh `if` cho chỉ số nào.**

    ```python
    _DERIVED_NAMES = tuple(d[0] for d in (X.DERIVED_UA + X.DERIVED_BUS))
    COST_FIELDS    = tuple(f for f in BAD_WHEN_UP if f not in _DERIVED_NAMES)
    SEV_NA         = "chưa chấm được màu"
    ```

    `COST_FIELDS` **SINH RA** từ `BAD_WHEN_UP`, không gõ lại: gõ lần thứ hai là mở đúng cửa mà
    `BAD_WHEN_UP` đã đóng — thêm một khoản chi vào một bảng mà quên bảng kia thì node đó lại đọc
    màu theo mức chi, và **không con số nào trên trang đổi để ai đó thấy**. Phép trừ đúng nghĩa:
    `BAD_WHEN_UP` gồm cả **trường** lẫn **số dẫn xuất** (`cpi` · `cpu` · `mere` · `mere_full`), mà
    số dẫn xuất không bao giờ là con số chính của một node, nên bỏ chúng đi còn lại đúng **chín**
    khoản chi (`spend` của sân UA + tám khoản của sân Business).

    **Ba nhánh, giống nhau từng dòng ở hai bộ dựng** (`_sev`/`_sev_grade`/`_sev_chip` ↔
    `sevOf`/`sevGrade`/`sevRatio`/`sevUngraded`):

    1. **node KHÔNG có mức đổi nào của riêng nó** → `flat`, y như trước. Node `ME Tool` in `—` ở cả
       mức lẫn mức đổi; chấm màu cho nó theo `Me/Re` của cả ô là dán một kết luận lên một ô không
       có số.
    2. **con số chính LÀ một khoản chi** → màu đọc từ **mức đổi của DÒNG TỈ SỐ ĐẦU TIÊN**
       (`node_lines[0]` — `Me/Re` ở sân Business, `CPI Ads` ở sân UA), thang 15/5 giữ nguyên. Chọn
       dòng đầu vì nó **đã được khai** chứ không phải đoán, và vì nó **in ngay dưới con số chính**
       — màu và bằng chứng của màu đứng cạnh nhau, đọc một mắt là đối chiếu được.
    3. **còn lại** → luật cũ: mức đổi của chính chỉ số, thang theo phần đóng góp khi có.

    **Tỉ số không đo được → `flat` KÈM CHIP `chưa chấm được màu`.** `flat` trên trang này vốn nghĩa
    là *"không đổi"*, nên để một node **đang đổi 17%** mang màu ấy mà im lặng là dựng lại đúng lỗi
    `—` **KHÁC** `0%` ở một chỗ khác. Đo kỳ 2026-07: **9 node** chuyển sang trung tính, trong đó
    `Chưa quy được về Platform` mang **727,9 tr** chi phí, đổi **−17,0%**, và không có doanh thu
    nào để chia — trước lượt này nó tô XANH.

    **`ratioLine` gắn Δ dòng đầu vào `b.__dp0` NGAY TẠI LƯỢT IN DÒNG ẤY**, và `sevOf` đọc nó ở đó.
    Tính lại ở chỗ khác là chép cả bốn nhánh (bị chặn · thiếu số · độ phủ dưới ngưỡng · kỳ đối
    chiếu không có mức) sang một nhà thứ hai; bản chép sẽ trôi, và lúc trôi thì **màu node nói một
    đằng còn dòng chữ ngay dưới nó nói một nẻo**. Gắn vào chính node (`b`), **không** vào một biến
    cấp module — biến dùng chung là toàn bộ khoảng cách giữa *"màu đứng cạnh bằng chứng của nó"* và
    *"màu đứng cạnh bằng chứng của người khác"* (đòn `K14`).

    **HAI CHUỖI PHẢI GIỮ NGUYÊN VĂN** vì `explore_selftest` đục lỗ vào đúng chúng:
    `b.dataset.sev=sevOf(item,other);` và
    `LINES.forEach(function(nm){ ratioLine(b,nm,item.dr,item.row,other,item.cutd); });`. Vì vậy
    `dp0` đi theo `item.dp0` chứ **không** thành tham số thứ ba của `sevOf`.

    **CỔNG (34) KHÔNG GỌI LẠI `sevOf`** — gọi hàm rồi so với `data-sev` chỉ chứng minh một hàm bằng
    chính nó. Nó đọc trên DOM đúng **bốn mảnh** mà Leader đọc (màu `data-sev` · mức đổi của chính
    node `.xdelta` · mức đổi của dòng tỉ số đầu `.xr → .d` · dải chip) rồi đòi chúng nói cùng một
    câu, trên **mọi node của mọi bậc, cả hai sân, kể cả bậc `Cost mix`** — bậc duy nhất bảy khoản
    chi hiện ra thành node. Nó **in ra số lượt đã soi** (đo 03/09/2026: sân `uax` **337 lượt** —
    91 node chi phí, 6 lượt chưa chấm được màu; sân `uab` **354 lượt** — 73 node chi phí, 8 lượt
    chưa chấm được màu) và có **hai cái sàn**: sân nào cũng phải soi được ít nhất một node chi phí
    và một node thường. Nó còn so `data-sev` của **hai bộ dựng** — màu KHÔNG nằm trong
    `textContent` nên phép (29) không bao giờ chạm tới nó.

    **VÀ NÓ KHÔNG TIN `cost_fields`.** Bản đầu của (34) đọc bảng khai như một sự thật, nên đòn *bỏ
    MỘT mục khỏi `COST_FIELDS`* (không phải làm rỗng) **KHÔNG ĐỎ** — đúng lớp lỗi *bảng khai teo đi
    thì hai bộ dựng teo cùng nhau* đã gặp năm lần. Bản vá: (34) **đo lại** phép trừ mà `COST_FIELDS`
    tự khai nó là (`bad_up` trừ tên các số dẫn xuất của `DERIVED_UA + DERIVED_BUS`) rồi đòi bảng
    khai khớp — **cả hai chiều**, thiếu mục là ĐỂ LỌT, thừa mục là chấm màu doanh thu bằng `Me/Re`.
    Ba bảng ở ba chỗ; muốn qua thì phải sửa khớp cả ba, tức phải cố ý chứ không lỡ tay.

    **HAI HỆ QUẢ ĐO ĐƯỢC, KHAI RA CHỨ KHÔNG NỚI LUẬT:**
    - **Bậc `Cost mix` nay ĐỒNG MÀU.** Bảy khoản chi cùng đứng trên một tập lát nên cùng in
      `Me/Re 28,9% +4,0 điểm` → cả bảy `bad1`. `ME Ads Non-Install +52,4%` mất sắc độ riêng
      (bad3 → bad1). Đúng luật (*màu và bằng chứng đứng cạnh nhau*) nhưng **mất khả năng chỉ ra
      khoản chi tăng mạnh nhất**; cổng (10) *"mọi node cùng một mức độ"* chưa đỏ vì nó đo ở bậc mặc
      định. Nếu Leader muốn phân biệt trong bậc đó thì **phải chốt một dòng tỉ số riêng cho từng
      khoản chi**, không được lùi về mức chi.
    - **9 node chuyển sang trung tính**, gồm `Chưa quy được về Platform` (727,9 tr) và bốn sản phẩm
      bị chặn vì độ phủ (59% · 57% · 18% · 58%). Chúng nay **NÓI RA** là chưa chấm được màu.

46. **PHÉP ĐỔI TÊN: MỘT CÁI TÊN SAI TRÊN MẶT NODE ĐẮT HƠN MỘT CÁI TÊN SAI TRONG MÃ** — tử số của
    `Me/Re` đổi khoá `me_ads` → **`me_slice`**, nhãn *"ME quảng cáo"* → **"ME quy được về lát"**
    (03/09/2026). Cổng **(1)** · **(17)** · **(33)**.

    **Khoá cũ đo cái gì.** `me_ads = ME Ads Install + ME Ads Non-Install + Thuế` — ba khoản **duy
    nhất** nguồn tách được xuống cùng hạt với doanh thu (sản phẩm × nền tảng × thị trường). Cái tên
    hứa *"chi quảng cáo"*, nhưng **khoản thuế nằm trong tổng**: đo kỳ 2026-07 là **126,8 tr trên
    1.930,6 tr = 6,6%** phần chi ở hạt lát. Bốn khoản còn lại (Booking · Branding · Tool · Lương NS)
    khai ở hạt thô hơn nên chúng rơi vào lát **không có doanh thu** — chúng là phần **không** quy
    được về lát, và trên trang chúng đã có một cái tên: node `Chưa quy được về Platform`.

    **Vì sao cái tên này không ở lại trong mã.** Khuôn `RATIO_LOW` in **nguyên văn nhãn của tử số**
    lên **MẶT NODE** khi độ phủ dưới ngưỡng, nên trang đã in `Me/Re: ME quảng cáo 4,5 tr` cho một
    con số gồm cả thuế. **Người đọc không mở mã ra để kiểm một cái tên** — họ đọc *"ME quảng cáo"*
    rồi trừ thuế ra khỏi đầu, trong khi con số ĐÃ gồm thuế. Một cái tên sai trong mã thì người sửa
    tiếp theo phát hiện được bằng cách đọc hàm; một cái tên sai trên mặt node thì không ai phát
    hiện được vì nó **trông đúng**.

    **Đây là phép đổi TÊN — không một con số nào đổi theo.** Đối chiếu từng trường gói nhúng của cả
    hai sân với `git show HEAD:…`: **3 khác biệt**, cả ba đều là chính cái tên trong bảng khai
    (`meta.derived[0][1]` · `meta.fields[18]` · `meta.ratio_pairs[0][0]`), **0 khác biệt số**. Đo
    độc lập từ `bus_slices.json`/`ov_slices.json` (không import `explore`) cũng khớp từng chữ số:
    `Me/Re` ghép `28,907260% = 1.925.554.130 / 6.661.143.630` · độ phủ `81,93%` · `Me/Re đủ`
    `32,699643%` · `CPI Ads 3.588` · `CPI Tổng 1.252` · `Transfer 7.047.499.204` ·
    `transfer + web + admob = re` lệch **0**.

    **BỐN CHỖ GIỮ TÊN, BỐN HẬU QUẢ KHÁC NHAU** — và một cái tên còn sót **không ném lỗi ở đâu cả**
    (nhóm đục lỗ `L`):
    - `BUS_FIELDS` giữ tên cũ → gói lá thiếu hẳn trường, `Me/Re` thành `None` ở mọi ô → cổng **(1)**;
    - **sổ NHÃN** giữ tên cũ → mặt node in `ME quảng cáo` cho một con số gồm thuế → cổng **(17)**;
    - `BUS_RATIO_PAIRS` giữ tên cũ → cặp tử/mẫu không khớp trường nào, `Me/Re` rơi xuống nhánh
      **cộng thô** và ba chip `nocost`/`norev`/`cover` tắt hết → cổng **(33)**;
    - **khoá ĐỘ PHỦ** mà bộ dựng tra giữ tên cũ (`cov_r_{tử}_{mẫu}_cur`) → `dict.get` trả `None`,
      cái chắn *"phủ dưới ngưỡng thì không in %"* **không bao giờ bắn**, và bảng lớp 1 in phần trăm
      ở **đúng những ô mà mặt node từ chối in**. Đòn này **KHÔNG ĐỎ** ở vòng nghiệm thu 03/09/2026 —
      không một con số sai nào lộ ra, chỉ một cái chắn tắt đi — nên (33) mọc thêm một vế: **dựng
      lại khoá theo đúng cách bộ dựng dựng nó rồi đòi nó CÓ MẶT trong hàng gộp**.

    **Luật chung khi đổi tên một khoá đã lên mặt trang:** đổi ở **bảng khai gốc** (`DERIVED_BUS`),
    để mọi chỗ khác **sinh ra** từ đó (`_MERE_A`/`_MERE_B`, khoá `r_*`/`cov_r_*`, nhãn đọc từ sổ
    nhãn), rồi **đục lỗ bốn cửa trên** để chứng minh không cửa nào còn im lặng.

47. **NGÕ CỤT PHẢI CHỈ ĐƯỜNG, KHÔNG CHỈ NÓI RÕ MÌNH LÀ NGÕ CỤT** (Leader MKT chốt 03/09/2026).
    Đây là **vế thứ hai** của luật §44, và nó sinh ra từ đúng câu Leader hỏi: *"tại sao khi đến đây
    lại hết chiều để bổ số?"*

    **§44 đã chữa cái ngõ cụt CÂM; lượt này chữa cái ngõ cụt CHỈ BIẾT TỪ CHỐI.** Bản 28/08/2026 in
    ba lý do khoá — *"Revenue mix — chỉ tách được khi đang xem Revenue"* · *"Cost mix — chỉ tách
    được khi đang xem ME tổng"* · *"Nhân tử — chỉ phân rã được khi đang xem Transfer hoặc Web"*.
    **Ba câu ấy ĐÚNG TỪNG CHỮ và vẫn không cứu được người đọc**: chúng không nói rằng chỉ số đang
    xem là thứ **đổi được bằng một cú bấm**, và cũng không nói rằng đổi xong thì **đường bổ giữ
    nguyên**. Một lý do khoá đọc lên là một lời từ chối, không phải một lối đi.

    **Đo thật trên đúng đường Leader dừng lại** (kỳ 2026-07, sân Business,
    `#t=biz&i=users&c=yoy&o=1&p=cat:ZH!prod:HA!mkt:VN!plat:iOS`, node `iOS` · `110.842` ·
    `Me/Re 22,3% = 272,6 / 1.224,8 tr`): bấm node gốc `Revenue` thì `path` **vẫn là bốn bậc cũ**
    (`go()` chép `st.path`), và `Revenue mix` mở ra ngay tại đó — `Transfer 1.138,4 tr −24,2%` ·
    `Web —` · `Admob 86,5 tr +14,5%`; bấm tiếp `Transfer` thì `Nhân tử` mở ra `User Tổng (sổ nội
    bộ) 110.842` × `%CR_Tổng 2,2446%` × `ARPPU 457.545`. **Lối đi CÓ THẬT — chỉ là trang không nói
    ra.** Chiều cắt lát còn lại đúng một (`Team`) và nó khoá vì tại ô `cat:ZH + prod:HA` chỉ còn
    **một giá trị** (đúng một nhóm team phủ trọn nhánh đó); trang đã in đúng lý do đó.
    **Kỳ đối chiếu Leader dùng là YoY, không phải PoP** — `+11,3%` = 110.842 / 99.558, còn PoP ở
    đúng node đó là `+1,2%`. Câu ngõ cụt in ra **cùng một chữ ở cả hai kỳ** vì nó không phụ thuộc
    phép so; đừng đi tìm sự khác biệt ở đó.

    **CÂU CHỈ ĐƯỜNG SINH TỪ BẢNG KHAI, KHÔNG GÕ TAY.** `{metric}` lấy từ `root` mà mỗi chiều đã
    khai (`METRIC_DIMS[d]["root"]` · `FACTOR_DIMS[d]["branches"][k]["root"]`), `{parts}` lấy từ
    `parts` của chính chiều/nhánh đó. Khai thêm một chiều là câu **tự dài ra đúng một mục**; gõ tay
    là chỗ bảng khai và câu chữ trôi khỏi nhau **mà không con số nào đổi để ai đó thấy**.
    Bộ mẫu câu: `NODIM_OPEN` · `NODIM_OPEN_ONE` · `NODIM_OPEN_MAX` · `NODIM_OPEN_MORE` ·
    `NODIM_OPEN_NONE` · `NODIM_PICK_OPEN`.
    - **Cắt danh sách thì phải nói ra.** `Cost mix` bổ ra bảy khoản chi; in đủ bảy làm câu gợi ý dài
      **470 ký tự** — đo trên đúng node Leader dừng lại. `NODIM_OPEN_MAX = 3`, phần bị cắt được
      **ĐẾM ra** (`+N nữa`), và **3 là sàn chứ không phải con số tuỳ ý**: nó bằng số nhân tử của
      chiều đông nhất còn in đủ (`Nhân tử`) — cắt dưới ba thì chính chiều Leader hỏi tới bị cắt cụt.
      `_assert_nodim_tpl` đối chiếu `NODIM_OPEN_MAX` với số nhân tử thật, không tin con số gõ vào.
    - **Ô CHỌN Ở KHE CUỐI PHẢI NỐI TỪ `NODIM_PICK`, không gõ lại chuỗi đó** — phép (25) tìm
      `NODIM_PICK` là **chuỗi con** của dòng đang hiện, nên hai bản gõ tay trôi khỏi nhau là **cổng
      tắt lặng lẽ** đúng lúc dòng này đổi chữ. Chỗ Leader chụp màn hình chính là ô này, nên để nó
      chỉ nói *"hết"* trong khi khối chữ ngay dưới nói *"còn lối"* là bắt người đọc tin dòng bi
      quan hơn.
    - **Không còn lối thì nói thẳng là không còn** (`NODIM_OPEN_NONE`). Một vế trống ở đúng chỗ
      người đọc vừa được hứa *"còn lối"* đọc như trang nuốt mất câu. Và câu ấy nói ĐÚNG thứ đã đo —
      *không chỉ số nào đổi sang mà mở thêm được chiều* — chứ không phán rộng ra rằng nhánh này đã
      cạn mọi đường.

    **BÀI HỌC, viết thành một câu:** *"hết chiều" ĐÚNG mà thiếu lối đi thì người đọc kết luận sản
    phẩm hỏng trong lúc trang vẫn còn đường* — cùng họ với §44 và đắt hơn một con số sai, vì con số
    sai còn tra lại được.

48. **CHIỀU `User mix` — `User tổng = User Ads + User Organic`** (Leader MKT chốt 03/09/2026:
    *"phần User thì bổ tiếp được như tab UA"*).

    **Nguồn** — cột `User Ads` · `User Organic` của Business Metrics, mang vào gói ở `build_bus.py`
    qua bảng khai `USER_PARTS`. **Tên cột giữ NGUYÊN VĂN của nguồn**; chú ý bản xuất thật dùng
    `User tổng` (chữ `t` thường) chứ không phải `User Tổng` — 2.237/2.299 file theo khuôn đó, và
    một phép đọc gõ sai hoa thường cộng ra **0** mà không báo lỗi gì.

    **Phép khép, đo trên toàn kho thô (2025 + 2026, 13 sản phẩm):** `User Ads + User Organic =
    User tổng` khớp **98.419/98.419** dòng ngày, **0 dòng lệch**; riêng kỳ 2026-07: **22.789/22.789**.
    Hai cổng của `build_bus` canh nó — **(12)** trên nguồn thô ở độ chính xác đầy đủ, **(12b)** trên
    CHÍNH GÓI sau `_series` làm tròn, sau `_trim`, sau phép loại của cổng 5.

    **NGUỒN ĐỂ TRỐNG `User Ads` Ở LÁT KHÔNG CÓ USER QUẢNG CÁO NÀO** — và điều đó đổi thiết kế của
    cổng. **202/301 lát** có `users` của kỳ này rơi vào đó, và trên chính những lát ấy `User
    Organic` bằng đúng `User tổng`. Bộ dựng **không ghi 0** vào chỗ đó (§*"thiếu thì nói thiếu"*),
    nên node in `—` — cùng cách `Web` của `Revenue mix` in `—`. Vì vậy phép DƯƠNG của (12b) là
    *"ít nhất MỘT cấu phần"*, **không phải "cả hai"**: đòi cả hai là đòi bộ dựng nói dối.

    `resid: False`, **và đó là chỗ nó khác hẳn `mix` của tab UA dù trông y hệt.** `mix` tách
    `Total User` thành `Paid + Organic` — **HAI PHÉP ĐO** (kênh quảng cáo tự báo đếm lượt gán, cửa
    hàng đếm thiết bị) nên chúng lệch nhau thật (**+404 user** kỳ 2026-07) và trang PHẢI in phần
    dư. `usermix` tách một cột của **CÙNG một bản xuất** — một phép đo được tách cột, khép từng
    dòng. Khai `resid: True` ở đây là **bịa ra một phần dư không tồn tại**.

    > **CẢNH BÁO — HAI CON SỐ CÙNG TÊN, cách nhau đúng một cú bấm tab** (§36 · §42). Kỳ 2026-07,
    > cả danh mục: `User Tổng` **1.065.181** (sổ nội bộ) so với `Total User` **626.934** (lượt cài
    > cửa hàng) = **1,70 lần**. Ở tầng cấu phần còn gắt hơn vì `User Organic` và `Organic User` là
    > **hai chữ ĐẢO NHAU**: `User Ads` **368.781** vs `Paid User` **218.694** (1,69×) ·
    > `User Organic` **696.400** vs `Organic User` **408.644** (1,70×).
    > **Chữ `(sổ nội bộ)` là phần PHÂN BIỆT, không phải phần dịch — bỏ nó đi là mời người đọc trừ
    > hai con số đó cho nhau.** `_assert_book_mark` canh cả hai chiều: nhãn phải MANG chữ phân
    > biệt, và phải **không đọc trùng** nhãn nào của sân UA sau khi chuẩn hoá **có sắp xếp từ** (chỉ
    > so chuỗi thẳng thì cặp đảo từ đi lọt). Tập nhãn sân UA đọc từ `ROOTS`, **không** từ
    > `ML.UA_ONLY` — ba nhãn nguy hiểm nhất sinh từ sổ khai nên chúng không có trong bảng đó.

    **`usermix` ĐỨNG NGOÀI `BIZ_DIMS` — một vùng mù của cổng, KHAI RA chứ không giấu.** Hai phép
    của `explore_gate` đọc `BIZ_DIMS` rồi **chia mọi ô cho `1e6`** ((5) `check_biz_static` và (12)
    `check_biz_split_x`): đúng cho tiền, sai cho **phép đếm người**. Đưa nó vào `BIZ_DIMS` là làm
    hai phép ấy đỏ ở **100% số ô** mà không bắt được lỗi nào thật; in `368.781` thành `0,4 tr` cho
    cổng xanh thì **tệ hơn hẳn** — đúng lỗi `orders_app` đã mắc 28/08/2026. Nên nó vào
    `BIZ_COUNT_DIMS` → `BIZ_DIMS_ALL`, bảng lớp 1 mang móc riêng `data-bizcount`, và phép cộng của
    nó được canh bởi `_assert_metric_closes()` — soi **cả ba** chiều đổi-trường ở node cả danh mục
    **LẪN từng giá trị của cả năm chiều cắt lát** (3 × 66 = **198** phép cộng), tức **chặt hơn**
    phép (12) vốn chỉ đo ở gốc. Lượt sau muốn gộp vào `BIZ_DIMS` thì phải dạy (5) và (12) đọc đơn
    vị từ `BIZ_MONEY` trước.

49. **CHIỀU `Pack mix` — ARPPU theo CƠ CẤU GÓI BÁN RA, và nó CHỈ MỞ ĐƯỢC Ở MỘT SẢN PHẨM**
    (Leader MKT chốt 03/09/2026: *"ARPPU thì cơ cấu pack bán ra"*).

    **Nguồn** — `products/MA/Raw Data/Business Metrics/Sales Package Structure/`, hạt
    **Market × Platform × SubDuration**, cột `Date · Market · Platform · SubDuration · Revenue ·
    Orders`. **Sổ này CHỈ CÓ Ở MỘT SẢN PHẨM**: 12 sản phẩm còn lại **0 file**. Vì vậy mọi nhánh
    không chứa sản phẩm ấy **PHẢI KHOÁ kèm lý do**, tuyệt đối không bịa số cho đủ — luật KHÔNG MƯỢN
    của `CLAUDE.md` ở đúng chỗ nó dễ vỡ nhất, vì số của sản phẩm này hiện ra dưới nhãn sản phẩm kia
    là lỗi **không ai thấy bằng mắt**.

    **LUẬT NHẬN FILE LÀ MỘT PHÉP ĐO, KHÔNG PHẢI MỘT DANH SÁCH TÊN FILE.** Thư mục có **bốn** CSV,
    và cái mà kế hoạch nêu (`…_2026-07_2026-08`) chỉ phủ được kỳ đang xem — hai file trong `2025/`
    mới phủ cả PoP lẫn YoY. Không quét cả cây thì chiều này khoá vĩnh viễn vì *"thiếu kỳ đối
    chiếu"*, một câu đúng ngữ pháp mà **sai sự thật**. Nhưng một trong bốn file là **một PHÉP ĐO
    KHÁC, không phải ý kiến thứ hai**: nó lệch **142/143** khoá dùng chung với ba file kia, thường
    lệch **2–4 lần** (một khoá: 519.314 đ / 2 đơn so với 234.314 đ / 1 đơn). Ba file còn lại khép —
    cặp phủ nhau duy nhất khớp **708/713** khoá tuyệt đối, 5 khoá còn lại lệch ở **chữ số có nghĩa
    thứ 15** (dư âm `float64`). Nên luật là: xét theo mật độ giảm dần, file nào **mâu thuẫn với
    phần đã nhận thì bị TỪ CHỐI CẢ FILE**, kèm số khoá lệch. Gõ tên file vào mã thì lần sau nguồn
    đổi tên là luật **chết lặng lẽ**; nhận từng khoá thì một bản xuất sai chỉ mất phần chồng lấn
    còn phần kia lọt vào không ai thấy.

    **NODE CHA CỦA PHÉP CỘNG LÀ TỈ SỐ *CỦA SỔ*, KHÔNG PHẢI CỦA NODE — và trang in CẢ HAI kèm phần
    lệch** (`doi_soat`). Hai sổ khớp gần như tuyệt đối trên phần chúng cùng có (5 thị trường, vế
    `app`): `yoy` lệch **2 ĐỒNG** trên 866,8 triệu và **0 đơn** trên 2.128 · `pop` +0,06% / −0,05% ·
    `cur` +0,38% / +0,27% (bản restate của BI chưa chảy hết). Nhưng **node RỘNG HƠN sổ**: ở
    `prod:MA` node có 12 thị trường còn sổ có 5, tức sổ phủ **94,6%** `transfer` và **92,9%**
    `Số đơn (app)` của node.
    **ĐÃ THỬ VÀ ĐÃ BỎ** một ô tồn dư `node − sổ` để tổng khép vào ARPPU của node: ở hạt nhỏ nó cho
    tồn dư **ÂM cả hai vế** (`MA·JP`: −2.970.462 đ / −6 đơn · `MA·JP·iOS`: −880.767 / −1), và hai
    số âm chia nhau ra một **"đơn giá" DƯƠNG 495.128 đ cho một gói không tồn tại**.

    **SÁU LÝ DO KHOÁ, MỖI LÝ DO MỘT CÂU KHÁC HẲN** (`PKG_WHY`: `root` · `sach` · `ve` · `o` ·
    `ngay` · `don`). Gộp chúng làm một là bảo người đọc **đi tìm một node không tồn tại**. Đo trên
    trang: `prod:MA` mở 8 gói, Σ khép **lệch 0,0000000000**; `mkt:HK` khoá *"sổ không có ô nào của
    nhánh này"*; `prod:MJ` khoá *"không có sổ ở kỳ này"*; `plat:iOS` + `ARPPU_Web` khoá *"đo trên
    nền tảng Web, mà nhánh này không có lát nào ở đó"*. Gói không bán được đơn nào in `—` **kèm
    chip lý do**, không in `0`.
    Ba chữ **"ở kỳ này"** trong câu `sach` là phần **không được bỏ**: một sản phẩm CÓ sổ trên đĩa
    vẫn có thể vắng sổ trong gói của một kỳ (cổng 5 của `build_bus` loại nó vì tháng cụt — đã xảy
    ra với kỳ `2026-08-01_2026-08-07`). Bỏ ba chữ đó đi thì câu đọc thành *"sản phẩm này không bao
    giờ có sổ"*, một phát biểu **khác hẳn và sai**.

    **ĐỘ PHỦ NGÀY LÀ *TRỌN*, KHÔNG PHẢI MỘT NGƯỠNG PHẦN TRĂM.** Hai kỳ khác số ngày thì phần **MIX
    nuốt trọn** chênh lệch đó, và **một gói bán đều tay hiện ra như một gói đang mất tỉ trọng**.
    Đừng nới thành `have < need * k`.

    **`SubDuration` KHÔNG phải chiều của lát** — nên đây là **loại chiều thứ tư** (`book`), cạnh
    `cut` / `metric` / `factor`. Phép cộng vẫn là Mix-vs-Rate: `mix_rate` tách thành `explore.mr_cell`,
    và JS dựng hàng giả rồi gọi **CHÍNH `mrOne`** mà chiều cắt lát dùng — **không bản chép nào**.

    > **MỘT PHÉP KIỂM SUÝT THÀNH LUÔN-XANH, ghi lại để đừng dựng lại.** Ở tầng trang, phép
    > *"Σ (mix + rate) = Δ tỉ số"* **là một tautology**: nó đúng với bất kỳ bộ số nào, vì mẫu số cha
    > dựng từ chính các ô. Đã thử — bơm 5 triệu vào một gói thì phép đó **vẫn xanh**. Nên phải có
    > hai phép ĐỘC LẬP đứng cạnh: **(2)** Σ ô so với khối `doi_soat` mà `build_bus` dựng từ sổ thô
    > bằng **đường cộng khác** (bắt được cả ba đòn: bơm 5 tr · bớt 1 đơn · xoá một ô); **(3)** cha =
    > Σ con dọc `mkt`/`plat`, canh phép lọc.

    > **HỒI QUY TỰ GÂY RA, đã bắt và đã sửa.** Tách `mr_cell` làm `mix_rate` **mọc thêm hai khoá**
    > `hole`/`price` mà nó chưa từng có. Không con số nào trên trang đổi, nhưng
    > `explore_selftest._residuals` đếm theo `c.get("hole")` nên nó **nhảy nhánh** và 175 tụt xuống
    > 174 — đúng một ô đổi trạng thái (`%CR_Tổng` × Platform, ô `NA`, phần dư −0,00000812 điểm,
    > **dưới ngưỡng 1e-4 mà chính phép đó dùng**). Hình dạng ô của `mix_rate` nay giữ nguyên ba khoá
    > cũ; ai cần `hole`/`price` thì gọi thẳng `mr_cell`. **Bài học: đổi HÌNH DẠNG một giá trị trả về
    > là đổi hành vi của mọi phép đếm theo khoá, kể cả khi không con số nào đổi.**

    **`%CR_Tổng` để lượt sau** — Leader chốt nguyên văn *"CR tạm để đó"* (03/09/2026). Đừng dựng
    chiều bổ cho nó trong lượt này; nếu dựng thì phải hỏi lại, vì hạt và nguồn của nó chưa được chốt.

50. **BA LOẠI CHIỀU ĐỀU ĐẨY MỘT BẬC — cây bổ sâu tới hết dữ liệu, không dừng ở số chiều cắt lát**
    (Leader MKT chốt 03/09/2026, nguyên văn: *"mức decomposition luôn dừng lại ở 6 level; chọn đến
    platform rồi thì phải decomposition xuống tiếp, ít nhất đến User × CR × ARPPU"*).

    **Chẩn đoán.** Không có hằng `MAX_DEPTH` nào. Trần 6 hàng là HỆ QUẢ của hai điều: sân chỉ có 5
    chiều CẮT LÁT và mỗi chiều dùng đúng một lần (`used()`), còn chiều ĐỔI TRƯỜNG (`remix`/`memix`/
    `usermix`) và chiều NHÂN TỬ (`driver`) thì **không đẩy bậc nào** — bấm một node của chúng chỉ
    đổi `st.i`, nên hàng vừa mở ra biến mất ngay sau cú bấm. `User Tổng × %CR_Tổng × ARPPU` vẫn tới
    được, nhưng chỉ như một hàng chớp tắt.

    **Luật mới.** `cut` · `metric` · `factor` đều đẩy một bước `{d, v}` vào đường bổ. Khác nhau còn
    lại đúng MỘT điều, và nó nằm ở `filtersAt`: bậc cắt lát THÊM BỘ LỌC, hai loại kia thì KHÔNG —
    chúng đổi *đang đo cái gì*, không đổi *đo trên lát nào*. Chiều SỔ (`book`, gói bán) vẫn là LÁ:
    một gói không phải một chỉ số và `agg` không lọc được theo nó.

    - **`st.i` đổi nghĩa**: nó là chỉ số ĐANG XEM; chỉ số của LỚP 0 nay suy từ đường bổ (`rootOf`),
      không cất thêm khoá nào vào hash. Nhờ vậy **link cũ đọc ra y hệt hôm qua** — khuôn `d:v` của
      `p=` không đổi một ký tự.
    - **Phát lại một bậc giữa cây phải dùng chỉ số CỦA BẬC ĐÓ** (`metricAt(st,k)`), không dùng chỉ
      số cuối đường. Sót chỗ này thì hàng `Revenue mix` vẽ lại bằng `%CR_Tổng` — ba node vẫn có số
      thật nên mắt không bắt được.
    - **`fromHash` phát lại qua đúng cái van của giao diện**: mỗi bậc phải qua `dimState`, bậc đầu
      tiên không hợp lệ thì cắt nó cùng cả phần đuôi. Hash là chỗ DUY NHẤT dựng được đường bổ mà
      không đi qua một cú bấm nào, nên nó cũng là chỗ duy nhất dựng được một cây mà giao diện từ
      chối (`p=driver:re`) — và mọi phép cổng đi bằng `_act` (bấm thật) nên không phép nào bắt được.
    - **Độ dày dây** (`needPV`) mọc thêm vế thứ tư: node cha LÀ node nhân tử. Thiếu nó thì
      `Transfer → Nhân tử → User Tổng → Country` vẽ ra 13 sợi dây dày bằng nhau — không con số nào
      sai, chỉ có phép mã hoá tỉ trọng chết lặng.
    - **CÂU CHUYỂN VẾ (`FACTOR_HANDOFF`) là bắt buộc.** Bậc ngay dưới một bậc nhân tử đổi vế phải
      của phép cộng: hàng trên nói *"Σ ba đóng góp = mức đổi của Transfer"*, hàng dưới nói *"13 ô
      cộng lại thành User Tổng"* — hai phép cộng khác hẳn nhau, cách nhau 76px. Trước lượt này
      không có bậc nào ở dưới nên chưa ai phải nói ra.

    **Đo được sau khi sửa** (kỳ 2026-07): `Re → cat:JA → team:MAZII → mkt:ID → prod:MA →
    plat:Android → Revenue mix:Transfer → Nhân tử:%CR_Tổng` = **8 hàng node, 8 ô chọn chiều** (trước:
    6 · 6). Đường ngược lại còn sâu hơn: `Re → Revenue mix:Transfer → Nhân tử:User Tổng → User mix:
    User Ads → Country → Platform` và vẫn còn `cat`/`team`/`prod` chưa dùng.
    Cổng canh: (20) `check_factor_sum_x` đổi điều khoản — không còn đếm bậc breadcrumb (phép đo
    THAY, nay đo sai thứ) mà đo thẳng **danh sách bậc CẮT LÁT phải y hệt từng phần tử**, cộng
    breadcrumb **tăng đúng một**, cộng nhãn bậc cuối phải là nhãn nhân tử vừa bấm.

51. **PHẠM VI DOANH THU LÀ MỘT BỘ CHỌN TOÀN SÂN, VÀ NÓ PHẢI ĐỔI CẢ MẪU SỐ** (Leader MKT chốt
    03/09/2026: *"bỏ node Transfer ở trên đầu, thay bằng 1 filter Revenue All / Revenue noAdmob áp
    toàn site"*; mặc định **noAdmob**).

    - **Bảng `SCOPES` đọc từ `config/portfolio_metrics.json` → `scope_components.revenue_scope`**,
      qua tầng số (`explore.BUS_SCOPES`) chứ không mở config lần thứ hai. Lên trang HAI mục
      (`all`, `transfer+web`); `transfer-only` ở lại config, không dựng — nó bỏ luôn nhánh `Web`,
      mà `Web` có phép đọc riêng của nó (§43).
    - **`agg` mang phạm vi theo GÓI** (`meta.scope`), nên `groups=None` = phạm vi mặc định và
      `groups=()` = đọc trường đã lưu. Nhờ vậy ~24 chỗ gọi `agg` trong cổng tự đo ở đúng phạm vi
      trang mở ra; **ba đường ORACLE truyền `()` tường minh** vì chúng đối soát với `paired_sum`,
      mà `paired_sum` không biết phạm vi nào cả.
    - **LỖ HỔNG PHẢI NHỚ (P1).** `agg` áp nhóm dựng lại trường ở vòng `FIELDS` nhưng KHÔNG áp ở
      vòng CẶP TỈ SỐ. Vá nửa trên thôi thì node `Re` in 7.431,7 tr còn `Me/Re` vẫn chia cho
      6.661,1 tr — và **không phép nào trong 34 phép cũ kêu**: (26) vẫn khép vì nó chia đúng hai
      con số đang in, (27) vẫn xanh vì mẫu số vẫn khác mức gộp. Thuốc giải: MỘT accessor (`SVF` bên
      JS · `val()` bên Python) dùng ở CẢ HAI vòng. Phép (36) vế cuối là chỗ duy nhất bắt được nó.
    - **Bốn hệ quả khi phạm vi ≠ `all`**: `remix` rụng mảnh ngoài phạm vi (không lọc thì Σ con >
      cha) · phần bị bỏ phải NÓI RA bằng câu có số (`SCOPE_DROP`) · NHÃN mang hậu tố
      `" (ngoài Admob)"` ở ĐÚNG MỘT CHỖ (`mlabel` bên JS · `_slabel` bên Python — hai bộ dựng in
      cùng một chuỗi, phép (29) so từng ký tự) · `mere`/`mere_full`/`arpu` đổi theo, còn
      `cr`/`arppu`/`arppu_web` **KHÔNG** — đồng nhất thức `Transfer = Users × CR × ARPPU` đứng yên
      ở mọi phạm vi, và đó là lý do phép phân rã nhân tử không bị lung lay.
    - **`transfer` RỜI khỏi `BIZ_ROOTS`.** Lời khai cũ (*"phải là điểm đầu, nếu không chiều Nhân tử
      khoá vĩnh viễn"*) hết đúng từ điều §50: bậc `Revenue mix` nay đẩy một bậc thật, nên
      `Re → Revenue mix → Transfer → Nhân tử` là đường đi hợp lệ, dài hơn đúng một cú bấm.
    - Hash mang `s=` **chỉ khi khác mặc định** → mọi link đã phát hành giữ nguyên từng ký tự.

    Số mốc: `Re(all)` 8.130.097.681 ↔ `Re(noAdmob)` **7.431.656.390** · `Me/Re` 28,91% ↔ **32,06%**
    · độ phủ mẫu số 81,93% ↔ 80,81%.

52. **MẶT NODE IN TỈ SỐ, KHÔNG IN PHÉP CHIA — và trần bề ngang của sân là MỘT SỐ ĐO RA**
    (Leader MKT chốt 03/09/2026).

    - **Phép chia rời mặt node**, chỉ còn ở khối đọc `#<ns>-cur`. Đây là ĐẢO một quyết định của
      chính Leader ngày 28/08/2026: điều khoản cũ đúng ở chỗ *phải có nhà cho mẫu số*, chỗ sai là
      chọn mặt node làm nhà — nơi rộng 206–248px và người đọc đang liếc. Ba thứ giữ cái bẫy §40
      đóng vẫn còn nguyên: chip độ phủ · nhánh `RATIO_LOW` dưới `cover_min` · khối đọc in đủ ba số.
      Phép (26) đổi bia sang khối đọc **và mọc một vế ÂM**: mặt node KHÔNG được in phép chia —
      thiếu vế đó thì gắn `divTxt` trở lại là một đòn đi lọt (nó vẫn tự khép).
    - **Cỡ chữ dòng tỉ số 11,5px → 13px** (mobile 10,5 → 12px), chip 11 → 12px khai trong `XCSS`
      (KHÔNG sửa `page.CSS` — nó dùng chung với trang tĩnh và file bảng lớp 1). Ngưỡng tương phản
      KHÔNG đổi: `_need()` chỉ hạ xuống 3,0:1 khi chữ ≥24px, nên 13px vẫn phải đạt 4,5:1.
    - **Trần bề ngang `--stage-max: 2640px`, chỉ cho `.page.xwide` của trang bổ.** Con số ĐO RA:
      `render()` chỉ canh lại cả cây khi `fitK() ≥ 0,62`, mà bậc rộng nhất (13 ô Country) là
      3.608px thế giới ⇒ cần `sb.width ≥ 2.293px`, cộng rail 206 + khe 22 + hai lề 48 ⇒ 2.617px.
      Đo lại sau khi nới: sân 1.372 → **2.544px** ở 3440, `fitK` 0,365 → 0,71.
      **KHÔNG dùng `max-width:none`** (3 node gốc giữa bãi trống 3.400px là lỗi khác) và **KHÔNG
      dùng mẹo `100vw`** (nó tính cả thanh cuộn nên đẻ cuộn ngang ở 390px).
      Bẫy kèm theo: `explore.build_and_write` từng cắt đầu trang bằng chuỗi `'<div class="page">'`
      gõ tay — thêm một class là `IndexError`. Nay mốc cắt là hằng `XB.PAGE_OPEN` và dùng
      `partition`, dừng sạch kèm câu đọc được khi mốc trôi.
    - Cổng canh: (35) `check_wide_x` — bốn điều khoản, trong đó vế **BIA ĐỐI CHỨNG** (sân ở 3440
      phải rộng hơn hẳn ở 1440) là vế giữ cho ba vế kia không thành dấu tích trống.

53. **TRANG DỰNG ĐƯỢC THEO BỘ SÂN — `--stages`** (Leader MKT chốt 03/09/2026: tách tab UA thành
    artifact riêng, và sẽ có thêm sân ARPPU + %CR_Tổng làm ở phiên khác rồi ghép lại).

    Sổ đăng ký sân ở `scripts/ua_portfolio/explore_stages.py`: **thêm một sân = thêm MỘT DÒNG**.
    `TABS` và tab mặc định sinh từ sổ; `document()` lặp trên `ctx["stages"]`; `explore_gate.stages()`
    nhận `only=` (thiếu nó thì trang một sân LUÔN ĐỎ ở (3) và (16) — cổng đúng, trang đúng, chỉ
    hợp đồng là thiếu). Tên file: đủ sổ → **không hậu tố** (bản ghép phải nằm đúng đường dẫn mọi
    link đã phát hành đang trỏ); bộ con → `-ua` / `-biz` / `-arppu` / `-cr`.

    **Phép kiểm không có bia trên trang này thì NÓI RA, không đỏ.** Trang một sân UA không có ô nào
    độ phủ < 100% và không có dòng cộng thô nào, nên (27) và (31) in một dòng ghi chú thay vì báo
    lỗi — nhưng chỉ khi **không sân nào trên trang khai** thứ chúng đo; sân nào khai mà không dựng
    được bia thì vẫn ĐỎ.

54. **SÂN LÀ DỮ LIỆU, KHÔNG PHẢI MỘT NHÁNH `if`** (04–05/09/2026).
    Lời hứa của §53 (*"thêm một sân = thêm MỘT DÒNG"*) đo lại trên chính file đang commit thì **sai
    ở CHÍN chỗ**, và chín chỗ ấy hỏng theo cùng một kiểu: sân mới lên trang, cổng vẫn in đủ số
    phép, và **nửa trang không phép nào đo**. Cấu trúc sinh ra lớp lỗi đó luôn có hình
    `if <sân này>: … else: …` — mọi sân lạ rơi vào nhánh cuối, tức nó lên trang mang tiền tố id của
    mình nhưng **kể chuyện bằng bảng khai của sân khác**. Mọi con số đều thật; chỉ là chúng thuộc
    về một sân khác.

    Bốn khoá phân vai, và **`kind` KHÔNG PHẢI `pack` viết khác**: `pack` trả lời *"đọc bộ lát
    nào"*, `kind` trả lời *"bổ theo bộ điểm đầu và bộ chiều nào"*. Sân `arppu` đọc **đúng** gói
    `uab` của sân Business (chung `pack`) nhưng có bộ điểm đầu riêng (`Số đơn` · `ARPPU`) nên nó
    khai `kind: price`. Gói lá phát **một bản mỗi `pack`**, không theo `ns`: đo trên trang ba sân —
    một bản mỗi `pack` cho 544.806 B, một bản mỗi `ns` cho 682.117 B, tức **137.311 B lặp nguyên
    xi**, và không phép nào so hai gói TRONG CÙNG một trang với nhau.

    Cổng canh: (37) `check_stage_wiring_x` — bảng sân của cổng **sinh ra** từ sổ đăng ký, mã của
    cổng và của bộ dựng khung không được chứa một `ns` nào dưới dạng chuỗi hằng, một gói lá mỗi
    `pack`, **và (d) đếm sân bằng đường NGƯỢC LẠI** — những `<section class="xpane">` mang
    `data-stage` **trên chính trang** — rồi đòi bằng số sân đếm từ sổ.
    **Vì sao (d) phải có:** ba vế (a)(b)(c) đều đi một chiều *sổ → trang*, nên chúng **teo cùng
    sổ**. Bỏ hẳn `arppu` khỏi sổ thì (a)(b)(c) im: vế "gói lá thừa" chỉ bắn được khi mỗi sân một
    `pack`, mà sân GIÁ dùng CHUNG `pack` với Business (đúng thiết kế) nên bỏ nó không để lại gói
    thừa nào, và `want_packs` teo theo. Hai đường độc lập thì bỏ một mục là **hai con số lệch**.
    Trang mẫu của `explore_selftest` cũng lặp trên sổ — thêm một sân vào sổ là trang mẫu **tự mọc**
    pane, nút tab và cửa `window.__<NS>.aggAll`; bản trước gõ cứng `uab` nên sân thứ ba lên trang
    thật mà bàn đục lỗ vẫn hai sân, nhóm A đỏ vì **BÀN thiếu** rồi `return` sớm, và **năm đòn sau
    nó không bao giờ chạy**.

    **Phép (37) từng vắng khỏi `CHECKS`** trong khi vẫn có trong `steps` của `run()` — dòng tổng
    kết in `…/37` cho một bộ đang thi hành 38 điều khoản, đúng lớp lỗi mà chính (37) sinh ra để
    chặn. Thêm một phép thì phải thêm ở **cả hai** chỗ.

55. **ORACLE THEO LOẠI ĐIỂM ĐẦU, RỒI MỚI THEO BẢNG THANG** (04–05/09/2026).
    `explore_gate.root_scale(st, root)` rẽ theo đúng thứ tự này, và thứ tự là điều khoản:

    1. **LOẠI trước** (`root_kind`, đọc `meta.fields` / `meta.derived` của GÓI). Một **tỉ số** in
       nguyên số ở mọi sân — `ARPPU 534.063 đ/đơn`, không phải `0,5 tr`. Tra thang trước rồi mới
       xét loại là mở đúng cửa mà `ARPPU_UNITS` đã đóng.
    2. **THANG sau**, từ hai bảng khai của sân: `cfg.money` (in theo TRIỆU) · `cfg.counts` (nguyên
       số) — hai bảng là phần bù của nhau trên bộ điểm đầu.
    3. **KHÔNG THUỘC BẢNG NÀO LÀ ĐỎ, kèm tên trường.** Biểu thức cũ `1e6 if root in money else 1.0`
       rơi ngầm về thang 1: cổng tự chọn hộ một thang cho một con số chưa ai khai nó đo bằng gì.
       Cái giá đo được khi làm dở việc này: **42 dòng đỏ** — `sân ua · spend · bậc cat: khối đọc in
       784.738.053 còn oracle (sum) cho 785`.
    Bước dung sai đọc từ chính cách trang in (`_SCALE_TOL`: 0,05 cho triệu-một-chữ-số-lẻ, 0,5 cho
    số nguyên), khai **một chỗ**, không gõ ở từng nơi gọi.

    **ĐƠN VỊ CŨNG THEO LOẠI** — (38f), thêm 05/09/2026. Một điểm đầu **tỉ số** phải có đơn vị của
    riêng nó trong `cfg.units`; rơi về mức lùi `*` là in đơn vị của một phép **ĐẾM** cho một phép
    **CHIA**. Rút `ARPPU_UNITS` về `{"*": "đơn"}` thì trang in `534.063 đơn`, và **cả (17) lẫn (29)
    đều mù** vì hai bộ dựng cùng đọc bảng đã teo — điểm neo không teo theo là `root_kind`.

56. **SONG SONG KHÔNG ĐƯỢC ĐỔI THỨ TỰ IN** (04/09/2026).
    Cổng và bộ đục lỗ nay chạy nhiều phép cùng lúc (`--jobs`), và đó là chỗ một lớp lỗi mới sinh
    ra: **dòng in không còn là dòng của phép đang chạy**. Hai dòng chẩn đoán của hai phép khác nhau
    dính làm một là **một dòng đọc ra nghĩa khác** — người đọc cổng lấy con số của phép này gán cho
    kết luận của phép kia, mà cả hai dòng đều thật.
    Vì vậy: mỗi phép **gom hết** phần in của mình rồi mới xả ra một lượt, và thứ tự xả theo **thứ
    tự khai** trong `CHECKS`, không theo thứ tự chạy xong. Số đo trước/sau khi song song hoá phải
    **trùng từng ký tự**; lệch một dòng là dừng, không phải "chắc do song song".

57. **KỶ LUẬT CHẠY KIỂM — dùng đúng bậc, đừng chạy bản đầy đủ sau mỗi lần sửa.**

    | Lệnh | Thời gian | Dùng khi |
    |---|---|---|
    | `explore_gate.py --period <kỳ> --no-dom` | **7–11 giây** | đang sửa bảng khai / sổ đăng ký |
    | `explore_selftest.py --period <kỳ> --fast` | **50–57 giây** | đang sửa cổng |
    | `explore_gate.py --period <kỳ>` | **110–120 giây** (đã song song) | cuối một pha |
    | `explore_selftest.py --period <kỳ>` | **1,5–3 giờ** | **chỉ MỘT lần mỗi pha**, lúc chốt |

    Hai con số đầu là KHOẢNG chứ không phải một mốc: đo 04/09 trên máy rảnh cho 7 giây và 50 giây,
    đo lại 05/09 khi máy đang chạy một lượt đục lỗ đầy đủ cho 11,3 giây và 57,2 giây. Chép một mốc
    đơn rồi thấy nó trượt là bắt đầu nghi bộ dựng chậm đi, trong khi thứ đổi chỉ là cái máy.

    Cả hai có `--jobs` (mặc định theo số lõi, trần 6; `--jobs 1` để gỡ lỗi). Đục lỗ một sân thì
    thêm `--stages arppu` cho rẻ (dựng + cổng `--fast` của riêng sân ấy: **~5 giây**).

    **NĂM NHÓM ĐẦU (E…I) SONG SONG, BỐN NHÓM SAU (J · K · L · N) KHÔNG** — và ranh giới không phải
    chuyện tốc độ mà là chuyện **DÙNG CHUNG BIẾN TOÀN CỤC**. Bốn nhóm sau đều đặt lại
    `explore_gate._ONLY` / `._STAGES` giữa chừng (đếm được: **2 · 2 · 2 · 9 lượt**); hai nhóm như
    thế chạy cùng lúc trong MỘT tiến trình thì nhóm này đọc bộ sân do nhóm kia vừa đặt, và một đòn
    đục lỗ chạy trên nền sai **không chứng minh được gì — kể cả khi nó XANH**. Năm nhóm đầu không
    đụng hai biến đó và mỗi nhóm ghi tệp tạm mang tên riêng (`canvas_goc` · `factor_goc` ·
    `scope_goc` · `ratio_goc`…) nên chúng không giẫm nhau.
    Cùng lý do ấy áp cho `punch_mod` / `punch_decl`: chúng gán tạm một thuộc tính của
    `explore_blocks` / `explore` rồi hoàn nguyên — hai đòn chồng nhau thì đòn thứ hai đọc bảng khai
    đã bị đòn thứ nhất vá, và kết quả là "cổng KHÔNG kêu" về một cái cổng chưa bao giờ được đục.


58. **MẶT NODE DỌN TAG — năm lời chốt của Leader MKT ngày 05–06/09/2026, và cái giá đo được của
    từng lời.**

    > **MỞ RA CẢ TRANG 06/09/2026** (*"làm tương tự với các report UA, ARPPU"*). Bốn lời chốt dưới
    > đây ban đầu chỉ cho sân Business; nay hai khoá `face_chips` và `pct_delta` **là MẶC ĐỊNH của
    > trang**, không còn là lời khai riêng của một sân — nó không còn là khẩu vị của một sân mà là
    > **luật của trang**, nên nó sống ở đúng một chỗ và sân thứ tư (`cr`, đang chờ) sẽ mọc ra mang
    > dải sạch mà không ai phải nhớ khai.
    > **ĐO TRƯỚC KHI MỞ RỘNG, trên trang đã dựng của kỳ 2026-07** (quét 98 bậc bổ, cả ba sân, mọi
    > điểm đầu): sân **UA** không có node *chưa quy được* nào và **0 chip ngưỡng** ở bậc thứ nhất —
    > nó gần như không đổi hình; sân **ARPPU** mất `nền quá nhỏ` (5 lượt) và `không so được` (3
    > lượt); **0 chuỗi `điểm`** ở cả hai sân, nên `pct_delta` là một phép ĐỔI LUẬT chứ không phải
    > phép đổi số ở đó (xem chú thích của `pct_delta` trong `_cfg_base` để biết vì sao: `mix` của
    > sân UA và `mere`/`cr` của sân GIÁ đều **không nằm trong bộ chỉ số tới được** của sân mình).
    > Đo lại SAU khi mở rộng, cùng 98 bậc: chip còn lại trên mặt node của cả ba sân chỉ còn họ CƠ
    > CHẾ — `chưa đo được chi phí` · `chưa đo được doanh thu` · `chưa đo được số đơn` · `chưa chấm
    > được màu`. Không một chip ngưỡng nào.
    >
    > **ĐÍNH CHÍNH 06/09/2026 — câu "0 chuỗi `điểm`" của bản đầu SAI, và cách nó sai là bài học.**
    > Phép quét 98 bậc đi theo *điểm đầu → một chiều*, nên nó **không bao giờ xuống tới bậc
    > Mix-vs-Rate** (cần ba cú bấm: `Revenue mix` → `Nhân tử` → một chiều cắt lát) — mà đó là bậc
    > DUY NHẤT còn in chữ ấy. Đo lại bằng địa chỉ trang
    > (`#t=biz&i=cr&p=remix:transfer!driver:cr!prod:MA`): **78 chuỗi `điểm`** trên `#pane-biz`.
    > **Một phép nghiệm thu không đi tới chỗ cần đo thì kết quả của nó là một lời hứa, không phải
    > một số đo** — và nó nguy hiểm hơn không đo, vì nó được ghi vào luật như bằng chứng.
    > Hai lời khai vẫn **KHÔNG bị xoá**: `FACE_CHIP_KINDS` là bộ từ vựng đầy đủ và
    > `PCT_DELTA_POINT` vẫn là một giá trị hợp lệ — sân nào cần chip ngưỡng hay cần đọc bằng ĐIỂM
    > thì khai đè. Cả hai khoá đều có phép tự kiểm lúc nạp module (`_checked_cfg`): mã lạ là DỪNG
    > SẠCH, vì một mã gõ nhầm rơi lặng lẽ về hành vi cũ ở **cả hai** bộ dựng và phép (29) vẫn thấy
    > hai chuỗi bằng nhau.

    Năm thứ dưới đây **đảo bốn điều khoản đang có hiệu lực**. Ghi cả hai đầu — luật cũ và lời chốt
    mới — vì một điều khoản bị đảo mà không ghi lại thì lượt sau có người "sửa cho đúng luật" và
    quay ngược tất cả.

    | # | Chốt | Phạm vi | Đảo điều khoản | Cài bằng |
    |---|---|---|---|---|
    | 1 | khối `Revenue scope` **bỏ dòng diễn giải** dưới mỗi mục | chỉ sân có `scopes` (Business) | — (không điều khoản nào) | `_scope_box` thôi in `.nvwhy`; `why` rời luôn bảng khai và `_load_scopes` thôi mở config lần thứ hai |
    | 2 | nhãn node chưa-quy-được của chiều `cat` thành **`no Cate`** | mọi sân đọc gói `uab` (Business + GIÁ) | §34 (nhãn nội dung tiếng Việt) | `explore.UNATTR_LABEL["cat"]` |
    | 3 | **bỏ chip NGƯỠNG khỏi mặt node** | **cả trang** (mặc định) | §26 (*"KHÔNG bỏ ba cảnh báo còn lại"*) | `DEFAULT_FACE_CHIPS` |
    | 4 | chênh của tỉ trọng đọc bằng **% tương đối** | **cả trang** (mặc định) | §26 (*"chênh của một TỈ TRỌNG là ĐIỂM"*) | `PCT_DELTA_REL` |
    | 5 | đỉnh dải `Current flow` in **điểm đầu**, không in chỉ số đang xem | **cả trang** | §22 | `L[rootOf(st)]` — xem §22 |

    **MỌI GIỚI HẠN PHẠM VI ĐI QUA MỘT LỜI KHAI, KHÔNG QUA MỘT NHÁNH `if`.** `mountStage` là **MỘT**
    hàm cho cả ba sân (không có một nhánh nào rẽ theo `ns`), và phép (37b) cấm mọi chuỗi hằng chứa
    tên sân trong MÃ của `explore_gate.py` + `explore_blocks.py`. Nên hai khoá (`face_chips` ·
    `pct_delta`) khai ở `_cfg_base`, và **mặc định của chúng LÀ luật mới** — không sân nào phải
    khai đè.
    Bản 05/09 khai đè ở `biz_cfg` với mặc định giữ hành vi cũ, và đó là bước đi ĐÚNG lúc phạm vi
    còn là một sân: nó chứng minh được rằng hai sân kia không đổi một pixel. Khi Leader mở phạm vi
    ra cả trang thì giữ ba lời khai giống hệt nhau là **ba chỗ để trôi** — nên chúng gộp về mặc
    định, và bằng chứng "hai sân kia không đổi" chuyển thành một PHÉP ĐO ghi ở đầu mục này.

    **HAI HỌ CHIP, và ranh giới là điều khoản** (`FACE_CHIP_KINDS`):
    - **NGƯỠNG** — `nopair` · `small` · `cover` · `thin` · `over` · `rcover` · `rover`. Chúng phán
      *con số này có đáng tin không*. **Cả ba sân bỏ hết** khỏi mặt node.
    - **CƠ CHẾ** — `nocost` · `norev` · `field` · `hole` · `nosale`. Chúng nói *vì sao ô này in `—`*
      hoặc *vì sao nhánh này không đi tiếp được*. **Ở LẠI**, vì bỏ chúng là để lại một dấu gạch
      không nói được gì, và vì ba phép cổng đọc chúng TRÊN DOM ((19) `hole`/`nosale` · (23f)
      `field`). Chip `sev_na` (*chưa chấm được màu*) không đi qua `face_chips` — nó là lời khai của
      chính cái MÀU, gắn cuối dải ở cả hai bộ dựng, và phép (34) đọc nó.

    **BỘ CHIP CÒN LẠI TRÊN MẶT NODE, đo trên trang đã dựng của kỳ 2026-07 (98 bậc bổ, cả ba sân):**

    | Sân | chip còn trên mặt node |
    |---|---|
    | UA | `chưa chấm được màu` ×5 |
    | Business | `chưa đo được chi phí` ×51 · `chưa đo được doanh thu` ×22 · `chưa chấm được màu` ×28 |
    | ARPPU | `chưa đo được số đơn` ×7 |

    Cả ba đều thuộc họ CƠ CHẾ, và mỗi cái là bia của một phép cổng.

    **`nopair` XẾP LẠI SANG HỌ CƠ CHẾ 06/09/2026.** Bản đầu xếp nó vào họ NGƯỠNG vì chuỗi của nó
    (*"không so được"*) đọc như một lời phán về độ tin. Đọc lại `cardNote`: nó bắn khi
    `n_pair == 0`, tức mặt node in `—` ở chỗ mức đổi — nó là **câu trả lời cho dấu gạch ấy**, không
    phải một ngưỡng. Xếp nhầm thì có ô in `—` mà dải chip **RỖNG HOÀN TOÀN**, đúng điều `— KHÁC 0%`
    cấm. Bài học chung: phân loại một chip theo **chỗ nó bắn**, đừng theo chữ của nó.

    **BẢN TĨNH TỪNG MẤT TRẮNG CẢNH BÁO ĐỘ PHỦ — vá 06/09/2026.** Khối đọc của bản Python chưa bao
    giờ mang dải chip của dòng tỉ số; nó dựa vào chip trên MẶT NODE để nói hộ. Lượt `face_chips` gỡ
    chip ngưỡng khỏi mặt node, và thế là **tắt JS (và bản artifact chết JS) không còn CHỖ NÀO nói
    mẫu số chỉ ghép được 81%** — đo trên trang đã dựng: 3 chip → **0**. Bản JS không mất vì khối
    đọc của nó vốn in đủ `note.chips`. Hai bộ dựng nói hai chuyện ở đúng chỗ phép (29) **không soi
    tới** (nó chỉ so `.xnote i` của khối đọc). Nay `_ratio_chips(S, face=False)` in đủ dải ở khối
    đọc bản tĩnh. Bài học: **gỡ một thứ khỏi mặt node thì phải hỏi ai đang dựa vào nó** — ở đây là
    một bộ dựng khác, không phải một phép cổng.

    **CÁI GIÁ CỦA (3), ĐO ĐƯỢC — ghi ra để lượt sau khỏi phải đo lại.** Sàn `min_re_vnd` 50 tr che
    ba sản phẩm của kỳ 2026-07 (MK 23,6 tr · EZ 3,0 tr · TS 2,0 tr doanh thu) in ra `Me/Re 270,73%`
    và `480,98%` — **hai con số TO NHẤT trang**, và từ lượt này chúng đứng trên mặt node **không
    kèm chữ nào** nói nền của chúng quá nhỏ. Chỗ còn nói được điều đó là **khối đọc ở tab
    Appendix**, và nó giữ nguyên dải chip đầy đủ (§29 vốn khai nó là nơi ở chính thức của mẫu số).

    **HAI MÃ LOẠI TỪNG TRÙNG NHAU, và phải tách TRƯỚC khi lọc.** `cover` dùng cho CẢ chip `phủ N%`
    của `cardNote` (độ phủ cặp ghép hai kỳ) LẪN chip `Me/Re phủ N%` của `ratioChips` (mẫu số của
    dòng tỉ số); `over` dùng cho CẢ `kênh tự báo > cửa hàng` LẪN `chi vượt doanh thu`. Một dải lọc
    theo mã sẽ **giết nhầm bia của phép (30)/(33) trong im lặng** — chip mất khỏi mặt node, trang
    vẫn in đủ số, không phép cộng nào sai. Nay hai chip của `ratioChips` mang tiền tố `r`
    (`rcover` · `rover`) ở CẢ hai bộ dựng.

    **PHÉP (30) ĐỔI NEO: từ MỘT MẢNH GIAO DIỆN sang MỘT PHÉP ĐO.** Bản cũ dò ô phủ thấp bằng chính
    chip `Me/Re phủ N%` trên mặt node, nên bỏ chip là (30) trả `[thiếu]` → **cả nhóm I của bộ đục
    lỗ tắt theo** (7 đòn), trong khi bốn điều khoản của nó vẫn còn nguyên giá trị. Nay nó đo độ phủ
    thẳng từ `explore.agg` — **cùng đường phép (33) dùng** — nên nó **mạnh lên**: vế (d) so con số
    đo được với chip của khối đọc, tức canh luôn việc trang tự khai sai độ phủ. Dung sai nới
    0,50 → **0,51** vì hai vế nay đến từ hai nguồn và chip làm tròn về số nguyên (sai khác do làm
    tròn chạm đúng 0,5); nới quá mức đó là thôi canh.
    Đòn **I3** đảo chiều theo: bản cũ LÀM RỖNG `.xchips` của bản tĩnh rồi đòi (29) kêu, mà nay dải
    ấy **rỗng sẵn** nên biểu thức không còn khớp và đòn **chết lặng**. Nay nó THÊM một chip vào bản
    tĩnh mà bản JS không in — cùng điều khoản, ngược chiều.

    **CÁI GIÁ CỦA (4), ĐO ĐƯỢC:** `dp` của dòng `Me/Re` vừa là con số in ra vừa là `dp0` mà `sevOf`
    chấm màu node chi phí, nên đổi thang là **đổi bậc sắc độ**. Đo trên 68 ô `Me/Re` đo được của kỳ
    2026-07 (gốc + bậc 1 của cả 5 chiều × 2 kỳ đối chiếu): **38 ô đổi bậc**, tất cả đều đi LÊN
    (`bad1`→`bad2/bad3`, `bad2`→`bad3`); **0 ô đổi dấu** — `+4,24 điểm` của cả danh mục nay đọc
    `+15,2%` và nhảy `bad1 → bad3`.
    **Ngưỡng 15/5 GIỮ NGUYÊN, và đó là lựa chọn có lý do**: `sevGrade` vốn viết cho một thang %
    TƯƠNG ĐỐI (`CPI Ads` của sân UA đi qua đúng nó), nên trước lượt này `Me/Re` là chỉ số DUY NHẤT
    bị chấm bằng một thước không cùng đơn vị với nó. Đổi sang `rel` là đưa nó về cùng thang với
    ngưỡng. Muốn hiệu chỉnh lại 15/5 thì phải sửa **BA chỗ cùng lúc** (`explore_page.sevGrade` ·
    `explore_blocks._sev_grade` · `explore_gate._sev_bucket`) và đó là một lượt chốt riêng.
    **CẢ CỤM MIX-VS-RATE ĐỔI THEO — Leader MKT chốt 06/09/2026.** Bản 05/09 để hai dòng
    `Cơ cấu`/`Đơn giá` ở lại ĐIỂM với lý do *"chúng là ĐÓNG GÓP vào Δ, không phải một MỨC"*. Lý do
    ấy đúng về bản chất và **sai về hệ quả**: một khi node CHA đọc bằng %, các node con đọc bằng
    điểm thì **cộng con lại không ra cha** — luật gốc của cả sân node (*Σ node con = node cha*)
    thôi đọc ra đúng trên màn hình. Đo trên trang đã dựng trước khi sửa: khối đọc in
    `PoP: −0,32 điểm` ngay cạnh câu `đổi −17,1%` — **MỘT mức đổi, HAI đơn vị, HAI con số**, đúng
    lớp lỗi §36.

    Nay `mrOne` mang thêm `base` = **mức tỉ số của node CHA ở kỳ đối chiếu**, và cả `mix` · `rate` ·
    `sum` · câu của lớp · khối đọc cùng chia cho nó. Chia cả cụm cho một hằng số DƯƠNG thì đồng
    nhất thức khép NGUYÊN — chỉ đổi thang. Đo lại: node con `−5,7% + −7,2% = −12,8%`, câu của lớp
    `−17,1% cộng lại đúng bằng −17,1%`, khối đọc `PoP: −17,1%` — **0 chuỗi `điểm`** trên `#pane-biz`.
    Nhãn hai dòng KHÔNG dài thêm (mặt node rộng 206–248px); mẫu số nói **một lần** ở câu của lớp:
    *"Ba con số ấy là ĐÓNG GÓP vào mức đổi của cả lớp, đọc trên mức nền của kỳ đối chiếu"*.

    **PHÉP (19) ĐỌC NGƯỢC VỀ ĐIỂM, KHÔNG NỚI `tol`.** `explore.mix_rate` vẫn trả ĐIỂM, nên
    `_mixrate_one` nhân con số trang in với `base/100` rồi mới so — `tol` giữ nguyên **0,006** từng
    chữ số. Nới `tol` lên 0,06 cho vừa thang mới là đổi định nghĩa phép đo để hợp thức hoá một thay
    đổi trình bày (§57 cấm), và nó nới luôn độ chặt ở mọi ca khác. `base` của cổng dựng từ hàng gộp
    của node cha, **không đọc một con số nào của trang** — nó vẫn là oracle độc lập.

    Cơ chế phân biệt vẫn là `mdtxt(f, d, ref)`: chỗ gọi có `ref` thì chia được, không có thì ở lại
    ĐIỂM. Nay **mọi** chỗ gọi trong họ Mix-vs-Rate đều truyền `ref`; ba ca rơi về điểm
    (`ref` vắng · `= 0` · `< 0`) áp cho CẢ cụm cùng lúc, nên không có ca nào cụm bị chia đôi thang.

    **NHÃN `no Cate` LAN SANG SÂN ARPPU, và không tách được bằng một dòng bảng khai.** `UNATTR_LABEL`
    chảy vào **gói lá** (`meta.unattr_label` + `meta.cats[].label`), mà sân `arppu` khai
    `pack: "uab"` — nó đọc ĐÚNG gói của sân Business. Muốn tách theo sân thì phải dời nhãn từ gói lá
    sang `cfg` per-sân + dạy JS `labelOf` đọc đè + dời oracle của phép (13) từ `X.UNATTR_LABEL` sang
    `st["cfg"]` — đổi kiến trúc, không phải sửa nhãn.

59. **CHIỀU `Prod Usage` — LOẠI CHIỀU THỨ NĂM, và là loại đầu tiên KHÔNG kết bằng một phép cộng**
    (Leader MKT chốt 13/09/2026).

    > *"bổ sung Retention D1 D7, DAU/MAU, Session/AU vào report khi decomposition, đặt tên các mục
    > này là Prod Usage"* · *"làm thành 1 dimension luôn … đôi khi xem theo thị trường mà nhìn thấy
    > các chỉ số Prod luôn thì cũng tốt"*

    **PHẠM VI: CẢ BA SÂN.** `UA_USAGE_DIMS` · `BIZ_USAGE_DIMS` · `ARPPU_USAGE_DIMS` cùng trỏ về
    một mục `USAGE_DIMS["produse"]`. Lời chốt thứ hai chính là lý do: người đang đứng ở một thị
    trường của BẤT KỲ sân nào cũng phải mở được bốn chỉ số ấy — nên nó không phải một sân thứ tư,
    cũng không phải một điểm đầu, nó là một **chiều**.

    **VÌ SAO PHẢI THÊM LOẠI THỨ NĂM — bốn loại cũ ĐỀU đòi một phép cộng khép:**

    | Loại | Phép cộng nó hứa |
    |---|---|
    | `cut` | `Σ node con = node cha` (cắt tập lát) |
    | `metric` | `Σ trường con = trường cha` (đổi trường trên cùng tập lát) |
    | `factor` | `Σ đóng góp LMDI = Δ node cha` |
    | `book` | `Σ (mix + rate) = Δ tỉ số`, đọc từ sổ thứ hai |
    | **`usage`** | **KHÔNG CÓ** — bốn tỉ số là bốn phép đo SONG SONG của cùng một ô |

    Khai nó là `metric` thì module **DỪNG lúc nạp**; khai kèm `resid: True` để né thì trang in ra
    một "phần dư" BỊA (`root − Σ parts`) — đúng thứ `METRIC_DIMS` cấm bằng chữ. Và nó **không có
    `root`**: bốn loại cũ khoá khi chỉ số đang xem không phải node cha của phép tách, còn chiều này
    mở ở MỌI node vì nó không tách con số đang xem — nó nói thêm một chuyện khác về đúng ô ấy. Điều
    kiện mở của nó vì thế là **DỮ LIỆU** (ô đang đứng có tra được một dòng của nguồn không), không
    phải chỉ số đang xem.

    **BA ĐIỀU KHOẢN CỨNG — mỗi cái là một con số đo được.** Gốc chung: bốn chỉ số này đếm **NGƯỜI
    DUY NHẤT**; một người xuất hiện ở hai nước thì nguồn đếm MỘT còn phép cộng đếm HAI, và ở đuôi
    phân bố sai số ấy nhân lên hàng chục lần.

    1. **KHÔNG CỘNG NGANG THỊ TRƯỜNG.** Đo trên 13 sản phẩm kỳ 08/2026, cộng lát rồi so với chính
       dòng tổng của nguồn: `Retention D1` lệch **+2,5%..+316%**, `Retention D7` lệch
       **+5,7%..+1.310%** (`DAU/MAU` tới +30%, `Session/AU` trong 6%).
    2. **KHÔNG CỘNG ANDROID + iOS.** Một ngày thật: Android 11,54% (đoàn hệ 470) + iOS 50,00%
       (đoàn hệ 162) cho 21,46%, trong khi dòng `App` của CHÍNH nguồn ngày đó là 12,03% — lệch
       **+78%**, ở một ngày mà `New User1` cộng khớp TỪNG NGƯỜI (470 + 162 = 632). Node không cắt
       theo nền tảng vì vậy đọc thẳng dòng `App` của nguồn (`usage.app`), không cộng hai nền tảng.
    3. **CỘNG NGANG SẢN PHẨM LÀ NGOẠI LỆ DUY NHẤT — và nó được KHAI, không giấu.** Nguồn không có
       và không thể có một dòng "cả danh mục": hai app là hai tập người dùng khác nhau. Node nhóm
       ngôn ngữ / nhóm team / cả danh mục vì thế là **TRUNG BÌNH CÓ TRỌNG SỐ** — `w_new` cho
       `r1`/`r7` · `w_dau` cho `sessau` · `daumau = Σw_dau / Σw_mau` — và node như vậy phải dùng
       câu `usage_class_multi` (nói ra phép trung bình và kể tên trọng số), **KHÔNG** dùng
       `usage_class`.

    **KỲ ĐỐI CHIẾU CỦA RIÊNG CHIỀU NÀY LÀ THÁNG DƯƠNG LỊCH — hệ quả bắt buộc của ba điều khoản
    trên, không phải một lựa chọn.** Trang so `PoP` bằng ĐÚNG SỐ NGÀY liền trước (kỳ 31 ngày →
    31/05–30/06), mà nguồn chỉ tính được tỉ lệ cho một THÁNG TRỌN. Dựng số cho một cửa sổ lệch ngày
    đòi cộng các dòng ngày lại — đúng phép cộng vừa bị cấm, và cộng theo ngày còn tệ hơn vì **mẫu
    số thật KHÔNG có trong file**: suy ngược phân số (`Fraction(...).limit_denominator`) trên một ô
    thật kỳ 08/2026 cho mẫu số của `R7 Rate1` là **2** trong khi `New User1` của đúng ô ấy là
    **162** — nguồn đếm đoàn hệ theo một định nghĩa riêng mà nó không phơi ra cột nào.
    Vậy nên `cur` = tháng dương lịch của kỳ (kỳ phải **PHỦ TRỌN** tháng ấy) · `pop` = tháng liền
    trước · `yoy` = cùng tháng năm trước. Kỳ lệch ngày thì chiều **KHOÁ** kèm `usage_month` — thà
    khoá còn hơn in một con số không đối chiếu được với đâu. **Trang phải nói ra**
    (`usage.why_period` ở khối đọc, `{pop} · {yoy}` trong `USAGE_CLASS`/`USAGE_CLASS_MULTI`): hai
    kỳ đối chiếu của chiều này KHÔNG được trộn với hai kỳ của phần còn lại trên trang.

    **ĐÍNH CHÍNH 13/09/2026 — CON SỐ MANG ĐI HỎI LEADER LÀ CON SỐ SAI.** Lúc hỏi, biên độ đưa ra là
    *"+0,6%..+2,4%, sản phẩm nhỏ tới +59%"* và Leader chọn phương án *"gộp một phần thì đánh dấu
    ≈"* — một quyết định hợp lý **cho đúng con số ấy**. Đo lại bằng đúng mẫu số của nguồn (thay vì
    một mẫu số tự chọn) thì biên độ thật là **+2,5%..+1.310%**; ở biên độ đó một dấu `≈` là mời
    người đọc tin một con số sai gấp mười bốn lần, nên chỗ ấy chuyển sang `—` kèm lý do
    `usage_mkt`. **Phần Leader chốt mà VẪN GIỮ NGUYÊN:** *"node phủ đủ thị trường thì lấy thẳng
    dòng tổng của Power BI"* — đó chính là dòng `Total` (`usage.total`); nó **không** phải một giá
    trị của chiều `mkt` nên không bao giờ mọc thành node, nó là câu trả lời cho *"cả danh mục thì
    bao nhiêu"*. Bài học chung: **một lựa chọn của Leader chỉ đúng bằng con số mang đi hỏi** — đo
    lại thấy số đổi bậc thì phải quay lại nói, đừng giữ quyết định cũ vì "Leader đã chốt rồi".

    **HAI RỔ `Other` / `OtherCore`, VÀ KHÔNG RỔ NÀO SUY RA ĐƯỢC TỪ RỔ KIA.** `Other` không phải một
    khái niệm chung: nó là *"phần còn lại CỦA MỘT BỘ MÃ"*, nên mỗi bộ mã có một rổ khác. Trang có
    HAI bộ — gói lá sân UA đi theo **15 mã** (view `product_perf` của `config/markets.json`), gói
    `uab` (Business + GIÁ) đi theo **11 mã** (view `core`) — lệch nhau đúng bốn mã **IN · MM · MX ·
    PH**, cộng lại **5,71%** lượt cài của kỳ, riêng IN **2,63%** (lớn hơn TH 2,28%); bỏ chúng không
    phải chuyện làm tròn. Đường cộng từ rổ này sang rổ kia bị cấm bởi đúng điều khoản 1, nên **rổ
    nào cần thì CHÍNH nguồn phải tính rổ đó**: bộ kéo hỏi hai lần bằng lọc LOẠI TRỪ hai bộ mã rồi
    ghi ra hai dòng. `{15 mã + Other}` là một bộ ĐỦ VÀ KHÔNG GIAO NHAU; `{11 mã + OtherCore}` là
    một bộ ĐỦ VÀ KHÔNG GIAO NHAU KHÁC — trộn hai bộ là đếm hai lần. `usage_block` vì thế khớp bộ mã
    của gói với `_buckets` rồi mới đổi tên dòng rổ sang `Other` cho khớp từ vựng của gói; **không
    bộ nào khớp thì node `Other` của gói KHÔNG CÓ SỐ**, và đó là câu trả lời đúng chứ không phải
    một thiếu sót.

    **THUẬT TOÁN TRA Ô PHẢI GIỐNG HỆT NHAU Ở HAI BỘ DỰNG** — bản JS và bản Python, vì phép (29) so
    **toàn bộ chữ nhìn thấy được** của mặt node (bẫy 5 của handoff):
    **B1** `cfg.usage_dims` rỗng HOẶC `meta.usage` vắng → KHOÁ `usage_none`.
    **B2** `plat` = `filters.plat` nếu có, không thì `usage.app`; `plat` ngoài `usage.plats` (Web ·
    NA · mã dành riêng) → KHOÁ `usage_plat`.
    **B3** có `filters.mkt` → chính mã đó, mà mã đó là rổ của BỘ LỌC (`meta.other_code`) hoặc mã
    chưa-quy-được (`meta.unattr_code`) → KHOÁ `usage_mkt`; KHÔNG có `filters.mkt` → chỉ được dùng
    `usage.total` khi bộ lọc thị trường còn **TICK ĐỦ**, thiếu một ô tick là KHOÁ `usage_mkt`.
    **B4** `prods` = tập mã sản phẩm của các lát qua được `filters` (dùng đúng hàm lọc sẵn có);
    `cells` = những `usage.cells["<prod>|<plat>|<mkt>"]` có thật, rỗng → KHOÁ `usage_gap`.
    **B5** bốn giá trị theo `usage.order`: metric thì `Σ(v×w)/Σw`, derived thì `Σa/Σb`; thiếu cả
    hai vế ở một kỳ → `null` (in `—`), **KHÔNG quy về 0**.
    **B6** `multi` = số sản phẩm > 1 → chọn `usage_class_multi`.

    **NODE CON LÀ LÁ, và `share:null`.** Đúng **BỐN** node theo `usage.order` — `r1 · r7 · daumau ·
    sessau`; thứ tự này là lời chốt của Leader nên nó đọc từ tầng số (`explore.USAGE_ORDER`) và
    **không gõ lại** ở bảng khai giao diện: gõ lần thứ hai là mở đúng cửa cho hai bộ dựng in hai
    thứ tự khác nhau. Mỗi node `leaf:true` kèm `usage_leaf_why` — *"bổ Retention D1 theo Country"*
    chính là đi bậc Country rồi mở lại chiều này ở node ấy, một đường đã có, nên để cú bấm im lặng
    không làm gì là đúng lỗi §44. `share:null` vì **không có tỉ trọng nào để khoe**: bốn con số
    không chia nhau một cái tổng. Mức đổi đọc theo luật chung của trang — `pct` đi qua
    `cfg.pct_delta` (mặc định `rel`, §58) · `num` đọc bằng % tương đối.
    Đơn vị khai ở `USAGE_UNITS` (`%` · `phiên/AU`) và **thiếu một cái là DỪNG lúc nạp** — cùng điều
    khoản (38f) của §55: rơi về mức lùi `*` là in đơn vị của một phép ĐẾM cho một phép CHIA.

    **CHẶNG SỐ ĐỨNG Ở BỘ TUẦN, VÀ NÓ ĐƯỢC PHÉP TRƯỢT.** `scripts/ua_weekly/build_usage.py` là nơi
    DUY NHẤT chạm kho thô `Product Performance Metrics` — luật §1: trang bổ **không có đường ống
    dữ liệu riêng** — và nó ghi `usage_slices.json` đứng cạnh bốn file lát kia. Chặng nằm trong
    `run.SOFT_STAGES`: kỳ không phủ trọn một tháng thì nó trả mã lỗi mà **bộ tuần vẫn chạy tiếp**;
    thiếu file lát thì `data.load_slices` trả `None`, `meta.usage` vắng, chiều khoá kèm lý do, và
    **không một byte nào của phần còn lại đổi**. Sáu cổng của chặng chạy TRƯỚC khi ghi, lệch là
    dừng sạch: kỳ phủ trọn tháng · đủ độ cắt (3 nền tảng × rổ/tổng) cho mỗi sản phẩm · mọi mã kéo
    lẻ đã khai đều có mặt · dòng `App` **nằm giữa** Android và iOS ở mọi ô có cả hai · `DAU/MAU1` =
    `DAU1/MAU1` trong 1e-9 (cột `daumau` **không được lưu** — dựng lại khít thì lưu thêm là nói
    cùng một sự thật hai lần, đúng cửa §36) · trần gói 160 KB.

    **PHÉP (39) VÀ NHÓM `P` — thêm 15/09/2026, và lý do chúng phải có là một CON SỐ.** Lượt
    13/09 đưa trọn một LOẠI CHIỀU THỨ NĂM lên cả ba sân rồi chạy cổng: **38/38 sạch**. Không một
    phép nào trong ba mươi tám phép cũ hỏi câu *"bốn con số ấy có phải là dòng của nguồn không"* —
    vì mọi phép của bộ này đều neo vào một PHÉP CỘNG (`Σ node con = node cha` · `Σ đóng góp = Δ` ·
    `Σ (mix + rate) = Δ tỉ số`), mà chiều này là loại đầu tiên **không kết bằng một phép cộng
    nào**. Nửa trang không phép nào đo là đúng lớp vùng mù §54, nên nó phải có cổng riêng.

    **(39) `check_usage_dim_x` — bốn điều khoản, chạy trên CẢ BA SÂN:**
    - **(a)** thứ tự bốn node đọc trên trang phải **y hệt `explore.USAGE_ORDER`** — đó là lời chốt
      của Leader, và nó chỉ được khai MỘT chỗ (§59: bảng khai giao diện không gõ lại);
    - **(b)** con số trang in phải bằng `explore.usage_pick` ở dung sai tương đối **1e-9**, trên
      **5 bộ lọc thăm dò × 3 sân** (đo 15/09/2026: **60 ô × chỉ số**). `usage_pick` là bản Python
      của đúng thuật toán B1–B6, chạy thẳng trên `meta.usage` — **hai cài đặt độc lập của cùng một
      luật**, không phải một hàm so với chính nó;
    - **(c)** hai ca khoá **kiểm riêng từng câu**: `plat:Web` phải trả `usage_plat` · `mkt` là rổ
      của bộ lọc phải trả `usage_mkt`. Gộp hai lý do làm một là bảo người đọc đi tìm một node không
      tồn tại (§49), nên chúng được kiểm bằng **chuỗi đã khai**, không bằng phép "có chữ nào đó";
    - **(d)** đúng **bốn** node lá, **không** dòng `.xr` nào, **không** chip nào — ba dấu hiệu của
      việc chiều này đã trượt về khuôn của một chiều cắt lát.

    **NHÓM `P` — sáu đòn, BA CỬA VÀO KHÁC NHAU.** Ba đòn đầu đục **bảng khai cấp module** và đòi
    `_assert_usage_decl` dừng sạch (`metrics` rỗng · thiếu một đơn vị · gộp hai lý do khoá); ba đòn
    sau đục **GÓI** rồi đòi (39) đỏ (đảo `order` · bẻ 3% một ô của `usage.cells` · gỡ chiều khỏi
    bảng khai của một sân). Ba đòn đầu **chạy cả ở `--fast`** — cùng lý do với nhóm M: *bảng khai
    teo đi* là dạng hỏng IM LẶNG nhất của bộ này, vì hai bộ dựng teo cùng nhau nên phép so byte
    (17) vẫn thấy hai chuỗi bằng nhau.

    **CHIỀU NÀY LÀM TẮT BA ĐIỀU KHOẢN NGÕ CỤT CỦA PHÉP (25) — bắt được 15/09/2026, và chỉ bắt
    được bằng bộ đục lỗ ĐẦY ĐỦ.** `Prod Usage` mở ở MỌI node có dữ liệu, nên bổ hết mọi chiều cắt
    lát xong thì **vẫn còn một chiều mở được** và trạng thái *"hết chiều để bổ"* không còn tồn tại
    trên đường bổ mặc định. Đo trên trang thật kỳ 2026-07: **cả sáu tổ hợp** (3 sân × 2 khổ máy)
    in *"bổ hết 4 bậc mà vẫn còn chiều mở được — CHƯA THỬ ĐƯỢC"*, và **ba đòn của nhóm `G`**
    (`ngõ cụt câm` · `ba khối chữ nói sai` · `xoá NODIM_PICK`) **thôi đỏ**. Đúng lớp *"phép đục lỗ
    NGHỈ VIỆC TRONG IM LẶNG"* của §41: đòn còn đó, chữ còn đó, chỉ là nó thôi phá cái nó định phá.

    **TRANG KHÔNG SAI** — còn một chiều mở được thì nói *"hết chiều"* mới là nói dối. Thứ sai là
    phép kiểm đi theo một đường không còn ngõ cụt. Ngõ cụt THẬT vẫn còn và nó có địa chỉ rõ: node
    nào `Prod Usage` **cũng khoá** thì hết sạch chiều. Nên `_deadend_kid` hỏi CỬA SỐ THÔ
    `window.__<NS>.usage` xem đứa con nào không tra được dòng nào rồi đi vào đúng đứa đó; không
    đứa nào như vậy thì cổng in *"CHƯA THỬ ĐƯỢC"*, **không đỏ oan** (§53). Sau khi sửa: sân `uab`
    và `uap` chạm ngõ cụt thật ở **cả hai khổ máy**, sân `uax` thì không có đứa con nào khoá nên
    nó vẫn nói ra là chưa thử được.

    **BẬC CUỐI PHẢI ĐỌC TỪ TRANG, KHÔNG SUY TỪ `len(cuts)`.** Bản vá đầu lấy `len(path) + 1 >=
    len(cuts)` làm mốc "bậc cuối" và **nhánh mới không bao giờ chạy**: đường bổ dừng ở bậc **4**
    trong khi `cuts` có **5** chiều, vì một chiều chỉ còn MỘT giá trị ở nhánh ấy thì nó tự khoá
    (§47). Mốc đúng là *"không còn chiều cắt lát nào mở được ngoài chiều đang chọn"*, đọc từ chính
    `BIZ_JS`.

    **BÀI HỌC VỀ KỶ LUẬT CHẠY (§57):** lượt 13/09 nghiệm thu bằng `--fast` (60/60) và **bản nhanh
    không chạy nhóm `G`**, nên ba đòn tắt đi im lặng suốt hai ngày trong khi cổng vẫn in `38/38
    sạch`. Bản đầy đủ **1,5–3 giờ** là cái giá của việc biết điều đó — chạy nó đúng MỘT lần mỗi
    pha là bắt buộc, không phải một tuỳ chọn cho lúc rảnh.

    **`_assert_usage_decl` LÀ PHÉP THỨ SÁU CHẠY LÚC NẠP MODULE** (cạnh `_assert_dim_home` ·
    `_assert_pkg_why` · `_assert_gap_chip`/`_checked_cfg` · `_assert_book_mark` ·
    `_assert_pkg_scope`). Ba điều khoản: mỗi chỉ số có **nhãn** và **đơn vị** · năm lý do khoá
    **khác nhau đôi một và không rỗng** · hai mẫu câu của lớp còn **đủ chỗ điền**.
    **Nó phải gọi SAU khi `USAGE_UNITS` được khai, không gọi cạnh `_assert_dim_home`** — đặt cạnh
    nhau thì module `NameError` ngay lúc nạp vì bảng đơn vị nằm dưới đó ~500 dòng. Cùng khuôn với
    `_assert_pkg_why`, và đó là lý do nó đứng ngay trước `def cfg`.

## Mười ba bẫy đã trả giá

- **`sys.path` chèn lên đầu làm nạp sai module.** Bộ tuần có module trùng tên (`common`, `render`,
  `run`, `gate`, `selftest`) → `common.py` phải **append** đường dẫn bộ tuần, không insert. Chèn lên
  đầu thì `import render` của bộ này nạp `render` của bộ tuần, và lỗi chỉ hiện ra tuỳ thứ tự import
  của file gọi.
- **Số giả định phải sống ngoài code**: `Portfolio/Reports/Visual/_mock/market-intel_<kỳ>.json`. Có
  số thật thì **xoá file rồi chạy lại**. Không có phép so kỳ nào tính trên số giả định.
- **Nhãn tiếng Việt cần font có dấu.** Display là `Newsreader`; `Zen Old Mincho` không có glyph dấu
  tiếng Việt nên dấu bị rời ra và lệch chỗ ("Vị thê ́ trong ngách") — chỉ thấy khi SOI ẢNH, cổng
  code không bắt được.
- **Spine của báo cáo LÀM MẤT TIỀN một cách im lặng.** `ov_slices` chỉ giữ chi ở lát có SỐ CỬA HÀNG;
  chỗ nào cửa hàng chưa phát hành số thì tiền đã chi ở đó biến khỏi mọi chỉ số, kể cả "chi mỗi user"
  (đo tháng 7/2026: 507,7 triệu VND = 39% tổng chi, toàn bộ ở iOS). `data.unpaired_spend` tính phần
  đó từ spine paid — nguồn ĐỘC LẬP — và cổng đòi trang phải in ra con số. Đừng bỏ dòng công bố đó.
- **Đếm chữ "0" trong trang không phải cách kiểm trống-khác-0**: nhiều ô 0 là số thật (thị trường
  không chi đồng nào). Bất biến đúng nằm ở tầng số: không lát nào đo được thì hàng gộp **vắng khoá**
  để bộ dựng in "—".
- **`Organic User` KHÔNG bất biến khi đổi cách gộp thị trường.** Nó là *số dư*, nên tách rổ `Other`
  thành từng nước làm lộ ra phần dư âm trước đó bị trừ ngầm (23/08/2026: +94 user trên 408.674, do
  lát `TS·Android·DE` có kênh tự báo 234 so với cửa hàng 140). Total User, Paid User và Spend thì
  bất biến — đối soát cả bốn, và **nói ra** phần lệch chứ đừng làm tròn cho khớp.
- **Hiệu ứng hiện dần từng làm trang trắng khi tắt JS.** `.reveal{opacity:0}` vô điều kiện + chỉ JS
  bật lại = bản tĩnh không đọc được. Phải là `html.js .reveal{…}` cộng `classList.add('js')` ở câu
  đầu của JS; `gate.check_dom_nojs` canh chỗ này.
- **Luật ẩn có thể THẮNG luật hiện vì độ ưu tiên.** `html.js .reveal{opacity:0}` (0,2,1) đè
  `.reveal.in{opacity:1}` (0,2,0) → JS gắn đúng class `in` mà nội dung vẫn trong suốt, cả trang chỉ
  đọc được phần đầu (24/08/2026). Cặp ẩn/hiện phải **cùng mức**: `html.js .reveal.in{…}`. Cổng code
  không bắt được chuyện này — chỉ phép đo `opacity` trên trình duyệt sau khi cuộn mới thấy.
- **Đếm chương "có mặt" không phải đếm chương "hiện ra".** Chương của tab khác và của category chưa
  chọn nằm trong khối `hidden` nên không bao giờ vào tầm nhìn; phép đo phải lọc `offsetParent !==
  null` rồi mới so `opacity`, và phải **cuộn hết trang** trước khi đếm (hiệu ứng hiện dần bật theo
  tầm nhìn).
- **Apple CHẶN NHỊP thật ở endpoint báo cáo tuỳ biến** (thị phần hiển thị): lượt kéo 25/08/2026
  ăn 15 lần HTTP 429, và bản cũ nuốt lỗi rồi **ghi CSV rỗng mà vẫn thoát 0** — thị phần của ba nhóm
  biến mất im lặng. Đã đo: xoá bớt báo cáo cũ KHÔNG giải toả (endpoint DELETE trả 404), nên đây là
  hạn mức theo giờ chứ không phải trần số báo cáo đang lưu. Ba việc phải giữ: client chờ theo thang
  **phút** rồi thử lại · stage in ra số chunk hỏng · và **kéo MỘT bản gộp cho cả danh mục** rồi để
  `read_window_super` lọc theo `app_code` (2 lượt tạo báo cáo mỗi cửa sổ thay vì 10).
- **Apple từ chối CẢ chunk vì một mã nước** (`INVALID_CONDITION_INPUT ... values: TR`) — bỏ đúng mã
  đó rồi chạy lại chunk, đừng để mất cả nhóm vì một mã nước.
- **Tên kênh trong lát là TÊN NGƯỜI ĐỌC** ("Apple Search Ads"), không phải mã ngắn. So chuỗi `asa`
  với `apple search ads` ra 0 → trang ghi "nhóm tiếng Đức không chi ASA trong kỳ" trong khi nhóm
  này có chi. Bảng tra ở `data.CHANNEL_ALIASES`.
- **Trần 18 mã màu của `visual_lint` đã kín** (trang đang dùng đúng 18 hex, 3 hue). Thêm màu = phải
  **thay** một màu. Kẻ sọc và hover dùng `color-mix` nên không tốn mã màu nào.
- **CHE BIẾN trong vòng lặp làm hàm chỉ cộng đúng phần tử đầu.** `channel_spend` dùng `want` cho tập
  sản phẩm rồi **gán đè cùng tên biến** bằng bảng alias kênh ở trong vòng lặp; từ lát thứ hai, phép
  so mã sản phẩm với chuỗi tên kênh luôn sai nên hàm `continue` sạch. Hậu quả: chi ASA của **cả danh
  mục** in ra **2.370,5 USD** — đúng bằng số của nhóm đầu tiên — trong khi số thật là **27.179,5**,
  và **cả bốn kênh** đều sai theo cùng một cách. Bất biến bắt được nó: `ALL == Σ nhóm`. Hai biến hai
  việc thì hai tên, và mọi số "tổng" phải có một phép cộng đối chiếu.
- **Regex bị GHI XUỐNG ĐĨA với ký tự điều khiển thật.** Ba biểu thức của `visual_lint.check_prose`
  chứa `0x08` và `0x01` ở đúng chỗ lẽ ra là `\b` và `\1` — chuỗi được viết qua một tầng escape thừa
  nên `\b` thành backspace, `\1` thành `SOH`. `re.findall` không khớp gì, phép **P1 (đoạn văn dài)
  im lặng suốt** trong khi luật §13 tin rằng nó đang canh. Terminal in `0x08` là backspace nên mắt
  thường **không thấy**. Cách bắt: đọc file dạng **bytes** và soi ký tự điều khiển, đừng đọc bằng
  mắt qua terminal. Cùng họ với nó: phép kiểm **không bao giờ khớp** nhìn giống hệt phép kiểm
  **luôn xanh** — đó là lý do mỗi phép kiểm phải có **phép đục lỗ** và các luật quan trọng phải có
  thêm **phép DƯƠNG** chứng minh nó thật sự chạy.
- **Phép DƯƠNG khai SAI HẠT thì nó cũng chỉ là một phép kiểm im lặng — chỉ im lặng chậm hơn.** Phép
  dương "nhãn tầng 3 có bật" (25/08/2026) đo theo **NGĂN × nền tảng**: nhãn phải bật ở ngăn không có
  bản ghi mang mã sản phẩm của mình, và **không** bật ở ngăn có. Nhưng nhãn "chưa quy được" là nhãn
  của **Ô** (nền tảng × thị trường), không phải của ngăn. Hai vế đó cùng đúng lúc viết chỉ vì hình
  dạng dữ liệu: sổ bản ghi **tầng 1** của kỳ 07/2026 khi ấy có **đúng một mã** (`MA`), nên ngăn nào
  có bản ghi thì có ở mọi thị trường. Từ `e030e343` sổ thêm `HA MJ MTK TG TS`, ngăn có bản ghi ở
  thị trường này mà không có ở thị trường kia thành thường, và **6/9 ô** tầng 3 bị đếm thành
  "lọt" (`ZH/Android` PH trống cạnh TH có `HA` · `KO/Android` Other·IN·MX trống cạnh VN có `MTK` ·
  `MULTI/Android` Other·MM trống cạnh US·JP·DE có `TS`) — **trang đúng, phép kiểm sai**. Cách vá
  đúng là **thay bằng phép chặt hơn**, không phải nới `leak == 0`: cổng **(20)** `check_tier3_cells`
  hỏi từng ô hai câu (ô mang nhãn "chưa quy được" thì không được đồng thời mang nhãn "có bản ghi";
  và sổ của kỳ phải thật sự không có bản ghi tầng 1 nào khớp ô đó thuộc sản phẩm có mặt trong ô),
  còn phép dương chỉ giữ đúng phần cổng không nói được — **kỳ này có ca để soi hay không**. Bài học
  chung: viết phép kiểm thì hỏi "hạt của luật này là gì", và **hạt của phép kiểm phải bằng hạt của
  luật**; hạt to hơn thì phép kiểm đúng nhờ dữ liệu chứ không nhờ luật, và nó sẽ đỏ (hoặc tệ hơn:
  xanh sai) ngay lượt dữ liệu đổi hình dạng.
  **BA ĐƯỜNG ĐỤC, KHÔNG PHẢI MỘT** (`selftest.py` nhóm E, ba đòn `(20)`): chèn nhãn tầng 3 vào ô
  đang có nhãn "có bản ghi" (vế HTML bắt) · **thay** nhãn tầng 1 bằng tầng 3 trong cùng ô (vế HTML
  im lặng, chỉ vế đối soát SỔ bắt được — đây đúng điểm mù của phép cũ) · và **đục vào SỔ chứ không
  vào TRANG**: thêm một bản ghi khớp đúng một ô đang mang nhãn, tức dựng lại đúng chiều mà lỗi thật
  đã đi (trang giữ nguyên, sổ lớn lên). Ba cửa cho ba dạng hỏng; đục một cửa rồi kết luận cổng còn
  răng là lặp lại đúng cái sai vừa vá.
- **Đổi số chương làm LỆCH NEO của cổng, và cổng lệch neo thì im lặng.** Sau khi đổi cấu trúc,
  `gate.ASA_CHAP` vẫn trỏ chương cũ: `_chapter_html` **vẫn tìm thấy** chương đó (nó tồn tại, chỉ
  khác nội dung) nên không ném lỗi, nhưng `ASA_TITLE not in seg` ở cả 6 ngăn → `check_no_borrow`
  thành **no-op**; tệ hơn, chương mang số cũ giờ là bảng khác và **có `<tbody>`**, nên cổng so nhầm
  bảng đó dưới nhãn "bảng từ khoá". Đổi chương thì phải sửa **mọi neo** trong `gate.py` và
  `selftest.py`, và tách bước đổi-neo khỏi bước đổi-luật để phân biệt "vỡ vì neo" với "vỡ vì luật".

## Nghiệm thu trước khi giao

```bash
python scripts/ua_portfolio/run.py --period <kỳ> --artifact                   # [5] cổng ba tầng phải xanh
python scripts/ua_portfolio/selftest.py --period <kỳ>                         # 82/82
python scripts/ua_portfolio/run.py --period <kỳ> --interactive --artifact     # trang bổ + cổng 39/39
python scripts/ua_portfolio/run.py --period <kỳ> --interactive --artifact --stages biz     # trang một sân
python scripts/ua_portfolio/run.py --period <kỳ> --interactive --artifact --stages ua      # (đủ bốn bộ sân)
python scripts/ua_portfolio/run.py --period <kỳ> --interactive --artifact --stages arppu
python scripts/ua_portfolio/explore_selftest.py --period <kỳ>                 # 219/219 — MỘT lần mỗi pha
python scripts/visual_lint.py --html Portfolio/Reports/Visual/all_visual_ua_<YYYYMM>_portfolio_<kỳ>.html --shots <dir>
python scripts/visual_lint.py --html Portfolio/Reports/Visual/all_visual_ua_<YYYYMM>_portfolio-explore_<kỳ>.html --shots <dir>
```

`visual_lint` 0 FAIL **cả hai trang** rồi **soi lát ảnh** ở 1440 và 390, đủ ba tab × ít nhất hai
nhóm ngôn ngữ, và ít nhất **ba đường bổ** của trang tương tác — lỗi thị giác (dấu tiếng Việt rời,
nhãn chồng nhau, hàng cao vọt vì ô xuống dòng) chỉ hiện ra ở đó.

> Chạy `visual_lint` trên **file artifact** sẽ báo `[FAIL] G10 lang` — đó là **đúng**, không phải lỗi:
> file artifact là một **mảnh trang** (bắt đầu bằng `<title>`), phần `<!doctype html><html lang="vi">`
> do nơi phát hành bọc vào lúc đăng. Cổng đúng cho bản artifact là `gate.check_artifact` /
> `explore_gate.check_artifact_x` — chúng **mở bản artifact trong trình duyệt** và đòi 0 lỗi JS.
