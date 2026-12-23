-- Loại thiết bị (device.category) + bản app của từng lượt paywall_scr_view có paywall_source = app_bar (Artasy, 23/08–29/09/2026).
-- Ghép với paywall_prepath_features_AA_*.csv.gz theo (uid_hash, view_ts). Dùng để tách phone/tablet khi đọc độ trễ mở app_bar.
SELECT TO_HEX(MD5(user_pseudo_id)) AS uid_hash, event_timestamp AS view_ts, platform, device.category AS dev_cat, app_info.version AS app_ver
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260823' AND '20260929'
  AND event_name = 'paywall_scr_view'
  AND platform IN ('IOS', 'ANDROID')
  AND EXISTS (SELECT 1 FROM UNNEST(event_params) p WHERE p.key = 'paywall_source' AND p.value.string_value = 'app_bar')
