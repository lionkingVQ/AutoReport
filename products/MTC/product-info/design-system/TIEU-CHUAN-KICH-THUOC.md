# Tiêu chuẩn kích thước: khối · nút · chữ

> v2.0 · 19/10/2026 (thêm §3c **thanh đầu màn**: một bộ số cho nút đóng/quay lại và hàng công cụ ở cả ba màn làm bài — trước đó mỗi màn tự đặt nên lệch nhau) · v1.9 · 13/10/2026 (thêm §2b: bề rộng cửa sổ hộp thoại Android — mẫu DS chỉ nở đúng dưới style `DS_Dialog`) · v1.8 · 13/10/2026 (§4.3b thêm **ngoại lệ màn thương hiệu**: Splash / Launch Screen giữ một bộ màu cố định, không làm bản tối — anh chốt ở Đợt 7) · v1.7 · 13/10/2026 (§4.3b thêm phần **iOS**: khai biến thể tối trong imageset là chưa đủ — màn dùng ảnh phải gióng `overrideUserInterfaceStyle` theo `ThemesHelper`, vì app chạy giao diện bằng SwiftTheme chứ không theo giao diện hệ thống) · v1.6 · 13/10/2026 (§4.3b: ảnh bitmap có bản tối đặt tên `_dark` trong bucket thường; `res/*-night` **vô dụng** ở repo Android này vì app ép `MODE_NIGHT_NO`) · v1.5 · 13/10/2026 (§4b thêm luật **màu tab con**: cặp token riêng `segmentTrack` / `segmentSelected`) · v1.4 · 09/10/2026 (§4b thêm 2 dòng: dòng nội dung cao 72→24, nút icon phụ chân màn 48→20 — 2 thành phần này từng bị mỗi brief ghi một số khác) · v1.3 · 07/10/2026 (thêm §4b **bảng bo góc chốt** — áp dụng giống hệt trên Android và iOS) · v1.2 · 06/10/2026 (thêm §3b nhịp khoảng cách 3 tầng) · v1.1 · Trạng thái: ✅ **ĐÃ DUYỆT 06/10/2026** · v1.1 theo anh 06/10: bo góc mềm hơn · đáp án hình tròn · màn làm bài tự chuyển câu, không có nút "Tiếp"
> Bổ sung cho [quy chuẩn tinh gọn 11 luật](QUY-CHUAN-TINH-GON.md) (luật nói *có gì*, tài liệu này nói *to bao nhiêu*). Áp cho mọi màn mới, bắt đầu từ Onboarding v2 + Home v2.
> Đơn vị: **dp** (Android) = **pt** (iOS). Thiết kế cho chiều rộng 360–430; màn rộng hơn giới hạn nội dung **400**, căn giữa.

## 0. Vì sao bản hiện tại nhìn thô (đo trên bản R1 đã code)

| Vấn đề | Đo được | Hệ quả |
|---|---|---|
| **Nút chính quá nặng** | Cao 52, bo tròn hết (26), chữ 16. Dùng cả ở chân màn **và trong thẻ** (Home) | Nút lấn át nội dung, thẻ có nút trông như 2 nút chính |
| **Chênh cỡ chữ quá gắt** | Số lớn 40 đứng cạnh nhãn 12 (gấp 3,3 lần) và "/ 700" 16 | Không có cấp trung gian, mắt nhảy từ rất to sang rất nhỏ |
| **Chữ phụ quá nhỏ** | Dòng "Chưa đo…" và mô tả dùng 12 | Thông tin cần đọc lại thành nhỏ nhất màn |
| **Khối không đều** | Ô mục tiêu cao 72, dòng ngày thi 64, ô đáp án 56, nút phát âm 72, ảnh 200 | Các khối cạnh nhau lệch nhịp, màn lúc to lúc nhỏ |
| **Dòng bấm ngang hàng nút chính** | "Tôi đã có tài khoản", "Tất cả bài luyện" đậm 16 màu teal | Tranh sự chú ý với nút chính (vi phạm luật 1) |
| **Bố cục dọc lệch** | Màn Khởi động căn giữa → nửa trên trống; màn Mục tiêu, Kết quả dồn hết lên trên → nửa dưới trống | Màn "rỗng", không có trọng tâm |
| **Tiêu đề màn và số lớn cùng cỡ cảm nhận** | Tiêu đề 26 + số 40 trên cùng màn Kết quả, Lộ trình | Hai điểm nhấn tranh nhau |

## 1. Nền tảng
- **Lưới 4**: mọi kích thước, khoảng cách là bội số của 4 (ngoại lệ: đường kẻ tiến độ 4–6).
- **Lề màn 20** hai bên. Không khối nào chạm mép màn.
- **Vùng chạm tối thiểu 44 × 44** cho mọi thứ bấm được (kể cả dòng bấm, icon).
- **Bo góc mềm, theo tỉ lệ chiều cao** (v1.1): phần tử bấm được bo **≈ 40% chiều cao** (nút 48 → 20 · nút trong thẻ 44 → 18 · dòng bấm 56 → 22 · ô mục tiêu 64 → 24) · thẻ 28 · phần tử bên trong thẻ 16 · chip 16 (= nửa chiều cao) · ảnh 20. Nút chính không bo tròn hết để giữ dáng chữ nhật.

## 2. Chữ

### 2.1 Thang cỡ (7 cấp, chỉ dùng những cấp này)

| Cấp | Cỡ / dòng | Đậm | Màu | Dùng cho |
|---|---|---|---|---|
| `display` | **40 / 44** | 700 | textPrimary | **Con số chính** của màn (điểm, dải điểm). Tối đa 1/màn |
| `title` | **24 / 30** | 700 | textPrimary | Tiêu đề màn. Tối đa 2 dòng |
| `heading` | **18 / 24** | 700 | textPrimary | Tiêu đề khối, câu đọc Part 5, số trong ô mục tiêu |
| `body` | **16 / 24** | 400 | textPrimary | Nội dung, lựa chọn, dòng danh sách |
| `bodyStrong` | **16 / 24** | 700 | textPrimary | Chữ trên nút, giá trị bên phải dòng |
| `support` | **14 / 20** | 400 | textSecondary | Mô tả phụ, chip, dòng bấm phụ, ghi chú "Chưa đo…" |
| `label` | **12 / 16** | 700, chữ hoa, giãn 0,5 | primaryText | Nhãn nhỏ đầu khối ("ĐIỂM ƯỚC TÍNH"). Tối đa 1/khối |

**Bỏ:** `captionSmall` (10), `caption` 12 thường cho nội dung đọc, `headline` 26 (thay bằng `title` 24), `resultTitle`.

### 2.2 Luật
1. **Tối đa 4 cấp chữ trên 1 màn** (không tính chữ trong nút).
2. **Chữ cần đọc ≥ 14.** Cỡ 12 chỉ cho `label`.
3. **Hai cấp đứng sát nhau chênh ≤ 2,5 lần.** `display` 40 không đứng cạnh `label` 12 mà phải có `support` 14 hoặc `body` 16 ở giữa. Số đi kèm số lớn ("/ 700") dùng `heading` 18 màu phụ, căn theo đường chân chữ.
4. **Một điểm nhấn mỗi màn**: màn có `display` thì tiêu đề màn hạ xuống `label` hoặc bỏ (Kết quả, Chi tiết điểm, Home).
5. Chữ tiếng Việt có dấu → **dòng ≥ 1,25 × cỡ chữ**, không bao giờ để dòng = cỡ chữ.
6. **Không dùng dấu ~ trước số** (chốt 06/10): dải "550–650" tự nói lên là khoảng; điểm ước tính ghi số trần "620", nhãn "Điểm ước tính" đã đủ nghĩa.
7. Căn trái mặc định. Chỉ căn giữa ở màn kiểu "hero" (§4.2) và chữ trong nút / ô vuông.

### 2b. Bề rộng cửa sổ hộp thoại — Android (v1.9 · 13/10/2026)

Mẫu hộp thoại DS dùng `match_parent` cho nội dung. **Nó chỉ nở đúng dưới style `DS_Dialog`**, vì chỉ style đó khai `windowMinWidthMajor` / `windowMinWidthMinor` = `100%`.

🔴 `bottom_top_dialog` và `left_left_dialog` **không khai hai thuộc tính đó**, nên cửa sổ đo theo bề rộng **nội dung** — và `match_parent` khi đó **co về bằng chữ dài nhất**: chữ ngắt giữa từ, nút và dòng bấm **bị đẩy khỏi khung, mất hẳn**. Layout cũ không lộ lỗi này vì chữ `wrap_content` dài tự kéo rộng cửa sổ.

⇒ **Đưa một hộp thoại về mẫu DS thì phải đổi style sang `DS_Dialog` cùng lúc.** Đặt `minWidth` trên nội dung **không chữa được** — nó chỉ chữa bề rộng, chiều cao vẫn bị cắt. Ba style có animation vào/ra giống hệt nhau (`ds_dialog_in` / `ds_dialog_out`) nên đổi style **không đổi dáng mở**.

Phát hiện ở Đợt 7; cùng cơ chế đã làm `dialog_limit_login` hỏng im lặng từ **Đợt 6B** — brief 6B ghi nó "biên dịch được, không nhìn thấy được" nên không ai mở ra xem.

## 3. Nút và phần tử bấm

| Loại | Cao | Bo | Chữ | Rộng | Dùng ở đâu |
|---|---|---|---|---|---|
| **Nút chính** | **48** | 20 | `bodyStrong` 16 | Hết vùng nội dung (tối đa 400) | **Chỉ ở chân màn**. 1 nút / màn |
| **Nút chính trong thẻ** | **44** | 18 | `bodyStrong` 16 | Hết chiều rộng thẻ | Khi việc chính nằm trong thẻ (Home "Bắt đầu"). Khi đó màn không có nút ở chân |
| **Nút phụ** | 44 | 18 | `bodyStrong` 16, màu textPrimary, nền surfaceInner | Hết vùng | Hành động thứ 2 cần nổi hơn dòng bấm (hiếm) |
| **Dòng bấm** | 44 (vùng chạm) | — | `support` 14 **thường**, màu primaryText | Theo chữ, căn giữa dưới nút chính | "Tôi đã có tài khoản", "Để sau", "Tất cả bài luyện". **Không in đậm** |
| **Đáp án chữ** (P5) | **52**, nhiều dòng thì ≥ 52 | 26 (bo tròn 2 đầu) | **Vòng tròn chữ cái 32** + `body` 16 | Hết vùng, cách nhau 8 | Chọn → vòng tròn và nền đổi màu primary |
| **Đáp án chữ cái** (A–D của P1, A–C của P2) | **Hình tròn 56** | tròn | `heading` 18 | 1 hàng, căn giữa, cách 16 | |
| **Ô lựa chọn số** (mục tiêu 500/700/900) | **64** | 24 | 24 đậm (ngoại lệ duy nhất ngoài thang chữ: số là nội dung chính của ô) | Chia đều 1 hàng, cách 8 | |
| **Chip** | 32 | 16 | `support` 14 | Theo chữ, đệm ngang 12, cách 8 | Việc trong "Hôm nay", D-xx, streak |
| **Nút icon** | 44 (icon 24) | — | — | — | Quay lại, đóng. Ở **thanh đầu màn** thì theo §3c |
| **Nút phát âm** | **56** tròn (icon 24) | tròn | — | — | Màn làm bài |

**Trạng thái:** nút chính tắt = cùng màu, độ mờ 40%. Ô đang chọn = nền `primary`, chữ `textOnPrimary` (đã chốt khi QA R1). Nhấn = tối hơn 8%.

**Luật cân đối:** chữ trên nút **không lớn hơn** tiêu đề khối gần nhất; nút **không cao hơn** khối thông tin nằm trên nó.

## 3c. Thanh đầu màn (v2.0, anh chốt 19/10)

Thanh trên cùng của các **màn làm bài**: nút trái (đóng · quay lại) bên trái, hàng công
cụ bên phải, thanh tiến độ ngay dưới. Có ở ba nơi — màn luyện trong Unit, màn luyện của
module Training, màn Lời giải — nên **một bộ số dùng chung**, không màn nào tự đặt.

| Phần | Giá trị |
|---|---|
| Chiều cao thanh | **56** |
| Lề hai đầu thanh | **8** — ô chạm 44 tính từ đây, nút ở góc vẫn dễ bấm |
| **Nút trái** (đóng · quay lại) | ô chạm **44** · **đĩa đặc 36** nền `textSecondary` · dấu **18** màu `background` |
| **Nút công cụ** (báo lỗi · cài đặt · lưu) | ô chạm **44** · biểu tượng **nét 24** màu `textSecondary` · không nền |
| Khe giữa các nút công cụ | **0** — ô chạm 44 đã chừa sẵn 20 quanh biểu tượng 24 |
| Thanh tiến độ | cao 4, bo tròn, thụt vào bằng **lề nội dung 20**, cách nút **4** |
| Nội dung dưới thanh | lề **20** như mọi màn (8 của thanh + 12 bù) |

**Vì sao nút trái là đĩa đặc, nút công cụ thì không:** nút trái nằm đè lên nội dung bài
và là lối thoát duy nhất của màn — dấu trơn chìm vào chữ. Nút công cụ là hành động phụ,
có nền là tranh chú ý với nội dung.

**Dấu bên trong đĩa** lấy từ bộ biểu tượng của nền tảng: dấu **X** cho đóng (giống nhau
cả hai bản), **chevron** trên iOS và **mũi tên** trên Android cho quay lại.

**Luật:** mọi nút của thanh có ô chạm **44**, kể cả khi biểu tượng chỉ 24 — trước 19/10
các nút công cụ là ô 36, dưới mức vùng chạm tối thiểu ở §2.

**Dựng bằng:** `V2DauMan` (iOS: `view/view_custom/ds/V2DauMan.swift` · Android:
`view/ds/V2DauMan.kt` + style `DS.Nut.DauMan` / `DS.Nut.CongCu`). Đặt số thẳng ở màn là
cách ba màn đã lệch nhau: khác icon đóng, khác khe nút, nút Back màn Lời giải to gần gấp
đôi vì ảnh `ic_back` nở hết ô 44.

## 3b. Nhịp khoảng cách 3 tầng (v1.2, anh chốt 06/10)

Khoảng cách phải cho thấy **cái gì thuộc cùng section**: trong section sít, giữa section thoáng.

| Tầng | Khoảng cách | Ví dụ |
|---|---|---|
| **Giữa 2 section** | **32** | Cụm điểm → Hôm nay · Hôm nay → Luyện thêm · Luyện thêm → Lịch sử → Sổ tay |
| **Giữa các khối trong 1 section** | **8** | 3 khối của cụm điểm · thẻ Hôm nay → dòng gợi ý · 4 ô Luyện thêm · tiêu đề section → nội dung |
| **Giữa phần tử trong 1 thẻ** | **4 – 12** | nhãn → số lớn 4 · số → thanh tiến độ 12 · tiêu đề thẻ → chip 12 · chip → nút 12 |

- Khoảng giữa section phải **≥ 3 lần** khoảng trong section, để mắt nhóm được mà không cần đường kẻ (luật không border).
- **Không kéo giãn nội dung để lấp thẻ**: thẻ cao theo nội dung; khi các khối cùng hàng phải cao bằng nhau, khối nội dung ít căn trên, không rải phần tử ra hai đầu.
- Đệm thẻ giữ 20 (khối lớn) / 16 (khối nhỏ, ô).

## 4. Khối (section / thẻ)

### 4.1 Thẻ
| Thuộc tính | Giá trị |
|---|---|
| Nền | surface (trên nền màn background). Phần tử trong thẻ dùng surfaceInner |
| Đệm trong | **20 đều 4 phía** (mọi thẻ giống nhau) |
| Bo góc | **28** |
| Khoảng cách giữa 2 thẻ | **8** trong cùng section · **32** giữa 2 section (§3b) |
| Bên trong thẻ | `label` → nội dung: 8 · `heading` → nội dung: 12 · giữa 2 phần tử: 16 · giữa 2 dòng danh sách: 0 (dòng tự cao 48) |
| Dòng danh sách | Cao **48**, chữ `body` trái, giá trị `support` hoặc `bodyStrong` phải, không kẻ ngăn |
| Thẻ tối thiểu | **Ít nhất 2 dòng nội dung**. Thông tin chỉ 1 dòng → dùng **dòng bấm 56** (nền surface, bo 22, đệm 16) thay vì thẻ |

**Luật cân đối khối:** các thẻ trên cùng màn có **cùng đệm, cùng bo, cùng bề rộng**. Không xếp thẻ to cạnh thẻ nhỏ cùng cấp; khối nhỏ hơn thì hạ xuống thành dòng bấm.

### 4.1b Dòng có tô nền không được dính nhau (v1.10 · anh chốt 15/10/2026)

Dòng danh sách **không tô nền** thì cách nhau 0 — đệm trong dòng đã đủ tách (§4.1).
Nhưng khi **hai dòng cạnh nhau cùng có nền màu** (đúng / sai / ghim), hai mảng màu chạm
nhau thành một khối liền, mắt không tách được đâu là dòng nào. Trông bẩn.

| Luật | Giá trị |
|---|---|
| Khoảng giữa **2 dòng cùng tô nền** | **`spacing.rowGap` = 8** — bắt buộc, không được 0 |
| Cách dựng | dòng **có nền** mang thêm lề dọc sao cho khoảng hở đạt đúng `rowGap` — trừ đi khoảng mà hộp chứa đã tự giãn (Android 0 → lề 4+4; iOS 4 → lề 2+2) |
| Dòng **không nền** | không thêm lề — nhịp danh sách giữ nguyên như trước |
| Nền tràn ngang | mảng màu tràn ra ngoài cột chữ **6** mỗi bên (lề ngang `-6`) |

Áp cho mọi chỗ có dòng tô nền: danh sách phương án ở màn giải thích, lượt thoại và
đoạn văn có ghim chỗ có đáp án, và bất kỳ danh sách nào sau này dùng nền trạng thái.

Token: `spacing.rowGap` → Android `@dimen/ds_space_row_gap` · iOS `DS.Space.rowGap`.

### 4b. Bảng bo góc chốt (v1.3 · 07/10/2026)

Trước v1.3 chỉ có **công thức** “bo ≈ 40% chiều cao”, nên mỗi nền tảng tự suy ra một số khác nhau.
Từ v1.3, bo góc là **con số cố định tra bảng**. Android và iOS phải ra **cùng một giá trị**; không được tự tính lại.

| Thành phần | Cao | **Bo** | Token |
|---|---|---|---|
| Thẻ (mọi loại) | — | **28** | `card` |
| Hộp thoại | — | **28** | `card` |
| Sheet (2 góc trên) | — | **28** | `card` |
| Nhóm danh sách | — | **28** | `card` |
| Nút chính / phụ / nguy hiểm (chân màn) | 48 | **20** | `button` |
| Nút trong thẻ | 44 | **18** | `buttonInCard` |
| Dòng bấm | 56 | **22** | `tappableRow` |
| Dòng nội dung cao (dòng từ, dòng câu ví dụ) | 72 | **24** | `tile` |
| Nút icon phụ cạnh nút chính (chân màn) | 48 | **20** | `button` |
| Dòng đáp án có chữ | 52 | **26** | `option` |
| Ô mục tiêu | 64 | **24** | `goalOption` |
| Ô vuông (tile Luyện thêm, khối streak / thời gian) | — | **24** | `xl` |
| Ô số liệu kết quả | — | **22** | `tappableRow` |
| Tab con (thanh ngoài và tab được chọn) | 40 | **20** | `button` |
| Chip | 32 | **16** | `chip` |
| Phần tử bên trong thẻ (khối nền inner, ảnh) | — | **16** | `inner` |
| Khối xương (đang tải) | — | **12** | `sm` |
| Toast | — | **20** | `button` |
| Vòng chữ cái đáp án | 32 | **tròn** | `circle` |
| Đáp án không có chữ (P1, P2) | 56 | **tròn** | `circle` |
| Ô bảng câu hỏi | 44 | **tròn** | `circle` |
| Icon tròn trong dòng danh sách | 36 | **tròn** | `circle` |
| Icon tròn trong hộp thoại / trạng thái trống | 56 / 72 | **tròn** | `circle` |
| Avatar | 48 | **tròn** | `circle` |
| Nút phát audio | 44 | **tròn** | `circle` |
| Thanh tiến độ | 4–8 | **nửa chiều cao** | — |

**Màu tab con (v1.5 · 13/10/2026):** thanh ngoài dùng `segmentTrack`, ô đang chọn dùng `segmentSelected`. **Không** dùng trực tiếp `surface` / `surfaceInner`: thứ tự độ sáng của 3 lớp nền đảo chiều giữa 2 giao diện, nên ở giao diện tối ô đang chọn sẽ tối hơn thanh ngoài và trông lõm xuống (lỗi P2-05). Hai token này đặt trong `design-tokens.json`, có đủ ở Android (`?attr/ds_segment_track` · `?attr/ds_segment_selected`) và iOS (`DS.Color.segmentTrack` · `DS.Color.segmentSelected`).

**3 luật bắt buộc**
1. **Hình tròn phải khai báo là hình tròn.** Không dùng hình chữ nhật với bo góc rất lớn (999) để giả hình tròn: Android vẽ ra đa giác. Android dùng `<shape android:shape="oval">`, iOS dùng `layer.cornerRadius = cạnh / 2` trên khung vuông.
2. **Không tự tính bo góc trong code.** Mọi giá trị tra bảng trên và đọc từ token.
3. **Cùng một thành phần thì cùng một số trên cả hai nền tảng.** Khi review, đặt ảnh iOS và Android cạnh nhau: bo góc phải trùng.

### 4.2 Khung màn (Onboarding)

```
┌ Thanh trên 56 ─ nút quay lại 44 · "bước 1/3" support 14
│  24
│  Tiêu đề màn  title 24 (≤ 2 dòng)
│  8
│  Mô tả 1 dòng  support 14 (tuỳ chọn)
│  24
│  Nội dung (thẻ / ô lựa chọn)            ← kiểu A: bắt đầu từ trên
│  …
│  (khoảng co giãn)
│  Nút chính 48
│  8
│  Dòng bấm 44 (tuỳ chọn)
└  16 + vùng an toàn
```

| Kiểu | Khi nào | Nội dung đặt ở đâu |
|---|---|---|
| **A · Biểu mẫu** | Mục tiêu, Làm bài, Lưu hồ sơ, Nhắc học, Lộ trình | Từ trên xuống ngay dưới tiêu đề |
| **B · Hero** | Khởi động, Giới thiệu chẩn đoán, Đang phân tích, Kết quả | Nhóm nội dung chính căn tâm ở **40% chiều cao** vùng giữa thanh trên và nút (không phải 50%, để không hụt phía trên) |

**Luật khoảng trống:** vùng trống liên tục giữa nội dung và nút chính **≤ 35% chiều cao màn**. Vượt → đổi kiểu B, hoặc thêm nội dung có ích (minh hoạ, mô tả), **không phóng to nút hay chữ để lấp chỗ**.

**Kiểu C · Làm bài** (v1.1): câu hỏi / ảnh ở trên, **đáp án ghim sát đáy màn** (vùng ngón cái, cách đáy 24 + vùng an toàn). **Không có nút "Tiếp"**: chạm đáp án → ô đổi màu → **tự sang câu sau sau 0,4 giây**. Trong 0,4 giây đó chạm đáp án khác thì đổi lựa chọn và tính lại 0,4 giây. Khoảng trống giữa câu hỏi và đáp án là chủ ý, không tính vào luật 35%.

### 4.3 Ảnh và minh hoạ
- Ảnh Part 1: tỉ lệ **3:2**, rộng hết vùng nội dung, bo 20, cao tối đa 240.
- Minh hoạ hero: tối đa 160 × 160.
- Icon trong dòng: 20 (đi với `body`), 16 (đi với `support`).

#### 4.3b Ảnh bitmap có bản tối (v1.6 Android · v1.7 iOS)

Ảnh bitmap (ảnh chụp màn hình minh hoạ, tranh vẽ) **không đổi màu theo giao diện**, nên bản sáng đặt trên nền tối sẽ thành một mảng trắng giữa trang. Ảnh nào xuất hiện ở cả hai giao diện thì **phải có hai tệp**.

**Quy ước tên:** bản tối đặt cạnh bản sáng trong **cùng bucket mật độ**, thêm hậu tố `_dark`
(`illustration_image_1_en.png` ↔ `illustration_image_1_en_dark.png`), và **chọn trong code theo `preferenceHelper.themeValue`** (`0` = sáng).

🔴 **Không dùng `res/drawable-night-*` ở repo Android này.** `MainActivity.onCreate` gọi `AppCompatDelegate.setDefaultNightMode(MODE_NIGHT_NO)` rồi tự đổi giao diện bằng `themeValue` qua `setTheme(AppTheme | AppThemeNight)`. Hệ thống vì thế **luôn ở chế độ sáng**, nên bucket `-night` **không bao giờ được chọn** — tạo ra là tài sản chết, chiếm dung lượng mà không bao giờ hiện. Đã thử và xoá đi ở vòng sửa sau duyệt Đợt 6B.

**iOS (v1.7 · 13/10/2026):** iOS **có** cơ chế sẵn — khai biến thể tối ngay trong imageset (`appearances: luminosity = dark`), không phải đẻ tên tệp riêng. Nhưng chỉ khai thôi thì **chưa đủ**:

🔴 **Màn dùng ảnh phải gióng trait về giao diện đang dùng.** App chạy giao diện bằng **SwiftTheme** (`ThemesHelper`), **không** theo giao diện hệ thống; bộ ảnh lại tra bản tối theo `UITraitCollection.userInterfaceStyle` của hệ thống. Hai đường đó không nối với nhau, nên imageset **không tự trả bản tối** — ở giao diện tối app vẫn lấy ra bản sáng, đúng mảng trắng mà luật này sinh ra để chặn.

Vì vậy màn nào nhúng ảnh có bản tối thì trong `setupViews` phải đặt:

```swift
view.overrideUserInterfaceStyle = ThemesHelper.isNight() ? .dark : .light
```

(cùng cách `R1GoalVC` và `R1ReminderVC` đã làm). Thiếu dòng này thì ảnh tối đã khai vẫn **không bao giờ hiện** — và lỗi im lặng, bộ ảnh không báo gì.

**Ngoại lệ — màn thương hiệu (v1.8 · 13/10/2026, anh chốt ở Đợt 7):** **Splash và Launch Screen giữ một bộ màu cố định, KHÔNG làm bản tối.** Nền là màu thương hiệu, nên hai giao diện trông giống hệt nhau là **đúng chủ đích**, không phải thiếu sót — đừng mở lại chuyện này ở các đợt sau. Ngoại lệ chỉ áp cho màn thương hiệu; mọi ảnh bitmap khác vẫn theo luật trên. Ảnh thương hiệu **bị lỗi nội dung** (cắt chữ, vẽ ngược) thì vẫn phải sửa — đó là lỗi riêng, không được núp dưới ngoại lệ này.

**Món nợ ảnh của iOS:** **4 / 300 imageset** khai báo bản tối (trước vòng sửa sau duyệt Đợt 6B là **0 / 300**). Bốn cái đó là `step_1_en` · `step_1_vi` · `step_2_en` · `step_2_vi` của màn Giới thiệu app.

## 5. Áp vào Onboarding + Home (thay đổi so với bản đang chạy)

| Màn | Đang có | Theo tiêu chuẩn |
|---|---|---|
| Tất cả | Nút chính 52, bo tròn hết · dòng bấm đậm 16 | Nút 48, bo 20 · thẻ bo 28 · dòng bấm 14 thường |
| Khởi động | Căn giữa 50%, nửa trên trống | Kiểu B (40%) + minh hoạ ≤ 160 · tiêu đề 24 · 3 dòng giá trị trong 1 thẻ, mỗi dòng 48 |
| Mục tiêu | Ô 72 / chữ 26 · dòng ngày 64 · "Còn N ngày" 14 lệch | Ô 64 / chữ 24 · dòng ngày là dòng bấm 56 · "Còn N ngày" thành chip trong dòng ngày |
| Giới thiệu | 3 dòng icon rời | Kiểu B · 1 thẻ, 3 dòng 48 có icon 20 · "Không cần tài khoản" support |
| Làm bài | Nút phát 72 · ảnh 200 · ô A–D 56 · nút "Tiếp" 52 | Nút phát 56 · ảnh 3:2 tối đa 240 · **đáp án hình tròn 56** (P5: dòng 52 có vòng chữ cái 32) · **bỏ nút "Tiếp", tự chuyển câu** · câu P5 `heading` 18 |
| Kết quả | Dải điểm 40 + nhãn 12 · "Chưa đo" 12 | Kiểu B · `label` → `display` 40 → Nghe/Đọc `support` 14 · thẻ "Cần luyện" dòng 48 · "Chưa đo" support 14 |
| Lưu hồ sơ | Nút + dòng bấm | Theo khung chuẩn |
| Lộ trình | Tiêu đề 26 + dòng tuần | Tiêu đề `title` 24 (không dùng display) · dòng tuần 56 |
| Nhắc học | Bánh xe giờ cao, 2 nút | Thẻ chứa giờ (`display` 40 cho giờ) · nút chính + dòng bấm |
| Home | Nút "Bắt đầu" 52 bo tròn trong thẻ · số 40 cạnh nhãn 12 · "Tất cả bài luyện" đậm | Nút trong thẻ 44 bo 18 · "/ 700" `heading` 18 phụ · "Tất cả bài luyện" dòng bấm 14 · khối gợi ý là dòng bấm 56 |

## 6. Kiểm khi review (đo trên ảnh chụp)
1. Đếm cấp chữ trên màn: **≤ 4**.
2. Không chữ nội dung nào < 14.
3. Nút chính 48 (chân màn) / 44 (trong thẻ), bo 20 / 18, **chỉ 1** nút chính. Màn làm bài không có nút.
4. Mọi thẻ cùng đệm 20 (ô nhỏ 16), bo 28; khoảng cách 8 trong section / 32 giữa section.
5. Vùng trống liền ≤ 35% chiều cao.
6. Dòng bấm không đậm, không to hơn 14.
7. Đo trên **cả 2 nền tảng, sáng + tối**, chênh lệch kích thước giữa Android và iOS ≤ 2.

## 7. Cập nhật token
`design-tokens.json` → chạy lại `gen_design_tokens.py` cho 2 nền tảng:
- `typography`: thay bằng 7 cấp §2.1 (thêm chiều cao dòng `lineHeight`).
- `spacing.buttonHeight` 52 → **48**, thêm `buttonHeightInCard` 44, `rowHeight` 48, `tappableRowHeight` 56, `optionHeight` 52, `chipHeight` 32.
- `radius`: thêm `button` 14, `inner` 12, `card` 20, `chip` 16; bỏ dùng `pill` cho nút.
