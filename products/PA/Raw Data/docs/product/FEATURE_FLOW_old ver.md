# Panji — Luồng hoạt động các tính năng mới v1.4 → v2.0

**Cập nhật:** 2026-06-22 | **Build:** 2.0.0+12 | **Trạng thái:** code xong, chờ release keys

---

## NSMs & Flywheel

| NSM | Định nghĩa |
|---|---|
| Số lần dịch | `translate_request` event fired |
| Số từ học được | deck_cards saved + SRS ≥1 lần |
| Sessions/week | session ≥1 translate hoặc ≥1 review |

**Flywheel:** Dịch → Save → Ôn SRS → Nhớ → Dịch nhiều hơn

---

## Phase 1 — Acquisition & Habit Seed (v1.4–v1.6)

### v1.4 — Contextual Dịch

**NSM: ↑↑ Số lần dịch**

```
App lên foreground (từ bất kỳ app khác)
  └─ ClipboardDetector kiểm tra clipboard
       ├─ Chứa JA/ZH text → Banner "Dịch ngay" xuất hiện
       │    ├─ Tap "Translate" → auto-fill + submit TranslateScreen
       │    └─ Tap "Dismiss"  → banner ẩn, không hiện lại lần này
       └─ Không có → không làm gì
```

**Analytics fired:** `clipboard_detected`, `clipboard_translate_tap`, `clipboard_dismiss`

---

### v1.5 — Save Conversion

**NSM: ↑↑ Số từ học được**

```
TranslateScreen → ResultCard
  └─ Tap "Save" → SaveToDeckSheet.show()
       └─ User confirm save
            └─ SnackBar "Đã lưu — Review now?"
                 ├─ Tap "Review now" → ReviewScreen (immediate session)
                 └─ Dismiss → trở về TranslateScreen
```

**Analytics fired:** `save_review_now_tap`

---

### v1.6 — Session Habit

**Counter: ↑↑ Sessions/week**

```
getReviewDueBadge() (chạy background khi app lên)
  └─ due > 0
       ├─ iOS app icon badge = due count  (setBadgeCount)
       └─ HomeShell → MicroSessionBanner xuất hiện (indigo pill)
            └─ Tap banner → chuyển sang Review tab
```

**Analytics fired:** `micro_session_banner_tap`

---

## Phase 2 — Engagement Depth (v1.7–v2.0)

### v1.7 — Translate History & Auto-Save

**NSM: ↑ Số từ học + ↑ Số lần dịch (loop)**

```
TranslateScreen
  ├─ HistorySection (tab phía dưới ResultCard)
  │    ├─ Search theo từ/deck/date
  │    ├─ Mỗi row: từ + ngày dịch + nút bookmark_add
  │    │    └─ Tap bookmark → SaveToDeckSheet trực tiếp
  │    └─ Scroll = lazy load
  │
  └─ ResultCard khi source text đã dịch ≥3 lần + chưa save:
       └─ RepeatSuggestionBanner "Đã dịch 3 lần — muốn học không?"
            ├─ Save → SaveToDeckSheet → invalidate provider
            └─ Skip → banner ẩn (dismissed flag, reset nếu text mới)
```

**Analytics fired:** `history_search`, `history_quick_save_tap`, `repeat_suggestion_shown`, `repeat_suggestion_save_tap`, `repeat_suggestion_dismiss`

---

### v1.8 — Premium & Profile Tab Always-Visible

**NSM: (paywall exposure → future ↑ Revenue)**

```
HomeShell — 5-tab bottom nav:
  [0] Translate   [1] Review   [2] Saved   [3] Premium   [4] Profile

Tab Premium (index 3):
  └─ PaywallScreen.tab()  (isTab = true)
       ├─ Không có skip timer
       ├─ Không pop khi purchase/restore (IndexedStack — không có Navigator.pop)
       └─ Tap "Upgrade" → RevenueCat purchase (TBD Blocker E)

Tab Profile (index 4):
  └─ ProfileScreen()
       └─ Tap "Settings" → SettingsScreen.push()
```

**Analytics fired:** `premium_tab_view`, `profile_tab_view`

---

### v1.9 — Dictionary Depth

**NSM: ↑ Số từ học được (context rõ hơn → save nhiều hơn)**

```
WordRow / WordDetailSheet
  └─ wordRowLookupProvider resolve word:
       ├─ JA: MaziiService parse jlptLevel → fallback staticJlptLevel() (N5/N4 kanji)
       └─ ZH: HanziiService parse hskLevel

  Hiển thị:
  ├─ LevelBadge: colored pill N1–N5 / HSK1–9
  │    (green=easy → cyan → indigo → amber → red=hard)
  └─ ZH: nếu traditional ≠ simplified → row "Traditional: 繁體字"
```

**Locales:** 18 locales × key `word_detail_traditional`

---

### v2.0 — Review Enrichment

**Counter: ↑↑ Sessions/week + ↑ NSM words (motivation)**

```
ReviewLobby (empty state — không có due cards):
  ├─ Stats today / streak / mastery %
  │
  ├─ _CalendarHeatmap (30 ngày)
  │    └─ 30 chấm tròn (11×11px, 3px gap)
  │         Màu theo cardsReviewed:
  │         0 → border only → 25%α → 55%α → full indigo
  │
  └─ _HardestWordsSection "Từ khó nhất"
       └─ Top 5 cards bởi wrong/again count (toàn session history)
            └─ _HardCardRow: word + reading + red badge "N× sai"
```

**Data:** `getHardestCards()` — GROUP BY card_id ON wrong/again, ORDER BY fail_count DESC LIMIT 5

**Locales:** 18 locales × 3 keys (`srs_lobby_history_heatmap_label`, `srs_lobby_history_hardest_title`, `srs_lobby_history_hardest_times`)

---

## Build Status

| Platform | Command | Trạng thái |
|---|---|---|
| iOS simulator | `./scripts/build_sim.sh` | ✓ 2.0.0+12 installed |
| iOS release (IPA) | `./scripts/build_release.sh ios` | ⏸ Blocker B: ASC keys |
| Android release (AAB) | `./scripts/build_release.sh android` | ⏸ Blocker C: Play keystore |

**flutter analyze:** No issues (2026-06-22)

---

## Checklist Release Khi Resolve Blocker B+C

```bash
# Export iOS keys
export ASC_KEY_ID="..."
export ASC_ISSUER_ID="..."
export P8_KEY_PATH="$HOME/.appstoreconnect/private_keys/AuthKey_<KEY_ID>.p8"
export BAMII_ASC_APP_ID="..."

# Copy Android keystore
cp android/key.properties.template android/key.properties
# (điền storeFile, storePassword, keyAlias, keyPassword)

# Build
./scripts/build_release.sh all

# Upload
LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8 bundle exec fastlane ios upload_only
bundle exec fastlane android upload_aab
bundle exec fastlane ios upload_whats_new_api
```

---

## What's New (draft — cho TestFlight + Store)

**Version 2.0 — Phase 1 & 2 Complete**

- **Clipboard detection:** mở app từ bất kỳ đâu — nếu clipboard có tiếng Nhật/Trung, app gợi ý dịch ngay
- **Quick review after save:** sau khi lưu từ, một tap để ôn ngay lập tức
- **App badge & micro-session banner:** luôn biết còn bao nhiêu từ cần ôn
- **Translation history:** tìm lại mọi bản dịch, lưu nhanh trực tiếp từ history
- **Repeat suggestion:** dịch từ đó ≥3 lần? App tự gợi ý "học luôn đi"
- **Premium & Profile tab:** truy cập Paywall + Profile từ bottom nav, không cần menu
- **JLPT/HSK level badge:** mỗi từ hiển thị level (N1–N5 / HSK1–9) màu trực quan
- **Traditional Chinese:** từ tiếng Trung hiển thị cả phồn thể khi khác giản thể
- **30-day review heatmap:** xem thói quen ôn tập 30 ngày qua bằng lưới màu
- **Hardest words:** top 5 từ hay bị sai nhất, dễ tập trung ôn lại
