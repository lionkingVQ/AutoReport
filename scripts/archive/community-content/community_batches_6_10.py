# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from community_batch_writer import make_row, write_batch

# ── BATCH 6: Văn Toàn (persona 13 – đầu bếp Tokutei 外食業) ─────────────────
b6 = [
    make_row('van-toan-01', 13, 'Văn Toàn', 'sang-nhat-lam-viec',
             'Motivation', 'MO-04', 'daubep-zero-tokutei', 1,
             'Góc Chia Sẻ',
             'Đầu bếp zero tiếng Nhật muốn đi Tokutei nhà hàng',
             'Đầu bếp 0 tiếng Nhật muốn đi Tokutei 外食業 — 2 tháng học rồi share cảm nhận thật',
             "Mình là đầu bếp bếp Âu 5 năm ở khách sạn HN, đang học tiếng Nhật từ zero để thi Tokutei Ginou ngành 外食業 (dịch vụ ăn uống).\n\n"
             "2 tháng trước mình còn không biết bảng chữ cái hiragana. Giờ mình đọc được hiragana, katakana và khoảng 200 từ vựng N5.\n\n"
             "Cảm nhận thật: học tiếng Nhật khó hơn mình nghĩ. "
             "Mình quen làm bếp, học online không phải thế mạnh. "
             "Cứ nhìn vào màn hình 30 phút là muốn đứng dậy đi làm gì đó bằng tay.\n\n"
             "Nhưng mình vẫn đang làm. Vì Tokutei 外食業 là con đường mình chọn.\n\n"
             "Ai đang học tiếng Nhật từ con số 0 hoặc đang chuẩn bị Tokutei ngành ẩm thực cmt xuống đây đi, "
             "mình muốn biết mình đang đi đúng hướng không :v"),
    make_row('van-toan-02', 13, 'Văn Toàn', 'sang-nhat-lam-viec',
             'JLPT Pre', 'JP-09', 'nha-hang-vocab-ask', 2,
             'Học Tiếng Nhật',
             'Mẫu câu phục vụ khách Nhật trong nhà hàng',
             'Mẫu câu phục vụ khách Nhật trong nhà hàng — ai làm nhà hàng Nhật chỉ mình với',
             "Mình đang cần học tiếng Nhật phục vụ trong nhà hàng để chuẩn bị Tokutei 外食業.\n\n"
             "Mình tìm được mấy câu cơ bản:\n"
             "- いらっしゃいませ (chào mừng khách)\n"
             "- ご注文はお決まりですか (quý khách đã chọn món chưa)\n"
             "- 少々お待ちください (xin chờ một chút)\n"
             "- ありがとうございました (cảm ơn quý khách)\n\n"
             "Nhưng mình cần nhiều hơn: khi khách phàn nàn nói thế nào, khi hết món nói thế nào, "
             "khi tính tiền nói thế nào.\n\n"
             "Ace đã từng làm nhà hàng Nhật hoặc biết tiếng Nhật 接客 (tiếp khách): "
             "có list câu hay tình huống nào mình cần biết không ạ, "
             "mình add vào sổ tay Mazii học luôn."),
    make_row('van-toan-03', 13, 'Văn Toàn', 'sang-nhat-lam-viec',
             'JLPT Pre', 'JP-12', 'three-month-zero-progress', 3,
             'Học Tiếng Nhật',
             '3 tháng từ zero, tiến độ thực tế',
             '3 tháng học từ zero — tiến độ thực tế của mình, ai mới bắt đầu tham khảo',
             "3 tháng học tiếng Nhật từ zero, mình note lại tiến độ thực tế.\n\n"
             "Tháng 1: Học hiragana (mất 2 tuần), katakana (mất 1 tuần), "
             "từ vựng N5 cơ bản ngày 10 từ. Tổng ~200 từ.\n"
             "Tháng 2: Ngữ pháp N5 cơ bản (です/ます, は/が/を/に), tiếp tục từ vựng. "
             "Thêm từ vựng nhà hàng riêng cho ngành 外食業.\n"
             "Tháng 3: Bắt đầu nghe tiếng Nhật đơn giản, học mẫu câu phục vụ.\n\n"
             "Điểm thi thử N5 tuần này: 71/120. Cần 80 để pass.\n\n"
             "Mình học sau giờ làm, mỗi ngày 1-1.5h. Khó nhất là ngồi nhìn màn hình — "
             "mình quen làm bếp hơn :v\n\n"
             "Ai đang học tiếng Nhật từ zero để thi Tokutei share tiến độ xuống đây đi, "
             "so sánh cho có động lực."),
    make_row('van-toan-04', 13, 'Văn Toàn', 'sang-nhat-lam-viec',
             'JLPT Pre', 'JP-09', 'gaishokugyo-vocab-share', 4,
             'Học Tiếng Nhật',
             'Từ vựng nhà hàng Nhật cho Tokutei 外食業',
             'Từ vựng nhà hàng/ẩm thực Nhật hay gặp trong Tokutei 外食業 — mình tổng hợp, ae bổ sung',
             "Mình đang ôn Tokutei Ginou ngành 外食業, tổng hợp từ vựng hay gặp share cho ae cùng ngành.\n\n"
             "Thiết bị bếp: 包丁 (dao bếp), まな板 (thớt), フライパン (chảo), "
             "鍋 (nồi), 冷蔵庫 (tủ lạnh), 電子レンジ (lò vi sóng), 食洗機 (máy rửa bát)\n\n"
             "Quy trình: 仕込み (chuẩn bị nguyên liệu), 調理 (nấu ăn), 盛り付け (bày trí), "
             "片付け (dọn dẹp), 洗い物 (rửa bát)\n\n"
             "Phục vụ: 接客 (tiếp khách), 注文 (gọi món), 会計 (thanh toán), "
             "予約 (đặt bàn), クレーム (khiếu nại)\n\n"
             "Vệ sinh an toàn: 衛生管理 (quản lý vệ sinh), 食中毒 (ngộ độc thực phẩm), "
             "消毒 (khử trùng), アレルギー (dị ứng)\n\n"
             "Ae ngành 外食業 có từ nào quan trọng mình bỏ sót không, bổ sung xuống đây đi :v"),
    make_row('van-toan-05', 13, 'Văn Toàn', 'sang-nhat-lam-viec',
             'Motivation', 'MO-07', 'online-study-struggle', 5,
             'Góc Chia Sẻ',
             'Khó quen với học online',
             'Làm bếp 5 năm giờ phải học tiếng Nhật online — khó quen ghê, ae có tips không',
             "Mình thấy cái khó nhất khi học tiếng Nhật không phải là tiếng Nhật. Là ngồi yên học online.\n\n"
             "Mình làm bếp 5 năm. Tay chân quen làm việc, mắt quen nhìn nguyên liệu. "
             "Giờ bảo ngồi nhìn màn hình 1 tiếng là não mình muốn shutdown =))\n\n"
             "Mình đã thử:\n"
             "- Học ở quán cà phê (ít ồn hơn nhà, tập trung hơn chút)\n"
             "- Học theo video ngắn thay vì sách (dễ hơn)\n"
             "- Dùng sổ tay Mazii thay vì viết ra giấy (tiện hơn khi đi làm mang theo)\n\n"
             "Nhưng vẫn hay bị xao nhãng sau 30 phút.\n\n"
             "Ae nào có tips học tiếng Nhật hiệu quả cho người không quen ngồi học online không ạ, "
             "chia sẻ cho mình với :v"),
]

# ── BATCH 7: Bích Ngọc (persona 14 – kế toán muốn vào cty Nhật) ─────────────
b7 = [
    make_row('bich-ngoc-01', 14, 'Bích Ngọc', 'cong-viec-tai-vn',
             'Life in JP', 'LJ-08', 'ketoan-jp-company-goal', 1,
             'Góc Chia Sẻ',
             'Kế toán muốn vào cty Nhật tại VN',
             'Kế toán 7 năm muốn chuyển sang cty Nhật — tại sao và mình đang chuẩn bị gì',
             "Mình làm kế toán 7 năm ở cty Việt, giờ đang học tiếng Nhật để apply cty Nhật tại VN.\n\n"
             "Lý do: lương cty Nhật VN cao hơn cty Việt cùng level khoảng 30-50%, "
             "môi trường làm việc ổn định hơn, và mình muốn phát triển tiếp.\n\n"
             "Cty Nhật tại VN hay yêu cầu: N2 + biết 日商簿記 (chứng chỉ kế toán Nhật) cấp 3 trở lên.\n\n"
             "Mình hiện N4 sau 1 năm tự học. Cần lên N2 + 日商簿記 trong 18 tháng. Khá áp lực.\n\n"
             "Ai đang làm kế toán ở cty Nhật tại VN hoặc đã apply qua rồi chia sẻ thực tế đi, "
             "mình cần biết ngoài N2 ra thì cty họ còn hay hỏi gì trong phỏng vấn không ạ."),
    make_row('bich-ngoc-02', 14, 'Bích Ngọc', 'cong-viec-tai-vn',
             'JLPT Pre', 'JP-09', 'ketoan-vocab-n2-share', 2,
             'Học Tiếng Nhật',
             'Từ vựng kế toán N2 phải biết',
             'Từ vựng kế toán Nhật N2 mình tổng hợp — ai làm kế toán JP bổ sung giúp mình với',
             "Mình đang ôn N2 theo hướng kế toán để apply cty Nhật VN, tổng hợp từ vựng share cho ae cùng ngành.\n\n"
             "Báo cáo tài chính: 貸借対照表 (bảng cân đối kế toán), 損益計算書 (báo cáo kết quả kinh doanh), "
             "キャッシュフロー計算書 (báo cáo lưu chuyển tiền tệ)\n\n"
             "Khoản mục cơ bản: 売上高 (doanh thu), 売上原価 (giá vốn hàng bán), "
             "販売管理費 (chi phí bán hàng và quản lý), 営業利益 (lợi nhuận từ hoạt động kinh doanh), "
             "当期純利益 (lợi nhuận ròng kỳ này)\n\n"
             "Thuế: 消費税 (thuế tiêu dùng), 法人税 (thuế thu nhập doanh nghiệp), "
             "源泉徴収 (khấu trừ tại nguồn)\n\n"
             "Mình add hết vào sổ tay Mazii. Ae kế toán JP có gì quan trọng mình bỏ sót không ạ?"),
    make_row('bich-ngoc-03', 14, 'Bích Ngọc', 'cong-viec-tai-vn',
             'JLPT Pre', 'JP-06', 'nissho-boki-vietnam', 3,
             'Học Tiếng Nhật',
             '日商簿記 học ở đâu khi ở VN',
             '日商簿記 ở VN học thế nào ạ, có ai đã thi rồi chỉ mình với',
             "Mình đang cần thi 日商簿記 (chứng chỉ kế toán Nhật) cấp 3 để apply cty Nhật VN, "
             "nhưng ở VN không biết học ở đâu.\n\n"
             "Mình tìm hiểu thì biết:\n"
             "- 日商簿記 cấp 3: kế toán cơ bản, khoảng 40-50% pass rate\n"
             "- Cấp 2: kế toán trung cấp, cty Nhật hay yêu cầu mức này cho senior\n"
             "- Thi ở Nhật (tổ chức bởi Tokyo Chamber of Commerce), hoặc một số cơ sở tại VN\n\n"
             "Mình chưa rõ: ở VN có trung tâm nào dạy và cho thi 日商簿記 không, "
             "hay phải sang Nhật thi. Và tài liệu ôn thì dùng gì, có bản tiếng Việt không.\n\n"
             "Ai đã thi 日商簿記 từ VN hoặc biết thông tin cho mình hỏi với ạ, "
             "mình search mãi không ra nguồn đáng tin cậy :("),
    make_row('bich-ngoc-04', 14, 'Bích Ngọc', 'cong-viec-tai-vn',
             'Motivation', 'MO-04', 'late-night-study-alone', 4,
             'Góc Chia Sẻ',
             'Học tiếng Nhật 1 mình sau 8h tối',
             'Học tiếng Nhật lúc 10h tối sau khi đi làm về — buồn ngủ + cô đơn + vẫn cố, ai cùng cảnh không',
             "Mình hay học tiếng Nhật lúc 22h-24h sau khi đi làm về.\n\n"
             "Thực tế là: 22h não mình đã mệt. Nhìn vào bài ngữ pháp mà mắt cứ muốn nhắm.\n\n"
             "Nhưng ban ngày không có thời gian. Sáng đi làm 8h. Tối về ăn cơm, tắm, rửa bát. "
             "Chỉ còn 22h đến 24h là của mình.\n\n"
             "Cái cô đơn nhất là không có ai học cùng. "
             "Không ai hỏi hôm nay học được gì, không ai nhắc khi mình muốn bỏ qua.\n\n"
             "Ai cũng đang học tiếng Nhật lúc tối muộn sau giờ làm, "
             "mn thường học từ mấy giờ đến mấy giờ ạ, "
             "và làm sao để không bị buồn ngủ quá nhanh :v"),
    make_row('bich-ngoc-05', 14, 'Bích Ngọc', 'cong-viec-tai-vn',
             'Life in JP', 'LJ-08', 'jp-company-interview-ask', 5,
             'Hỏi Đáp Cuộc Sống',
             'Phỏng vấn kế toán cty Nhật tại VN',
             'Phỏng vấn kế toán vào cty Nhật VN — ai đã phỏng vấn qua kể kinh nghiệm được không ạ',
             "Mình đang ôn N2 để apply kế toán ở cty Nhật VN (Nidec, Honda, Canon VN,...). "
             "Dự tính apply khoảng T1/2027 khi có N2.\n\n"
             "Cái mình sợ nhất là phỏng vấn tiếng Nhật. Mình chưa bao giờ phỏng vấn bằng tiếng Nhật cả.\n\n"
             "Mình đang thắc mắc:\n"
             "- Phỏng vấn tiếng Nhật cho vị trí kế toán VN thường hỏi gì — về chuyên môn hay về bản thân\n"
             "- Có phải dùng keigo chuẩn không, hay tiếng Nhật bình thường đủ\n"
             "- HR họ judge accent Việt có khó không\n\n"
             "Ai đã phỏng vấn vào cty Nhật tại VN rồi share kinh nghiệm được không ạ, "
             "đặc biệt về phần tiếng Nhật trong interview. Mình cần chuẩn bị tâm lý :("),
]

# ── BATCH 8: Anh Dũng (persona 11 – HDV du lịch inbound) ────────────────────
b8 = [
    make_row('anh-dung-01', 11, 'Anh Dũng', 'cong-viec-tai-vn',
             'Life in JP', 'LJ-05', 'hdv-nhat-cau-hoi-kho', 1,
             'Hỏi Đáp Cuộc Sống',
             'Câu hỏi khó HDV Nhật hay hỏi về lịch sử VN',
             'Khách Nhật hay hỏi gì về lịch sử VN mà HDV hay bí — mình tổng hợp 8 năm làm tour',
             "Làm HDV tour Nhật inbound 8 năm, mình note lại những câu khách hay hỏi mà nhiều HDV hay bí, share cho ae cùng nghề.\n\n"
             "Lịch sử/chiến tranh: 'Sao người Việt không ghét Mỹ?' — câu này khách Nhật trung niên hay hỏi. "
             "Cần trả lời bằng tiếng Nhật vừa nuanced vừa không awkward.\n\n"
             "Văn hóa: 'Áo dài mặc hàng ngày không?' — câu đơn giản nhưng hay bị trả lời sơ sài.\n\n"
             "Ẩm thực: 'Phở ăn sáng hay ăn tối?' — tưởng dễ nhưng giải thích văn hóa phở bằng tiếng Nhật thì nhiều HDV lúng túng.\n\n"
             "Kinh tế: 'Tại sao Việt Nam phát triển nhanh vậy?' — câu này cần hiểu kinh tế VN mới trả lời được.\n\n"
             "Ae HDV Nhật có câu nào khách hay hỏi mà khó trả lời không, comment xuống đây mình cùng chia sẻ cách xử lý."),
    make_row('anh-dung-02', 11, 'Anh Dũng', 'cong-viec-tai-vn',
             'JLPT Pre', 'JP-09', 'dulich-glossary-share', 2,
             'Học Tiếng Nhật',
             'Glossary tiếng Nhật du lịch mình tự lập',
             'Glossary tiếng Nhật du lịch lịch sử mình lập 8 năm làm tour — ae HDV lấy về dùng',
             "Mình lập glossary tiếng Nhật chuyên ngành du lịch-lịch sử VN sau 8 năm làm tour Nhật inbound. Share để ae HDV cùng dùng.\n\n"
             "Di tích/lịch sử: 遺跡 (di tích), 王朝 (vương triều), 独立戦争 (chiến tranh độc lập), "
             "植民地時代 (thời thực dân), 統一 (thống nhất), 解放 (giải phóng)\n\n"
             "Kiến trúc: 木造建築 (kiến trúc gỗ), 漆塗り (sơn mài), 彫刻 (điêu khắc), "
             "廟 (đền/miếu), 寺院 (chùa), 宮殿 (cung điện)\n\n"
             "Ẩm thực: 発酵食品 (thực phẩm lên men), 香草 (rau thơm), 米麺 (bún/phở), "
             "魚醤 (nước mắm), 生春巻き (gỏi cuốn)\n\n"
             "Mình add hết vào sổ tay Mazii, mở ra tra ngay khi đứng trước khách. "
             "Ae HDV Nhật có từ nào hay gặp mà mình bỏ sót không ạ?"),
    make_row('anh-dung-03', 11, 'Anh Dũng', 'cong-viec-tai-vn',
             'JLPT Pre', 'JP-07', 'keigo-setkyaku-ask', 3,
             'Học Tiếng Nhật',
             'Keigo tiếp khách Nhật cao cấp',
             'Keigo tiếp khách Nhật (接客日本語) — cách dùng kính ngữ với khách đoàn cao cấp, ae chỉ mình',
             "Mình N2 từ 2020, làm việc với khách Nhật 8 năm rồi, nhưng vẫn hay bị lúng túng với keigo 接客.\n\n"
             "Khách tour thường là trung niên/cao tuổi Nhật, khá formal. "
             "Họ kỳ vọng HDV dùng tiếng Nhật lịch sự, không phải tiếng Nhật bình thường.\n\n"
             "Cụ thể mình hay bị lúng túng:\n"
             "- Khi giải thích địa điểm: nên dùng 〜でございます hay 〜となっております\n"
             "- Khi xin lỗi về delay: お待たせいたしました vs お待たせしました khác nhau thế nào về mức độ\n"
             "- Khi nhờ khách làm gì: 〜していただけますか vs 〜お願いできますか\n\n"
             "Ae có N2+ hoặc đã làm trong môi trường tiếp khách Nhật cao cấp: "
             "có tip nào về keigo 接客 không ạ, nhất là sắc thái giữa các mẫu câu tương tự nhau."),
    make_row('anh-dung-04', 11, 'Anh Dũng', 'cong-viec-tai-vn',
             'Life in JP', 'LJ-07', 'hdn2-deepdive-tips', 4,
             'Học Tiếng Nhật',
             'Tips học tiếng Nhật du lịch sau khi đã có N2',
             'Đã có N2 rồi nhưng tiếng Nhật du lịch vẫn thiếu — mình học bổ sung thế này',
             "Nhiều người nghĩ N2 là đủ để làm việc. Mình thấy N2 chỉ là điểm bắt đầu với nghề HDV Nhật inbound.\n\n"
             "Những gì mình phải học thêm sau N2:\n\n"
             "Từ vựng chuyên ngành: N2 không dạy từ du lịch cụ thể (tên các món ăn vùng miền, tên di tích, "
             "thuật ngữ kiến trúc Việt). Mình phải tự build glossary riêng.\n\n"
             "Văn hóa JP: Khách Nhật có cách tiếp nhận thông tin khác người Việt — "
             "họ thích có số liệu cụ thể, thích context lịch sử đầy đủ. "
             "Học cách kể chuyện theo kiểu Nhật (理由 → 経緯 → 結論) giúp mình explain tốt hơn nhiều.\n\n"
             "Podcast/media: Mình nghe NHK World Travel Japanese, đọc 地球の歩き方 VN edition bằng tiếng Nhật. "
             "Nghe cách người Nhật MÔ TẢ địa điểm du lịch rồi bắt chước.\n\n"
             "Ae HDV Nhật đang làm có gì khác mình học không ạ, share cùng đi :v"),
    make_row('anh-dung-05', 11, 'Anh Dũng', 'cong-viec-tai-vn',
             'Life in JP', 'LJ-04', '8year-hdv-lesson', 5,
             'Góc Chia Sẻ',
             '8 năm làm HDV Nhật - điều học được',
             '8 năm làm HDV tour Nhật inbound — 3 điều mình học được mà không trường nào dạy',
             "8 năm làm HDV tour Nhật inbound, mình muốn chia sẻ 3 điều không trường nghiệp vụ nào dạy.\n\n"
             "1. Tiếng Nhật quan trọng nhưng không phải quan trọng nhất.\n"
             "Khách Nhật tha thứ accent. Họ không tha thứ thiếu kiến thức về lịch sử-văn hóa VN. "
             "Mình từng gặp HDV N1 nhưng bị khách phàn nàn vì không biết giải thích di tích.\n\n"
             "2. Khách cao tuổi Nhật đọc nhiều hơn mình nghĩ.\n"
             "Nhiều khách đọc sách về VN trước khi đi. Nếu mình nói sai hoặc nói sơ sài, họ biết ngay.\n\n"
             "3. Câu hỏi khó nhất là câu hỏi về chiến tranh.\n"
             "Cần trả lời thật, không tô hồng, không chính trị hóa, và vẫn giúp khách hiểu người VN.\n\n"
             "Ae đang học tiếng Nhật với mục tiêu làm việc với người Nhật: "
             "ngoài ngôn ngữ ra, mn đang chú trọng gì để hiểu người Nhật hơn ạ?"),
]

# ── BATCH 9: Tuấn Kiên (persona 2 – IT engineer sang Nhật, tiếp seq 6-10) ────
b9 = [
    make_row('tuan-kien-06', 2, 'Tuấn Kiên', 'sang-nhat-lam-viec',
             'Life in JP', 'LJ-05', 'it-email-jp-vn-diff', 6,
             'Hỏi Đáp Cuộc Sống',
             'Sự khác biệt email IT Nhật vs email VN',
             'Email Nhật trong IT khác email VN như thế nào — 3 điểm mình hay bị sai khi mới làm',
             "Mình làm SE 5 năm cty outsource Nhật, bắt đầu gửi email tiếng Nhật 2 năm rồi. "
             "Share 3 điểm khác biệt mình hay bị sai khi mới bắt đầu.\n\n"
             "1. Cấu trúc email Nhật cứng hơn nhiều.\n"
             "VN: thẳng vào vấn đề. Nhật: お世話になっております → tên mình/cty → nội dung → kết. "
             "Bỏ opening formula là thô dù với người quen.\n\n"
             "2. Xin lỗi và cảm ơn phải xuất hiện đúng chỗ.\n"
             "Nhật: email xin tài liệu phải kết bằng お手数をおかけしますが (xin lỗi đã làm phiền). "
             "VN không có convention này.\n\n"
             "3. CC và TO khác nhau về ý nghĩa.\n"
             "Email Nhật: TO = người cần hành động, CC = người cần biết thôi. "
             "CC nhầm người có thể tạo ra confusion về responsibility.\n\n"
             "Ae làm IT cty Nhật có điểm nào khác mình bỏ sót không ạ?"),
    make_row('tuan-kien-07', 2, 'Tuấn Kiên', 'sang-nhat-lam-viec',
             'JLPT Pre', 'JP-13', 'n2-commute-study', 7,
             'Học Tiếng Nhật',
             'Ôn N2 chỉ có 45 phút commute mỗi ngày',
             'Hay OT, chỉ còn 45 phút commute để học N2 — mình đang tận dụng thế này',
             "Mình hay OT, ngày bình thường chỉ có 45 phút đi commute trên xe để học tiếng Nhật.\n\n"
             "Cách mình tận dụng 45 phút đó:\n\n"
             "15 phút đầu: ôn từ vựng bằng sổ tay Mazii, tầm 15-20 thẻ. "
             "Ngồi xe máy dừng đèn đỏ mình mới dám mở phone, không đi xe đọc đâu =))\n\n"
             "15 phút giữa: nghe podcast tiếng Nhật (Nihongo con Teppei, JLPT Story). "
             "Cái này học được cả khi đang chạy xe.\n\n"
             "15 phút cuối: review lại từ sai hôm qua, nhẩm lại ngữ pháp đã học.\n\n"
             "Ngày cuối tuần mình mới có thể làm đề thi thử đầy đủ.\n\n"
             "Ae làm IT hay OT mà vẫn đang ôn tiếng Nhật, mn học lúc nào trong ngày ạ, "
             "có cách nào hiệu quả hơn mình đang làm không?"),
    make_row('tuan-kien-08', 2, 'Tuấn Kiên', 'sang-nhat-lam-viec',
             'JLPT Pre', 'JP-09', 'it-vocab-nihongo-share', 8,
             'Học Tiếng Nhật',
             'Từ vựng IT tiếng Nhật hay dùng trong email/meeting',
             'Từ vựng IT tiếng Nhật hay dùng trong email/meeting — mình tổng hợp, ae IT bổ sung',
             "Mình làm SE outsource cty Nhật, tổng hợp từ IT hay dùng nhất trong email và meeting, share cho ae cùng ngành.\n\n"
             "Quy trình: 要件定義 (phân tích yêu cầu), 設計 (thiết kế), 実装 (implement), "
             "テスト (testing), リリース (release), 保守 (bảo trì)\n\n"
             "Issue/bug: 不具合 (lỗi/sự cố), バグ (bug), 障害 (sự cố nghiêm trọng), "
             "修正 (fix), 対応 (xử lý), 原因調査 (điều tra nguyên nhân)\n\n"
             "Meeting: 議事録 (biên bản họp), 確認事項 (điểm cần xác nhận), "
             "宿題 (action item — từ này người Nhật dùng nhiều lắm), 期限 (deadline)\n\n"
             "Mình add hết vào sổ tay Mazii. Ae IT làm cty Nhật có từ nào hay dùng mình bỏ sót không ạ?"),
    make_row('tuan-kien-09', 2, 'Tuấn Kiên', 'sang-nhat-lam-viec',
             'Life in JP', 'LJ-07', 'it-interview-jp-struggle', 9,
             'Hỏi Đáp Cuộc Sống',
             'Phỏng vấn IT Nhật bằng tiếng Nhật khó hơn nghĩ',
             'Phỏng vấn dev Nhật bằng tiếng Nhật khó hơn mình nghĩ — ai đã qua chia sẻ kinh nghiệm',
             "Mình vừa mock phỏng vấn tiếng Nhật lần đầu với người bạn làm ở Nhật về. Khó hơn mình nghĩ nhiều.\n\n"
             "Những gì mình bị:\n\n"
             "Kỹ thuật bằng tiếng Nhật: giải thích 'microservices' hay 'CI/CD pipeline' bằng tiếng Nhật "
             "mà vẫn đúng kỹ thuật là khó. Mình biết khái niệm nhưng không biết cách diễn đạt.\n\n"
             "Câu hỏi hành vi (behavioral): 'あなたの強みは何ですか' (điểm mạnh của bạn là gì) "
             "mình cứ trả lời như tiếng Anh, nghe cứng và không tự nhiên.\n\n"
             "Tốc độ: phỏng vấn Nhật người ta nói nhanh hơn mình tưởng khi đang nervous.\n\n"
             "Ai đã pass phỏng vấn dev vào cty Nhật (bất kể level) chia sẻ kinh nghiệm được không ạ, "
             "đặc biệt phần technical question bằng tiếng Nhật."),
    make_row('tuan-kien-10', 2, 'Tuấn Kiên', 'sang-nhat-lam-viec',
             'Motivation', 'MO-02', 'n2-progress-update', 10,
             'Góc Chia Sẻ',
             'Update tiến độ ôn N2',
             'Update tiến độ ôn N2 sau 6 tháng — từ N4 lên 131/180 thi thử, đang đúng hướng không mn',
             "Update tiến độ ôn N2 sau 6 tháng.\n\n"
             "Điểm xuất phát (tháng 1): N4, thi thử N2 đầu tiên được 87/180.\n"
             "Thi thử tháng 6: 131/180.\n\n"
             "Tăng 44 điểm trong 6 tháng. Cần 142+ để pass. Còn 11 điểm nữa, còn 12 tháng.\n\n"
             "Cái giúp mình cải thiện nhiều nhất: từ vựng IT Nhật. "
             "Khi mình học từ vựng gắn với công việc thực tế (email, meeting, code review comment) "
             "thì nhớ nhanh hơn học từ bộ N2 random nhiều.\n\n"
             "Cái vẫn đang yếu: choukai và ngữ pháp khẩu ngữ. "
             "Tiếng Nhật sách khác tiếng Nhật meeting ngoài đời khá nhiều.\n\n"
             "Ai đang ôn N2 với mục tiêu sang Nhật làm IT share tiến độ xuống đây đi, "
             "mình muốn thấy mình đang ở đâu trong đám ae :v"),
]

# ── BATCH 10: Đức Thắng (persona 6 – làm cty Nhật VN, tiếp seq 7-11) ────────
b10 = [
    make_row('duc-thang-07', 6, 'Đức Thắng', 'cong-viec-tai-vn',
             'JLPT Pre', 'JP-08', 'jp-email-loi-thuong-gap', 7,
             'Học Tiếng Nhật',
             'Lỗi email Nhật người Việt hay mắc',
             'Lỗi email Nhật mình hay mắc sau 3 năm làm ở Panasonic VN — ae kiểm tra lại email của mình đi',
             "Làm cty Nhật VN 3 năm rồi, mình tổng hợp lỗi email tiếng Nhật người Việt hay mắc nhất. "
             "Ae kiểm tra lại email mình đang viết xem có mắc không.\n\n"
             "Lỗi 1: Bắt đầu email không đúng công thức.\n"
             "Sai: 田中さん、こんにちは。 (gọi thẳng tên + chào)\n"
             "Đúng: 田中様、いつもお世話になっております。 (gọi 様 + formula mở đầu)\n\n"
             "Lỗi 2: Quên cảm ơn trước khi yêu cầu.\n"
             "Sai: 資料を送ってください。 (gửi tài liệu cho tôi)\n"
             "Đúng: ご多忙の中恐縮ですが、資料をお送りいただけますでしょうか。 (xin lỗi làm phiền, có thể gửi...)\n\n"
             "Lỗi 3: Kết email không có closing.\n"
             "Đúng: 何卒よろしくお願い申し上げます。 — không thể thiếu câu này.\n\n"
             "Ae làm cty Nhật VN có lỗi nào hay gặp mình bỏ sót không, bổ sung đi :v"),
    make_row('duc-thang-08', 6, 'Đức Thắng', 'cong-viec-tai-vn',
             'Life in JP', 'LJ-03', 'nomikai-smalltalk-tips', 8,
             'Hỏi Đáp Cuộc Sống',
             'Nomikai small talk nên nói gì',
             'Nomikai cty Nhật em cứ im suốt vì không biết nói gì — ace chỉ em với',
             "Cty mình hay có nomikai (飲み会 — tiệc uống) với đội Nhật khi họ sang VN.\n\n"
             "Mình cứ ngồi im suốt vì không biết nói gì ngoài はい và そうですね. Awkward lắm :v\n\n"
             "Mình đã thử hỏi về thời tiết Nhật, về đội bóng Nhật — nhưng chỉ được 2-3 câu là hết.\n\n"
             "Ace đang làm cty Nhật hoặc đã nomikai nhiều: "
             "có chủ đề nào người Nhật thích nói chuyện không ạ, "
             "và có những câu nào mình nên tránh khi nomikai lần đầu với người chưa quen. "
             "Mình đang cần chuẩn bị cho nomikai tháng sau với manager từ Osaka sang :("),
    make_row('duc-thang-09', 6, 'Đức Thắng', 'cong-viec-tai-vn',
             'JLPT Pre', 'JP-07', 'keigo-sonkei-kenjo', 9,
             'Học Tiếng Nhật',
             'Nhầm 尊敬語 và 謙譲語 mãi không hết',
             'Nhầm 尊敬語 (kính ngữ) và 謙譲語 (khiêm nhường ngữ) mãi không sửa được — ai có tips không',
             "Học N2 rồi, keigo vẫn hay nhầm giữa 尊敬語 (kính ngữ nói về người khác) "
             "và 謙譲語 (khiêm nhường ngữ nói về mình) T_T\n\n"
             "Ví dụ hay sai nhất của mình:\n"
             "Nói với sếp Nhật: 'Tôi sẽ đến' mình hay nhầm dùng いらっしゃいます (dùng cho người trên đến)\n"
             "Đúng phải là 参ります (khiêm nhường về hành động của mình)\n\n"
             "Hay: 社長がおっしゃった (sếp đã nói — đúng, kính ngữ)\n"
             "vs 私がおっしゃいました (mình đã nói — SAI, dùng kính ngữ cho bản thân là thô)\n\n"
             "Mình biết rule nhưng khi nói tự nhiên vẫn hay bị nhầm.\n\n"
             "Ace có mẹo nào để nhớ và dùng đúng trong tình huống thật không ạ, "
             "đặc biệt khi đang nói chuyện tự nhiên mà không có thời gian suy nghĩ."),
    make_row('duc-thang-10', 6, 'Đức Thắng', 'cong-viec-tai-vn',
             'Life in JP', 'LJ-05', 'meeting-online-jp-tips', 10,
             'Hỏi Đáp Cuộc Sống',
             'Họp online tiếng Nhật vừa nghe vừa ghi note',
             'Họp online tiếng Nhật vừa nghe vừa ghi note — cách mình đang xử lý sau 3 năm làm',
             "Họp online tiếng Nhật là cái mình mất nhất 6 tháng đầu làm cty Nhật.\n\n"
             "Người nói nhanh, accent vùng (osaka, nagoya), có tiếng ồn, "
             "lại phải vừa nghe vừa hiểu vừa ghi chú.\n\n"
             "Cách mình dần cải thiện sau 3 năm:\n\n"
             "Trước họp: Đọc trước agenda, tra từ kỹ thuật sẽ dùng trong cuộc họp đó. "
             "Chuẩn bị 2-3 câu hỏi backup nếu mình không nghe kịp.\n\n"
             "Trong họp: Ghi shorthand, không ghi cả câu. "
             "Nếu không nghe kịp: もう一度おっしゃっていただけますか (nói lại được không ạ) — "
             "người Nhật không phán xét khi hỏi lại.\n\n"
             "Sau họp: Đọc lại notes, tra lại từ chưa hiểu, "
             "gửi email confirm action items nếu cần.\n\n"
             "Ae mới bắt đầu làm với cty Nhật: họp online là cái khó nhất, "
             "đừng lo quá vì nó cải thiện từng tháng nếu mình chú ý."),
    make_row('duc-thang-11', 6, 'Đức Thắng', 'cong-viec-tai-vn',
             'Life in JP', 'LJ-08', 'cty-nhat-vn-survive-tips', 11,
             'Hỏi Đáp Cuộc Sống',
             'Tips survive cty Nhật tại VN',
             '3 năm làm cty Nhật VN — 4 điều giúp mình không bị stress chết trong 6 tháng đầu',
             "3 năm làm cty Nhật VN, mình chia sẻ 4 điều giúp mình sống sót qua 6 tháng đầu.\n\n"
             "1. Đúng giờ là không thể thương lượng.\n"
             "Cty Nhật không nói thẳng nhưng đến trễ 5 phút 2 lần là bị note. "
             "Mình đặt alarm sớm hơn 30 phút cho đến khi thành habit.\n\n"
             "2. Không biết thì hỏi, đừng giả vờ hiểu.\n"
             "VN hay ngại hỏi vì sợ bị đánh giá. Nhật lại đánh giá cao người chủ động confirm. "
             "Câu thần chỉ: 確認させてください (để tôi xác nhận lại).\n\n"
             "3. Email là hồ sơ lưu, không phải chat.\n"
             "Mọi quyết định quan trọng phải email lại, dù đã nói miệng. "
             "Đây là văn hóa cty Nhật, không phải mình không tin người.\n\n"
             "4. Tiếng Nhật quan trọng nhưng thái độ quan trọng hơn.\n"
             "Mình biết vài bạn N2 mà bị đánh giá thấp vì thái độ. "
             "Và vài bạn N3 được sếp Nhật thích vì chăm chỉ và reliable.\n\n"
             "Ae đang chuẩn bị vào cty Nhật VN có gì muốn hỏi mình không ạ?"),
]

if __name__ == '__main__':
    write_batch(b6,  'Batch 6  – Văn Toàn')
    write_batch(b7,  'Batch 7  – Bích Ngọc')
    write_batch(b8,  'Batch 8  – Anh Dũng')
    write_batch(b9,  'Batch 9  – Tuấn Kiên')
    write_batch(b10, 'Batch 10 – Đức Thắng')
