# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from community_batch_writer import make_row, write_batch

# ── BATCH 11: Thu Hằng (persona 9 – đoàn tụ Osaka, seq 15-19) ───────────────
b11 = [
    make_row('thu-hang-15', 9, 'Thu Hằng', 'doan-tu-doi-song',
             'Life in JP', 'LJ-02', 'osaka-first-month-surprise', 15,
             'Hỏi Đáp Cuộc Sống',
             'Tháng đầu ở Osaka - những điều surprise',
             'Tháng đầu ở Osaka sau khi đoàn tụ — 5 điều khác với những gì mình tưởng',
             "Mình sang Osaka đoàn tụ chồng được 1 tháng rồi, chia sẻ 5 điều khác với những gì mình tưởng.\n\n"
             "1. Người Nhật không lạnh lùng như mình nghĩ.\n"
             "Hàng xóm tầng dưới tự sang giới thiệu, tặng bánh và nói 引っ越しのご挨拶 (quà chào hỏi khi mới đến). Mình bật khóc vì bất ngờ :))\n\n"
             "2. Siêu thị đóng cửa đúng giờ.\n"
             "21h là đóng. Không có chuyện 11h đêm chạy ra tiệm như ở VN. "
             "Mình bị đói lần đầu vì chưa quen :v\n\n"
             "3. Rác phân loại nghiêm hơn mình nghĩ.\n"
             "5-6 loại khác nhau, ngày bỏ rác khác nhau theo loại. Mình nhìn tờ hướng dẫn mà hoa mắt.\n\n"
             "4. Tiếng Nhật mình học 9 tháng dùng được hơn mình tưởng.\n"
             "Mua sắm, đi bệnh viện cơ bản được. Nhưng khi chủ nhà nói tiếng Nhật nhanh thì vẫn hụt.\n\n"
             "5. Cô đơn thật sự, không ai chuẩn bị cho mình trước.\n"
             "Chồng đi làm 9h. Mình ở nhà 1 mình với ngôn ngữ chưa đủ. Buổi sáng đầu tiên dài nhất đời."),
    make_row('thu-hang-16', 9, 'Thu Hằng', 'doan-tu-doi-song',
             'Life in JP', 'LJ-01', 'osaka-daily-20phrases', 16,
             'Hỏi Đáp Cuộc Sống',
             '20 câu tiếng Nhật cần nhất khi mới sang',
             '20 câu tiếng Nhật mình dùng nhiều nhất tháng đầu ở Osaka — ai sắp sang lưu lại',
             "Ai sắp sang Nhật đoàn tụ hoặc định cư, đây là 20 câu mình dùng nhiều nhất tháng đầu ở Osaka.\n\n"
             "Mua sắm: すみません (xin lỗi/excuse me), これをください (cho tôi cái này), "
             "いくらですか (bao nhiêu tiền), 袋は要りません (không cần túi), カードで払います (thanh toán thẻ)\n\n"
             "Bệnh viện/nhà thuốc: 具合が悪いです (tôi không khỏe), ここが痛いです (chỗ này đau), "
             "薬をください (cho tôi thuốc), 保険証を持っています (tôi có bảo hiểm)\n\n"
             "Hàng xóm/chung cư: よろしくお願いします (xin được nhờ), "
             "うるさくてすみません (xin lỗi nếu ồn), ゴミはいつですか (rác bỏ ngày mấy)\n\n"
             "Di chuyển: 〜まで行きたいです (tôi muốn đến...), どこで乗り換えますか (đổi tàu ở đâu)\n\n"
             "Mình học hết từ sổ tay Mazii trước khi sang, nhờ đó tháng đầu không quá khổ. "
             "Ai sắp sang có gì muốn hỏi không ạ?"),
    make_row('thu-hang-17', 9, 'Thu Hằng', 'doan-tu-doi-song',
             'Life in JP', 'LJ-06', 'osaka-hospital-guide', 17,
             'Hỏi Đáp Cuộc Sống',
             'Đi bệnh viện ở Nhật lần đầu',
             'Đi bệnh viện ở Osaka lần đầu — những gì mình ước mình biết trước',
             "Mình vừa đi bệnh viện ở Osaka lần đầu tuần trước. "
             "Chia sẻ những gì mình ước mình biết trước.\n\n"
             "Chuẩn bị cần có:\n"
             "- 健康保険証 (thẻ bảo hiểm y tế) — không có cái này trả tiền full price, đắt lắm\n"
             "- 診察券 (thẻ khám bệnh) — lần đầu đến bệnh viện họ làm cho mình\n"
             "- Từ vựng triệu chứng: 熱 (sốt), 頭痛 (đau đầu), 腹痛 (đau bụng), "
             "吐き気 (buồn nôn), 下痢 (tiêu chảy), 咳 (ho)\n\n"
             "Quy trình:\n"
             "1. Đến quầy 受付 (tiếp nhận), nói tên + triệu chứng cơ bản\n"
             "2. Ngồi chờ — mang sổ tay Mazii ôn từ lúc chờ :v\n"
             "3. Vào phòng khám, bác sĩ hỏi 〜はいつからですか (từ khi nào)\n"
             "4. Nhận đơn thuốc, ra nhà thuốc 薬局 lấy thuốc\n\n"
             "Cái mình không biết: bác sĩ nói nhanh và dùng từ y tế. "
             "Lần sau mình sẽ nhờ chồng đi cùng lần đầu."),
    make_row('thu-hang-18', 9, 'Thu Hằng', 'doan-tu-doi-song',
             'Motivation', 'MO-04', 'osaka-loneliness-real', 18,
             'Góc Chia Sẻ',
             'Cô đơn thật ở Osaka khi chồng đi làm',
             'Cô đơn thật sự khi chồng đi làm — ai sang Nhật đoàn tụ từng cảm thấy như mình không',
             "Mình muốn nói thật về cái cô đơn khi sang Nhật đoàn tụ.\n\n"
             "9h chồng đi làm. 18h chồng về. 9 tiếng mình ở nhà 1 mình.\n\n"
             "Không có bạn bè. Tiếng Nhật chưa đủ để chủ động nói chuyện. "
             "TV mở cả ngày chỉ để có tiếng người.\n\n"
             "Hồi ở VN mình làm receptionist, tiếp xúc người cả ngày. "
             "Sang đây, 1 ngày không nói chuyện với ai ngoài chồng là bình thường.\n\n"
             "Mình biết mình may mắn hơn nhiều người. Nhưng cô đơn thì vẫn là cô đơn, "
             "không cần so sánh mới được cảm thấy :((\n\n"
             "Ai đang ở Nhật đoàn tụ hoặc đã từng qua giai đoạn này: "
             "mn vượt qua 6 tháng đầu thế nào ạ. Mình cần nghe từ người đã trải qua, "
             "không phải từ người bảo 'cố lên thôi'."),
    make_row('thu-hang-19', 9, 'Thu Hằng', 'doan-tu-doi-song',
             'Life in JP', 'LJ-07', 'osaka-6month-n4-update', 19,
             'Góc Chia Sẻ',
             '6 tháng ở Osaka, N4 dùng được ở đâu',
             '6 tháng ở Osaka — N4 dùng được những chỗ nào và chỗ nào vẫn hụt',
             "6 tháng ở Osaka rồi, update về việc N4 dùng được đến đâu trong cuộc sống thực.\n\n"
             "Dùng được:\n"
             "- Mua sắm siêu thị, convenience store: ok\n"
             "- Hỏi đường cơ bản, gọi taxi: ok\n"
             "- Đọc biển báo, hướng dẫn đơn giản: ok\n"
             "- Chào hỏi hàng xóm, small talk ngắn: ok\n\n"
             "Vẫn hụt:\n"
             "- Hàng xóm nói tiếng Nhật tự nhiên, nhanh: hiểu 50-60%\n"
             "- Bệnh viện khi bác sĩ giải thích chi tiết: cần nhờ chồng\n"
             "- Thủ tục giấy tờ ở ku-yakusho (phường): cần từ điển\n\n"
             "Mình đang tiếp tục học N3 để lấp khoảng trống này.\n\n"
             "Ai sắp sang Nhật đoàn tụ: N4 là đủ để sống, nhưng N3 mới đủ để thoải mái. "
             "Chuẩn bị từ sớm đi ạ :))"),
]

# ── BATCH 12: Thị Hương (persona 3 – TTS nông nghiệp, seq 11-15) ─────────────
b12 = [
    make_row('thi-huong-11', 3, 'Thị Hương', 'sang-nhat-lam-viec',
             'JLPT Pre', 'JP-01', 'tts-zero-hiragana-start', 11,
             'Học Tiếng Nhật',
             'Bắt đầu học tiếng Nhật từ zero chuẩn bị TTS',
             'Chuẩn bị đi TTS nông nghiệp, bắt đầu học tiếng Nhật từ zero — tháng đầu thật sự thế nào',
             "Em đang học tại trung tâm phái cử chuẩn bị đi thực tập sinh nông nghiệp ở Nhật 3 năm.\n\n"
             "Tháng đầu tiên học tiếng Nhật từ zero thật sự thế nào? Em chia sẻ thật:\n\n"
             "Tuần 1: Hiragana. Em học ngày 8 tiếng tại trung tâm + tối về nhẩm. "
             "Khó nhất là mấy chữ trông giống nhau: き vs さ, ね vs れ, わ vs ら T_T\n\n"
             "Tuần 2-3: Katakana + từ vựng N5 cơ bản. Học nhóm với các bạn cùng đoàn.\n\n"
             "Tuần 4: Tập nói câu đơn giản: おはようございます, ありがとうございます, すみません.\n\n"
             "Cái khó nhất không phải bảng chữ. Là kanji. Em nhìn vào chữ 農業 (nông nghiệp) "
             "mà không biết đọc thế nào cả tuần đầu :v\n\n"
             "Ace đang chuẩn bị TTS hoặc vừa bắt đầu học tiếng Nhật có gì muốn hỏi em không ạ?"),
    make_row('thi-huong-12', 3, 'Thị Hương', 'sang-nhat-lam-viec',
             'JLPT Pre', 'JP-04', 'hiragana-howlong-ask', 12,
             'Học Tiếng Nhật',
             'Học hiragana mất bao lâu thì thuộc',
             'Học hiragana mất bao lâu thì thuộc hết ạ, em 8 ngày rồi vẫn nhầm',
             "Ace ơi em hỏi thật nhé, học hiragana mất bao lâu thì thuộc hoàn toàn ạ.\n\n"
             "Em học 8 ngày rồi mà vẫn nhầm mấy cặp: は vs ほ, ぬ vs め, わ vs ね.\n\n"
             "Ở trung tâm họ dạy viết tay + đọc, mỗi ngày học khoảng 10 chữ. "
             "Nhưng chữ học hôm nay, hôm sau em cứ nhớ hình nhưng không nhớ tên âm.\n\n"
             "Ace khi mới học: thuộc hết hiragana 46 âm mất bao nhiêu ngày ạ? "
             "Và có mẹo gì để nhớ mấy chữ trông giống nhau không? "
             "Em đang dùng Mazii để nghe phát âm từng chữ, nhưng nhìn chữ vẫn hay nhầm :("),
    make_row('thi-huong-13', 3, 'Thị Hương', 'sang-nhat-lam-viec',
             'Life in JP', 'LJ-07', 'tts-3month-center-update', 13,
             'Góc Chia Sẻ',
             '3 tháng tại trung tâm phái cử',
             '3 tháng học tại trung tâm phái cử TTS — tiến độ thực tế và cái em không ngờ tới',
             "Em học 3 tháng tại trung tâm phái cử rồi, chia sẻ tiến độ thực tế.\n\n"
             "Đã làm được:\n"
             "- Đọc viết hiragana + katakana: ok\n"
             "- Khoảng 350 từ vựng N5 cơ bản: ok\n"
             "- Câu giao tiếp cơ bản: chào hỏi, xin lỗi, cảm ơn, hỏi đường đơn giản\n"
             "- Số đếm, ngày tháng, giờ giấc\n\n"
             "Chưa làm được:\n"
             "- Nghe người Nhật nói tự nhiên: vẫn nghe không kịp\n"
             "- Kanji: em biết đọc khoảng 50-60 chữ thôi\n"
             "- Ngữ pháp N5 vẫn còn nhiều lỗ hổng\n\n"
             "Cái em không ngờ tới: học nhóm với các bạn cùng đoàn dễ hơn học 1 mình nhiều. "
             "Mình hỏi nhau, dạy nhau, vui hơn và nhớ lâu hơn.\n\n"
             "Còn 3 tháng nữa trước khi bay. Em lo nhất phần nghe :v"),
    make_row('thi-huong-14', 3, 'Thị Hương', 'sang-nhat-lam-viec',
             'JLPT Pre', 'JP-09', 'tts-farm-vocab-ask', 14,
             'Học Tiếng Nhật',
             'Từ vựng trang trại nông nghiệp Nhật',
             'Từ vựng trang trại nông nghiệp Nhật — ai đã TTS nông nghiệp chia sẻ từ cần biết với em',
             "Em sắp đi TTS nông nghiệp (trồng rau) ở Nhật, đang cần học từ vựng chuyên ngành nông nghiệp.\n\n"
             "Em tổng hợp được mấy từ:\n"
             "Rau củ: トマト (cà chua), キャベツ (bắp cải), ほうれん草 (rau bina), "
             "ニンジン (cà rốt), たまねぎ (hành tây), きゅうり (dưa leo)\n\n"
             "Trang trại: 畑 (ruộng/vườn), ビニールハウス (nhà kính), 肥料 (phân bón), "
             "農薬 (thuốc trừ sâu), 収穫 (thu hoạch), 植える (trồng)\n\n"
             "Thời tiết: 晴れ (nắng), 雨 (mưa), 霜 (sương giá — quan trọng cho cây trồng)\n\n"
             "Ace đã làm TTS nông nghiệp ở Nhật: em còn thiếu từ gì quan trọng không ạ, "
             "hoặc từ nào hay dùng nhất khi làm việc với quản lý Nhật?"),
    make_row('thi-huong-15', 3, 'Thị Hương', 'sang-nhat-lam-viec',
             'Motivation', 'MO-07', 'japanese-too-fast-struggle', 15,
             'Góc Chia Sẻ',
             'Tiếng Nhật nghe nhanh quá không kịp',
             'Tiếng Nhật nghe nhanh quá không kịp — em đang luyện nghe thế này, ai có cách nào khác không',
             "Cái em lo nhất khi chuẩn bị đi TTS là nghe tiếng Nhật nhanh.\n\n"
             "Ở trung tâm thầy cô nói chậm, rõ ràng. Nhưng em nghe băng hội thoại N5 bình thường "
             "vẫn thấy nhanh lắm, 30% không kịp theo.\n\n"
             "Em đang luyện:\n"
             "- Nghe băng giáo trình Minna no Nihongo (tốc độ chuẩn): nghe đi nghe lại 3 lần\n"
             "- Xem video YouTube tiếng Nhật đơn giản cho TTS: thấy dễ hơn một chút\n"
             "- Dùng Mazii nghe phát âm từng từ: tốt cho từ vựng\n\n"
             "Nhưng vẫn lo khi sang thực tế quản lý Nhật nói nhanh và có giọng địa phương.\n\n"
             "Ace từng TTS nông nghiệp hoặc đã sống ở Nhật: nghe tiếng Nhật thực tế khó hơn băng học "
             "nhiều không ạ, và em cần chuẩn bị thêm gì không?"),
]

# ── BATCH 13: Lan Phương (persona 4 – EPA điều dưỡng, tiếp seq 11-15) ────────
b13 = [
    make_row('lan-phuong-11', 4, 'Lan Phương', 'sang-nhat-lam-viec',
             'Life in JP', 'LJ-07', 'epa-journey-start-share', 11,
             'Góc Chia Sẻ',
             'Hành trình EPA điều dưỡng từ đầu',
             'Hành trình EPA điều dưỡng từ đầu — những gì mình không biết trước khi apply',
             "Mình đang trong chương trình EPA điều dưỡng, muốn chia sẻ những gì mình không biết trước khi apply.\n\n"
             "Thực tế chương trình EPA:\n"
             "- Học 1 năm tiếng Nhật tại VN (mình học tại 1 cơ sở được chỉ định)\n"
             "- Sang Nhật học thêm 6 tháng + bắt đầu làm việc tại bệnh viện/điều dưỡng\n"
             "- Phải pass kỳ thi 看護師 (điều dưỡng viên có giấy phép Nhật) sau 3-4 năm\n"
             "- Nếu pass: được ở lại làm việc dài hạn với điều kiện tốt hơn TTS nhiều\n\n"
             "Những gì mình không biết trước khi apply:\n"
             "- Kỳ thi 看護師 cực kỳ khó — tỷ lệ pass của ứng viên nước ngoài năm đầu chỉ 30-40%\n"
             "- Tiếng Nhật y tế hoàn toàn khác tiếng Nhật JLPT\n"
             "- Cần N2 để bắt đầu, nhưng cần N1-level để thi 看護師 thực sự\n\n"
             "Ai đang cân nhắc chương trình EPA: vào để trả lời nha, mình share thêm."),
    make_row('lan-phuong-12', 4, 'Lan Phương', 'sang-nhat-lam-viec',
             'JLPT Pre', 'JP-09', 'kango-vocab-n2-ask', 12,
             'Học Tiếng Nhật',
             'Từ vựng y tế N2 cho EPA điều dưỡng',
             'Từ vựng y tế tiếng Nhật N2 mình đang ôn cho EPA — ai biết nguồn tài liệu tốt hơn chỉ mình',
             "Mình đang ôn từ vựng y tế tiếng Nhật để chuẩn bị cho EPA điều dưỡng. Share và hỏi thêm.\n\n"
             "Từ cơ thể: 頭 (đầu), 胸 (ngực), 腹 (bụng), 背中 (lưng), 腕 (cánh tay), "
             "足 (chân/bàn chân), 指 (ngón tay), 関節 (khớp)\n\n"
             "Triệu chứng: 発熱 (sốt), 嘔吐 (nôn mửa), 下痢 (tiêu chảy), 浮腫 (phù nề), "
             "意識障害 (rối loạn ý thức), 呼吸困難 (khó thở)\n\n"
             "Điều dưỡng cơ bản: バイタルサイン (sinh hiệu), 血圧 (huyết áp), "
             "体温 (nhiệt độ cơ thể), 脈拍 (mạch), 点滴 (truyền dịch), 採血 (lấy máu)\n\n"
             "Mình học từ sổ tay Mazii + sách Nihongo Kango N2. "
             "Ai biết tài liệu y tế tiếng Nhật tốt hơn cho EPA không ạ, "
             "đặc biệt phần từ vựng thi 看護師 chứ không chỉ JLPT."),
    make_row('lan-phuong-13', 4, 'Lan Phương', 'sang-nhat-lam-viec',
             'JLPT Pre', 'JP-07', 'keigo-bvien-struggle', 13,
             'Học Tiếng Nhật',
             'Keigo bệnh viện Nhật khác keigo thông thường',
             'Keigo bệnh viện Nhật khác keigo thông thường ở điểm nào — mình hay bị lẫn',
             "Học N2 rồi nhưng keigo bệnh viện Nhật vẫn khó hơn mình nghĩ.\n\n"
             "Khác với keigo công sở/cty, bệnh viện Nhật có:\n\n"
             "Nói chuyện với bệnh nhân: dùng kính ngữ nhẹ + ấm áp, không cứng như email cty.\n"
             "ご気分はいかがですか (cảm giác thế nào ạ) thay vì お体の具合はどうでしょうか (formal quá)\n\n"
             "Nói chuyện với bác sĩ cấp cao: cực kỳ formal, toàn 〜でいらっしゃいます, 〜ていただく\n\n"
             "Nói chuyện với đồng nghiệp cùng level: bình thường hơn nhưng vẫn 丁寧語\n\n"
             "Cái mình hay bị nhầm: nói với bệnh nhân cụ già bằng tiếng quá formal "
             "làm họ thấy xa cách, hoặc nói với bác sĩ không đủ kính ngữ.\n\n"
             "Ai làm hoặc đang học về môi trường y tế Nhật: có tài liệu nào về keigo bệnh viện không ạ?"),
    make_row('lan-phuong-14', 4, 'Lan Phương', 'sang-nhat-lam-viec',
             'Life in JP', 'LJ-07', 'epa-6month-vn-update', 14,
             'Góc Chia Sẻ',
             '6 tháng học EPA tại VN, đã chuẩn bị gì',
             '6 tháng học tại VN trong chương trình EPA — mình đã chuẩn bị được những gì',
             "6 tháng học EPA tại VN, mình chia sẻ những gì đã chuẩn bị được.\n\n"
             "Tiếng Nhật: N3 pass rồi, đang ôn N2 target T10/2026. "
             "Từ vựng y tế N2 học song song.\n\n"
             "Kiến thức chuyên môn: ôn lại điều dưỡng cơ bản bằng tiếng Nhật. "
             "Khó nhất là không biết ở Nhật quy trình có gì khác VN.\n\n"
             "Thể chất: mình tập thể dục mỗi ngày vì nghe nói công việc điều dưỡng ở Nhật "
             "nặng hơn ở VN nhiều (nhiều bệnh nhân hơn, ít nhân viên hơn).\n\n"
             "Chưa chuẩn bị được: keigo y tế thực tế, tiếng Nhật phương ngữ vùng mình sẽ đến.\n\n"
             "Ai đã sang Nhật làm EPA rồi: thực tế 6 tháng đầu ở đó thế nào ạ, "
             "mình cần chuẩn bị tâm lý gì không?"),
    make_row('lan-phuong-15', 4, 'Lan Phương', 'sang-nhat-lam-viec',
             'Life in JP', 'LJ-07', 'epa-nurse-reality-ask', 15,
             'Hỏi Đáp Cuộc Sống',
             'Thực tế làm điều dưỡng EPA ở Nhật',
             'Ai đã làm điều dưỡng EPA ở Nhật chia sẻ thực tế được không ạ',
             "Mình đang chuẩn bị sang Nhật làm EPA điều dưỡng, muốn nghe thực tế từ người đã ở đó.\n\n"
             "Những gì mình muốn biết:\n"
             "- Ca làm việc thực tế thế nào, áp lực ra sao so với điều dưỡng ở VN\n"
             "- Quan hệ với đồng nghiệp Nhật thế nào, có khó không\n"
             "- Thi 看護師 (điều dưỡng viên có phép) thực tế cần chuẩn bị gì, "
             "học khi nào trong khi đang vừa làm\n"
             "- Cuộc sống bên ngoài bệnh viện thế nào (ăn ở, đi lại, cô đơn...)\n\n"
             "Mình không ngại nghe sự thật không hay — càng biết sớm càng chuẩn bị được.\n\n"
             "Ai đã hoặc đang làm EPA điều dưỡng ở Nhật, chia sẻ xuống đây được không ạ, "
             "cảm ơn mn nhiều :))"),
]

# ── BATCH 14: Minh Tú (persona 7 – dịch thuật y tế, tiếp seq 9-13) ───────────
b14 = [
    make_row('minh-tu-09', 7, 'Minh Tú', 'chuyen-nghiep-n1',
             'Life in JP', 'LJ-04', 'yte-translation-reality', 9,
             'Góc Chia Sẻ',
             'Nghề phiên dịch y tế Nhật-Việt thực tế',
             'Nghề phiên dịch y tế Nhật-Việt thực tế — những gì không ai kể trước khi vào nghề',
             "Mình làm phiên dịch y tế Nhật-Việt freelance 6 năm. Chia sẻ những gì không ai kể.\n\n"
             "Thực tế không phải lúc nào cũng glamorous:\n\n"
             "Áp lực thuật ngữ: dịch sai 1 từ trong clinical trial document có thể ảnh hưởng "
             "đến quyết định y tế của toàn bộ nghiên cứu. Không có chỗ cho guess.\n\n"
             "Thu nhập không đều: freelance nghĩa là tháng có dự án thì tốt, "
             "tháng không có thì căng. Không như cty ổn định.\n\n"
             "Cô đơn về nghề: không có cộng đồng phiên dịch y tế VN. "
             "Khi gặp term khó mình không biết hỏi ai. Phải tự research.\n\n"
             "Nhưng cũng rất thú vị: mình đọc paper y khoa mới nhất của Nhật, "
             "hiểu những gì đang xảy ra trong y học trước khi nó ra VN vài năm.\n\n"
             "Ai đang muốn vào nghề phiên dịch y tế Nhật có gì muốn hỏi mình không ạ?"),
    make_row('minh-tu-10', 7, 'Minh Tú', 'chuyen-nghiep-n1',
             'JLPT Pre', 'JP-09', 'glossary-yte-building', 10,
             'Học Tiếng Nhật',
             'Cách xây glossary y tế riêng',
             'Cách mình xây glossary y tế Nhật riêng sau 6 năm — ai dịch chuyên ngành có thể áp dụng',
             "Mình chia sẻ cách xây glossary y tế Nhật riêng sau 6 năm làm nghề.\n\n"
             "Nguyên tắc mình theo:\n\n"
             "1. Build theo dự án, không build theo alphabet.\n"
             "Khi làm dự án về tim mạch, mình build hết từ tim mạch. "
             "Khi làm dự án ung thư, mình build tiếp. Glossary grow theo nghề.\n\n"
             "2. Mỗi entry phải có: Nhật → Anh → Việt + 1 ví dụ câu từ tài liệu thật.\n"
             "Chỉ có Nhật → Việt thôi hay bị không chắc khi gặp term mới context khác.\n\n"
             "3. Flag term dễ confuse.\n"
             "Ví dụ: 炎症 (viêm) vs 感染 (nhiễm trùng) — nhiều người dịch nhầm.\n\n"
             "4. Review lại glossary sau mỗi dự án.\n"
             "Có term mình dùng 2 năm trước giờ đã có thuật ngữ chuẩn hơn trong ngành.\n\n"
             "Mình dùng sổ tay Mazii cho từ vựng nhanh + Excel riêng cho glossary đầy đủ. "
             "Ae dịch chuyên ngành có cách nào khác không ạ?"),
    make_row('minh-tu-11', 7, 'Minh Tú', 'chuyen-nghiep-n1',
             'Life in JP', 'LJ-04', 'yteNhat-network-ask', 11,
             'Hỏi Đáp Cuộc Sống',
             'Tìm cộng đồng dịch y tế Nhật',
             'Ai đang làm dịch thuật y tế Nhật trong community này không — mình muốn kết nối',
             "Mình làm phiên dịch y tế Nhật-Việt freelance, đang tìm người cùng nghề để kết nối.\n\n"
             "Không phải để chia việc. Là để có người hỏi khi gặp term khó, "
             "chia sẻ cách xử lý term mới trong ngành, và đơn giản là có ai hiểu "
             "mình đang nói về cái gì khi mình tâm sự về công việc.\n\n"
             "Mình hay làm: clinical trial documents, medical device manuals, "
             "package inserts (tờ hướng dẫn thuốc), hospital information materials.\n\n"
             "Nếu trong cộng đồng có ai làm dịch y tế, dịch dược, dịch thiết bị y tế Nhật "
             "hoặc đang muốn vào nghề này, comment xuống đây đi, mình muốn kết nối :v"),
    make_row('minh-tu-12', 7, 'Minh Tú', 'chuyen-nghiep-n1',
             'JLPT Pre', 'JP-09', 'yte-dict-review', 12,
             'Học Tiếng Nhật',
             'Từ điển y tế Nhật nào tốt nhất',
             'Từ điển y tế tiếng Nhật — mình dùng 3 nguồn này sau 6 năm, ae so sánh thêm được không',
             "Mình dùng 3 nguồn từ điển y tế Nhật sau 6 năm làm dịch, chia sẻ để ae so sánh.\n\n"
             "1. 南山堂医学大辞典 (Nanzando Medical Dictionary)\n"
             "Chuẩn nhất cho y khoa Nhật. Đắt (3M-5M VNĐ bản giấy) nhưng xứng đáng. "
             "Có app nhưng subscription fee cao.\n\n"
             "2. J-Stage (jstage.jst.go.jp)\n"
             "Free. Tìm được term trong context của paper thật. "
             "Khi không chắc nghĩa, mình search term ở đây xem nó được dùng trong câu nào.\n\n"
             "3. Mazii dictionary\n"
             "Tìm nhanh khi tra tại chỗ. Không đủ sâu cho chuyên ngành y, "
             "nhưng tốt cho từ thường + kiểm tra phát âm.\n\n"
             "Mình chưa tìm được từ điển y tế Nhật-Việt nào thật sự tốt. "
             "Ae làm y tế Nhật hoặc dịch y tế có nguồn nào mình bỏ sót không ạ?"),
    make_row('minh-tu-13', 7, 'Minh Tú', 'chuyen-nghiep-n1',
             'Motivation', 'MO-07', 'clinical-trial-term-2026', 13,
             'Học Tiếng Nhật',
             'Term mới trong clinical trial 2026 không có trong từ điển',
             'Term clinical trial 2026 mình vừa gặp mà từ điển chưa có — cách xử lý khi dịch term mới',
             "Mình vừa gặp dự án clinical trial dùng term mới mà từ điển chưa cập nhật. "
             "Chia sẻ cách mình xử lý.\n\n"
             "Term ví dụ: 免疫チェックポイント阻害薬 (Immune checkpoint inhibitor) — "
             "từ điển cũ dịch là 免疫チェックポイント阻害剤 nhưng papers mới 2025-2026 toàn dùng 阻害薬.\n\n"
             "Quy trình mình dùng khi gặp term mới:\n\n"
             "Bước 1: Search J-Stage + PubMed Nhật để xem term được dùng trong context nào.\n"
             "Bước 2: Check bản dịch tiếng Anh-Nhật của guidelines gần nhất (JST, JCS, JGS...).\n"
             "Bước 3: Nếu vẫn chưa chắc, note term đó, dịch tạm với [?] và gửi reviewer.\n"
             "Bước 4: Sau khi confirm, update glossary + note tại sao term này thay đổi.\n\n"
             "Cái quan trọng: không guess. Trong y tế, 1 term sai có thể ảnh hưởng đến quyết định thật.\n\n"
             "Ae dịch chuyên ngành y-dược-device: có workflow nào khác mình bỏ sót không?"),
]

# ── BATCH 15: Hoàng Nam (persona 8 – duy trì N1, tiếp seq 11-15) ─────────────
b15 = [
    make_row('hoang-nam-11', 8, 'Hoàng Nam', 'chuyen-nghiep-n1',
             'Life in JP', 'LJ-04', 'keep-n1-2years-vn', 11,
             'Góc Chia Sẻ',
             'Giữ N1 sau 2 năm về VN',
             'Giữ N1 sau 2 năm về VN — những gì mình làm và những gì mình để lơ đến phải ân hận',
             "2 năm về VN sau 5 năm làm việc ở Nhật. N1 pass từ 2019. Chia sẻ thực tế giữ tiếng như thế nào.\n\n"
             "Làm được:\n"
             "- Nghe Nikkei podcast 30 phút/ngày trên commute: phản xạ nghe vẫn ok\n"
             "- Họp Zoom với cty Nhật weekly: buộc phải dùng tiếng Nhật formal định kỳ\n"
             "- Đọc news Nhật (Nikkei online): 20-30 phút buổi sáng\n\n"
             "Để lơ đến ân hận:\n"
             "- Viết tiếng Nhật: mình không viết gì ngoài email công việc. Văn phong xuống rõ.\n"
             "- Keigo phỏng vấn cấp cao: startup 5 năm ít formality, "
             "giờ phỏng vấn với enterprise Nhật mình nghe ngại ngùng với chính tiếng Nhật của mình.\n"
             "- Slang/buzzword 2026: không theo thì lạc hậu, trong meeting vẫn bị mấy từ mới chưa biết.\n\n"
             "Ai cũng đang cố giữ tiếng Nhật từ xa VN, mn đang làm gì hiệu quả không ạ?"),
    make_row('hoang-nam-12', 8, 'Hoàng Nam', 'chuyen-nghiep-n1',
             'JLPT Pre', 'JP-09', 'biz-jp-buzzword-2026', 12,
             'Học Tiếng Nhật',
             'Business Japanese buzzwords 2026',
             'Business Japanese buzzwords 2026 — ai đang theo dõi không, mình cần update',
             "Ai đang theo dõi business Japanese buzzwords mới không ạ. Mình cần update.\n\n"
             "Mình N1 từ 2019, nhưng tiếng Nhật business thay đổi liên tục. "
             "Mấy từ 2025-2026 mình thấy xuất hiện nhiều trong Nikkei và meeting:\n\n"
             "AI/Tech: 生成AI (generative AI), LLM, プロンプトエンジニアリング (prompt engineering), "
             "AIガバナンス (AI governance), デジタルツイン (digital twin)\n\n"
             "Business: リスキリング (reskilling), ウェルビーイング (well-being), "
             "パーパス経営 (purpose-driven management), サステナビリティ (sustainability)\n\n"
             "Startup/VC: ユニコーン (unicorn), エグジット (exit), "
             "ピボット (pivot), スケールアップ (scale up)\n\n"
             "Mình add vào sổ tay Mazii để ôn. Ae đang theo dõi business JP 2026: "
             "có từ nào mình bỏ sót không, nhất là các term về AI và ESG?"),
    make_row('hoang-nam-13', 8, 'Hoàng Nam', 'chuyen-nghiep-n1',
             'Life in JP', 'LJ-04', 'senior-interview-jp', 13,
             'Hỏi Đáp Cuộc Sống',
             'Phỏng vấn senior cấp cao bằng tiếng Nhật',
             'Phỏng vấn tiếng Nhật cấp senior/manager — cái khác với phỏng vấn thông thường',
             "Mình vừa qua vòng phỏng vấn tiếng Nhật cho vị trí senior PM ở cty SaaS Nhật. "
             "Chia sẻ điểm khác với phỏng vấn junior mình từng qua.\n\n"
             "Khác biệt lớn nhất:\n\n"
             "Không hỏi 'bạn làm được gì'. Hỏi 'bạn đã lead cái gì và outcome là gì'.\n"
             "Cần nói cụ thể: どのようなプロジェクトをリードしましたか, kết quả đo lường bằng số.\n\n"
             "Keigo quan trọng hơn ở cấp senior.\n"
             "Junior có thể tha thứ một số lỗi keigo. Senior thì không. "
             "Mình tập phỏng vấn với bạn trước 2 tuần vì lâu không dùng keigo formal.\n\n"
             "Câu về leadership style:\n"
             "どのようなマネジメントスタイルですか (style quản lý của bạn thế nào) — "
             "câu này không có đáp án đúng, nhưng cần specific + có ví dụ thật.\n\n"
             "Ae đang chuẩn bị phỏng vấn senior tiếng Nhật: luyện keigo formal trước, không nên để đến lúc thi mới nhận ra mình đã quên :v"),
    make_row('hoang-nam-14', 8, 'Hoàng Nam', 'chuyen-nghiep-n1',
             'Motivation', 'MO-07', 'reaction-slow-2years-abroad', 14,
             'Góc Chia Sẻ',
             'Phản xạ tiếng Nhật chậm sau 2 năm về VN',
             'Phản xạ tiếng Nhật chậm lại sau 2 năm ở VN — mình đang làm gì để lấy lại',
             "Nói thật: phản xạ tiếng Nhật của mình chậm lại sau 2 năm về VN.\n\n"
             "Hồi ở Nhật: nghe câu hỏi là trả lời ngay. Không cần dịch trong đầu.\n\n"
             "Giờ: nghe câu hỏi phức tạp phải xử lý 1-2 giây. Tuy ngắn nhưng người Nhật native nhận ra.\n\n"
             "Cái khó chịu nhất: mình biết câu trả lời, biết ngữ pháp, chỉ là phản xạ chậm. "
             "Không phải quên. Là rust.\n\n"
             "Mình đang thử: shadow 15 phút sáng (đọc to theo đoạn podcast Nhật), "
             "viết nhật ký tiếng Nhật 3-4 câu tối (chậm nhưng ép não output bằng tiếng Nhật).\n\n"
             "Ai từng bị rust sau thời gian không dùng ngôn ngữ: "
             "lấy lại mất bao lâu và method nào hiệu quả nhất ạ?"),
    make_row('hoang-nam-15', 8, 'Hoàng Nam', 'chuyen-nghiep-n1',
             'Life in JP', 'LJ-07', 'remote-work-jp-company-vn', 15,
             'Hỏi Đáp Cuộc Sống',
             'Remote làm việc cho cty Nhật từ VN',
             'Remote work cho cty Nhật từ VN — thực tế 2 năm không phải ai cũng biết trước',
             "Mình remote làm PM cho cty SaaS Nhật từ VN được 2 năm. Chia sẻ thực tế.\n\n"
             "Cái tốt:\n"
             "- Lương theo ngạch Nhật, trả qua chuyển khoản quốc tế\n"
             "- Làm ở nhà, không commute\n"
             "- Thời gian linh hoạt hơn một chút (core hours 10h-16h JST)\n\n"
             "Cái không ai nói trước:\n"
             "- Timezone: 10h JST là 8h VN. Meeting 16h JST là 14h VN — ok. "
             "Nhưng meeting 19h JST là 17h VN, hay bị overlap với giờ gia đình.\n"
             "- Cô đơn nghề nghiệp: không có đồng nghiệp tại chỗ, "
             "networking career bằng 0 so với làm tại Nhật.\n"
             "- Tiếng Nhật bị rust: không có môi trường immersive, "
             "phải chủ động maintain như mình đang làm.\n\n"
             "Ai đang cân nhắc remote cho cty Nhật từ VN: "
             "hỏi mình bất cứ điều gì, mình trả lời thật ạ."),
]

if __name__ == '__main__':
    write_batch(b11, 'Batch 11 – Thu Hằng')
    write_batch(b12, 'Batch 12 – Thị Hương')
    write_batch(b13, 'Batch 13 – Lan Phương')
    write_batch(b14, 'Batch 14 – Minh Tú')
    write_batch(b15, 'Batch 15 – Hoàng Nam')
