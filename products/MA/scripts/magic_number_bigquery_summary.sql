-- =============================================================================
-- MAGIC NUMBER — Query TÓM TẮT (output nhỏ, đọc trực tiếp qua Chrome/console)
-- Trả về đường cong retention theo ngưỡng cho TẤT CẢ hành vi trong 1 bảng (~110 dòng).
-- Không cần export per-user. Dùng để tìm "điểm gãy khúc" = magic number.
-- Thay <PROJECT> và <PROPERTY_ID> trước khi chạy.
-- =============================================================================
DECLARE cohort_start DATE DEFAULT '2026-03-01';
DECLARE cohort_end   DATE DEFAULT '2026-04-15';   -- ≤ today - 35 ngày để có retained_w4

WITH base AS (
  SELECT
    user_pseudo_id, platform,
    DATE(TIMESTAMP_MICROS(user_first_touch_timestamp)) AS first_touch_date,
    event_name,
    DATE(TIMESTAMP_MICROS(event_timestamp)) AS ed,
    DATE_DIFF(DATE(TIMESTAMP_MICROS(event_timestamp)),
              DATE(TIMESTAMP_MICROS(user_first_touch_timestamp)), DAY) AS di
  FROM `<PROJECT>.analytics_<PROPERTY_ID>.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', cohort_start)
                          AND FORMAT_DATE('%Y%m%d', DATE_ADD(cohort_end, INTERVAL 35 DAY))
    AND platform IN ('IOS','ANDROID')
    AND user_first_touch_timestamp IS NOT NULL
),
cohort AS (SELECT * FROM base WHERE first_touch_date BETWEEN cohort_start AND cohort_end),
u AS (
  SELECT user_pseudo_id,
    COUNT(DISTINCT IF(event_name='session_start' AND di BETWEEN 0 AND 6, ed, NULL)) AS active_days_d0_6,
    COUNTIF(event_name='DictScr_Query_Submit' AND di BETWEEN 0 AND 6) AS dict_query_d0_6,
    COUNTIF(event_name IN ('DictScr_Word_AddToNotebook_Clicked','AddToNotebookScr_Item_Clicked') AND di BETWEEN 0 AND 6) AS notebook_save_d0_6,
    COUNTIF(event_name='login' AND di BETWEEN 0 AND 6) AS login_d0_6,
    COUNTIF(event_name='StudyScr_Show' AND di BETWEEN 0 AND 6) AS study_d0_6,
    COUNTIF(event_name IN ('ListTestScr_Show','TestScr_Submit_Clicked') AND di BETWEEN 0 AND 6) AS jlpt_test_d0_6,
    COUNTIF(event_name='HomeScr_TodayQuiz_Answer_Selected' AND di BETWEEN 0 AND 6) AS quiz_d0_6,
    COUNTIF(event_name IN ('DictScr_Word_AI_Clicked','AI_ChatbotScr_Show') AND di BETWEEN 0 AND 6) AS ai_d0_6,
    COUNTIF(event_name='NewsScr_Show' AND di BETWEEN 0 AND 6) AS news_d0_6,
    COUNTIF(event_name='FlashCardScr_Show' AND di BETWEEN 0 AND 6) AS flashcard_d0_6,
    COUNTIF(event_name='TransScr_Translate_Submit' AND di BETWEEN 0 AND 6) AS translate_d0_6,
    MAX(IF(event_name='session_start' AND di BETWEEN 28 AND 34, 1, 0)) AS retained_w4
  FROM cohort GROUP BY user_pseudo_id
),
long AS (
  SELECT user_pseudo_id, retained_w4, behavior, cnt
  FROM u
  UNPIVOT(cnt FOR behavior IN (
    active_days_d0_6, dict_query_d0_6, notebook_save_d0_6, login_d0_6, study_d0_6,
    jlpt_test_d0_6, quiz_d0_6, ai_d0_6, news_d0_6, flashcard_d0_6, translate_d0_6))
)
SELECT
  behavior, n AS threshold,
  COUNTIF(cnt >= n) AS users_ge,
  ROUND(SAFE_DIVIDE(COUNTIF(cnt >= n AND retained_w4=1), COUNTIF(cnt >= n)), 4) AS ret_ge,
  ROUND(SAFE_DIVIDE(COUNTIF(cnt <  n AND retained_w4=1), COUNTIF(cnt <  n)), 4) AS ret_lt,
  ROUND(SAFE_DIVIDE(COUNTIF(cnt >= n AND retained_w4=1), COUNTIF(cnt >= n))
      - SAFE_DIVIDE(COUNTIF(cnt <  n AND retained_w4=1), COUNTIF(cnt <  n)), 4) AS lift_abs
FROM long, UNNEST([1,2,3,4,5,6,8,10,13,21]) AS n
GROUP BY behavior, n
HAVING COUNTIF(cnt >= n) >= 200 AND COUNTIF(cnt < n) >= 200
ORDER BY behavior, threshold;
