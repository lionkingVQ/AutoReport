# YÊU CẦU — Funnel Mining Tracking (session → translate blind spot)

**Cho:** session `Bamii_Product development`
**Ngày:** 2026-08-19 · **Ưu tiên:** cao · **Loại:** analytics instrumentation (không đổi business logic)
**Nền:** [docs/MAIN_FUNNELS.md](../MAIN_FUNNELS.md) · registry [docs/ANALYTICS_EVENTS.md](../ANALYTICS_EVENTS.md)

---

## 1. Bối cảnh & mục tiêu

Funnel 0 (Master Activation) rớt nặng nhất ở **`session_start → translate_success` (~77%)**.
Giữa 2 mốc này là **vùng mù**: không event nào cho biết user **có gõ không**, **bấm nút gì
ở Home**, hay **thoát trong 5s**. Cần 4 event để lấp, dựng micro-funnel:

```
session_start → home_engaged_5s → translate_input_focus → translate_first_char → translate_request → translate_success
```

**3 câu hỏi cần trả lời:**
1. User có **gõ** (typing) vào ô dịch không? → `translate_input_focus` + `translate_first_char`
2. Lần đầu vào Home user **bấm nút nào khác**? → `home_first_action`
3. Tỷ lệ **churn trong 5s** đầu? → `home_engaged_5s` (session_start không kèm event này = churn)

> Q3 đã có số proxy từ data hiện tại (~16.7% session span <5s) nhưng không chính xác;
> `home_engaged_5s` cho tín hiệu positive chuẩn.

---

## 2. Phạm vi

**LÀM:** thêm đúng **4 event** dưới đây + method trong `AnalyticsService` + cập nhật registry.
**KHÔNG:** đổi logic dịch/debounce, không thêm UI, không đụng `translate_request/success`
(đã đúng). Tất cả **metadata-only** — tuyệt đối KHÔNG log text người dùng.

---

## 3. Spec từng event

Tất cả method theo đúng style hiện có trong `lib/core/analytics/analytics_service.dart`
(`Future<void> logXxx(...) => _log('name', {...})`, đi qua `_log` để seam bắt được).

### 3.1 `home_engaged_5s` — trả lời Q3 (churn 5s)
- **Ý nghĩa:** user còn ở foreground ≥5s kể từ khi vào Home session này.
- **Params:** `is_first_session` (bool) — true nếu là session đầu đời (derive từ setting đã có,
  vd `onboarding_complete` vừa set / cờ `engaged_once`; nếu khó thì bỏ param, segment sau bằng `first_open` ở BQ).
- **Fire ở:** `lib/features/home/home_shell.dart` `_HomeShellState`.
  - Arm `Timer(Duration(seconds:5), …)` ở `initState` **và** re-arm trong
    `didChangeAppLifecycleState(resumed)` (đã có sẵn block resumed).
  - Callback: nếu `mounted` và app còn foreground → fire **1 lần/session** (guard cờ `_engaged5sLogged`,
    reset cờ ở `resumed`).
  - Cancel Timer ở `dispose` và khi rời foreground (paused) để tránh fire nhầm.
- **Method:**
  ```dart
  Future<void> logHomeEngaged5s({required bool isFirstSession}) =>
      _log('home_engaged_5s', {'is_first_session': isFirstSession});
  ```

### 3.2 `home_first_action` — trả lời Q2 (nút đầu tiên)
- **Ý nghĩa:** hành động **đầu tiên** user thực hiện ở Home mỗi session.
- **Params:**
  - `action` (String enum): `translate_focus` | `tab_decks` | `tab_review` | `tab_premium` |
    `tab_content` | `ocr` | `ar` | `voice` | `sample` | `clipboard` | `history` | `lang_pick`
  - `secs_since_start` (int): giây kể từ khi vào Home session (dùng `_sessionStartMs` lưu ở
    `initState`/`resumed`).
- **Guard idempotent (QUAN TRỌNG):** đặt cờ **trong `AnalyticsService`** để mọi call-site không phải
  phối hợp — chỉ **lần gọi đầu/session thắng**:
  ```dart
  bool _homeFirstActionLogged = false;
  void resetHomeFirstAction() => _homeFirstActionLogged = false; // gọi ở resumed
  Future<void> logHomeFirstAction({required String action, required int secsSinceStart}) async {
    if (_homeFirstActionLogged) return;
    _homeFirstActionLogged = true;
    await _log('home_first_action', {'action': action, 'secs_since_start': secsSinceStart});
  }
  ```
  Reset ở `didChangeAppLifecycleState(resumed)` (cùng chỗ reset các cờ session khác).
- **Call-site:** gọi `logHomeFirstAction(...)` tại các điểm tương tác đầu (lần đầu thắng):
  - Tab switch: `home_shell` `switchTab` → `tab_decks/review/premium/content` theo index (1/2/3/4).
  - `translate_input_focus` path (§3.3) → cũng gọi với `action:'translate_focus'`.
  - OCR (`_onCameraTap`), AR (`ArCameraScreen.show`), voice (`_onMicTap`), sample
    (`onSampleTap`), clipboard (`logClipboardTranslateTap` chỗ đó), history open, lang pick
    (`_handlePickSource/Target`). Mỗi chỗ thêm 1 dòng `logHomeFirstAction`.
  - *Nếu muốn giảm scope v1:* chỉ cần **tab switch + translate_focus** là đủ trả lời câu hỏi cốt lõi
    (họ bỏ đi tab khác hay ở lại ô dịch). Các action nút phụ là nice-to-have.

### 3.3 `translate_input_focus` — trả lời Q1 (có đụng ô dịch)
- **Ý nghĩa:** user tap thật vào ô nhập nguồn (không tính auto-focus lúc mở màn).
- **Params:** none.
- **Fire ở:** `lib/features/translate/translate_screen.dart` `_SourceTextField` — TextField
  `onTap` (hiện ~line 766, đã có `onTap` bump `translateIntentSignalProvider`). Thêm 1 dòng
  analytics cạnh đó. `onTap` chỉ fire khi tap thật → đúng ý.
- **Method:**
  ```dart
  Future<void> logTranslateInputFocus() => _log('translate_input_focus');
  ```
- Đồng thời gọi `logHomeFirstAction(action:'translate_focus', secsSinceStart: …)` (cần đường
  lấy secsSinceStart — có thể để home_shell cung cấp qua provider/callback, hoặc v1 truyền 0 nếu
  translate screen không có mốc start; ưu tiên đúng `action`, `secs` để 0 nếu khó).

### 3.4 `translate_first_char` — trả lời Q1 (có GÕ thật)
- **Ý nghĩa:** nội dung ô nguồn chuyển **rỗng → có ký tự** (một "typing episode").
- **Params:** `source_lang` (String) — **CHỈ mã ngôn ngữ**, KHÔNG ký tự/nội dung.
- **Fire ở:** `translate_screen.dart` `_onTextChanged` (line 120). Thêm state `bool _hadText`:
  - Khi `text.isNotEmpty && !_hadText` → set `_hadText=true` → fire.
  - Khi `text.isEmpty` → reset `_hadText=false` (cho phép đếm episode mới nếu user xoá hết rồi gõ lại;
    hoặc giữ 1-lần/màn tùy quyết định — mặc định 1 lần/episode).
- **Method:**
  ```dart
  Future<void> logTranslateFirstChar({required String sourceLang}) =>
      _log('translate_first_char', {'source_lang': sourceLang});
  ```

---

## 4. Tuân thủ (bắt buộc pass)

- **KHÔNG log text user.** `translate_first_char` chỉ mang `source_lang`. Không có param nào chứa
  `text/query/content/word/...` (blacklist của `scripts/check_analytics.sh`).
- Mọi event đi qua `_log()` (không gọi thẳng `logEvent`).
- Event name `snake_case`.
- Bool param OK (đã có `_sanitize` coerce bool→1/0).

---

## 5. Cập nhật registry & doc (bắt buộc)

- `docs/ANALYTICS_EVENTS.md`: thêm 4 event vào nhóm phù hợp (Translate funnel / Onboarding-Habit)
  + ghi chú micro-funnel.
- `docs/MAIN_FUNNELS.md`: thêm mục "Micro-funnel: session → translate" với 6 bước ở trên + mapping
  câu hỏi. Thêm 1 file SQL `sql/funnels/05_session_to_translate.sql` (ordered funnel qua các event
  mới) theo đúng khuôn 5 file hiện có (có `${TESTER_PREDICATE}`).
- `scripts/analytics_orphans_baseline.txt`: 4 method mới **phải có call-site** (nếu để orphan sẽ gãy
  `check_analytics` — đó là ý đồ; đừng thêm vào baseline).

---

## 6. Verify (bắt buộc trước khi xong)

1. `flutter analyze` sạch.
2. `./scripts/check_analytics.sh` pass (name snake_case, qua `_log`, không PII, không orphan mới).
3. `test/analytics_funnel_contract_test.dart`: thêm assert cho 4 event mới (đúng name + params,
   `translate_first_char` KHÔNG rò text — test truyền source text giả, assert chỉ có `source_lang`).
4. `flutter test test/analytics_funnel_contract_test.dart` pass.
5. Sim: mở app → đợi 5s (thấy `home_engaged_5s`), tap ô dịch (`translate_input_focus` +
   `home_first_action:translate_focus`), gõ 1 ký tự (`translate_first_char`), thử vào tab Decks
   trước để thấy `home_first_action:tab_decks`. Verify qua Firebase DebugView hoặc `debugEventSink`.

---

## 7. Acceptance criteria

- [ ] 4 event fire đúng chỗ, đúng params, **1 lần/session** với `home_engaged_5s` & `home_first_action`.
- [ ] Không rò text user (contract test chứng minh).
- [ ] `check_analytics` + `analyze` + contract test pass.
- [ ] `ANALYTICS_EVENTS.md` + `MAIN_FUNNELS.md` + `sql/funnels/05_*.sql` cập nhật.
- [ ] Micro-funnel query chạy được (dry-run validated) trên `analytics_546420544`.

---

## 8. Build / ship

- **Fold chung build với `is_tester` flag** đang chờ (đã code, chưa ship) → 1 lần build ăn cả 2.
- Event chỉ đóng dấu **từ bản có code này trở đi** (không hồi tố) → ship sớm để bắt đầu tích data.
- Bump build number (không bump marketing version — vẫn trong chu kỳ 2.10.4 pre-release, theo rule
  versioning trong CLAUDE.md).

---

## 9. Team sequence (theo CLAUDE.md — KHÔNG skip)

flutter-expert (implement) → **code-reviewer (hard gate)** → Evidence Collector (sim verify) →
cập nhật `AGENTS.md`. Analytics-only change nên bỏ qua retention-skill/ui-designer.
