"""Add analyst conclusion + note to promise_vs_review.csv (run AFTER build_promise_table.py). Notes written 2026-10-17 after reading the counts + sampled quotes."""
import csv, sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
f = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/promise_vs_review.csv")
rows = list(csv.DictReader(f.open(encoding="utf-8-sig", newline="")))
A = {
 "Lake_FREE": ("Bị bác", "28% đánh giá có chữ nhắc khoá nội dung/phải trả, 1 đánh giá xác nhận. IAP tuần $2.99, tháng $9.99, năm $39.99. Trong 90 ngày chỉ 35 đánh giá (8 bác) nên không tính %."),
 "Lake_BILL": ("Chưa rõ", "13/500 (2,6%) cáo buộc bị tính phí khi dùng thử/huỷ/hoàn tiền; thiểu số nhưng nặng (phần lớn 1-2 sao)."),
 "Lake_ARTISTS": ("Xác nhận nhẹ", "18 đánh giá khen hoạ sĩ/'không AI' so với 2 nghi AI; ít được nhắc (3,6%)."),
 "Lake_TOOLS": ("Lẫn lộn", "Có khen công cụ (7) nhưng nhiều người nói cọ/màu bị khoá hoặc ít (11)."),
 "Lake_RELAX": ("Được xác nhận", "84/500 (17%) là 4-5 sao nhắc thư giãn/ADHD/lo âu/ngủ; 2 đánh giá phản bác."),
 "Lake_SOUND": ("Xác nhận nhẹ", "9 đánh giá 4-5 sao khen ASMR/âm thanh cọ, 0 chê; mẫu nhỏ."),
 "Lake_FRESH": ("Lẫn lộn", "10 khen đa dạng/mới vs 6 nói lặp, hết tranh miễn phí."),
 "Pigment_FREE": ("Bị bác", "25% đánh giá (124/500) nói gần như mọi thứ khoá sau paywall; vẫn tiếp diễn trong 90 ngày (32/173 = 18%). Lời hứa 'trang miễn phí mỗi ngày, 800+ trang free' không đủ làm dịu."),
 "Pigment_FRESH": ("Không kết luận", "Chỉ 8 đánh giá nhắc độ mới/trang hằng ngày."),
 "Pigment_TOOLS": ("Lẫn lộn", "10 khen vs 9 chê: giới hạn 'vài cọ' cho người không trả, Apple Pencil lỗi ở vài đánh giá."),
 "Pigment_ARTISTS": ("Lẫn lộn", "15 khen hoạ sĩ vs 9 nghi 'AI' (có người nói gallery cộng đồng nhiều tranh AI)."),
 "Pigment_COMMUNITY": ("Xác nhận nhẹ", "14 khen cộng đồng thân thiện vs 1; trong 90 ngày 11/173."),
 "Pigment_RELAX": ("Được xác nhận", "62/500 (12%) nhắc thư giãn ở 4-5 sao; 0 phản bác trực tiếp."),
 "Infinity_FREE": ("Bị bác", "36% (40/110) nói gần như mọi thứ khoá; có đánh giá 'quảng cáo nói free' và 'dùng thử giả' bị tính $9.99. n=110 nên độ tin Trung bình."),
 "Infinity_KIDS": ("Không kiểm chứng được qua đánh giá", "Chỉ 2/110 đánh giá nhắc trẻ em; lời hứa 'trẻ, thiếu niên và người lớn' không có đủ bằng chứng."),
 "Infinity_RELAX": ("Được xác nhận", "11 xác nhận vs 1 phản bác (n nhỏ)."),
 "Infinity_SOUND": ("Không kết luận", "1 đánh giá khen ASMR."),
 "Infinity_TOOLS": ("Lẫn lộn", "6 khen vs 10 nói bảng màu/màu bị khoá."),
 "ColorPop_AI": ("Bị bác (AI bị ghét trong mẫu này)", "22/500 (4,4%) chê AI vs 1 khen; 18/144 (12,5%) trong 1-2 sao. Nhiều người viết như người dùng trẻ ('used to love it when I was little'); lý do: 'AI slop', môi trường, 'AI không phải nghệ thuật'. Chưa rõ với người lớn."),
 "ColorPop_FRESH": ("Không kết luận", "3 đánh giá nhắc."),
 "ColorPop_COMMUNITY": ("Không kết luận", "3 đánh giá nhắc."),
 "ColorPop_RELAX": ("Được xác nhận nhưng bị quảng cáo phá", "51 xác nhận (4-5 sao) vs 14 phản bác trong đó chủ yếu 'quảng cáo phá thư giãn'."),
 "ColorPop_PRICE": ("Giá không phải điểm đau chính", "Chỉ 8/500 chê giá; điểm đau chính là quảng cáo (51% của 1-2 sao) và AI (12,5%). IAP tuần $3.99-$7.99, năm $39.99-$49.99."),
 "Recolor_FREE": ("Bị bác (mẫu 3 năm)", "33% (164/500) nói 'không còn gì miễn phí'. Lưu ý mẫu trải 08/2023-10/2026; 90 ngày chỉ 24 đánh giá (9 bác) nên không đọc được hiện trạng sát."),
 "Recolor_ADS": ("Không xác nhận được", "Luật 'quảng cáo + bối cảnh trả phí' bắt cả người dùng free bị buộc xem ad để mở trang; chưa đủ bằng chứng người đã trả vẫn thấy ads."),
 "Recolor_FRESH": ("Bị bác nhẹ", "13 nói 'tranh hằng ngày là tranh dùng lại / không có tranh mới' vs 4 khen."),
 "Recolor_COMMUNITY": ("Không kết luận", "2 đánh giá nhắc cộng đồng (1 khen, 1 nhắc ban)."),
 "Recolor_RELAX": ("Được xác nhận", "28 xác nhận vs 7 phản bác (ads phá yên tĩnh)."),
 "Recolor_PRICE": ("Bị bác", "39 chê giá/không đáng vs 4 khen; IAP tới $119.99."),
 "Colorfy_COMMUNITY": ("Bị bác (kiểm duyệt/ban)", "49 đánh giá về ban/khoá/không bình luận được vs 4 khen; nhiều người dùng trẻ. Mẫu trải 07/2023-10/2026."),
 "Colorfy_OFFLINE": ("Không kiểm chứng được", "1 đánh giá nhắc."),
 "Colorfy_FRESH": ("Không kết luận", "Có người nói tranh miễn phí 'biến thành trả phí'."),
 "Colorfy_PRICE": ("Bị bác", "17 chê giá tuần $7.99-$9.99 vs 0 khen."),
 "Colorfy_RELAX": ("Được xác nhận", "27 vs 6."),
 "CozyHome_NOAI": ("Lẫn lộn, n nhỏ", "3 nhắc 'no AI' (khen) hoặc thấy tranh AI vs 4 cáo buộc 'They use AI' (đa số 1 sao); listing khẳng định 'no AI used'. 5 đánh giá nhắc AI tổng."),
 "CozyHome_COMMUNITY": ("Không kết luận", "1 đánh giá nhắc CozyHub."),
 "CozyHome_RELAX": ("Được xác nhận", "108/500 (21,6%) vs 4."),
 "CozyHome_PRICE": ("Không kết luận", "Ít chê giá; điểm đau chính là quảng cáo (13% nhắc)."),
 "CozyHome_FRESH": ("Bị bác nhẹ", "5 đánh giá 'hết trang / không có trang mới' vs 0."),
 "ColorGoods_FRESH": ("Không kết luận", "9 đánh giá nhắc."),
 "ColorGoods_COMMUNITY": ("Xác nhận nhẹ", "8 khen chia sẻ/follow (4-5 sao) vs 2 lỗi đăng ký/đăng bài."),
 "ColorGoods_RELAX": ("Được xác nhận", "99/500 (19,8%) vs 2."),
 "ColorGoods_PRICE": ("Xác nhận nhẹ", "6 khen miễn phí/đáng tiền vs 0 chê giá; app nghiêng về quảng cáo thưởng."),
 "Colora_TOOLS": ("Chưa đủ bằng chứng (n=17)", "Đọc đủ 17 đánh giá: 0 khen cảm giác marker; 2 chê (color picker lỗi; bảng màu tối đa 8 màu)."),
 "Colora_FRESH": ("Chưa đủ bằng chứng (n=17)", "Không ai nhắc 'trang mới mỗi ngày'; 1 người nói thử thách tháng trễ."),
 "Colora_COMMUNITY": ("Xác nhận định tính (n=17)", "4/14 đánh giá 4-5 sao khen cộng đồng/thử thách/'no trolls'; 1 lỗi bình luận."),
 "Colora_PRICE": ("Lẫn lộn (n=17)", "2 chê giá (so với Lake; sách mua lẻ $5.99 dù có thuê bao; 20 trang free không xoay), 1 khen 'đủ free để thấy giá trị'."),
 "Colora_AD_BLEND": ("Không kiểm chứng được", "Không đánh giá nào nhắc 'blend/marker cồn'; lời hứa từ quảng cáo Meta chưa có phản hồi người dùng."),
 "HappyColor_FREE": ("Xác nhận một phần", "Ít đánh giá nói phải trả để mở tranh (7); nhưng 'miễn phí' được trả bằng quảng cáo dày (xem dòng ADS)."),
 "HappyColor_NOAI": ("Lẫn lộn", "12 khen hoạ sĩ vs 15 cáo buộc 'AI slop'; listing khẳng định 'art made by real people'. Mẫu chỉ 5 tuần."),
 "HappyColor_RELAX": ("Được xác nhận nhưng bị quảng cáo phá", "75/500 (15%) vs 16 phản bác (ads giữa lúc tô)."),
 "HappyColor_OFFLINE": ("Lẫn lộn, n nhỏ", "3 vs 2; có người nói 'không cần Wi-Fi' chỉ đúng một nửa."),
 "HappyColor_ADS": ("Bị bác", "27% (137/500) nhắc quảng cáo; 3 người nói đã trả gỡ ads vẫn thấy ads (listing ghi hint ads vẫn còn). 61,6% của 1-2 sao."),
 "ZenColor_RELAX": ("Được xác nhận mạnh", "218/500 (43,6%) nhắc thư giãn; mẫu chỉ 11 ngày (03-14/10/2026)."),
 "ZenColor_STABILITY": ("Bị bác nhẹ", "8 đánh giá 'quảng cáo làm đứng/không vào được app' sau cập nhật vs 1; mẫu chỉ 11 ngày nên có thể là sự cố tức thời."),
 "ZenColor_ADS": ("Bị bác nhẹ", "20 vs 6; 4 người nói quảng cáo ghi 'no ads' (xem ADCLAIM)."),
 "ZenColor_FRESH": ("Được xác nhận", "26 khen đa dạng/hằng ngày vs 2."),
 "PixelArt_FRESH": ("Bị bác nhẹ", "9 nói lặp sách cũ/không mới vs 1."),
 "PixelArt_ADS": ("Bị bác", "70,9% của 1-2 sao nhắc ads; ads chen 'mỗi vài phút'; gỡ ads $15/tháng bị chê."),
 "PixelArt_RELAX": ("Xác nhận một phần", "69 xác nhận vs 41 phản bác (quảng cáo phá thư giãn)."),
 "PixelArt_PRICE": ("Không kết luận", "9 chê giá gỡ ads (tuần $7.99, tháng $14.99) vs 4 khen."),
 "PaintByNumber_ARTISTS": ("Được xác nhận", "24 khen hoạ sĩ/'no AI' vs 6 cáo buộc AI."),
 "PaintByNumber_RELAX": ("Được xác nhận", "145/500 (29%) vs 7."),
 "PaintByNumber_FRESH": ("Được xác nhận", "24 vs 3."),
 "PaintByNumber_ADS": ("Bị bác", "31 phản bác vs 3; 58% của 1-2 sao nhắc ads; có người kể quảng cáo ghi 'No ads'."),
 "Finch_WELLNESS": ("Được xác nhận", "18 đánh giá nêu lợi ích (ADHD/lo âu/PTSD) vs 2; thêm 26% của 4-5 sao nhắc thư giãn/self-care."),
 "Finch_HABIT": ("Được xác nhận", "65/500 (13%) nói giúp xây thói quen vs 5 (mất streak/lỗi nhiệm vụ)."),
 "Finch_BILL": ("Không kết luận", "8/500 (1,6%) nhưng 22% của 1-2 sao (n=36) nhắc tính phí khi dùng thử/huỷ."),
 "Finch_COMMUNITY": ("Không kết luận", "3 đánh giá."),
 "Calm_WELLNESS": ("Được xác nhận", "38 xác nhận vs 3; 63% của 4-5 sao nhắc thư giãn/ngủ."),
 "Calm_BILL": ("Bị bác nhẹ", "30/350 (8,6%) nói khó huỷ/bị tính phí/hỗ trợ kém; 28% của 1-2 sao nhắc trial/billing; 25% nhắc hỗ trợ."),
 "Calm_FRESH": ("Lẫn lộn", "14 đánh giá chê bản cập nhật bỏ tính năng/nội dung vs 1 khen."),
 "Headspace_WELLNESS": ("Xác nhận một phần", "21 xác nhận vs 7 (có người nói app làm lo âu hơn)."),
 "Headspace_AI": ("Bị bác nhiều", "76/500 (15%) chê AI (Ebb, hỗ trợ AI, giọng AI) vs 1 khen; 19% của 1-2 sao."),
 "Headspace_BILL": ("Bị bác nhiều", "63/500 (12,6%) nói khó huỷ/tự gia hạn/tính phí vs 0 khen."),
 "HappyColor_ADCLAIM": ("Có tín hiệu (Thấp)", "3 người nói quảng cáo/lời hứa 'không có ads' nhưng vẫn thấy ads. T3, chưa kiểm ở nguồn quảng cáo."),
 "ZenColor_ADCLAIM": ("Có tín hiệu (Thấp)", "4 người nói quảng cáo ghi 'no ads' (vd. tải vì 'advertised as no ads'). T3."),
 "PaintByNumber_ADCLAIM": ("Có tín hiệu (Thấp)", "1 người tải từ quảng cáo ghi 'No ads'. T3."),
 "ColorPop_ADCLAIM": ("Có tín hiệu (Thấp)", "2 người nói app/quảng cáo ghi 'no ads'. T3."),
 "Colorfy_ADCLAIM": ("Có tín hiệu (Thấp)", "1 người nói quảng cáo ghi 'no ads'. T3."),
}
missing = [r["promise_id"] for r in rows if r["promise_id"] not in A]
extra = [k for k in A if k not in {r["promise_id"] for r in rows}]
print("missing notes:", missing, "| extra keys:", extra)
cols = list(rows[0].keys())
if "conclusion_final" not in cols:
    i = cols.index("conclusion_auto") + 1
    cols.insert(i, "conclusion_final")
for r in rows:
    fin, note = A.get(r["promise_id"], ("", ""))
    r["conclusion_final"] = fin
    r["analyst_note"] = note
with f.open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
print("rewrote", len(rows), "rows; columns:", len(cols))
