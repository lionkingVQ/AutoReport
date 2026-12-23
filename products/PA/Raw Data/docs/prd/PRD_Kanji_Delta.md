# PRD — Kanji-Delta / CJK Contrastive Learning

**Status**: Draft · **Tier A KHÔNG gated** (Hán-Việt, core Việt) · **Tier B gated sau Blocker F** (JP↔ZH). **Handoff-ready.**
**Author**: PM (draft)  ·  **Last Updated**: 2026-08-13  ·  **Version**: 0.2
**Stakeholders**: flutter-expert (Eng), AI/Data (mapping + seed), ui-designer, retention-skill-app
**Roadmap**: Tier A → nhánh Dictionary Depth (v1.8)/v3.4 · Tier B → Phase 6 v3.6 (cần [PRD_JA_ZH_Translation.md](PRD_JA_ZH_Translation.md)).

> **Nguồn chân lý code:**
> - Word detail: `lib/features/translate/word_detail_sheet.dart` — `_JpKanjiSection` (class l.685, render l.651), `_UserExamplesSection` (l.799, render l.554/656), khối traditional/simplified l.487-504. **Điểm chèn chip = ngay sau kanji section (~l.651) và trong nhánh ZH tương ứng.**
> - Dict: `mazii_service.dart` (JP; kanji breakdown `MaziiKanjiData` — âm on/kun), `hanzii_service.dart` (ZH; `hanzii_result.dart:10` field `traditional`/`simplified`).
> - Badge mẫu style: `lib/features/translate/level_badge.dart` (JLPT/HSK) + `frequency_badge.dart`.
> - SRS: `lib/data/services/fsrs_service.dart`, queue `lib/data/providers/srs_tier_session_provider.dart` (Delta Deck lọc tại đây).
> - DB hiện **v8** (`app_database.dart`, v8=`badges_unlocked`). Settings KV `getSetting/setSetting`.

---

## 1. Problem / JTBD

Người đã có **vốn Hán tự** không học từ số 0 — họ học **phần chênh lệch (delta)** so với thứ đã biết. App generic (MOJi辞書, Duolingo) bỏ qua lợi thế này.

- **P4 người Đài học tiếng Nhật:** đọc được Hán tự (phồn thể). **Function:** "chỉ cho tôi kanji Nhật **khác** tiếng Trung (khác nghĩa / chỉ có ở Nhật / khác âm)." **Emotion:** *hiệu quả + được tôn trọng vốn có* + *tránh quê* (sợ dùng 手紙 kiểu Trung).
- **Mở rộng CORE — P1/P3 người Việt:** ~60% từ vựng tiếng Việt là **Hán-Việt** → người Việt học JA/ZH cũng có vốn Hán tự ngầm (学生=học sinh, 電話=điện thoại). **Cùng cơ chế → phục vụ được beachhead, không chỉ Nhóm B gated.**

## 2. Content model — 5 nhóm delta (LÕI feature — là enum `DeltaClass`)

| `DeltaClass` | Ý nghĩa | Ví dụ (JP↔ZH) | Ưu tiên học |
|---|---|---|---|
| `sameSame` ✅ 同形同義 | giống hình + nghĩa | 学校 · 電話 · 時間 | thấp (chỉ dạy âm) |
| `diffReading` 🔤 | nghĩa đoán được, âm ≠ Quan thoại/Hán-Việt | 世界 sekai · 人気 ninki | trung |
| `falseFriend` ⚠️ 同形異義 | **giống hình, KHÁC nghĩa** | 手紙(thư/giấy vệ sinh)·娘(con gái/mẹ)·勉強(học/miễn cưỡng)·汽車(tàu/ô tô)·大丈夫(ổn/trượng phu)·新聞(báo/tin tức) | **cao nhất** |
| `jpOnly` 🆕 国字/和製 | chỉ có ở Nhật | 峠·辻·畑·込·枠·匂 | cao |
| `variantForm` 🔠 | 新字体 Nhật ≠ phồn thể (người Đài đọc phồn thể) | 学←學·気←氣·図←圖·発←發·医←醫 | trung |
| `unknown` | không phân loại được | — | **ẩn chip** (§13) |

SRS **bỏ qua `sameSame`**, dồn ôn `falseFriend`+`jpOnly`+`diffReading`.

## 3. Scope — 2 tier

### Tier A — Hán-Việt cognate hint *(KHÔNG gated · P1/P3 core)*
- Trong Word Detail cho từ JA/ZH: dòng **"Hán-Việt bạn đã biết"** = âm Hán-Việt + `DeltaClass` (so với nghĩa Hán-Việt).
- **Cần data:** âm Hán-Việt per hanzi/kanji (§5). Không cần ja↔zh.

### Tier B — JP↔ZH contrastive đầy đủ *(gated · P4)*
- Chip 5 nhóm (§2) + **cảnh báo mạnh `falseFriend`** (badge đỏ token: "⚠️ KHÁC nghĩa tiếng Trung!").
- **Delta Deck:** filter SRS chỉ `falseFriend`+`jpOnly`+`diffReading`.
- Phụ thuộc [PRD_JA_ZH_Translation.md] (cặp ja↔zh + phồn/giản) + cross-ref ZH dict.

## 4. Implementation guide (cho session code)

### 4.1 `kanji_delta_service.dart` (mới) — bộ phân loại
```dart
enum DeltaClass { sameSame, diffReading, falseFriend, jpOnly, variantForm, unknown }

class KanjiDeltaService {
  // Trả DeltaClass cho 1 từ theo góc nhìn "vốn Hán tự sẵn có" của user.
  // knownScript: 'hanviet' (Tier A, VN) | 'zh-Hant'/'zh-Hans' (Tier B).
  Future<DeltaResult> classify(String word, String sourceLang, String knownScript);
}
class DeltaResult { DeltaClass cls; String? knownReading; String? note; double confidence; }
```
**Logic (thứ tự):** (1) trong `kokuji` set → `jpOnly`; (2) trong bảng `false_friends` → `falseFriend` (+note); (3) shinjitai↔traditional map → `variantForm`; (4) tồn tại trong dict đích + nghĩa khớp → `sameSame` (khác âm → `diffReading`); (5) else → `unknown`. **confidence thấp → trả `unknown`** (thà thiếu còn hơn sai).

### 4.2 Data assets (mới — `assets/data/`, khai báo `pubspec.yaml`)
- `hanviet.txt` — `hanzi<TAB>âm Hán-Việt` (Tier A). Nguồn: dataset Hán-Việt mở (attribution vào `LicenseRegistry` như freq data v1.8).
- `false_friends_ja_zh.json` — seed ~200–500 cặp: `[{"w":"手紙","ja":"lá thư","zh":"giấy vệ sinh","note":"..."}]` (Tier B). Curate dần.
- `kokuji.txt` — danh sách 国字 (hữu hạn, ~150 ký tự).
- `shinjitai_traditional.txt` — `新字体<TAB>繁體` (学 學…).

### 4.3 UI — chip trong Word Detail
- Widget `_DeltaChip` chèn sau `_JpKanjiSection` (~`word_detail_sheet.dart:651`) và nhánh ZH tương ứng. 1 dòng: icon nhóm + nhãn i18n ("✅ giống tiếng Trung — chỉ cần học cách đọc" / "⚠️ giả bằng hữu — KHÁC nghĩa" / "🆕 chỉ có ở Nhật" / "🔠 bản giản Nhật của 學" / "Hán-Việt: học sinh").
- Màu theo `AppColors` **semantic** (falseFriend = error/đỏ token; sameSame = success/teal; jpOnly = accent). KHÔNG hardcode; bỏ `const` nếu dùng token.
- `unknown` hoặc confidence thấp → **không render chip.**

### 4.4 Delta Deck (Tier B) — SRS filter
- Thêm filter trong `srs_tier_session_provider.dart`: queue chỉ card có `DeltaClass ∈ {falseFriend, jpOnly, diffReading}`. Entry nút "Học phần khác biệt (N từ)" ở review lobby.

### 4.5 Data model / cache
- **MVP: tính runtime** (không DB migration) — `KanjiDeltaService` classify khi mở Word Detail.
- **(Tùy chọn sau)** cache: cột `deck_cards.delta_class TEXT` nullable → **migration v8→v9** (chỉ khi cần Delta Deck nhanh trên deck lớn). Ghi rõ nếu làm.

## 5. Data dependency (RỦI RO CHÍNH — open question)
- Âm **Hán-Việt** (Tier A): xác nhận Mazii/Hanzii có trả không; nếu không → bundle `hanviet.txt`. **Chặn Tier A.**
- Bảng **false-friends** (Tier B): tự curate seed hay có dataset mở? Bao nhiêu đủ MVP (~300)?
- Phân loại "**cùng nghĩa hay không**": rule so định nghĩa (dễ sai) vs curated. Ngưỡng confidence để ẩn chip.

## 6. Files — reuse vs new
| File | reuse/new | Việc |
|---|---|---|
| `kanji_delta_service.dart` | **new** | phân loại DeltaClass |
| `assets/data/{hanviet.txt,false_friends_ja_zh.json,kokuji.txt,shinjitai_traditional.txt}` | **new** | data + `pubspec.yaml` |
| `word_detail_sheet.dart` | edit | `_DeltaChip` sau `_JpKanjiSection` (~l.651) |
| `mazii_service.dart`/`hanzii_service.dart` | reuse | on/kun, traditional/simplified |
| `srs_tier_session_provider.dart` | edit (Tier B) | Delta Deck filter |
| `level_badge.dart` | pattern | style badge |

## 7. Acceptance Criteria
- **Tier A:** từ JA/ZH có Hán-Việt → hiện đúng âm + `DeltaClass` (spot-check 30 từ); thiếu data → **ẩn chip**.
- **Tier B:** 20 cặp chuẩn (手紙,娘,勉強,汽車,大丈夫,新聞…) hiện `falseFriend` đúng; Delta Deck lọc bỏ `sameSame`.
- Không render chip khi `unknown`/confidence thấp.
- `flutter analyze` sạch; `check_i18n.sh` pass 18 locale.

## 8. Analytics (`ANALYTICS_EVENTS.md`; snake_case; impression+action+exit; **KHÔNG log text/từ user**)
- `cognate_hint_shown` {`delta_class`}, `false_friend_warning_shown`, `delta_deck_start`, `delta_deck_complete` {`words_count`}, `cognate_hint_dismiss`. Chỉ metadata phân loại.

## 9. i18n (×18) — key: 5 nhãn `DeltaClass` + tiêu đề "Hán-Việt bạn đã biết" + nút Delta Deck + template cảnh báo giả-bằng-hữu.

## 10. Out of scope
- Không sinh giải thích AI per-cặp ở v0.1 (seed tĩnh). Không dạy ngữ pháp. Không hỗ trợ Hàn (한자).

## 11. Blockers / Dependencies
- **Tier A:** phụ thuộc **data âm Hán-Việt** (§5); **KHÔNG** gated Blocker F.
- **Tier B:** 🔒 Blocker F + [PRD_JA_ZH_Translation.md] (ja↔zh) + cross-ref ZH dict.

## 12. Open Questions
1. Nguồn âm Hán-Việt + độ phủ? (chặn Tier A)
2. Seed false-friends tự curate hay dataset mở? ~bao nhiêu đủ MVP?
3. Phân loại "cùng nghĩa" rule-based hay curated? Ngưỡng ẩn chip?
4. Tier A ship độc lập trước Tier B — đồng ý tách?

## 13. ⚠️ Gotchas / lưu ý cho session code
- **Thà thiếu còn hơn sai:** classify không chắc → `unknown` → **ẩn chip**. Sai cảnh báo giả-bằng-hữu làm mất niềm tin.
- **Data quyết định feature:** không có `hanviet.txt`/`false_friends` thì chip rỗng — xác nhận data (§5) **trước** khi code UI.
- **Tier A độc lập Tier B:** ship Tier A trước (giá trị cho core Việt ngay, không chờ Blocker F).
- **i18n 18 locale** + **AppColors token** (bỏ `const`) + **không log từ user** — như mọi feature.
- **Attribution:** data Hán-Việt/false-friends nếu từ nguồn mở → thêm license vào `LicenseRegistry` (mẫu freq v1.8, `main.dart`).
- Cache DB (§4.5) chỉ làm khi cần → nếu làm thì bump v8→v9 đúng quy trình migration `app_database.dart`.

## 14. Build sequence (CLAUDE.md)
**Tier A (không gated):** 1. chốt+nhúng `hanviet.txt` (+license) → 2. `kanji_delta_service` (Tier A path) → 3. `_DeltaChip` trong Word Detail → 4. i18n ×18 → 5. analytics → 6. code-reviewer → 7. sim spot-check 30 từ.
**Tier B (sau Blocker F + PRD_JA_ZH_Translation):** seed `false_friends`/`kokuji`/`shinjitai` → classify đủ 5 nhóm → Delta Deck filter → test 20 cặp chuẩn.
