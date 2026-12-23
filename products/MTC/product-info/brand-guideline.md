# Bộ nhận diện thương hiệu

> **Sản phẩm:** Migii TOEIC
> **Trạng thái:** 🟡 ĐIỀN TỪ TÀI LIỆU THIẾT KẾ APP — đây là bộ màu/chữ **giao diện app** (concept AI Coach); logo, linh vật và bộ nhận diện dùng cho quảng cáo/ảnh cửa hàng chưa có tài liệu từ Design
> **Cập nhật:** 28/10/2026  | **Nguồn:** [`design-system/DESIGN_SYSTEM.md`](design-system/DESIGN_SYSTEM.md) (bản 16/10/2026, Redesign v2) · [`design-system/design-tokens.json`](design-system/design-tokens.json) (v1.0.0-draft, 05/10/2026)
> **Loại:** Product Info | Bản do team Design phát hành. Mâu thuẫn với tri thức trong `knowledge-base/` thì **file này đúng**.
> Chi tiết token máy đọc (màu sáng/tối, chữ, khoảng cách, bo góc, chuyển động): [`design-system/design-tokens.json`](design-system/design-tokens.json) — **nguồn duy nhất**, bảng dưới chỉ trích phần engine dựng ảnh cần.

---

## Triết lý

Công nghệ, dịu mắt khi học lâu. **Không đổ bóng, không border** — các khối tách nhau bằng 3 lớp nền (`background` → `surface` → `surfaceInner`). Teal dùng cho hành động và tiến độ, cam cho **một** điểm cần chú ý mỗi màn, đỏ cho lỗi hoặc kỹ năng yếu.

## Màu

Mỗi dòng ghi **bản sáng** trước, **bản tối** sau (hai bộ độc lập, không phải đảo màu). Cặp chữ/nền đạt WCAG AA (≥ 4,5:1) theo tài liệu thiết kế.

| Vai trò | Mã màu | Dùng ở đâu |
|---|---|---|
| Chính (primary) | `#48BCAA` · tối `#48BCAA` | **Fill** nút chính, thanh tiến độ, node đã xong. Chữ trên nó dùng `textOnPrimary` `#06201C` (tối `#04110F`), KHÔNG dùng chữ trắng |
| Chữ teal (primaryText) | `#1C7A6C` · tối `#72E4D1` | Chữ/icon teal, nhãn đầu khối, số liệu nhấn |
| Nhấn (accent) | `#A85600` · tối `#F7A033` | **1 điểm cần chú ý mỗi màn** (insight, mục tiêu trên biểu đồ, streak) |
| Lỗi (error) | `#D33A49` · tối `#F0626E` | Đáp án sai, kỹ năng yếu |
| Đúng (success) | `#48BCAA` · tối `#48BCAA` | Đáp án đúng — dùng chung teal với màu chính |
| Chữ chính (textPrimary) | `#10201E` · tối `#E4F1EE` | Tiêu đề, nội dung |
| Chữ phụ (textSecondary) | `#3B524E` · tối `#A9C0BB` | Mô tả phụ |
| Chữ gợi ý (textHint) | `#506762` · tối `#88A29C` | Nhãn trục, meta |
| Nền màn (background) | `#EDF3F1` · tối `#081615` | Nền màn — gốc layout phải đặt màu này |
| Nền thẻ (surface) | `#FFFFFF` · tối `#132724` | Thẻ, khối, sheet, hộp thoại |
| Nền trong thẻ (surfaceInner) | `#E4EDEA` · tối `#1B322E` | Chip, nút phụ, ô nhập, vạch ngăn |
| Nền teal nhạt (primarySurface) | `#D3EEE8` · tối `#1B4A43` | Nút vô hiệu (kèm `textHint`), nền nhấn nhạt |

**Dải mức thạo (5 nấc huy hiệu)** — nền sáng: `#D9EDE8` · `#BCE3DA` · `#93D6C7` · `#62C6B3` · `#2FA18F`; nền tối: `#13332E` · `#1A463E` · `#22594F` · `#2A6D60` · `#48BCAA`. Chữ trên huy hiệu **đảo chiều ở nấc 5 bản tối** (nấc 1–4 chữ sáng `#DDF3EE`, nấc 5 chữ tối `#04110F`) — đừng suy màu chữ từ số nấc.

**Trạng thái** — nền, không viền: đúng = `primary` 18% trên `surface`; sai = `error` 14%; cảnh báo = `accent` 12%.

> Khai lại các mã này trong [`brand-tokens.json`](brand-tokens.json) — engine dựng ảnh đọc file đó, không đọc file này. Bộ `background_palette` (nền ảnh cửa hàng) **chưa khai** vì Design chưa phát hành bộ nền marketing riêng.

## Phông chữ

| Vai trò | Phông | File |
|---|---|---|
| Tiêu đề màn (cấp `title` duy nhất, 24/30, Bold 700) | **Migii Serif Bold** (dựng từ Playfair Display, SIL OFL 1.1, đã đổi tên họ chữ vì "Playfair Display" là Reserved Font Name) | nằm ở kho mã app: `res/font/ds_migii_serif.xml` (Android) · `MigiiSerif-Bold` (iOS) · giấy phép `font/OFL-MigiiSerif.txt` — **chưa có trong repo này** |
| Mọi cấp còn lại (400/700) | **SVN-Avo** | `res/font/svn_avo.TTF` · `svn_avo_bold.TTF` (Android) · `SVN-Avo` / `SVN-Avobold` (iOS) — **chưa có trong repo này** |

> ⚠️ **SVN-Avo là font Việt hoá thương mại** (nguồn ghi "UTM / SVN"), file không kèm giấy phép. Tài liệu thiết kế yêu cầu **xác nhận quyền dùng trước khi phát hành bản redesign** (DESIGN_SYSTEM §2, cập nhật 16/10/2026). Chưa thấy kết quả xác nhận trong 4 tài liệu đã nạp — chưa dùng font này cho creative quảng cáo khi chưa xác nhận.
>
> Chữ có chân **chỉ ở `title`**; cỡ nhỏ nhất là 12; chỉ hai độ đậm 400 và 700; không giả lập độ đậm bằng stroke hay shadow.

## Giao diện (khung Panji + bộ màu AI Coach)

Bo góc theo chỗ dùng: thẻ/sheet/hộp thoại/nhóm danh sách 28 · nút 20 (trong thẻ 18) · dòng bấm được 22–26 · chip/phần tử trong thẻ 16. Khoảng cách thang 4px; lề màn 20; nút cao 48. Icon bộ **Phosphor** (Regular mặc định, Fill khi chọn). Nền màn là nền đặc + vệt toả sáng teal ở **đáy** (`glow` 16% sáng / 18% tối) — chỉ cho nền màn, không chạy vào thẻ/nút.

## Logo & linh vật

Chưa có tài liệu từ Design trong 4 file đã nạp. Khi có, đặt vào `brand-assets/logo/` và `brand-assets/mascot/` (nền trong suốt).

## Điều cấm

- Border và đổ bóng trong UI app; dải chuyển sắc trang trí ở **đầu** màn (vệt `glow` ở đáy là chuyện khác).
- Chữ trắng trên nút teal (2,32:1, không đạt) — nút chính dùng chữ tối.
- Chữ có chân ngoài cấp `title`; cỡ chữ dưới 12; hex/cỡ chữ/khoảng cách/bo góc gõ số trực tiếp trong code (chỉ dùng token).
- Hai dòng có tô nền dính nhau (cách `rowGap` 8) — không để mảng xanh và mảng đỏ chạm nhau.
- Brand safety toàn cục (CLAUDE.md): không đưa tôn giáo, LGBTQ+, hôn nhân vào persona, pain point, góc nội dung.
- Các điều cấm riêng về logo (tỉ lệ, nền, tương phản): chưa có tài liệu từ Design.
