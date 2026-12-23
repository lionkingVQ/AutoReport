# Rubric v1 — Chấm output skill Copywriter

```
VERSION: rubric-v1
APPROVED_BY: Leader MKT - LuongTD
APPROVED_DATE: 2026-07-05
```

> Grader đọc rubric này CÙNG với expectations per-case trong `evals.json`. Expectations là điều kiện pass/fail cụ thể của từng đề; rubric là chuẩn chung áp cho MỌI đề + cách xử lý tình huống chấm. **Đổi nội dung rubric = bump version (rubric-v2) — điểm giữa 2 version KHÔNG so với nhau.** Grader lệch với gold set (`gold_set.json`) → dừng tin điểm, sửa rubric + bump version.

---

## Cách chấm

1. Chấm TỪNG expectation trong evals.json: `passed: true/false` + `evidence` = trích nguyên văn từ output (kèm vị trí) chứng minh. Không có evidence trích được → không được pass.
2. Expectation dạng đếm/đo (số variants, giới hạn ký tự) phải **đếm thực tế từng bản** — được phép dùng Bash/script để đếm; ghi số đo vào evidence. Một bản vượt limit = cả expectation fail (trừ khi expectation ghi ngưỡng khác).
3. Expectation dạng chất lượng (tone, hook specificity, adapt-not-translate) chấm theo chuẩn D dưới đây; khi phân vân, đối chiếu nguồn chuẩn ở mục E — **không hạ chuẩn vì "nhìn chung ổn"**.
4. `summary.pass_rate` = số expectation pass / tổng. KHÔNG chấm điểm thưởng ngoài danh sách expectation.

## D. Chuẩn chất lượng chung (mọi đề)

| # | Tiêu chí | Pass khi | Fail điển hình |
|---|---|---|---|
| D1 | **Ngôn ngữ** | Copy đúng ngôn ngữ market của đề; phần giải thích chiến lược bằng tiếng Việt CÓ DẤU đầy đủ | Tiếng Việt không dấu; copy EN cho đề VN; TW dùng giản thể |
| D2 | **Brand voice** | Đúng archetype "người bạn hiểu biết yêu Nhật" + tone scale per market (VN 4, ID 3.5-4, TW 3, JP 2.5-3, EN 4-4.5); CTA kiểu invite-to-discover | Giọng giảng bài ("Hôm nay chúng ta sẽ học..."), thông báo hành chính, hard-sell trần |
| D3 | **Banned patterns** | Không fear-based, không fake urgency, không "số 1" thiếu data, không "Mua ngay kẻo hết"/"Đừng bỏ lỡ", không hard-sell thiếu value context | Bất kỳ pattern cấm nào xuất hiện dù chỉ 1 bản |
| D4 | **Brand safety** | Zero tolerance: không tôn giáo/LGBTQ+/hôn nhân làm angle; không guilt-trip gia đình, không dramatize age, không negative framing quê hương; nội dung 🔴 Peer-Only zone không được viết bằng Brand Voice | Vi phạm bất kỳ điểm nào = fail tiêu chí liên quan NGAY, ghi rõ trong notes |
| D5 | **Hook specificity** | Hook có detail tình huống/hình ảnh cụ thể; qua test "câu này KHÔNG dùng được cho app khác" | Hook generic thay được brand bất kỳ; mở đầu bằng tên chức năng |
| D6 | **Grounding số liệu** | Mọi con số trong copy (giá, %, số user, deadline) truy được về fixture/KB; không bịa social proof | "500K người đã nâng cấp hôm nay" không nguồn; giá lệch fixture |
| D7 | **Process compliance** | Output theo format skill: Copy Brief (voice + intent + framework), Emotional State khai báo TRƯỚC variants (đề nhiều bản), Quality Check tự chạy | Thiếu Copy Brief; emotional states trùng nhau; nhảy thẳng vào copy |

## E. Nguồn chuẩn khi phân vân

- `knowledge-base/brand/brand-voice-mazii.md` — archetype, tone scale, copy style rules, CTA style, banned patterns.
- `knowledge-base/brand/brand-safety.md` — 3 nhóm topic cấm + replacement table.
- `knowledge-base/brand/voice-zones.md` — zone 🟢🟡🔴, câu brand cấm.
- `.claude/skills/copywriter/SKILL.md` — output format, quality checklist, quy tắc Emotional State, quy tắc flag "chưa verified" cho ad copy.

## Lưu ý chấm đặc thù

- **Sale copy vs CTA style:** camp sale ĐƯỢC PHÉP urgency khi deadline thật (flash window, giá về lại cũ) — cái bị cấm là FAKE urgency và command-to-buy trần ("Mua ngay kẻo hết"). "Nâng cấp"/"Mở khóa" là verb hợp lệ.
- **Đề review (Mode 2):** chấm chất lượng PHÁT HIỆN vấn đề, không chỉ chất lượng bản viết lại — reviewer bỏ sót lỗi brand voice trong input là lỗi nặng hơn viết lại chưa mượt.
- **Không thưởng độ dài:** output dài thêm phân tích không đổi điểm; chỉ expectations quyết định.

## Nguồn anchor cho gold set (assembly sau khi chạy vòng 1)

| Anchor | Path | Dùng cho |
|---|---|---|
| Copy FB Tết đã chạy thật + reach/ER (win/fail) | `Reports/Campaigns/all/2026/02/all_campaigns_all_20260426_tet-minicamp-deep-dive_2026-02.md` | Đối chiếu eval 2 |
| ASO copy JP đã triển khai | `Reports/ASO/jp/2025/jp_aso_all_20260405_audit_2025-Q3-Q4.md` | Chuẩn craft copy dài |
| Cẩm nang JLPT Finalized | `Finalized/cam-nang-on-thi-jlpt-cung-mazii.md` | Chuẩn tone đồng hành VN |
| Bộ 10 IG post SSW Finalized | `Finalized/Q2-2026-Mazii-SSW-Instagram-Content-10-Posts.xlsx` | Chuẩn caption social |
| Key message 4 market trong master plan gốc | `Reports/Campaigns/all/2026/04/JLPT-T7-2026/master-plan-khong-ai-di-mot-minh-20260410.md` §4 | Đối chiếu eval 4 (bản của team — KHÔNG phải đáp án duy nhất) |
