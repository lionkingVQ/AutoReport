# -*- coding: utf-8 -*-
"""
Batches 16-20: 25 posts to complete 100 total
Personas: Cô Mai (ID 7), Minh Anh (ID 9), mix batches (various)
"""
import sys
sys.path.insert(0, r'd:\mazii-strategy\scripts')
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from community_batch_writer import make_row, write_batch

# ── BATCH 16: Cô Mai (Persona 7 – giáo viên tiếng Nhật tự do, seq 19-23) ──
batch16 = [
    make_row(
        id_='co-mai-19',
        persona_id='7',
        persona_name='Cô Mai',
        cohort='day-tieng-nhat',
        pillar='Life in JP',
        topic_id='LJ-08',
        concept_name='student-motivation-types',
        sequence=19,
        community_topic='Học Tiếng Nhật',
        post_title='Các kiểu học viên và cách tiếp cận khác nhau',
        post_title_v2='Dạy được 8 năm, mình phân loại được 4 kiểu học viên và cách dạy khác nhau — ai làm giáo viên thử đọc xem có đúng không',
        final_draft_v2=(
            "Sau 8 năm dạy tiếng Nhật tự do, mình phân được 4 kiểu học viên:\n\n"
            "**1. Kiểu mục tiêu rõ** (JLPT, đi Nhật cụ thể năm X): học đều, tiến nhanh, nhưng dễ bỏ ngay sau khi đạt mục tiêu. "
            "Cách dạy: tie mọi bài học vào mục tiêu đó, không lan man.\n\n"
            "**2. Kiểu thích văn hóa** (anime, manga, J-pop): motivation cao lúc đầu, giảm mạnh khi gặp ngữ pháp phức tạp. "
            "Cách dạy: feed content họ thích vào bài học thật sớm, đừng chờ họ 'đủ trình'.\n\n"
            "**3. Kiểu sợ sai** (hay xin lỗi, hỏi rất ít): tiến chậm nhưng chắc, điểm thi thường cao hơn khả năng nói. "
            "Cách dạy: tạo môi trường sai được, celebrate mistake.\n\n"
            "**4. Kiểu tự học song song** (mình dạy nhưng họ cũng đang dùng app/YouTube): khó nhất. "
            "Cách dạy: không cạnh tranh với app, làm những gì app không làm được — nghe ngóng tâm lý, correct output thật, role-play scenario.\n\n"
            "Các thầy cô trong này dạy nhóm nào nhiều nhất ạ? "
            "Mình đang gặp nhiều kiểu 4 gần đây — cảm giác học viên biết nhiều hơn nhưng nói được ít hơn T_T"
        )
    ),
    make_row(
        id_='co-mai-20',
        persona_id='7',
        persona_name='Cô Mai',
        cohort='day-tieng-nhat',
        pillar='JLPT Pre',
        topic_id='JP-12',
        concept_name='n3-grammar-common-mistakes',
        sequence=20,
        community_topic='Học Tiếng Nhật',
        post_title='Lỗi ngữ pháp N3 học viên hay mắc',
        post_title_v2='5 lỗi ngữ pháp N3 học viên mình hay gặp nhất — ai đang ôn N3 check xem có mắc không',
        final_draft_v2=(
            "Dạy N3 mấy năm, đây là 5 lỗi mình chấm đỏ nhiều nhất:\n\n"
            "**1. Nhầm ～ている vs ～てある**\n"
            "「窓が開いている」vs「窓が開けてある」— học viên dùng interchangeable. "
            "いる = trạng thái tự nhiên hoặc do ai đó (không quan trọng ai). "
            "ある = ai đó cố ý làm và kết quả còn đó.\n\n"
            "**2. ～ようとする vs ～ようにする**\n"
            "Cái đầu = cố gắng làm (hành động một lần). "
            "Cái sau = làm quen để thành thói quen. Học viên dùng lẫn cả hai.\n\n"
            "**3. ～ため vs ～ので nhân quả**\n"
            "ため thiên về lý do formal/written/negative outcome. "
            "ので nhân quả neutral. Dùng ため cho câu tốt thường nghe cứng.\n\n"
            "**4. ～だけ vs ～しか**\n"
            "しか phải đi với negative verb (しか〜ない). "
            "だけ đi được với cả positive/negative. Lỗi: 「三人しかいます」 → sai.\n\n"
            "**5. Question word + でも vs Question word + か**\n"
            "「何でもいい」(bất kỳ cái gì cũng OK) vs「何かいい？」(có cái gì tốt không?). "
            "Học viên hay dùng でも trong câu hỏi tự nhiên.\n\n"
            "Ai đang học N3 có mắc cái nào không ạ? "
            "Nếu còn lỗi nào hay gặp mà không nằm trong list, share xuống mình note lại nhé."
        )
    ),
    make_row(
        id_='co-mai-21',
        persona_id='7',
        persona_name='Cô Mai',
        cohort='day-tieng-nhat',
        pillar='Motivation',
        topic_id='MO-07',
        concept_name='why-students-quit',
        sequence=21,
        community_topic='Góc Chia Sẻ',
        post_title='Lý do học viên bỏ học tiếng Nhật',
        post_title_v2='8 năm dạy tiếng Nhật, mình thấy học viên bỏ vì 3 lý do này — không phải vì bận hay vì khó',
        final_draft_v2=(
            "Học viên hay nói bỏ học vì 'bận' hoặc vì 'khó quá'. Nhưng sau 8 năm mình thấy thật ra là 3 lý do này:\n\n"
            "**1. Mất connection giữa việc học và mục tiêu ban đầu**\n"
            "Người ta bắt đầu học vì muốn nói chuyện được với đồng nghiệp Nhật, xem anime không sub, "
            "hoặc thi N3 để apply job. "
            "Nhưng sau 2-3 tháng bài học không kết nối trực tiếp với cái đó → motivation bay mất.\n\n"
            "**2. Không thấy tiến bộ**\n"
            "Tiếng Nhật tiến triển chậm ở phase đầu, rồi có những bước nhảy đột ngột. "
            "Nếu không có ai point out 'em đã làm được X rồi, hồi đầu em không làm được' → "
            "họ cảm giác mãi không tiến.\n\n"
            "**3. Lớp học là nơi duy nhất tiếp xúc tiếng Nhật**\n"
            "2-3 tiếng/tuần không đủ. "
            "Người tiến nhanh là người có tiếng Nhật len lỏi vào cuộc sống hằng ngày — "
            "app, nhạc, series, group chat. "
            "Người chỉ học trong lớp thường dừng sau vài tháng.\n\n"
            "Nếu đang học mà thấy chán: thử check lại xem mình mất điểm nào trong 3 cái này.\n\n"
            "Ai trong này đang học có gặp cái nào không ạ?"
        )
    ),
    make_row(
        id_='co-mai-22',
        persona_id='7',
        persona_name='Cô Mai',
        cohort='day-tieng-nhat',
        pillar='JLPT Pre',
        topic_id='JP-13',
        concept_name='kanji-teaching-method',
        sequence=22,
        community_topic='Học Tiếng Nhật',
        post_title='Cách dạy Kanji hiệu quả cho người lớn',
        post_title_v2='Cách mình dạy Kanji cho học viên người lớn — không phải nhớ nét, không phải viết đi viết lại',
        final_draft_v2=(
            "Cách mình dạy Kanji cho học viên người lớn:\n\n"
            "**Không học Kanji theo nét, học theo ý nghĩa + nhóm**\n\n"
            "Ví dụ: 木 (cây) + 木 = 林 (rừng nhỏ) → 木+木+木 = 森 (rừng lớn)\n"
            "Một lần thấy logic này, học viên nhớ 3 kanji trong 30 giây.\n\n"
            "**Không viết nhiều, đọc nhiều hơn**\n"
            "Người lớn đi làm không cần viết tay. "
            "Cần nhận diện nhanh khi đọc menu, bảng hiệu, email công việc. "
            "Luyện recognition trước, production sau.\n\n"
            "**Anchor vào context thực tế ngay**\n"
            "Người muốn đi Nhật làm: học kanji biển báo giao thông, siêu thị, bệnh viện trước.\n"
            "Người chuẩn bị JLPT: học theo frequency list của đề thi.\n"
            "Dạy theo mục tiêu, không dạy theo thứ tự sách.\n\n"
            "**Dùng sổ tay Mazii để anchor nghĩa**\n"
            "Khi gặp kanji mới, mình cho học viên save vào sổ tay kèm 1-2 ví dụ context thực tế. "
            "Xem lại sổ tay mỗi tuần 10 phút — nhớ lâu hơn nhiều so với viết đi viết lại.\n\n"
            "Ai đang dạy tiếng Nhật có method khác không ạ, share xuống mình học thêm nhé."
        )
    ),
    make_row(
        id_='co-mai-23',
        persona_id='7',
        persona_name='Cô Mai',
        cohort='day-tieng-nhat',
        pillar='Off-topic',
        topic_id='OT-04',
        concept_name='freelance-teacher-reality',
        sequence=23,
        community_topic='Góc Chia Sẻ',
        post_title='Thực tế làm giáo viên tiếng Nhật tự do',
        post_title_v2='Thực tế làm giáo viên tiếng Nhật tự do sau 8 năm — ai đang nghĩ đến hướng này đọc trước khi quyết định',
        final_draft_v2=(
            "Ai đang nghĩ đến việc dạy tiếng Nhật tự do, mình share thực tế sau 8 năm:\n\n"
            "**Thu nhập:** dao động nhiều. Tháng đông học viên được, tháng mất học viên thì căng. "
            "Mình mất gần 2 năm để ổn định được lịch và không phụ thuộc vào 1-2 học viên dài hạn. "
            "Giờ ổn hơn nhưng vẫn không cố định như đi làm công ty.\n\n"
            "**Phát triển chuyên môn:** khó hơn đi làm ở trường/trung tâm. "
            "Không có đồng nghiệp để học từ, không có feedback từ quản lý. "
            "Mình phải tự tìm community, đọc thêm, dự workshop tự bỏ tiền túi.\n\n"
            "**Điều tốt:** lịch linh hoạt, tự chọn học viên, không bị ép teaching style. "
            "Và khi thấy học viên tiến rõ rệt, cảm giác đó khác hẳn khi dạy theo chương trình cứng.\n\n"
            "**Điều ít ai nói:** quản lý admin (lịch, invoice, follow-up học viên nghỉ) "
            "chiếm khoảng 20-30% thời gian làm việc. Không phải chỉ ngồi dạy.\n\n"
            "Ai đang trong community này dạy tiếng Nhật tự do không ạ? "
            "Share kinh nghiệm thêm đi, mình đang tìm người để exchange idea."
        )
    ),
]

# ── BATCH 17: Minh Anh (Persona 9 – MEXT scholarship candidate, seq 14-18) ──
batch17 = [
    make_row(
        id_='minh-anh-14',
        persona_id='9',
        persona_name='Minh Anh',
        cohort='hoc-bong-mext',
        pillar='Life in JP',
        topic_id='LJ-12',
        concept_name='mext-interview-prep',
        sequence=14,
        community_topic='Du Học Nhật Bản',
        post_title='Chuẩn bị phỏng vấn MEXT',
        post_title_v2='Phỏng vấn MEXT tháng sau — mình đang chuẩn bị thế này, ai đã qua rồi check giúp với',
        final_draft_v2=(
            "Phỏng vấn MEXT vòng Embassy tháng sau, mình đang chuẩn bị:\n\n"
            "**Research Plan:**\n"
            "- Đọc kỹ paper của 3 giáo sư ở lab mình muốn apply\n"
            "- Tóm tắt được 2-3 contribution chính của từng người\n"
            "- Chuẩn bị câu hỏi thực sự về research direction (không phải hỏi cho có)\n\n"
            "**Câu hỏi mình đang chuẩn bị:**\n"
            "- Tại sao Nhật, không phải EU/US?\n"
            "- Research plan của mình kết nối với lab như thế nào?\n"
            "- Sau học xong về VN làm gì?\n"
            "- Tiếng Nhật hiện tại ở đâu, plan improve thế nào?\n\n"
            "**Cái mình chưa chắc:**\n"
            "Nếu giáo sư hỏi về technical details trong paper của họ mà mình chưa đọc hết — "
            "answer thật hay try to cover?\n\n"
            "Ai đã qua phỏng vấn MEXT Embassy rồi — họ focus vào phần nào nhiều nhất ạ? "
            "Research plan hay personal motivation? "
            "Cần chuẩn bị gì mà mình đang miss không?"
        )
    ),
    make_row(
        id_='minh-anh-15',
        persona_id='9',
        persona_name='Minh Anh',
        cohort='hoc-bong-mext',
        pillar='JLPT Pre',
        topic_id='JP-14',
        concept_name='academic-japanese-n1-prep',
        sequence=15,
        community_topic='Học Tiếng Nhật',
        post_title='Ôn tiếng Nhật học thuật cho MEXT',
        post_title_v2='Ôn tiếng Nhật học thuật cho MEXT interview — mình đang làm gì với 1 tháng còn lại',
        final_draft_v2=(
            "MEXT yêu cầu Japanese proficiency, phỏng vấn tháng sau. N2 là threshold nhưng mình đang cố push lên gần N1 academic style.\n\n"
            "Những gì mình đang làm:\n\n"
            "**1. Đọc abstract paper tiếng Nhật mỗi ngày**\n"
            "Lấy paper từ CiNii (cơ sở dữ liệu học thuật Nhật), "
            "chọn chuyên ngành gần với research của mình, đọc abstract + introduction. "
            "Mục tiêu: quen với academic sentence structure và từ vựng domain.\n\n"
            "**2. Vocabulary academic hay gặp trong phỏng vấn học thuật**\n"
            "研究目的 (mục tiêu nghiên cứu), 研究方法 (phương pháp), 先行研究 (nghiên cứu trước đó), "
            "課題 (vấn đề/thách thức), 考察 (phân tích/xem xét), 結論 (kết luận).\n"
            "Mình lưu vào sổ tay Mazii theo thematic group thay vì theo alphabet.\n\n"
            "**3. Shadowing học thuật**\n"
            "TED talks tiếng Nhật + NHK documentary. "
            "Không phải nghe chung chung — shadowing câu có structure 「〜という点で、〜と考えられる」, "
            "「〜にもかかわらず」, v.v.\n\n"
            "Ai đang ôn N1 academic hoặc đã trải qua phỏng vấn Nhật học thuật — "
            "phần nào quan trọng nhất cần focus ạ?"
        )
    ),
    make_row(
        id_='minh-anh-16',
        persona_id='9',
        persona_name='Minh Anh',
        cohort='hoc-bong-mext',
        pillar='Motivation',
        topic_id='MO-08',
        concept_name='mext-rejection-fear',
        sequence=16,
        community_topic='Góc Chia Sẻ',
        post_title='Lo sợ trượt MEXT sau 2 năm chuẩn bị',
        post_title_v2='2 năm chuẩn bị MEXT, tháng sau phỏng vấn — bây giờ mới thực sự sợ',
        final_draft_v2=(
            "Hôm nay mình muốn honest một chút.\n\n"
            "2 năm rồi mình chuẩn bị MEXT. GPA dốc sức lên. N2 thi xong. "
            "Research plan viết đi viết lại. Email professor. "
            "Tháng sau là phỏng vấn Embassy — bước cuối.\n\n"
            "Và bây giờ mình sợ thật sự.\n\n"
            "Không phải sợ không đủ điều kiện. Mà sợ kiểu: "
            "mình đã đặt rất nhiều kỳ vọng vào hướng này. "
            "Gia đình biết. Bạn bè biết. Giáo sư ở trường biết.\n\n"
            "Nếu trượt, mình sẽ... làm gì tiếp theo?\n\n"
            "Mình chưa có plan B rõ ràng. "
            "Và cái đó làm mình lo hơn bản thân kỳ thi.\n\n"
            "Ai trong đây đã từng apply học bổng mà trượt rồi đứng dậy không ạ? "
            "Không cần happy ending. Chỉ muốn biết giai đoạn sau cảm giác như thế nào "
            "và người ta navigate tiếp ra sao."
        )
    ),
    make_row(
        id_='minh-anh-17',
        persona_id='9',
        persona_name='Minh Anh',
        cohort='hoc-bong-mext',
        pillar='Life in JP',
        topic_id='LJ-13',
        concept_name='lab-life-research-student',
        sequence=17,
        community_topic='Du Học Nhật Bản',
        post_title='Cuộc sống research student ở Nhật thực tế',
        post_title_v2='Thực tế cuộc sống research student ở Nhật — những gì mình research được trước khi đi',
        final_draft_v2=(
            "Mình đang research về cuộc sống research student ở Nhật trước khi chính thức apply. "
            "Tổng hợp lại những gì mình tìm hiểu được:\n\n"
            "**Lịch học:**\n"
            "Research student (研究生) thường không có lịch cố định như undergrad. "
            "Phần lớn thời gian ở lab, self-directed. "
            "Một số lab có seminar hằng tuần + lab meeting, một số rất tự do.\n\n"
            "**Quan hệ với giáo sư:**\n"
            "Đây là yếu tố quan trọng nhất. "
            "Giáo sư Nhật thường không proactive giải thích kỳ vọng. "
            "Phải tự đọc hiểu từ behavior của họ và hỏi thẳng khi cần.\n\n"
            "**Chi phí sống:**\n"
            "Tokyo ¥80,000–100,000/tháng (nhà trọ + ăn + đi lại). "
            "Osaka/Nagoya rẻ hơn ~20-30%. "
            "MEXT stipend khoảng ¥143,000/tháng — đủ sống nếu không chi tiêu lớn.\n\n"
            "**Cô đơn ban đầu:**\n"
            "Nhiều review nói 3-6 tháng đầu khó nhất. "
            "Lab buddy quan trọng hơn là tưởng.\n\n"
            "Ai đang hoặc đã từng là research student ở Nhật — "
            "mình đang research đúng hướng không ạ? "
            "Có gì quan trọng mình đang miss không?"
        )
    ),
    make_row(
        id_='minh-anh-18',
        persona_id='9',
        persona_name='Minh Anh',
        cohort='hoc-bong-mext',
        pillar='Life in JP',
        topic_id='LJ-14',
        concept_name='mext-passed-next-steps',
        sequence=18,
        community_topic='Du Học Nhật Bản',
        post_title='Đậu MEXT — bước tiếp theo',
        post_title_v2='Đậu MEXT Embassy rồi — không ngủ được đêm qua, và cũng không biết phải làm gì tiếp',
        final_draft_v2=(
            "Kết quả phỏng vấn Embassy vừa ra. Mình đậu.\n\n"
            "Mình ngồi nhìn email 10 phút không làm được gì.\n\n"
            "2 năm chuẩn bị. Mấy tháng trước mình post ở đây về nỗi sợ trượt. "
            "Và bây giờ nó thật rồi.\n\n"
            "Chưa cảm thấy vui kiểu mình tưởng sẽ vui. "
            "Chỉ đang ngồi nhìn màn hình và nghĩ: okay, giờ thì sao?\n\n"
            "Còn rất nhiều việc phía trước:\n"
            "- Xác nhận placement với MEXT\n"
            "- Confirm lab với professor\n"
            "- Visa, health check\n"
            "- Sắp xếp chỗ ở (ký túc xá hay ngoài)\n"
            "- Notify trường mình đang học ở VN\n\n"
            "Ai đã qua giai đoạn này — sau khi confirm MEXT, "
            "việc gì quan trọng cần làm sớm nhất? "
            "Và có gì mình nên setup trước khi sang không ạ?\n\n"
            "Cảm ơn community đã đồng hành với mình trong giai đoạn này :)"
        )
    ),
]

# ── BATCH 18: Thanh Huyền seq 6-8 + Quốc Hùng seq 6-8 ──
batch18 = [
    make_row(
        id_='thanh-huyen-06',
        persona_id='5',
        persona_name='Thanh Huyền',
        cohort='me-bim-hoc-nhat',
        pillar='Life in JP',
        topic_id='LJ-15',
        concept_name='japanese-nursery-vocab',
        sequence=6,
        community_topic='Học Tiếng Nhật',
        post_title='Từ vựng tiếng Nhật liên quan đến chăm con',
        post_title_v2='Từ vựng tiếng Nhật liên quan đến chăm con nhỏ — mình học qua thực tế sinh hoạt hàng ngày',
        final_draft_v2=(
            "Mình học tiếng Nhật theo cách buồn cười: dịch ngược từ những thứ mình đang làm mỗi ngày khi chăm con.\n\n"
            "Từ vựng chăm trẻ nhỏ hay dùng:\n\n"
            "おむつ (omutsu) — tã\n"
            "授乳 (junyuu) — cho bú\n"
            "離乳食 (rinyuushoku) — thức ăn dặm\n"
            "夜泣き (yorunaki) — khóc đêm\n"
            "昼寝 (hirune) — ngủ trưa\n"
            "おんぶ (onbu) — cõng con\n"
            "抱っこ (dakko) — bế con\n"
            "おむつ替え (omutsu gae) — thay tã\n\n"
            "Mình dùng Mazii để tra và save vào sổ tay theo nhóm chủ đề. "
            "Khi học kiểu này nó dính hơn nhiều vì brain gắn từ với hành động thật.\n\n"
            "Mẹ nào đang học tiếng Nhật trong lúc chăm con thử cách này xem — "
            "nhớ từ qua context ngữ cảnh thực tế hiệu quả hơn học theo list nhiều.\n\n"
            "Ai có từ vựng chăm con khác hay dùng share xuống đây đi, mình note thêm vào sổ :)"
        )
    ),
    make_row(
        id_='thanh-huyen-07',
        persona_id='5',
        persona_name='Thanh Huyền',
        cohort='me-bim-hoc-nhat',
        pillar='Motivation',
        topic_id='MO-09',
        concept_name='study-guilt-new-mom',
        sequence=7,
        community_topic='Góc Chia Sẻ',
        post_title='Cảm giác tội lỗi khi học lúc con ngủ',
        post_title_v2='Mỗi lần học tiếng Nhật lúc con ngủ mình lại thấy tội — ai giống mình không',
        final_draft_v2=(
            "Có ai vừa mở app học tiếng Nhật vừa nghe ngóng xem con có thức không?\n\n"
            "Mình thường học lúc con ngủ trưa hoặc ngủ đêm. "
            "Và lạ lắm, mỗi lần như vậy mình hay có cảm giác tội lỗi kiểu: "
            "đáng ra giờ này phải làm việc nhà, chuẩn bị ăn, nghỉ ngơi thay vì ngồi học chữ Nhật.\n\n"
            "Nhưng rồi mình nhận ra: đây là thứ duy nhất mình làm cho mình trong ngày. "
            "Không phải cho con, không phải cho chồng, không phải cho gia đình. "
            "Chỉ cho mình.\n\n"
            "15-20 phút mỗi ngày. "
            "Không phải nhiều. Nhưng là của mình.\n\n"
            "Mình vẫn đang học N3. Chậm. Nhưng vẫn đang học.\n\n"
            "Mẹ nào trong đây cũng đang cố squeeze in thời gian học giữa lịch chăm con không ạ? "
            "Share cách mình deal với cái guilt đó đi — mình muốn nghe."
        )
    ),
    make_row(
        id_='thanh-huyen-08',
        persona_id='5',
        persona_name='Thanh Huyền',
        cohort='me-bim-hoc-nhat',
        pillar='JLPT Pre',
        topic_id='JP-15',
        concept_name='n3-grammar-mommy-review',
        sequence=8,
        community_topic='Học Tiếng Nhật',
        post_title='Ôn ngữ pháp N3 trong 20 phút mỗi ngày',
        post_title_v2='Cách mình ôn ngữ pháp N3 trong 20 phút mỗi ngày — phù hợp cho ai không có nhiều thời gian',
        final_draft_v2=(
            "Ai nói cần 2-3h/ngày mới học được N3 thì... mình không có cái đó. "
            "Mình chỉ có 20-30 phút lúc con ngủ.\n\n"
            "Sau 5 tháng mày mò, đây là cách mình làm:\n\n"
            "**Ngày 1-3: học 1 điểm ngữ pháp mới**\n"
            "1 structure thôi. Đọc giải thích, xem 3 ví dụ, tự viết 1 câu về cuộc sống mình.\n"
            "(ví dụ: 「赤ちゃんのために、毎晩早く寝るようにしている」)\n\n"
            "**Ngày 4-7: review + gặp lại trong context**\n"
            "Tìm structure đó trong Japanese content mình đang đọc/xem. "
            "Khi thấy ngoài sách là nhớ.\n\n"
            "**Flashcard tối giản**\n"
            "Mình save điểm ngữ pháp vào sổ tay Mazii dưới dạng template ngắn: "
            "「〜ようにする = cố tạo thói quen」. Không viết essay. "
            "Xem lại 5 phút trước ngủ.\n\n"
            "Sau 5 tháng mình cover được khoảng 60-70% grammar N3. Chưa xong nhưng đang tiến.\n\n"
            "Ai học N3 với lịch bận tương tự — 20-30p/ngày — đang làm kiểu gì ạ?"
        )
    ),
    make_row(
        id_='quoc-hung-06',
        persona_id='11',
        persona_name='Quốc Hùng',
        cohort='tokutei-ginnou',
        pillar='Life in JP',
        topic_id='LJ-16',
        concept_name='factory-shift-reality',
        sequence=6,
        community_topic='Du Học Nhật Bản',
        post_title='Thực tế ca đêm ở nhà máy Nhật',
        post_title_v2='Thực tế ca đêm ở nhà máy Nhật sau 3 tháng — ai đang chuẩn bị TTS hay Tokutei đọc trước',
        final_draft_v2=(
            "3 tháng làm Tokutei Ginou cơ khí, mình đã trải qua ca đêm rồi.\n\n"
            "Thực tế:\n\n"
            "**Ca đêm 22:00 – 6:00**\n"
            "Tuần đầu: khó ngủ ban ngày dù mệt. Body chưa quen. "
            "Tuần 2-3: bắt đầu adapt nhưng cuối tuần bị jetlag ngược. "
            "Tháng 2: ổn hơn, nhưng xã hội giao tiếp giảm nhiều vì lệch giờ với người khác.\n\n"
            "**Ngôn ngữ ca đêm**\n"
            "Ít supervisor hơn, nhưng khi có vấn đề kỹ thuật mình phải tự xử lý và báo cáo. "
            "Phải biết: 異常 (ijou — bất thường), 停止 (teishi — dừng máy), "
            "報告書 (houkokusho — báo cáo). "
            "Ca đêm ít người nên tiếng Nhật dùng thực tế hơn ca ngày.\n\n"
            "**Thu nhập**\n"
            "Ca đêm có 深夜割増 (shinnya warimashi — phụ cấp đêm) ~25% trên lương cơ bản. "
            "Bù lại sinh hoạt khó hơn.\n\n"
            "Ai đang chuẩn bị sang Nhật làm nhà máy: hỏi trước xem ca như thế nào, "
            "vì ảnh hưởng đến chất lượng cuộc sống nhiều hơn là tưởng."
        )
    ),
    make_row(
        id_='quoc-hung-07',
        persona_id='11',
        persona_name='Quốc Hùng',
        cohort='tokutei-ginnou',
        pillar='JLPT Pre',
        topic_id='JP-16',
        concept_name='technical-vocab-machinery',
        sequence=7,
        community_topic='Học Tiếng Nhật',
        post_title='Từ vựng kỹ thuật cơ khí hay dùng nhất',
        post_title_v2='Từ vựng kỹ thuật cơ khí hay dùng nhất trong nhà máy Nhật — ai làm ngành này save lại',
        final_draft_v2=(
            "Sau 3 tháng ở nhà máy, đây là từ vựng kỹ thuật cơ khí mình dùng nhiều nhất:\n\n"
            "**Vận hành máy:**\n"
            "起動 (kidou) — khởi động\n"
            "停止 (teishi) — dừng\n"
            "調整 (chousei) — điều chỉnh\n"
            "点検 (tenken) — kiểm tra định kỳ\n"
            "異常 (ijou) — bất thường\n\n"
            "**Dụng cụ:**\n"
            "スパナ (supana) — cờ lê/spanner\n"
            "ドライバー (doraibaa) — tuốc vít\n"
            "やすり (yasuri) — giũa\n"
            "ノギス (nogisu) — thước cặp\n\n"
            "**An toàn lao động:**\n"
            "保護具 (hogugu) — dụng cụ bảo hộ\n"
            "危険 (kiken) — nguy hiểm\n"
            "緊急停止 (kinkyuu teishi) — dừng khẩn cấp\n"
            "報告書 (houkokusho) — báo cáo sự cố\n\n"
            "Mình save tất cả vào sổ tay Mazii theo nhóm tình huống. "
            "Khi cần dùng tại chỗ không phải mở từ điển tra lại.\n\n"
            "Ai làm ngành cơ khí, hàn, hoặc sản xuất — có từ vựng chuyên ngành khác hay gặp không? "
            "Share xuống mình bổ sung vào bộ từ của mình."
        )
    ),
]

# ── BATCH 19: Văn Toàn seq 6-8 + Bảo Trân seq 6-8 ──
batch19 = [
    make_row(
        id_='van-toan-06',
        persona_id='14',
        persona_name='Văn Toàn',
        cohort='dau-bep-tokutei',
        pillar='Life in JP',
        topic_id='LJ-17',
        concept_name='izakaya-kitchen-vocab',
        sequence=6,
        community_topic='Học Tiếng Nhật',
        post_title='Từ vựng bếp izakaya Nhật hay dùng',
        post_title_v2='Từ vựng bếp izakaya Nhật mình hay dùng nhất — ai làm ngành F&B Nhật save lại',
        final_draft_v2=(
            "Làm bếp izakaya kiểu Nhật 外食業 Tokutei, từ vựng mình phải biết trong ngày đầu:\n\n"
            "**Order & Service:**\n"
            "注文 (chuumon) — gọi món\n"
            "お通し (otooshi) — món khai vị kèm theo (tính tiền tự động)\n"
            "おかわり (okawari) — gọi thêm\n"
            "お会計 (okaikei) — thanh toán\n\n"
            "**Trong bếp:**\n"
            "仕込み (shikomi) — prep nguyên liệu trước giờ mở cửa\n"
            "盛り付け (moritsuke) — bày trí món\n"
            "追加注文 (tsuika chuumon) — gọi thêm món\n"
            "ラストオーダー (rasuto oodaa) — last order\n\n"
            "**Giao tiếp với đồng nghiệp:**\n"
            "「上がりました！」— món lên rồi (gọi ra)\n"
            "「番台！」— order mới vào (nhà hàng có màn hình chứ ít khi hét, nhưng vẫn gặp)\n"
            "「よし！」— OK/acknowledged\n\n"
            "Bếp Nhật nhanh và ngắn gọn. Không ai giải thích 2 lần — "
            "mình phải nghe đúng từ đầu.\n\n"
            "Ai làm bếp Nhật hoặc F&B Nhật — thêm từ vào đây đi, mình lập bộ từ vựng nghề cho cả nhóm."
        )
    ),
    make_row(
        id_='van-toan-07',
        persona_id='14',
        persona_name='Văn Toàn',
        cohort='dau-bep-tokutei',
        pillar='Motivation',
        topic_id='MO-10',
        concept_name='culture-shock-japanese-kitchen',
        sequence=7,
        community_topic='Góc Chia Sẻ',
        post_title='Culture shock trong bếp Nhật',
        post_title_v2='Culture shock trong bếp Nhật mà không ai báo trước — 3 tháng đầu mình học bằng cách mắc lỗi',
        final_draft_v2=(
            "Làm bếp ở VN 3 năm trước khi sang Nhật. "
            "Tưởng mình hiểu bếp. Hóa ra bếp Nhật là thứ khác hoàn toàn.\n\n"
            "**1. Không ai giải thích — phải tự observe**\n"
            "Ở VN hay có kiểu 'mày làm như này nhé'. "
            "Nhật không vậy. Đứng cạnh và xem. Lần 1 xem, lần 2 làm thử, lần 3 là standard. "
            "Hỏi nhiều quá bị xem là chưa tập trung quan sát.\n\n"
            "**2. Mise en place phải hoàn hảo trước giờ mở cửa**\n"
            "仕込み (shikomi) là phần thiêng liêng. "
            "Nếu 17:00 mở cửa mà 16:45 còn thiếu nguyên liệu là vấn đề nghiêm trọng. "
            "Không có 'tí nữa làm' trong bếp Nhật.\n\n"
            "**3. Waste = xấu hổ**\n"
            "Cắt thừa, nước sốt đổ, phần ăn bày trí không đều — "
            "đây không phải lỗi nhỏ. Họ ghi nhận. Không nói nhưng ghi nhận.\n\n"
            "**4. Phản xạ tiếng Nhật bếp khác tiếng Nhật lớp học**\n"
            "「熱い！」(NÓNG!) khi xoong sắp đụng người. "
            "「お願いします」khi nhận việc mới. "
            "Những câu này phải ra tự nhiên, không có thời gian dịch trong đầu.\n\n"
            "Ai đang chuẩn bị sang Nhật làm F&B — 3 tháng đầu khó nhưng qua được là quen."
        )
    ),
    make_row(
        id_='van-toan-08',
        persona_id='14',
        persona_name='Văn Toàn',
        cohort='dau-bep-tokutei',
        pillar='JLPT Pre',
        topic_id='JP-17',
        concept_name='n4-progress-update',
        sequence=8,
        community_topic='Học Tiếng Nhật',
        post_title='Tiến độ N4 sau 6 tháng đi làm',
        post_title_v2='N4 sau 6 tháng vừa làm vừa học — điểm thi thử của mình và những gì thay đổi',
        final_draft_v2=(
            "Update tiến độ sau 6 tháng làm bếp Tokutei 外食業 vừa học tiếng Nhật.\n\n"
            "Điểm thi thử N4 hồi mới sang: 62/180\n"
            "Điểm thi thử tháng này: 103/180\n\n"
            "Tăng 41 điểm sau 6 tháng. Pass threshold N4 là 90, mình vừa vượt.\n\n"
            "**Thay đổi lớn nhất:**\n"
            "Nghe hiểu từ 15/60 lên 34/60. "
            "Nghe bếp hàng ngày giúp ích thật sự — nhưng chỉ với từ vựng làm việc. "
            "Khi gặp hội thoại xã giao hay formal thì vẫn hụt.\n\n"
            "**Điểm yếu còn lại:**\n"
            "Ngữ pháp N4 — mình học theo context, không học theo bảng. "
            "Hiểu câu hỏi về verb form nhưng không nhớ tên grammar point. "
            "Làm đề bài tập kém hơn nói chuyện thực tế.\n\n"
            "Đang target thi N4 kỳ T12/2026. Còn 6 tháng.\n\n"
            "Mình học chủ yếu bằng Mazii và tự luyện nghe qua hội thoại bếp. "
            "Ai có method ôn ngữ pháp N4 cho người bận rộn không ạ?"
        )
    ),
    make_row(
        id_='bao-tran-06',
        persona_id='4',
        persona_name='Bảo Trân',
        cohort='hs-eju',
        pillar='JLPT Pre',
        topic_id='JP-18',
        concept_name='eju-japanese-subject',
        sequence=6,
        community_topic='Học Tiếng Nhật',
        post_title='Phần tiếng Nhật trong EJU khác N2 thế nào',
        post_title_v2='Phần tiếng Nhật trong EJU khác N2 thế nào — mình vừa làm thử đề và thấy ngạc nhiên',
        final_draft_v2=(
            "Mình cứ nghĩ N2 ổn thì EJU Japanese ổn. Hóa ra không phải vậy.\n\n"
            "Vừa làm thử đề EJU Japanese, đây là khác biệt so với N2:\n\n"
            "**Cấu trúc đề:**\n"
            "EJU Japanese gồm 3 phần: 読解 (đọc hiểu), 聴読解 (nghe-đọc-hiểu kết hợp), 聴解 (nghe hiểu)\n"
            "Không có 文字語彙 riêng. Từ vựng được test trong context đọc hiểu.\n\n"
            "**Điểm khác biệt:**\n"
            "1. 聴読解 — nghe hội thoại trong khi nhìn biểu đồ/ảnh, kết hợp 2 nguồn info. "
            "N2 không có format này.\n"
            "2. Bài đọc dài hơn và academic hơn. "
            "N2 có bài đọc ngắn mixed. EJU thiên về văn bản học thuật, luận điểm.\n"
            "3. Speed — tất cả section đều ít thời gian hơn tôi nghĩ.\n\n"
            "**Cái mình phải train thêm:**\n"
            "Nghe + nhìn + process đồng thời — đây là skill riêng, không tự nhiên có.\n\n"
            "Ai đang ôn EJU năm nay — phần Japanese các bạn đang approach thế nào?\n"
            "Mình thấy cần tìm người học cùng để practice phần 聴読解 hơn."
        )
    ),
    make_row(
        id_='bao-tran-07',
        persona_id='4',
        persona_name='Bảo Trân',
        cohort='hs-eju',
        pillar='Life in JP',
        topic_id='LJ-18',
        concept_name='eju-exam-day-experience',
        sequence=7,
        community_topic='Du Học Nhật Bản',
        post_title='Trải nghiệm ngày thi EJU đầu tiên',
        post_title_v2='Vừa thi EJU lần đầu xong — trải nghiệm thực tế khác với mình nghĩ, ghi lại cho ai chuẩn bị',
        final_draft_v2=(
            "Vừa thi EJU đợt tháng 6 xong. Ghi lại để ai đang chuẩn bị tham khảo.\n\n"
            "**Logistics:**\n"
            "Check-in sớm 30 phút là đủ. "
            "Phòng thi yên tĩnh, giám thị hướng dẫn rõ ràng bằng tiếng Nhật và tiếng Anh. "
            "Không có gì đặc biệt stress về mặt tổ chức.\n\n"
            "**Phần thi:**\n"
            "Mình thi Science + Japanese (2 môn cho nguyện vọng ngành kỹ thuật).\n"
            "Science xong trước, cảm giác ổn.\n"
            "Japanese — 聴読解 làm mình hụt hơi. Nghe xong nhìn biểu đồ xong phải answer nhanh — "
            "cái này mình chưa luyện đủ.\n\n"
            "**Cảm giác sau thi:**\n"
            "Không tệ như mình sợ trước đó. "
            "Nhưng cũng không chắc điểm Japanese có đủ để apply trường target không.\n\n"
            "Kết quả ra sau khoảng 6-8 tuần.\n\n"
            "Ai đang chuẩn bị EJU đợt sau — practice 聴読解 sớm, đừng để sát thi như mình.\n\n"
            "Sẽ update kết quả khi có nhé."
        )
    ),
]

# ── BATCH 20: Diverse finisher batch (Anh Dũng, Tuấn Kiên, Đức Thắng, Bích Ngọc, Hoàng Nam) ──
batch20 = [
    make_row(
        id_='anh-dung-06',
        persona_id='15',
        persona_name='Anh Dũng',
        cohort='hdv-du-lich',
        pillar='Life in JP',
        topic_id='LJ-19',
        concept_name='guide-japanese-tourists-vn',
        sequence=6,
        community_topic='Du Học Nhật Bản',
        post_title='Dẫn khách Nhật ở VN — những điều hay nhầm',
        post_title_v2='Dẫn khách Nhật ở VN 4 năm, đây là những điều họ hay nhầm và mình hay phải explain',
        final_draft_v2=(
            "Làm HDV inbound cho khách Nhật ở VN 4 năm, mình hay phải explain những điều này:\n\n"
            "**1. Giá thương lượng**\n"
            "Khách Nhật không quen haggling. Khi thấy giá khác nhau ở hai sạp cạnh nhau, "
            "họ confuse hoặc nghĩ mình bị lừa. "
            "Mình phải explain: ở VN giá có thể negotiate, không phải fixed.\n\n"
            "**2. Giao thông**\n"
            "Xe máy nhiều và không theo 'rule' họ quen. "
            "Nhật: xe máy ít, đường có lane rõ. "
            "VN: xe máy tràn ngập, qua đường theo dòng người, không phải theo đèn. "
            "Khách Nhật hay đứng chờ đèn xanh rồi bị kẹt lại trong khi cả đoàn đã qua.\n\n"
            "**3. Mức độ personal của lời mời**\n"
            "「どうぞ」(mời) ở VN thường là lịch sự xã giao. "
            "Khách Nhật đôi khi hiểu literally và accept mọi thứ được mời. "
            "Mình phải đọc context và bridge.\n\n"
            "**Tiếng Nhật của mình:**\n"
            "Du lịch-specific vocab nhiều hơn JLPT vocab. "
            "N2 đủ để communicate, nhưng keigo và 敬語 với khách cao tuổi cần rèn riêng.\n\n"
            "Ai làm ngành du lịch Nhật-Việt có kinh nghiệm gì share thêm không ạ?"
        )
    ),
    make_row(
        id_='tuan-kien-11',
        persona_id='12',
        persona_name='Tuấn Kiên',
        cohort='it-engineer-nhat',
        pillar='Life in JP',
        topic_id='LJ-20',
        concept_name='remote-work-japan-vn-hybrid',
        sequence=11,
        community_topic='Du Học Nhật Bản',
        post_title='Remote work hybrid Nhật-VN sau dịch',
        post_title_v2='2 năm làm hybrid Nhật-VN — những gì thay đổi và những gì mình không ngờ tới',
        final_draft_v2=(
            "Công ty cho phép hybrid sau dịch: 3 ngày onsite Tokyo, 2 ngày remote. "
            "Sau 2 năm hybrid, đây là những gì mình học được:\n\n"
            "**Giao tiếp async khó hơn sync**\n"
            "Nhật có văn hóa 報連相 (horenso — báo cáo/liên lạc/bàn bạc) intensive. "
            "Khi remote, việc này dịch sang Slack/Teams. "
            "Nhưng không phải ai cũng viết rõ ràng như nói. "
            "Mình phải học viết Slack message kiểu Nhật: ngắn, rõ, có context đủ.\n\n"
            "**Onsite ngày nào quan trọng**\n"
            "Meeting quan trọng, sync với team, và ăn trưa với đồng nghiệp — "
            "những cái này phải onsite. "
            "Code review, deep work, research — remote tốt hơn.\n\n"
            "**Tiếng Nhật văn bản khó hơn tiếng Nhật nói**\n"
            "Mình có thể meeting OK, nhưng viết Slack/doc tiếng Nhật formal cần thêm thời gian. "
            "Đây là skill riêng, không tự nhiên có từ N2.\n\n"
            "Ai đang làm IT cho công ty Nhật remote — chia sẻ kinh nghiệm công cụ và quy trình đi, "
            "mình đang tìm cách optimize setup."
        )
    ),
    make_row(
        id_='duc-thang-12',
        persona_id='13',
        persona_name='Đức Thắng',
        cohort='cty-nhat-vn',
        pillar='Life in JP',
        topic_id='LJ-21',
        concept_name='promotion-japanese-company-vn',
        sequence=12,
        community_topic='Du Học Nhật Bản',
        post_title='Cơ hội thăng tiến ở cty Nhật tại VN',
        post_title_v2='5 năm ở cty Nhật tại VN — cơ hội thăng tiến thực tế và những gì mình nghĩ sai ban đầu',
        final_draft_v2=(
            "5 năm làm ở công ty Nhật tại VN, mình có một số quan sát về cơ hội thăng tiến:\n\n"
            "**Thăng tiến ở cty Nhật không theo kiểu cty nội địa**\n"
            "Không phải bán hàng giỏi nhất → lên sếp. "
            "Mà là: reliable, không làm sếp bị bất ngờ, hiểu cách Nhật làm việc + thay mặt phía VN bridge tốt. "
            "Soft skills và cross-cultural competency quan trọng không kém hard skills.\n\n"
            "**Tiếng Nhật là differentiator thực sự**\n"
            "Phần lớn local staff N4-N5, communicate qua phiên dịch. "
            "Người có N2-N3 và chủ động dùng được trong meeting → tự nhiên được để ý.\n\n"
            "**Điều mình nghĩ sai:**\n"
            "Cứ tưởng thăng tiến = chứng minh năng lực cá nhân. "
            "Thực ra ở văn hóa Nhật: thăng tiến = được tin tưởng đủ để đại diện team. "
            "2 cái này khác nhau nhiều.\n\n"
            "**Cơ hội sang Nhật:**\n"
            "Có, nhưng không phải automatic. "
            "Phải express interest rõ ràng + demonstrate readiness (ngôn ngữ + văn hóa). "
            "Waiting không giúp được.\n\n"
            "Ai đang làm cty Nhật tại VN và đang nhắm đến career path Japan — hỏi mình đi."
        )
    ),
    make_row(
        id_='bich-ngoc-06',
        persona_id='16',
        persona_name='Bích Ngọc',
        cohort='ke-toan-cty-nhat',
        pillar='JLPT Pre',
        topic_id='JP-19',
        concept_name='business-japanese-accounting',
        sequence=6,
        community_topic='Học Tiếng Nhật',
        post_title='Tiếng Nhật kế toán dùng trong công việc',
        post_title_v2='Tiếng Nhật kế toán mình hay dùng trong công việc hàng ngày — N3 đủ không hay cần N2?',
        final_draft_v2=(
            "Làm kế toán cho cty Nhật, đây là từ vựng tiếng Nhật mình dùng nhiều nhất:\n\n"
            "**Tài chính cơ bản:**\n"
            "請求書 (seikyuusho) — invoice\n"
            "領収書 (ryoushuusho) — receipt/biên lai\n"
            "支払い (shiharai) — thanh toán\n"
            "振込 (furikomi) — chuyển khoản\n"
            "締め日 (shime-bi) — ngày chốt sổ\n\n"
            "**Báo cáo tài chính:**\n"
            "損益計算書 (son-eki keisansho) — P&L\n"
            "貸借対照表 (taishaku taishousho) — bảng cân đối\n"
            "月次報告 (getsujihokoku) — báo cáo tháng\n\n"
            "**Email và giao tiếp:**\n"
            "「ご確認をお願いします」— nhờ xác nhận\n"
            "「添付ファイルをご確認ください」— vui lòng xem file đính kèm\n"
            "「〜の件について」— re: [chủ đề]\n\n"
            "**N3 hay N2?**\n"
            "N3 đủ để đọc email thông thường. "
            "Nhưng khi conference call với HQ Nhật hoặc đọc policy document chi tiết — N2 mới đủ. "
            "Mình đang học N2 vì vậy.\n\n"
            "Ai làm accounting/finance cho cty Nhật — list từ vựng còn thiếu gì không ạ?"
        )
    ),
    make_row(
        id_='hoang-nam-16',
        persona_id='8',
        persona_name='Hoàng Nam',
        cohort='n1-holder-vn',
        pillar='Hỏi đáp',
        topic_id='QA-05',
        concept_name='n1-practical-value-vn',
        sequence=16,
        community_topic='Hỏi Đáp Cuộc Sống',
        post_title='N1 có thực sự giá trị ở VN không',
        post_title_v2='N1 ở VN có thực sự đáng để đầu tư công sức không — sau 2 năm về nước mình mới dám trả lời',
        final_draft_v2=(
            "Câu hỏi mình hay gặp nhất từ người đang học tiếng Nhật: N1 có đáng không?\n\n"
            "Trả lời thẳng sau 2 năm về VN với N1:\n\n"
            "**Về lương:** Có tác động, nhưng không magic. "
            "Ở cty Nhật tại VN: N1 giúp negotiate lương tốt hơn ~15-25% so với N3. "
            "Ở cty VN làm với đối tác Nhật: N1 là differentiator rõ ràng, shortage người có N1 thật sự. "
            "Startup/tech: ít quan trọng hơn — tiếng Anh + skill kỹ thuật thường nặng hơn.\n\n"
            "**Về cơ hội:** Mở cửa. "
            "N1 + chuyên môn = hồ sơ mạnh cho cả Nhật và VN. "
            "N1 không có chuyên môn = vẫn phải compete về job skill.\n\n"
            "**Về effort:** N1 đòi hỏi nhiều hơn N2 theo cấp số nhân, không phải tuyến tính. "
            "Ai ở N2 nghĩ push thêm 6 tháng là có N1 — không phải vậy. "
            "Thường 1.5-2 năm từ N2 lên N1 nếu học nghiêm túc.\n\n"
            "**Kết luận của mình:** Đáng nếu anh/chị có career path gắn với Nhật dài hạn. "
            "Không đáng nếu chỉ muốn 'có thêm chứng chỉ' mà không có plan dùng nó.\n\n"
            "Ai đang cân nhắc N1 — hỏi thêm đi, mình trả lời thẳng."
        )
    ),
]

if __name__ == '__main__':
    write_batch(batch16, 'Batch 16 – Cô Mai')
    write_batch(batch17, 'Batch 17 – Minh Anh')
    write_batch(batch18, 'Batch 18 – Thanh Huyền + Quốc Hùng')
    write_batch(batch19, 'Batch 19 – Văn Toàn + Bảo Trân')
    write_batch(batch20, 'Batch 20 – Diverse finisher')
    print('\n✓ All 25 posts (batches 16-20) written. Total target: 100 new posts complete.')
