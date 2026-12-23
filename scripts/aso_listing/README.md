# `aso_listing/` — bộ dựng ảnh cửa hàng, chạy lần nào cũng như lần nào

> Một lệnh ra trọn bộ ảnh cho **mọi gian hàng sản phẩm có**. Người chỉ duyệt ở bước cuối.

```bash
python scripts/aso_listing/brief.py --list-screens th --product MA          # có màn nào
python scripts/aso_listing/brief.py --new 2026-09-th --product MA --locale th --audience mature
# điền headline/subcaption vào brief.json rồi:
python scripts/aso_listing/run.py --job 2026-09-th --product MA
```

Brief muốn thứ tự khác thì khai thẳng dãy, đừng đổi tên tài sản:

```bash
python scripts/aso_listing/brief.py --new 2026-09-th --product MA --locale th   --order jlpt,dictionary-search,kanji-lookup,camera-ocr,notebook-flashcard
```

---

## Vì sao có bộ này

Ngày 23/08/2026, cùng một yêu cầu "dựng bộ ảnh cửa hàng cho sản phẩm này" chạy hai lượt ra **hai kết quả khác nhau**: khác ngôn ngữ, khác bộ ảnh giao diện, một lượt chỉ ra một gian hàng, một lượt bỏ luôn bước trình người duyệt. Công cụ không hỏng — cái thiếu là **hợp đồng**. Sáu quyết định quan trọng nằm trong đầu người chạy chứ không nằm trong khai báo, nên mỗi lượt một kiểu.

Hậu quả nặng nhất: lượt đầu bốc phải bộ ảnh giao diện cũ của một ngôn ngữ chưa chuyển đổi — kéo theo **banner quảng cáo của hãng khác** và **tên thật, ảnh đại diện thật của người dùng** vào ảnh sắp đưa lên cửa hàng. Không cổng máy nào thấy, vì cổng chỉ soi kích thước, định dạng và kênh màu.

Bộ này biến từng quyết định đó thành một luật suy ra được.

## Ranh giới: cái gì khoá, cái gì điền

| | Ở đâu | Ai đổi |
|---|---|---|
| **Cấu trúc** — thứ tự vai trò, gian hàng nào, kích thước nào, cách chọn ảnh, cách chọn nền, các cổng kiểm | `config/aso_listing.json` + `scripts/aso_listing/*.py` | Đổi = đổi hợp đồng, phải có lý do |
| **Nội dung** — chữ trên ảnh, ngôn ngữ, nhóm người xem | `products/<MÃ>/Reports/ASO/_jobs/<lượt>/brief.json` | Mỗi lượt điền mới |

## Sáu thứ tự suy ra, không ai chọn tay

| Quyết định | Suy từ đâu |
|---|---|
| Gian hàng nào | Cổng ô năng lực (`product_readiness.py --cells --for store_presence`) → sản phẩm **có mặt** trên gian hàng nào thì dựng gian hàng đó. Chỉ Android thì không sinh ảnh Apple. Cố ý hỏi bằng `store_presence` (đã KHAI định danh) chứ không bằng `aso` (đã có SỐ): dựng ảnh không đọc số nào, nên app có mặt thật mà chưa kéo được analytics vẫn phải dựng được |
| Thiết bị & kích thước | `store-spec.json` của skill `designer-aso` |
| Ngôn ngữ | Một trường bắt buộc trong brief |
| **Thứ tự & tập màn hình** | **Sổ (`brief.json`)** — dãy `frames` là dãy sẽ dựng. Khai lúc tạo sổ bằng `--order`, hoặc sửa `app_image` từng khung sau |
| Ảnh giao diện từng khung | Sổ ghim tên file/tên màn. Sổ không khai gì → lùi về **tiền tố thứ tự**: khung 03 lấy file bắt đầu bằng `03-` trong `app-ui/<ngôn ngữ>/` |
| Số khung | **Số khung trong sổ.** Không khai `--order` thì sổ sinh ra theo chuỗi liên tục từ 01 mà ngôn ngữ đó có; đứt ở đâu dừng ở đó |
| Bộ nền | Nhóm người xem trong brief → danh sách ưu tiên trong hợp đồng ∩ bộ có thật trong `brand.json` |

**Không dồn ảnh, không bịa khung.** Ngôn ngữ chỉ có ảnh tới khung 07 thì bộ mặc định là 7 khung, và lượt nào cũng 7 khung. Trước đây gặp thiếu là người chạy tự đẩy ảnh khung 7 lên vị trí khung 8 — đúng chỗ sinh ra "hai lượt hai kết quả".

**Và cũng không cắt bớt sổ.** Sổ khai 8 khung mà ngôn ngữ chỉ có 7 ảnh thì **DỪNG và nói thiếu khung nào** — trước đây kế hoạch lặng lẽ cắt còn 7 và không ai được báo. Cắt im lặng chính là "không làm đúng brief".

## Năm chặng, người chỉ duyệt ở chặng cuối

```
1. brand    giải bộ nhận diện của sản phẩm         -> brand.json
2. plan     suy toàn bộ kế hoạch từ khai báo       -> plan.json (+ vân tay)
3. build    dựng ảnh cho mọi gian hàng             -> out/*.png, build.json
4. gate     mười bốn tầng kiểm                     -> gate.json | GATE-FAILED.md
5. gallery  một trang duyệt gom tất cả             -> review.html
```

Bốn chặng đầu **không hỏi gì cả**. Hiện vật duy nhất người cần mở là `review.html`.

## Mười hai tầng cổng

| | Bắt cái gì |
|---|---|
| **G1** | Mỗi gian hàng × thiết bị đủ số khung — thiếu là chưa xong, không phải gần xong |
| **G2** | Từng ảnh đúng kích thước khai trong store-spec |
| **G3** | Google Play không nhận kênh trong suốt; Apple thì nhận |
| **G4** | Trong cùng gian hàng, cả bộ một kích cỡ — chế độ "cơ bản" bán chính cái đồng đều này |
| **G5** | Số từ tiêu đề/phụ đề trong ngưỡng khai ở `brand.json` |
| **G6** | **Mọi ảnh giao diện đúng quy ước `<NN>-<màn-hình>`** — cổng chặn đúng sự cố 23/08 |
| **G7** | Dựng lại kế hoạch phải ra đúng vân tay cũ; và bộ ảnh phải dựng từ đúng kế hoạch hiện tại |
| **G8** | Gian hàng xin **khung máy thật** thì phải có **ảnh bezel chính thức** — thiếu là ĐỎ, không lặng lẽ vẽ khung CSS trông như phần cứng Apple |
| **G8b** | Bezel thật sự được dùng phải có **giấy phép xác minh** — 23/24 bộ khung trong repo ghi `UNVERIFIED`, bộ chọn tự động không soi giấy phép |
| **G9** | **Số dòng chữ ĐO THẬT** phải đồng đều trong cùng gian hàng và khớp con số đã khai (mặc định 1 dòng tiêu đề, 1 dòng phụ đề) |
| **G10** | Chữ phải được **viết cho đúng màn hình đang dùng** — ảnh đổi mà chữ chưa đổi thì ĐỎ |
| **G11** | **Một màn hình chỉ xuất hiện một lần.** Đưa màn X lên khung đầu mà quên gỡ nó ở khung cũ là cách sinh trùng tự nhiên nhất — và mọi cổng khác vẫn xanh vì từng khung riêng lẻ đều hợp lệ |
| **G12** | **Kế hoạch đi đúng dãy sổ khai**, khớp từng vị trí. Đây là chỗ biến "làm đúng brief" thành thứ máy kiểm được |
| **G13** | **Bộ dựng phải báo XONG.** Trước đây cổng chỉ đếm file `.png` trên đĩa mà `out/` không bao giờ được dọn — một lượt render hỏng hoàn toàn vẫn được niêm phong bằng ảnh của lượt trước. Nay `build.py` dọn `out/` trước khi dựng, và cổng đọc thẳng phán quyết của bộ dựng |
| **G14** | **Đủ gian hàng cho MỌI nền tảng cổng ô năng lực cho phép.** Phép kiểm cũ chỉ hỏi "danh sách rỗng?" — mà rỗng đã bị chặn từ trước, nên nhánh đỏ không bao giờ chạy được |

Cổng đỏ → **không** ghi dấu niêm phong `gate.json`, ghi `GATE-FAILED.md` nói thiếu gì. Ảnh vẫn nằm trong `out/` để soi, nhưng bộ chưa đạt không được coi là bản dùng được.

## Bằng chứng "chạy lần nào cũng như lần nào"

`plan.json` mang một **dấu vân tay** băm từ toàn bộ kế hoạch. Chạy lại lượt cũ:

```bash
python scripts/aso_listing/run.py --job <lượt> --product <MÃ>   # dựng lại
python scripts/aso_listing/run.py --job <lượt> --check           # chỉ kiểm
```

Đo thật ngày 23/08/2026: hai lượt liên tiếp ra **14/14 ảnh giống nhau từng byte**, cùng vân tay. Vân tay chỉ đổi khi khai báo đổi — đó là điều mong muốn, không phải lỗi.

## Bộ ca thử

```bash
python scripts/aso_listing/selftest.py                                   # 12 ca, không đụng dữ liệu thật
python scripts/aso_listing/order_eval.py --product MA --locale en        # 23 ca thứ tự, trên dữ liệu thật
```

Mỗi ca ứng với một lỗi đã xảy ra thật: bộ ảnh đặt tên tự do phải bị coi là **không có**; thiếu khung giữa chừng thì dừng chứ không nhảy cóc; bản `-alt2` không được thắng bản chuẩn (đúng loại lỗi đã làm font phụ ra bản nghiêng); vân tay ổn định với cùng đầu vào và đổi khi nội dung đổi.

## Thứ tự màn hình: sổ cầm quyền, tên file chỉ là mặc định

Khoá cứng **cấu trúc** không được phép biến thành khoá cứng **nội dung**. Brief nói *"đưa màn luyện thi lên khung đầu, đẩy màn tra cứu xuống cuối, bộ này chỉ 5 khung"* thì dây chuyền phải làm đúng thế — nếu không thì "khoá cứng cho đồng nhất" đã trở thành "luôn ra đúng một bộ".

Tiền tố số trong tên file (`03-diff-kanji`) chỉ là **thứ tự mặc định khi sổ không khai gì**. Đổi thứ tự **không** đòi đổi tên tài sản:

```bash
# xem có màn nào trước đã
python scripts/aso_listing/brief.py --list-screens en --product MA

# rồi khai thẳng dãy mong muốn — gọi bằng tên màn hoặc tên file đều được
python scripts/aso_listing/brief.py --new 2026-09-en --product MA --locale en   --order trust-jlpt,hook-dictionary,diff-kanji,depth-translate,action-community
```

Số phần tử trong dãy **là** số khung của bộ. Muốn bộ 5 khung thì khai 5 màn.

**Vai trò gắn theo VỊ TRÍ, không theo màn hình.** Khung 01 luôn là "ấn tượng đầu", khung cuối luôn là chỗ kêu gọi hành động. Đưa màn luyện thi lên khung 01 thì nó nhận vai trò ấn tượng đầu, và chữ phải viết theo vai trò đó — sổ in sẵn `_vai_tro` từng khung để nhắc.

**Bốn chỗ DỪNG, không chỗ nào lặng lẽ chữa cháy:**

| Sổ khai | Kết quả |
|---|---|
| màn hình không có thật | DỪNG, in danh sách màn có thật của ngôn ngữ đó |
| cùng một màn hai lần | DỪNG ngay lúc tạo sổ |
| ít khung hơn sàn hợp đồng | DỪNG — không tự thêm khung cho đủ |
| nhiều khung hơn gian hàng nhận | DỪNG — không tự cắt bớt |

**Cái bẫy tự nhiên nhất, giờ đã có cổng.** Cách người ta thật sự diễn đạt "đưa màn luyện thi lên đầu" là ghim khung 01 rồi thôi — mà màn luyện thi vẫn đang nằm nguyên ở khung cũ. Kết quả: **bộ ảnh có hai khung y hệt nhau**, trong khi mọi cổng cũ đều xanh (đủ ảnh, đúng px, chữ khớp màn, vân tay ổn định). G11 bắt đúng chỗ đó; sổ cũng chặn ngay từ lúc nạp.

## Chốt ảnh TRƯỚC, viết chữ sau

Đây là chỗ dễ sai nhất, và nó không sửa được bằng cổng chặn.

Trước đây chữ và ảnh cùng khoá theo **số thứ tự** nhưng lấy độc lập: chữ do người viết vào `brief.json` ở ô số N, ảnh là file nào bắt đầu bằng `NN-`. Phần mô tả trong tên file (`03-diff-kanji`) engine **không đọc**. Mối liên hệ ngữ nghĩa chỉ nằm trong đầu người viết — nên đã hai lần ra ảnh mà chữ hứa một đằng, màn hình một nẻo.

Đặt cổng ở cuối không chữa được: cổng chỉ nói *"sai"*, rồi người ta đổi bừa ảnh khác, cổng lại nói sai. Vòng lặp không hội tụ vì **chỗ quyết định vẫn mù**.

Nên `brief.py --new` giờ **giải ảnh trước**:

```
[aso-listing] Ảnh đã CHỐT SẴN cho từng khung:
  01 hook             hook-dictionary
  02 clarity          clarity-lookup
  03 differentiation  diff-kanji
[aso-listing] Tờ ảnh để nhìn trước khi viết: .../screens.png
```

Sổ nội dung sinh ra đã mang sẵn `screen` + `app_image` mỗi khung, kèm **`screens.png` — tờ ảnh ghép mọi màn hình đã chốt, có nhãn**. Người viết chữ mở ra là nhìn thấy, không viết mù.

Muốn màn khác thì **ghim** `app_image` sang một tên trong `_ban_khac` / `_man_hinh_co_san` — đổi có chủ đích. `plan.py` tôn trọng ghim; ghim vào file không tồn tại thì DỪNG. Tờ ảnh `screens.png` vẽ theo **đúng dãy sổ khai**, không theo thứ tự số — nếu nó vẽ một dãy còn máy dựng một dãy khác thì chính tờ ảnh đang nói dối.

### Vòng lặp duyệt: đổi thứ tự SAU KHI đã có sổ

Người duyệt xem bản 1 rồi nói *"đưa màn luyện thi lên khung 01"*. Cách gọi hiển nhiên là chạy lại lệnh tạo sổ với dãy mới — và **đó chính là chỗ brief bị vứt lặng lẽ**: luật không-ghi-đè chạy TRƯỚC khi `--order` được đọc, lệnh thoát mã 0, lượt dựng lại ra **dãy CŨ**, và mọi cổng vẫn xanh.

Nay `--new` trên lượt đã có sổ mà lại khai `--order`/`--from` thì **DỪNG** và chỉ sang lệnh đúng:

```bash
python scripts/aso_listing/brief.py --reorder <lượt> --product <MÃ> --order <dãy mới>
```

`--reorder` giữ nguyên chữ đã viết, **tra theo tên màn hình** — chữ thuộc về màn hình chứ không thuộc về vị trí. Khung nào nhận màn mới chưa có chữ thì nó nói thẳng khung số mấy. Tờ ảnh `screens.png` vẽ lại theo dãy mới, và từ nay **vẽ lại ở mỗi lần suy kế hoạch** — trước đây nó chỉ vẽ một lần lúc tạo sổ nên sửa thứ tự bằng tay xong là nó nói dối.

> **Giới hạn cần biết:** G10 bắt **TRÔI** (ảnh đổi sau khi chữ đã viết), **không** bắt lệch từ đầu. Máy không đọc được nội dung ảnh. Việc khớp chữ với màn hình vẫn do người nhìn `screens.png` mà quyết — cổng chỉ giữ cho quyết định đó không mục theo thời gian. Tờ ảnh chính là thứ khiến khâu quyết định hết mù; cổng là thứ khiến nó không tự hỏng về sau.

## Số dòng chữ: đo thật, không ước lượng

Chế độ "cơ bản" bán chính cái **đồng đều**. Tiêu đề khung này 1 dòng khung kia 2 dòng thì cả dải chữ nhấp nhô — thấy ngay bằng mắt, mà không cổng nào cũ bắt được.

Engine có sẵn một bộ ước lượng bề rộng chữ, và nó **báo sai**: với bộ caption ngày 23/08 nó nói *mọi khung đều 1 dòng*, trong khi ảnh xuất ra có 2 khung tiêu đề 2 dòng và 4 khung phụ đề 2 dòng. Nó nhân số ký tự với một hệ số chứ không mô phỏng chỗ ngắt dòng thật.

Vì vậy `measure.py` **mở đúng file HTML mà engine vừa dựng bằng trình duyệt** rồi đọc `chiều cao ÷ chiều cao một dòng`. Đó là con số người xem thật sự nhìn thấy. Cổng G9 đọc phép đo đó.

> Phân vai với G5: **G5 đếm SỐ TỪ** — đó là luật biên tập khai trong hướng dẫn thương hiệu. **G9 đếm SỐ DÒNG** — đó là sự thật bố cục. Số từ là thước đo tồi cho bố cục: *"Every word explained"* 3 từ vẫn xuống 2 dòng, còn *"Translate anything"* 2 từ thì 1 dòng.

Ngân sách suy từ phép đo (App Store là ràng buộc chặt hơn — chữ to hơn so với bề rộng): tiêu đề **≤19 ký tự**, phụ đề **≤22 ký tự** thì giữ được 1 dòng.

## Khung máy: vì sao Apple khác Google Play

App Store **không bắt** phải có khung máy — ảnh tràn viền là hợp lệ và rất phổ biến. Thứ Apple ràng buộc là: **đã vẽ phần cứng Apple thì phải dùng ảnh sản phẩm chính thức của Apple, giữ nguyên** ([Marketing Resources](https://developer.apple.com/app-store/marketing/guidelines/)). Nên rủi ro không nằm ở "thiếu khung" mà ở **"khung giả"** — một hình chữ nhật bo góc kèm nút bấm vẽ tay, nhìn ra iPhone.

| Gian hàng | `device_style` | Cần asset |
|---|---|---|
| App Store | `realistic` | **Có** — ảnh bezel chính thức, tải bằng `fetch_device_frames.py`, nằm ngoài git theo giấy phép |
| Google Play | `phone` | Không — khung CSS chung, không mô phỏng phần cứng của hãng nào |

Không muốn khung thì khai `"device_style": "none"` — cũng hoàn toàn hợp lệ và không cần asset nào.

**Engine vốn tự lùi về khung CSS khi thiếu asset, và không báo.** Đó là lý do có cổng G8: một ràng buộc của Apple mà đi qua lặng lẽ thì còn nguy hơn là không có ràng buộc.

## Cần gì trước khi chạy

- Nhóm người xem (`--audience`) phải nằm trong bảng khai ở hợp đồng (`mature` / `young` / `unspecified`). Viết hoa hay thừa dấu cách thì tự chuẩn hoá; **ngoài bảng thì DỪNG** — trước đây `"Young"` lặng lẽ rơi về nhóm mặc định và đổi cả bộ nền.
- Ngôn ngữ định dựng phải có bộ ảnh giao diện **đặt tên theo quy ước** trong `products/<MÃ>/product-info/app-ui/<ngôn ngữ>/`. Chưa có thì bộ này **dừng và nói thiếu khung nào** — cố ý, vì bốc đại ảnh cũ chính là gốc của sự cố.
- `products/<MÃ>/product-info/aso-backgrounds/sets/<tên>/01..08.png` — bộ nền.
- Bộ nhận diện đủ để `resolve_brand_pack.py` chạy (hướng dẫn thương hiệu + font).
