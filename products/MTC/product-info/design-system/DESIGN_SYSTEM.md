# Migii TOEIC: Design System (nền tảng)

> Cập nhật **16/10/2026** (gộp luật Redesign v2: nền toả sáng · thang chữ v2 · chữ có chân Migii Serif · dải mức thạo · chuyển động vào màn) · trước đó 05/10/2026 · Module S5 · Trạng thái: ✅ **Đã chốt hướng AI Coach**
> **Nền tảng:** khung design system của **Panji** (thang chữ, khoảng cách, bo góc, chuyển động, icon). **Bộ màu và luật bề mặt theo concept AI Coach** (đã duyệt qua demo). Font **SVN-Avo** cho mọi cấp chữ, **Migii Serif** riêng cho cấp `title` (§2).
> **Demo tham chiếu:** [Migii TOEIC AI Coach SVN-Avo](https://claude.ai/artifact/MxApPwzcjFyAXMFpaDARKA) · Quy chuẩn bố cục: [QUY-CHUAN-TINH-GON.md](QUY-CHUAN-TINH-GON.md) (11 luật).
> **Nguồn token duy nhất:** [`design-tokens.json`](design-tokens.json). Từ file này sinh ra Android (`values/ds_colors · ds_attrs · ds_themes · ds_type · ds_dimens · ds_integers` + `font/ds_*`) và iOS (`DS.swift`) — **bản sáng và bản tối nằm trong hai theme ở `ds_themes.xml`, KHÔNG có thư mục `values-night`** (app ép `MODE_NIGHT_NO`, xem §4.3b tài liệu kích thước). Phạm vi áp dụng: **chỉ UI của các module mới** (không refactor màn cũ).

**Triết lý:** công nghệ, dịu mắt khi học lâu. **Không đổ bóng, không border.** Các khối tách nhau bằng **3 lớp nền**. Teal dùng cho hành động và tiến độ, cam cho 1 điểm cần chú ý, đỏ cho lỗi hoặc kỹ năng yếu.

---

## 1. Màu: bộ màu AI Coach

Bản sáng và bản tối là 2 bộ độc lập, **không phải đảo màu**. Mọi cặp chữ/nền đạt WCAG AA (≥ 4,5:1), tính bằng script.

### 3 lớp nền (thay cho border)
| Token | Light | Dark | Dùng cho |
|---|---|---|---|
| `background` | `#EDF3F1` | `#081615` | Nền màn |
| `surface` | `#FFFFFF` | `#132724` | Thẻ, khối, sheet, hộp thoại |
| `surfaceInner` | `#E4EDEA` | `#1B322E` | Phần tử bên trong thẻ: chip, nút phụ, ô nhập, vạch ngăn, dòng "vì…" |

**Thứ tự độ sáng đảo chiều giữa 2 giao diện.** Sáng: càng vào trong càng tối. Tối: càng vào trong càng sáng (quy ước "cao hơn = sáng hơn"). Vì vậy quan hệ `surface` ↔ `surfaceInner` **chỉ đúng khi `surfaceInner` nằm TRONG `surface`**. Chỗ nào lồng ngược — ô đang chọn nằm trong một ray — phải dùng cặp token riêng dưới đây.

### Nền màn: nền đặc + vệt toả sáng (Redesign v2)

Nền một màn v2 có **hai lớp vẽ chồng**, không phải một màu phẳng:

| Lớp | Nguồn | Luật |
|---|---|---|
| 1 · nền đặc | `background` đặt ở **gốc layout của màn** | Bắt buộc. Không đặt là lộ nền cửa sổ, xem cảnh báo dưới |
| 2 · vệt toả sáng | `glow`, vẽ bởi `DSBackdropView` (Android) / `DSBackdropView.swift` (iOS) | Dải tròn teal ở **đáy màn**, `radial-gradient(120% 52% at 50% 120%)`, tắt dần tới 62%. Dẫn mắt xuống nút chính thay cho viền và bóng |

| Token | Light | Dark | Dùng cho |
|---|---|---|---|
| `glow` | `#2948BCAA` (teal 16%) | `#2E48BCAA` (teal 18%) | **Chỉ nền màn.** Không chạy vào trong thẻ, chip, nút |

> 🔴 **`DSBackdropView` chỉ vẽ vệt sáng, nền trong suốt.** Màn nào quên đặt
> `android:background="?attr/ds_background"` (iOS: `view.theme_backgroundColor = DS.Color.background`,
> `BaseVC` làm sẵn) ở gốc thì lộ nền cửa sổ của Activity — nền đó **sáng ở cả hai giao diện**, nên
> bản tối ra một màn trắng mang thẻ tối, chữ tiêu đề đọc không nổi. **Không có lỗi nào được ném**,
> chỉ thấy khi mở bản tối. Đã dính 6 màn chặng C·D (16/10/2026).
>
> Nền trang trí riêng của một màn — ví dụ "Đỉnh núi" ở Home v2 (`R1HomeBackdropView`) — là của
> **màn đó**, không phải luật chung, và vẽ nằm giữa hai lớp trên.

### Dải mức thạo (Redesign v2)

Năm nấc huy hiệu mức thạo, mỗi nấc ba token: nền `rampN`, chữ `rampInkN`, mép `rampEdgeN`.

| Nấc | `ramp` L | `ramp` D | `rampInk` L | `rampInk` D | `rampEdge` L | `rampEdge` D |
|---|---|---|---|---|---|---|
| 1 | `#D9EDE8` | `#13332E` | `#032220` | `#DDF3EE` | `#BDE0D7` | `#081513` |
| 2 | `#BCE3DA` | `#1A463E` | `#032220` | `#DDF3EE` | `#9FD7CA` | `#0F2824` |
| 3 | `#93D6C7` | `#22594F` | `#032220` | `#DDF3EE` | `#75CBB8` | `#173B35` |
| 4 | `#62C6B3` | `#2A6D60` | `#032220` | `#DDF3EE` | `#44BBA5` | `#1F5046` |
| 5 | `#2FA18F` | `#48BCAA` | `#032220` | `#04110F` | `#268173` | `#3BA091` |

> 🔴 **Chữ trên huy hiệu ĐẢO chiều ở nấc 5 của bản tối.** Nấc 1–4 bản tối dùng chữ sáng; tới nấc 5
> nền đã là teal đặc nên `rampInk5` quay về chữ tối. Đừng suy màu chữ ra từ số nấc.

### Chữ trên nền màu

| Token | Light | Dark | Dùng cho |
|---|---|---|---|
| `textOnPrimary` | `#06201C` | `#04110F` | Chữ trên `primary` |
| `textOnAccent` | `#FFFFFF` | `#1A0F00` | Chữ trên `accent` |
| `errorOn` | `#FFFFFF` | `#04110F` | Chữ trên `error` |

### Cặp token tab con (segment)
| Token | Light | Dark | Dùng cho |
|---|---|---|---|
| `segmentTrack` | `#E4EDEA` | `#132724` | Ray (thanh ngoài) của tab con / segment |
| `segmentSelected` | `#FFFFFF` | `#1B322E` | Ô đang chọn trong ray đó |

Ở cả 2 giao diện, `segmentSelected` **nổi hơn** `segmentTrack`. Không dùng trực tiếp `surface` / `surfaceInner` cho tab con: ở giao diện tối ô đang chọn sẽ tối hơn ray và trông lõm xuống (lỗi P2-05, 13/10/2026).

### Chữ
| Token | Light | Dark | Contrast trên `surface` (L / D) |
|---|---|---|---|
| `textPrimary` | `#10201E` | `#E4F1EE` | 16,8 / 13,0 |
| `textSecondary` | `#3B524E` | `#A9C0BB` | 8,4 / 8,2 |
| `textHint` | `#506762` | `#88A29C` | 6,1 / 5,7 |
| `textOnPrimary` | `#06201C` | `#04110F` | 7,4 / 8,3 (trên `primary`) |

### Brand và trạng thái
| Token | Light | Dark | Dùng cho |
|---|---|---|---|
| `primary` | `#48BCAA` | `#48BCAA` | **Fill** nút chính, thanh tiến độ, node đã xong |
| `primaryText` | `#1C7A6C` | `#72E4D1` | Chữ/icon teal, nhãn hoa, số liệu nhấn |
| `primarySurface` | `#D3EEE8` | `#1B4A43` | Nền teal nhạt |
| `accent` | `#A85600` | `#F7A033` | **1 điểm cần chú ý** mỗi màn (insight, mục tiêu trên biểu đồ, streak) |
| `error` | `#D33A49` | `#F0626E` | Đáp án sai, kỹ năng yếu |
| `success` | `#48BCAA` | `#48BCAA` | Đáp án đúng (dùng chung teal) |

> ✅ **Đã giải quyết vấn đề contrast của nút chính:** nút teal dùng **chữ tối** (`textOnPrimary`), đạt 7,4–8,3:1, thay cho chữ trắng (2,32:1) như app cũ.

### Nền trạng thái (thay viền màu)
| Token | Công thức | Dùng cho |
|---|---|---|
| `stateCorrect` | `primary` 18% trên `surface` | Đáp án đúng, mục đang chọn |
| `stateWrong` | `error` 14% trên `surface` | Đáp án sai |
| `stateNotice` | `accent` 10–12% trên `surface` | Thẻ "Lỗi hay gặp", cảnh báo |

### Dữ liệu (biểu đồ)
| Token | Light | Dark | Dùng cho |
|---|---|---|---|
| `chartLine` | = `primaryText` | = `primaryText` | Đường xu hướng, dự báo |
| `chartBand` | `#48BCAA` 22% | `#48BCAA` 28% | Dải điểm ± |
| `chartArea` | `#48BCAA` 14% | `#48BCAA` 12% | Vùng dưới đường dự báo |
| `chartTarget` | = `accent` | = `accent` | Vạch mục tiêu |
| `chartAxis` | = `textHint` | = `textHint` | Nhãn trục |

### Overlay
`scrim` = đen 39% · `darkOverlay` = đen 80% (giữ giá trị app cũ).

### Bỏ so với bản S5 trước
- `border`, `borderSelected`: luật 11, không dùng border.
- `heroTop/Mid/Bot`: AI Coach không dùng dải chuyển sắc trang trí ở đầu màn. (Vệt `glow` ở **đáy** nền màn là chuyện khác — xem §1 *Nền màn*.)
- `cardWarm/cardWarmDark`: thay bằng `surfaceInner`.
- `primaryLight/primaryDark/primaryDisabled`: nút disabled dùng `primarySurface` + `textHint`.
- `info`: chưa có chỗ dùng.

## 2. Typography: thang v2, SVN-Avo + Migii Serif

**Hai họ chữ:**

| Họ | Dùng cho | Android | iOS |
|---|---|---|---|
| **SVN-Avo** (400 / 700) | Mọi cấp, trừ `title` | `res/font/ds_svn_avo.xml` | `UIFont.fontApp` / `fontAppBold` |
| **Migii Serif Bold** (700) | **Chỉ cấp `title`** | `res/font/ds_migii_serif.xml` | `UIFont.fontSerifBold`, tên `MigiiSerif-Bold` |

> **Migii Serif** dựng từ **Playfair Display** (SIL OFL 1.1): lấy bản đậm 700, cắt còn Latin +
> tiếng Việt, và **đổi tên họ chữ** — bắt buộc, vì "Playfair Display" là Reserved Font Name của
> OFL, bản đã sửa không được mang tên đó. Giấy phép: [`font/OFL-MigiiSerif.txt`](font/OFL-MigiiSerif.txt).
>
> ⚠️ **SVN-Avo** vẫn là font Việt hoá thương mại (nguồn ghi "UTM / SVN"), không có license trong
> file. Cần xác nhận quyền dùng trước khi phát hành bản redesign.

### Thang chữ v2 — 8 cấp, chỉ dùng những cấp này

| Style | Size / LH / Weight | Font | Màu | Dùng |
|---|---|---|---|---|
| `display` | 40 / 44 / 700 | SVN-Avo | textPrimary | **Con số chính, tối đa 1/màn** |
| `title` | 24 / 30 / 700 | **Migii Serif** | textPrimary | Tiêu đề màn, ≤ 2 dòng |
| `heading` | 18 / 24 / 700 | SVN-Avo | textPrimary | Tiêu đề khối, câu đọc Part 5 |
| `body` | 16 / 24 / 400 | SVN-Avo | textPrimary | Nội dung chính |
| `bodyStrong` | 16 / 24 / 700 | SVN-Avo | textPrimary | Nội dung nhấn |
| `support` | 14 / 20 / 400 | SVN-Avo | textSecondary | Mô tả phụ, chip, dòng bấm |
| `label` | 12 / 16 / 700 · +0,5 · HOA | SVN-Avo | primaryText | **Nhãn đầu khối, tối đa 1/khối** |
| `button` | 16 / 24 / 700 | SVN-Avo | textOnPrimary | Chữ trên nút |

### Cấp cũ đã bỏ — bảng quy đổi

Các cấp dưới đây còn sinh ra để mã cũ không vỡ, nhưng **không dùng cho màn mới**:

| Cấp cũ | Thay bằng |
|---|---|
| `headline` · `resultTitle` | `title` |
| `titleSmall` | `heading` |
| `bodySmall` | `support` |
| `captionUpper` | `label` |
| `caption` | chỉ còn cho thông tin meta |
| `captionSmall` | bỏ hẳn — **không dùng cỡ 10 nữa** |

**Luật chữ:**
- Chỉ 2 độ đậm **400** và **700**. Không giả lập độ đậm bằng stroke hay shadow.
- Phân cấp bằng **cỡ chữ + màu** nhiều hơn bằng độ đậm.
- Chữ có chân **chỉ ở `title`**. Dùng cho cấp khác là sai thang.
- Cỡ nhỏ nhất là **12**.

Bỏ các style CJK của Panji (`kanji`, `kanjiLarge`, `furigana`, `romaji`) vì không dùng cho TOEIC.

> ⚠️ **Số liệu:** cần kiểm trên máy thật xem SVN-Avo có hỗ trợ chữ số đều độ rộng không. Nếu
> không, các cột số (điểm, thời lượng) phải căn phải.

## 3. Spacing

Thang 4px: `xs 4` · `sm 8` · `md 12` · `lg 16` · `xl 20` · `xxl 24` · `xxxl 32` · `huge 40` · `massive 48`.

Layout: `screenPadding 20` · `cardPadding 20` · `cardGap 16` · `sectionGap 24` · `maxContentWidth 400`.

Chiều cao chuẩn: `buttonHeight 48` · `buttonHeightInCard 44` · `topBarHeight 56` · `bottomNavHeight 64` · `rowHeight 48` · `tappableRowHeight 56` · `optionHeight 52` · `goalOptionHeight 64` · `chipHeight 32` · `playButtonSize 56` · `iconButtonSize 44` · `progressBarHeight 4`.

Thanh đầu màn của **màn làm bài** (xem TIEU-CHUAN-KICH-THUOC §3c): `headerButton 44` (ô chạm mọi nút) · `headerDisc 36` + `headerDiscGlyph 18` (nút đóng/quay lại, đĩa đặc) · `headerGlyph 24` (nút công cụ) · `headerInset 8` (lề hai đầu thanh). Dựng bằng `V2DauMan`.

Redesign v2 thêm: `rowGap 8` (§4.1b tài liệu kích thước — **hai dòng có tô nền không được dính
nhau**), `enterRise 12` (quãng nhích lên của chuyển động vào màn), cùng bộ huy hiệu
`badgeDot 28` · `badgeMedium 56` · `badgeLarge 96` và `answerCircle 56` · `answerBadge 32`.

> Con số nào đặt ở đâu, và kiểm thế nào, nằm ở
> [TIEU-CHUAN-KICH-THUOC.md](TIEU-CHUAN-KICH-THUOC.md). Tài liệu này chỉ nói **có những token nào**.

## 4. Radius

Thang: `xs 8` · `sm 12` · `md 16` · `lg 20` · `xl 24` · `pill 26` · `circle 999`.

Redesign v2 đặt thêm tên theo **chỗ dùng** chứ không theo cỡ, để không ai phải đoán:

- Khối lớn: `card 28` · `sheet 28` · `dialog 28` · `listGroup 28`
- Nút: `button 20` · `buttonInCard 18` · `floatButton 24` · `toast 20` · `segment 20`
- Dòng bấm được: `option 26` · `tappableRow 22` · `statTile 22` · `goalOption 24` · `tile 24`
- Phần tử trong thẻ: `chip 16` · `inner 16` · `skeleton 12`

Bottom sheet chỉ bo 2 góc trên, dùng `sheet`.

> Bảng bo góc chốt (áp giống hệt Android và iOS): §4b
> [TIEU-CHUAN-KICH-THUOC.md](TIEU-CHUAN-KICH-THUOC.md).

## 5. Motion

Nền: `fast 150 · normal 300 · slow 500 · splash 2000` (ms).

### Hiện so le khi vào màn (Redesign v2)

Màn v2 không hiện một cục. Nội dung **nhích lên `enterRise` 12 và mờ dần vào**, từng khối một:

| Token | ms | Nghĩa |
|---|---|---|
| `enter` | 580 | Thời lượng một khối hiện vào |
| `stagger` | 110 | Khoảng lệch giữa khối này và khối sau |

Cài sẵn ở `BaseFragment.usesEnterMotion` (Android) / `BaseVC` (iOS).

> 🔴 **Màn CÓ CÂU HỎI phải tắt** (`usesEnterMotion = false`): người học cần tập trung 100%, nội
> dung hiện thẳng, trạng thái đúng/sai đổi tức thì. Màn nào đã có chuyển động riêng cũng tắt,
> kẻo hai hiệu ứng chồng nhau.

### Các nhịp còn lại

`autoNext 400 · pop 830 · drop 1080 · dropStagger 140 · countUp 1600 · progressFill 1800 ·
bandDelay 540 · stamp 900 · ring 1600`.

Riêng màn Splash: `splashEnter 1044 · splashStagger 198 · splashFloat 5760 · splashTilt 7920 ·
splashBreath 4680 · splashGlow 3600`.

## 6. Icons: giữ nguyên Panji

Bộ **Phosphor**: **Regular** cho trạng thái mặc định, **Fill** cho active/selected. Với native: Android dùng vector drawable xuất từ Phosphor, iOS dùng asset SVG. Chỉ gọi qua lớp `AppIcons`, không gắn icon rời rạc.

## 7. Component pattern (bắt buộc)

| Pattern | Quy tắc |
|---|---|
| **Surface** | 3 lớp: `background` → `surface` → `surfaceInner`, theo đúng thứ tự lồng. **Không đổ bóng** |
| **Segment** | Tab con dùng cặp riêng `segmentTrack` → `segmentSelected`, không dùng `surfaceInner` → `surface` |
| **Border** | **Không dùng.** Trạng thái dùng nền `stateCorrect` / `stateWrong` / `stateNotice` |
| **Bố cục** | Theo 11 luật tinh gọn: 1 nút chính, ≤ 3 khối, 1 số lớn, mở dần |
| **Nền màn** | Gốc layout **phải** đặt `background`; vệt `glow` là lớp chồng thêm, không thay nền đặc |
| **Chuyển động** | Màn thường hiện so le (`enter` + `stagger`); màn **có câu hỏi** tắt hẳn |
| **Chữ có chân** | Migii Serif **chỉ** cho cấp `title`. Cấp khác dùng SVN-Avo |
| **Dòng tô nền** | Hai dòng có tô nền cách nhau `rowGap` 8 — không để mảng xanh và mảng đỏ dính vào nhau |
| **Token-only** | Code của module mới **không** ghi hex, cỡ chữ, khoảng cách hay bo góc bằng số. Chỉ dùng token |

## 8. Theme sáng ↔ tối (bản native, thay cho cơ chế Flutter của Panji)

| | Android | iOS |
|---|---|---|
| Màu sinh ra | `values/ds_colors.xml` giữ **cả hai bộ** (`ds_light_*` / `ds_dark_*`); `values/ds_attrs.xml` khai attr `ds_*`; `values/ds_themes.xml` có hai overlay `ThemeOverlay.DS.Light` / `.Dark` trỏ attr về đúng bộ. Code chỉ dùng `?attr/ds_*` | `DS.swift`: `DS.Color.*` là `ThemeColorPicker` của SwiftTheme |
| Đổi theme | `MainActivity.onCreate`: `theme.applyStyle(ThemeOverlay_DS_Light / _Dark)` theo `PreferenceHelper.themeValue` | `ThemesHelper.isNight()` của app |
| Vì sao không `values-night` | App **ép `MODE_NIGHT_NO`** và có nút đổi giao diện riêng, không theo giao diện hệ thống — nên `res/*-night` không bao giờ được chọn (§4.3b [TIEU-CHUAN-KICH-THUOC.md](TIEU-CHUAN-KICH-THUOC.md)) | cùng lý do: app chạy giao diện bằng SwiftTheme, không theo `traitCollection` |
| Ảnh bitmap có bản tối | đặt tên `_dark` trong bucket thường | khai biến thể tối trong imageset **chưa đủ**, màn dùng ảnh phải gióng `overrideUserInterfaceStyle` |
| Tiền tố | `ds_` để không đụng 53 màu cũ | `DS.` |
| Cờ QA | `--ei d2theme 0|1` | `-R1Theme light|dark` |

## 9. Thêm token mới

Thêm vào `design-tokens.json`, điền **cả** light **và** dark, chạy lại
`scripts/gen_design_tokens.py`. **Không sửa tay file đã sinh** — Android
`values/ds_colors.xml · ds_attrs.xml · ds_themes.xml · ds_dimens.xml · ds_type.xml` và các
`res/font/ds_*.xml`, iOS `DS.swift` đều có dòng đầu ghi rõ là sinh tự động.

## 10. Chỗ nào nói gì

| Tài liệu | Trả lời câu hỏi |
|---|---|
| **DESIGN_SYSTEM.md** (tài liệu này) | *Có những token nào, luật nền tảng là gì* |
| [QUY-CHUAN-TINH-GON.md](QUY-CHUAN-TINH-GON.md) | *Một màn được phép có những gì* — 11 luật |
| [TIEU-CHUAN-KICH-THUOC.md](TIEU-CHUAN-KICH-THUOC.md) | *To bao nhiêu, đặt ở đâu, kiểm thế nào* |
| [`design-tokens.json`](design-tokens.json) | **Nguồn duy nhất** của mọi con số và mã màu |
