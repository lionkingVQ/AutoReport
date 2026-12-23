-- UA Weekly Report (AA): hành vi in-app theo NGÀY × nền tảng × vùng, 57 ngày gần nhất (cửa sổ tính từ CURRENT_DATE; GA4 AA chỉ giữ 60 ngày
-- → đủ 8 tuần Thứ 2–Chủ nhật + tuần liền trước để so). Gộp theo tuần ở bước dựng báo cáo.
-- region = US | OTHER | ALL (GROUPING SETS: user đếm duy nhất trên cả hai nhóm, không cộng tay).
-- active_users = user có ≥1 event; events; sessions = session_start; engagement_msec = Σ engagement_time_msec (duration);
-- fm_views = lượt màn tô tự do (color_fm_scr_view); fm_ends = lượt kết thúc phiên tô (color_fm_session_end; event hoàn tất đáng tin theo KB, color_fm_done_click KHÔNG dùng được);
-- paywall_users / pay_users = user-ngày thấy paywall (paywall_scr_view) / mua xong (paywall_payment_complete).
SELECT report_date, platform, IFNULL(region, 'ALL') AS region, active_users, events, sessions, new_users, engagement_msec, fm_views, fm_ends, paywall_users, pay_users
FROM (
  SELECT
    report_date, platform, region,
    COUNT(DISTINCT user_pseudo_id) AS active_users,
    COUNT(*) AS events,
    COUNTIF(event_name = 'session_start') AS sessions,
    COUNT(DISTINCT IF(event_name = 'first_open', user_pseudo_id, NULL)) AS new_users,
    SUM(msec) AS engagement_msec,
    COUNTIF(event_name = 'color_fm_scr_view') AS fm_views,
    COUNTIF(event_name = 'color_fm_session_end') AS fm_ends,
    COUNT(DISTINCT IF(event_name = 'paywall_scr_view', user_pseudo_id, NULL)) AS paywall_users,
    COUNT(DISTINCT IF(event_name = 'paywall_payment_complete', user_pseudo_id, NULL)) AS pay_users
  FROM (
    SELECT
      PARSE_DATE('%Y%m%d', event_date) AS report_date,
      platform,
      IF(geo.country = 'United States', 'US', 'OTHER') AS region,
      user_pseudo_id,
      event_name,
      IFNULL((SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'engagement_time_msec'), 0) AS msec
    FROM `artasy-68fd4.analytics_479360879.events_*`
    WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 57 DAY)) AND FORMAT_DATE('%Y%m%d', CURRENT_DATE())
      AND platform IN ('IOS', 'ANDROID')
  )
  GROUP BY GROUPING SETS ((report_date, platform, region), (report_date, platform))
)
ORDER BY 1, 2, 3
