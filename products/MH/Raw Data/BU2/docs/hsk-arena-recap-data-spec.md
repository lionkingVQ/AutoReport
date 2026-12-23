# Spec dữ liệu · Tổng kết Đấu trường HSK (story trong app)

**Phiên bản:** recap-v2.1 · 16/10/2026 (thêm Remote Config, thời hạn hiển thị, khóa Premium cho phần cá nhân; bỏ mọi phần phân tích AI)
**Dùng cho:** dev backend (job tính số + API) và dev app Migii HSK iOS/Android (vẽ story).
**Prototype:** https://claude.ai/artifact/Noc31EC3XmW2Vp3ih3k2XL
**Ví dụ JSON trả về:** [[hsk-arena-recap-payload-example.json]] (điền số thật kỳ HSK30-2610, dữ liệu xuất 13/10)
**Cách tính tham chiếu:** `scripts/hsk-arena-recap-from-raw.py`, `scripts/hsk-arena-knowledge-units.py`. Hai script đã chạy trên dữ liệu thật; dev đối chiếu kết quả của mình với chúng.
**PRD:** `product migii/HSK/prd/2026-10-tong-ket-dau-truong-hsk-PRD-draft.md`
**Liên quan:** [[2026-10-14-hsk-arena-knowledge-units]], [[2026-10-13-hsk-arena-result-dashboard-data-inventory]]

Màn **chỉ có trong app Migii HSK** (iOS/Android). Web hsk.migii.net, kể cả web mobile, không có màn này: thí sinh thi trên web muốn xem thì đăng nhập app bằng cùng tài khoản. R1 không có lối vào từ web, SMS hay push. Gồm 2 phần:
- **Tổng quan:** cùng một nội dung cho mọi người, kể cả guest, theo kỳ và cấp độ. API `GET /arena/recap`.
- **Đánh giá của bạn:** riêng người đang xem, mở từ story cuối, **chỉ Premium**. User Free thấy paywall. API `GET /arena/recap/me`.

> **Không có phân tích AI** (quyết định PO 16/10): màn không hiện nhận xét, phân tích, CTA "AI phân tích thêm" hay gợi ý do AI viết. Chỉ hiện số liệu thống kê tính từ bài làm và tag kiến thức đã được giáo viên duyệt. Phần Viết chỉ hiện điểm. API không gọi model AI lúc user mở màn.

### 0. Hiển thị: thời điểm, điểm chạm, thời hạn

| Mục | Quy tắc |
|---|---|
| Thời điểm công bố | Đặt trên **Remote Config** theo `round_code`: `{round_code, publish_at, enabled}` (tên key chốt ở mục 7). Kỳ HSK30-2610: ngày **xx/10**. |
| Điều kiện hiện | `enabled = true` và `now ≥ publish_at` và `now ≤ round.end_at + 7 ngày` và snapshot `published` |
| Popup ở Home | Cùng Remote Config và điều kiện hiện ở trên. Lần mở app đầu tiên (màn Home) từ `publish_at`: popup "Đã có đáp án và tổng kết kỳ thi" hiện **đúng 1 lần**/kỳ (cờ `arena_recap_popup_shown[round_code]`, lưu theo tài khoản; guest theo thiết bị). Chỉ 1 nút **"Xem ngay"** → màn Đấu trường (đặt luôn cờ đã tự mở, nên Tổng kết không tự mở; user tự bấm nút trên thẻ sự kiện) và X. Không ghi số liệu nào (số thí sinh còn thay đổi); chỉ dùng `round.name`. |
| Điểm chạm trong Đấu trường | **Lần đầu** user bấm vào Đấu trường từ `publish_at`: màn tự mở nếu chưa mở từ popup (1 lần/kỳ; cờ `arena_recap_auto_opened[round_code]`, lưu theo tài khoản, guest theo thiết bị). **Từ lần 2:** 2 nút trên thẻ sự kiện "Đã kết thúc": "Xem đáp án" (chỉ user đã thi; đáp án Nghe, Đọc theo cấp + giải thích Học Bá, UI màn kết quả Thi thử, không nhận xét chi tiết) và "Xem tổng quan" (mở story). Chưa thi chỉ có "Xem tổng quan". |
| Hết hạn | Sau `round.end_at + 7 ngày`: không tự mở, ẩn nút "Xem tổng quan". `GET /arena/recap` trả `status = expired`. |
| Phân quyền | Tổng quan: mọi người. Đánh giá của bạn: Premium (subscription còn hạn, lifetime). Free: paywall `source = arena_recap`. Guest: đăng nhập trước. |

Hai cờ "đã hiện popup" và "đã tự mở" nên lưu phía server (vd `user_flags.arena_recap_popup_shown[round_code]`, `user_flags.arena_recap_auto_opened[round_code]`) để đổi máy không hiện lại.

---

## 1. Quy tắc chung (áp cho mọi chỉ số)

| Mã | Quy tắc | Định nghĩa | Tham số mặc định |
|---|---|---|---|
| R1 | Kỳ thi | 1 kỳ = 1 `round_code` (vd `HSK30-2610`), gồm 6 `event_id`, mỗi cấp 1 event (323–328 = HSK 1–6) | — |
| R2 | Loại tài khoản | Bỏ `excluded_user_ids` (test, pre-test), tài khoản nội bộ eUp và đối tác Học Bá | Danh sách do BTC quản lý trong config |
| R3 | **Bài làm nghiêm túc** (lượt hợp lệ) | Lượt đã nộp và thỏa cả hai: (a) số ý trắc nghiệm đã trả lời ≥ `min_answer_ratio` × tổng số ý trắc nghiệm của đề; (b) `duration_sec` ≥ `min_sec_per_item` × số ý đã trả lời | `min_answer_ratio = 0.5`, `min_sec_per_item = 10` |
| R4 | Ý trắc nghiệm | Một ô trả lời được chấm tự động (1 câu có thể nhiều ý). Không gồm câu ví dụ và câu Viết chấm bằng AI | — |
| R5 | **Lượt tốt nhất** | Mỗi user, mỗi cấp: lượt hợp lệ, đã chấm xong, điểm cao nhất; bằng điểm thì lấy lượt làm nhanh hơn, rồi lượt nộp sớm hơn (luật BXH, PRD Đấu trường US-09) | — |
| R6 | Đã chấm xong | `writing_status = 3` (đã chấm Viết AI), hoặc đề không có câu Viết AI | — |
| R7 | Đạt | `score ≥ pass_score` của đề (HSK 1–2: 120/200; HSK 3–6: 180/300) | Lấy từ `event_test.pass_score` |
| R8 | % sai của 1 ý | 1 − (số lần trả lời đúng ÷ số lần đã trả lời). **Không tính câu bỏ trống** | — |
| R9 | Ngưỡng hiện số theo cấp | Chỉ hiện thống kê khi số lượt tốt nhất đã chấm xong ≥ `min_level_n`; nếu không đạt thì `enough_data = false` | `min_level_n = 10` |
| R10 | Ngưỡng câu khó | Một ý chỉ vào "câu khó" khi số lần trả lời ≥ max(10, 30% số lượt hợp lệ của cấp) | — |
| R11 | Ngưỡng đơn vị kiến thức | Tag ngữ pháp, kỹ năng con, chủ đề: ≥ 2 ý và ≥ 30 lần trả lời. Tag từ vựng: ≥ 1 ý và ≥ 30 lần trả lời | — |
| R12 | Thời điểm tính | Job chạy 1 lần sau khi kỳ kết thúc và mọi bài đã chấm Viết; lưu snapshot. Chạy lại khi BTC sửa đáp án hoặc tag | — |
| R13 | Riêng tư | API tổng quan không trả tên, email, SĐT, user_id. Top 3 chỉ trả điểm, giờ nộp và tên đã che (nếu BTC duyệt hiện tên) | — |
| R14 | Ý bỏ trống | Ý bỏ trống **có thể không nằm trong** mảng `answer` của bài nộp. Danh sách ý phải lấy từ đề (`event_test.parts`). Chỉ số cá nhân coi ý vắng mặt là bỏ trống, tính là sai; chỉ số theo câu (R8) không tính ý này | — |

Ví dụ kỳ HSK30-2610 (số xuất 13/10): áp R2 + R3 loại **428 lượt**, còn **796 lượt hợp lệ của 682 thí sinh**.

---

## 2. Dữ liệu đầu vào backend cần có

| Nguồn | Trường cần | Ghi chú |
|---|---|---|
| `event_test_result` | `id, user_id, event_id, test_id, answer` (đúng/sai từng ý), `result_score_total, result_score_parts, pass_score, work_time, writing_status, writing_detail, created_at` | Đã có |
| Phiên thi (session) | `exam_started_at, submitted_at, duration_sec, section_state.advanced_at` (mốc chuyển phần), `tab_leave_count` | Đã có trong file raw xuất 13/10; cần có trong DB/job |
| `event_test` | `parts` (thứ tự câu), `pass_score`, `score` (thang) | Đã có |
| Meta câu | `question_id, sub_index, kind, skill, correct_answer`, **`exam_no`** (số câu hiển thị trên đề) | Cần thêm `exam_no`; hiện đang suy từ thứ tự mã câu |
| Nội dung đề | Nội dung phương án (`option_text`) để hiện "hay chọn nhầm …" | Có trong file đề Học Bá; dạng chọn tranh cần thêm mô tả tranh |
| **Tag kiến thức** (bảng mới `question_knowledge_tag`) | `question_id, sub_index, grammar[] (≤2), vocab[] (≤3), subskill, topic, trap_reason, confidence, reviewed_by, reviewed_at` | AI gắn sẵn cho kỳ này (file `reports/analysis/2026-10-14-hsk-arena-knowledge-units.xlsx`). Chỉ hiện cho học viên các tag đã được giáo viên duyệt |
| Điểm chấm Viết | `ai_result_id, score, max_score, status` | Đã có. **Chỉ lấy điểm**, không dùng nhận xét hay `errors[]` |
| Tên dạng bài | `kind → tên tiếng Việt` | Có trong `companion/content/language/map_kind_practice_question_language.ts` |

---

## 3. Phần Tổng quan · `GET /arena/recap?round_code=…`

### 3.1 Cấp kỳ thi (`summary`)

| Trường | Ý nghĩa | Công thức | Story |
|---|---|---|---|
| `participants` | Số thí sinh | Đếm user khác nhau có ≥ 1 lượt hợp lệ (R3), mọi cấp | Bìa |
| `valid_attempts` | Số bài thi hợp lệ | Đếm lượt hợp lệ | Bìa |
| `excluded_attempts` | Số lượt bị loại | Lượt đã nộp − lượt hợp lệ − lượt của tài khoản bị loại (R2). **Chỉ dùng nội bộ, không hiện** | — |
| `graded_best` | Số lượt tốt nhất đã chấm | Đếm cặp (user, cấp) có lượt tốt nhất (R5) | — |
| `passed` | Số đạt | Đếm lượt tốt nhất đạt (R7) | — |
| `pass_rate` | Tỷ lệ đạt chung | `passed ÷ graded_best` | Bìa |
| `perfect_scores` | Số điểm tuyệt đối | Lượt tốt nhất có `score = max_score` | Bìa |

### 3.2 Cấp độ (`levels[]`, mỗi HSK 1 phần tử)

| Trường | Ý nghĩa | Công thức | Story |
|---|---|---|---|
| `level, event_id, max_score, pass_score` | Định danh cấp | Từ `event_test` | mọi story |
| `enough_data` | Đủ dữ liệu để hiện | `graded ≥ min_level_n` (R9) | Cả 6 cấp, "chưa đủ" |
| `participants` | Thí sinh của cấp | User khác nhau có lượt hợp lệ ở cấp | Cả 6 cấp |
| `valid_attempts` | Bài hợp lệ của cấp | — | — |
| `graded` | Lượt tốt nhất đã chấm xong | — | Điểm số |
| `pending_writing` | Còn chờ chấm Viết | `participants − graded` | Điểm số (ghi chú) |
| `passed, pass_rate` | Đạt | Trên lượt tốt nhất | Cả 6 cấp, Điểm số |
| `score_mean, score_median, score_max` | Điểm TB, trung vị, cao nhất | Trên lượt tốt nhất | Điểm số |
| `perfect_scores` | Số điểm tuyệt đối | — | Điểm số, Top 3 |
| `score_histogram[]` | Phân bố điểm | Đếm lượt tốt nhất theo khoảng 20 điểm: `{from, to, count}`; khoảng cuối gồm điểm tối đa | Phân bố điểm |
| `top3[]` | Top 3 | Theo luật BXH: điểm giảm dần → thời lượng làm bài tăng dần → giờ nộp tăng dần. Cấu trúc `{rank, score, duration_min, submitted_at, display_name_masked}`. Nên lấy thẳng từ BXH chung cuộc | Top 3 |
| `time_median_min` | Thời gian làm cả bài | Trung vị `duration_sec` của lượt hợp lệ ÷ 60 | Theo từng phần |
| `skills[]` | Theo kỹ năng Nghe/Đọc/Viết | `{skill, accuracy, score_mean, score_max, time_median_min}`. `accuracy` = đúng ÷ đã trả lời trên mọi ý của kỹ năng (R8); `score_mean` = TB điểm phần trên lượt tốt nhất; `time_median_min` = trung vị thời gian của phần, tính từ `section_state.advanced_at` | Theo từng phần |
| `kinds[]` | Theo dạng bài | `{kind, name, skill, items, answers, error_rate}`, sắp `error_rate` giảm dần | Dạng bài hay sai |
| `hardest_items[]` | Câu khó nhất (top 3–5) | Ý đạt R10, sắp `error_rate` giảm dần: `{question_id, sub_index, exam_no, skill, kind, error_rate, correct_option, correct_text, top_wrong_option, top_wrong_rate, top_wrong_text, trap_reason}`. `top_wrong_*` = phương án sai được chọn nhiều nhất | Câu khó nhất |
| `char_mistakes[]` | Chữ Hán hay viết nhầm | Với ý trả lời bằng chữ (vd V3_230002, V3_330001): `{correct, wrong, wrong_rate, correct_rate}`, chỉ tính câu trả lời là chữ Hán | Phần Viết |
| `order_mistakes[]` | Lỗi sắp xếp câu | Với ý dạng sắp xếp (vd V3_520002): `{correct, correct_rate, top_wrong, top_wrong_rate}` | Phần Viết |
| `ai_writing[]` | Viết AI | Theo dạng câu Viết AI: `{kind, name, avg_score_pct, n}`, chỉ tính bài có `status = done` | Phần Viết |
| `knowledge.grammar[]` | Điểm ngữ pháp hay sai | Gộp mọi ý có tag (đã duyệt), áp R11: `{tag, items, answers, error_rate}` | Kiến thức nhiều bạn sai |
| `knowledge.vocab[]` | Từ vựng hay vấp | Như trên, theo tag từ vựng | Kiến thức nhiều bạn sai |
| `knowledge.subskill[]`, `knowledge.topic[]` | Kỹ năng con, chủ đề | Như trên | (dự phòng) |

---

## 4. Phần Đánh giá của bạn · `GET /arena/recap/me?round_code=…`

Chỉ trả cho người đã đăng nhập. **Server kiểm tra Premium**: không Premium thì trả `status = locked_premium` và chỉ kèm `attempts_count`, `best_total` (đủ để paywall ghi "Bạn đã thi 3 lượt · lượt tốt nhất 185 điểm"), **không** trả dữ liệu đánh giá. Trả mọi lượt của user ở **mọi cấp** (số lượt không giới hạn, vòng quay có thể tặng thêm lượt); truyền `attempt_no` để lấy đánh giá chi tiết của 1 lượt, cấp suy ra từ lượt (mặc định `default_attempt`), xem 4.3.

### 4.1 Trạng thái (`status`) quyết định story hiện gì

| `status` | Điều kiện | App hiện |
|---|---|---|
| `locked_premium` | Có ít nhất 1 lượt đánh giá được (`graded`) nhưng chưa Premium | Paywall nâng cấp. Mua thành công thì gọi lại `/me` |
| `graded` | Có lượt tốt nhất (R5) | Đủ 8 story đánh giá |
| `pending_writing` | Có lượt hợp lệ nhưng chưa chấm xong Viết | Story "Đang chấm Viết". **Không paywall**, kể cả Free |
| `no_valid_attempt` | Có nộp bài nhưng mọi lượt đều trả lời < 50% số ý | "Bài của bạn chưa đủ để đánh giá" + danh sách lượt + nút luyện đề. **Không paywall**, kể cả Free. Xem 4.4 |
| `not_participated` | Không có lượt nào | Story cuối hiện "Nhắc tôi kỳ sau", không có nút đánh giá, không paywall |

### 4.2 Trường dữ liệu của 1 lượt (lượt đang xem)

Các trường `best_attempt.*`, `kinds[]`, `knowledge.*`, `missed_easy_items[]`, `ai_writing[]` dưới đây là **của lượt đang xem** (`attempt_no`). Mặc định là lượt tốt nhất nên giữ tên `best_attempt`. Khi user chọn lượt khác, app gọi lại API với `attempt_no` và nhận cùng cấu trúc.

| Trường | Ý nghĩa | Công thức | Story |
|---|---|---|---|
| `level, attempts_total, attempts_valid` | Cấp, số lượt | — | — |
| `best_attempt.score, max_score, pass_score, passed` | Điểm lượt tốt nhất | R5, R7 | Lượt thi tốt nhất |
| `best_attempt.percentile_below` | Cao hơn x% thí sinh | Số lượt tốt nhất cùng cấp có điểm < điểm user, chia tổng | Lượt thi tốt nhất |
| `best_attempt.rank, rank_total` | Hạng / tổng | 1 + số lượt tốt nhất có điểm cao hơn; dùng đúng hạng BXH nếu có | Lượt thi tốt nhất |
| `best_attempt.skills[]` | Điểm từng phần so với TB | `{skill, score, score_max, level_mean}`; `level_mean` = `levels[].skills[].score_mean` | Điểm từng phần |
| `kinds[]` | % đúng theo dạng so với mọi người | `{kind, name, skill, correct, total, accuracy, level_accuracy}`. `accuracy` của user tính **cả câu bỏ trống là sai**; `level_accuracy` = 1 − `levels[].kinds[].error_rate` | Dạng bạn nên luyện |
| `knowledge.grammar[]` | Điểm ngữ pháp so với mọi người | `{tag, correct, total, accuracy, level_accuracy, wrong_exam_no[]}`. Chỉ trả tag có `accuracy < level_accuracy`, sắp chênh lệch giảm dần | Kiến thức bạn nên ôn |
| `knowledge.wrong_vocab[]` | Từ vựng trong các câu sai | Gộp tag từ vựng của các ý user sai, ≤ 6 từ, đếm nhiều nhất trước | Kiến thức bạn nên ôn |
| `missed_easy_items[]` | Câu đáng tiếc | Ý user sai hoặc bỏ trống mà `level_accuracy ≥ 0.7`; top 3 theo `level_accuracy`: `{question_id, sub_index, exam_no, skill, kind, level_accuracy, user_answer_blank}` | Câu đáng tiếc |
| `ai_writing[]` | Điểm Viết AI từng câu | `{question_id, kind, score, score_max, level_avg_pct}`. Không trả nhận xét/lỗi | Phần Viết |
| `best_attempt.duration_min, answered, objective_items, blank` | Thời gian, số câu đã làm | `duration_sec ÷ 60`; `blank = objective_items − answered` | Thời gian |
| `best_attempt.time_by_skill[]` | Thời gian từng phần so với mọi người | `{skill, min, level_median_min}` từ `section_state.advanced_at` | Thời gian |
| `recommendations[]` | Gợi ý ôn (2–4 mục) | 2 dạng có `accuracy − level_accuracy` thấp nhất + 2 điểm ngữ pháp yếu nhất: `{type: kind \| grammar, ref, title, reason, deeplink}` | Gợi ý cho kỳ sau |

`part_max` (mới): điểm tối đa từng phần của cấp, `{Nghe, Đọc, Viết}`. HSK 2 = 80/80/40, các cấp khác 100/phần.

### 4.3 Nhiều lượt thi, nhiều cấp (không giới hạn số lượt)

Số lượt **không giới hạn**: mặc định 3 lượt, nhưng vòng quay sau bài thi có thể tặng thêm lượt. User cũng có thể thi nhiều cấp trong cùng kỳ. Số liệu kỳ HSK30-2610: 823 user 1 lượt, 144 user 2 lượt, 35 user 3 lượt, 2 user 4 lượt; 66 user thi từ 2 cấp trở lên. Mẫu hay gặp: lượt 1 bỏ dở, lượt 2 làm lại. 47/56 người làm lại cùng cấp gặp **cùng một đề**. Điểm lượt cuối so với lượt đầu tăng trung vị 10 điểm; 39/56 người tăng.

`/me` trả **mọi lượt của user ở mọi cấp** trong một danh sách, đánh số chung theo giờ nộp. Mỗi lượt mang `level`. Chọn lượt nào thì toàn bộ đánh giá tính theo **cấp của lượt đó** (so với thí sinh cùng cấp).

| Trường | Ý nghĩa | Công thức |
|---|---|---|
| `levels[]` | Các cấp user đã thi trong kỳ | — |
| `attempts[]` | Mọi lượt đã nộp ở **mọi cấp**, theo thời gian nộp | `{attempt_no (1..n, chung mọi cấp), level, attempt_no_in_level, attempt_id, submitted_at, duration_min, answered, objective_items, score, passed, graded, analyzable, counts_in_stats, is_leaderboard, flag}` |
| `attempts[].analyzable` | Lượt đủ để đánh giá | `answered ≥ min_answer_ratio × objective_items` (vế a của R3) và đã chấm xong |
| `attempts[].counts_in_stats` | Lượt có được tính vào số liệu tổng quan không | Thỏa đủ R3 |
| `attempts[].flag` | Lý do không tính vào tổng quan | `few_answers` (làm < 50% số ý; app hiện "Chưa hoàn thành", không phân tích) · `too_fast` (đủ câu nhưng < 10 giây/ý, thường là làm lại cùng đề rất nhanh; vẫn phân tích được) · `null` |
| `attempts[].is_leaderboard` | Lượt tính BXH **của cấp đó** | Điểm cao nhất trong mọi lượt cùng cấp, bằng điểm thì lượt sớm hơn (theo luật BXH hiện tại). Mỗi cấp có 1 lượt tính BXH |
| `default_attempt` | Lượt mở mặc định | Lượt tính BXH của **cấp có lượt `analyzable` gần nhất**. Không có lượt nào `analyzable` thì `null` (xem 4.1) |
| `progress_by_level` | Tiến bộ qua các lượt, **theo từng cấp** (chỉ cấp có ≥ 2 lượt `analyzable`) | `{level: {attempts: [attempt_no...], scores: [...], delta: điểm lượt cuối − lượt đầu, skills: {Nghe: [70, 80, 90], …}, kinds_change: [{kind, first_accuracy, last_accuracy, delta}], repeated_wrong: [{question_id, sub_index, exam_no, skill, kind, level_accuracy}], repeated_wrong_n, same_exam}}`. Không so giữa các cấp khác nhau |
| `progress_by_level[].repeated_wrong[]` | Câu sai ở **mọi** lượt phân tích được của cấp | Giao các tập ý sai (kể cả bỏ trống) của các lượt; sắp theo `level_accuracy` giảm dần, lấy top 5. Đây là tín hiệu điểm yếu mạnh hơn sai 1 lần |
| `knowledge_all_by_level` | Ngữ pháp gộp mọi lượt của từng cấp | Như `knowledge.grammar[]` nhưng cộng `correct/total` qua các lượt `analyzable` cùng cấp |

Tham số: `GET /arena/recap/me?round_code=&attempt_no=` (bỏ `level`: cấp suy ra từ lượt).

**App:**
- Chip **"Lượt n · HSK x ▾"** ở góc trên mở danh sách mọi lượt: "Lượt n · HSK x · điểm · tính BXH", kèm giờ nộp; lượt `few_answers` hiện mờ, không chọn được.
- Chọn lượt nào thì toàn bộ story đánh giá phía sau đổi theo lượt đó và theo cấp của lượt đó. Quay về Tổng kết chung thì phần tổng quan mở đúng cấp này.
- Story "Các lượt thi của bạn" liệt kê đủ các lượt, ghi cấp từng lượt khi user thi nhiều cấp, và lượt tính BXH của từng cấp.
- Story "Tiến bộ qua các lượt" dùng `progress_by_level[level của lượt đang xem]`; cấp chỉ có 1 lượt thì ẩn.
- User chỉ có 1 lượt thì ẩn chip, story Các lượt và story Tiến bộ.

⚠️ **Rủi ro cần BTC quyết định.** Lượt thi lại dùng cùng đề, nên có người thuộc đáp án rồi làm lại rất nhanh để lấy điểm cao. Ví dụ kỳ này có lượt HSK 3 đạt 289 điểm trong 11 phút ở lượt 3, và nhiều lượt HSK 1 đạt 190–195 điểm trong 3–4 phút. Theo luật hiện tại, những lượt này vẫn tính BXH. Có 3 phương án:
- đổi đề cho mỗi lượt;
- BXH chỉ tính lượt đầu tiên hợp lệ;
- loại các lượt `too_fast` khỏi BXH.

**Lưu ý hiển thị:** mỗi điểm ngữ pháp chỉ có 1–6 ý trong một đề, nên app luôn hiện câu "Dựa trên 1 đề, đây là gợi ý ôn". Khi có lịch sử luyện tập gắn cùng bộ tag, có thể cộng dồn để thành điểm yếu thật.

---

### 4.4 Các trường hợp theo kết quả bài làm

Đã chạy prototype với **toàn bộ 1.076 user thật** của kỳ HSK30-2610 (mỗi user × mỗi cấp × mọi lượt, cả Free và Premium): không lỗi, không còn chữ `undefined/NaN/null`. Số user là số thật của kỳ này.

| Trường hợp | Số user kỳ này | Quy tắc hiển thị |
|---|---|---|
| Gần như không làm bài: mọi lượt trả lời < 50% số ý (R3) | 304 (28%), trong đó 79 không trả lời ý nào | `status = no_valid_attempt`. Nút ở story cuối là "Xem kết quả của bạn", **không paywall** (kể cả Free). 1 story: "Bài của bạn chưa đủ để đánh giá", danh sách lượt (giờ nộp, điểm, số ý đã trả lời hoặc "Chưa trả lời câu nào"), ghi rõ lượt này không tính vào số liệu chung, nút "Luyện đề HSK n". Không có chip chọn lượt, không phân tích. |
| Đủ ý nhưng chưa chấm xong Viết | 34 | `status = pending_writing`. Không paywall. 1 story "Bài Viết của bạn đang được chấm". Bình thường không xảy ra vì chỉ công bố sau khi chấm xong (R12). |
| Có cả lượt bỏ dở và lượt hợp lệ | 54 | Đánh giá các lượt hợp lệ; lượt bỏ dở hiện mờ trong story "Các lượt thi", không chọn được (4.3). |
| Lượt tốt nhất làm quá nhanh (< 10 giây/ý, R3) | 39 | Vẫn đánh giá (đủ ≥ 50% ý). Story đầu ghi "Lượt này làm rất nhanh nên không tính vào số liệu chung". |
| Điểm tuyệt đối | 94 | Story đầu: "Điểm tuyệt đối HSK n", "Bạn là 1 trong x thí sinh làm đúng tất cả" (x = số thí sinh cùng điểm tối đa). Dạng bài: "Bạn không sai dạng bài nào" + các dạng nhiều bạn sai nhất mà bạn đúng 100%, không có nút luyện. Ẩn Kiến thức nên ôn, Câu đáng tiếc. Gợi ý cuối: "Sẵn sàng thử sức HSK n+1" + nút "Luyện đề HSK n+1" (HSK 6: "Giữ vững phong độ"). |
| Không có dạng nào thấp hơn mọi người | 165 (gồm 94 tuyệt đối) | **Không** dùng tiêu đề "Dạng bạn nên luyện thêm". Còn ý sai → "Bạn chỉ còn sai ở n dạng" (dạng đó đã hơn mọi người), có nút luyện. Không sai → như dòng trên. |
| Gần tối đa (≥ 90% điểm tối đa) | 228 | Gợi ý cuối: "Ôn thêm n mục để chạm điểm tối đa". Gợi ý lấy theo thứ tự: dạng dưới TB → dạng còn ý sai → điểm ngữ pháp dưới TB → phần Viết nếu chưa đạt 100%. |
| Bằng điểm người khác | — | Nói "đồng hạng r cùng x bạn khác (BXH xếp tiếp theo thời gian làm bài)". `rank` trong đánh giá chỉ tính theo điểm, hạng BXH thật theo R5. |
| Chưa đạt | 165 | Như bình thường, nhãn "Chưa đạt HSK n". |
| Lượt sau thấp hơn lượt trước | 20 | Story Tiến bộ: "Lượt sau thấp hơn x điểm". |
| Cấp ít thí sinh (< 10 bài đã chấm, R9; kỳ này HSK 6) | 7 có đánh giá | Phần cá nhân **không so với mọi người**: story đầu chỉ ghi hạng r/n và lý do; Điểm từng phần bỏ vạch trung bình; Dạng bài xếp theo % đúng của chính user ("Dạng bạn đúng ít nhất"); ẩn Kiến thức nên ôn, Câu đáng tiếc; Viết, Thời gian bỏ phần "mọi người"; gợi ý cuối theo dạng user đúng ít nhất. |
| HSK 2: điểm từng phần không theo thang 100 | 141 | Tối đa Nghe 80, Đọc 80, Viết 40 (các cấp khác 100/phần). API trả `part_max` cho từng phần; thanh và nhãn tính theo `part_max`. |
| Không có thời gian từng phần | 7 | Story Thời gian chỉ hiện tổng phút. |
| Hơn 3 lượt (vòng quay tặng lượt) | 2 user 4 lượt | Hợp lệ. App hiện đủ mọi lượt, không giới hạn. |
| Thi nhiều cấp | 66 user | Chip "Lượt n · HSK x" liệt kê mọi lượt ở mọi cấp; mặc định lượt tính BXH của cấp thi gần nhất (4.3). |
| Chưa thi / guest | — | Như 4.1. |

## 5. Story ↔ trường dữ liệu

| # | Story (tổng quan) | Trường dùng | Ẩn khi |
|---|---|---|---|
| 1 | Bìa | `summary.*` | — |
| 2 | Cả 6 cấp | `levels[].participants, pass_rate, score_mean, enough_data` | — |
| 3 | Điểm số | `pass_rate, passed, graded, score_mean, score_median, score_max, perfect_scores, pending_writing` | `enough_data = false` thì thay bằng story "chưa đủ thí sinh" |
| 4 | Phân bố điểm | `score_histogram, pass_score` | như trên |
| 5 | Top 3 | `top3, perfect_scores` | như trên |
| 6 | Theo từng phần | `skills[], time_median_min` | như trên |
| 7 | Dạng bài hay sai | `kinds[0..4]` | như trên |
| 8 | Kiến thức nhiều bạn sai | `knowledge.grammar[0..3], knowledge.vocab[0..4]` | Rỗng (chưa có tag đã duyệt) |
| 9 | Câu khó nhất | `hardest_items[0..2]` (gồm `trap_reason`) | Rỗng |
| 10 | Phần Viết | `char_mistakes` → `order_mistakes` → `ai_writing` (story ưu tiên mục có dữ liệu trước) | Cả 3 rỗng (vd HSK 1) |
| 11 | Kỳ sau + nút "Xem đánh giá của bạn" | `/me.status` | — |

| # | Story (đánh giá của bạn) | Trường dùng |
|---|---|---|
| 1 | Lượt thi tốt nhất (hoặc lượt đang xem) | `best_attempt.score, max_score, passed, percentile_below, rank, rank_total` |
| 1a | Các lượt thi của bạn (ẩn nếu 1 lượt) | `attempts[]`, `default_attempt` |
| 1b | Tiến bộ qua các lượt (ẩn nếu < 2 lượt phân tích được) | `progress.*` |
| 2 | Điểm từng phần | `best_attempt.skills[]` |
| 3 | Dạng bạn nên luyện | `kinds[]` |
| 4 | Kiến thức bạn nên ôn | `knowledge.grammar[], knowledge.wrong_vocab[]` |
| 5 | Câu đáng tiếc | `missed_easy_items[]` |
| 6 | Phần Viết | `ai_writing[]` (ẩn nếu rỗng) |
| 7 | Thời gian làm bài | `best_attempt.duration_min, answered, objective_items, time_by_skill[]` |
| 8 | Gợi ý ôn | `recommendations[]` |

---

## 6. Tracking (GA4) để đo màn này

| Event | Khi nào | Param |
|---|---|---|
| `arena_recap_view` | Mở màn tổng kết (chỉ app) | `round_code, level, entry` (`auto_open` \| `arena_button`), `is_premium` |
| `arena_answers_view` | Mở màn Xem đáp án | `round_code, level, attempt_no, entry` (`arena_button` \| `recap`) |
| `arena_recap_popup_view` | Popup ở Home hiện | `round_code, participated` |
| `arena_recap_popup_click` | Bấm trên popup | `round_code, target` (`go` \| `close`) |
| `arena_recap_story_view` | Mỗi story hiện | `round_code, part` (`all` \| `me`), `story_id, index` |
| `arena_recap_complete` | Tới story cuối | `round_code, part` |
| `arena_recap_level_change` | Đổi cấp | `from, to` |
| `arena_recap_me_open` | Bấm "Xem đánh giá của bạn" | `round_code, level, status, is_premium` |
| `arena_recap_paywall_view` | Hiện paywall từ màn tổng kết | `round_code, level, attempts_count` |
| `arena_recap_paywall_close` | Đóng paywall | `round_code, result` (`purchased` \| `dismissed`) |
| (đơn mua) | Mua từ paywall | `source = arena_recap` để đo doanh thu |
| `arena_recap_cta_click` | Bấm nút | `story_id, target` (`practice_kind` \| `practice_grammar` \| `review_attempt` \| `leaderboard` \| `livestream` \| `remind` \| `share`), `ref` |

---

## 7. Việc cần chốt trước khi build

1. Danh sách `excluded_user_ids` của kỳ (tài khoản test, nội bộ, đối tác).
2. BTC có cho hiện tên đã che trong Top 3 không. Prototype đang chỉ hiện "Hạng n".
3. Thêm `exam_no` cho từng ý; cần cho story câu khó và câu đáng tiếc.
4. Tạo bảng `question_knowledge_tag` và quy trình giáo viên duyệt. Chỉ hiện tag đã duyệt.
5. ~~API trả `errors[]` lỗi Viết~~: bỏ, dashboard không có phân tích AI.
6. Mô tả tranh cho dạng chọn tranh, để có `trap_reason` cho dạng này.
7. Ngày kết thúc kỳ (`round.end_at`), ngày công bố Tổng kết **xx/10** và tên key Remote Config.
8. Luật BXH với lượt thi lại cùng đề (xem cảnh báo ở 4.3).
9. Thứ tự với các popup khác khi vào Đấu trường (thông báo giải, "Đã có điểm", livestream). Đề xuất: popup giải → Tổng kết → còn lại để lần sau.
11. Premium dùng thử (trial) có được xem phần cá nhân không; gói/ưu đãi trên paywall.
10. Số liệu tổng quan vẫn tính trên **mọi thí sinh**, kể cả thi trên web; chỉ nơi hiển thị là app. Thí sinh thi trên web chỉ xem được phần cá nhân nếu đăng nhập app bằng đúng tài khoản đã thi.
