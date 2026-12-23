# Creative Types & Sizes — Taxonomy (scaffold)

> **Loại:** Product Info
> **Cập nhật:** 26/06/2026 | **Nguồn:** team Design (chờ bổ sung khổ chuẩn)
> Bảng tra loại creative → vị trí/kênh → khổ → archetype → engine. Skill `designer` đọc bảng này ở bước Intake để suy ra khổ + archetype + engine, và biết khi nào phải HỎI user. **⚠️ SCAFFOLD: nhiều ô khổ đang `TBD` — điền khi có spec chính thức từ Design.**
>
> **Đọc cùng `ai-image-gen-reference-spec.md` §1 (mô hình 3 lớp).** Điểm cốt lõi: **MÀU không nằm trong bảng này** — màu là **key visual của từng CAMPAIGN** (1 màu phủ mọi điểm chạm), KHÔNG suy theo loại creative hay nền tảng. Bảng này chỉ quyết **khổ + archetype (motif/bố cục) + engine**.

---

## Cách skill dùng bảng
- Có `size` xác định → skill tự dùng, KHÔNG hỏi.
- `size` = `TBD` hoặc loại có **nhiều khổ** → skill **HỎI** user chọn khổ.
- `archetype` = motif + bố cục hero theo MỤC ĐÍCH creative (Reward-Event / Sale-Urgency / Community-Content); `auto` → skill suy từ mục tiêu. **Archetype KHÔNG quyết màu** — chỉ quyết hero motif + layout.
- **Màu (key color) = key visual của CAMPAIGN**: lấy từ brief campaign, 1 màu phủ mọi điểm chạm. Thiếu → hỏi key color campaign (fallback: màu mặc định trong brand spec nếu campaign chưa định màu).
- `engine`: `composite` (cần nền 3D) | `html` (text-heavy/phẳng) | `auto` (Router quyết theo nội dung).

## Bảng taxonomy

| Loại creative | Vị trí / Kênh | Khổ (px) | Archetype (motif/bố cục) | Engine | Trạng thái |
|---------------|---------------|----------|--------------------------|--------|------------|
| **Social post** | FB/IG/Threads feed | 1080×1080 (1:1), 1080×1350 (4:5) | auto | auto | ✅ chuẩn |
| **Social story** | IG/FB story, Reels cover | 1080×1920 (9:16) | auto | auto | ✅ chuẩn |
| **Banner social** | Cover/announcement social | `TBD` | auto | auto | ⚠️ chờ Design |
| **Banner ads** | Google/Meta/TikTok ads | `TBD` (vd 1200×628, 1080×1080, 1080×1920, 320×50…) | auto | auto | ⚠️ xác nhận platform + size set |
| **Banner in-app** | Trong app (home/promo strip) | `TBD` (chuẩn 4000×1000 — brand guideline) | auto | auto | ⚠️ chờ size in-app |
| **In-app event** | Popup/cover sự kiện trong app | `TBD` (đã thấy: landscape ~600×320, portrait) | Reward/Event | composite | ⚠️ chốt khổ chuẩn |
| **Sale creative** | Social / in-app sale | theo vị trí (1080/1350/1920…) | Sale/Urgency | composite | ✅ archetype rõ, khổ theo kênh |
| **Minigame** | In-app / social minigame | `TBD` | Reward/Event | composite | ⚠️ chốt khổ |
| **Popup / dialog** | Dialog trong app | `TBD` (đã thấy mã `dialog_*_60`) | auto | html | ⚠️ chốt khổ |
| **Key visual (KV)** | Visual chủ đạo campaign | `TBD` (thường lớn, vd 1920×1080 / poster) | theo campaign | composite | ⚠️ chờ Design |
| **Notification image** | Push/notification | `TBD` (khổ nhỏ) | auto | html | ⚠️ chờ size |

> **Archetype ≠ màu.** Vd "Sale creative" archetype = Sale/Urgency (số % to + đồng hồ + maneki-neko) nhưng **màu lấy theo campaign** — sale campaign Tết thì đỏ, sale −60% tháng 6 thì xanh, sale khác có thể hồng. Đừng gán "sale = xanh".

## Khổ chuẩn tham chiếu (không cần hỏi nếu trùng)
- Vuông 1:1 = 1080×1080 · Dọc 4:5 = 1080×1350 · Story 9:16 = 1080×1920 · Banner in-app = 4000×1000 (brand guideline §6).

## Ghi chú điền scaffold
Khi Design cung cấp: thay `TBD` bằng khổ thật; bổ sung loại còn thiếu; nếu 1 loại có bộ khổ cố định (vd ads platform set) → liệt kê để skill cho user chọn nhanh. Sửa file này KHÔNG cần đụng skill. **KHÔNG thêm cột màu vào bảng** — màu thuộc về campaign, không thuộc về loại creative.
