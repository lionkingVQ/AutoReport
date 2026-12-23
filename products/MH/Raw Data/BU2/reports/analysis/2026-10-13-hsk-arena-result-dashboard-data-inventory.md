# Migii HSK — Đấu trường HSK 3.0: kiểm kê dữ liệu cho dashboard kết quả sau thi

**Ngày phân tích:** 13/10/2026
**Mục đích:** Sau khi thi Đấu trường xong, app hiện thêm 1 dashboard cho học viên: điểm yếu, dạng hay sai, tỷ lệ sai… Báo cáo này kiểm tra **dữ liệu nào đã có / lấy được**, chưa thiết kế UI.
**Nguồn:**
- Code backend `eup-repos/migii_hsk_api_v2` (commit `d48a968e`, 02/10/2026 — "AI chấm Viết V3 + chấm theo lô cho Đấu trường")
- BigQuery GA4 `migii-hsk.analytics_283900292`, event `arena_*`, 12/10 → sáng 13/10/2026 (intraday), **đã loại traffic test** (round `TEST`, web dev, máy ảo, app 2.3.53, userId 503xxx/3261xx và mọi thiết bị/userId liên quan — cùng bộ lọc với `scripts/hsk-arena-dashboard.sql`)

**Giới hạn:** không truy cập được MySQL/Mongo production → phần backend là **đọc code**, chưa xác nhận bằng dữ liệu thật (xem mục 6).
**Liên quan:** [[migii-hsk-strategy-2026]], [[STRATEGY_4M_2026-2028]], [[2026-09-18-hsk-event-tracking-audit]]

---

## 1. TL;DR

1. **Làm được dashboard "điểm yếu theo dạng bài" ngay, và backend đã tính sẵn phần lớn.** Mỗi lượt nộp bài Đấu trường lưu đáp án đúng/sai **từng câu** (`event_test_result.answer`). Backend còn có sẵn 2 API "Companion" cho Arena, trả về % đúng theo **kỹ năng** và **từng dạng bài**, đánh dấu dạng yếu (< 60%), so điểm với **điểm trung bình mọi người** và **% người sai từng câu**. Chưa thấy màn hình nào trong app dùng các API này.
2. **Độ sâu tối đa hiện tại (Nghe/Đọc) là dạng bài và từng câu.** Câu trắc nghiệm **chưa có tag ngữ pháp/từ vựng/chủ đề** đang được dùng (cột `questions.tag` có nhưng backend không đọc, chưa biết giá trị). "Smart Weakness Engine" trong chiến lược giả định mỗi câu có tag kỹ năng, nên **đây là khoảng trống dữ liệu**.
3. **Phần Viết phân tích sâu được nhất.** AI chấm V3 liệt kê **từng lỗi, phân loại từ vựng/ngữ pháp, kèm đoạn sai + cách sửa**. Phần này chỉ có sau **9h sáng hôm sau** (chấm theo lô).
4. **GA4 chỉ dùng được cho khối "quản lý thời gian"**: thời gian từng phần, số câu bỏ trống khi sang phần sớm. GA4 không chứa đáp án.
5. ⚠️ **~38% lượt nộp trên app là `back_exit`** (thoát giữa chừng). Mỗi lượt như vậy chỉ trả lời trung vị 1–5 câu. Dashboard phải **có trạng thái riêng cho bài chưa hoàn thành**, không hiện "bạn yếu tất cả các dạng".

**Phù hợp chiến lược:** đúng hướng "Smart Weakness Engine" (Q3) và "Premium Analytics Dashboard" (Q4) trong [[migii-hsk-strategy-2026]], cũng như positioning "AI coach hiểu điểm yếu". Không có xung đột.

---

## 2. Bản đồ nguồn dữ liệu

### 2.1 MySQL `admin_hsk.event_test_result` — nguồn chính (1 dòng / lượt nộp bài)
Ghi bởi `POST /event/complete-exam` (`src/modules/v1/event/event.service.ts` → `updateResultForEvent`).

| Trường | Nội dung | Dùng cho dashboard |
|---|---|---|
| `answer` (JSON) | mỗi câu `{id, answer[], correct[]}` (`event.dto.ts` `AnswerDetailDto`) | đúng / sai / bỏ trống **từng câu**, có cho **mọi** bài nộp |
| `result_score_parts` | `[{name: Listening/Reading/Writing, score}]` | điểm theo kỹ năng |
| `result_score_total`, `pass_score`, `score` | tổng điểm, điểm đậu, thang điểm | đậu/trượt, khoảng cách tới điểm đậu |
| `correct_count_question`, `count_question`, `work_time`, `time` | số câu đúng/tổng, thời gian làm/thời gian đề | tỷ lệ đúng tổng, tốc độ |
| `writing_score`, `writing_detail` (JSON từng câu Viết: kind, part, maxScore, score, aiResultId, status) | điểm Viết AI | điểm Viết theo dạng, link tới nhận xét AI |
| `writing_status`, `writing_publish_date`, `writing_published_at` | trạng thái chấm theo lô | hiện "Viết đang chấm — có điểm lúc 9h ngày …" |
| `questions_data` | mảng chi tiết `q_type`, `q_kind_key`, `q_index`, `q_user_answer`, `q_check_correct_user_answer` | **chỉ được ghi khi app gọi `POST /companion/overview/arena`** |

Ghép `answer[].id` với bảng `questions` để có `kind` (dạng bài, vd `V3_320002`), `level`, `score`, `tag`.

### 2.2 API "Companion" cho Arena — đã có sẵn
| API | Trả về | Code |
|---|---|---|
| `POST /companion/overview/arena?arena_history_id=` (body: `questions_user`) | điểm user Nghe/Đọc/Viết; **điểm TB mọi người** từng kỹ năng; **% người sai** (`avarage_incorrect`) cho từng câu; đồng thời ghi `questions_data` và cập nhật thống kê toàn kỳ | `companion.service.ts:313` |
| `POST /companion/evaluation?statistical_type=arena&comment_type=free&history_id=` | `skill_evaluations` (mỗi kỹ năng: tổng/đã làm/bỏ trống/đúng/sai/% đúng + câu điều hướng); `kind_statistics` (mỗi **dạng bài**: tên đã dịch, tổng/đúng/sai/bỏ trống/% đúng); dạng < 60% đúng được đánh dấu yếu | `companion.service.ts:117`, `evaluateExam` `:1558` |
| `… comment_type=premium` | Gemini phân tích sâu từng dạng (cần gói Mia comment, ngược lại trả 402) | `companion.service.ts:1722` |

Thống kê toàn kỳ (MongoDB):
- `statistical_questions_arena` (theo câu `question_id + q_index + kind`): done, pass, fail, `avarage_incorrect`, **số người chọn A–F**, số người bỏ trống.
- `statistical_exams_arena` (theo đề): số người làm, đậu/trượt, tỷ lệ đậu, điểm TB tổng và từng kỹ năng.

Tên dạng HSK 3.0 (tiếng Việt + đa ngôn ngữ): `companion/content/navigation.ts` (`V3_310001` "Ghép ảnh với audio", `V3_320002` "Điền vào chỗ trống", `V3_420003` "Sắp xếp thứ tự", `V3_430002` "Viết đoạn văn theo yêu cầu"…).

⚠️ `evaluation` (kiểu arena) đọc `event_test_result.questions_data` → **chỉ chạy được nếu trước đó app đã gọi `overview/arena`**. Nếu chưa, `questions_data` rỗng và API lỗi.

### 2.3 AI chấm Viết V3
`src/modules/v1/scoring/v3/scoring-v3.prompt.ts`, `scoring-v3.rubric.ts`. Output mỗi bài Viết:
- `errors[]`: `type` = `lexical` | `grammar`, `original` (đoạn sai trích nguyên văn), `correction` (cách sửa)
- điểm tiêu chí: `taskResponse`, `lexicalResource`, `grammar` (+ `errorCount`), `coherence`; cờ `isBelowLevel` (dưới mặt bằng cấp độ)

Tra từ `writing_detail[].aiResultId`. Chỉ có sau khi công bố lô (09:00 hôm sau).

### 2.4 GA4 / BigQuery `arena_*` — chỉ có hành vi
| Event | Param hữu ích |
|---|---|
| `arena_section_complete` | `section`, `time_spent_sec`, `how` (manual_next / submit / auto_timeout / back_exit) |
| `arena_section_skip_early` | `section`, `unanswered`, `time_left_sec`, `audio_remaining_sec` (app; **web không có param**) |
| `arena_exam_submit` | `answered`, `duration_sec`, `submit_type` (app; web thiếu) |
| `arena_result_view` | `score`, `pass`, `writing_pending` |
| `arena_question_report_click/submit` | `question_id`, `question_kind`, `section` |

GA4 không có đáp án từng câu → **không dùng để tính điểm yếu**. Chỉ dùng cho khối thời gian và để đo dashboard sau khi ra mắt.

---

## 3. Đề xuất khối dashboard ↔ dữ liệu

| # | Khối | Hiển thị | Nguồn | Có sẵn? | Effort |
|---|---|---|---|---|---|
| 1 | Tổng quan | điểm, đậu/trượt, thiếu bao nhiêu điểm để đậu, **so với điểm TB mọi người** | `event_test_result` + `overview/arena` | ✅ API có | UI |
| 2 | Kỹ năng | % đúng Nghe / Đọc / Viết + câu điều hướng | `evaluation` → `skill_evaluations` | ✅ API có | UI |
| 3 | **Dạng hay sai** | xếp dạng theo % đúng thấp → cao, gắn nhãn "cần luyện" khi < 60% | `evaluation` → `kind_statistics` | ✅ API có | UI |
| 4 | Câu sai "đáng tiếc" | câu đa số người làm đúng mà bạn sai (`avarage_incorrect` thấp); câu "ai cũng sai" | `overview/arena` → `averageIncorrectQuestions` | ✅ API có | UI + logic chọn top |
| 5 | Bẫy đáp án | "62% người cũng chọn B như bạn" | `statistical_questions_arena.total_choose_*` | ⚠️ có trong Mongo, **chưa trả qua API** | BE nhỏ |
| 6 | Viết | điểm từng tiêu chí, số lỗi từ vựng vs ngữ pháp, 2–3 lỗi tiêu biểu + cách sửa | AI V3 (`writing_detail` → aiResultId) | ⚠️ có dữ liệu, cần API trả cho màn kết quả; chỉ có sau 9h hôm sau | BE + UI |
| 7 | Bỏ trống & thời gian | số câu bỏ trống từng phần, thời gian còn dư khi sang phần sớm | `evaluation.not_answered` + `work_time`; thời gian từng phần mới chỉ có ở GA4 | ⚠️ bỏ trống có; thời gian từng phần **chưa lưu backend** | BE/App nếu cần |
| 8 | Điểm yếu theo ngữ pháp / từ vựng / chủ đề (Nghe-Đọc) | radar kỹ năng như chiến lược mô tả | cần tag cho từng câu | ❌ chưa có | Content + BE |
| 9 | CTA | "Luyện dạng X" (deeplink luyện tập theo kind), "Nhận xét AI chi tiết" (Mia premium) | `kind` + gói Mia | ✅ | UI |

**Gợi ý MVP:** khối 1 + 2 + 3 + 4 + 9 (chỉ cần UI vì API đã có), phần Viết hiện "đang chấm". Khối 5–6 làm đợt 2. Khối 8 cần dự án gắn tag nội dung riêng.

---

## 4. Số minh hoạ từ GA4 (kỳ `HSK30-2610`, 12/10 → sáng 13/10, đã loại test)

### 4.1 Bài nộp trên app theo kiểu nộp (`arena_exam_submit`)
| Level | manual (lượt) | trung vị câu đã làm | back_exit (lượt) | trung vị câu đã làm | auto_timeout |
|---|---|---|---|---|---|
| HSK1 | 128 | 40 | 100 | 2 | 8 |
| HSK2 | 45 | 55 | 16 | 1 | 2 |
| HSK3 | 46 | 65 | 15 | 5 | 0 |
| HSK4 | 23 | 69 | 18 | 4 | 2 |
| HSK5 | 9 | 71 | 8 | 3 | 0 |
| HSK6 | 1 | 19 | 5 | 1 | 0 |

→ **162/426 ≈ 38%** lượt nộp trên app là `back_exit` và gần như trống bài. Dashboard cần ngưỡng tối thiểu (vd đã làm < 30% số câu → hiện "Bài chưa hoàn thành, thi lại để xem phân tích" thay vì phân tích điểm yếu). Nên kiểm tra thêm các lượt này có bị tính vào thống kê toàn kỳ (`avarage_incorrect`, điểm TB) không, vì chúng kéo điểm TB xuống.

### 4.2 Viết chờ chấm (`arena_result_view.writing_pending`)
HSK3–6: gần như toàn bộ người xem kết quả thấy `writing_pending = 1` (app HSK3: 61 user có `writing_pending = 1`, 11 user = 0). Nghĩa là lúc vừa thi xong, **dashboard chỉ đủ dữ liệu Nghe/Đọc**. Phần Viết cần màn quay lại hoặc thông báo khi có điểm (đã có API `score-notifications`).

### 4.3 Sang phần sớm (`arena_section_skip_early`, app)
| Level | Phần | user | trung vị thời gian còn dư (giây) | TB câu bỏ trống |
|---|---|---|---|---|
| HSK3 | Đọc | 44 | 672 | 3,4 |
| HSK4 | Đọc | 19 | 495 | 2,3 |
| HSK5 | Đọc | 9 | 754 | 6,9 |
| HSK5 | Nghe | 10 | 323 | 3,8 |

- Với phần **Nghe**, `skip_early` bắn ở gần như mọi lượt sang phần (HSK1: 139 skip_early = 139 manual_next), thời gian dư ~320–340 giây. Khả năng là thời gian còn lại sau khi audio kết thúc chứ không phải bỏ sớm thật → **không dùng phần Nghe cho chỉ số "nộp sớm"** đến khi Tech xác nhận.
- Phần **Đọc** HSK3–5 có tín hiệu thật: còn 8–12 phút mà vẫn bỏ trống 2–7 câu. Đáng đưa vào khối 7 ("Bạn còn 11 phút nhưng bỏ trống 3 câu").

### 4.4 Báo lỗi câu hỏi
49 lượt `arena_question_report_click` trên app, tập trung HSK1 (`V3_110001`, `V3_110004`: mỗi dạng 7 user). Câu bị báo lỗi nội dung sẽ làm sai lệch "dạng hay sai", nên **cần quy trình loại câu lỗi** khỏi thống kê trước khi hiện cho user.

---

## 5. Hạn chế dữ liệu

- **Không có tag ngữ pháp/từ vựng/chủ đề** cho câu Nghe/Đọc → chưa làm được radar kỹ năng chi tiết như chiến lược mô tả.
- **Không có thời gian từng câu**; thời gian từng phần chỉ ở GA4 (theo thiết bị, web thiếu param) và chưa gắn vào `event_test_result`.
- **Viết chỉ có sau 9h hôm sau** → dashboard ngay sau thi thiếu phần Viết với HSK3+.
- Phần lớn điểm TB/% sai toàn kỳ do backend tự tính từ người đã gọi `overview/arena`. Nếu app chưa gọi API này, Mongo đang rỗng và các chỉ số "so với mọi người" chưa có giá trị.
- `evaluateExam` tính % đúng theo dạng trên **tổng câu** (cả câu bỏ trống). Nhất quán nhưng cần ghi rõ trên UI ("đúng 3/10 câu").

---

## 6. Câu hỏi cần Tech xác nhận

1. App (bản 2.3.52) và web đã gọi `POST /companion/overview/arena` sau khi nộp bài chưa? `event_test_result.questions_data` của kỳ `HSK30-2610` có dữ liệu không? Mongo `statistical_questions_arena` / `statistical_exams_arena` có bao nhiêu bản ghi?
2. Cột `questions.tag` (MySQL) và `tag` trong Mongo (`companion/schemas/hsk-question.schema.ts`) đang lưu gì với câu HSK 3.0? Có dùng làm tag ngữ pháp/từ vựng được không?
3. Lượt nộp `back_exit` có tạo dòng `event_test_result` và có bị cộng vào thống kê toàn kỳ không?
4. Có export được `event_test_result.answer` + `questions.kind` của cả kỳ để Product phân tích **dạng hay sai toàn kỳ** (giúp chọn nội dung luyện tập/CTA) không? Có thể xuất cùng bảng `arena-export.service.ts` đang có.
5. Kết quả AI chấm Viết (bảng chứa `aiResultId`) có API trả về cho app sau khi công bố chưa?

---

## 7. Query dùng trong báo cáo

Bộ lọc test giống `scripts/hsk-arena-dashboard.sql` (CTE `e` → `test_dev` → `test_uid` → `test_user`), lọc `d >= 2026-10-12`. Sau đó:

```sql
-- 4.1 / 4.2: nộp bài và xem kết quả
SELECT 'submit' k, p, lvl, submit_type, COUNT(DISTINCT user_pseudo_id) users, COUNT(*) ev,
  APPROX_QUANTILES(answered,2)[OFFSET(1)] med_answered, APPROX_QUANTILES(duration_sec,2)[OFFSET(1)] med_dur
FROM r WHERE event_name = 'arena_exam_submit' GROUP BY 1,2,3,4;
SELECT p, lvl, writing_pending, COUNT(DISTINCT user_pseudo_id), APPROX_QUANTILES(score,2)[OFFSET(1)], AVG(pass)
FROM r WHERE event_name = 'arena_result_view' GROUP BY 1,2,3;

-- 4.3: sang phần sớm
SELECT p, lvl, LOWER(section), COUNT(DISTINCT user_pseudo_id), APPROX_QUANTILES(time_left_sec,2)[OFFSET(1)], AVG(unanswered)
FROM r WHERE event_name = 'arena_section_skip_early' GROUP BY 1,2,3;
```
