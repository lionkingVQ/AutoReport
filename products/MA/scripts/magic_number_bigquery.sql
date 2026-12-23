-- =============================================================================
-- MAGIC NUMBER — User-level feature table (GA4 export → BigQuery)
-- Mục đích: tạo bảng CẤP USER nối hành vi sớm (tuần đầu) với retention về sau,
--           để tìm magic number THẬT (quét ngưỡng + tìm điểm gãy khúc + khử confounder).
-- Property: Mazii (Japanese). Output: 1 dòng / user trong cohort.
-- -----------------------------------------------------------------------------
-- CÁCH DÙNG:
--   1. Thay <PROJECT> và <PROPERTY_ID> bằng dataset GA4 export thật của Mazii.
--      Dataset GA4 thường có dạng:  `your-project.analytics_123456789.events_*`
--   2. Chạy trong BigQuery. Mặc định chỉ quét app (IOS + ANDROID), bỏ WEB
--      (WEB ~94,6% volume nhưng intent thấp, không có vòng lặp notebook/login).
--   3. Export kết quả ra CSV (BigQuery > Save results > CSV / hoặc tới GCS nếu lớn).
--   4. Đặt CSV vào:  Raw Data/Product Performance Metrics/magic_number_userlevel.csv
--      → báo em, em chạy phân tích tìm magic number.
-- -----------------------------------------------------------------------------
-- GHI CHÚ THIẾT KẾ (đọc kỹ — quyết định tính đúng đắn của magic number):
--   • COHORT = user có first_touch trong [cohort_start, cohort_end].
--     Đo trên cohort lúc CÀI ĐẶT (không phải active users) → tránh survivorship bias.
--   • Feature window = 7 ngày đầu (day_index 0..6) — chuẩn "magic number tuần đầu".
--     Có thêm cột day-0 (24h đầu) để test rò rỉ (leakage) khi phân tích.
--   • Retention outcome:
--       retained_w1 = active trong ngày 7..13   (week-1 retention, ổn định hơn "đúng D7")
--       retained_w4 = active trong ngày 28..34   (week-4 retention ~ D30)
--     "active" = có event session_start trong khoảng ngày đó.
--   • active_days_d0_6 = số ngày active trong tuần đầu — biến TẦN SUẤT.
--     Đây vừa là ứng viên magic number mạnh nhất, vừa là confounder chính cần kiểm soát
--     (để phân biệt "hành vi X tạo retention" vs "user vốn chăm nên vừa làm X vừa retain").
--   • cohort_end phải cách hôm nay ≥ 35 ngày để quan sát được week-4.
-- =============================================================================

DECLARE cohort_start DATE DEFAULT '2026-03-01';   -- chỉnh theo nhu cầu
DECLARE cohort_end   DATE DEFAULT '2026-04-15';   -- ≤ today - 35 ngày để có retained_w4

WITH base AS (
  SELECT
    user_pseudo_id,
    platform,
    geo.country AS country,
    event_name,
    DATE(TIMESTAMP_MICROS(user_first_touch_timestamp)) AS first_touch_date,
    DATE(TIMESTAMP_MICROS(event_timestamp))            AS event_date_d,
    DATE_DIFF(
      DATE(TIMESTAMP_MICROS(event_timestamp)),
      DATE(TIMESTAMP_MICROS(user_first_touch_timestamp)),
      DAY
    ) AS day_index
  FROM `<PROJECT>.analytics_<PROPERTY_ID>.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', cohort_start)
                          AND FORMAT_DATE('%Y%m%d', DATE_ADD(cohort_end, INTERVAL 35 DAY))
    AND platform IN ('IOS', 'ANDROID')          -- bỏ WEB; xoá dòng này nếu muốn cả Web
    AND user_first_touch_timestamp IS NOT NULL
),
cohort AS (
  SELECT * FROM base
  WHERE first_touch_date BETWEEN cohort_start AND cohort_end
)
SELECT
  user_pseudo_id,
  ANY_VALUE(platform)        AS platform,
  ANY_VALUE(country)         AS country,
  ANY_VALUE(first_touch_date) AS cohort_date,

  -- ===== HÀNH VI TUẦN ĐẦU (day 0..6) — các ứng viên magic number =====
  COUNTIF(event_name = 'DictScr_Query_Submit'           AND day_index BETWEEN 0 AND 6) AS dict_query_d0_6,
  COUNTIF(event_name IN ('DictScr_Word_AddToNotebook_Clicked','AddToNotebookScr_Item_Clicked')
                                                         AND day_index BETWEEN 0 AND 6) AS notebook_save_d0_6,
  COUNTIF(event_name = 'login'                          AND day_index BETWEEN 0 AND 6) AS login_d0_6,
  COUNTIF(event_name = 'StudyScr_Show'                  AND day_index BETWEEN 0 AND 6) AS study_d0_6,
  COUNTIF(event_name IN ('ListTestScr_Show','TestScr_Submit_Clicked')
                                                         AND day_index BETWEEN 0 AND 6) AS jlpt_test_d0_6,
  COUNTIF(event_name = 'HomeScr_TodayQuiz_Answer_Selected' AND day_index BETWEEN 0 AND 6) AS quiz_d0_6,
  COUNTIF(event_name IN ('DictScr_Word_AI_Clicked','AI_ChatbotScr_Show')
                                                         AND day_index BETWEEN 0 AND 6) AS ai_d0_6,
  COUNTIF(event_name = 'NewsScr_Show'                   AND day_index BETWEEN 0 AND 6) AS news_d0_6,
  COUNTIF(event_name = 'FlashCardScr_Show'              AND day_index BETWEEN 0 AND 6) AS flashcard_d0_6,
  COUNTIF(event_name = 'TransScr_Translate_Submit'      AND day_index BETWEEN 0 AND 6) AS translate_d0_6,

  -- ===== TẦN SUẤT / INTENT (ứng viên #1 + biến kiểm soát confounder) =====
  COUNT(DISTINCT IF(event_name = 'session_start' AND day_index BETWEEN 0 AND 6, event_date_d, NULL)) AS active_days_d0_6,
  COUNTIF(event_name = 'user_engagement'               AND day_index BETWEEN 0 AND 6) AS engagement_events_d0_6,

  -- ===== HÀNH VI NGÀY 0 (24h đầu) — bản actionable cho onboarding + test leakage =====
  COUNTIF(event_name = 'DictScr_Query_Submit'  AND day_index = 0) AS dict_query_d0,
  COUNTIF(event_name IN ('DictScr_Word_AddToNotebook_Clicked','AddToNotebookScr_Item_Clicked') AND day_index = 0) AS notebook_save_d0,
  COUNTIF(event_name = 'login'                 AND day_index = 0) AS login_d0,
  COUNTIF(event_name = 'StudyScr_Show'         AND day_index = 0) AS study_d0,

  -- ===== OUTCOME RETENTION =====
  MAX(IF(event_name = 'session_start' AND day_index BETWEEN  7 AND 13, 1, 0)) AS retained_w1,
  MAX(IF(event_name = 'session_start' AND day_index BETWEEN 28 AND 34, 1, 0)) AS retained_w4

FROM cohort
GROUP BY user_pseudo_id;

-- =============================================================================
-- (TUỲ CHỌN) Truy vấn tóm tắt nhanh — đường cong retention theo ngưỡng,
-- chạy trực tiếp nếu chưa muốn export per-user. Ví dụ cho notebook_save:
-- Thay <...> rồi đổi cột để xem behavior khác.
-- -----------------------------------------------------------------------------
-- WITH t AS ( <dán toàn bộ SELECT per-user ở trên, bỏ dấu ; cuối> )
-- SELECT
--   n_threshold,
--   COUNTIF(notebook_save_d0_6 >= n_threshold) AS users_at_or_above,
--   SAFE_DIVIDE(COUNTIF(notebook_save_d0_6 >= n_threshold AND retained_w4 = 1),
--               COUNTIF(notebook_save_d0_6 >= n_threshold)) AS w4_ret_at_or_above,
--   SAFE_DIVIDE(COUNTIF(notebook_save_d0_6 <  n_threshold AND retained_w4 = 1),
--               COUNTIF(notebook_save_d0_6 <  n_threshold)) AS w4_ret_below
-- FROM t, UNNEST([1,2,3,5,8,13,21]) AS n_threshold
-- GROUP BY n_threshold ORDER BY n_threshold;
-- =============================================================================
