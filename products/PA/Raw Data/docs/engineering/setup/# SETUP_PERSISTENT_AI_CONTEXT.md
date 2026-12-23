# SETUP_PERSISTENT_AI_CONTEXT.md
## Hệ thống Context Bền vững cho AI Coding Agent (Claude Code + Grok Build)

### Mục tiêu
Xây dựng hệ thống file context để AI (Claude Code và Grok Build) có thể:
- Hiểu nhanh ngữ cảnh project khi mở mới
- Biết chính xác những gì đã làm và cần làm tiếp
- Giảm thiểu tình trạng hết token limit khi chuyển đổi giữa các agent
- Dễ dàng handoff công việc giữa Claude Code ↔ Grok Build

---

### 1. Cấu trúc File Context Khuyến nghị

Tạo và duy trì các file sau ở **gốc project**:

| File                    | Mục đích                                      | Cập nhật khi nào              | Độ ưu tiên |
|-------------------------|-----------------------------------------------|-------------------------------|------------|
| `AGENTS.md`             | Quy tắc làm việc, convention, hướng dẫn cho AI | Sau thay đổi lớn              | **Cao nhất** |
| `TASKS.md`              | Danh sách task đang làm + task tiếp theo      | Sau mỗi task hoàn thành       | Rất cao    |
| `ROADMAP.md`            | Mục tiêu tổng thể + trạng thái tính năng      | Khi roadmap thay đổi          | Cao        |
| `CHANGELOG.md`          | Lịch sử thay đổi quan trọng                   | Sau commit lớn                | Trung bình |

---

### 2. Nội dung File `AGENTS.md` (File quan trọng nhất)

Tạo file `AGENTS.md` với nội dung mẫu sau (điều chỉnh cho phù hợp với project Gramii):

```markdown
# AGENTS.md - Gramii Project

## 1. Project Overview
- Ứng dụng học tiếng Trung HSK1–HSK2 dành cho người Việt
- Công nghệ chính: React Native (Expo), Supabase, SQLite (offline-first)
- Mục tiêu: App chất lượng cao, UI/UX đẹp, hỗ trợ offline AI chat (Gemma)

## 2. Tech Stack & Kiến trúc
- Frontend: React Native + Expo
- Backend: Supabase (Auth, Database, Storage)
- Local storage: SQLite + Zustand / Context
- Offline AI: Gemma 4 qua LiteRT-LM (dự kiến)
- UI/UX: Ưu tiên clean, hiện đại, dễ sử dụng cho người Việt

## 3. Coding Conventions
- Sử dụng TypeScript
- Component đặt trong folder `components/`
- Screen đặt trong folder `app/` (Expo Router)
- Hook và utility đặt trong `hooks/` và `utils/`
- Style: Sử dụng Tailwind (NativeWind) hoặc StyleSheet nhất quán
- Commit message theo format: `feat:`, `fix:`, `refactor:`, `chore:`

## 4. Quy tắc làm việc cho AI Agent
- **Bắt buộc** đọc `AGENTS.md`, `TASKS.md` và `ROADMAP.md` trước khi bắt đầu task mới
- Với task phức tạp hoặc thay đổi lớn → **bắt buộc dùng Plan Mode** trước khi implement
- Sau khi hoàn thành task → cập nhật `TASKS.md` và `CHANGELOG.md`
- Luôn giải thích ngắn gọn những thay đổi quan trọng
- Ưu tiên code sạch, dễ bảo trì, có comment khi cần

## 5. Current Focus (Cập nhật thường xuyên)
- Đang tập trung phát triển: [Ghi rõ tính năng đang làm]
- Ưu tiên hiện tại: [Ghi rõ]

## 6. Important Decisions & Gotchas
- [Ghi các quyết định quan trọng đã đưa ra]
- [Ghi các vấn đề hay gặp / cần lưu ý]