# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from community_batch_writer import make_row, write_batch

# ── BATCH 2: Thanh Huyền (persona 16 – mẹ bỉm học N3) ──────────────────────
b2 = [
    make_row('thanh-huyen-01', 16, 'Thanh Huyền', 'cong-viec-tai-vn',
             'Motivation', 'MO-04', 'mebim-tiengNhat-tamsu', 1,
             'Góc Chia Sẻ',
             'Mẹ bỉm học tiếng Nhật lúc con ngủ',
             'Học tiếng Nhật kẹt con 18 tháng — mình ôn N3 giữa 2 lần con thức đêm, ai cùng cảnh không',
             "Mình đang học tiếng Nhật lúc con ngủ trưa và khuya 22h-24h.\n\n"
             "Con 18 tháng. Chồng làm ca. Nhà không ai trông. Nên 30 phút con chợp mắt là mình mở app học ngay.\n\n"
             "Hồi trước mình làm marketing, tiếng Nhật học tự học 8 tháng được N4. "
             "Năm nay phải đi làm lại, target cty Nhật tại VN nên cần N3 trước T7/2026.\n\n"
             "Cái khó nhất không phải tiếng Nhật. Là não mình ì hơn hồi còn trẻ rồi, "
             "học được buổi tối thì sáng hôm sau con quấy mình quên gần hết T_T\n\n"
             "Trong cộng đồng có ai đang học tiếng Nhật trong hoàn cảnh tương tự không ạ, "
             "mình muốn tìm người cùng cảnh để có động lực hơn :))"),
    make_row('thanh-huyen-02', 16, 'Thanh Huyền', 'cong-viec-tai-vn',
             'JLPT Pre', 'JP-13', 'mebim-study-schedule', 2,
             'Học Tiếng Nhật',
             'Lịch học tiếng Nhật của mẹ bỉm',
             'Lịch học N3 của mình khi con 18 tháng — ai có lịch tương tự share cho mình tham khảo',
             "Mình đang ôn N3 thi T7/2026, share lịch học cho ai cùng cảnh tham khảo.\n\n"
             "12h-13h: con ngủ trưa → mình làm flashcard ngữ pháp sổ tay Mazii, 15-20 thẻ.\n"
             "22h-24h: con ngủ đêm → mình làm 1 bài đọc hiểu + ôn lại từ buổi trưa.\n"
             "Cuối tuần: 1 đề thi thử nếu chồng trông con được 2 tiếng.\n\n"
             "Tổng: khoảng 1.5-2h/ngày, không đều, hay bị ngắt.\n\n"
             "Điểm thi thử đầu tiên: 98/180. Cần 95 để pass N3 nên đang ở ranh giới T_T\n\n"
             "Ai có cách ôn hiệu quả hơn trong khoảng thời gian bị cắt như này không ạ, "
             "nhất là phần ngữ pháp mình hay quên sau một đêm."),
    make_row('thanh-huyen-03', 16, 'Thanh Huyền', 'cong-viec-tai-vn',
             'JLPT Pre', 'JP-04', 'mebim-onehanded-vocab', 3,
             'Học Tiếng Nhật',
             'Học từ vựng tiếng Nhật khi đang bế con',
             'Học từ vựng N3 bằng 1 tay vì tay kia đang bế con — mình đang làm thế này, mn có tips không',
             "Ai mà bảo mình học tiếng Nhật khó vì không có thời gian thì mình đồng ý hoàn toàn :v\n\n"
             "Nhưng mình phát hiện ra cái này: học từ vựng bằng 1 tay trong khi tay kia bế con được.\n\n"
             "Mình dùng sổ tay Mazii, scroll qua từng thẻ bằng ngón cái, "
             "con vẫn ngủ trên vai. Kiểu học 5 phút → dừng → 5 phút tiếp khi con không quấy.\n\n"
             "Nghe có vẻ vặt vãnh nhưng mỗi ngày cộng lại được 30-40 từ mới.\n\n"
             "Ai có cách tận dụng thời gian vụn vặt (rửa bát, đi chợ, ru con) để học tiếng Nhật không ạ, "
             "mình đang collect tips từ mn :))"),
    make_row('thanh-huyen-04', 16, 'Thanh Huyền', 'cong-viec-tai-vn',
             'Motivation', 'MO-02', 'mebim-progress-3month', 4,
             'Góc Chia Sẻ',
             'Tiến độ 3 tháng học N3 kẹt con',
             '3 tháng học N3 kẹt con — từ 98 lên 118 điểm thi thử, chia để ai cùng cảnh có động lực',
             "Update tiến độ 3 tháng ôn N3 trong khi chăm con 18 tháng.\n\n"
             "Tháng 1: 98/180 (thi thử đầu)\n"
             "Tháng 2: 105/180\n"
             "Tháng 3: 118/180\n\n"
             "Cần 95 để pass N3 nên về mặt kỹ thuật đã đủ rồi, "
             "nhưng mình muốn có buffer vì ngày thi thật hay bị lo và quên =))\n\n"
             "Thay đổi lớn nhất: mình bỏ việc ôn hết mọi thứ mỗi đêm. "
             "Chuyển sang mỗi ngày chỉ focus 1 phần: ngữ pháp/đọc hiểu/nghe luân phiên.\n\n"
             "Còn 4 tháng. Phấn đấu lên 130+ trước khi thi.\n\n"
             "Ai đang ôn N3 T7/2026 share tiến độ đi, mình đọc để có động lực thêm :))"),
    make_row('thanh-huyen-05', 16, 'Thanh Huyền', 'cong-viec-tai-vn',
             'Motivation', 'MO-05', 'mebim-community-find', 5,
             'Góc Chia Sẻ',
             'Tìm nhóm mẹ bỉm học tiếng Nhật',
             'Có ai vừa chăm con nhỏ vừa học tiếng Nhật trong cộng đồng này không ạ',
             "Mình muốn hỏi thật: trong cộng đồng mình có ai đang vừa chăm con nhỏ vừa học tiếng Nhật không ạ.\n\n"
             "Không cần cùng level, không cần cùng mục tiêu. "
             "Chỉ cần ai đó hiểu cái cảm giác đang ngồi làm đề thi thử mà con khóc là phải bỏ hết chạy vào :v\n\n"
             "Mình làm marketing 7 năm, đang ở nhà chăm con 18 tháng, "
             "đang ôn N3 để apply cty Nhật khi đi làm lại năm nay.\n\n"
             "Nếu có ai cùng hoàn cảnh comment xuống đi, mình muốn kết nối. "
             "Học tiếng Nhật mà không có ai nói chuyện cùng thì buồn lắm :("),
]

# ── BATCH 3: Hoài Linh (persona 15 – HS lớp 10 học N5) ──────────────────────
b3 = [
    make_row('hoai-linh-01', 15, 'Hoài Linh', 'du-hoc-nhat',
             'JLPT Pre', 'JP-01', 'zero-start-ask', 1,
             'Học Tiếng Nhật',
             'Mới bắt đầu học tiếng Nhật từ zero',
             'Em mới bắt đầu học tiếng Nhật từ zero, ace cho em hỏi nên bắt đầu từ đâu ạ',
             "Ace ơi, em mới bắt đầu học tiếng Nhật từ tuần này ạ, chưa biết gì hết luôn :))\n\n"
             "Em 16 tuổi, học lớp 10, mẹ em hay xem báo thấy nói Nhật nhiều cơ hội nên gợi ý em học. "
             "Em cũng muốn thử xem mình có khả năng không, nếu ổn thì nghĩ đến chuyện du học.\n\n"
             "Em đang không biết bắt đầu từ đâu cả: học hiragana trước hay từ vựng trước, "
             "dùng app hay sách, mỗi ngày học bao nhiêu tiếng là hợp lý.\n\n"
             "Ace nào từng bắt đầu từ zero cho em hỏi: "
             "hồi đầu ace học theo trình tự nào ạ, cái gì nên làm sớm cái gì để sau? "
             "Em cảm ơn mn nhiều ạ huhu"),
    make_row('hoai-linh-02', 15, 'Hoài Linh', 'du-hoc-nhat',
             'JLPT Pre', 'JP-03', 'hiragana-katakana-order', 2,
             'Học Tiếng Nhật',
             'Học hiragana hay katakana trước',
             'Học hiragana hay katakana trước ạ, em bị confuse giữa 2 bảng chữ cái này',
             "Ace ơi, em đang bị confuse giữa hiragana và katakana quá ạ :v\n\n"
             "Em tra Google thì có người bảo học hiragana trước, có người bảo học song song. "
             "Em không biết nghe ai.\n\n"
             "Hiragana em đang học thuộc được tầm 30/46 âm rồi, "
             "nhưng katakana nhìn vào thấy giống hiragana mà lại khác nên hay bị nhầm.\n\n"
             "Ace học tiếng Nhật từ sớm cho em hỏi: "
             "học hiragana xong hẳn rồi mới qua katakana hay học song song thì nhớ hơn ạ? "
             "Mình dành bao lâu để thuộc hết 2 bảng là hợp lý ạ huhu"),
    make_row('hoai-linh-03', 15, 'Hoài Linh', 'du-hoc-nhat',
             'Motivation', 'MO-07', 'forget-everything-struggle', 3,
             'Góc Chia Sẻ',
             'Học xong lại quên, nản quá',
             'Học tiếng Nhật 2 tuần rồi hay quên quá — có bình thường không hay em có vấn đề gì vậy ạ',
             "Em học tiếng Nhật được 2 tuần rồi mà hay quên quá, nản ghê ạ :(\n\n"
             "Hôm qua em thuộc được 10 từ, sáng nay dậy nhớ được 3. "
             "Hiragana học xong rồi, sáng sau nhìn vào vẫn phải mò mẫm lại.\n\n"
             "Em không biết có phải mình học sai cách không, hay do não em có vấn đề gì không =))\n\n"
             "Ace ơi, hồi mới học có bị như em không ạ. "
             "Quên liên tục như này có bình thường không, hay em cần thay đổi cách học gì không ạ. "
             "Em sợ học mãi không vào rồi nản bỏ giữa chừng :("),
    make_row('hoai-linh-04', 15, 'Hoài Linh', 'du-hoc-nhat',
             'JLPT Pre', 'JP-12', 'one-month-progress', 4,
             'Học Tiếng Nhật',
             'Update 1 tháng học tiếng Nhật',
             '1 tháng học tiếng Nhật từ zero — em đang đứng ở đâu, share để ai mới bắt đầu tham khảo',
             "Em học tiếng Nhật được đúng 1 tháng rồi, share tiến độ cho ai cũng đang mới bắt đầu tham khảo.\n\n"
             "Thuộc được: hiragana đủ 46 âm, katakana khoảng 35/46, khoảng 120 từ vựng N5 cơ bản.\n\n"
             "Chưa làm được: kanji (em chưa dám đụng vào =))), ngữ pháp cơ bản em mới bắt đầu tuần này.\n\n"
             "Cảm nhận: học từ vựng bằng sổ tay Mazii dễ nhớ hơn viết tay vì có hình ảnh và âm thanh.\n"
             "Cái khó nhất là không có bạn học cùng, em học 1 mình nên hay nản.\n\n"
             "Ace nào mới học tiếng Nhật 1-3 tháng, 1 tháng của ace đứng ở đâu ạ, "
             "em muốn so sánh để biết mình có đang đi đúng tốc độ không :))"),
    make_row('hoai-linh-05', 15, 'Hoài Linh', 'du-hoc-nhat',
             'Motivation', 'MO-04', 'lonely-study-no-friends', 5,
             'Góc Chia Sẻ',
             'Học tiếng Nhật một mình không có bạn',
             'Học tiếng Nhật 1 mình không có bạn cùng lớp nào học — buồn ghê, ai cùng cảnh không ạ',
             "Em muốn tâm sự chút ạ :(\n\n"
             "Lớp em không có ai học tiếng Nhật cả. Mấy đứa bạn học tiếng Anh tiếng Hàn, "
             "nói em học tiếng Nhật làm gì nghe lạ lắm.\n\n"
             "Nên em học 1 mình hoàn toàn. Không có ai để hỏi khi không hiểu, "
             "không có ai để khoe khi thuộc được bảng chữ mới, không có ai nhắc em học khi em lười.\n\n"
             "Thi thoảng em thấy nản lắm, muốn bỏ. "
             "Nhưng em lại nghĩ nếu sau này được đi du học mà mình đã bỏ từ hồi lớp 10 thì tiếc.\n\n"
             "Trong cộng đồng có ai đang học tiếng Nhật từ hồi còn học sinh không ạ, "
             "cho em hỏi hồi đó ace vượt qua giai đoạn học 1 mình như thế nào ạ huhu"),
]

# ── BATCH 4: Bảo Trân (persona 10 – HS lớp 11, EJU) ─────────────────────────
b4 = [
    make_row('bao-tran-01', 10, 'Bảo Trân', 'du-hoc-nhat',
             'JLPT Pre', 'JP-14', 'eju-vs-jlpt-ask', 1,
             'Học Tiếng Nhật',
             'EJU vs JLPT khác gì nhau',
             'EJU vs JLPT khác gì ạ, em đang ôn N2 mà thấy EJU có vẻ khác hoàn toàn',
             "Ace ơi, em đang confuse về EJU (日本留学試験) và JLPT quá ạ.\n\n"
             "Em 17t, đang ôn N2 để apply ĐH Nhật theo diện EJU + học bổng tự xin. "
             "Tìm hiểu thì thấy EJU có môn Nhật ngữ nhưng format khác JLPT hoàn toàn, "
             "lại có thêm Toán + Khoa học + Tổng hợp bằng tiếng Nhật nữa.\n\n"
             "Em đang không hiểu: ôn N2 xong thì EJU Nhật ngữ tự pass được không, "
             "hay cần ôn riêng theo format EJU?\n\n"
             "Ace nào đã thi EJU hoặc đang chuẩn bị EJU cho em hỏi: "
             "N2 và EJU Nhật ngữ chênh nhau nhiều không ạ, "
             "và phần Tổng hợp (総合) thì học từ đâu ạ. Cảm ơn ace nhiều ạ huhu"),
    make_row('bao-tran-02', 10, 'Bảo Trân', 'du-hoc-nhat',
             'JLPT Pre', 'JP-12', 'n2-eju-12month-plan', 2,
             'Học Tiếng Nhật',
             'Kế hoạch 12 tháng N3 → N2 + EJU',
             'Kế hoạch 12 tháng từ N3 lên N2 + EJU 320+ của em — ace góp ý cho em với ạ',
             "Em đang lập kế hoạch 12 tháng để từ N3 lên N2 + EJU 320+ trước T6/2027, share để ace góp ý.\n\n"
             "Quý 1 (Jun-Aug/2026): Đẩy N2 — Shinkanzen Master Bunpou + Goi N2, 2h/ngày sau giờ học chính.\n"
             "Quý 2 (Sep-Nov): Ôn song song N2 + EJU Nhật ngữ, tìm hiểu format EJU 総合.\n"
             "Quý 3 (Dec-Feb/2027): Đẩy EJU Toán + Khoa học (em chọn Khoa học Xã hội), "
             "luyện đề EJU thật từ các năm trước.\n"
             "Trước T6/2027: Thi EJU lần 1 (June 2027).\n\n"
             "Em đang học chuyên Nhật nên trường hỗ trợ được phần ngữ pháp. "
             "Phần EJU 総合 và Khoa học em chưa có ai hướng dẫn.\n\n"
             "Ace đã qua EJU: plan này có ổn không ạ, đặc biệt phần 総合 em không biết ôn thế nào."),
    make_row('bao-tran-03', 10, 'Bảo Trân', 'du-hoc-nhat',
             'Motivation', 'MO-04', 'keio-waseda-pressure', 3,
             'Góc Chia Sẻ',
             'Áp lực bố mẹ kỳ vọng Keio/Waseda',
             'Bố mẹ kỳ vọng em vào Keio hoặc Waseda mà em chưa chắc mình đủ — tâm sự thôi ạ',
             "Em muốn tâm sự chút ạ, không biết có ai cùng cảnh không.\n\n"
             "Bố mẹ em đầu tư cho em học chuyên Nhật từ lớp 10, kỳ vọng em vào Keio hoặc Waseda. "
             "Em hiểu bố mẹ muốn tốt cho em. Nhưng mỗi lần nghĩ đến hai cái tên đó em lại thấy nặng lắm.\n\n"
             "Em đang N3, cần lên N2 + EJU 320+ trong 12 tháng. "
             "Keio/Waseda ngành Business cần EJU 350+ và điểm học bổng rất cao. "
             "Em không biết mình có làm được không.\n\n"
             "Cái khó nhất là em chưa biết mình muốn học ngành gì. "
             "Bố mẹ chọn Business vì nghe nói dễ xin việc. Nhưng em chưa thấy mình passion với nó.\n\n"
             "Ace từng ở trong hoàn cảnh tương tự: vừa áp lực kỳ vọng gia đình vừa chưa biết mình muốn gì, "
             "ace đã xử lý thế nào ạ huhu"),
    make_row('bao-tran-04', 10, 'Bảo Trân', 'du-hoc-nhat',
             'JLPT Pre', 'JP-09', 'n2-eju-parallel-schedule', 4,
             'Học Tiếng Nhật',
             'Ôn N2 song song EJU lịch học thế nào',
             'Ai đang ôn N2 song song EJU cho em hỏi lịch phân bổ thế nào ạ',
             "Ace ơi cho em hỏi, ai đang ôn cả N2 và EJU cùng lúc không ạ.\n\n"
             "Em đang học chuyên Nhật lớp 11, target N2 T12/2026 + EJU June/2027. "
             "Tức là N2 phải xong trước, rồi mới tập trung EJU 6 tháng tiếp.\n\n"
             "Nhưng em đọc thấy một số bạn ôn song song từ sớm vì EJU Nhật ngữ cần kỹ năng khác N2 "
             "(đọc hiểu văn học sâu hơn, viết luận). Nên không biết có nên tách 2 giai đoạn hay song song.\n\n"
             "Ace đã qua hoặc đang ôn EJU: theo ace nên tách 2 giai đoạn hay làm song song ạ, "
             "lịch tuần của ace trông như thế nào ạ. Em cảm ơn nhiều :))"),
    make_row('bao-tran-05', 10, 'Bảo Trân', 'du-hoc-nhat',
             'JLPT Pre', 'JP-09', 'eju-materials-share', 5,
             'Học Tiếng Nhật',
             'Tài liệu EJU đang dùng',
             'Tài liệu EJU em đang dùng — ai cùng ôn EJU share thêm cho em với ạ',
             "Em đang tìm tài liệu EJU và tổng hợp được mấy thứ này, share cho ai cùng ôn tham khảo.\n\n"
             "Nhật ngữ EJU: Em đang dùng đề EJU thật các năm 2020-2024 (tải từ JASSO). "
             "Format khác N2 rõ ràng, đặc biệt phần đọc hiểu có loại câu hỏi về lập luận/phản biện không có trong N2.\n\n"
             "Tổng hợp (総合): Em chưa tìm được tài liệu VN nào. "
             "Đang đọc sách Nhật 'EJU総合科目の完全攻略' nhưng giải thích bằng tiếng Nhật nên hơi khó.\n\n"
             "Khoa học Xã hội: Em chọn môn này vì không giỏi Toán. Tài liệu cũng ít, "
             "đang học từ giáo trình trường + YouTube giải đề.\n\n"
             "Ace nào có tài liệu EJU khác hoặc đang dùng gì hiệu quả hơn share xuống đây đi ạ, "
             "em cần lắm :))"),
]

# ── BATCH 5: Quốc Hùng (persona 12 – Tokutei Ginou cơ khí) ──────────────────
b5 = [
    make_row('quoc-hung-01', 12, 'Quốc Hùng', 'sang-nhat-lam-viec',
             'Life in JP', 'LJ-07', 'tts-to-tokutei-share', 1,
             'Góc Chia Sẻ',
             'Cựu TTS muốn đi Tokutei Ginou',
             'Cựu TTS 3 năm muốn đi Tokutei Ginou — chia sẻ sự khác biệt và những gì phải chuẩn bị',
             "Mình đi TTS 3 năm về rồi, giờ đang chuẩn bị Tokutei Ginou số 1 ngành cơ khí chế tạo.\n\n"
             "Ai hỏi mình Tokutei khác TTS thế nào thì mình tóm tắt nhanh:\n\n"
             "TTS: hợp đồng 3-5 năm, gắn với 1 cty, lương thấp hơn, ít quyền tự do hơn.\n"
             "Tokutei Ginou số 1: tối đa 5 năm (gia hạn được), chuyển cty được trong ngành, lương tốt hơn.\n"
             "Tokutei Ginou số 2: định cư được, mang gia đình sang.\n\n"
             "Cái mình không biết hồi TTS là Tokutei số 2 có thể dẫn đến định cư. "
             "Nếu biết sớm mình đã chuẩn bị tiếng Nhật bài bản hơn từ hồi còn ở Nhật.\n\n"
             "Ai đang chuẩn bị Tokutei Ginou hoặc vừa về từ TTS có gì muốn hỏi cứ hỏi mình, "
             "mình chia sẻ thực tế từ góc người đã trải qua."),
    make_row('quoc-hung-02', 12, 'Quốc Hùng', 'sang-nhat-lam-viec',
             'JLPT Pre', 'JP-08', 'tokutei-n4-timeline', 2,
             'Học Tiếng Nhật',
             'Tokutei Ginou test cần ôn bao lâu',
             'Tokutei Ginou test N4 + kỹ năng nghề cần ôn bao lâu ạ, mình nghỉ 3 năm quên hết rồi',
             "Mình đang chuẩn bị thi Tokutei Ginou số 1 cơ khí chế tạo, cần pass 2 bài:\n"
             "1. Tiếng Nhật: tương đương N4 (có thể dùng chứng chỉ JLPT N4 thay thế)\n"
             "2. Kỹ năng nghề: bài thi về kỹ thuật cơ khí có tiếng Nhật hướng dẫn\n\n"
             "Vấn đề: mình đi TTS về 3 năm rồi, tiếng Nhật quên kha khá. "
             "Hồi ở Nhật mình giao tiếp N4-ish nhưng không thi chứng chỉ bao giờ.\n\n"
             "Ai đã thi Tokutei Ginou rồi cho mình hỏi: "
             "xuất phát điểm như mình cần ôn khoảng bao lâu để pass test N4 không ạ. "
             "Và phần kỹ năng nghề có tài liệu ôn riêng không hay phải tự luyện từ kinh nghiệm làm việc?"),
    make_row('quoc-hung-03', 12, 'Quốc Hùng', 'sang-nhat-lam-viec',
             'Motivation', 'MO-04', 'restart-after-3years', 3,
             'Góc Chia Sẻ',
             'Bắt đầu lại tiếng Nhật sau 3 năm nghỉ',
             'Bắt đầu lại tiếng Nhật sau 3 năm nghỉ — quên nhiều hơn mình nghĩ, nhưng vẫn đang cố',
             "Mình vừa mở app học tiếng Nhật lại sau 3 năm về từ TTS. Cảm giác kỳ lạ lắm.\n\n"
             "Những thứ mình nghĩ mình còn nhớ: chữ hiragana, số đếm, mấy câu chào cơ bản.\n"
             "Thực tế: katakana mình đọc ì ạch lắm rồi, kanji cơ bản cũng phải nhìn lâu mới ra.\n\n"
             "Cái nhớ nhất lại là mấy từ nói chuyện hàng ngày ở xưởng: 確認 (xác nhận), 終わり (xong rồi), "
             "ちょっと待って (chờ tý). Não người ta hay thế :v\n\n"
             "Mình đang dùng sổ tay Mazii để ôn lại từ cơ bản N4, ngày 20 từ.\n\n"
             "Ai cũng từng nghỉ dài rồi học lại tiếng Nhật: bắt đầu lại mất bao lâu để thấy mình đang tiến không ạ. "
             "Mình đang ôn tuần thứ 2 rồi mà vẫn chưa thấy tiến :v"),
    make_row('quoc-hung-04', 12, 'Quốc Hùng', 'sang-nhat-lam-viec',
             'JLPT Pre', 'JP-09', 'kiki-vocab-cokhi', 4,
             'Học Tiếng Nhật',
             'Từ vựng cơ khí hay gặp trong Tokutei test',
             'Từ vựng cơ khí hay gặp trong Tokutei Ginou test — mình tổng hợp được, ai bổ sung thêm không',
             "Mình đang ôn phần kỹ năng nghề cho Tokutei Ginou cơ khí, tổng hợp từ vựng hay gặp share cho ae.\n\n"
             "Máy móc: 旋盤 (máy tiện), フライス盤 (máy phay), 研削盤 (máy mài), "
             "プレス (máy ép), 溶接 (hàn)\n\n"
             "Đo lường: ノギス (thước kẹp), マイクロメーター (micrometer), "
             "ダイヤルゲージ (đồng hồ so), 寸法 (kích thước), 公差 (dung sai)\n\n"
             "Quy trình: 切削 (cắt gọt), 加工 (gia công), 仕上げ (hoàn thiện), "
             "検査 (kiểm tra), 不良品 (sản phẩm lỗi)\n\n"
             "Mình add hết vào sổ tay Mazii để ôn. "
             "Ae cùng ngành cơ khí có từ nào hay gặp mà mình bỏ sót không, bổ sung xuống đây đi :v"),
    make_row('quoc-hung-05', 12, 'Quốc Hùng', 'sang-nhat-lam-viec',
             'Life in JP', 'LJ-07', 'tokutei-experience-ask', 5,
             'Hỏi Đáp Cuộc Sống',
             'Ai đã thi Tokutei Ginou chia sẻ kinh nghiệm',
             'Ai đã thi và pass Tokutei Ginou rồi chia sẻ kinh nghiệm với mình không ạ',
             "Mình đang chuẩn bị thi Tokutei Ginou số 1 cơ khí, muốn nghe kinh nghiệm từ người đã pass.\n\n"
             "Mình muốn biết:\n"
             "- Thi ở đâu (VN hay sang Nhật thi), đăng ký thế nào\n"
             "- Phần kỹ năng nghề thi thực hành hay lý thuyết, có hình vẽ kỹ thuật không\n"
             "- Tiếng Nhật trong bài thi kỹ năng khó không, hay cơ bản N4 là đủ\n"
             "- Từ lúc đăng ký đến lúc có kết quả mất bao lâu\n\n"
             "Mình tìm trên mạng thấy nhiều thông tin chung chung, không có chi tiết thực tế.\n\n"
             "Ae nào đã qua rồi chia sẻ xuống đây được không ạ, "
             "mình và ae đang ôn cùng đọc sẽ benefit lắm :v"),
]

if __name__ == '__main__':
    write_batch(b2, 'Batch 2 – Thanh Huyền')
    write_batch(b3, 'Batch 3 – Hoài Linh')
    write_batch(b4, 'Batch 4 – Bảo Trân')
    write_batch(b5, 'Batch 5 – Quốc Hùng')
