-- RQ1 — Phễu thanh toán theo THỊ TRƯỜNG × NỀN TẢNG (Artasy, GA4)
-- Mục tiêu: tách CR = (upgrade/xem) × (thanh toán/upgrade) để biết CỔNG NÀO vỡ theo từng thị trường.
-- Grain: geo.country × platform. Distinct users mỗi bước. Cửa sổ: tháng 8/2026 (calendar month, để đối soát BM).
-- Chỉ dùng event ✅ theo event-tracking.md: paywall_scr_view / paywall_upgrade_click / paywall_payment_complete.
SELECT
  geo.country AS market,
  platform,
  COUNT(DISTINCT IF(event_name = 'paywall_scr_view',        user_pseudo_id, NULL)) AS paywall_view_users,
  COUNT(DISTINCT IF(event_name = 'paywall_upgrade_click',   user_pseudo_id, NULL)) AS upgrade_users,
  COUNT(DISTINCT IF(event_name = 'paywall_payment_complete', user_pseudo_id, NULL)) AS pay_users
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20260831'
  AND platform IN ('IOS', 'ANDROID')
  AND event_name IN ('paywall_scr_view', 'paywall_upgrade_click', 'paywall_payment_complete')
GROUP BY market, platform
HAVING paywall_view_users >= 50
ORDER BY paywall_view_users DESC
