# Migii Design System

Nguồn sự thật về nhận diện và UI của Migii (JLPT, HSK, TOPIK, TOEIC) trong repo. Đọc trước khi làm creative, landing page, web, ấn phẩm, design review hay prototype.

| Tài liệu | Nội dung | Nguồn gốc |
|---|---|---|
| [[docs/design-system/migii-brand-guideline\|migii-brand-guideline.md]] | Định vị, logo, màu thương hiệu, sub-brand và linh vật, ấn phẩm, key visual, motif | PDF "Brand guideline-migii new" (Drive, cập nhật 03/2026) |
| [[docs/design-system/migii-foundation\|migii-foundation.md]] | Bảng màu global, semantic token light/dark, typography, radius, spacing, grid, shadow, elements | Figma [Migii] 00. Foundation |
| [[docs/design-system/migii-components\|migii-components.md]] | Khoảng 45 nhóm component, variant và thông số đo | Figma [Migii] 01. Core - Component |
| [migii-tokens.css](migii-tokens.css) | Token dạng CSS variables, dùng thẳng cho HTML, landing page, artifact | Tổng hợp từ 2 file Figma |
| `assets/` | Ảnh tham chiếu: `brand-*` (từ PDF), `foundation-*`, `component-*` (export từ Figma), `mascot-*` | |

File gốc: `data/raw/design/brand-guideline-migii-new.pdf`

## Tóm tắt 30 giây
- **Màu chính**: teal `#00B2A5` (pressed `#00978C`, nền nhạt `#E5F7F6`) + vàng `#FFD251` (dấu tick). Text `#181D27`.
- **Font**: Noto Sans (text style chuẩn), Momo Trust Sans (component UI), Noto Sans JP/SC/KR cho nội dung học.
- **Radius**: Button 48 dùng 12, Card 12, Input 8. **Spacing** theo bước 4 (4/8/12/16/24/32). Khung mobile 375, lề 16.
- **Tông thương hiệu**: sẵn sàng hỗ trợ, vui vẻ, thông minh. Slogan *"Ôn thi nhẹ nhàng, điểm cao dễ dàng"*.
- **Linh vật**: mỗi sản phẩm một ninja hoặc hiệp sĩ teal riêng. Không dùng chéo linh vật giữa các sản phẩm.

## ⚠️ Điểm lệch đang chờ team Design xác nhận
1. Thang "Primary" trong Color Hub (`#2EB898`) khác màu component dùng thực tế (`#00B2A5`).
2. Font UI chính thức là Noto Sans hay Momo Trust Sans.
3. Một số semantic token `text-*` trỏ sai về Neutral.
4. Brand guideline chưa có mã HEX cho bảng màu phụ, chưa có typography cho ấn phẩm, và còn gọi TOEIC là "TOE".

Chi tiết xem mục 0 của [[docs/design-system/migii-foundation|Foundation]].

## Cập nhật khi Figma hoặc PDF thay đổi
- Link gốc:
  - Brand guideline: https://drive.google.com/file/d/1-U5tjFF3ZSQTeGoqfTyHQJOhYc-UsjKI/view
  - Foundation: https://www.figma.com/design/i7EnYTzYaZ4YGtpRQS5Z8d/-Migii--00.-Foundation
  - Core Component: https://www.figma.com/design/b7cvuFR2ZvoNfsGEhKZBAT/-Migii--01.-Core---Component
- Kéo lại bằng Figma REST API: cần `FIGMA_TOKEN` trong `.env` với scope `file_content:read`. `.env` đã được gitignore; tuyệt đối không commit token. Gọi `GET /v1/files/{key}` để lấy cấu trúc và `/v1/images/{key}` để export ảnh.
- Thay đổi design system ghi qua skill `/design-system-update` (log vào `decisions/`).
