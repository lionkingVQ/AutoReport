"""Fix v2 — diversify endings theo persona role + bỏ "save" engagement_target.

Feedback Leader MKT (02/05/2026):
1. Mazii Community KHÔNG có save → engagement_target "save" → "comment"
2. CTA "comment xuống nha" lặp quá nhiều across personas — bias template:
   - Lurker (Tuấn Kiên, Đức Thắng): kết raw, không CTA mạnh
   - Helper teacher/senior (Cô Mai, Minh Tú, Hoàng Nam): authoritative soft, không "cmt xuống nha"
   - Asker (Thị Hương, Thu Hằng): vulnerability natural, không CTA template
   - Creator otaku (Ngọc Anh): playful không generic CTA
   - Sharer (Minh Anh, Lan Phương): peer-pull tự nhiên, không sao chép câu

Update: cột I (final_draft) + J (char_count) + L (engagement_target).
"""
import io
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB


# Bỏ "save" → đổi sang "comment" (Mazii có comment + like, không có save/bookmark)
SAVE_TO_COMMENT_IDS = [
    "minh-anh-04", "minh-anh-08",
    "tuan-kien-02", "tuan-kien-03", "tuan-kien-05",
    "thi-huong-09",
    "lan-phuong-01", "lan-phuong-05", "lan-phuong-09",
    "co-mai-01", "co-mai-02", "co-mai-04", "co-mai-06", "co-mai-07",
    "co-mai-08", "co-mai-10", "co-mai-11", "co-mai-12", "co-mai-14",
    "co-mai-15", "co-mai-18",
    "duc-thang-01", "duc-thang-03", "duc-thang-06",
    "ngoc-anh-01", "ngoc-anh-06", "ngoc-anh-07",
    "minh-tu-01", "minh-tu-02", "minh-tu-03", "minh-tu-05", "minh-tu-08",
    "hoang-nam-01", "hoang-nam-03", "hoang-nam-05", "hoang-nam-06",
    "hoang-nam-08", "hoang-nam-10",
    "thu-hang-06", "thu-hang-12",
]


# Full new final_draft cho posts có ending pattern lặp
ENDING_REWRITES = {
    # === Minh Anh — peer-pull tự nhiên, không "ace cùng đợt cmt 180" ===
    "minh-anh-11": "Còn đúng 180 ngày nữa em thi N2 chính thức + nộp hồ sơ MEXT, hôm nay em ngồi tổng kết 6 tháng vừa rồi vừa thấy được vừa thấy gấp :(( Đã làm: nâng từ N3 mock 78 lên 92, viết xong draft 1 研究計画書, lập 4 bộ thẻ phân loại theo chuyên ngành, học nhóm 3 đứa cùng đợt MEXT đều đặn cuối tuần. Còn phải làm: kéo điểm đọc hiểu 33→45, viết draft 2-3 研究計画書 với feedback của giáo sư VN, mock thêm 4 đề full-time, polish CV tiếng Nhật. 180 ngày dài hơn em từng nghĩ, miễn không bỏ cuộc giữa chừng là xong. Em viết xuống đây cho em là chính, ai cùng cảnh đọc đến đây em đoán cũng đang cảm giác như em",

    "minh-anh-13": "Em đang đọc cuốn 'Startup Tokyo' của một tác giả Nhật, note 5 thứ em thấy thú vị về văn hóa khởi nghiệp Tokyo so với HCM ạ :)) 1 là họp Nhật rất dài rất kỹ trước khi quyết định, không như startup VN quyết nhanh trong 5p; 2 là junior thường im lặng 2-3 năm đầu để quan sát, không đề xuất ý kiến — em thấy hơi sốc; 3 là 飲み会 (nhậu sau giờ) là phần nối dài của công việc, vắng = kém hòa nhập; 4 là lương senior eng 8-10 triệu yên/năm nhưng OT không trả thêm; 5 là làm xa nhà ở startup Tokyo còn ít, đa số phải lên văn phòng Shibuya/Roppongi. Đây vẫn là góc nhìn 1 tác giả thôi, đời thật ở Tokyo chắc khác sách kha khá",

    # === Tuấn Kiên — Lurker, raw + practical, không pull ===
    "tuan-kien-02": "Em vừa hỏi thuế thu nhập anh đồng nghiệp đã onsite Tokyo 3 năm chia sẻ lại cho ae cùng đang apply cty Nhật ạ. Lương Senior Eng 800万円/năm Tokyo trừ thuế thu nhập + 住民税 + bảo hiểm đại khái về tay ~580-620 vạn/năm tức ~48-52 vạn/tháng. Trừ tiếp thuê nhà 1LDK Shibuya/Shinjuku 13-16 vạn, ăn 5-7 vạn, transport 1-2 vạn — còn ~24-30 vạn. Ai đang prep apply Tokyo nên tính trước con số này, em thấy nhiều bài Việt Kiều bảo 800万 bằng 1.5 tỷ VND/năm đúng nhưng net thực tay khác xa con số gross. Em share thông tin để ai cần dùng, không kỳ vọng confirm vì mỗi cty + level khác nhau",

    "tuan-kien-05": "Em chia sẻ thói quen tự học JP 45 phút commute cho ae IT cùng đi làm full-time ạ :)) Sáng (15p): nghe podcast 'バイリンガルニュース' không sub, tập tai. Trưa nghỉ 30p: 1 video YouTube 'Nihongo no Mori' N2 grammar + note 1 mẫu vào bộ thẻ Mazii. Tối về 30p: ôn lại từ trong bộ thẻ, làm 5 câu mock đọc hiểu trên app. Cuối tuần 2h tập trung làm mock đề full. Em duy trì ~6 tháng nay từ N5 mock 60 lên N4 mock 95, không lên trung tâm 1 buổi nào. Mỗi người fit khác — không có routine universal, em chỉ ghi của em ra cho ai đang prep tham khảo",

    # === Thị Hương — Asker vulnerability, không CTA ===
    "thi-huong-03": "Em xin tâm sự ace ơi :(( em ở trung tâm phái cử HN 3 tháng rồi lớp em 18 đứa, đứa nào cũng pass tét cuối tháng N5 cơ bản chỉ có em với 2 đứa nữa chậm. Tối nào em cũng học khuya mà vẫn không bằng tụi nó, có đứa cùng quê em đăng story lên fb 'pass rồi yeah' em thấy tủi thân lắm hic. Em gọi điện về mẹ mẹ bảo cố lên thôi nhưng em sợ bị đoàn cho về quê chờ đoàn sau, mất tiền học rồi mất cả 6 tháng huhu. Em chỉ mong nghe câu chuyện thật từ chị nào từng cùng cảnh, không cần chỉ em phải làm gì, em chỉ cần biết em không một mình thôi ạ T_T",

    "thi-huong-05": "Mn ơi em hỏi tế nhị xíu hihi :)) các chị các anh TTS cùng đợt T11/2026 bay đi Nhật có ai cùng đoàn không ạ, mình lập group online làm quen trước cho khi sang Nhật đỡ lạc lõng được không. Em ở Nghệ An sang HN học trung tâm phái cử, lần đầu tiên xa nhà xa bố mẹ, mỗi lần nhớ nhà em lại lo không biết qua bên đó cuối tuần làm gì khi không có người Việt quen biết. Em nghĩ mình tìm được mấy bạn cùng đoàn cùng đợt từ giờ thì sang Nhật đỡ bỡ ngỡ hơn. Em đang lập danh sách bạn cùng đợt T11 để qua bên đỡ một mình ạ huhu :((",

    # === Lan Phương — Sharer EPA peer-pull tự nhiên ===
    "lan-phuong-02": "Hi ace, em vừa hoàn tất hồ sơ apply EPA điều dưỡng đợt 2026 chia sẻ lại quy trình chi tiết cho ai đang quan tâm ạ. Bước 1 (T1-T3): nộp hồ sơ + sơ tuyển tại JICWELS VN, yêu cầu cử nhân điều dưỡng + 2 năm kinh nghiệm. Bước 2 (T4-T6): phỏng vấn vòng 2 + khám sức khỏe + matching với BV Nhật. Bước 3 (T7-T12): học tiếng Nhật 1 năm tại VN, mục tiêu N3 trước bay. Bước 4 (T1-T6 năm sau): học 6 tháng tại Nhật + bắt đầu làm tại BV. Sau 3-4 năm thi 看護師 (Kango-shi). Em đang ở giai đoạn ôn N2 song song chuẩn bị bay T1/2027. Ace nào cùng EPA 2026 đang ở bước nào kể em nghe với, em cũng đang hoang mang nhiều thứ lắm",

    "lan-phuong-05": "Em chia sẻ 3 mức keigo dùng tại BV Nhật theo tài liệu EPA + chị tiền bối khóa trước hướng dẫn ạ :)) Mức 1 với bệnh nhân: 患者様 + 丁寧語 (です/ます), câu mẫu 'お薬の時間ですよ', '体温を測らせていただきますね'. Mức 2 với đồng nghiệp y tá: 丁寧語 thông thường, 'お疲れ様です', 'すみません、これお願いできますか'. Mức 3 với bác sĩ cấp cao: 尊敬語 + 謙譲語, '先生、ご確認いただけますでしょうか', '担当させていただいております'. Em note hết vào bộ thẻ Mazii với ví dụ cụ thể cho từng mức. Em note tổng từ tài liệu EPA + chị tiền bối truyền lại, có thể có chỗ chưa chuẩn — ai đã làm BV Nhật bổ sung mạnh dạn ạ",

    "lan-phuong-06": "Em chia sẻ kế hoạch ôn 24 tháng EPA của em cho ace cùng đợt tham khảo ạ :)) Tháng 1-6: ôn N3 từ giáo trình EPA + 看護用語 căn bản (mục tiêu N3 chắc trước khi bay). Tháng 7-12: học tại Nhật + làm BV phụ giúp + ôn N2. Tháng 13-18: pass N2 + chuyên sâu 看護用語 + bắt đầu prep 看護師 quốc gia. Tháng 19-24: ôn 看護師 quốc gia bằng tiếng Nhật full-time, mục tiêu pass đầu lần thi đầu tiên (tỷ lệ pass 看護師 EPA chỉ ~50% nên áp lực lắm :(( ). Em sẽ post update mỗi 3 tháng theo phase mình đang ở. Đây vừa là pep talk cho mình vừa là nhật ký cho ai cùng đợt EPA 2026 đọc theo",

    "lan-phuong-08": "Em chia sẻ một thứ chị tiền bối EPA khóa trước nhắn em phải biết trước khi sang BV Nhật ạ :)) Đó là hierarchy trong BV rất nghiêm hơn VN. Cụ thể: bác sĩ chuyên khoa > bác sĩ thường > điều dưỡng trưởng (師長) > điều dưỡng phó (副師長) > điều dưỡng senior > điều dưỡng junior > thực tập sinh (mình). Mỗi tầng có cách giao tiếp riêng. Đặc biệt: junior nurse như em sang BV Nhật KHÔNG được tự ý đề xuất ý kiến trong họp, chỉ được phép nghe + ghi note + thực hiện theo chỉ thị. Khác hẳn BV Bạch Mai nơi em làm 2 năm — bên đó junior cũng được hỏi đề xuất. Đó là warning từ chị em quen biết, em vẫn chưa sang nên không xác minh được — ai đang làm BV Nhật có một góc nhìn khác chắc cũng tự nhiên nói ra",

    "lan-phuong-09": "Hi ace em mới chia lại bộ thẻ Kanji y khoa Mazii cho hợp ôn EPA chia sẻ cách chia ạ :)) Em chia 4 bộ: 1 bộ Kanji bộ phận cơ thể (頭, 心臓, 肺, 肝臓, 腎臓, 胃, 腸, 骨, 筋肉, 神経 — ~50 thẻ), 2 bộ triệu chứng (発熱, 痛み, 痺れ, 出血... ~80 thẻ), 3 bộ thủ thuật điều dưỡng (採血, 注射, 点滴... ~60 thẻ), 4 bộ thuốc & dược (処方, 副作用, 禁忌... ~70 thẻ). Em ôn xoay 1 bộ/ngày, sáng ôn lại từ cũ tối thêm từ mới. Sau 2 tháng đã thuộc ~100/260 thẻ. Em note theo bộ thủ Kanji cho dễ nhóm, mỗi cách phân loại có pros riêng",

    # === Cô Mai 18 posts — DIVERSIFY ALL — voice authoritative giáo viên 35 ===
    "co-mai-01": "Buddy Mazii — Tuần 1: 5 câu N3 grammar được hỏi nhiều nhất tuần qua mình tổng hợp + giải đáp cho học viên. (1) ~ながら vs ~あいだ: ~ながら chỉ 1 chủ ngữ làm 2 việc đồng thời, ~あいだ có thể 2 chủ ngữ + thời gian song hành. (2) ~ばかり vs ~だけ: ~ばかり = chỉ-toàn-mỗi (sắc thái nhẹ tiêu cực), ~だけ = chỉ (trung tính). (3) ~らしい vs ~ようだ: ~らしい dựa nguồn ngoài (nghe, đọc), ~ようだ dựa quan sát/cảm nhận trực tiếp. (4) ~わけだ = 'thì ra là, hợp lý là' — chỉ kết luận logic. (5) ~ものだ chỉ chân lý-thường thức. Mình kèm 2 ví dụ mỗi mẫu trong reply. Series Buddy mình duy trì hằng tuần — tuần sau là 5 câu N2.",

    "co-mai-02": "Mình phân tích nhanh phần Đọc đề N2 tháng 12/2025 sau khi chấm bài cho ~50 học viên cô :) 3 lỗi chung học viên trượt thường mắc: một là đọc nhanh phần đầu nhưng bỏ qua câu hỏi 'theo tác giả' thường nằm ở đoạn 2-3, không phải kết bài; hai là bài đọc về môi trường + công nghệ tốc độ đọc 280-300 chữ/phút mới đủ, học viên trung tâm thường đọc ~200; ba là câu hỏi 内容一致 (đúng/sai từ bài) bẫy ở chữ phủ định — 'không phải / không thể' học viên đọc lướt rất hay miss. Mẹo ôn 6 tháng tới: mỗi ngày 1 bài 600-800 chữ, gạch chân câu hỏi trước rồi đọc. Đó là quan sát của mình từ 50 bài chấm — có thể không match context khác.",

    "co-mai-03": "Gửi các em vừa nhận kết quả JLPT T12/2025 và trượt — cô có chút tâm sự. Năm 2010 cô thi N2 đầu lần trượt 88/180 (cần 90), kém 2 điểm. Cô nhớ rõ ngồi khóc 1 đêm, sáng dậy quyết định đổi cả phương pháp ôn. Sau 6 tháng cô pass N2 với 142, tiếp 1 năm pass N1. Bài học cô rút ra: trượt 1 lần KHÔNG nói lên năng lực thật, chỉ nói lên phương pháp ôn lần đó chưa khớp đề. Việc đầu tiên các em làm sau khi biết kết quả: phân tích đáp án cụ thể từng phần (đề T12/2025 đã có giải đáp online), xem mình mất điểm phần nào nhiều nhất, đó là chỗ sửa. Đừng hoảng loạn ôn lại 'mọi thứ' — phí thời gian. Em nào trượt cứ chia sẻ tâm trạng ở reply, cô + ace senior khác sẽ ngồi đọc.",

    "co-mai-04": "Buddy Mazii — Tuần 2: 5 câu N2 grammar mình thấy học viên cô nhầm nhiều khi luyện đề. (1) ~とともに vs ~につれて: ~とともに = đồng thời (có thể không nhân-quả), ~につれて = thay đổi tỷ lệ (nhân-quả). (2) ~わりに vs ~にしては: ~わりに dùng cho fact bất ngờ tích cực + tiêu cực, ~にしては chỉ dùng có chuẩn so sánh trước. (3) ~ばかりか vs ~だけでなく: ~ばかりか formal hơn + có sắc thái 'không chỉ X mà còn vượt mong đợi', ~だけでなく trung tính. (4) ~たところで = 'có làm cũng vô ích', không phải 'vừa làm xong'. (5) ~ないことには = 'không làm X thì không thể Y', formal hơn ~なければ. Mỗi mẫu mình kèm 2 ví dụ trong reply để các em copy vào bộ thẻ. Tuần sau mình post tiếp series — có thể là phân biệt mẫu hay nhầm khác.",

    "co-mai-05": "QUIZ TUẦN 3 — N3 ngữ pháp dễ nhầm. Cô post 5 câu, các em chọn đáp án dưới comment, cô sẽ giải đáp lý do từng câu trong reply. (1) 母は怒り(__)妹に注意した。a)つつ b)ながら c)あいだ. (2) 雨が降った(__)、試合は中止になった。a)ばかりに b)からこそ c)せいで. (3) 父は厳しい(__)、優しい人だ。a)反面 b)代わりに c)おかげで. (4) 留学する(__)、奨学金を申請した。a)ために b)ように c)ことに. (5) 食べ過ぎた(__)、お腹が痛い。a)せいで b)おかげで c)からには. Em làm 5 đáp án xong cô sẽ giải đáp từng câu trong reply, ai trả lời sớm thì cô đọc trước. Quiz tuần 4 cô sẽ post N2.",

    "co-mai-06": "Buddy Mazii — Tuần 3: Mẹo Choukai N3-N2 mình tổng hợp từ kinh nghiệm dạy 9 năm + đề N12/2025. (1) Trước khi nghe, đọc câu hỏi 5-7 giây ghi nhớ từ khóa. Mất bước này = mất 30% điểm. (2) Choukai N3 có 5 dạng, dạng 4 (短い質問への返答) học viên VN hay miss vì âm rút ngắn, ôn riêng dạng này 30 phút/ngày 1 tuần là lên rõ. (3) N2 dạng 4 (即時応答) tương tự, tập bằng cách nghe rồi nói lặp theo 5 lần mỗi câu. (4) Tốc độ choukai thật ~280-310 từ/phút, nghe podcast Asahi News (~330) lặp lại theo là cách ôn 'có lợi'. (5) Lỗi chí mạng: nghe rồi 'dịch sang tiếng Việt' trong đầu — bỏ ngay. Tập phản xạ trực tiếp JP. Choukai khó nhất với học viên Việt vì văn hóa nói khác — tuần 4 mình deep dive part đối thoại.",

    "co-mai-07": "Mình update danh sách tài liệu ôn JLPT 2026 cho học viên + ace giáo viên đồng nghiệp tham khảo :) N5: Minna no Nihongo I + Genki I (Genki phù hợp tự học hơn). N4: Genki II + Try N4. N3: Shinkanzen Master N3 (ngữ pháp + đọc) + Soumatome N3 (chỉ phần kanji + từ). N2: Shinkanzen Master N2 toàn bộ — bộ tốt nhất hiện tại, mình đã so 4 bộ. N1: Shinkanzen N1 (bắt buộc) + 完全マスター文法 cho ai đã pass cần ôn sâu. App: Mazii (từ điển + bộ thẻ), Anki (deck custom), Bunpro (ngữ pháp drill). Đề mock: JLPT Sensei (free) + Nihongo Kantan (paid). Đây là list mình tổng hợp 9 năm — ace có nguồn khác mình rất hoan nghênh thêm vào.",

    "co-mai-08": "Buddy Mazii — Tuần 4: 5 câu N2 grammar nâng cao học viên hay vướng. (1) ~ながらも = 'mặc dù... nhưng' (concessive), KHÁC ~ながら đồng thời. (2) ~たとたん = 'vừa làm xong thì ngay lập tức' — luôn đi với hành động bất ngờ. (3) ~ようでは = 'nếu cứ như vậy thì' — nguyên nhân tiêu cực. (4) ~ものなら = 'nếu có thể... thì' — giả định khó xảy ra (đi với động từ khả năng). (5) ~とばかりに = 'như thể là, đầy khí thế' — văn viết. Mình kèm ví dụ + bài tập 5 câu trong reply. Tuần 5 mình sẽ làm series 'những mẫu N1 mà N2 cũng nên biết' theo đề xuất của ace Cường giáo viên TT tuần trước.",

    "co-mai-09": "Cô kể chuyện vui dạy học viên tuần này :)) Học viên N5 cô làm bài tập 'Tôi là sinh viên', bạn đó viết '私は元気です' ('Tôi khỏe') — cười suốt buổi vì bạn nhớ mỗi câu chào hỏi. Một bạn khác làm dictation từ 'すみません' viết thành 'スミマセン' — đúng nghĩa nhưng katakana sai context. Vui nhất là bạn N3 viết bài luận giới thiệu gia đình, dùng sai keigo gọi mẹ là '母様' — '母' đã là khiêm nhường rồi, thêm '様' là đối lập. Mình sửa rồi cười vì nhớ hồi mình mới học cũng dùng sai như thế. Mỗi giáo viên có kho chuyện vui như này, lúc dạy stress mới nhớ lại đỡ căng thật.",

    "co-mai-10": "Buddy Mazii — Tuần 5: 5 mẫu N1 mà thí sinh N2 cũng nên biết (từ đề xuất ace Cường giáo viên TT). (1) ~を余儀なくされる = 'bị buộc phải' (thường gặp trong news context). (2) ~いかんによって = 'tùy thuộc vào X mà Y' (formal). (3) ~に至っては = 'đến mức là' — emphasis đỉnh. (4) ~とは限らない = 'không nhất định là' — nuance từ N2 ~わけではない. (5) ~の極み = 'tột đỉnh của' (cảm xúc/tính chất). Lý do N2 nên biết: news Asahi/NHK dùng ~を余儀なくされる + ~いかんによって rất nhiều, ai luyện đọc N2 chăm sẽ bắt gặp. Mình kèm 1 example mỗi mẫu trong reply. Tuần 6 mình tiếp tục với phương pháp ôn từ vựng N2-N1.",

    "co-mai-11": "Mẹo đọc N2-N1 mình thấy học viên rất ít được dạy bài bản: đọc lướt + đọc tìm từ khóa. Đọc lướt = đọc nhanh 30 giây để nắm CHỦ ĐỀ + lập trường tác giả. Đọc tìm từ khóa = quét bài tìm từ khóa cụ thể đã có trong câu hỏi. Quy trình mình dạy học viên: (1) Đọc câu hỏi trước, gạch chân từ khóa (tên người, năm, sự vật, từ phủ định). (2) Đọc lướt đoạn 1 + đoạn cuối — 90% ý chính nằm 2 đoạn này. (3) Quét đoạn giữa tìm từ khóa. (4) Đọc kỹ chỉ câu chứa từ khóa + 1 câu trước-sau. Tổng thời gian/bài 600-800 chữ: 4-5 phút thay vì 8-10 phút đọc tuần tự. Method này không phải mình invent, mình adapt từ test prep tiếng Anh sang JP. Cách khác mình rất muốn nghe để compare.",

    "co-mai-12": "Buddy Mazii — Tuần 6: Phương pháp ôn từ vựng N2-N1 mình thấy hiệu quả nhất sau 9 năm dạy. (1) Học theo CỤM (集合語) thay vì rời. Ví dụ học 'kinh tế' phải có 業績/収益/利益/損失 cùng lúc, không học mỗi 業績. (2) Học theo NGỮ CẢNH thật. Mỗi từ kèm 1 câu thật từ news Nikkei hoặc Asahi (KHÔNG phải câu sách giáo khoa). (3) Spaced Repetition (SRS) — Mazii bộ thẻ hoặc Anki. Set 5/15/30/60 ngày interval. (4) Active recall — viết từ ra giấy KHÔNG nhìn deck mới gọi là nhớ. Đọc lướt deck = ảo giác. (5) Output: viết 1 đoạn văn ngắn dùng 5 từ mới mỗi tuần. Mình duy trì 5 nguyên tắc này 9 năm — học viên áp dụng đủ thường lên rõ trong 1 tháng. Tuần 7 mình sẽ làm tips phát âm.",

    "co-mai-13": "Ace giáo viên tiếng Nhật ơi, mình post chủ đề mình thấy ace giáo viên cũ và mới chúng ta nên chia sẻ với nhau — soạn giáo án, kho bài tập riêng, kinh nghiệm dạy học viên khó (loại tập trung kém, người lớn tuổi, học sinh cấp 3). Mình bắt đầu trước: kho bài tập grammar N3-N2 mình build qua 9 năm hiện ~400 bài, mình thường chia sẻ trong nhóm giáo viên nhỏ. Nếu ace giáo viên muốn mình export 1 tuần 1 bài lên đây cho cộng đồng, comment 'có' xuống. Hoặc ace có kho riêng chia sẻ lại cho mình tổng hợp (ghi credit rõ). Cộng đồng giáo viên VN chia sẻ với nhau vốn ít, mong qua đây nhiều ace cùng nhau giúp ace giáo viên trẻ vào nghề bớt vất.",

    "co-mai-14": "Mình note 5 mẫu N1 hay xuất hiện trong news Nhật 2026 mà N1 sách 2010 ít đề cập :) (1) ~を皮切りに = 'mở đầu bằng X' — news kinh doanh dùng nhiều khi nói launch event. (2) ~を余儀なくされる = 'buộc phải' — news đại dịch / khủng hoảng. (3) ~を踏まえ = 'dựa trên X' — báo cáo chính sách. (4) ~とあって = 'do là X nên' (pre-existing reason) — news nóng. (5) ~を機に = 'nhân dịp X' — news doanh nghiệp/sự kiện. Đọc Nikkei daily 30p sẽ làm quen 5 mẫu này nhanh. Sách N1 cũ ít update vì viết 2010-2015 — ace học N1 mới có thể đối chiếu sách hiện tại.",

    "co-mai-15": "Buddy Mazii — Tuần 7: Phát âm tiếng Nhật cho học viên VN — 4 lỗi phổ biến mình thấy. (1) つ phát thành 'tsu' đặc Việt — nên là âm /tsɯ/ (môi không tròn). Mẹo: kẹp tăm vào răng, đẩy hơi qua. (2) ら hàng phát thành 'ra' kiểu Việt — nên là âm flap /ɾ/ giữa L và R, lưỡi chạm ngắn vòm trên. (3) ふ phát thành 'fu' bằng môi-răng — nên dùng môi-môi, hơi đẩy qua khe môi. (4) Long vowel お vs おう vs おお — học viên hay rút ngắn (おばさん vs おばあさん). Mẹo: đếm 1 nhịp ngắn, 2 nhịp dài, có thể dùng metronome 80bpm tập. Phát âm là phần ít được dạy bài bản nhất — mình post tiếp series này nếu ace giáo viên thấy có ích.",

    "co-mai-16": "QUIZ TUẦN 4 — N3 trợ từ ngữ pháp khó. Cô post 5 câu, em nào trả lời 5 đáp án xuống cô sẽ giải thích từng câu trong reply. (1) 田中さん(__)旅行に行きたい。 a)と b)で c)に. (2) 5 時(__)出かけます。a)に b)で c)が. (3) 友達(__)プレゼントをもらった。a)に b)から c)đều OK. (4) 雨(__)、試合は中止だ。a)で b)に c)から. (5) この本はあなた(__)書いた。a)に b)が c)để. Trợ từ N3 là phần học viên hay điểm thấp nhất vì nuance khó. Cô post quiz đều mỗi 2 tuần — đủ 4 quiz cô sẽ tặng file 50 trợ từ N3-N2.",

    "co-mai-17": "Cô chia sẻ 3 khác biệt văn hóa giáo dục Nhật-Việt từ 9 năm dạy + 6 tháng học tại JP :) (1) Học sinh Nhật ít hỏi trong lớp — họ hỏi sau giờ riêng với giáo viên hoặc bạn cùng lớp. KHÁC học sinh VN giơ tay liên tục. (2) Giáo viên Nhật dạy theo template chặt từ Bộ — ít sáng tạo nhưng đảm bảo đồng đều cả nước. (3) Khen học sinh Nhật rất ít — phần lớn feedback là chỉ chỗ chưa đúng. Học sinh VN cần khen hơn để giữ động lực, nên giáo viên VN dạy học sinh ở phong cách JP cần điều chỉnh — vẫn khen mỗi tiến bộ nhỏ, nhưng cụ thể (KHÔNG nói chung chung 'em giỏi'). Đó là quan sát cá nhân, có thể không universal — bộ phận khác giáo dục Nhật mình chưa exposure.",

    "co-mai-18": "Buddy Mazii — Tuần 8: 8 từ thời sự Nhật 2026 mình note từ Asahi/Nikkei tháng vừa rồi cho ace học viên N2-N1 + giáo viên cập nhật. (1) 生成AI — generative AI (xuất hiện ~daily news 2025). (2) リスキリング — re-skilling (khóa học chuyển nghề). (3) サステナビリティ — sustainability. (4) ESG経営 — quản trị ESG. (5) ジェンダー平等 — bình đẳng giới (news chính sách). (6) インバウンド消費 — du lịch inbound (post-COVID). (7) DX (デジタル・トランスフォーメーション) — chuyển đổi số (vẫn nóng 2026). (8) 円安 — yên yếu (kinh tế hằng ngày). Mình tổng hợp 8 từ chuyên ngành mỗi quý cho ace giáo viên N2-N1 cập nhật giáo án.",

    # === Đức Thắng — Lurker office mature 29, raw practical, không CTA mạnh ===
    "duc-thang-01": "Em chia sẻ 3 mức email keigo báo trễ deadline cho ace cùng làm cty Nhật ạ. Mức 1 đồng nghiệp ngang cấp: '[Tên]さん、お世話になっております。本日のレポート、明日朝までに提出させていただきます。お手数おかけしますが、よろしくお願いいたします。' Mức 2 sếp trực tiếp: thêm '誠に申し訳ございませんが' đầu câu, lý do cụ thể, đề xuất action. Mức 3 sếp lớn / khách hàng: 拝啓 mở đầu, '深くお詫び申し上げます', cam kết rõ deadline mới + biện pháp tránh tái diễn, ký ngắn cuối. Em soạn template Word lưu sẵn dùng đỡ panic. Em chia sẻ template em dùng — ai có template chuẩn hơn mình ráp lại nhau.",

    "duc-thang-02": "Tuần này em có nomikai với sếp Nhật + 3 đồng nghiệp Nhật, em panic phần small talk vì lần trước im lặng cả buổi nuốt cơm haizz. Em đoán sẽ né: chính trị, lương, gia đình cá nhân. Có thể được: thời tiết, du lịch trong nước, anime/J-pop, thực phẩm vùng (Hokkaido vs Kyushu...), thể thao (sumo? bóng chày?). Em đang panic chuẩn bị từ thứ 5, ai đã survive nomikai tiếng Nhật nhiều thì giúp em ít insight ạ huhu.",

    "duc-thang-03": "Em note 30 từ business JP đồng nghiệp Nhật cty em hay dùng share cho ace office worker ôn N3-N2 ạ. Họp + dự án: 議事録, 進捗, 案件, 工程, 納期, 仕様, 要件, レビュー, 承認, 決裁. Email + giao tiếp: 確認, 添付, 送付, ご査収, ご連絡, お疲れ様, よろしく, 早急に, 至急, ご対応. Báo cáo + chỉ tiêu: 業績, 売上, 目標, 達成, 報告, 共有, 課題, 改善, 対策, 検討. Em add bộ thẻ Mazii rồi để dùng dần cho cty em — mỗi cty Nhật đặc thù riêng nên không bắt buộc.",

    "duc-thang-04": "Em chia sẻ life làm cty Nhật VN sau 3 năm cho ace đang cân nhắc apply ạ. Ưu: lương ổn (gross 25-32M/tháng tùy level), bảo hiểm tốt, đào tạo bài bản, văn hóa rõ rule (ít mơ hồ). Nhược: làm việc theo template chặt, ít sáng tạo, OT ngầm 1-2h/ngày phổ biến (không trả OT extra), keigo email mệt đầu, nomikai tốn thời gian gia đình. Khuyên ai có gia đình con nhỏ: cân nhắc cty Nhật VN OT + nomikai trước khi sign. Mỗi cty Nhật VN một văn hóa riêng — em chỉ kể Panasonic của em, ace cohort khác thấy similar/khác là chuyện thường.",

    "duc-thang-06": "Em note 5 mẫu N2 grammar em hay gặp trong email business + họp ace cùng đang ôn N2 tham khảo ạ. (1) ~に基づき = 'dựa trên' — báo cáo, 'データに基づきご報告いたします'. (2) ~に伴い = 'cùng với' — thay đổi cty, '組織変更に伴い、担当者が変わります'. (3) ~を踏まえ = 'dựa trên (đã cân nhắc)' — báo cáo policy. (4) ~に応じて = 'tùy thuộc vào' — đề xuất linh hoạt. (5) ~の上で = 'sau khi (đã làm)' — quy trình formal, 'ご確認の上、ご返信ください'. Em note 5 mẫu này từ email thật cty em — có thể cty Nhật khác dùng mẫu hơi khác, ngành khác chắc cũng đặc trưng riêng.",

    # === Ngọc Anh otaku Gen Z — playful slang, kết otaku-style ===
    "ngoc-anh-01": "Fellow otaku ơiii tuần này em xem Jujutsu Kaisen tập mới note được 5 slang anime hay dùng share cho ae fan anime nha :)) (1) 草 (kusa) = lol/lmao trong chat anime/Twitter, KHÔNG phải 'cỏ'. (2) ガチ (gachi) = serious, 'ガチで強い' = mạnh thật. (3) やばい (yabai) = wow/oh no — context tích cực hoặc tiêu cực. (4) 神回 (kamikai) = 'tập thần thánh' — episode hay đến mức 神. (5) ぶっちゃけ (bucchake) = thật ra/honestly — rất casual. Tớ tuần nào cũng note 3-5 slang từ anime đang xem, ai cùng hobby thì hú nhau cùng level fan (´；ω；`)",

    "ngoc-anh-02": "Em chia sẻ trick học ngữ pháp N3 qua anime cho ae otaku ngại đọc giáo trình :v Em pick câu nổi tiếng anime + chỉ ra mẫu ngữ pháp + làm clip 60s. Ví dụ tuần này: 'お前はもう死んでいる' (Hokuto no Ken) — mẫu ~ている chỉ trạng thái 'đã chết rồi (vẫn đang ở trạng thái chết)'. Hay 'やってみせる' (Mobile Suit Gundam) — ~てみせる = 'tao sẽ làm cho thấy'. Em đăng IG story format clip cắt anime + caption ngữ pháp, 30 follower otaku VN like nhiệt tình :)) Tớ làm clip xen kẽ anime mainstream + niche, anime nào cộng đồng VN thích tớ note cho clip kế (´∀｀)",

    "ngoc-anh-03": "Tớ vừa stream Hololive đêm qua note 7 slang VTuber chat hay dùng share fellow otaku nha (・ω・) (1) 推し (oshi) = idol/VTuber yêu thích. (2) 推し変 (oshi-hen) = đổi oshi (drama 内輪). (3) 同接 (douseki) = số viewer xem cùng lúc. (4) スパチャ (super chat) = donate có ghi chú. (5) 卒業 (sotsugyo) = 'graduation' = retire khỏi hoạt động (Hololive Coco 2021 cả ngành buồn ぴえん). (6) 神回 (đã giới thiệu post trước). (7) 切り抜き (kirinuki) = clip cắt từ stream dài. Tớ stream với crowd VTuber fan VN nhỏ — mảng VTuber JP rộng, fan Hololive vs Nijisanji vs Re:AcT khác nhau khá.",

    "ngoc-anh-05": "Tớ chéo idol nhánh today share ae fan Nogizaka46 / Hololive — 5 từ tớ note từ MC blog 齋藤飛鳥 卒コン ngày 5/5 (cả 推し ngân nga 卒業 nỗi buồn). (1) 卒業 (sotsugyo) — đã giới thiệu post trước. (2) 推しメン (oshimen) = thành viên idol nhóm yêu thích. (3) 内輪ネタ (uchiwaneta) = câu đùa nội bộ chỉ fan biết. (4) ガチ恋 (gachikoi) = fan mê thật (một nhóm fan). (5) 神回 đã có. Cùng khóc Asuka 卒コン thì hú nhau qua reply nha, fan otaku VN xa nhau quá ʕ•ᴥ•ʔ",

    "ngoc-anh-06": "Tớ làm so sánh nhỏ vocab anime vs vocab giáo trình Minna cho ae otaku xem tại sao xem anime giúp nhưng KHÔNG ĐỦ cho JLPT :v Anime nói: 飯食う (meshi kuu = ăn cơm casual nam), giáo trình dạy: ご飯を食べます. Anime: 死ね (shine = chết đi — slang gắt), giáo trình: 死にます. Anime: 何だこいつ (nan da koitsu = thằng này gì vậy), giáo trình: この人は何ですか. Vocab anime = casual + masculine + slang. Vocab JLPT = formal + neutral. Tớ vẫn xem anime daily nhưng giáo trình thì cũng phải mở — hai cách bổ sung nhau, không thay được nhau (´∀｀)",

    "ngoc-anh-07": "Twitter JP tuần này có 3 meme đang trend ae otaku theo Twitter JP nắm để hiểu câu đùa nội bộ Twitter JP nha (´∀｀)♡ (1) 'まじ卍' (maji manji) = 'thật sự là' nhưng bằng emoji 卍 — Gen Z JP siêu casual. (2) 'それな' (sore na) = 'đúng vậy đó' / 'truth' (giống Eng 'true that'). (3) 'ぴえん' (pien) = sad/emotional Gen Z JP — đã viral từ 2020 vẫn dùng 2026. Tớ check Twitter JP daily phần meme — ai theo Twitter JP cũng có thể note hú lên hashtag #まじ卍 cho dễ tìm.",

    "ngoc-anh-08": "Ae otaku rec giúp em mấy anime N3 friendly với ạ ⊂(´• ω •`)つ em đang ở N4-N5 muốn nâng dần qua anime, không quá khó như Frieren cũng không quá kid như Doraemon. Em đã xem: Bocchi the Rock (N4 ok), Spy x Family (đa nhân vật khó), Komi-san (slow ổn N3). Em đang muốn anime: lời thoại tốc độ vừa, từ vựng đời thường (slice-of-life > shonen action toàn 必殺技), không có tiếng địa phương Kansai mạnh. Em theo danh sách rec từ ace senior anime để add Watchlist xem dần ạ :))",

    # === Minh Tú — senior pro y tế N1, soft pro endings ===
    "minh-tu-02": "Mình chia sẻ cách build glossary y tế Nhật-Việt sau 6 năm dịch cho ace freelance dịch + EPA tham khảo. Tool: Excel + Trados Studio (TM bộ nhớ dịch). Cấu trúc Excel 6 cột: JP term, Phát âm, JP định nghĩa, EN term (cross-check), VN term, Source paper. Mỗi term mình note source paper Nikkei Medical / Igaku Shoin. Sau 6 năm tích lũy ~3,400 term — covered ~85% paper y khoa thường gặp. Trados import 1 lần, mỗi paper mới chỉ cần dịch 15% từ chưa có. Mảng chuyên sâu mình chia subset: 病理学 (~600), 薬理学 (~500), 内科 (~700), 外科 (~600), 看護 (~400), 公衆衛生 (~600). Cộng đồng dịch y tế VN nhỏ — chưa có glossary chia sẻ chính thức nào. Ai cùng nghề có hứng build chung thì DM mình thẳng.",

    "minh-tu-03": "20 thuật ngữ 病理学 mà N1 thường KHÔNG biết — niche y khoa cho ace dịch y tế / EPA mảng病理 tham khảo. (1) 細胞学 (saibogaku — tế bào học). (2) 組織学 (soshikigaku — mô học). (3) 良性 (ryosei — lành tính), 悪性 (akusei — ác tính). (4) 浸潤 (shinjun — xâm lấn). (5) 転移 (ten'i — di căn). (6) 病変 (byohen — tổn thương bệnh lý). (7) 壊死 (eshi — hoại tử). (8) 萎縮 (ishuku — teo). (9) 肥大 (hidai — phì đại). (10) 化生 (kasei — chuyển sản). (11) 異形成 (ikei sei — loạn sản). (12) 病理組織診断 (byori soshiki shindan — chẩn đoán mô bệnh học). (13-20) thêm 8 từ kèm Vietnamese trong reply. Niche 病理 khá hẹp ở VN — mình note để ai cần dùng, ai dịch sâu specific nhánh nào DM mình mở conversation.",

    "minh-tu-04": "Mình chia sẻ quy trình dịch 1 paper y khoa Nhật → Việt cho ace freelance đang vào nghề tham khảo. Bước 1 (10%): đọc abstract + conclusion để nắm thông điệp chính, KHÔNG dịch ngay. Bước 2 (15%): quét tìm từ chuyên ngành chưa biết, lookup glossary có sẵn, từ mới note vào Trados TM. Bước 3 (50%): dịch tuần tự, ưu tiên dịch theo nghĩa câu KHÔNG dịch theo từng từ — câu Nhật dài thường tách thành 2-3 câu Việt. Bước 4 (15%): đọc soát lại, kiểm tra tính nhất quán thuật ngữ (nhờ Trados QA). Bước 5 (10%): đọc tổng — đọc lại bản Việt một lần để đảm bảo flow tự nhiên + đúng register y khoa. Tổng paper ~3000 từ Nhật ~1.5-2 ngày. Mỗi người dịch một flow khác theo style + năng suất riêng — mình chia sẻ để ace mới có baseline rồi tự điều chỉnh.",

    "minh-tu-05": "Buddy Mazii y tế #2 — 25 thuật ngữ 薬理学 (dược lý) cho ace EPA / dược / dịch y tế. Tác động dược: 薬効 (yakuko — tác dụng), 副作用 (fukusayo), 有害事象 (yugai jisho — biến cố bất lợi), 禁忌 (kinki — chống chỉ định), アレルギー反応, 過敏症 (kabinsho — phản ứng quá mẫn). Liều dùng: 用法 (yoho), 用量 (yoryo), 投与経路 (toyo keiro — đường dùng), 服薬指導 (fukuyaku shido). Phân loại thuốc: 内服薬 (uống), 注射薬 (tiêm), 外用薬 (bôi), 坐薬 (đặt). Tương tác: 薬物相互作用 (yakubutsu sogo sayo), 配合禁忌 (haigo kinki). Theo dõi: 血中濃度 (kecchu nodo), 治療指数 (chiryo shisu), 半減期 (hangenki). Mình note kỹ 50+ thuật ngữ trong glossary cá nhân — ace dược học sâu nhánh nào DM mình thẳng, mình open thread chuyên 薬理学 nếu có 3+ người.",

    "minh-tu-06": "Mẹo nhớ Kanji y khoa qua bộ thủ — chia sẻ cho ace EPA / điều dưỡng đang vướng giai đoạn này. (1) Bộ 疒 (yamai — bệnh) bao gồm: 病, 癌, 痛, 痺, 痕, 痰, 疲, 痩, 疾. Hầu như mọi Kanji bệnh đều chứa bộ này. (2) Bộ 月 (nguyệt = nhục — thịt) trong Kanji bộ phận cơ thể: 肝 (gan), 腎 (thận), 肺 (phổi), 胃 (dạ dày), 腸 (ruột), 膵 (tụy). Lưu ý: 月 ở vị trí trái = nhục, KHÁC 月 mặt trăng (vị trí phải/trên). (3) Bộ 血 trong Kanji liên quan máu: 血, 血管, 出血. Học theo bộ thủ + grouping → tốc độ học nhanh hơn 3 lần thuộc rời. Method bộ thủ là cách mình áp dụng cho học viên EPA — không universal, ace đã tự học cách khác cũng work.",

    "minh-tu-07": "Chia sẻ giá freelance dịch y tế JP-VN cho ace cùng nghề tham khảo (số liệu của mình + 4 đồng nghiệp dịch lâu năm tổng hợp). Junior 1-2 năm: 200-280 yên/từ Nhật (~35-50K VND/từ). Mid 3-5 năm: 280-380 yên/từ. Senior 5+ năm chuyên ngành: 380-500 yên/từ với paper sâu, có thể lên 600 yên/từ với đề cương thử nghiệm lâm sàng (cực niche). Cty trung gian (lo dispatch + thanh toán) lấy 25-35% commission, dịch trực tiếp client mạnh hơn nhưng cần có quan hệ. Khối lượng tốt cho freelance senior: ~1500-2200 từ/ngày. Mình suốt 3 năm gần đây trung bình 25-30 paper/tháng, doanh thu ổn 35-45M/tháng. Số liệu trên là tổng hợp cá nhân — ngành khác có giá khác cũng hợp lý, không generalize được hết.",

    "minh-tu-08": "Buddy Mazii y tế #3 — 20 thuật ngữ 治験 (clinical trial) cho ace dịch / EPA chuyên sâu. (1) 第I相試験 (giai đoạn I), 第II相, 第III相, 第IV相 (sau khi cấp phép). (2) 治験責任医師 (PI — bác sĩ chính), 治験コーディネーター (CRC — điều phối viên). (3) インフォームドコンセント (đồng ý tham gia có thông báo), 同意書. (4) 被験者 (đối tượng tham gia), 治験薬, プラセボ (placebo). (5) 主要評価項目 (chỉ tiêu đánh giá chính), 副次評価項目 (chỉ tiêu phụ). (6) ランダム化 (ngẫu nhiên hóa), 盲検 (mù), 二重盲検 (mù đôi). (7) 有害事象 (biến cố bất lợi), 重篤 (nặng). (8) 治験実施計画書 (đề cương nghiên cứu), 症例報告書 (báo cáo ca bệnh). 治験 là mảng hiếm — freelance VN dịch được không nhiều. Mình mở series này nếu có ace cùng nghề request — DM thẳng cũng ok.",

    # === Hoàng Nam — senior business N1, analytical observation ===
    "hoang-nam-01": "Buddy Mazii business #1 — 5 câu hỏi 90% được hỏi khi phỏng vấn cty Nhật cho ace business / IT / kế toán đợt 27-35. (1) 自己紹介を3分でお願いします (3 phút giới thiệu). Mẹo: cấu trúc 'vai trò hiện tại → thành tựu quá khứ → động lực tương lai'. KHÔNG đọc CV. (2) なぜ当社を志望されたのですか (lý do apply). Mẹo: nghiên cứu kỹ giá trị cty + 1 case cụ thể của họ trên Nikkei. (3) これまでの一番の困難は何ですか (khó khăn lớn nhất). Mẹo: kể tình huống → hành động → kết quả + cách giải quyết, KHÔNG nói 'không có'. (4) 弊社で何を成し遂げたいですか (muốn đạt gì tại đây). Mẹo: gắn với kế hoạch kinh doanh của họ 1-3 năm tới. (5) 質問はありますか. Mẹo: BẮT BUỘC có 2-3 câu hỏi sâu, không hỏi = mất điểm nặng. 5 câu trên là cốt lõi — ace có experience câu khó hơn DM mình thẳng.",

    "hoang-nam-02": "Mình làm PM remote (làm xa) cho cty SaaS Nhật từ Hà Nội 2 năm chia sẻ thuế thu nhập 2 chiều cho ace cùng làm xa / freelance Nhật quan tâm. Cty mình base Tokyo, mình resident VN. Cấu trúc: cty trả gross JPY chuyển về account Nhật mình mở (Sumishin SBI), tự chuyển VND theo tháng. Thuế Nhật: nguồn thu nhập từ cty Nhật + cư trú ngoài Nhật → bị 20.42% khấu trừ tại nguồn (源泉徴収). Thuế VN: thu nhập đã chịu thuế Nhật → được trừ thuế, KHÔNG bị đánh thuế hai lần (Hiệp định tránh đánh thuế hai lần JP-VN ký từ 1995). Phải khai thuế VN hàng năm với hồ sơ chứng từ khấu trừ từ cty. Mình thuê accountant VN $100/tháng làm hộ. Net về tay ~75% gross. Cấu trúc thuế phụ thuộc resident location + cty contract type — mỗi remote freelancer Nhật một configuration.",

    "hoang-nam-03": "8 từ thời sự business JP 2026 mình note từ Nikkei + Off Topic JP podcast cho ace làm cty Nhật cập nhật. (1) 生成AI (seisei AI — generative AI) — đã chuyển từ buzz sang phổ biến hằng ngày. (2) リスキリング (re-skilling) — chính sách chính phủ thúc đẩy 2025-2030. (3) サステナビリティ + ESG経営 — quản trị bền vững, mỗi cty top phải có report. (4) 人的資本経営 (jin-teki shihon keiei — quản trị vốn con người) — Nikkei dùng nhiều cuối 2025. (5) DX (デジタル・トランスフォーメーション) — vẫn nóng, đặc biệt SME. (6) インバウンド消費 — du lịch inbound bùng nổ. (7) 円安 — yên yếu vẫn topic kinh tế hằng ngày. (8) ジェンダー平等 — chính sách bình đẳng giới. Nếu thấy có ích mình duy trì series 1 từ/tuần — target ace học N2-N1 đang chuẩn bị onsite Nhật.",

    "hoang-nam-04": "Góc nhìn về văn hóa họp + ra quyết định cty Nhật cho ace đang apply. Khác biệt cốt lõi với startup Mỹ/EU: cty Nhật có 根回し (nemawashi — ngầm đồng thuận trước họp). Quy trình thực tế: 1 ý tưởng → trao đổi 1-1 với mỗi bên liên quan → đồng thuận → mới đưa vào họp chính. Họp chính chỉ là CONFIRM, KHÔNG phải debate. Ace từ Mỹ/EU thường shock vì họp Mỹ debate gắt + decide tại bàn, họp Nhật như 'kịch'. Mẹo cho ace mới sang: KHÔNG bỏ qua nemawashi — trao đổi với mỗi bên trước. Hỏi 'お忙しいところ恐れ入りますが、ちょっとご相談したいことがあるのですが' qua Teams chat 1-1. Mình mất 6 tháng đầu mới hiểu rule này — Mỹ/EU style không có. Ai sang cty Nhật cũng nên note rule này trước khi vào team.",

    "hoang-nam-05": "Buddy Mazii business #2 — 5 mẫu email keigo cao cấp cho ace làm cty Nhật cấp senior (PM, Lead, Sales với khách hàng Nhật). (1) Mở email với khách hàng cấp cao: '平素より大変お世話になっております。[Cty]の[Tên]でございます。' KHÁC '[Tên]です' của junior. (2) Đính kèm tài liệu: 'お手数ではございますが、添付資料をご査収のほど、よろしくお願い申し上げます'. (3) Báo deadline trễ: 'ご報告が遅くなり、誠に申し訳ございません. 進捗状況は以下のとおりでございます'. (4) Đề xuất họp: 'お打ち合わせのお時間を頂戴できればと存じますが、ご都合いかがでしょうか'. (5) Đóng email: 'ご多忙のところ恐縮ですが、何卒よろしくお願い申し上げます'. Mẫu email cấp senior khác cấp junior 1 register hoàn toàn — 5 mẫu trên là cốt lõi cho cấp PM/Lead với client Nhật, ai mới promoted senior có baseline.",

    "hoang-nam-06": "5 mẫu N1 grammar đặc biệt phổ biến trong news business JP 2026. (1) ~を皮切りに = 'mở đầu bằng', news IPO + sự kiện ra mắt. 'Anycolor社のIPOを皮切りに、VTuber業界の上場ラッシュが続いた'. (2) ~を余儀なくされる = 'buộc phải', news khủng hoảng. '円安により事業計画の見直しを余儀なくされた'. (3) ~を踏まえ = 'dựa trên', báo cáo chính sách. '新法を踏まえ、コンプライアンス体制を強化'. (4) ~に他ならない = 'không gì khác ngoài', nhấn mạnh. 'これは経営陣の判断ミスに他ならない'. (5) ~とあって = 'do là X nên', news bối cảnh. '春闘とあって、各社労組が賃上げを要求'. Mình note 5 mẫu này vì gặp daily khi đọc Nikkei — sách N1 cũ ít update vì viết 2010-2015, ace học N1 mới có thể đối chiếu sách hiện tại.",

    "hoang-nam-07": "Góc nhìn cross-cultural PM SaaS Nhật-VN từ 2 năm làm xa — cho ace IT làm cty Nhật tham khảo. Khác biệt phong cách work: (1) Nhật document EXTREMELY chi tiết — spec 1 feature 30-50 trang trước code, JS startup chỉ 3-5 trang. (2) Decision Nhật chậm hơn 2-3 lần (do nemawashi) nhưng implement nhanh hơn 1.5x do mọi người đã đồng thuận. (3) Engineer Nhật ít push back trong họp nhưng pushback offline (Slack DM, 飲み会). Mẹo cho PM VN làm với team JP: TĂNG document, KHÔNG SHORTCUT. Có 1-1 mỗi tuần với engineer JP để bắt pushback offline. Lead retro 2 tuần/lần với template JP-friendly (Keep / Problem / Try thay vì Liked / Lacked / Learned). Sau 2 năm áp dụng team velocity ổn, đánh giá engineer 8.5/10. Mình share để PM VN sắp join cty Nhật có baseline — mỗi cty một văn hóa riêng (large vs startup).",

    "hoang-nam-08": "Buddy Mazii business #3 — duy trì phản xạ N1 sau 2 năm về VN. Vấn đề mình thấy ở đợt 27-35 đã sang Nhật, sau về VN 1-2 năm thì keigo + business JP rỉ rất nhanh. Cách mình duy trì: (1) Nikkei Subscription daily — đọc 30 phút sáng cà phê, lướt headlines + đọc kỹ 2 article ngành SaaS/PM. (2) Off Topic JP podcast 30 phút commute. (3) 1-1 với colleague Nhật weekly — thực tế giữ business JP nhất, không thay được. (4) Mỗi tháng 1 buổi nomikai online (90 phút Zoom với 3-5 colleague Nhật + 1 chai bia mỗi bên) — giữ JP thân mật + quan hệ. (5) JLPT — không thi nhưng làm 1 mock N1 mỗi quý tự kiểm tra. Sau 2 năm về VN N1 rỉ rất nhanh — mình duy trì 5 routine này vì sợ rỉ, mỗi profession có pattern duy trì khác.",

    "hoang-nam-09": "Phân biệt 2 thế giới làm việc Nhật cho ace cân nhắc apply: 大手 (truyền thống) vs スタートアップ. 大手 (Toyota, Sony, Mitsubishi...): salary cố định cao 700-900万 entry senior, OT trả thật, lifetime employment, lên cấp chậm 5-10 năm/level, keigo formal, bắt buộc 飲み会, work-life balance phụ thuộc bộ phận. スタートアップ Tokyo (Mercari, Smart HR, Yappli, LayerX...): salary base 600-800 + stock option tiềm năng 1-3x, OT ngầm thường có, lên cấp 1-3 năm/level, keigo casual (お疲れ様 + さん nhưng skip '様'), 飲み会 ít hơn, làm xa nhà 2-3 ngày/tuần. Đợt 27-35 mình thấy: lifestyle hiện đại + linh hoạt → startup; sự nghiệp dự đoán được + an toàn → 大手. Mình so 2 thế giới từ kinh nghiệm cá nhân + đồng nghiệp — quyết định cuối tùy lifestyle + giai đoạn sự nghiệp, không có lựa chọn đúng/sai universal.",

    "hoang-nam-10": "Buddy Mazii business #4 — Nguồn news JP chọn lọc cho ace làm cty Nhật 27-35 cập nhật mà không tốn 2-3h/ngày. (1) 日経電子版 (Nikkei Digital — paid 4,277 yên/tháng) — chuẩn vàng cho business news Nhật. Mẹo: chỉ đọc Top Stories + 1 ngành theo dõi. (2) NHK ビジネス (free) — tổng quan tốt, ngắn gọn 5-7 phút clip. (3) Off Topic JP podcast (free) — 2 host Tokyo bàn luận tech / startup tuần. (4) NewsPicks JP (paid) — cộng đồng + chọn lọc, comment hỗ trợ tiếng Việt. (5) MoneyForward Magazine (free) — kiến thức tài chính + case kinh doanh. Bộ mình dùng: Nikkei sáng (30p) + Off Topic commute (30p) + NewsPicks tối lướt nhanh (15p). Total 75p/ngày, đủ cập nhật phổ biến + 1 ngành sâu. Stack 75p/ngày của mình có thể không fit ai — ai có routine ngắn hơn / dài hơn cũng valid.",

    # === Thu Hằng — Asker đoàn tụ, vulnerability natural ===
    "thu-hang-04": "Em xin tâm sự mn ơi :(( em ở SG, chồng đã sang Osaka từ 4 tháng trước, em đang đếm từng ngày mong gặp lại. Tự học tiếng Nhật một mình ở phòng trọ tối nào cũng buồn, không có ai động viên, lúc bí ngữ pháp không biết hỏi ai. Bố mẹ em ở quê không hiểu sao em đang ngon nghề khách sạn lại nghỉ để học JP đi đoàn tụ. Có chị nào cũng đã trải qua giai đoạn trước khi bay cô đơn này không ạ huhu, chị đã làm gì để vượt qua ạ. Em cần lời từ chị đã từng qua giai đoạn này thật sự, không phải lời khuyên kiểu 'cố lên' chung chung T_T",

    "thu-hang-06": "Em note 20 câu tiếng Nhật phải biết tuần đầu sang Osaka theo lời các chị vợ Việt fb + chồng em truyền lại :)) Chào: おはようございます (sáng), こんにちは (trưa), こんばんは (tối). Cảm ơn xin lỗi: ありがとうございます, すみません. Tự giới thiệu: はじめまして, [Tên]です, よろしくお願いします. Cửa hàng: いくらですか (bao nhiêu), カードで払えますか (trả thẻ được không), 袋ください (xin túi). Hỏi đường: 駅はどこですか, トイレはどこですか. Khẩn cấp: 助けてください, わかりません, 日本語が話せません. Em note hết vào sổ tay mang theo + add bộ thẻ Mazii. Em note để dùng mình trước, có gì các chị vợ Việt Osaka thấy thiếu thì bổ sung tự nhiên ạ.",

    "thu-hang-08": "Em chia sẻ quy trình visa đoàn tụ vợ-chồng (家族滞在 visa) cập nhật T5/2026 cho ace cùng đang chuẩn bị bay ạ. Bước 1: chồng em ở Osaka nộp 在留資格認定証明書 (COE) tại Nyukan Osaka — yêu cầu giấy đăng ký kết hôn dịch công chứng + bằng chứng tài chính chồng (lương + scholarship). Mất ~1-3 tháng. Bước 2: chồng em gửi COE bản gốc về VN cho em (DHL ~1 tuần). Bước 3: em mang COE + hộ chiếu + form đến ĐSQ Nhật HCM, mất 5-10 ngày. Bước 4: nhận visa, book vé, bay. Tổng từ lúc nộp COE đến lúc bay ~3-5 tháng. Em đang ở bước 2 chờ COE — em viết lại quy trình để ai cùng cảnh tham khảo, mỗi gia đình hồ sơ một tốc độ khác.",

    "thu-hang-09": "Em update progress sau 1 tháng tự học mn ơi :)) Hiragana em thuộc 46/46 đọc được + viết được (vẫn nét xấu nhưng đúng), katakana em đang học được 25/46 — chữ ン vs ソ vẫn nhầm hoài. Em tự test mỗi tối 5p random từ thấy nhớ ~85%. Plan tháng tới: 100% katakana + bắt đầu 1 ngày 5 từ vựng cơ bản (đếm số, gia đình, chào hỏi). Mục tiêu 9 tháng: pass mock N4. Em tự chấm điểm chăm chỉ 7/10 (vẫn còn ngày lười) :v Em viết update để tự pep talk cho mình, nếu có chị nào cũng đang tự học đọc được mà có động lực thì mừng quá ạ.",

    "thu-hang-12": "Em note 30 từ đời thường em nghĩ phải biết khi sang Osaka chia sẻ cho chị nào cùng đang chuẩn bị bay ạ :)) Gia đình: 主人 (chồng), 妻 (vợ), 家族, 両親, 子供. Đi chợ: スーパー, 八百屋 (rau), 肉屋, 魚屋, パン屋. Đồ ăn: ご飯, パン, 野菜, 肉, 魚, 牛乳, 卵, りんご. Ku-yakusho: 役所, 住民票, 在留カード, マイナンバー. Khẩn cấp: 警察, 病院, 薬局, 救急車. Cảm xúc: 元気, 疲れた, 嬉しい, 寂しい, 大丈夫. Em add bộ thẻ Mazii rồi để học dần — chị vợ Việt nào ở Osaka bổ sung 5-10 từ hay dùng mỗi ngày em note thêm.",

    "thu-hang-13": "Em xin chia sẻ niềm vui nhỏ tuần này mn ơi :)) hôm nay em gọi điện video cho chồng + tự nói được 5 câu tiếng Nhật cơ bản (おはよう / 元気? / 今、勉強してる / 寂しい / 早く会いたい). Chồng em cười xinh khen 'em giỏi quá!' Em cảm thấy có động lực tự học tiếp. 9 tháng qua em đã: thuộc 46 hiragana, 30 katakana, 50 từ vựng, biết viết tự giới thiệu cơ bản. Còn 8 tháng nữa em mục tiêu pass mock N5 + giao tiếp nói được. Em viết để tự ghi nhớ chuyện vui hôm nay, ngày khác lười học có cái nhìn lại, chị nào cùng chuẩn bị bay đọc đến đây em mừng vì biết không phải mình em đang đi con đường này.",
}


def main():
    sheet = open_sheet()
    ws = sheet.worksheet(CONCEPTS_TAB)
    all_ids = ws.col_values(1)
    id_to_row = {cid: idx + 1 for idx, cid in enumerate(all_ids) if cid}

    updates = []

    # 1. engagement_target save → comment
    for cid in SAVE_TO_COMMENT_IDS:
        if cid not in id_to_row:
            continue
        row = id_to_row[cid]
        updates.append({"range": f"L{row}", "values": [["comment"]]})

    # 2. Full final_draft rewrites + char_count
    for cid, new_text in ENDING_REWRITES.items():
        if cid not in id_to_row:
            continue
        row = id_to_row[cid]
        updates.append({"range": f"I{row}:J{row}", "values": [[new_text, len(new_text)]]})

    print(f"Total updates: {len(updates)}")
    print(f"  - engagement_target save→comment: {len(SAVE_TO_COMMENT_IDS)}")
    print(f"  - ending rewrites: {len(ENDING_REWRITES)}")

    # Batch update
    ws.batch_update(updates, value_input_option="USER_ENTERED")
    print("\nDone.")


if __name__ == "__main__":
    main()
