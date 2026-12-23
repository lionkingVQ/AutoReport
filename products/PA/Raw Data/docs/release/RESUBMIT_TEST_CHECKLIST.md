# Panji — Device Test Checklist trước khi Resubmit (v2.4.5+23)

**Mục tiêu:** xác nhận 2 lỗi Apple reject đã hết + không regression, TRƯỚC khi bấm Submit.
Cài **build 2.4.5+23** (đã fix) lên device thật rồi test. Apple review trên
**iPhone 17 Pro Max + iPad Air 11" (M3), iOS/iPadOS 26.6** → test **cả iPhone lẫn iPad**.

> Điều kiện: (1) đã bật 3 provider Firebase (Email/Password ✅ verified, Apple, Google);
> (2) đã cài build 2.4.5+23; (3) mạng active.

---

## A. AUTH — Guideline 2.1(a) *(lỗi chính, test kỹ nhất — cả iPhone + iPad)*

Trước khi Apple bật provider, các bước này báo lỗi. Giờ phải chạy trơn.

| # | Kịch bản | Kết quả mong đợi |
|---|---|---|
| A1 | Settings/Profile → **Sign In to Sync → Create account (Email)** → nhập email mới + mật khẩu mạnh → tạo | **Tạo account THÀNH CÔNG**, không còn "无法创建账户 / Unable to create account" |
| A2 | Sign out → **đăng nhập lại bằng email/password** vừa tạo | Đăng nhập thành công, state đổi sang signed-in |
| A3 | **Continue with Apple** → hoàn tất Face ID / Apple sheet | **Login đi tiếp và HOÀN TẤT** (trước bị "failed to proceed after Sign in with Apple") |
| A4 | **Continue with Google** → chọn tài khoản → xong | Đăng nhập thành công |
| A5 | Sau đăng nhập → mở **Account management** | Hiển thị đúng tài khoản đã link (email/Apple/Google) |
| A6 | Nhấn **Skip** ở sheet Sign In | App tiếp tục bình thường (anonymous) — không kẹt |

⚠️ Làm **A1 + A3 trên CẢ iPhone VÀ iPad** — Apple test 2 thiết bị.

---

## B. PERMISSION LOCALIZATION — Guideline 4 *(prompt phải khớp ngôn ngữ máy)*

Đổi ngôn ngữ máy (Settings → General → Language & Region) → **mở lại app** → kích hoạt từng quyền → **đọc chữ trong hộp thoại phải đúng ngôn ngữ máy, KHÔNG phải tiếng Việt**.

Với MỖI ngôn ngữ test (tối thiểu **Tiếng Trung giản thể** + **English**, Apple đã test 2 ngôn ngữ này):

| # | Quyền | Cách kích hoạt | Kỳ vọng |
|---|---|---|---|
| B1 | **App Tracking (ATT)** | Lần đầu mở app (sau onboarding) | Body đúng ngôn ngữ máy |
| B2 | **Microphone** | Tab Translate → nút **mic** (voice input) | Đúng ngôn ngữ máy |
| B3 | **Speech Recognition** | (đi kèm mic khi bắt đầu nói) | Đúng ngôn ngữ máy |
| B4 | **Camera** | Tab Translate → nút **camera** (OCR) → Take photo | Đúng ngôn ngữ máy |
| B5 | **Photo Library** | Tab Translate → camera → **Gallery/Choose photo** | Đúng ngôn ngữ máy |

- Test ít nhất: **zh-Hans** (máy tiếng Trung → prompt tiếng Trung) + **en** (→ English).
- Nên test thêm **Vietnamese** (baseline) + 1 ngôn ngữ nữa (ja/ko) cho chắc.
- ⚠️ Reset quyền để prompt hiện lại: Settings → Panji → tắt/bật quyền, hoặc gỡ + cài lại app.

---

## C. REGRESSION — fix không làm hỏng core (iPhone + iPad)

| # | Kịch bản | Kỳ vọng |
|---|---|---|
| C1 | Dịch **JA→VI** và **ZH→VI** một câu | Ra bản dịch (mạng OK) |
| C2 | **Lưu 1 từ** vào deck | Lưu được, thấy trong Decks |
| C3 | **Review session** (Flashcard/MCQ/Typed) | Chạy đủ, cập nhật SRS |
| C4 | **[MỚI v1.8]** Chạm 1 từ → Word Detail | Thấy **badge tần suất** ("Rất phổ biến / Phổ biến / Ít gặp") cạnh JLPT/HSK |
| C5 | Toggle **Dark mode** (Settings) | Đổi theme mượt, không mảng sáng chói |
| C6 | **iPad layout**: onboarding, Translate, Review, Decks | Render đúng trên iPad Air 11", không vỡ layout/khoảng trắng lạ |

---

## D. SANITY trước khi Submit

- [ ] Build đang chọn để submit = **2.4.5+23**, state **VALID** trên ASC.
- [ ] Version record ASC = **2.4.5**, metadata (description) **có link Terms/EULA** (copy từ "1.0").
- [ ] Không crash khi cold-start trên cả iPhone + iPad.
- [ ] ATT prompt xuất hiện + đúng ngôn ngữ (mục B1).

---

## Ghi chú
- **A + B là 2 lỗi Apple reject** — phải PASS. C + D là bảo hiểm chống reject vòng 2.
- Nếu A3 (Apple) vẫn lỗi dù đã bật provider → kiểm tra Firebase Console → Authentication → Apple provider có **enabled** + (native iOS không cần Services ID).
- Test trên **device thật**, KHÔNG simulator (sim không có Sign in with Apple thật, không có TTS/mic đầy đủ, không đại diện quyền).
