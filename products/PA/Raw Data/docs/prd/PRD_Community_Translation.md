# PRD — Cộng đồng dịch Panji (bản dịch + câu ví dụ do cộng đồng đóng góp)

**Status**: Draft — **KHÔNG gated kỹ thuật** · ⚠️ cần cập nhật ToS (license UGC) trước khi mở public. **Handoff-ready.**
**Author**: PM (draft) · **Last Updated**: 2026-08-20 · **Version**: 0.1
**Stakeholders**: flutter-expert (Eng), backend/Firestore, ui-designer, legal (ToS/license), retention-skill-app
**Roadmap**: nhánh Community / Contextual Learning. Gộp 2 hướng founder chốt (2026-08-20): **A. Bản dịch cộng đồng** + **B. Kho câu ví dụ cộng đồng** = **1 lớp UGC, 2 kiểu đóng góp**.

## 0. Tính năng hoạt động thế nào (ĐỌC TRƯỚC — viết đơn giản)

**Vấn đề:** máy dịch (eUp) cho bản **đúng nghĩa nhưng nhạt/trơ sắc thái** — thoại anime, thành ngữ, câu lịch sự/suồng sã thì máy dịch trật tông. Người học không biết "câu này ngoài đời nói sao cho tự nhiên". Và mỗi từ chỉ có vài câu ví dụ.

**Ý tưởng:** để **người học giỏi hơn góp vào** ngay trong app — (A) **bản dịch hay hơn** cho một câu, (B) **câu ví dụ** cho một từ — cả cộng đồng cùng hưởng. Bản máy dịch **luôn hiện làm nền** (không bao giờ trống), cộng đồng chỉ **thêm bản tốt hơn** bên cạnh; bản nào nhiều vote nhất nổi lên.

**Chạy thế nào:**

*Kiểu A — góp bản dịch (ví dụ câu お前もう帰れ):*
1. Dịch → máy hiện "🤖 Cậu về đi" (đúng nhưng nhạt).
2. Dưới có mục **「👥 Bản dịch cộng đồng」**: "😤 Biến về đi! *(tông: suồng sã/anime)* — 👍 42". User bấm 👍, hoặc **「Góp bản dịch」** → gõ bản của mình + chọn **tông** (chuẩn/lịch sự/suồng sã-anime).
3. Bản nhiều vote nhất hiện đầu, kèm **tên người góp** (sau khi link tài khoản).

*Kiểu B — góp câu ví dụ (trong Word Detail của từ 約束):*
1. Từ 約束 (lời hứa) → mục **「👥 Câu ví dụ cộng đồng」** hiện câu người khác góp: 「約束を守る」→ "giữ lời hứa".
2. User **「Góp câu ví dụ」** → gõ câu + bản dịch → vào kho chung, feed thẳng vào **ví dụ ngữ cảnh** (card_examples) của mọi người khi học từ đó.

**Ai cũng XEM được không cần đăng nhập; muốn GÓP/VOTE mới cần link tài khoản** (chống spam). Điểm ngữ pháp/câu mình góp gặp lại lúc ôn SRS → app nhắc nhẹ "câu bạn góp đã giúp N người".

**Hết. Toàn bộ feature = (A) góp/vote bản dịch hay hơn cho câu + (B) góp/vote câu ví dụ cho từ, cùng 1 lớp cộng đồng (đăng nhập để góp, vote, kiểm duyệt).** Phần dưới là kỹ thuật/vận hành.

---

> **Nguồn chân lý code (reuse — KHÔNG dựng hạ tầng mới):**
> - **Đường ghi UGC:** `lib/data/models/feedback_entry.dart` + `feedback_service.dart` + `firestore_sync_service.dart` = pattern **local-first (SQLite offline) → best-effort sync Firestore `{col}/{autoId}` kèm `uid` server-side**. Nhân template này cho `community_translations` / `community_examples`.
> - **Danh tính:** `FirestoreSyncService` — **anonymous-first + link tài khoản** (email/Google/Apple), có `isAnonymous` getter + `currentUid`. → gate GÓP/VOTE sau khi link; CONSUME cho anonymous.
> - **Điểm bám A:** `lib/features/translate/translate_screen.dart` (khối bản dịch câu) · **B:** `word_detail_sheet.dart` + `lib/widgets/card_example_feedback.dart` (user đã góp ý trên câu ví dụ) + `card_examples` DAO (`app_database.dart:466`).
> - **Tông sắc thái (A):** liên kết concept Register-bridge (v2.5d) — tag tông = chuẩn/lịch sự/anime.
> - **Kill-switch:** RemoteConfig (đã có `firebase_remote_config`) → `community_enabled`.

---

## 1. Problem / JTBD
- **Máy dịch thua sắc thái/tông** (register) — đúng job người Đài mê anime đã tự nêu (Dcard: "anime あなた 真的很沒禮貌"). MT cho literal; con người cho tự nhiên/đúng tông.
- **Ví dụ ngữ cảnh mỏng** — Contextual Learning (v2.5) mạnh khi có nhiều câu thật; kho câu cộng đồng làm giàu cho mọi người.
- **Moat dữ liệu:** kho **bản dịch người-sửa + câu ví dụ** là tài sản đối thủ MT thuần không có; củng cố chất lượng sản phẩm dài hạn.

**JTBD:** "Khi máy dịch chưa 'ra chất', cho tôi thấy **người thật dịch câu này thế nào** (và đúng tông nào), và cho tôi **góp phần mình** để người sau đỡ khổ." **Emotion:** thuộc về một cộng đồng + tự hào đóng góp ("câu tôi góp giúp người khác").

## 2. Thesis + Feasibility (có bài học tiền lệ)
Community dịch UGC **sống được nếu tránh 4 cái chết** đã có tiền lệ — và Panji có sẵn hạ tầng + lợi thế "nền MT không bao giờ trống".

| Bài học (nguồn) | Áp dụng vào Panji |
|---|---|
| **Duolingo Immersion CHẾT** vì monetize bằng bán lại bản dịch crowd (chất lượng không đủ bán) | **KHÔNG bán data.** Định vị = retention/chất lượng; ROI đo bằng engagement/retention, không phải doanh thu data. |
| **Tatoeba BỀN**: ownership từng câu + tách quản-lý-nội-dung khỏi quản-lý-user + grace-period consensus + license mở | Copy nguyên: user sửa/xóa của mình; report nội dung tách report user; **grace-period** (N ngày không phản đối → áp dụng) thay vì chờ đủ vote. |
| **Cold-start** (Glosbe/Reverso seed corpus trước, đừng ra mắt trống) | **Nền = bản MT eUp luôn có** → không bao giờ trống. Tùy chọn seed từ Tatoeba (CC-BY) cho từ phổ biến. |
| **Lang-8 CHẾT vì spam/bot** (team nhỏ không kham nổi) | **Chống spam từ ngày 1**: gate góp/vote sau link tài khoản + rate-limit + heuristic account mới. |
| Consume ma sát 0 / contribute ma sát cao hơn (Anki) | Xem không cần đăng nhập; góp/vote cần link. |
| License UGC phải rõ trong ToS | **Dependency: cập nhật ToS** (license non-exclusive + cấm copyright verbatim). |

**Feasibility kỹ thuật: CAO** — auth + Firestore + đường ghi UGC + card_examples + Register-tag đều đã có.

## 3. Nguyên tắc thiết kế (chốt từ research)
1. **Nền MT luôn hiện** (A) / **ví dụ của user luôn hiện** (B) → cộng đồng chỉ *thêm biên*, không bao giờ màn hình trống.
2. **Micro-contribution** — 1 bản dịch câu / 1 câu ví dụ. KHÔNG sửa đoạn dài.
3. **Consume = anonymous; Contribute/Vote = link tài khoản.**
4. **Grace-period + vote** (không phải chờ đủ N vote): bản mới hiện ngay dưới nhãn "mới góp"; đủ vote/không bị report trong N ngày → thành "được cộng đồng chọn".
5. **Tag tông sắc thái khi góp A** (chuẩn/lịch sự/suồng sã-anime) → bảo vệ bản "đúng tông" khỏi bị bản "an toàn mà nhạt" đè.
6. **Ownership** — người góp sửa/xóa của mình; report tách 2 loại (nội dung vs hành vi).
7. **Attribution công khai** (tên sau khi link) + **vòng SRS** ("câu bạn góp giúp N người") = động lực, không cần hệ điểm phức tạp v0.1.
8. **KHÔNG bán lại data**; license UGC minh bạch trong ToS.

## 4. Scope
- **A. Bản dịch cộng đồng** (translate_screen): dưới bản MT → list bản cộng đồng (top-voted + tag tông) · nút Góp (text + chọn tông) · vote · report.
- **B. Câu ví dụ cộng đồng** (word_detail): list câu ví dụ cộng đồng cho từ · nút Góp (câu + dịch) · vote · report · feed vào `card_examples` khi lưu từ.
- **Lớp chung:** contribution model (local+Firestore) · identity gate (link để góp) · voting + grace-period · moderation (report/rate-limit/kill-switch) · attribution · license ToS.
- **Out of scope v0.1:** long-form correction, Q&A hỏi-đáp (hướng C — hoãn), hệ reputation điểm số phức tạp, chat/DM, bán/export data.

## 5. Implementation guide
### 5.1 Firestore schema
- `community_translations/{autoId}`: `{ sentenceKey (hash chuẩn hóa của câu nguồn + langPair), sourceLang, targetLang, suggestion (text), toneTag (standard|polite|casual_anime), uid, displayName?, upvotes (int), reportCount (int), status (pending|accepted|hidden), createdAt (server) }`.
- `community_examples/{autoId}`: `{ wordKey (surface+lang), exampleText, translation, uid, displayName?, upvotes, reportCount, status, createdAt }`.
- `votes/{uid}_{itemId}` hoặc map — 1 uid 1 vote/item (chống nhồi vote).
- **Query:** index theo `sentenceKey` (A) / `wordKey` (B) + orderBy upvotes. Chỉ tải khi user mở câu/từ đó (không prefetch).
### 5.2 Contribution write path (reuse FeedbackEntry pattern)
- Local mirror bảng `community_contrib` (offline-safe, `synced` flag) → sync Firestore. Server-side rule gắn `uid` + `createdAt` (như feedback).
- **Gate:** nếu `isAnonymous` → mở sheet "Link tài khoản để góp" (Google/Apple/email) trước submit/vote.
### 5.3 Voting + grace-period
- Bản mới: `status=pending`, hiện dưới nhãn "🆕 mới góp". Cron/Cloud Function (hoặc client-side threshold): sau N ngày không `reportCount>ngưỡng` và `upvotes≥quorum thấp` → `status=accepted` (nổi lên đầu). 1 uid 1 vote.
### 5.4 Moderation
- **Report** 2 loại: nội dung (sai/rác/copyright) vs hành vi (spam user). `reportCount≥ngưỡng` → auto `status=hidden` chờ review.
- **Rate-limit** submit/vote theo uid (Firestore rules + client). Account mới < X ngày → giới hạn chặt hơn.
- **Copyright filter:** cảnh báo + report riêng cho "câu trích nguyên văn phim/sách".
- **Kill-switch** RemoteConfig `community_enabled` (mặc định off tới khi ToS xong).
### 5.5 UI
- A: section dưới bản dịch (AppColors token) — card bản cộng đồng + tag tông (chip) + 👍 count + Góp/Report. B: section trong word_detail cạnh card_examples.
- Attribution: `displayName` (sau link) hoặc "Ẩn danh".
### 5.6 License / ToS (dependency)
- ToS thêm điều khoản: user đóng góp cấp Panji license **non-exclusive, worldwide, sublicensable** để hiển thị, cải thiện sản phẩm (gồm cải thiện dịch máy nội bộ); **cấm** nội dung vi phạm bản quyền. Cân nhắc cho user chọn CC-BY/CC0 (minh bạch, hút reuse).

## 6. Files — reuse vs new
| File | reuse/new |
|---|---|
| `community_service.dart` (submit/vote/fetch/report + local mirror) | **new** |
| `community_translations` / `community_examples` (Firestore) + rules | **new** |
| bảng local `community_contrib` (+ migration nhỏ) | **new** |
| `feedback_entry.dart` / `feedback_service.dart` / `firestore_sync_service.dart` | reuse (pattern + uid/auth) |
| `translate_screen.dart` | edit (section A) |
| `word_detail_sheet.dart` / `card_example_feedback.dart` / `card_examples` | edit/reuse (section B + feed) |
| auth link sheet (Google/Apple/email) | reuse (đã có sign_in deps) |
| RemoteConfig | reuse (`community_enabled`) |

## 7. Data model
- Firestore (nguồn chân lý cộng đồng) + local mirror `community_contrib` (offline-safe). Migration nhỏ thêm 1 bảng local. Feed B → dùng `insertCardExample` sẵn có (idempotent).

## 8. Acceptance Criteria
1. Câu お前もう帰れ → hiện bản MT + (nếu có) bản cộng đồng top-voted kèm tag tông; Góp/Vote hoạt động sau khi link tài khoản.
2. Từ 約束 → hiện câu ví dụ cộng đồng; Góp câu → xuất hiện (pending) + feed được vào card_examples khi lưu từ.
3. Anonymous **xem được** nhưng bấm Góp/Vote → mở sheet link tài khoản.
4. 1 uid = 1 vote/item; report ≥ ngưỡng → item ẩn; rate-limit chặn spam submit.
5. Kill-switch `community_enabled=false` → ẩn toàn bộ UI cộng đồng sạch.
6. `flutter analyze` sạch; `check_i18n` PASS 18 locale; **KHÔNG auto-upload câu nào khi user chưa bấm Góp** (opt-in publish).

## 9. Analytics (snake_case; impression+action+exit; KHÔNG log nội dung câu)
`community_section_shown {type, has_items}`, `community_contrib_submit {type, tone?}`, `community_vote {type}`, `community_report {type, reason}`, `community_link_prompt_shown`, `community_link_completed`.

## 10. i18n (×18, + zh-TW) — nhãn section, tag tông, nút Góp/Vote/Report, sheet link tài khoản, nhãn "mới góp/được chọn/ẩn danh", vòng SRS nudge. `check_i18n` bắt buộc.

## 11. Blockers / Dependencies
- ⚠️ **ToS/license UGC** — cần cập nhật + founder/legal duyệt **trước khi bật public** (kill-switch off tới lúc đó). KHÔNG kỹ thuật nhưng chặn ra mắt.
- Firestore security rules (chống nhồi vote/spam, chỉ owner sửa của mình) + (tùy) 1 Cloud Function cho grace-period/auto-hide.
- Không đụng Blocker F (chạy trên mọi cặp dịch hiện có).

## 12. Open Questions
1. Grace-period + quorum bao nhiêu (N ngày / bao nhiêu vote) cho hợp lượng user hiện tại? (bắt đầu conservative, chỉnh qua RemoteConfig.)
2. Seed cold-start: có nạp Tatoeba (CC-BY) cho từ phổ biến (B) không, hay để MT-nền là đủ (A)?
3. Bắt buộc link tài khoản để góp, hay cho góp ẩn danh có giới hạn rồi nudge link? (đề xuất: bắt link — chống spam mạnh hơn, đúng bài học Lang-8.)
4. Moderation nhân lực: ai review hàng `hidden`/report giai đoạn đầu (founder/CS?) — cần quy trình trước khi mở.
5. Có cho user chọn license (CC-BY/CC0) như Tatoeba để hút reuse không, hay 1 license mặc định cho gọn?

## 13. ⚠️ Gotchas / lưu ý
- **Opt-in publish:** chỉ khi user bấm "Góp" mới đẩy câu lên public — KHÔNG auto-upload câu user đang dịch (giữ đúng rule no-logging-user-text + quyền riêng tư).
- **Chống spam từ ngày 1** (Lang-8 chết vì bot) — gate link + rate-limit, không đợi "lớn rồi tính".
- **KHÔNG monetize bằng bán data** (Duolingo Immersion) — đo bằng retention/engagement.
- **Tag tông** để bản "đúng tông" không bị bản "nhạt an toàn" đè — đây chính là giá trị khác biệt.
- **Copyright filter** cho câu trích phim/sách (Tatoeba coi là lý do xóa chính thức).
- **Kill-switch** phải ẩn sạch UI (không rác nửa vời) khi off.
- i18n 18 (+zh-TW) · AppColors token · **code-reviewer hard gate** · Firestore rules review (security).

## 14. Build sequence (CLAUDE.md)
1. Firestore schema + rules (`community_translations`/`community_examples`/`votes`) + kill-switch `community_enabled` (off).
2. `community_service.dart` + bảng local `community_contrib` (reuse FeedbackEntry/sync pattern) + identity gate (link tài khoản).
3. Section A trong `translate_screen` (list + góp + tag tông + vote + report).
4. Section B trong `word_detail_sheet` (list + góp + vote + report) + feed `card_examples`.
5. Grace-period/auto-hide (client threshold hoặc Cloud Function) + rate-limit.
6. ToS/license update (legal) → i18n ×18 → analytics → code-reviewer → sim (góp/vote/report/link, kill-switch on/off).
