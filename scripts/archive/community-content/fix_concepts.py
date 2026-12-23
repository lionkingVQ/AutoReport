"""Fix các content có lỗi theo feedback Leader MKT (02/05/2026):

1. Tag user @[#X] → bỏ (Mazii Community chưa có @mention)
2. Tiếng Anh internal/marketing → tiếng Việt thuần (giữ thuật ngữ chuyên ngành)
3. List '3 thứ: 1... 2... 3...' câu hỏi → gộp 1-2 câu thoại tự nhiên
4. Logic post phải nhất quán: 1 vấn đề per post

Update sheet: chỉ sửa cột I (final_draft) + J (char_count) cho id matching.
"""
import io
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB


# REWRITES — only id + new final_draft. char_count tự tính.
REWRITES = {
    # === Minh Anh ===
    "minh-anh-07": "Hi ace em vừa làm thêm mock N2 thứ 3 trong tháng kết quả 92/180 nhỉnh hơn lần đầu (78) chút xíu :)) chia sẻ cho ai cùng đợt N2 T7 tham khảo nha. Phân tích nhanh em đang yếu nhất 読解 (33/60) phần đọc kinh tế dài, ngữ pháp cải thiện được 22/30 nhờ chuyển sang Shinkanzen, choukai vẫn 25/60 nghe nhanh là rớt huhu. Plan 6 tuần tới em đè đọc hiểu 1 đề/ngày + chép từ chuyên ngành kinh tế vào bộ thẻ Mazii, choukai nghe-lặp theo 30 phút Asahi News. Ace ngoài kia ai vừa làm mock cùng đợt comment điểm + chỗ yếu xuống đi mn để em xem em đang đứng đâu so với mn :v",

    "minh-anh-08": "Em note lại 30 từ kinh tế N2 em hay gặp khi đọc Nikkei tuần này chia sẻ cho ace cùng ngành Business du học ạ :)) Em group theo cụm cho dễ nhớ, kế toán: 営業利益, 経常利益, 純利益, 売上総利益, 流動資産, 固定資産, 負債, 資本; tài chính: 株主, 配当, 増資, 減資, M&A, 上場 (niêm yết), 公開買付; kinh tế vĩ mô: GDP, インフレ, デフレ, 金融政策, 為替レート, 円安, 円高; doanh nghiệp: 取締役, 役員報酬, 業績, 業界. Em add hết vào bộ thẻ Mazii rồi, ace nào cùng ngành kinh tế quản trị muốn thêm từ thì comment xuống em add vào bộ thẻ chia sẻ lại nha. Ace ngành khác có list từ chuyên ngành cũng comment đi để tụi em học chéo luôn :v",

    "minh-anh-10": "Hi ace em đang viết draft 2 của 研究計画書 cho hồ sơ MEXT 2027 phần phương pháp nghiên cứu em bí quá :(( Em chọn topic so sánh chiến lược marketing của doanh nghiệp khởi nghiệp VN với Nhật trong giai đoạn đầu (em ngành Business). Phần 'lý do chọn đề tài' với 'mục tiêu nghiên cứu' em ok, nhưng đến phần 'phương pháp' em chỉ viết được 'phỏng vấn 10 founder VN + 10 Nhật' xong không biết viết gì thêm, cảm giác trống lủng cũng. Ace đã từng nộp MEXT (master ngành Business hay ngành xã hội nói chung) cho em xin mẫu phần phương pháp với ạ, hoặc chia sẻ kinh nghiệm các giáo sư Nhật thường mong gì ở phần này. Em xin gửi quà tinh thần thật to luôn :v",

    "minh-anh-11": "Còn đúng 180 ngày nữa em thi N2 chính thức + nộp hồ sơ MEXT, hôm nay em ngồi tổng kết 6 tháng vừa rồi vừa thấy được vừa thấy gấp :(( Đã làm: nâng từ N3 mock 78 lên 92, viết xong draft 1 研究計画書, lập 4 bộ thẻ phân loại theo chuyên ngành, học nhóm 3 đứa cùng đợt MEXT đều đặn cuối tuần. Còn phải làm: kéo điểm đọc hiểu 33→45, viết draft 2-3 研究計画書 với feedback của giáo sư VN, mock thêm 4 đề full-time, polish CV tiếng Nhật. Em tự động viên cho mình + cho ai cùng đợt N2 T7 đang đọc bài này — 180 ngày dài hơn anh em nghĩ, mình còn đủ thời gian, miễn không bỏ cuộc giữa chừng nha :)) Ace cùng đợt comment '180' xuống dưới để em thấy không cô đơn",

    "minh-anh-12": "Ace ai nghe-lặp theo (shadowing) choukai N2 hằng ngày cho em xin lịch tập cụ thể với ạ, em yếu choukai nhất (25/60 mãi không lên). Hiện em đang nghe Asahi News 30p sáng + làm bài choukai mock 1 buổi/tuần nhưng cảm giác không vào được. Em đọc bài chia sẻ trên Mazii thấy có người bảo phải lặp theo đến mức tự nói lại được ngữ điệu mới gọi là tập đúng, em thử rồi nhưng nói theo không kịp tốc độ news :(( Có ace nào tập nghe-lặp bằng app Mazii (em thấy có chức năng nghe + lặp lại) chia sẻ giúp em ngày làm bao nhiêu phút, lặp mỗi câu mấy lần, có chấm điểm tự động hay là tự đánh giá tai mình. Em cảm ơn ace huhuu",

    "minh-anh-13": "Em đang đọc cuốn 'Startup Tokyo' của một tác giả Nhật chia sẻ 5 thứ em thấy thú vị về văn hóa khởi nghiệp Tokyo so với HCM ạ :)) 1 là họp Nhật rất dài rất kỹ trước khi quyết định, không như startup VN quyết nhanh trong 5p; 2 là junior thường im lặng 2-3 năm đầu để quan sát, không đề xuất ý kiến — em thấy hơi sốc; 3 là 飲み会 (nhậu sau giờ) là phần nối dài của công việc, vắng = kém hòa nhập; 4 là lương senior eng 8-10 triệu yên/năm nhưng OT không trả thêm; 5 là làm xa nhà ở startup Tokyo còn ít, đa số phải lên văn phòng Shibuya/Roppongi. Em thấy hay vì sắp đi du học ngành Business nên muốn hiểu môi trường thật. Ace nào đang làm startup Tokyo xác nhận/chỉnh giúp em với mn nha :v",

    # === Tuấn Kiên ===
    "tuan-kien-01": "Ace ai đã phỏng vấn senior eng tại Rakuten / Mercari / CyberAgent chia sẻ giúp em quy trình phỏng vấn họ thường dùng với ạ. Em đang ở giai đoạn nâng N4 lên N2 song song apply, mục tiêu cuối 2026 sang Tokyo. Câu em sợ nhất là system design tiếng Nhật — em chuẩn bị được tiếng Anh nhưng JP keigo cộng technical term thì em chưa quen. Có ace nào pass round system design tiếng Nhật cho em xin chút mẹo về cách trả lời cơ bản với, hoặc bộ keigo chuyên IT để em note vào bộ thẻ ôn dần. Em cảm ơn ace nhiều :v",

    "tuan-kien-04": "Ai đã apply 技術・人文知識・国際業務 (visa kỹ sư) năm 2026 cho em hỏi quy trình nộp hiện tại có thay đổi gì so với 2024 không ạ. Em tham khảo bài đăng cũ trên fb thấy người ta nộp qua cty bảo lãnh, COE 1-3 tháng, sau đó nộp visa ở ĐSQ Nhật HN/HCM 5-10 ngày. Em đang băn khoăn về điều kiện chuyên môn — em CS 5 năm nhưng tốt nghiệp ngành Cơ điện tử (không phải CNTT thuần), không biết có vướng phần 'liên quan ngành' không. Ace HR cty Nhật hoặc ai đã sang gần đây chia sẻ giúp em với. Cảm ơn ace nhiều ạ :v",

    "tuan-kien-05": "Em chia sẻ thói quen tự học JP 45 phút commute cho ae IT cùng đi làm full-time ạ :)) Sáng (15p): nghe podcast 'バイリンガルニュース' không sub, tập tai. Trưa nghỉ 30p: 1 video YouTube 'Nihongo no Mori' N2 grammar + note 1 mẫu vào bộ thẻ Mazii. Tối về 30p: ôn lại từ trong bộ thẻ, làm 5 câu mock đọc hiểu trên app. Cuối tuần 2h tập trung làm mock đề full. Em duy trì ~6 tháng nay từ N5 mock 60 lên N4 mock 95, không lên trung tâm 1 buổi nào. Ai đang full-time + commute giống em comment thói quen của mn xuống mình trao đổi với :v",

    # === Thị Hương ===
    # thi-huong-05 LOGIC ISSUE: trộn cô đơn-tại-trung-tâm với lập-group-online-cùng-đoàn → tách
    "thi-huong-05": "Mn ơi em hỏi tế nhị xíu hihi :)) các chị các anh TTS cùng đợt T11/2026 bay đi Nhật có ai cùng đoàn không ạ, mình lập group online làm quen trước cho khi sang Nhật đỡ lạc lõng được không. Em ở Nghệ An sang HN học trung tâm phái cử, lần đầu tiên xa nhà xa bố mẹ, mỗi lần nhớ nhà em lại lo không biết qua bên đó cuối tuần làm gì khi không có người Việt quen biết. Em nghĩ mình tìm được mấy bạn cùng đoàn cùng đợt từ giờ thì sang Nhật đỡ bỡ ngỡ hơn. Ai cùng đợt cuối năm 2026 comment 'em' xuống cho em biết với nha ace huhu :((",

    # thi-huong-08 PEER_VOICE + LIST_3Q
    "thi-huong-08": "Mn ơi em xin nghe câu chuyện thật từ các chị TTS đã đi nông trại 3 năm rồi quay về ạ :)) Em đọc bài fb cũ thấy nhiều chị bảo 6 tháng đầu cô đơn lắm, công việc vất, nhưng cũng có chị bảo tiết kiệm được tiền về quê xây nhà cho mẹ. Em lo nhưng cũng háo hức. Có khi nào các chị sang Nhật mà cảm thấy cô đơn không và các chị đã vượt qua như thế nào ạ, và cuối cùng thì các chị cảm thấy đi 3 năm có đáng không ạ. Em nghe để chuẩn bị tinh thần trước khi bay với ạ huhu",

    # === Lan Phương ===
    "lan-phuong-01": "Hi ace EPA hoặc ace y tế trên cộng đồng, tuần này em note 30 từ 看護用語 hay gặp khi đọc tài liệu chương trình EPA chia sẻ lại cho ace cùng đợt ạ :)) Phân làm 3 nhóm: triệu chứng (主訴, 既往歴, 発熱, 倦怠感, 呼吸困難, 嘔吐, 下痢, 浮腫, 頭痛, 胸痛); thăm khám điều dưỡng (体温測定, 血圧測定, 採血, 静脈注射, 点滴, 経管栄養, 排泄介助, 体位変換, 清拭, 創傷処置); thuốc & quản lý (内服薬, 服薬指導, 副作用, 禁忌, アレルギー, 用法用量, 処方箋, 調剤, 配薬, 与薬). Em đã add bộ thẻ Mazii rồi, ace EPA muốn em chia sẻ link bộ thẻ comment xuống. Ace ngành y tế khác có từ thường dùng add giúp em với :v",

    "lan-phuong-02": "Hi ace, em vừa hoàn tất hồ sơ apply EPA điều dưỡng đợt 2026 chia sẻ lại quy trình chi tiết cho ai đang quan tâm ạ. Bước 1 (T1-T3): nộp hồ sơ + sơ tuyển tại JICWELS VN, yêu cầu cử nhân điều dưỡng + 2 năm kinh nghiệm. Bước 2 (T4-T6): phỏng vấn vòng 2 + khám sức khỏe + matching với BV Nhật. Bước 3 (T7-T12): học tiếng Nhật 1 năm tại VN, mục tiêu N3 trước bay. Bước 4 (T1-T6 năm sau): học 6 tháng tại Nhật + bắt đầu làm tại BV. Sau 3-4 năm thi 看護師 (Kango-shi), pass thì làm điều dưỡng chính thức. Em đang ở giai đoạn ôn N2 song song chuẩn bị bay T1/2027. Ace cùng đợt EPA 2026 comment 'em' xuống mình kết nối nhé :))",

    "lan-phuong-06": "Em chia sẻ kế hoạch ôn 24 tháng EPA của em cho ace cùng đợt tham khảo ạ :)) Tháng 1-6: ôn N3 từ giáo trình EPA + 看護用語 căn bản (mục tiêu N3 chắc trước khi bay). Tháng 7-12: học tại Nhật + làm BV phụ giúp + ôn N2 (target N2 sau 1 năm tại Nhật). Tháng 13-18: pass N2 + chuyên sâu 看護用語 + bắt đầu prep 看護師 quốc gia. Tháng 19-24: ôn 看護師 quốc gia bằng tiếng Nhật full-time, mục tiêu pass đầu lần thi đầu tiên (tỷ lệ pass 看護師 EPA chỉ ~50% nên áp lực lắm :(( ). Em sẽ post update mỗi 3 tháng cho mn cùng đi. Ace EPA cùng đợt comment đang ở giai đoạn nào để mình theo dõi tiến độ chéo :))",

    # lan-phuong-07 TAG_USER → bỏ @[#8 Minh Tú]
    "lan-phuong-07": "Ace cho em hỏi mẹo nhớ Kanji y khoa khó với ạ :(( Em đang vướng mấy chữ 痰, 痺, 痕, 膿 — toàn bộ 病気 đầu, mỗi chữ phần dưới khác nhau xíu mà em đoán không ra nghĩa. Ace nào dịch y tế lâu năm hoặc EPA / điều dưỡng đã học qua giai đoạn này có cách liên tưởng hình ảnh hay câu chuyện nào dễ nhớ không ạ. Em đọc giáo trình mỗi chữ giải thích nguồn gốc Hán nhưng em không thuộc Hán nên đọc xong cũng quên. Em cảm ơn ace nhiều :))",

    "lan-phuong-09": "Hi ace em mới chia lại bộ thẻ Kanji y khoa Mazii cho hợp ôn EPA chia sẻ cách chia cho ace cùng ngành ạ :)) Em chia 4 bộ: 1 bộ Kanji bộ phận cơ thể (頭, 心臓, 肺, 肝臓, 腎臓, 胃, 腸, 骨, 筋肉, 神経 — ~50 thẻ), 2 bộ triệu chứng (発熱, 痛み, 痺れ, 出血... ~80 thẻ), 3 bộ thủ thuật điều dưỡng (採血, 注射, 点滴... ~60 thẻ), 4 bộ thuốc & dược (処方, 副作用, 禁忌... ~70 thẻ). Em ôn xoay 1 bộ/ngày, sáng ôn lại từ cũ tối thêm từ mới. Sau 2 tháng đã thuộc ~100/260 thẻ. Ace EPA hoặc y tế chia bộ thẻ thế nào comment xuống mình so chéo nha :))",

    # === Cô Mai ===
    # co-mai-02 LIST is OK (analytical declarative). But still has "informational" English term — fix.
    "co-mai-02": "Mình phân tích nhanh phần Đọc đề N2 tháng 12/2025 sau khi chấm bài cho ~50 học viên cô :) 3 lỗi chung học viên trượt thường mắc: một là đọc nhanh phần đầu nhưng bỏ qua câu hỏi 'theo tác giả' thường nằm ở đoạn 2-3, không phải kết bài; hai là bài đọc về môi trường + công nghệ tốc độ đọc 280-300 chữ/phút mới đủ, học viên trung tâm thường đọc ~200; ba là câu hỏi 内容一致 (đúng/sai từ bài) bẫy ở chữ phủ định — 'không phải / không thể' học viên đọc lướt rất hay miss. Mẹo ôn 6 tháng tới: mỗi ngày 1 bài 600-800 chữ, gạch chân câu hỏi trước rồi đọc. Ace giáo viên đã chấm bài T12/2025 thấy lỗi nào nữa comment mình bổ sung :)",

    "co-mai-06": "Buddy Mazii — Tuần 3: Mẹo Choukai N3-N2 mình tổng hợp từ kinh nghiệm dạy 9 năm + đề N12/2025. (1) Trước khi nghe, đọc câu hỏi 5-7 giây ghi nhớ từ khóa. Mất bước này = mất 30% điểm. (2) Choukai N3 có 5 dạng, dạng 4 (短い質問への返答) học viên VN hay miss vì âm rút ngắn, ôn riêng dạng này 30 phút/ngày 1 tuần là lên rõ. (3) N2 dạng 4 (即時応答) tương tự, tập bằng cách nghe rồi nói lặp theo 5 lần mỗi câu. (4) Tốc độ choukai thật ~280-310 từ/phút, nghe podcast Asahi News (~330) lặp lại theo là cách ôn 'có lợi'. (5) Lỗi chí mạng: nghe rồi 'dịch sang tiếng Việt' trong đầu — bỏ ngay. Tập phản xạ trực tiếp JP. Ace học viên/giáo viên có mẹo comment thêm cô tổng hợp tuần 4 :)",

    "co-mai-11": "Mẹo đọc N2-N1 mình thấy học viên rất ít được dạy bài bản: đọc lướt + đọc tìm từ khóa. Đọc lướt = đọc nhanh 30 giây để nắm CHỦ ĐỀ + lập trường tác giả. Đọc tìm từ khóa = quét bài tìm từ khóa cụ thể đã có trong câu hỏi. Quy trình mình dạy học viên: (1) Đọc câu hỏi trước, gạch chân từ khóa (tên người, năm, sự vật, từ phủ định). (2) Đọc lướt đoạn 1 + đoạn cuối — 90% ý chính nằm 2 đoạn này. (3) Quét đoạn giữa tìm từ khóa. (4) Đọc kỹ chỉ câu chứa từ khóa + 1 câu trước-sau. Tổng thời gian/bài 600-800 chữ: 4-5 phút thay vì 8-10 phút đọc tuần tự. Học viên cô áp dụng được 3 tuần thường tăng 5-8 điểm phần Đọc. Ace giáo viên cũng dạy cách tương tự comment cách của mn nha :)",

    "co-mai-13": "Ace giáo viên tiếng Nhật ơi, mình post chủ đề mình thấy ace giáo viên cũ và mới chúng ta nên chia sẻ với nhau — soạn giáo án, kho bài tập riêng, kinh nghiệm dạy học viên khó (loại tập trung kém, người lớn tuổi, học sinh cấp 3). Mình bắt đầu trước: kho bài tập grammar N3-N2 mình build qua 9 năm hiện ~400 bài, mình thường chia sẻ trong nhóm giáo viên nhỏ. Nếu ace giáo viên muốn mình export 1 tuần 1 bài lên đây cho cộng đồng, comment 'có' xuống. Hoặc nếu ace có kho riêng chia sẻ lại cho mình mình tổng hợp (ghi credit rõ). Mục tiêu: tạo kho bài tập cộng đồng giúp ace giáo viên trẻ vào nghề bớt vất vả buổi đầu :)",

    "co-mai-18": "Buddy Mazii — Tuần 8: 8 từ thời sự Nhật 2026 mình note từ Asahi/Nikkei tháng vừa rồi cho ace học viên N2-N1 + giáo viên cập nhật. (1) 生成AI — generative AI (xuất hiện ~daily news 2025). (2) リスキリング — re-skilling (khóa học chuyển nghề). (3) サステナビリティ — sustainability. (4) ESG経営 — quản trị ESG. (5) ジェンダー平等 — bình đẳng giới (news chính sách). (6) インバウンド消費 — du lịch inbound (post-COVID). (7) DX (デジタル・トランスフォーメーション) — chuyển đổi số (vẫn nóng 2026). (8) 円安 — yên yếu (kinh tế hằng ngày). Ace giáo viên dạy N2-N1 nên thêm vào kho từ 2026 + cập nhật giáo án. Ace học viên muốn từ chuyên ngành cụ thể nào comment cô làm series riêng :)",

    # === Đức Thắng ===
    "duc-thang-06": "Em note 5 mẫu N2 grammar em hay gặp trong email business + họp ace cùng đang ôn N2 tham khảo ạ. (1) ~に基づき = 'dựa trên' — báo cáo, 'データに基づきご報告いたします'. (2) ~に伴い = 'cùng với' — thay đổi cty, '組織変更に伴い、担当者が変わります'. (3) ~を踏まえ = 'dựa trên (đã cân nhắc)' — báo cáo chính sách. (4) ~に応じて = 'tùy thuộc vào' — đề xuất linh hoạt. (5) ~の上で = 'sau khi (đã làm)' — quy trình formal, 'ご確認の上、ご返信ください'. Mỗi mẫu em note 1 ví dụ thực từ email cty em. Ace cùng làm văn phòng comment mẫu khác hay gặp em note tiếp :v",

    # === Ngọc Anh ===
    "ngoc-anh-02": "Em chia sẻ trick học ngữ pháp N3 qua anime cho ae otaku ngại đọc giáo trình :v Em pick câu nổi tiếng anime + chỉ ra mẫu ngữ pháp + làm clip 60s. Ví dụ tuần này: 'お前はもう死んでいる' (Hokuto no Ken) — mẫu ~ている chỉ trạng thái 'đã chết rồi (vẫn đang ở trạng thái chết)'. Hay 'やってみせる' (Mobile Suit Gundam) — ~てみせる = 'tao sẽ làm cho thấy'. Em đăng IG story format clip cắt anime + caption ngữ pháp, 30 follower otaku VN like nhiệt tình :)) Ae fan anime nào muốn em làm 1 anime yêu thích của mn comment 'em' xuống em làm tuần sau ⊂(◉‿◉)つ",

    # ngoc-anh-05 TAG_USER (tag nhau gặp nhau) + cohort, in-jokes
    "ngoc-anh-05": "Tớ chéo idol nhánh today chia sẻ ae fan Nogizaka46 / Hololive — 5 từ tớ note từ MC blog 齋藤飛鳥 卒コン ngày 5/5 (cả 推し ngân nga 卒業 nỗi buồn). (1) 卒業 (sotsugyo) — đã giới thiệu post trước. (2) 推しメン (oshimen) = thành viên idol nhóm yêu thích. (3) 内輪ネタ (uchiwaneta) = câu đùa nội bộ chỉ fan biết. (4) ガチ恋 (gachikoi) = fan mê thật (một nhóm fan). (5) 神回 đã có. Ai vừa khóc Asuka 卒コン như tớ comment '推し' xuống mn nhau khóc cùng huhu T_T fan Nogi + Hololive ơi cmt xuống làm quen với mn nha ʕ•ᴥ•ʔ",

    "ngoc-anh-07": "Twitter JP tuần này có 3 meme đang trend ae otaku theo Twitter JP nắm để hiểu câu đùa nội bộ Twitter JP nha (´∀｀)♡ (1) 'まじ卍' (maji manji) = 'thật sự là' nhưng bằng emoji 卍 — Gen Z JP siêu casual. (2) 'それな' (sore na) = 'đúng vậy đó' / 'truth' (giống Eng 'true that'). (3) 'ぴえん' (pien) = sad/emotional Gen Z JP — đã viral từ 2020 vẫn dùng 2026. Twitter JP otaku dùng mỗi câu này daily, theo theo theo @ Hololive @ ホロライブ_official học slang nhanh. Ae có meme khác đang trend Twitter JP comment xuống nhau update :v",

    "ngoc-anh-08": "Ae otaku rec giúp em mấy anime N3 friendly với ạ ⊂(´• ω •`)つ em đang ở N4-N5 muốn nâng dần qua anime, không quá khó như Frieren cũng không quá kid như Doraemon. Em đã xem: Bocchi the Rock (N4 ok), Spy x Family (đa nhân vật khó), Komi-san (slow ổn N3). Em đang muốn anime: lời thoại tốc độ vừa, từ vựng đời thường (slice-of-life > shonen action toàn 必殺技), không có tiếng địa phương Kansai mạnh. Ae fan anime senior comment rec 5 anime fit nha em theo danh sách :))",

    # === Minh Tú ===
    "minh-tu-04": "Mình chia sẻ quy trình dịch 1 paper y khoa Nhật → Việt cho ace freelance đang vào nghề tham khảo. Bước 1 (10%): đọc abstract + conclusion để nắm thông điệp chính, KHÔNG dịch ngay. Bước 2 (15%): quét tìm từ chuyên ngành chưa biết, lookup glossary có sẵn, từ mới note vào Trados TM. Bước 3 (50%): dịch tuần tự, ưu tiên dịch theo nghĩa câu KHÔNG dịch theo từng từ — câu Nhật dài thường tách thành 2-3 câu Việt. Bước 4 (15%): đọc soát lại, kiểm tra tính nhất quán thuật ngữ (nhờ Trados QA). Bước 5 (10%): đọc tổng — đọc lại bản Việt một lần để đảm bảo flow tự nhiên + đúng register y khoa. Tổng paper ~3000 từ Nhật ~1.5-2 ngày. Ace dịch y tế comment quy trình của mn hoặc khác biệt nha mình so chéo.",

    "minh-tu-07": "Chia sẻ giá freelance dịch y tế JP-VN cho ace cùng nghề tham khảo (số liệu của mình + 4 đồng nghiệp dịch lâu năm tổng hợp). Junior 1-2 năm: 200-280 yên/từ Nhật (~35-50K VND/từ). Mid 3-5 năm: 280-380 yên/từ. Senior 5+ năm chuyên ngành: 380-500 yên/từ với paper sâu, có thể lên 600 yên/từ với đề cương thử nghiệm lâm sàng (cực niche). Cty trung gian (lo dispatch + thanh toán) lấy 25-35% commission, dịch trực tiếp client mạnh hơn nhưng cần có quan hệ. Khối lượng tốt cho freelance senior: ~1500-2200 từ/ngày. Mình suốt 3 năm gần đây trung bình 25-30 paper/tháng, doanh thu ổn 35-45M/tháng. Ace dịch nói chung (không chỉ y tế) comment giá của mn xuống mn nhau update con số nha.",

    "minh-tu-08": "Buddy Mazii y tế #3 — 20 thuật ngữ 治験 (clinical trial) cho ace dịch / EPA chuyên sâu. (1) 第I相試験 (giai đoạn I), 第II相, 第III相, 第IV相 (sau khi cấp phép). (2) 治験責任医師 (PI — bác sĩ chính), 治験コーディネーター (CRC — điều phối viên). (3) インフォームドコンセント (đồng ý tham gia có thông báo), 同意書. (4) 被験者 (đối tượng tham gia), 治験薬, プラセボ (placebo). (5) 主要評価項目 (chỉ tiêu đánh giá chính), 副次評価項目 (chỉ tiêu phụ). (6) ランダム化 (ngẫu nhiên hóa), 盲検 (mù), 二重盲検 (mù đôi). (7) 有害事象 (biến cố bất lợi), 重篤 (nặng). (8) 治験実施計画書 (đề cương nghiên cứu), 症例報告書 (báo cáo ca bệnh). Clinical trial là mảng dịch khó nhất nhưng giá cao nhất. Ace freelance senior nào đã dịch đề cương clinical trial comment note nha, xây buddy series chuyên sâu mảng này.",

    # === Hoàng Nam ===
    "hoang-nam-01": "Buddy Mazii business #1 — 5 câu hỏi 90% được hỏi khi phỏng vấn cty Nhật cho ace business / IT / kế toán đợt 27-35. (1) 自己紹介を3分でお願いします (3 phút giới thiệu). Mẹo: cấu trúc 'vai trò hiện tại → thành tựu quá khứ → động lực tương lai'. KHÔNG đọc CV. (2) なぜ当社を志望されたのですか (lý do apply). Mẹo: nghiên cứu kỹ giá trị cty + 1 case cụ thể của họ trên Nikkei. (3) これまでの一番の困難は何ですか (khó khăn lớn nhất). Mẹo: kể tình huống → hành động → kết quả + cách giải quyết, KHÔNG nói 'không có'. (4) 弊社で何を成し遂げたいですか (muốn đạt gì tại đây). Mẹo: gắn với kế hoạch kinh doanh của họ 1-3 năm tới. (5) 質問はありますか (có hỏi không). Mẹo: BẮT BUỘC có 2-3 câu hỏi sâu, không hỏi = mất điểm nặng. Ace đã phỏng vấn comment câu hỏi khó khác để mình tổng hợp series 2.",

    "hoang-nam-02": "Mình làm PM remote (làm xa) cho cty SaaS Nhật từ Hà Nội 2 năm chia sẻ thuế thu nhập 2 chiều cho ace cùng làm xa / freelance Nhật quan tâm. Cty mình base Tokyo, mình resident VN. Cấu trúc: cty trả gross JPY chuyển về account Nhật mình mở (Sumishin SBI), tự chuyển VND theo tháng. Thuế Nhật: nguồn thu nhập từ cty Nhật + cư trú ngoài Nhật → bị 20.42% khấu trừ tại nguồn (源泉徴収). Thuế VN: thu nhập đã chịu thuế Nhật → được trừ thuế, KHÔNG bị đánh thuế hai lần (Hiệp định tránh đánh thuế hai lần JP-VN ký từ 1995). Phải khai thuế VN hàng năm với hồ sơ chứng từ khấu trừ từ cty. Mình thuê accountant VN $100/tháng làm hộ. Net về tay ~75% gross. Ace làm xa cty Nhật comment cấu trúc thuế của mn thế nào nha mình so chéo.",

    "hoang-nam-03": "8 từ thời sự business JP 2026 mình note từ Nikkei + Off Topic JP podcast cho ace làm cty Nhật cập nhật. (1) 生成AI (seisei AI — generative AI) — đã chuyển từ buzz sang phổ biến hằng ngày. (2) リスキリング (re-skilling) — chính sách chính phủ thúc đẩy 2025-2030. (3) サステナビリティ + ESG経営 — quản trị bền vững, mỗi cty top phải có report. (4) 人的資本経営 (jin-teki shihon keiei — quản trị vốn con người) — Nikkei dùng nhiều cuối 2025. (5) DX (デジタル・トランスフォーメーション) — vẫn nóng, đặc biệt SME. (6) インバウンド消費 — du lịch inbound bùng nổ. (7) 円安 — yên yếu vẫn topic kinh tế hằng ngày. (8) ジェンダー平等 — chính sách bình đẳng giới. Ace làm cty Nhật cập nhật vào kho từ ngay. Mình post deep dive 1 từ/tuần nếu có 5 ace muốn — comment 'có' xuống.",

    "hoang-nam-04": "Góc nhìn về văn hóa họp + ra quyết định cty Nhật cho ace đang apply. Khác biệt cốt lõi với startup Mỹ/EU: cty Nhật có 根回し (nemawashi — ngầm đồng thuận trước họp). Quy trình thực tế: 1 ý tưởng → trao đổi 1-1 với mỗi bên liên quan → đồng thuận → mới đưa vào họp chính. Họp chính chỉ là CONFIRM, KHÔNG phải debate. Ace từ Mỹ/EU thường shock vì họp Mỹ debate gắt + decide tại bàn, họp Nhật như 'kịch'. Mẹo cho ace mới sang: KHÔNG bỏ qua nemawashi — trao đổi với mỗi bên trước. Hỏi 'お忙しいところ恐れ入りますが、ちょっとご相談したいことがあるのですが' qua Teams chat 1-1. Mình mất 6 tháng đầu mới hiểu rule này, sau đó việc trôi mượt hơn rất nhiều. Ace làm xa / sang cty Nhật comment nemawashi của mn ra sao nha.",

    "hoang-nam-05": "Buddy Mazii business #2 — 5 mẫu email keigo cao cấp cho ace làm cty Nhật cấp senior (PM, Lead, Sales với khách hàng Nhật). (1) Mở email với khách hàng cấp cao: '平素より大変お世話になっております。[Cty]の[Tên]でございます。' KHÁC '[Tên]です' của junior. (2) Đính kèm tài liệu: 'お手数ではございますが、添付資料をご査収のほど、よろしくお願い申し上げます'. (3) Báo deadline trễ: 'ご報告が遅くなり、誠に申し訳ございません. 進捗状況は以下のとおりでございます'. (4) Đề xuất họp: 'お打ち合わせのお時間を頂戴できればと存じますが、ご都合いかがでしょうか'. (5) Đóng email: 'ご多忙のところ恐縮ですが、何卒よろしくお願い申し上げます'. Mỗi mẫu mình note + biến thể ngắn cho 同僚 trong reply. Ace senior comment mẫu khác hay dùng chia sẻ cộng đồng.",

    "hoang-nam-06": "5 mẫu N1 grammar đặc biệt phổ biến trong news business JP 2026. (1) ~を皮切りに = 'mở đầu bằng', news IPO + sự kiện ra mắt. 'Anycolor社のIPOを皮切りに、VTuber業界の上場ラッシュが続いた'. (2) ~を余儀なくされる = 'buộc phải', news khủng hoảng. '円安により事業計画の見直しを余儀なくされた'. (3) ~を踏まえ = 'dựa trên', báo cáo chính sách. '新法を踏まえ、コンプライアンス体制を強化'. (4) ~に他ならない = 'không gì khác ngoài', nhấn mạnh. 'これは経営陣の判断ミスに他ならない'. (5) ~とあって = 'do là X nên', news bối cảnh. '春闘とあって、各社労組が賃上げを要求'. Ace làm cty Nhật đọc Nikkei daily nên thuộc 5 mẫu này — mỗi tuần ít nhất gặp 3-4 lần. Comment mẫu khác hay gặp chia sẻ series tới.",

    "hoang-nam-07": "Góc nhìn cross-cultural PM SaaS Nhật-VN từ 2 năm làm xa — cho ace IT làm cty Nhật tham khảo. Khác biệt phong cách work: (1) Nhật document EXTREMELY chi tiết — spec 1 feature 30-50 trang trước code, JS startup chỉ 3-5 trang. (2) Decision Nhật chậm hơn 2-3 lần (do nemawashi) nhưng implement nhanh hơn 1.5x do mọi người đã đồng thuận. (3) Engineer Nhật ít push back trong họp nhưng pushback offline (Slack DM, 飲み会). Mẹo cho PM VN làm với team JP: TĂNG document, KHÔNG SHORTCUT. Có 1-1 mỗi tuần với engineer JP để bắt pushback offline. Lead retro 2 tuần/lần với template JP-friendly (Keep / Problem / Try thay vì Liked / Lacked / Learned). Sau 2 năm áp dụng team velocity ổn, đánh giá engineer 8.5/10. Ace PM IT VN làm với cty Nhật comment trải nghiệm của mn nha.",

    "hoang-nam-08": "Buddy Mazii business #3 — duy trì phản xạ N1 sau 2 năm về VN. Vấn đề mình thấy ở đợt 27-35 đã sang Nhật, sau về VN 1-2 năm thì keigo + business JP rỉ rất nhanh. Cách mình duy trì: (1) Nikkei Subscription daily — đọc 30 phút sáng cà phê, lướt headlines + đọc kỹ 2 article ngành SaaS/PM. (2) Off Topic JP podcast 30 phút commute. (3) 1-1 với colleague Nhật weekly — thực tế giữ business JP nhất, không thay được. (4) Mỗi tháng 1 buổi nomikai online (90 phút Zoom với 3-5 colleague Nhật + 1 chai bia mỗi bên) — giữ JP thân mật + quan hệ. (5) JLPT — không thi nhưng làm 1 mock N1 mỗi quý tự kiểm tra. Ace 27-35 đã từng sang Nhật comment cách giữ business JP của mn xuống tổng hợp series.",

    "hoang-nam-09": "Phân biệt 2 thế giới làm việc Nhật cho ace cân nhắc apply: 大手 (truyền thống) vs スタートアップ. 大手 (Toyota, Sony, Mitsubishi...): salary cố định cao 700-900万 entry senior, OT trả thật, lifetime employment, lên cấp chậm 5-10 năm/level, keigo formal, bắt buộc 飲み会, work-life balance phụ thuộc bộ phận. スタートアップ Tokyo (Mercari, Smart HR, Yappli, LayerX...): salary base 600-800 + stock option tiềm năng 1-3x, OT ngầm thường có, lên cấp 1-3 năm/level, keigo casual (お疲れ様 + さん nhưng skip '様'), 飲み会 ít hơn, làm xa nhà 2-3 ngày/tuần. Đợt 27-35 mình thấy: lifestyle hiện đại + linh hoạt → startup; sự nghiệp dự đoán được + an toàn → 大手. Mình về VN làm xa cty SaaS startup → fit hơn nhiều. Ace nào đang phân vân comment ngành + đợt mình input thêm.",

    "hoang-nam-10": "Buddy Mazii business #4 — Nguồn news JP chọn lọc cho ace làm cty Nhật 27-35 cập nhật mà không tốn 2-3h/ngày. (1) 日経電子版 (Nikkei Digital — paid 4,277 yên/tháng) — chuẩn vàng cho business news Nhật. Mẹo: chỉ đọc Top Stories + 1 ngành theo dõi. (2) NHK ビジネス (free) — tổng quan tốt, ngắn gọn 5-7 phút clip. (3) Off Topic JP podcast (free) — 2 host Tokyo bàn luận tech / startup tuần. (4) NewsPicks JP (paid) — cộng đồng + chọn lọc, comment hỗ trợ tiếng Việt. (5) MoneyForward Magazine (free) — kiến thức tài chính + case kinh doanh. Bộ mình dùng: Nikkei sáng (30p) + Off Topic commute (30p) + NewsPicks tối lướt nhanh (15p). Total 75p/ngày, đủ cập nhật phổ biến + 1 ngành sâu. Ace làm cty Nhật comment nguồn khác recommend tổng hợp series.",

    # === Thu Hằng ===
    # thu-hang-03 LIST_3Q
    "thu-hang-03": "Mn ơi em hỏi ạ :(( em sang Osaka tháng 9 việc đầu tiên là mở tài khoản ngân hàng + đăng ký sim + đăng ký 住民登録 ku-yakusho. Em đọc fb thấy nhiều chị bảo phải tự đi 1 mình vì chồng đi lab — em sợ vì em không biết tiếng Nhật. Có chị vợ Việt nào ở Osaka rồi chia sẻ giúp em tuần đầu sang nên đi đâu mở ngân hàng + đăng ký sim cho dễ với người mới biết hiragana cơ bản, có nơi nào nói được tiếng Anh hoặc tiếng Việt không ạ. Em chuẩn bị từ giờ cho đỡ panic ngày sang :))",

    "thu-hang-04": "Em xin tâm sự mn ơi :(( em ở SG, chồng đã sang Osaka từ 4 tháng trước, em đang đếm từng ngày mong gặp lại. Tự học tiếng Nhật một mình ở phòng trọ tối nào cũng buồn, không có ai động viên, lúc bí ngữ pháp không biết hỏi ai. Bố mẹ em ở quê không hiểu sao em đang ngon nghề khách sạn lại nghỉ để học JP đi đoàn tụ. Có chị nào cũng đã trải qua giai đoạn trước khi bay cô đơn này không ạ huhu, chị đã làm gì để vượt qua ạ. Em cần peer support thật sự, không phải lời khuyên kiểu 'cố lên' chung chung T_T",

    "thu-hang-08": "Em chia sẻ quy trình visa đoàn tụ vợ-chồng (家族滞在 visa) cập nhật T5/2026 cho ace cùng đang chuẩn bị bay ạ. Bước 1: chồng em ở Osaka nộp 在留資格認定証明書 (COE) tại Nyukan Osaka — yêu cầu giấy đăng ký kết hôn dịch công chứng + bằng chứng tài chính chồng (lương + scholarship). Mất ~1-3 tháng. Bước 2: chồng em gửi COE bản gốc về VN cho em (DHL ~1 tuần). Bước 3: em mang COE + hộ chiếu + form đến ĐSQ Nhật HCM, mất 5-10 ngày. Bước 4: nhận visa, book vé, bay. Tổng từ lúc nộp COE đến lúc bay ~3-5 tháng. Em đang ở bước 2 chờ COE. Ace nào cùng quy trình comment đang ở bước nào mn nhau update nha :))",

    "thu-hang-12": "Em note 30 từ đời thường em nghĩ phải biết khi sang Osaka chia sẻ cho chị nào cùng đang chuẩn bị bay ạ :)) Gia đình: 主人 (chồng), 妻 (vợ), 家族, 両親, 子供. Đi chợ: スーパー, 八百屋 (rau), 肉屋, 魚屋, パン屋. Đồ ăn: ご飯, パン, 野菜, 肉, 魚, 牛乳, 卵, りんご. Ku-yakusho: 役所, 住民票, 在留カード, マイナンバー. Khẩn cấp: 警察, 病院, 薬局, 救急車. Cảm xúc: 元気, 疲れた, 嬉しい, 寂しい, 大丈夫. Em add bộ thẻ Mazii rồi, chị vợ Việt comment thêm 5-10 từ hay dùng mỗi ngày em update list :))",

    "thu-hang-13": "Em xin chia sẻ niềm vui nhỏ tuần này mn ơi :)) hôm nay em gọi điện video cho chồng + tự nói được 5 câu tiếng Nhật cơ bản (おはよう / 元気? / 今、勉強してる / 寂しい / 早く会いたい). Chồng em cười xinh khen 'em giỏi quá!' Em cảm thấy có động lực tự học tiếp. 9 tháng qua em đã: thuộc 46 hiragana, 30 katakana, 50 từ vựng, biết viết tự giới thiệu cơ bản. Còn 8 tháng nữa em mục tiêu pass mock N5 + giao tiếp nói được. Chị nào cùng đang chuẩn bị bay đang lười học comment 'em' xuống mn nhau peer support nha, em cũng có lúc lười lắm chỉ là hôm nay được khen nên hứng :v",
}


def main():
    sheet = open_sheet()
    ws = sheet.worksheet(CONCEPTS_TAB)

    # Get all id col + row map
    all_ids = ws.col_values(1)  # col A
    id_to_row = {cid: idx + 1 for idx, cid in enumerate(all_ids) if cid}

    print(f"Total rewrites: {len(REWRITES)}")
    updated = 0
    skipped = 0

    # Batch updates for efficiency
    updates = []
    for cid, new_text in REWRITES.items():
        if cid not in id_to_row:
            print(f"  [skip] {cid} not in sheet")
            skipped += 1
            continue
        row_num = id_to_row[cid]
        # Update I (final_draft) + J (char_count)
        updates.append({
            "range": f"I{row_num}:J{row_num}",
            "values": [[new_text, len(new_text)]],
        })

    if not updates:
        print("Nothing to update.")
        return

    # Batch update via single API call
    ws.batch_update(updates, value_input_option="USER_ENTERED")
    updated = len(updates)

    print(f"\nDone. Updated {updated} concepts. Skipped {skipped}.")
    print(f"View: https://docs.google.com/spreadsheets/d/{ws.spreadsheet.id}/edit#gid={ws.id}")


if __name__ == "__main__":
    main()
