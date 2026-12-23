# PRD — JA↔ZH Translation (Nhật↔Trung, phồn/giản)

**Status**: 🔒 **Draft — GATED sau Blocker F** (định vị Panji vs Hanzii/Mazii). Rào kỹ thuật đã gỡ; chỉ chờ quyết định chiến lược. **Handoff-ready** (session khác code được từ doc này).
**Author**: PM (draft)  ·  **Last Updated**: 2026-08-13  ·  **Version**: 0.2
**Stakeholders**: flutter-expert (Eng), ui-designer, deployment-engineer
**Roadmap**: Phase 6 · v3.5 (phồn/giản infra) + v3.6 (Nhóm B ja↔zh). **Prerequisite** cho [PRD_Kanji_Delta.md](PRD_Kanji_Delta.md) Tier B.

> **Nguồn chân lý code (đọc trước khi code):**
> - Cặp dịch: `lib/data/providers/translate_providers.dart` — `enum LangPair` (8 cặp `ja/zh↔vi/en`) + getter `sourceCode/targetCode/i18nKey/sampleKeys/swapped`; graph `langSourceCodes()` (l.113), `langTargetsFor()` (l.117) **auto-derive từ `LangPair.values`**.
> - Gọi dịch: `lib/data/services/translation_service.dart` — `translate({sourceLang,targetLang,text,context})` (l.91); body chỉ gửi `{text, target_lang: _targetLangName(targetLang)}` (l.143-146), **không gửi source_lang** (server auto-detect); mapping code→tên ngôn ngữ ở `_targetLangName(String code)` (l.288, `'zh'→"Chinese"`).
> - TTS/voice: `lib/data/services/tts_service.dart:31,149` + `voice_input_service.dart:27` — hardcode `'zh-CN'`.
> - Tokenizer ZH: `lib/core/tokenizer/stub_zh_tokenizer.dart:22` — KHÔNG phân biệt phồn/giản.
> - Dict ZH: `lib/data/models/hanzii_result.dart:10` (field `traditional`/`simplified` có sẵn); render `lib/features/translate/word_detail_sheet.dart:487-504` (đã hiện `traditional` khi khác `simplified`).
> - Settings KV: `AppDatabase.instance.getSetting(key)/setSetting(key,val)` trên bảng `user_settings` (`app_database.dart:278`). **KV → thêm key KHÔNG cần bump schema.** Mẫu tham khảo: `lib/data/providers/goals_providers.dart` (const key + provider + setter).

---

## 1. Problem / JTBD

App **không có cặp dịch Nhật↔Trung**. Chặn 2 nhóm (personas: `docs/RESEARCH_User_Personas_JP_TW.md`):
- **P4 người Đài học tiếng Nhật** (Nhóm B, thị trường native tốt nhất): dịch câu `ja→zh(phồn thể)`.
- **P5 người Nhật học tiếng Trung**: `zh→ja` (ưu tiên thấp).
- Đồng thời **ZH mặc định giản thể** (`zh`=zh-CN mọi nơi) → **P3 người Việt ở Đài** (`zh→vi`) bị "sai chuẩn Đài". → **phồn/giản (繁/簡) phải là chiều dữ liệu hạng nhất.**

## 2. ✅ Feasibility đã VERIFY (2026-08-13) — đọc kỹ trước khi lo backend

Test thật `POST https://trans.euplabs.net/v1/translate` (LLM dịch tổng quát, `target_lang` là **chuỗi ngôn ngữ tự do**, tự nhận nguồn):

| Input (JA) | `target_lang` | Output | Kết luận |
|---|---|---|---|
| 私は毎日、日本語を勉強しています | `"Chinese"` | 我每天都在学习日语 | ja→zh ✅ |
| 〃 | `"Traditional Chinese (Taiwan)"` | 我每天都在學**習日文** | phồn thể ✅ + **localize từ vựng Đài** (日文 vs 日语) |
| 〃 | `"Simplified Chinese"` | 我每天都在学**习日语** | giản thể ✅ |
| 我每天学习日语 | `"Japanese"` | 私は毎日日本語を勉強しています | zh→ja ✅ |

→ **Gap ja↔zh + phồn/giản là THUẦN CLIENT-SIDE.** KHÔNG cần backend mới, KHÔNG pivot EN. Backend trả đúng script + đúng vùng chỉ bằng đổi chuỗi `target_lang`.

## 3. Goals & Success Metrics / NSM

| Metric | Baseline | Target | Cửa sổ |
|---|---|---|---|
| Số lần dịch cặp ja↔zh | 0 (không tồn tại) | >0, cohort Nhóm B active | 30d sau ship |
| % session Đài chọn phồn thể snap đúng | — | 100% picker đúng, 0 lỗi script | ship |
| QA chất lượng `ja→zh(繁/简)` 50 câu | — | ≥ ngưỡng (§9) | pre-ship gate (**tuning**, không phải feasibility) |

Không lift "số từ học" trực tiếp — infra mở đường Kanji-Delta.

## 4. Non-Goals
- KHÔNG localize UI native (zh-Hant/ja) — track go-to-market riêng.
- KHÔNG Zhuyin / TOCFL (thuộc F2 Gói Đài).
- KHÔNG auto-detect script của input (dựa lựa chọn user).

## 5. Implementation guide (cho session code)

### 5.1 `enum LangPair` (translate_providers.dart) — thêm 2 case
Thêm `jaToZh, zhToJa` vào enum; bổ sung **mọi** switch (compiler ép đủ):
```
sourceCode:  jaToZh→'ja'  · zhToJa→'zh'
targetCode:  jaToZh→'zh'  · zhToJa→'ja'
i18nKey:     jaToZh→'lang_ja_to_zh'  · zhToJa→'lang_zh_to_ja'
sampleKeys:  jaToZh→['sample_ja_to_zh_1','_2','_3']  · zhToJa→['sample_zh_to_ja_1','_2','_3']
             (hoặc reuse sample_ja_to_vi_* / sample_zh_to_vi_* như các cặp EN đang làm, l.82-90)
swapped:     jaToZh↔zhToJa
```
→ `langTargetsFor()` auto thêm ja⇄zh vào picker, **không cần sửa graph**.

### 5.2 `ZhScript` + preference (mới)
```dart
enum ZhScript { hans, hant }          // giản / phồn — đặt trong translate_providers.dart
const kZhScriptKey = 'zh_script';     // user_settings KV, KHÔNG cần migration
```
- Provider `zhScriptProvider` (mẫu `goals_providers.dart`): đọc `getSetting(kZhScriptKey)`; **default**: locale máy `zh-TW`/`zh-HK`/vùng Đài → `hant`, còn lại `hans`. Setter gọi `setSetting` + invalidate.

### 5.3 `translation_service.dart` — thread script vào target_lang
- Đổi `_targetLangName(String code)` → `_targetLangName(String code, {ZhScript? zhScript})`:
  ```
  case 'zh': switch (zhScript) {
    ZhScript.hant → return 'Traditional Chinese (Taiwan)';
    ZhScript.hans, null → return 'Simplified Chinese';   // 'Chinese' cũng OK, nhưng nói rõ script an toàn hơn
  }
  ```
- `translate({... , ZhScript? zhScript})` — truyền `zhScript` xuống `_targetLangName(targetLang, zhScript: zhScript)` (l.145).
- **Caller** (translate provider/screen dựng request): khi `pair.targetCode=='zh'` → đọc `zhScriptProvider` và truyền vào `translate()`.

### 5.4 TTS/voice theo script
- `tts_service.dart:31,149` + `voice_input_service.dart:27`: thay `'zh-CN'` cố định → nhận `ZhScript` → `hant?'zh-TW':'zh-CN'`. Thread `zhScript` vào `speakWord(...)` khi lang là zh (word-row TTS, translate TTS, audio review).

### 5.5 Dict hiển thị theo script
- `word_detail_sheet.dart`: khi từ ZH + `script==hant` → ưu tiên hiện `result.traditional` làm mặt chữ chính (field đã có; hiện chỉ show khi khác `simplified`, l.487). Không cần data mới.

### 5.6 Tokenizer
- `stub_zh_tokenizer.dart:22`: tối thiểu **không vỡ** khi input phồn thể (tách theo ký tự/segment vẫn chạy). Không cần phân biệt hoàn hảo ở v0.2.

### 5.7 Picker UI
- `language_picker_sheet.dart`: ja⇄zh tự xuất hiện (5.1). Thêm **toggle segmented 繁/简** khi zh là nguồn hoặc đích → ghi `zhScriptProvider`. Dùng `AppColors` token (KHÔNG hardcode màu; nếu widget đang `const` mà dùng `AppColors.*` phải bỏ `const` — facade dark-mode).

## 6. Data model
- **KHÔNG bảng/migration mới.** `user_settings` +key `zh_script` (KV).
- `translation_history.source_lang/target_lang` + SRS `deck_cards.target_lang`: lưu `'zh-Hant'`/`'zh-Hans'` để ôn/hiển thị đúng script (string, không đổi schema).

## 7. Files — reuse vs new
| File | reuse/new | Việc |
|---|---|---|
| `translate_providers.dart` | edit | +jaToZh/zhToJa + `ZhScript` enum + `kZhScriptKey` |
| `zh_script_provider.dart` (hoặc trong providers có sẵn) | **new** | preference + setter |
| `translation_service.dart` | edit | `_targetLangName(code, {zhScript})` + param `translate()` |
| translate provider/screen (caller dựng request) | edit | truyền `zhScript` khi target zh |
| `tts_service.dart`, `voice_input_service.dart` | edit | zh-TW/zh-CN theo script |
| `word_detail_sheet.dart` | edit | ưu tiên `traditional` khi hant |
| `language_picker_sheet.dart` | edit | toggle 繁/简 |
| `stub_zh_tokenizer.dart` | edit | không vỡ phồn thể |

## 8. Analytics (đăng ký `docs/ANALYTICS_EVENTS.md`; snake_case; ≥1 impression+action+exit; **KHÔNG log text user**)
- `translate_pair_ja_zh_shown` (impression), `translate_ja_zh_submit` (action), `zh_script_selected` {`variant`: `hans|hant`}, `zh_script_toggle` (exit/interaction). Param chỉ metadata phân loại.

## 9. Acceptance Criteria (testable)
1. Picker chọn được `ja→zh` & `zh→ja`; đổi nguồn snap đích hợp lệ.
2. Toggle 繁/简 đổi **đồng thời**: script bản dịch + nghĩa từ + TTS (zh-TW/zh-CN) + không vỡ tokenize.
3. `zh_script` persist qua restart; default đúng theo thị trường.
4. **QA 50 câu** `ja→zh(繁)` + `ja→zh(简)` đạt ngưỡng người bản xứ (go/no-go **tuning**).
5. SRS ôn thẻ ja→zh đúng script đã lưu.
6. `flutter analyze` sạch; `scripts/check_i18n.sh` pass (18 locale).

## 10. i18n (×18 qua `AppStrings` — chạy `scripts/check_i18n.sh`, thiếu 1 locale = crash locale đó)
Key mới: `lang_ja_to_zh`, `lang_zh_to_ja`, `zh_script_traditional` (繁體), `zh_script_simplified` (简体), `zh_script_setting_label`, `sample_ja_to_zh_1..3`, `sample_zh_to_ja_1..3`.

## 11. Blockers / Dependencies
- 🔒 **Blocker F (định vị vs Hanzii/Mazii)** — blocker **DUY NHẤT** còn lại, thuần chiến lược.
- ✅ eUp support ja↔zh + phồn/giản — **VERIFIED** (§2), không còn rào kỹ thuật.
- [PRD_Kanji_Delta.md] Tier B phụ thuộc PRD này.

## 12. Open Questions
1. ~~eUp hỗ trợ ja↔zh + script?~~ → ✅ RESOLVED (§2).
2. Default script theo `locale` máy hay chọn lúc onboarding? (còn mở — §5.2 đề xuất theo locale)
3. ~~Auto-convert 繁↔简 client?~~ → không cần (backend trả đúng script).

## 13. ⚠️ Gotchas / lưu ý cho session code
- **ja↔zh thuần client:** backend đã verify; **đừng thêm `source_lang`** (server auto-detect).
- **ZhScript phải chảy tới CẢ 4 điểm zh:** (1) `target_lang` dịch, (2) nghĩa từ dict, (3) TTS, (4) tokenizer. Thiếu 1 = UX lệch (dịch phồn thể nhưng đọc giọng đại lục…).
- **KV settings → KHÔNG bump DB version.**
- **i18n:** thêm key vào **cả 18** `strings_*.dart`, không hardcode English; `check_i18n.sh` chạy trong `build_release.sh`.
- **Design token:** màu toggle qua `AppColors.*`; bỏ `const` ở widget dùng token (facade dark-mode); `StrokeJoin.miter` nếu vẽ SVG.
- **Không log text user** trong analytics.
- **Token bảo mật:** eUp token nằm plaintext ở `docs/translation_services_docs_rd.md` (untracked) — **KHÔNG commit** (coi chừng `git add -A`); app đọc token qua `TokenStorage`/`--dart-define=BAMII_API_TOKEN`.
- Comment cũ ở `translation_service.dart:134` nói "plaintext http://" đã **stale** (giờ default `https://trans.euplabs.net`) — bỏ qua.
- Giữ nguyên hành vi cặp `zh→vi`/`zh→en` hiện có: default `zhScript=hans` phải cho kết quả tương đương "Chinese" cũ.

## 14. Build sequence (CLAUDE.md: data/service → provider → screen → i18n → analytics → test sim)
1. `enum LangPair` +2 + getters → 2. `ZhScript` + `zhScriptProvider` (KV) → 3. `_targetLangName(code,{zhScript})` + `translate()` param + caller → 4. TTS/voice/tokenizer theo script → 5. dict ưu tiên traditional → 6. picker + toggle 繁/简 → 7. i18n ×18 + `check_i18n.sh` → 8. analytics + `ANALYTICS_EVENTS.md` → 9. code-reviewer (hard gate) → 10. test sim + QA 50 câu.

## 15. Verify (curl đã chạy được — bỏ token khi chạy lại)
```bash
TOKEN=<eUp bearer>   # lấy từ TokenStorage / dart-define, KHÔNG hardcode/commit
curl -s -X POST https://trans.euplabs.net/v1/translate \
  -H "Content-Type: application/json" -H "Authorization: Bearer $TOKEN" \
  -d '{"text":"私は毎日日本語を勉強しています。","target_lang":"Traditional Chinese (Taiwan)"}'
# → {"translated_text":"我每天都在學習日文。", ...}
```
Sim: picker hiện ja⇄zh + toggle 繁/简 đổi cả dịch/dict/TTS; `flutter analyze` + `check_i18n.sh` pass.
