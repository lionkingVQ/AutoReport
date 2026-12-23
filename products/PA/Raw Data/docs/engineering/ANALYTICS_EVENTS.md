# Panji — Analytics Event Registry

**Cập nhật:** 2026-07-21 · v2.6 Firebase & Analytics Foundation

Nguồn sự thật cho toàn bộ event Firebase Analytics của Panji. Mỗi event map
về NSM nó phục vụ, để `product-review` funnel skill (Phase 2) và BigQuery
query có một taxonomy nhất quán.

- **Định nghĩa event:** `lib/core/analytics/analytics_service.dart` (`logXxx()`)
- **Pipeline:** app → `FirebaseAnalytics.logEvent` → Firebase → BigQuery export
- **Naming:** `snake_case`, động từ/danh từ mô tả hành động, KHÔNG chứa text user

---

## NSMs

| NSM | Định nghĩa | Event lõi |
|---|---|---|
| **Số lần dịch** | `translate_request` fired | funnel Translate bên dưới |
| **Số từ học được** | card save + ôn SRS ≥1 lần | funnel Save + Review |
| **Sessions/week** *(counter)* | ≥1 translate hoặc ≥1 review / tuần | `app_opened`, session events |

**Flywheel:** Translate → Save → Review → Recall → Translate more.
Mỗi feature mới bắt buộc fire tối thiểu: **impression** (view) + **action**
(tap/submit/save) + **exit** (cancel/dismiss/back) — rule trong CLAUDE.md.

**Micro-funnel (v2.7 Funnel Mining):** `session_start → home_engaged_5s →
translate_input_focus → translate_first_char → translate_request →
translate_success` lấp vùng mù giữa `session_start` và `translate_success`
(~77% drop trong Funnel 0). Chi tiết + SQL: [docs/MAIN_FUNNELS.md](../MAIN_FUNNELS.md)
§ "Micro-funnel: session → translate", `sql/funnels/05_session_to_translate.sql`.

---

## Infra / Consent (v2.6)

Instrument chính pipeline đo lường. Không map NSM — là điều kiện để ĐO.

| Event | Khi nào fire | Params | Ghi chú |
|---|---|---|---|
| `app_opened` | mỗi lần app vào foreground lạnh | — | base session signal |
| `app_foregrounded` | resume từ background | — | |
| `auth_anonymous_created` | lần đầu tạo anonymous Firebase user | — | ⚠️ có thể no-op trên cold first launch (auth chạy trước Analytics.init) |
| `remote_config_fetched` | sau mỗi `fetchAndActivate` | `activated: bool` | |
| `analytics_consent_granted` | user bật analytics toggle, hoặc ATT authorized | `source` (`settings_toggle`\|`att`) | `ConsentService` |
| `analytics_consent_denied` | user tắt analytics toggle, hoặc ATT denied | `source` (`settings_toggle`\|`att`) | `ConsentService` |

**Consent model:** first-party analytics ON mặc định (opt-out). `ConsentService.applyStoredConsent()` set collection theo pref đã lưu; toggle trong Settings gọi `setOptedOut()`. iOS ATT chỉ gate IDFA — không gate first-party analytics.

---

## NSM 1 — Số lần dịch (Translate funnel)

| Stage | Event | Params |
|---|---|---|
| Input focus (v2.7) | `translate_input_focus` | — |
| First char typed (v2.7) | `translate_first_char` | `source_lang` (chỉ mã ngôn ngữ, KHÔNG text) |
| Request | `translate_request` | `source_lang`, `target_lang` |
| Success | `translate_success` | `source_lang`, `target_lang` |
| Error | `translate_error` | `reason` |
| Retry | `translate_retry_tap` | |
| Sample tap | `translate_sample_tap` | |
| Copy | `translate_copy_result` | |
| Swap langs | `translate_swap_langs` | |
| TTS | `translate_tts_play` | |
| Quota hit | `translate_quota_hit` | *(→ paywall)* |
| History mở | `translate_history_open` | |
| **Clipboard** (v1.4) | `clipboard_detected` / `clipboard_translate_tap` / `clipboard_dismiss` | |
| **OCR** (v1.3) | `ocr_scan_tap` / `ocr_scan_success` / `ocr_scan_error` | |
| Dictionary | `mazii_lookup_success/error`, `word_detail_lookup_success/error` | |
| Word chip | `word_chip_shown` / `word_chip_tap` | |
| Kanji-Delta (Tier A) | `cognate_hint_shown` {`lang`} | Hán-Việt cognate hint impression trong Word Detail (ZH cn_vi / JA Mazii per-kanji) |
| Polysemy (v2.5b) | `polysemy_senses_shown`{`senses_count`} / `polysemy_other_senses_expand` / `sense_picker_shown`{`senses_count`} / `sense_saved`{`sense_index`} / `polysemy_multi_sense_learned`{`surface_len`} | Từ đa nghĩa: surfacing + sense picker + depth signal (metadata only, KHÔNG log nghĩa) |
| Tokenizer | `tokenizer_dict_download_start/success/error` | |

## NSM 2 — Số từ học được (Save + Review)

**Save funnel**

| Event | Params | Version |
|---|---|---|
| `save_sheet_open` | | |
| `card_save` | | |
| `card_save_cancel` / `card_save_duplicate_keep` | | |
| `card_delete` / `deck_create` / `deck_open` / `deck_delete` / `decks_tab_view` | | |
| `word_save_from_chip` / `word_save_shortcut` | | |
| `history_quick_save_tap` / `history_search` | | v1.7 |
| `repeat_suggestion_shown/save_tap/dismiss` | `count` | v1.7 |
| `save_review_now_tap` | | v1.5 |
| `first_value_screen_view` / `first_value_cta_tap` | | v1.5 |
| `translation_rated` | `rating`, `matched_cards` | **v2.5** |

**Review / SRS funnel**

| Event | Params | Ghi chú |
|---|---|---|
| `srs_session_started` / `srs_session_completed` | | legacy v1.1 |
| `srs_item_reviewed` | `rating` | legacy v1.1 |
| `srs_session_start` / `srs_session_complete` | `card_count`,`reviewed_count`,`duration_seconds` | session wrapper |
| `srs_card_rated` | `rating`,`interval_days`,`state` | per-card SM-2 rating |
| `srs_tier_session_start` / `srs_tier_session_complete` | `tier`/`tierN_done`,`total_duration_s` | **v1.3 tiered — live funnel spine** |
| `srs_tier_lobby_view` / `srs_tier_card_answered` / `srs_tier_break_view` | `tier`,`result`,`auto_rated` | v1.3 tiered |
| `srs_session_resume` / `srs_session_abandon` | `session_id`,`from_tier`/`reason` | v1.3 resume |
| `srs_session_history_view` / `srs_session_detail_view` | | v1.3 |
| `review_stats_view` | | v1.9 — Review Stats page (mastery curve) impression |
| `level_profile_view` / `title_detail_view` / `level_selected` | `rank` / `level`,`scale` | v2.5c — Level System Profile + title detail + level pick |
| `level_onboarding_shown` / `level_onboarding_skipped` / `level_suggestion_shown` / `level_suggestion_accepted` / `level_suggestion_dismissed` / `level_changed` | `level` / `from`,`to` | v2.5c — onboarding level step + adaptive level-up suggestion |
| `kanji_delta_shown` | `delta_class` (false_friend/kana_only) | v2.5e — Kanji-Delta highlight impression (vocab list, Chinese reader studying JA) |
| `level_xp_earned` / `level_mastery_reached` / `title_rank_up` | `amount`,`source` / `level` / `rank` | v2.5c — Level XP at review-complete (anti-grind) + mastery + rank-up |
| `zh_script_selected` | `variant` (hans/hant) | v3.6 — Chinese Traditional/Simplified target chosen |
| `srs_lobby_history_view` | | v2.0 (heatmap) |
| `mcq_distractor_pool_low` | `study_lang`,`found` | MCQ tier diagnostic |

## NSM 3 — Sessions/week (Habit)

| Event | Ghi chú |
|---|---|
| `home_engaged_5s` | `is_first_session: bool` — user còn ở foreground ≥5s sau khi vào Home session này. Fire 1 lần/session (Timer, guard `_engaged5sLogged` trong `HomeShell`, reset ở `resumed`). Đọc kèm `session_start` không kèm event này = churn <5s. **v2.7 Funnel Mining** |
| `home_first_action` | `action` (enum: `translate_focus`\|`tab_decks`\|`tab_review`\|`tab_premium`\|`tab_content`\|`ocr`\|`ar`\|`voice`\|`sample`\|`clipboard`\|`history`\|`lang_pick`), `secs_since_start`. Hành động đầu tiên user thực hiện ở Home mỗi session — idempotent guard nằm TRONG `AnalyticsService` (`resetHomeFirstAction()` gọi ở `resumed`), không phải ở call-site. **v2.7 Funnel Mining** |
| `micro_session_banner_tap` | v1.6 due-review nudge |
| `streak_updated` / `streak_freeze_used` / `streak_freeze_replenished` | |
| `streak_repair_offered` / `streak_repair_completed` / `streak_card_shared` | |
| `reminder_setup_shown` / `reminder_preset_selected` / `reminder_time_set` / `reminder_skipped` | onboarding reminder |
| `notification_permission_requested/granted/denied` | |

## Supporting — Onboarding & Monetization

| Nhóm | Events |
|---|---|
| Onboarding | `onboarding_language_selected`, `onboarding_completed` |
| Paywall | `paywall_view`, `paywall_plan_selected`, `paywall_purchase_tap/success/error`, `paywall_restore`, `paywall_dismiss` |
| Premium/Profile tab | `premium_tab_view`, `profile_tab_view` |

---

## ⚠️ HeyWrite-inherited events — KHÔNG dùng, cần prune

Các event method vẫn còn trong `AnalyticsService` (kế thừa HeyWrite) nhưng
Panji **không có feature tương ứng**. Không query/không dựa vào chúng.
Nên xóa method ở một version cleanup riêng (giống RemoteConfig cleanup v2.6).

`lesson_*`, `ad_*` (ad_impression/dismissed/failed…), `sale_*` (flash sale),
`speed_training_*`, `free_mode_*`, `rewarded_unlock_*`, `locked_lesson_tapped`,
`custom_list_gate_shown`, `stroke_retry`, `chars_written_session`,
`portfolio_*`, `difficulty_changed`, `vocab_detail_stroke_replayed`,
`post_lesson_nudge_*`, `premium_intro_*`.

**Cần quyết định (có thể tái dùng cho retention Panji):** `resurrection_*`,
`comeback_local_noti_opened`, `smart_noti_*`, `quick_review_*`,
`greeting_screen_viewed`, `activation_*`, `in_app_review_*`,
`rating_sentiment_*`. Giữ nếu wire lại cho Panji; xóa nếu không.

---

## Verify — tự động (offline, mỗi build/commit)

Hai tầng, chạy không cần device/Firebase. Tầng 1 nằm trong `build_release.sh`.

**Tầng 1 — static guard** `scripts/check_analytics.sh` (giống `check_i18n.sh`):
1. Event name snake_case — FAIL nếu sai
2. Mọi event đi qua 1 send-path `_log()` — FAIL nếu có method gọi thẳng `logEvent` (seam test sẽ sót)
3. Không param nào chứa text user (blacklist key: `text/query/content/word/...`) — FAIL
4. **Orphan mới** (định nghĩa `logXxx` nhưng 0 call-site) so với `scripts/analytics_orphans_baseline.txt` — FAIL. Baseline = 89 event dormant đã biết (đa số HeyWrite-inherited); thêm event mới mà quên fire → gãy build
5. 9 event funnel lõi có trong doc này — WARN

**Tầng 2 — behavioral contract** `test/analytics_funnel_contract_test.dart` (`flutter test`):
dùng seam `AnalyticsService.debugEventSink` để bắt (name, params) thật của từng emitter → assert chuỗi funnel Translate→Save→Review đúng thứ tự + đúng params + **không rò text user**.

```bash
./scripts/check_analytics.sh                       # Tầng 1
flutter test test/analytics_funnel_contract_test.dart  # Tầng 2
```

## Verify — trên device (khi Blocker A resolved)

1. `flutterfire configure --project=bamii-d8ed4` → build sim
2. Thao tác Translate → Save → Review
3. Firebase Console → DebugView: xác nhận đủ chuỗi `translate_request` →
   `card_save` → `srs_item_reviewed` xuất hiện với đúng params
4. BigQuery: verify export nhận batch đầu tiên
