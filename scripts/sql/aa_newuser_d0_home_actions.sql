-- Ngày cài đặt (d0) của user mới Artasy (AA): user không mở màn tô làm gì thay vào đó, so với user có mở màn tô — để kiểm giả thuyết "vào trang chủ nhưng không chọn được tranh".
-- Cohort = user có first_open từ 03/09 đến 31/10/2026 (T9 = cài 03–30/09, T10 = cài 04–31/10; cài 01–03/10 gom vào T10_dau). Chỉ đọc event trong ngày d0.
-- Hai phạm vi: all = Android + iOS mọi máy, ipad = iOS + device.category = tablet. Nhóm: started = có color_fm_scr_view trong d0; not_started = không có.
-- Bảng 1 (table_kind = event): mỗi event_name, số user trong nhóm có event đó (users) và tổng số user của nhóm (group_users); lọc event có ≥ 20 user.
-- Bảng 2 (table_kind = paywall_source): paywall_scr_view đầu tiên của user trong d0 đến từ nguồn nào (tham số paywall_source: onboarding, app_launch, premium_pic, premium_palette, ...).
--   Nguồn premium_pic nghĩa là user bấm vào một tranh khoá premium; đây là cách kiểm trực tiếp giả thuyết tranh bị khoá.
-- Bảng 3 (table_kind = last_screen): firebase_screen của event cuối cùng trong d0 (điểm rời), cùng nhóm.
-- Bảng GA4 hết hạn sau 60 ngày: cohort cài 03–05/09 có thể đã mất, khi đó T9 thực tế ngắn hơn 28 ngày.
WITH ev AS (
  SELECT
    PARSE_DATE('%Y%m%d', event_date) AS d,
    event_timestamp AS ts,
    user_pseudo_id AS uid,
    event_name,
    platform,
    device.category AS dev,
    (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'paywall_source') AS pw_source,
    (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'firebase_screen') AS screen
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260903' AND '20261031'
    AND platform IN ('IOS', 'ANDROID')
),
fo AS (
  SELECT uid, MIN(d) AS d0 FROM ev WHERE event_name = 'first_open' GROUP BY uid
),
d0ev AS (
  SELECT e.*, fo.d0 FROM ev e JOIN fo ON e.uid = fo.uid AND e.d = fo.d0
),
usr AS (
  SELECT
    uid,
    CASE WHEN ANY_VALUE(d0) BETWEEN DATE '2026-09-03' AND DATE '2026-09-30' THEN 'T9'
         WHEN ANY_VALUE(d0) BETWEEN DATE '2026-10-04' AND DATE '2026-10-31' THEN 'T10'
         ELSE 'T10_dau' END AS per,
    ARRAY_AGG(platform ORDER BY ts DESC LIMIT 1)[OFFSET(0)] AS plat,
    ARRAY_AGG(dev ORDER BY ts DESC LIMIT 1)[OFFSET(0)] AS dev,
    IF(COUNTIF(event_name = 'color_fm_scr_view') > 0, 'started', 'not_started') AS grp,
    ARRAY_AGG(IF(event_name = 'paywall_scr_view', pw_source, NULL) IGNORE NULLS ORDER BY ts ASC LIMIT 1)[SAFE_OFFSET(0)] AS first_pw_source,
    ARRAY_AGG(screen IGNORE NULLS ORDER BY ts DESC LIMIT 1)[SAFE_OFFSET(0)] AS last_screen
  FROM d0ev
  GROUP BY uid
),
scoped AS (
  SELECT usr.*, scope
  FROM usr
  CROSS JOIN UNNEST(['all', 'ipad']) AS scope
  WHERE scope = 'all' OR (plat = 'IOS' AND dev = 'tablet')
),
grp_n AS (
  SELECT per, scope, grp, COUNT(*) AS group_users FROM scoped GROUP BY 1, 2, 3
),
events AS (
  SELECT s.per, s.scope, s.grp, e.event_name, COUNT(DISTINCT s.uid) AS users
  FROM scoped s
  JOIN d0ev e ON e.uid = s.uid
  GROUP BY 1, 2, 3, 4
  HAVING COUNT(DISTINCT s.uid) >= 20
)
SELECT 'event' AS table_kind, e.per, e.scope, e.grp, e.event_name AS item, e.users, g.group_users
FROM events e JOIN grp_n g USING (per, scope, grp)
UNION ALL
SELECT 'paywall_source', s.per, s.scope, s.grp, IFNULL(s.first_pw_source, '(khong thay paywall)'), COUNT(*), ANY_VALUE(g.group_users)
FROM scoped s JOIN grp_n g USING (per, scope, grp)
GROUP BY s.per, s.scope, s.grp, 5
UNION ALL
SELECT 'last_screen', s.per, s.scope, s.grp, IFNULL(s.last_screen, '(khong co screen)'), COUNT(*), ANY_VALUE(g.group_users)
FROM scoped s JOIN grp_n g USING (per, scope, grp)
GROUP BY s.per, s.scope, s.grp, 5
ORDER BY table_kind, scope, grp, per, users DESC
