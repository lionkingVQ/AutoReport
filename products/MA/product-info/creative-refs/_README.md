# Creative Refs — Bộ ảnh tham chiếu (tổ chức theo CAMPAIGN)

> **Loại:** Product Info
> **Cập nhật:** 26/06/2026 | **Nguồn:** Kho thiết kế đã triển khai 2026 (Drive `1olhWEpLzN8xTX4LPj-aOVnTBUE7Iy1ms`) — chấm chọn + soi tận ảnh.
> Reference đính kèm khi AI gen nền cho skill `designer`. Đọc cùng `../ai-image-gen-reference-spec.md` (mô hình 3 lớp).

---

## Vì sao tổ chức theo CAMPAIGN (không theo "hệ màu")

Màu creative Mazii **KHÔNG khoá theo nền tảng (social/store/ads) cũng KHÔNG theo loại (sale/event)** — mỗi **campaign** chọn **1 key visual** (1 màu chủ đạo từ palette) rồi phủ đồng nhất lên **mọi điểm chạm**. Brand DNA (mascot あ đỏ, Neulis, sunburst, CTA pill) thì **bất biến** xuyên mọi campaign. Chi tiết: spec §1.

→ Vì vậy ref gom **theo campaign**: mỗi folder = 1 campaign = 1 key color, đủ nhiều điểm chạm. Khi gen, **chỉ đính kèm 2–4 ref CÙNG 1 folder** (cùng key color + cùng/đồng-archetype) với creative đang làm. **KHÔNG trộn ref khác màu** → tránh model blend ra ảnh lệch (spec §7).

## Các campaign mẫu hiện có

| Folder | Key color | Archetype | Điểm chạm có | Ghi chú |
|--------|-----------|-----------|--------------|---------|
| `tet-2026/` | **ĐỎ** (Tết may mắn) | Event + Promo (đa) | KV, banner, popup, social, minigame, PC | **Bằng chứng vàng:** 1 campaign → 6 điểm chạm cùng key visual đỏ; mascot vẫn xanh+あ. Cho thấy màu = campaign, KHÔNG theo loại (minigame Tết = đỏ, không vàng). |
| `sale-jun-60/` | **XANH** đậm | Sale / Urgency | banner, dialog, social, web | Sale −60% (18/06): 4 điểm chạm cùng key visual (sét hồng + đồng hồ TODAY ONLY + maneki-neko). |
| `sale-doraemon-jun1/` | XANH | Sale | social | Đợt sale 1/6 (vé phim Doraemon) — campaign khác `sale-jun-60` dù cùng họ xanh. |
| `jlpt-giftbox/` | **VÀNG** | Event / Reward | in-app event | "Take the JLPT / Rinh quà" — hộp quà + podium + xu. |
| `jlpt-via/` | XANH nhạt | Event | banner/event | "Nhìn thấy vía → đỗ JLPT" — cùng chủ đề JLPT nhưng campaign khác, **màu khác** giftbox. |
| `jlpt-minigame-id/` | **HỒNG-sakura** | Minigame | minigame | "Tebak Nilai" (ID) — lại 1 màu khác cho chủ đề JLPT. |
| `community-1ty/` | XANH | Community / Content | web/content | "Mazii tài trợ 1 tỷ" cho cộng đồng JLPT. |

> 3 folder `jlpt-*` cùng chủ đề JLPT nhưng **3 key color khác nhau** (vàng / xanh / hồng) → chứng minh "chủ đề ≠ campaign", màu là lựa chọn từng campaign.

## Kéo thêm ref khi cần (on-demand — KHÔNG bloat repo)

Kho gốc có ~80 campaign × nhiều điểm chạm × 19 locale (~2.765 ảnh). KHÔNG commit hết. Khi cần ref cho 1 campaign/style cụ thể, kéo on-demand từ Drive rồi xoá sau build:

```
python scripts/drive_pull.py --folder 1olhWEpLzN8xTX4LPj-aOVnTBUE7Iy1ms --recursive --dry-run \
  --skip-folder 198DNblRlPYfZ8Ulc2cQjSCWRXKKEry7y --out "Raw Data/_filtered/_probe"
# → lọc rel_path theo campaign cần, lấy file id, rồi:
python scripts/drive_pull.py --file <id1> <id2> ... --out "<scratchpad>/designer/<job>/refs"
```

Cấu trúc kho: `THÁNG{1–6}/<designer>/<YYYYMMDD TÊN CAMP>/<điểm chạm>/<png|webp>/<type>_<locale>_<discount>`.

## Lớp NỀN SẠCH (clean-bg) → `_clean-bg/`

Ref tốt nhất cho imagegen là **nền đã xoá chữ + mascot** (chỉ còn nền nghệ thuật) — model học "thần thái" mà không cố vẽ lại chữ → gibberish (spec §7). Đã có **4 nền sạch** ở `_clean-bg/` (sale xanh/hồng + event vàng/đỏ Tết), dựng bằng HTML/CSS + `render_html.py` (deterministic, đúng hex, không AI). Đính kèm bản nền sạch cùng key-color/archetype khi gen. Bản nền **3D bóng** (hộp quà/podium glossy) còn cần AI gen — xem `_clean-bg/README.md`. Các ảnh creative hoàn chỉnh trong các folder campaign (còn chữ/mascot) dùng để học **màu + bố cục**, KHÔNG dùng nguyên làm style-ref nền.
