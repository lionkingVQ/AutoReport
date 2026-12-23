# PRD — In-App Support Chat (Founder ↔ User)

*Author: Alex (PM). 2026-08-13. Grounded on: CLAUDE.md, PRD_Feedback.md, `feedback_service.dart`, `firestore_sync_service.dart`, `firestore.rules`, `settings_screen.dart`, `analytics_service.dart`.*
*Status: Draft — Tier A committed, Tier B deferred (backend gap).*

---

## 1. Problem / JTBD

Panji đang trên TestFlight/soft-launch. Kênh nghe user hiện tại (`feedback` + `surveys`) là **một chiều, write-only** — user bắn góp ý đi, không bao giờ nhận lại phản hồi, và founder chỉ đọc trên Firestore console. Không có **đối thoại**. Với một app freemium giai đoạn đầu, mất khả năng hỏi lại "bạn gặp lỗi ở màn nào?" hay trả lời "đã fix ở bản sau" là mất phần lớn giá trị của mỗi tín hiệu user.

**JTBD:**
- **User:** "Khi tôi gặp bug / có câu hỏi / muốn góp ý, tôi muốn nhắn thẳng cho người làm app và **nhận được trả lời** — ngay trong app, không cần email hay rời app."
- **Founder:** "Khi user nhắn, tôi muốn đọc & **trả lời tay** (không bot AI) mọi hội thoại **bên trong app** bằng một tài khoản admin — không cần Firebase console, không cần Intercom."

Mô hình đã chốt (KHÔNG mở lại): (1) **Human support** — founder tự trả lời. (2) **Firestore-backed + in-app admin screen**.

**Downstream (KHÔNG phải app code, chỉ ghi nhận):** feedback từ chat → `docs/ROADMAP.md` → prioritize → PRD. Đây là quy trình founder + Claude thủ công.

---

## 2. Goals & NSM

NSM của Panji là **words-learned + sessions/week** (giá trị học + tần suất). Chat **không** trực tiếp đẩy NSM — nó là **insight + retention channel gián tiếp**:

- Một user được founder trả lời trong <24h có xác suất ở lại cao hơn hẳn user bị bỏ lơ (tín hiệu "app này có người thật đứng sau"). Đây là đòn bẩy **retention** ở giai đoạn <1k user — nơi mỗi user rời đi là mất tín hiệu vô giá.
- Mỗi hội thoại là input trực tiếp cho roadmap → rút ngắn vòng discovery → feature sát pain thật hơn → NSM tăng qua đúng thứ user cần.

**Success signals (Tier A, 60 ngày sau ship):**

| Goal | Metric | Baseline | Target | Window |
|---|---|---|---|---|
| Mở kênh 2 chiều | % user mở chat gửi ≥1 tin | 0% | ≥3% base | 60d |
| Founder responsiveness | Median thời gian tới admin reply đầu | n/a | <24h | liên tục |
| Insight → roadmap | # hội thoại chuyển thành roadmap item/tháng | 0 | ≥4 | mỗi tháng |
| Guardrail | Chat text lọt vào analytics/Crashlytics | 0 | **0** (hard) | liên tục |

---

## 3. User Stories

**User side**
- Là user, tôi muốn mở màn chat từ Settings/Profile và thấy lịch sử hội thoại của mình, để tiếp nối thay vì bắt đầu lại.
- Là user, tôi muốn gõ tin và gửi; nếu offline, tin được xếp hàng và tự gửi khi có mạng (như feedback), để không mất nội dung.
- Là user, khi màn chat đang mở, tôi muốn thấy tin trả lời của founder **hiện live**, để cảm giác như chat thật.
- Là user, tôi muốn thấy trạng thái "chưa đọc" khi founder trả lời (badge trên entry point), để biết có phản hồi.

**Founder / admin side**
- Là admin (đã đăng nhập bằng account allowlist), tôi muốn thấy **Inbox** liệt kê mọi hội thoại, sort theo `updatedAt` giảm dần, với preview tin cuối + badge chưa đọc.
- Là admin, tôi muốn mở một thread, đọc toàn bộ tin, và **trả lời tay** ngay trong app.
- Là admin, tôi muốn thấy metadata non-PII của user (locale, appVersion, platform, lần active cuối) để trả lời có ngữ cảnh — KHÔNG cần biết danh tính.
- Là admin, khi tôi mở thread, `unreadForAdmin` của thread đó reset về 0.

---

## 4. Flow (Tier A — in-app real-time, no push)

**User**
```
Settings/Profile → tile "Chat với đội ngũ" (badge nếu unreadForUser>0)
  → ChatScreen mở
      ├─ Lần đầu: empty state ("Nhắn gì cũng được — bug, câu hỏi, góp ý. Người thật trả lời.")
      └─ Có lịch sử: stream messages (sort createdAt asc), scroll đáy
  → Gõ + gửi:
      1. Optimistic: tin hiện ngay (trạng thái "đang gửi")
      2. Ghi conversations/{uid}/messages/{autoId} (senderRole pinned 'user' bởi rules)
      3. Update conversations/{uid} metadata (lastMessage, lastSenderRole='user',
         updatedAt, unreadForAdmin++, unreadForUser=0)
      4. Offline → xếp hàng local, flush khi resume (tái dùng ý tưởng feedback offline-queue)
  → Khi mở screen: reset unreadForUser=0
  → Founder trả lời → snapshot stream đẩy tin admin vào list LIVE (screen đang mở)
```

**Admin**
```
Settings (chỉ hiện khi currentUid ∈ adminAllowlist) → tile "Admin Inbox"
  → AdminInboxScreen: stream collectionGroup/collection 'conversations'
     sort updatedAt desc → mỗi row: user id ngắn, lastMessage preview,
     locale/appVersion, badge unreadForAdmin
  → Tap thread → AdminChatThreadScreen (reuse chat UI, senderRole='admin')
      1. Reset unreadForAdmin=0
      2. Gõ + gửi reply → messages/{autoId} (senderRole 'admin' cho phép vì admin)
      3. Update metadata: lastSenderRole='admin', updatedAt, unreadForUser++, unreadForAdmin=0
  → User (nếu screen mở) thấy reply live; nếu đóng → badge khi mở lại (Tier A).
     Push thật khi app đóng = Tier B (cần Cloud Function — xem §9).
```

---

## 5. Technical Architecture

### 5.1 Reuse vs New

| Cần | Tái dùng (có sẵn) | Mới |
|---|---|---|
| User identity | `FirestoreSyncService.currentUid`, anonymous auth mỗi launch | — |
| User metadata cho thread | `users/{uid}` (created_at/last_active_at/platform/locale/app_version từ `upsertUserProfile()`) | copy snapshot vào `conversations/{uid}` lúc tạo thread |
| Local-first + best-effort + offline queue | Pattern `FeedbackService` (submit → best-effort remote → `flushUnsynced`) | `ChatService` áp cùng pattern cho messages |
| No-log-user-text | Quy tắc analytics đã có (`feedback_submitted` chỉ metadata) | giữ nguyên — chat text KHÔNG bao giờ vào `_log()` |
| Real-time | `cloud_firestore` (đã dùng) | `.snapshots()` streams |
| Entry point | `settings_screen.dart` `_TapTile` (đang có tile feedback `Icons.chat_bubble_outline`) | tile chat + badge; admin tile gated |
| Analytics | `AnalyticsService._log` snake_case | events mới §7 |
| i18n | `AppStrings` / `.tr(ref)` ×18 | keys mới §8 |
| Design | token AppColors/AppTypography/AppSpacing/AppRadius/AppIcons, dark facade | bubble widget dùng token |
| Push (Tier B) | `firebase_messaging` (dep có), `LocalNotificationService`, `RetentionScheduler` deep-link | **Cloud Function onCreate → FCM** — CHƯA CÓ (blocker) |

### 5.2 Firestore schema

**Một thread / user** (uid = doc id — đơn giản nhất cho solo founder):

```
conversations/{uid}
  lastMessage:      string   (≤200 char, truncate preview)
  lastSenderRole:   'user' | 'admin'
  updatedAt:        serverTimestamp
  unreadForAdmin:   int
  unreadForUser:    int
  locale:           string   (copy từ users/{uid})
  appVersion:       string
  platform:         string
  createdAt:        serverTimestamp

conversations/{uid}/messages/{autoId}
  senderRole:  'user' | 'admin'
  text:        string   (≤2000 char)
  createdAt:   serverTimestamp
```

Lý do 1-thread/user: solo founder, volume thấp, không cần topic threads (xem Open Questions). uid làm doc id → rule owner check cực rẻ.

### 5.3 Security rules (sketch — thêm block vào `firestore.rules`, giữ default-deny cuối)

```
function isAdmin() {
  return request.auth != null
    && request.auth.uid in [
      // AdminAllowlist — founder điền UID ổn định (BLOCKER §9).
      'REPLACE_WITH_FOUNDER_UID'
    ];
  // Nâng cấp về sau: request.auth.token.admin == true (custom claim).
}

match /conversations/{uid} {
  // Owner đọc thread của mình; admin đọc tất cả.
  allow read: if isAdmin() || (request.auth != null && request.auth.uid == uid);
  // Owner tạo/cập nhật metadata thread mình; admin cập nhật tất cả.
  allow create, update: if isAdmin()
    || (request.auth != null && request.auth.uid == uid
        && request.resource.data.lastMessage.size() <= 200);
  allow delete: if isAdmin();

  match /messages/{msgId} {
    allow read: if isAdmin()
      || (request.auth != null && request.auth.uid == uid);

    // Chống spoof senderRole: owner CHỈ được ghi 'user'; admin CHỈ 'admin'.
    allow create: if request.resource.data.text is string
      && request.resource.data.text.size() <= 2000
      && (
        (request.auth != null && request.auth.uid == uid
           && request.resource.data.senderRole == 'user')
        || (isAdmin() && request.resource.data.senderRole == 'admin')
      );
    allow update, delete: if isAdmin();
  }
}
```

Điểm chốt: `senderRole` **pinned bởi rules** theo danh tính người ghi (owner→'user', admin→'admin') — client không tự xưng vai. Size guard 2000 char như block `feedback` hiện có.

### 5.4 Admin identity

- Gate inbox trên `currentUid ∈ adminAllowlist`.
- Allowlist config: **RemoteConfig key** `admin_uids` (CSV) ưu tiên (đổi không cần build lại), fallback compiled constant. Rules cũng phải hardcode cùng UID (rules không đọc RemoteConfig).
- Founder phải cung cấp **UID ổn định** = đăng nhập account thật (Google/Apple/Email đã wired) chứ KHÔNG dùng anonymous UID (anonymous đổi theo install). → **BLOCKER §9**.

### 5.5 Real-time & providers (Riverpod)

- `chatMessagesProvider(uid)` — `StreamProvider` từ `conversations/{uid}/messages` orderBy createdAt asc.
- `chatThreadProvider(uid)` — `StreamProvider` doc metadata (badge unreadForUser).
- `adminInboxProvider` — `StreamProvider` `conversations` orderBy updatedAt desc (chỉ build khi isAdmin).
- `isAdminProvider` — bool từ allowlist.
- `ChatService` (singleton, kiểu FeedbackService): `sendMessage(text)`, `_pushRemote`, `flushUnsynced`, `markUserRead()`, `markAdminRead(uid)`, `sendAdminReply(uid, text)`.

### 5.6 Web Admin console (heywrite.euplabs.net)

Founder muốn trả lời **cả từ web**, không chỉ trong app. Web admin là surface admin **thứ hai** — song song, nhất quán với in-app admin.

**Không đổi data-model / rules.** Web admin nói chuyện với **cùng project `bamii-d8ed4`**, **cùng data `conversations`**, **cùng security rules** (§5.3). Web client đăng nhập bằng chính account founder (Google sign-in) — UID đã nằm trong `admin_uids` → `isAdmin()` cho phép đọc/ghi mọi thread y hệt in-app admin. **Toàn bộ bảo mật nằm ở rules** → web admin **không cần backend server riêng**.

**Stack đề xuất: static SPA self-contained** (plain HTML/JS hoặc framework tí hon) dùng **Firebase JS SDK** (Auth + Firestore realtime `onSnapshot`). Nhẹ, không dính build pipeline của Flutter app, deploy độc lập.
- **Loại Flutter Web** cho admin: nặng, cold load chậm, buộc admin theo chu kỳ build app. Static SPA thắng rõ.
- SPA cần: Firebase web config (`apiKey` v.v. — là **public identifier**, an toàn để ở client; bảo vệ thật là rules), Google sign-in, inbox list (threads sort `updatedAt`), thread view realtime messages, reply box, unread handling + mark-read.
- **Mirror hành vi in-app admin** để 2 surface nhất quán: cùng `senderRole='admin'`, cùng counter `unreadForAdmin`/`unreadForUser`, cùng metadata update (`lastSenderRole`, `updatedAt`). Cả hai chỉ là 2 client khác nhau lên cùng data.

**Admin allowlist dùng chung.** Cùng `admin_uids` (RemoteConfig cho app + hardcode trong Firestore rules). **Một founder UID mở khoá cả hai** surface — không có allowlist riêng cho web.

**Hosting trên heywrite.euplabs.net — 2 lựa chọn:**
1. **(Đề xuất) Firebase Hosting** trên project `bamii-d8ed4` + map subdomain `admin.heywrite.euplabs.net` qua DNS record founder thêm. Cô lập, HTTPS tự động, `firebase deploy --only hosting` gọn.
2. Deploy file tĩnh vào một path (vd `/admin`) trên host đang phục vụ `heywrite.euplabs.net` (founder kiểm soát host đó).

Dù cách nào: **DNS / quyền hosting là của founder → BLOCKER B4**. Ngoài ra Firebase Auth **Authorized domains** phải thêm domain admin đã chọn (nếu không Google sign-in bị chặn). Firestore đã reachable cross-origin qua SDK — không cần config thêm.

**Repo location:** SPA sống ở dir top-level mới `web_admin/` với `firebase.json` hosting target riêng. Build/deploy **độc lập** với chu kỳ release Flutter app.

**Out of scope web admin v1 / open questions:** multi-admin, role management, analytics dashboard, export feedback → **v1 = đọc thread + reply**, hết. Privacy: web admin hiển thị **chat text của user (user content)** — đúng bản chất support, nhưng **phải sau auth** và **không bao giờ index/cache công khai** (no public crawl; noindex).

---

## 6. Acceptance Criteria (Tier A — testable)

1. User signed-in (kể cả anonymous) mở ChatScreen → thấy empty state nếu chưa có tin; thấy lịch sử (asc, scroll đáy) nếu có.
2. Gửi tin → tin hiện optimistic ngay → ghi Firestore `conversations/{uid}/messages` với `senderRole='user'`, `text`, `createdAt` serverTimestamp; metadata thread update (`unreadForAdmin++`, `updatedAt`).
3. Offline gửi → tin xếp hàng, hiện trạng thái "đang gửi"; app resume/online → tự flush; không mất tin.
4. Founder trả lời trong lúc user mở screen → tin admin xuất hiện **live** không cần refresh.
5. Mở ChatScreen → `unreadForUser=0`; badge trên entry point mất.
6. Non-admin KHÔNG thấy tile "Admin Inbox"; nếu cố đọc thread khác → rules từ chối.
7. Admin mở Inbox → threads sort `updatedAt` desc, badge `unreadForAdmin`; mở thread → reset về 0; reply ghi `senderRole='admin'`.
8. Rules: user KHÔNG đọc được `conversations/{otherUid}`; KHÔNG ghi được tin `senderRole='admin'`; tin >2000 char bị chặn.
9. **KHÔNG** message text nào lọt vào analytics params hay Crashlytics breadcrumbs (test contract như `analytics_funnel_contract_test`).
10. Dark mode OK (token, facade). i18n ×18, `check_i18n.sh` pass. `flutter analyze` sạch. Sim test pass.
11. **Web admin:** founder đăng nhập Google trên `admin.heywrite.euplabs.net` bằng UID trong `admin_uids` → thấy inbox (threads sort `updatedAt`), mở thread thấy messages realtime, gửi reply ghi `senderRole='admin'` + update `unreadForUser++`/`unreadForAdmin=0` — nhất quán với in-app admin (cùng data). Non-allowlist UID đăng nhập → rules từ chối đọc thread. Trang sau auth, không index công khai.

---

## 7. Analytics events (snake_case — metadata only, NEVER text)

| Event | Params | Ghi chú |
|---|---|---|
| `chat_opened` | `has_history` (0/1) | impression (user) |
| `chat_message_sent` | `char_count` | action (user) — độ dài, KHÔNG text |
| `chat_message_send_failed` | `reason` | offline/permission |
| `chat_closed` | `messages_in_thread` | exit (user) |
| `chat_admin_inbox_opened` | `thread_count`, `unread_total` | impression (admin) |
| `chat_thread_opened_admin` | `unread_in_thread` | admin mở 1 thread |
| `chat_admin_reply_sent` | `char_count` | action (admin) |
| `chat_offline_flush` | `count` | tin queue được gửi lại |

Thêm `logChatOpened/…` vào `AnalyticsService` theo đúng pattern `_log()`. Mỗi surface có ≥1 impression + 1 action + 1 exit (đúng rule CLAUDE.md analytics).

---

## 8. i18n keys (mới — ×18 locales)

| Key | Dùng ở |
|---|---|
| `chat_settings_entry` | tile Settings/Profile (title) |
| `chat_settings_sub` | subtitle tile |
| `chat_title` | AppBar ChatScreen |
| `chat_empty_title` | empty state heading |
| `chat_empty_body` | empty state body ("Người thật trả lời…") |
| `chat_input_hint` | placeholder ô nhập |
| `chat_send` | nút gửi (a11y label) |
| `chat_sending` | trạng thái optimistic |
| `chat_send_failed_retry` | lỗi + retry |
| `chat_offline_queued` | banner offline |
| `chat_admin_inbox_title` | AppBar Inbox |
| `chat_admin_inbox_empty` | inbox rỗng |
| `chat_admin_reply_hint` | placeholder admin |
| `chat_you_label` / `chat_team_label` | nhãn bubble (nếu cần) |

`check_i18n.sh` là hard gate parity — thêm đủ 18 file `strings_*.dart`.

---

## 9. Blockers / Dependencies

| # | Blocker | Ai giải | Chặn gì |
|---|---|---|---|
| B1 | **Founder admin UID** — đăng nhập account thật (Google/Apple/Email), lấy UID ổn định, điền vào allowlist (RemoteConfig `admin_uids` + rules). | Founder | Admin Inbox không hoạt động tới khi có UID. User-side chat ship được trước. |
| B2 | **Deploy rules** — `firebase deploy --only firestore:rules` với block `conversations`. | Founder/Claude | Không deploy → mọi ghi chat bị default-deny. |
| B3 | **Cloud Function onCreate → FCM (Tier B)** — push khi app đóng. CHƯA TỒN TẠI. | Founder + backend | Tier B only. Tier A chạy không cần B3 (chỉ in-app real-time + badge). |
| B4 | **DNS / hosting access cho web admin** — founder thêm DNS record cho `admin.heywrite.euplabs.net` (hoặc mở path `/admin` trên host hiện tại) + thêm domain vào Firebase Auth **Authorized domains**. | Founder | Web admin không deploy/sign-in được tới khi có. In-app admin + user chat KHÔNG chờ B4. |

---

## 10. Open Questions

1. **Free vs premium?** Khuyến nghị **FREE cho mọi user** — feedback từ user free cũng quý (đa số base là free; chặn sau paywall là tự bịt tai). Ghi nhận để founder chốt.
2. **1 thread vs topic threads?** Tier A = 1 thread/user (đơn giản, hợp solo founder). Topic threads = out of scope tới khi volume ép.
3. **Retention/history limit?** Giữ toàn bộ lịch sử ở Tier A (volume thấp). Cân nhắc cap/archive khi >N tin/user.
4. **Moderation / rate-limit?** Guard size 2000 char + xem xét client-side cooldown (vd ≤1 tin/2s, ≤N tin/phút) chống spam/abuse. Chưa cần server-side rate limit ở Tier A.
5. **Anonymous user gửi chat rồi mất install** → thread mồ côi (uid đổi). Chấp nhận ở Tier A; khuyến khích sign-in để giữ hội thoại (không ép).

---

## 11. Out of Scope (Tier B+ / sau)

- Push notification khi app đóng (Cloud Function onCreate → FCM) — **Tier B**, chặn bởi B3.
- Canned replies / templates cho founder.
- Attachments / ảnh / screenshot trong chat.
- Typing indicators, read receipts chi tiết (chỉ có unread count ở Tier A).
- Multi-agent / nhiều admin, phân công thread.
- In-app tagging hội thoại → roadmap (làm tay ngoài app: chat → `docs/ROADMAP.md`).
- AI bot trả lời (đã loại — human support là quyết định chốt).

---

## 12. Build Sequence

1. **Data + rules**: schema `conversations` + subcollection; thêm block rules `conversations` (senderRole pin, size guard, admin allowlist) → deploy (B2).
2. **Service + providers**: `ChatService` (send/flush/markRead) theo pattern FeedbackService; `chatMessagesProvider`, `chatThreadProvider`, `isAdminProvider`, `adminInboxProvider`.
3. **User ChatScreen**: bubble widget (token, dark), stream list, input + optimistic + offline queue, empty state, reset unreadForUser.
4. **Admin Inbox + Thread**: gate `isAdmin`, inbox sort updatedAt, thread reuse chat UI với `senderRole='admin'`, reset unreadForAdmin.
5. **Entry points**: tile Settings (+ badge unreadForUser); admin tile ẩn nếu không phải admin.
6. **i18n ×18** (§8) → `check_i18n.sh` pass.
7. **Analytics** (§7) — wire, kiểm no-text contract test.
8. **Test sim** (light+dark), `flutter analyze`, code-reviewer gate → build.

**Web admin (song song, độc lập chu kỳ app):** sau bước 1 (rules deploy), dựng SPA trong `web_admin/` (Firebase JS SDK: Auth + Firestore `onSnapshot`) — inbox → thread → reply, mirror in-app admin. Thêm `firebase.json` hosting target; `firebase deploy --only hosting`. Map `admin.heywrite.euplabs.net` (B4) + thêm Authorized domain. Deploy được bất cứ lúc nào, không gắn với release Flutter.

Agent team bắt buộc (CLAUDE.md): Product Manager → retention-skill-app → ui-designer → flutter-expert → code-reviewer (hard gate) → Evidence Collector → deployment-engineer.
