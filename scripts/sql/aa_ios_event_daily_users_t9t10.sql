-- Tính năng được dùng nhiều nhất trên iOS — Artasy (AA), T9 = 05–30/09/2026 (26 ngày), T10 = 01–31/10/2026 (31 ngày).
-- Mỗi dòng = kỳ × tên event: events = tổng lượt trong kỳ; user_days = tổng số user duy nhất mỗi ngày cộng qua các ngày (÷ số ngày = user/ngày, so được giữa hai kỳ khác độ dài).
-- Chỉ iOS. Không đọc event_params → quét nhỏ.
WITH d AS (
  SELECT
    CASE WHEN _TABLE_SUFFIX BETWEEN '20260905' AND '20260930' THEN 'T9' ELSE 'T10' END AS period,
    event_date, event_name, user_pseudo_id AS uid, COUNT(*) AS n
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE (_TABLE_SUFFIX BETWEEN '20260905' AND '20260930' OR _TABLE_SUFFIX BETWEEN '20261001' AND '20261031') AND platform = 'IOS'
  GROUP BY 1, 2, 3, 4
)
SELECT period, event_name, SUM(n) AS events, COUNT(*) AS user_days
FROM d GROUP BY 1, 2 ORDER BY 1, 3 DESC
