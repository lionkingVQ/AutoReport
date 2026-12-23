-- Artasy (AA): user mới (first_open 01/08–22/09/2026) × tranh đã mở/tô trong 7 ngày đầu (d0..d0+6).
-- Mỗi dòng = một cặp (user, image_id): số lượt mở Free Mode, số phiên tô, phút tô, số phiên hoàn thành, nguồn mở đầu tiên, ngày đầu tô.
-- Dùng cùng cohort với aa_onboarding_segments_userlevel.sql để đối chiếu chủ đề chọn ở onboarding với tranh thật sự tô.
-- uid băm MD5. Cửa sổ cố định trong SQL nên chạy với --period 2026-08-01:2026-09-30.
WITH ev AS (
  SELECT user_pseudo_id AS uid, event_name, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d,
         user_first_touch_timestamp AS uft,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'image_id') AS img,
         (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'source') AS src,
         (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'image_type') AS image_type,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS is_completed,
         (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'duration_seconds') AS dur
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20260930'
    AND event_name IN ('first_open', 'color_fm_scr_view', 'color_fm_session_end')
),
cohort AS (
  SELECT uid, MIN(d) AS d0
  FROM ev WHERE event_name = 'first_open'
  GROUP BY uid
  HAVING MIN(d) BETWEEN '2026-08-01' AND '2026-09-22'
     AND DATE(TIMESTAMP_MICROS(MIN(uft))) BETWEEN '2026-08-01' AND '2026-09-22'
)
SELECT TO_HEX(MD5(e.uid)) AS uid_hash, e.img AS image_id,
       ANY_VALUE(c.d0) AS d0,
       MIN(e.d) AS first_day,
       ARRAY_AGG(IF(e.event_name = 'color_fm_scr_view', e.src, NULL) IGNORE NULLS ORDER BY e.ts LIMIT 1)[SAFE_OFFSET(0)] AS first_open_source,
       ARRAY_AGG(e.image_type IGNORE NULLS LIMIT 1)[SAFE_OFFSET(0)] AS image_type,
       MIN(e.ts) AS first_ts,
       COUNTIF(e.event_name = 'color_fm_scr_view') AS fm_opens,
       COUNTIF(e.event_name = 'color_fm_session_end') AS sessions,
       ROUND(SUM(IF(e.event_name = 'color_fm_session_end', e.dur, 0)) / 60, 2) AS minutes,
       COUNTIF(e.event_name = 'color_fm_session_end' AND UPPER(e.is_completed) IN ('TRUE', '1')) AS completed_sessions
FROM ev e JOIN cohort c ON c.uid = e.uid
WHERE e.event_name IN ('color_fm_scr_view', 'color_fm_session_end')
  AND e.img IS NOT NULL
  AND e.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 6 DAY)
GROUP BY 1, 2
