-- Số event và số người dùng theo TÊN EVENT — Artasy (AA), Android + iOS mọi thị trường. T9 = 05–30/09/2026, T10 = 06–31/10/2026 (cùng 26 ngày).
-- users = người có ≥1 event đó trong kỳ (duy nhất theo kỳ). Dùng xếp hạng tính năng được dùng nhiều nhất. Không đọc event_params → quét nhỏ.
SELECT
  CASE WHEN event_date BETWEEN '20260905' AND '20260930' THEN 'T9' ELSE 'T10' END AS period,
  event_name,
  COUNT(*) AS events,
  COUNT(DISTINCT user_pseudo_id) AS users
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE (_TABLE_SUFFIX BETWEEN '20260905' AND '20260930' OR _TABLE_SUFFIX BETWEEN '20261006' AND '20261031')
  AND platform IN ('IOS', 'ANDROID')
GROUP BY 1, 2
ORDER BY 1, 3 DESC
