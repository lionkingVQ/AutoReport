-- So sánh hành vi NGƯỜI MUA vs NGƯỜI KHÔNG MUA tại Indonesia, T7/2026.
-- Một lần quét duy nhất; gộp thành cohort ngay trong SQL để đầu ra nhỏ.
-- GA4 không có cờ premium (đã quét 1.520 event) → định nghĩa cohort bằng hành vi mua
-- thực tế trong kỳ: purchased / in_app_purchase / subscription_started.
-- CAVEAT: doanh thu chuyển khoản không lên store nên `purchased` chỉ phủ một phần
-- người mua thật của ID → cohort này là "người mua quan sát được qua app", không phải
-- toàn bộ premium.
WITH ev AS (
  SELECT
    user_pseudo_id,
    event_date,
    event_name,
    platform,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'product_id') AS p_product_id,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'package_id') AS p_package_id,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'type') AS p_type,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'language') AS p_language,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'sale_type') AS p_sale_type,
    (SELECT COALESCE(value.int_value, CAST(value.double_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'num_open') AS p_num_open,
    (SELECT COALESCE(value.int_value, CAST(value.double_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'num_search') AS p_num_search,
    (SELECT COALESCE(value.int_value, CAST(value.double_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'num_translate') AS p_num_translate,
    (SELECT COALESCE(value.int_value, CAST(value.double_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'day') AS p_day,
    (SELECT COALESCE(value.double_value, CAST(value.int_value AS FLOAT64)) FROM UNNEST(event_params) WHERE key = 'price') AS p_price
  FROM `handy-platform-656.analytics_151427231.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260701' AND '20260731'
    AND geo.country = 'Indonesia'
    AND user_pseudo_id IS NOT NULL
),
per_user AS (
  SELECT
    user_pseudo_id,
    ANY_VALUE(platform) AS platform,
    COUNT(DISTINCT event_date) AS active_days,
    COUNT(*) AS n_events,
    COUNTIF(event_name = 'first_open') AS n_first_open,
    COUNTIF(event_name IN ('purchased', 'in_app_purchase')) AS n_purchase,
    COUNTIF(event_name = 'subscription_started') AS n_sub_started,
    COUNTIF(event_name = 'subscription_cancelled') AS n_sub_cancelled,
    COUNTIF(event_name = 'PaywallScr_Show') AS n_paywall_show,
    COUNTIF(event_name = 'PaywallScr_Buy_Click') AS n_buy_click,
    COUNTIF(event_name = 'PaywallScr_Package_Select') AS n_pkg_select,
    COUNTIF(event_name = 'PaywallScr_Close_Clicked') AS n_paywall_close,
    COUNTIF(event_name = 'PaywallScr_RewardAds_Click') AS n_reward_ads,
    COUNTIF(event_name = 'PreOrderScr_Show') AS n_preorder,
    COUNTIF(event_name = 'OrderScr_Show') AS n_order,
    COUNTIF(event_name = 'Upg_Scr_Show') AS n_upg_show,
    COUNTIF(event_name = 'app_remove') AS n_app_remove,
    COUNTIF(REGEXP_CONTAINS(event_name, r'(?i)dict')) AS n_dict,
    COUNTIF(REGEXP_CONTAINS(event_name, r'(?i)study|lesson|learn|course')) AS n_study,
    COUNTIF(REGEXP_CONTAINS(event_name, r'(?i)community|social|post|comment')) AS n_community,
    COUNTIF(REGEXP_CONTAINS(event_name, r'(?i)note')) AS n_note,
    COUNTIF(REGEXP_CONTAINS(event_name, r'(?i)test|jlpt|exam|quiz')) AS n_test,
    COUNTIF(REGEXP_CONTAINS(event_name, r'(?i)^ai|aichat|_ai')) AS n_ai,
    COUNTIF(REGEXP_CONTAINS(event_name, r'(?i)trans|camera|ocr')) AS n_trans,
    COUNTIF(REGEXP_CONTAINS(event_name, r'(?i)write|kanji')) AS n_write,
    COUNTIF(REGEXP_CONTAINS(event_name, r'(?i)ad_impression|loadinter|loadbanner|banner_ad|rewarded')) AS n_ad_events,
    MAX(IF(event_name IN ('purchased', 'in_app_purchase'), p_num_open, NULL)) AS buy_num_open,
    MAX(IF(event_name IN ('purchased', 'in_app_purchase'), p_num_search, NULL)) AS buy_num_search,
    MAX(IF(event_name IN ('purchased', 'in_app_purchase'), p_num_translate, NULL)) AS buy_num_translate,
    MAX(IF(event_name IN ('purchased', 'in_app_purchase'), p_day, NULL)) AS buy_day,
    MAX(IF(event_name IN ('purchased', 'in_app_purchase'), p_price, NULL)) AS buy_price,
    MAX(IF(event_name IN ('purchased', 'in_app_purchase'), COALESCE(p_product_id, p_package_id), NULL)) AS buy_product,
    MAX(IF(event_name = 'PaywallScr_Show', p_type, NULL)) AS paywall_type_any,
    MAX(IF(event_name = 'PaywallScr_Show', p_language, NULL)) AS paywall_language,
    MAX(IF(event_name = 'Upg_Scr_Show', p_sale_type, NULL)) AS sale_type_seen
  FROM ev
  GROUP BY user_pseudo_id
)
SELECT
  platform,
  CASE WHEN n_purchase > 0 OR n_sub_started > 0 THEN 'buyer' ELSE 'non_buyer' END AS cohort,
  CASE WHEN n_paywall_show > 0 THEN 'saw_paywall' ELSE 'no_paywall' END AS paywall_flag,
  CASE WHEN n_first_open > 0 THEN 'new_in_period' ELSE 'existing' END AS user_age,
  COUNT(*) AS n_users,
  ROUND(AVG(active_days), 3) AS avg_active_days,
  APPROX_QUANTILES(active_days, 2)[OFFSET(1)] AS med_active_days,
  ROUND(AVG(n_events), 2) AS avg_events,
  ROUND(AVG(n_dict), 3) AS avg_dict,
  ROUND(AVG(n_study), 3) AS avg_study,
  ROUND(AVG(n_community), 3) AS avg_community,
  ROUND(AVG(n_note), 3) AS avg_note,
  ROUND(AVG(n_test), 3) AS avg_test,
  ROUND(AVG(n_ai), 3) AS avg_ai,
  ROUND(AVG(n_trans), 3) AS avg_trans,
  ROUND(AVG(n_write), 3) AS avg_write,
  ROUND(AVG(n_ad_events), 3) AS avg_ad_events,
  ROUND(AVG(n_paywall_show), 3) AS avg_paywall_show,
  ROUND(AVG(n_paywall_close), 3) AS avg_paywall_close,
  ROUND(AVG(n_reward_ads), 3) AS avg_reward_ads,
  SUM(n_buy_click) AS sum_buy_click,
  SUM(n_pkg_select) AS sum_pkg_select,
  SUM(n_preorder) AS sum_preorder,
  SUM(n_order) AS sum_order,
  SUM(n_purchase) AS sum_purchase,
  SUM(n_sub_started) AS sum_sub_started,
  SUM(n_sub_cancelled) AS sum_sub_cancelled,
  SUM(n_app_remove) AS sum_app_remove,
  ROUND(AVG(buy_num_open), 2) AS avg_buy_num_open,
  APPROX_QUANTILES(buy_num_open, 2)[OFFSET(1)] AS med_buy_num_open,
  ROUND(AVG(buy_num_search), 2) AS avg_buy_num_search,
  APPROX_QUANTILES(buy_num_search, 2)[OFFSET(1)] AS med_buy_num_search,
  ROUND(AVG(buy_num_translate), 2) AS avg_buy_num_translate,
  ROUND(AVG(buy_day), 2) AS avg_buy_day,
  APPROX_QUANTILES(buy_day, 2)[OFFSET(1)] AS med_buy_day,
  ROUND(AVG(buy_price), 0) AS avg_buy_price,
  COUNT(DISTINCT buy_product) AS n_distinct_buy_product,
  STRING_AGG(DISTINCT buy_product LIMIT 12) AS buy_products,
  STRING_AGG(DISTINCT paywall_language LIMIT 6) AS paywall_languages,
  STRING_AGG(DISTINCT sale_type_seen LIMIT 8) AS sale_types_seen
FROM per_user
GROUP BY platform, cohort, paywall_flag, user_age
ORDER BY cohort, platform, paywall_flag, user_age
