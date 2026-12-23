# -*- coding: utf-8 -*-
import sys


def patch(fn, pairs):
    t = open(fn, encoding="utf-8").read()
    for a, b in pairs:
        n = t.count(a)
        print(fn, repr(a[:60]), "x", n)
        assert n == 1, (a, n)
        t = t.replace(a, b)
    open(fn, "w", encoding="utf-8").write(t)


patch("content_core.py", [
    ('"**Tình hình:** category sống ở iPad. 7/9 app tô tự do thuê bao có hạng iPad top-100, 0/9 có hạng iPhone top-100; Infinity',
     '"**Tình hình:** hạng công khai của category tập trung ở iPad: 7/9 app tô tự do thuê bao có hạng iPad top-100, 0/9 có hạng iPhone top-100 (chưa có số tải/doanh thu theo thiết bị); Infinity'),
    ('Pigment (#1 doanh thu iPad Lifestyle) chỉ có 4 quảng cáo Meta, Lake (#7) không thấy quảng cáo Meta; hai app đi bằng kệ store,',
     'Pigment (#1 doanh thu iPad Lifestyle) chỉ có 4 quảng cáo Meta quan sát được, Lake (#7) không thấy quảng cáo Meta (chi tiêu Apple Search Ads và Google không quan sát được); hai app đi bằng kệ store,'),
    ('"Kệ iPad. 7/9 app tô tự do thuê bao có hạng iPad top-100, 0/9 có hạng iPhone top-100. Top 25 doanh thu iPad Lifestyle có Pigment #1, Lake #7, Coloring Book for Adults (Advanced Studio) #11, Infinity #16, Colora #21 (T1, RSS Apple 16/10/2026).",',
     '"Hạng công khai tập trung ở iPad. 7/9 app tô tự do thuê bao có hạng iPad top-100, 0/9 có hạng iPhone top-100. Top 25 doanh thu iPad Lifestyle có Pigment #1, Lake #7, Coloring Book for Adults (Advanced Studio) #11, Infinity #16, Colora #21 (T1, RSS Apple 16/10/2026). Chưa có số tải/doanh thu theo thiết bị.",'),
    ('"Ảnh, thông điệp, từ khoá và creator đều lấy iPad + Apple Pencil làm trung tâm; không tối ưu cho iPhone trước.",',
     '"Ảnh, thông điệp, từ khoá và creator lấy iPad + Apple Pencil làm trung tâm; giữ trang iPhone ở mức đủ dùng cho tới khi có export.",'),
    ('hoạ sĩ độc lập; không thấy Meta (T1/T2).",',
     'hoạ sĩ độc lập; không thấy Meta (T1/T2). Chỉ quan sát được Meta, TikTok, Google; chi tiêu Apple Search Ads của họ không quan sát được.",'),
    ('"Thứ tự ưu tiên: kệ store + sự kiện + creator có mã trước, quảng cáo trả phí sau.",',
     '"Thứ tự ưu tiên: kệ store + sự kiện + creator có mã trước, quảng cáo trả phí sau; chưa loại trừ Apple Search Ads.",'),
    ('"Colora: đồng sáng lập là creator (IG 69 nghìn, TikTok 32 nghìn),', '"Colora: do creator sáng lập (IG 69 nghìn, TikTok 32 nghìn),'),
    ('Hoà vốn cần install→paid ≈10% ở CPI $3,4, trong khi', 'Hoà vốn cần install→paid ≈10–11% ở CPI $3,4–3,8, trong khi'),
    ('mỗi người một mã dạng <TÊN>25 + link riêng;',
     'mỗi người một mã dạng <TÊN>25 + link riêng (mã giảm 15–25% gói năm như Lake 25%, Pigment 15%: trừ vào doanh thu ròng khi tính hoà vốn);'),
])
print("patched content_core")
