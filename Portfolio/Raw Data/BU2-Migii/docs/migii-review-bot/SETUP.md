# Migii JLPT Review Bot — Setup Guide

## Tổng quan

Bot tự động fetch reviews từ Google Play + App Store → AI draft reply bằng Gemini → approval trên Sheet → post lên store.

**Components:**
- Google Sheet (data store + approval UI)
- Apps Script (logic chính — Code.gs)
- Cloudflare Worker (JWT signer cho App Store Connect)
- Gemini 2.0 Flash Lite (AI draft)

**Không cần:** Telegram bot, proxy worker (khác với HANDOVER — simplified flow).

---

## Files trong folder này

| File | Mô tả | Paste vào đâu |
|---|---|---|
| `Code.gs` | Apps Script code | Sheet → Extensions → Apps Script |
| `cloudflare-jwt-signer.js` | CF Worker ký JWT cho ASC | Cloudflare → Workers → Create |
| `sheet-content.md` | Nội dung 7 tabs Sheet | Copy-paste vào Google Sheet |
| `SETUP.md` | File này | Đọc reference |

---

## Quick Start (10 phút đọc, ~1 ngày setup)

### Phase 1: Credentials (1-2h)

1. **Gemini API key** — aistudio.google.com/apikey → Create → copy
2. **Google Play OAuth** — Google Cloud Console → Enable Android Publisher API → Create OAuth Desktop → copy ID+Secret
3. **Play Console permission** — Users & permissions → invite service account → "Reply to reviews"
4. **App Store Connect key** — Users & Access → Keys → Generate (App Manager) → download .p8 → note Issuer ID + Key ID
5. **Cloudflare account** — dash.cloudflare.com (free)

### Phase 2: Sheet (45min)

1. Tạo Sheet mới → đặt tên "Migii JLPT Review Bot"
2. Tạo 7 tabs theo `sheet-content.md`
3. Điền Config tab với credentials
4. Setup data validation, conditional formatting, protection

### Phase 3: Content (3-4h)

1. **⚠️ Verify bug status trước** — Grammar/Theory bug đã fix chưa? Audio re-record xong chưa?
2. Điền Reply Templates (18 scenarios) — thay `[support email]` bằng email thực
3. Điền Brand Voice với market-specific rules
4. Điền ASO Master (24 keywords, 6 markets)

### Phase 4: Deploy (2-3h)

1. Cloudflare: deploy `cloudflare-jwt-signer.js` → set 4 secrets → copy URL
2. Apps Script: paste `Code.gs` → add OAuth2 library → save
3. Run `startOAuth()` → authorize Google Play
4. Deploy: Web app → Execute as Me → **Anyone** → Deploy
5. Run `setupWeeklyTrigger()`

### Phase 5: Test (1-2h)

1. **testSend()** — verify config reader + menu
2. **testLanguage()** — verify 9 language cases
3. **testSkipRules()** — verify 5 skip cases
4. **Menu → Fetch now** — verify real reviews appear
5. **Approve 1 safe review (5★)** → Menu → Post approved → verify trên store
6. **Menu → Generate stats** — verify Analytics tab

### Phase 6: Go Live

- Dry run 1 tuần: auto-fetch Thursday 9am → team review → post manually
- Sau 1-2 tuần: tin tưởng AI draft → approve nhanh hơn

---

## Sheet Columns (A–T)

| Col | Field | Bot điền | User điền |
|---|---|---|---|
| A | review_id | ✅ | |
| B | platform | ✅ | |
| C | review_date | ✅ | |
| D | author | ✅ | |
| E | rating | ✅ | |
| F | review_text | ✅ | |
| G | review_vn | ✅ | |
| H | detected_lang | ✅ | |
| I | scenario | ✅ | |
| J | sentiment | ✅ | |
| K | needs_reply | ✅ | ✅ (override) |
| L | draft_reply | ✅ | ✅ (edit) |
| M | draft_vn | ✅ | |
| N | status | ✅ | ✅ (approve) |
| O | posted_at | ✅ | |
| P | error_note | ✅ | |
| Q | device_info | ✅ (GP only) | |
| R | app_version | ✅ (GP only) | |
| S | edited_reply | | ✅ (override draft) |
| T | confidence | ✅ | |

**Approval flow:**
1. Bot fetch → status = `pending`
2. User đọc review_vn + draft_vn → quyết định
3. OK → đổi status thành `approved` (hoặc gõ edited_reply trước)
4. Không cần → đổi status thành `skipped`
5. Menu → Post approved → bot post tất cả `approved` rows

---

## Troubleshooting

| Vấn đề | Fix |
|---|---|
| Fetch 0 reviews (Play) | Chỉ fetch 7 ngày gần nhất — limit cứng của Google |
| OAuth error 403 | Google Cloud → APIs & Services → Enable Android Publisher API |
| ASC JWT fail | Check 4 secrets trong CF Worker. .p8 paste đúng format (cả BEGIN/END) |
| Deploy xong bot im | Chọn "Anyone" KHÔNG PHẢI "Anyone with Google account" |
| Trigger quá nhiều | Run setupWeeklyTrigger() — tự cleanup triggers cũ |
| Gemini 429 | Free tier 15 RPM / ~1500 RPD. Đợi reset hoặc upgrade |
| Reply > 350 chars (Play) | Bot tự compress. Nếu vẫn fail → check error_note cột P |
| Language detect sai | Báo để update detectLanguage() regex |

---

## ⚠️ Rules bất biến

1. **Redeploy code** → "Manage deployments → Edit → New version". KHÔNG "New deployment"
2. **Deploy access** → "Anyone" (KHÔNG "Anyone with Google account")
3. **Dedup** → review_id là unique key. Bot tự check — không duplicate
4. **edited_reply > draft_reply** → Nếu user gõ cột S, bot post cột S thay vì L
5. **ASO chỉ positive** → Keywords chỉ lồng vào reply 4-5★. Không bao giờ vào negative

---
## Related Documents
- [[docs/migii-review-bot/sheet-content.md]] — Hướng dẫn điền nội dung Sheet
- [[docs/migii-review-bot/SPEC-web-app.md]] — Spec kỹ thuật web app
- [[review-bot-web/README.md]] — Quy trình operator
