-- Artasy (AA) admin DB: thông báo máy chủ của Google Play về HUỶ / HẾT HẠN / THỬ LẠI THANH TOÁN (purchase_webhook_messages, platforms = 'android', có từ 25/08/2026).
-- raw_type: 3 = người dùng huỷ (cancelReason 0 = tự huỷ, 1 = hệ thống huỷ do thanh toán), 13 = hết hạn, 5 = tạm giữ, 6 = thời gian ân hạn.
-- Lấy từ payload: lý do huỷ, kết quả khảo sát khi huỷ (cancelSurveyReason: 0 khác, 1 không dùng đủ nhiều, 2 lỗi kỹ thuật, 3 chi phí, 4 tìm được app tốt hơn),
-- mốc bắt đầu / hết hạn / lúc người dùng huỷ (mili giây). KHÔNG lấy mã mua (purchase token), KHÔNG lấy ô chữ tự gõ của khảo sát. Mã người dùng được băm MD5.
-- MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc không còn trong repo); bản gốc còn cột userInputCancelReason (chữ tự gõ), đã bỏ vì không số nào trong KB dùng. Bản sao DB dừng ở 05/10/2026 17:50 UTC.
-- Dùng cho: insights/subscription-renewal-cancel.md mục 5 (khảo sát huỷ của Google Play: 25 lần tự huỷ, 18 trả lời, 7 lần hệ thống huỷ).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_android_cancel_survey.sql --format csv --out products/AA/scratchpad/subscription-20261018/android_cancel.csv
-- Xử lý: python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_android_cancel_survey.py --in products/AA/scratchpad/subscription-20261018/android_cancel.csv --purchases products/AA/scratchpad/subscription-20261018/android_purchases.csv
SELECT MD5(CAST(w.user_id AS CHAR)) uh, w.raw_type, w.product_id, w.event_time,
 JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.purchaseTokenDetails.cancelReason')) cancel_reason,
 JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.purchaseTokenDetails.cancelSurveyResult.cancelSurveyReason')) survey_reason,
 JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.purchaseTokenDetails.startTimeMillis')) start_ms,
 JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.purchaseTokenDetails.expiryTimeMillis')) expiry_ms,
 JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.purchaseTokenDetails.userCancellationTimeMillis')) usercancel_ms,
 JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.purchaseTokenDetails.countryCode')) country,
 JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.purchaseTokenDetails.priceAmountMicros')) price_micros,
 JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.purchaseTokenDetails.priceCurrencyCode')) cur
FROM purchase_webhook_messages w WHERE w.platforms='android' AND w.raw_type IN ('3','13','5','6')
