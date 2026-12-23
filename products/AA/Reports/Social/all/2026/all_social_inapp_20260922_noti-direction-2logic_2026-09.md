# Định hướng Noti Artasy — 2 logic: Triggered & Broadcast

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-22
**Yêu cầu bởi:** Social - tamktm
**Phân tích bởi:** copywriter / in-app messaging
**Nguồn dữ liệu:** `products/AA/Reports/Research/all/2026/all_research_community_20260922_community-caption-tone-pillar_2026-02-2026-09.md` (tone + pillar rút từ 4.203 caption community)
**Scope:** Định hướng noti (push + in-app) chia theo 2 logic phân phối — Triggered (theo hành vi in-app) và Broadcast (bắn all/segment theo lịch). Copy để English master; localize để bước sau khi chốt định hướng.

---

## 0. Chốt

- **Chia noti theo 2 logic vận hành, không theo pillar:** Triggered (bắn theo hành vi từng user, real-time, 1:1) và Broadcast (bắn all/segment theo lịch/nội dung). 6 pillar cũ ánh xạ gọn vào 2 logic này.
- **Triggered = vòng giữ chân:** recognition (được like/comment/follow) + cột mốc sáng tạo + kéo lại người bỏ dở/vắng. Cá nhân hoá thật, gom digest để không spam.
- **Broadcast = nhịp mở app + content + cảm xúc:** xoa dịu cuối ngày + tranh mới + mùa/lễ + prompt tâm trạng (+ sale khi có).
- **Luật phối hợp:** cap ~1 push/ngày/user (gộp cả 2 logic); khi trùng slot, **Triggered thắng Broadcast** (1:1 giá trị cao hơn, Broadcast dời/bỏ để giữ cap); quiet hours 22:00–08:00 giờ local; giữ giọng dịu, không FOMO gắt.
- **Cần quyết:** (1) chốt danh sách trigger khả thi về mặt kỹ thuật (recognition/milestone/abandoned có đang bắt được event không); (2) chốt cap + quiet hours; (3) duyệt định hướng để tôi localize.

---

## 1. Hai logic — bản chất & khác biệt

| | **Logic A — Triggered** | **Logic B — Broadcast** |
|---|---|---|
| Kích hoạt bởi | Hành động/trạng thái của TỪNG user | Lịch / nội dung / campaign |
| Đối tượng | 1:1 (đúng người vừa có sự kiện) | All hoặc segment |
| Thời điểm | Real-time / ngay sau sự kiện | Đặt lịch theo giờ tối ưu |
| Mục tiêu chính | Đóng vòng cảm xúc, kéo quay lại đúng lúc có động lực | Nhịp mở app đều, đẩy content & mùa vụ, xoa dịu |
| Cá nhân hoá | Cao (tên tranh, số like, streak) | Theo segment + timezone |
| Rủi ro | Spam khi event dồn → phải gom digest | "Mù noti" khi bắn đại trà quá tần suất |

---

## 2. Logic A — Triggered (theo in-app action)

Bắn theo sự kiện/trạng thái của từng user. Đây là **vòng giữ chân mạnh nhất** của một app có community.

### A1 — Được tương tác (social recognition) ⭐ ưu tiên cao nhất
- **Trigger:** bài của user nhận like/heart/comment/follow.
- **Timing:** gần real-time; **gom digest** khi nhiều sự kiện (tránh 10 noti/ngày).
- **Copy (EN master):**
  - "Someone loved your art 💕 Come see who."
  - "5 people loved your art today 💕 Come see." *(digest)*
  - "New comment on your piece ✨ Someone's talking to you."
  - "You have a new friend 🫶 Someone followed your art."
- **Emotional:** được nhìn nhận. **Đo:** open rate, quay lại, **tỉ lệ đăng bài mới** (recognition → posting loop).

### A2 — Cột mốc sáng tạo (creator milestone)
- **Trigger:** hoàn thành tranh đầu tiên; tranh thứ N; streak N ngày.
- **Timing:** ngay sau hành động (mừng tại-khoảnh-khắc) hoặc sáng hôm sau (nhắc streak).
- **Copy (EN master):**
  - "Your first page is done 🎉 We can't wait to see it."
  - "5 pages this week 🌟 Look how far you've come."
  - "3 days in a row 🌟 Keep your cozy streak going?"
- **Emotional:** tự hào tiến bộ. **Đo:** activation (hoàn thành tranh đầu), streak duy trì.

### A3 — Bỏ dở & kéo lại (abandoned + re-engagement)
- **Trigger:** tranh mở dở chưa xong (sau X giờ); không mở app N ngày.
- **Timing:** abandoned 24–48h; re-engage D3/D7/D14. **Reframe dịu, không gây tội lỗi.**
- **Copy (EN master):**
  - "Your little scene is half-colored 🎨 Finish it tonight?" *(abandoned)*
  - "Your canvas missed you 🌸 Come color something small." *(D7)*
  - "It's been a while 🌙 A calm page is waiting whenever you're ready." *(D14+)*
- **Emotional:** được chờ đợi, không áp lực. **Đo:** finish rate tranh dở, reactivation rate.

**Guardrail Logic A:** cá nhân hoá thật (tên tranh/số like); gom digest; tránh quiet hours theo local; khi trùng slot với Broadcast → Triggered thắng (giá trị 1:1 cao hơn).

---

## 3. Logic B — Broadcast (bắn all/segment theo lịch)

Bắn theo lịch/nội dung. "All" nên là **all-theo-segment + timezone**, không bắn mù cùng giờ toàn cầu.

### B1 — Xoa dịu cuối ngày (cozy ritual)
- **Cadence/timing:** 20:00–22:00 local; **3–4 tối/tuần** (không mỗi tối để tránh mù noti).
- **Copy (EN master):** "Long day? 🌙 Slow down with one calming page." · "Your cozy corner is waiting 🫧 10 quiet minutes, just for you."
- **Đo:** open rate buổi tối, session sau noti, D7 retention.

### B2 — Tranh mới (content drop)
- **Cadence/timing:** khi có bộ/tranh mới; sáng hoặc đầu giờ tối; đầu tuần + thứ 6 (đón cuối tuần).
- **Copy (EN master):** "New this week: a sleepy bear on the pier 🐻 Ready to color?" · "A tiny cat is waiting 🐈 Pick a palette and bring it to life 🌸"
- **Đo:** CTR → mở tranh → hoàn thành.

### B3 — Sự kiện mùa / lễ (seasonal)
- **Cadence/timing:** gói campaign theo calendar (thu, đông, spooky, năm mới); 1–3 noti/dịp.
- **Copy (EN master):** "Autumn is here 🍂 Cozy up with our new fall pages." · "Spooky season 👻 A little eerie, a lot of fun — new pages inside."
- **Brand-safety:** giữ lớp lễ hội-thẩm mỹ; không đóng khung tôn giáo. **Đo:** CTR mùa vụ, số tranh theo bộ.

### B4 — Prompt tâm trạng / theme (nhẹ, khơi tạo)
- **Cadence/timing:** 1–2 lần/tuần.
- **Copy (EN master):** "What's your mood today? 🎨 Color it out." · "Color a memory 🌿 Make today's page yours."
- **Đo:** CTR, số tranh bắt đầu.

### B5 — Sale / campaign (khi có) — chỗ DUY NHẤT được dùng urgency nhẹ
- **Nguồn offer:** từ Monetization; noti chỉ phân phối. Vẫn giữ giọng ấm, urgency nhẹ (không "LAST CHANCE").
- **Copy hướng:** "A little treat 💛 3 days of premium, on us." (mẫu — chốt theo offer thật).

**Guardrail Logic B:** segment theo lifecycle (new → cổ vũ; active → tranh mới/mùa; lapsed → mời lại dịu); bucket theo timezone để "cuối ngày" đúng giờ; A/B theo Emotional State; theo dõi mute/opt-out là guardrail relaxing-first.

---

## 4. Phối hợp 2 logic (orchestration)

- **Cap chung:** ~1 push/ngày/user, tối đa ~5–7/tuần (gộp cả A và B). Recognition (A1) gom digest thay vì bắn rời.
- **Priority khi trùng slot:** A1 Recognition > A2 Milestone > A3 Abandoned > B3 Seasonal (đang mùa) > B2 Tranh mới > B1 Cozy > B4 Mood.
- **Quiet hours:** 22:00–08:00 local (trừ lý do rõ).
- **Phân phối:** Broadcast theo segment × timezone; Triggered theo event của từng user, đè lên lịch broadcast.

---

## 5. Mapping pillar (bản cũ) → 2 logic

| Pillar (báo cáo community) | Logic | Kịch bản |
|---|---|---|
| Cộng đồng & được nhìn nhận | **A — Triggered** | A1 recognition |
| Tự hào sáng tạo (người mới) | **A — Triggered** | A2 milestone |
| (mới) Bỏ dở / vắng | **A — Triggered** | A3 abandoned/re-engage |
| Cozy ritual | **B — Broadcast** | B1 cuối ngày |
| Tranh mới "tô ngay" | **B — Broadcast** | B2 content drop |
| Theo mùa & dịp | **B — Broadcast** | B3 seasonal |
| Kể chuyện / tâm trạng | **B — Broadcast** | B4 mood prompt |

---

## 6. Lịch mẫu (Broadcast chạy nền + Triggered bắn bất kỳ lúc nào)

| Thứ | Broadcast (B) | Ghi chú |
|---|---|---|
| Hai | B1 Cozy | mở tuần dịu |
| Ba | B2 Tranh mới | content mới |
| Tư | B4 Mood prompt | khơi tạo |
| Năm | B3 Seasonal (đang mùa) / B2 | — |
| Sáu | B2 Tranh mới | đón cuối tuần |
| Bảy | B1 Cozy | — |
| CN | B1 Cozy | wind-down |

→ Logic A (recognition/milestone/abandoned) **chạy nền theo event**, không nằm trong lịch cố định; khi trùng ngày với Broadcast thì Triggered được ưu tiên và Broadcast dời/bỏ để giữ cap.

---

## Note

### Phương pháp
- Tổ chức lại 6 pillar (báo cáo community) theo 2 logic phân phối user đề xuất; bổ sung nhóm A3 (abandoned/re-engage) vốn thuộc Triggered mà bộ copy đầu chưa có.
- Copy để English master (đã polish, giữ tone gu community). Localize để bước sau.

### Caveats
- **Tính khả thi trigger cần chốt:** A1/A2/A3 phụ thuộc app có bắt được event (like/comment/follow, hoàn thành tranh, tranh dở, ngày vắng) và gửi được push cá nhân hoá không — cần xác định trước khi triển khai nhóm A.
- Cap/quiet hours/segment là đề xuất khởi điểm, tinh chỉnh theo số mute + retention thực tế.

### Nguồn & liên quan
- Tone/pillar: `all_research_community_20260922_community-caption-tone-pillar_2026-02-2026-09.md`
- Bản localize copy (parked, dùng khi chốt localize): `all_social_inapp_20260922_noti-copy-master-localize_2026-09.md`
