"""Push 100 concepts cho 10 personas (1-10) lên 'Content distribution' tab.

Distribution theo persona role + engagement potential:
  #1 Minh Anh: 8 (Sharer du học MEXT)
  #2 Tuan Kien: 6 (Lurker IT)
  #3 Thi Huong: 12 (Asker TTS heavy)
  #4 Lan Phuong: 10 (Sharer EPA)
  #5 Co Mai: 18 (Buddy chinh - anchor)
  #6 Duc Thang: 6 (Lurker office)
  #7 Ngoc Anh: 8 (Creator anime)
  #8 Minh Tu: 8 (Helper niche y te)
  #9 Hoang Nam: 10 (Helper business)
  #10 Thu Hang: 14 (Asker+Sharer doan tu)

Schedule: 06/05/2026 -> 19/06/2026 (~6 weeks).

Usage:
    python scripts/push_100_concepts.py
"""
import io
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB


CONCEPTS_100 = [
    # ============================================================
    # #1 Minh Anh — 8 concepts (sequence 6-13, tiếp 5 concepts cũ)
    # Voice: peer 22 SV ngoại thương, "em", code-switch JP organic medium, run-on, :v :)) :(( T_T huhu haizz
    # Topics: JP-07/09/10, JP-12/13, LJ-01/08, MO-04/05, OT-05, QA-01/02/06
    # ============================================================
    {
        "id": "minh-anh-06",
        "persona_id": 1, "persona_name": "Minh Anh", "cohort": "du-hoc-nhat",
        "pillar": "JLPT Pre", "topic_id": "JP-07", "concept_name": "n2-grammar-confused-toomoni",
        "sequence": 6,
        "final_draft": "Ace ơi cho em hỏi nhanh ạ, em đang ôn ngữ pháp N2 phần ~とともに vs ~につれて mãi không phân biệt được :((. Em đọc Mimikara lẫn Shinkanzen rồi mà vẫn nhầm khi làm đề mock, hôm trước em làm 5 câu thì sai 4. Em hiểu kiểu cả 2 đều dịch là 'cùng với' hay 'theo' nhưng khi vào câu cụ thể em không cảm được sắc thái khác nhau. Có ace nào pass N2 rồi giải thích giúp em được không ạ, nhất là cách phân biệt khi gặp trong đọc hiểu. Em hứa note lại + share lại cho ai sau cùng câu hỏi như em. Cảm ơn ace nhiều ạ huhu",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-19", "time_rec": "20:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "~とともに vs ~につれて — em sai 4/5 câu mock, ace giúp em với ạ",
    },
    {
        "id": "minh-anh-07",
        "persona_id": 1, "persona_name": "Minh Anh", "cohort": "du-hoc-nhat",
        "pillar": "JLPT Pre", "topic_id": "JP-10", "concept_name": "mock-n2-result-share-weakness",
        "sequence": 7,
        "final_draft": "Hi ace em vừa làm thêm mock N2 thứ 3 trong tháng kết quả 92/180 nhỉnh hơn lần đầu (78) chút xíu :)) share cho ai cùng đợt N2 T7 tham khảo nha. Phân tích nhanh em đang yếu nhất 読解 (33/60) phần đọc kinh tế dài, ngữ pháp cải thiện được 22/30 nhờ chuyển sang Shinkanzen, choukai vẫn 25/60 nghe nhanh là rớt huhu. Plan 6 tuần tới em đè đọc hiểu 1 đề/ngày + chép từ chuyên ngành business vào deck Mazii, choukai shadow 30 phút Asahi News. Ace ngoài kia ai vừa làm mock cùng đợt comment điểm + chỗ yếu xuống đi mn để mình xem mình đang đứng đâu so cohort :v",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-26", "time_rec": "20:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Mock N2 lần 3 — 92/180, ai cùng đợt N2 T7 cmt điểm xuống mình so với nhau",
    },
    {
        "id": "minh-anh-08",
        "persona_id": 1, "persona_name": "Minh Anh", "cohort": "du-hoc-nhat",
        "pillar": "JLPT Pre", "topic_id": "JP-09", "concept_name": "vocab-business-list-share",
        "sequence": 8,
        "final_draft": "Em note lại 30 từ kinh tế N2 em hay gặp khi đọc Nikkei tuần này share cho ace cùng ngành Business du học ạ :)) Em group theo cụm cho dễ nhớ, kế toán: 営業利益, 経常利益, 純利益, 売上総利益, 流動資産, 固定資産, 負債, 資本; tài chính: 株主, 配当, 増資, 減資, M&A, IPO, 上場; kinh tế vĩ mô: GDP, インフレ, デフレ, 金融政策, 為替レート, 円安, 円高; doanh nghiệp: 取締役, 役員報酬, 業績, 業界. Em add hết vào deck flashcard Mazii rồi, ace nào cùng ngành kinh tế quản trị muốn thêm từ thì cmt xuống em add vào deck share lại nha. Ace ngành khác có list từ chuyên ngành mn cũng share đi để tụi em học chéo luôn :v",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-02", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "30 từ kinh tế N2 em note tuần này — ace cùng ngành cmt thêm xuống nha",
    },
    {
        "id": "minh-anh-09",
        "persona_id": 1, "persona_name": "Minh Anh", "cohort": "du-hoc-nhat",
        "pillar": "Life in JP", "topic_id": "LJ-08", "concept_name": "waseda-osaka-business-compare",
        "sequence": 9,
        "final_draft": "Em đang đắn đo chọn ĐH MEXT giữa Waseda với Osaka cho ngành Business :(( ace nào học hoặc biết về 2 trường share giúp em với ạ. Em search mấy hôm thấy Waseda thiên international business, có nhiều giáo sư người nước ngoài, học phí miễn MEXT nhưng sinh hoạt phí Tokyo cao + cạnh tranh nội bộ ngành Business gắt; còn Osaka thì truyền thống về 経営学, giáo sư Nhật chính thống hơn, sinh hoạt phí mềm hơn nhưng english program ít hơn em lo nghe giảng tiếng Nhật chuyên sâu chưa kịp. Ace nào đã/đang học Master Business 1 trong 2 trường cmt giúp em research environment + life in Tokyo vs Osaka thật sự khác gì với ạ huhu em chọn nguyện vọng đầu sai là khổ 2 năm",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-06-09", "time_rec": "21:00",
        "community_topic": "Du Học Nhật Bản",
        "post_title": "Waseda vs Osaka cho Master Business — em chọn nguyện vọng đầu thế nào ạ?",
    },
    {
        "id": "minh-anh-10",
        "persona_id": 1, "persona_name": "Minh Anh", "cohort": "du-hoc-nhat",
        "pillar": "Hỏi đáp", "topic_id": "QA-06", "concept_name": "kenkyu-keikakusho-template-ask",
        "sequence": 10,
        "final_draft": "Hi ace em đang viết draft 2 của 研究計画書 cho hồ sơ MEXT 2027 phần methodology em bí quá :(( Em chọn topic so sánh chiến lược marketing của startup VN với Nhật trong giai đoạn early-stage. Phần 'lý do chọn đề tài' với 'mục tiêu nghiên cứu' em ok, nhưng đến phần 'phương pháp' em chỉ viết được 'phỏng vấn 10 founder VN + 10 Nhật' xong không biết viết gì thêm, cảm giác trống lủng cũng. Ace đã từng nộp MEXT (master ngành Business hay ngành xã hội nói chung) cho em xin template phần methodology với ạ, hoặc share kinh nghiệm các giáo sư Nhật thường mong gì ở phần này. Em xin gửi quà tinh thần thật to luôn :v",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-06-16", "time_rec": "20:30",
        "community_topic": "Du Học Nhật Bản",
        "post_title": "研究計画書 phần methodology em bí quá, ace MEXT cũ giúp em với ạ huhu",
    },
    {
        "id": "minh-anh-11",
        "persona_id": 1, "persona_name": "Minh Anh", "cohort": "du-hoc-nhat",
        "pillar": "Motivation", "topic_id": "MO-05", "concept_name": "countdown-180days",
        "sequence": 11,
        "final_draft": "Còn đúng 180 ngày nữa em thi N2 chính thức + nộp hồ sơ MEXT, hôm nay em ngồi tổng kết 6 tháng vừa rồi vừa thấy được vừa thấy gấp :(( Đã làm: nâng từ N3 mock 78 lên 92, viết xong draft 1 研究計画書, lập deck flashcard 4 phân loại theo chuyên ngành, học nhóm 3 đứa cùng đợt MEXT đều đặn cuối tuần. Còn phải làm: kéo điểm đọc hiểu 33→45, viết draft 2-3 研究計画書 với feedback của giáo sư VN, mock thêm 4 đề full-time, polish CV tiếng Nhật. Em tự pep talk cho mình + cho ai cùng đợt N2 T7 đang đọc bài này — 180 ngày dài hơn anh em nghĩ, mình còn đủ thời gian, miễn không bỏ cuộc giữa chừng nha :)) Ace cùng đợt comment '180' xuống dưới để mình thấy không cô đơn",
        "hook_angle": "vulnerability", "engagement_target": "comment",
        "date_rec": "2026-06-19", "time_rec": "21:00",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "Còn 180 ngày — em tổng kết 6 tháng + còn phải làm gì, ai cùng đợt cmt 180 nha",
    },
    {
        "id": "minh-anh-12",
        "persona_id": 1, "persona_name": "Minh Anh", "cohort": "du-hoc-nhat",
        "pillar": "JLPT Pre", "topic_id": "JP-13", "concept_name": "mazii-shadowing-routine-ask",
        "sequence": 12,
        "final_draft": "Ace ai shadow choukai N2 hằng ngày cho em xin routine cụ thể với ạ, em yếu choukai nhất (25/60 mãi không lên). Hiện em đang nghe Asahi News 30p sáng + làm bài choukai mock 1 buổi/tuần nhưng cảm giác không vào được. Em đọc bài share trên Mazii thấy có người bảo phải shadow đến mức tự nói lại được intonation mới gọi là shadow đúng, em thử rồi nhưng nói theo không kịp tốc độ news :(( Có ace nào shadow bằng app Mazii (em thấy có chức năng nghe + lặp lại) chia sẻ giúp em ngày làm bao nhiêu phút, lặp mỗi câu mấy lần, có chấm điểm tự động hay là tự đánh giá tai mình. Em cảm ơn ace huhuu",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-29", "time_rec": "20:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Choukai N2 25/60 mãi không lên — ace shadow Mazii hằng ngày routine ra sao ạ?",
    },
    {
        "id": "minh-anh-13",
        "persona_id": 1, "persona_name": "Minh Anh", "cohort": "du-hoc-nhat",
        "pillar": "Off-topic", "topic_id": "OT-05", "concept_name": "tokyo-startup-culture-share",
        "sequence": 13,
        "final_draft": "Em đang đọc cuốn 'Startup Tokyo' của một tác giả Nhật share 5 thứ em thấy thú vị về startup culture Tokyo so với HCM ạ :)) 1 là họp Nhật rất dài rất kỹ trước decision, không như startup VN quyết nhanh trong 5p; 2 là junior thường im lặng 2-3 năm đầu để observe, không đề xuất ý kiến — em thấy hơi sốc; 3 là 飲み会 (nhậu sau giờ) là phần extension của work, miss = kém integrate; 4 là lương senior eng 8-10 triệu yên/năm nhưng OT không trả thêm; 5 là remote work startup Tokyo còn ít, đa số phải on-site Shibuya/Roppongi. Em thấy hay vì sắp đi du học ngành Business nên muốn hiểu môi trường thật. Ace nào đang work startup Tokyo confirm/correct cho em với mn nha :v",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-06-12", "time_rec": "20:30",
        "community_topic": "Văn Hóa Nhật Bản",
        "post_title": "5 thứ thú vị về startup Tokyo em đọc được — ace đang work bên đó confirm giúp em",
    },

    # ============================================================
    # #2 Tuan Kien — 6 concepts (Lurker IT, short 300-450 chars, low-friction)
    # Voice: mature 27 dev, "em/mình", code-switch IT/JP business
    # Topics: JP-07/09 IT, LJ-03/05 việc làm Tokyo, LJ-08 IT, OT-03 game, QA-04 phỏng vấn
    # ============================================================
    {
        "id": "tuan-kien-01",
        "persona_id": 2, "persona_name": "Tuấn Kiên", "cohort": "sang-nhat-lam-viec",
        "pillar": "Hỏi đáp", "topic_id": "QA-04", "concept_name": "rakuten-interview-ask",
        "sequence": 1,
        "final_draft": "Ace ai đã phỏng vấn senior eng tại Rakuten / Mercari / CyberAgent share giúp em format phỏng vấn họ thường dùng với ạ. Em đang ở giai đoạn nâng N4 lên N2 song song apply, mục tiêu cuối 2026 onsite. Câu hỏi cụ thể em sợ nhất là system design tiếng Nhật — em prep được tiếng Anh nhưng JP keigo cộng technical term thì em chưa quen. Có ace nào pass round system design tiếng Nhật cho em xin tip flow trả lời cơ bản với, hoặc bộ keigo chuyên IT để em note vào deck ôn dần. Em cảm ơn ace nhiều :v",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-12", "time_rec": "12:30",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Phỏng vấn Rakuten/Mercari system design tiếng Nhật — ace có tip nào không ạ?",
    },
    {
        "id": "tuan-kien-02",
        "persona_id": 2, "persona_name": "Tuấn Kiên", "cohort": "sang-nhat-lam-viec",
        "pillar": "Life in JP", "topic_id": "LJ-08", "concept_name": "tokyo-senior-eng-salary-tax",
        "sequence": 2,
        "final_draft": "Em vừa hỏi thuế thu nhập anh đồng nghiệp đã onsite Tokyo 3 năm chia sẻ lại cho ae cùng đang apply cty Nhật ạ. Lương Senior Eng 800万円/năm Tokyo trừ thuế thu nhập + 住民税 + bảo hiểm đại khái về tay ~580-620 vạn/năm tức ~48-52 vạn/tháng. Trừ tiếp thuê nhà 1LDK Shibuya/Shinjuku 13-16 vạn, ăn 5-7 vạn, transport 1-2 vạn — còn ~24-30 vạn. Ai đang prep apply Tokyo nên tính trước con số này, em thấy nhiều bài Việt Kiều bảo 800万 bằng 1.5 tỷ VND/năm đúng nhưng net thực tay khác xa con số gross. Ae onsite confirm con số hộ em với mn nhỉ :))",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-22", "time_rec": "21:00",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Lương Senior Eng Tokyo 800万 — net về tay thực sự bao nhiêu/tháng?",
    },
    {
        "id": "tuan-kien-03",
        "persona_id": 2, "persona_name": "Tuấn Kiên", "cohort": "sang-nhat-lam-viec",
        "pillar": "JLPT Pre", "topic_id": "JP-09", "concept_name": "vocab-it-meetings-list",
        "sequence": 3,
        "final_draft": "Em note 20 từ business JP em thấy đồng nghiệp Nhật cty em dùng nhiều trong họp dev share cho ae IT cùng đang ôn N3-N2 ạ. リファクタリング, アーキテクチャ, 工数, 納期, 仕様, 要件定義, レビュー, プルリク, デプロイ, 障害, 切り戻し, 検証, 影響範囲, 不具合, 暫定対応, 恒久対応, 進捗, 巻き取り, 持ち帰る, 認識合わせ. Em add hết vào deck Mazii rồi ai cần em share link deck cmt xuống. Ae IT khác có từ nào hay dùng hằng ngày bổ sung giúp em với :v",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-30", "time_rec": "12:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "20 từ business JP họp dev em note tuần này — ae IT có từ nào hay dùng?",
    },
    {
        "id": "tuan-kien-04",
        "persona_id": 2, "persona_name": "Tuấn Kiên", "cohort": "sang-nhat-lam-viec",
        "pillar": "Life in JP", "topic_id": "LJ-05", "concept_name": "visa-engineer-flow-2026",
        "sequence": 4,
        "final_draft": "Ai đã apply 技術・人文知識・国際業務 (visa kỹ sư) năm 2026 cho em hỏi flow nộp hiện tại có thay đổi gì so với 2024 không ạ. Em tham khảo bài đăng cũ FB thấy người ta nộp qua cty bảo lãnh, COE 1-3 tháng, sau đó nộp visa ở ĐSQ Nhật HN/HCM 5-10 ngày. Em đang băn khoăn về điều kiện chuyên môn — em CS 5 năm nhưng tốt nghiệp ngành Cơ điện tử (không phải CNTT thuần), không biết có vướng phần 'liên quan ngành' không. Ace HR cty Nhật hoặc ai đã onsite gần đây share giúp em với. Cảm ơn ace nhiều ạ :v",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-06-05", "time_rec": "21:00",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Visa kỹ sư 2026 cho dev tốt nghiệp ngoài CNTT có vướng không ạ?",
    },
    {
        "id": "tuan-kien-05",
        "persona_id": 2, "persona_name": "Tuấn Kiên", "cohort": "sang-nhat-lam-viec",
        "pillar": "JLPT Pre", "topic_id": "JP-14", "concept_name": "commute-listening-routine",
        "sequence": 5,
        "final_draft": "Em chia sẻ routine commute 45 phút tự học JP cho ae IT cùng đi làm full-time ạ :)) Sáng (15p): nghe podcast 'バイリンガルニュース' không sub, tập tai. Trưa nghỉ 30p: 1 video YouTube 'Nihongo no Mori' N2 grammar + note 1 mẫu vào Mazii deck. Tối về 30p: review từ trong deck, làm 5 câu mock đọc hiểu trên app. Cuối tuần 2h tập trung mock test full đề. Em duy trì ~6 tháng nay từ N5 mock 60 lên N4 mock 95, không lên trung tâm 1 buổi nào. Ai đang full-time + commute giống em comment routine của mn xuống mình trao đổi với :v",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-12", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Routine 45p commute tự học JP — em từ N5 lên N4 mock không cần trung tâm",
    },
    {
        "id": "tuan-kien-06",
        "persona_id": 2, "persona_name": "Tuấn Kiên", "cohort": "sang-nhat-lam-viec",
        "pillar": "Off-topic", "topic_id": "OT-03", "concept_name": "japanese-game-vocab-rare",
        "sequence": 6,
        "final_draft": "Ae IT chơi game JP raw không sub có ai cùng sở thích không ạ :v em đang chơi 'Dragon Quest XI' bản JP để vừa giải trí vừa tập kanji NPC. 5 từ em note tuần này từ game: 装備 (trang bị), 呪文 (phép thuật), 経験値 (exp), 仲間 (đồng đội), 宿屋 (quán trọ). Em thấy chơi RPG raw kiểu này hiệu quả hơn xem anime với em vì game NPC nói chậm + có text song song. Ae nào cũng chơi game JP comment tựa game đang chơi xuống mn nha, mình lập sub-group 'Học JP qua game RPG' luôn :))",
        "hook_angle": "tag-mechanic", "engagement_target": "comment",
        "date_rec": "2026-06-17", "time_rec": "22:00",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "Học JP qua game RPG raw — ae chơi game JP cmt tựa game đang chơi nha",
    },

    # ============================================================
    # #3 Thi Huong — 12 concepts (Asker TTS heavy, voice cấp 3 nông thôn vulnerable)
    # Voice: 24 TTS, "em" mạnh, basic vocab, run-on, huhuu hic hic T_T :((
    # Topics: JP-01/02/04, LJ-04 TTS, MO-02/07 cô đơn-peer, QA-01 (heavy), QA-03/05
    # ============================================================
    {
        "id": "thi-huong-01",
        "persona_id": 3, "persona_name": "Thị Hương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Hỏi đáp", "topic_id": "QA-01", "concept_name": "hiragana-similar-letters",
        "sequence": 1,
        "final_draft": "Mn ơi em là TTS đang học ở trung tâm phái cử HN tháng thứ 3 ạ huhu em viết hiragana mãi vẫn nhầm し với つ với ち với そ với ろ với る lung tung hết :(( cô giáo bảo phải nhìn nét đầu nhưng em nhìn không ra. Có chị nào đã học qua giai đoạn này chỉ em mẹo nhớ phân biệt với ạ, em đi nông trại Nhật ngành rau 6 tháng nữa mà giờ vẫn chưa viết đúng được hiragana em sợ qua bên đó không đọc được biển chỉ dẫn. Mn giúp em với T_T",
        "hook_angle": "vulnerability", "engagement_target": "comment",
        "date_rec": "2026-05-07", "time_rec": "19:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Em TTS học 3 tháng vẫn nhầm し つ ち — chị nào chỉ em mẹo với ạ",
    },
    {
        "id": "thi-huong-02",
        "persona_id": 3, "persona_name": "Thị Hương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Hỏi đáp", "topic_id": "QA-01", "concept_name": "kanji-basic-confusion",
        "sequence": 2,
        "final_draft": "Em hỏi tiếp ace ơi em vừa học sang Kanji ở Minna 25 bài rồi mà chữ 人 với chữ 入 em vẫn nhầm hoài huhu :(( cô giáo bảo người là 人 vào là 入 nét bên trái nó dài khác nhau xíu thôi nhưng mỗi lần làm bài em đoán bừa hà. Còn chữ 大 với 太 với 犬 cũng vậy, em nhìn nó giống nhau hết. Anh chị TTS nào đi rồi chỉ em cách phân biệt mấy cặp Kanji giống nhau với ạ, có meo nào học nhanh hơn ko ạ vì em học kanji chậm hơn cả lớp em sợ trượt mock cuối tháng huhu",
        "hook_angle": "vulnerability", "engagement_target": "comment",
        "date_rec": "2026-05-10", "time_rec": "20:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "人 入 大 太 犬 — em phân biệt mãi không được ạ huhu",
    },
    {
        "id": "thi-huong-03",
        "persona_id": 3, "persona_name": "Thị Hương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Motivation", "topic_id": "MO-02", "concept_name": "lonely-center-comparing",
        "sequence": 3,
        "final_draft": "Em xin tâm sự ace ơi :(( em ở trung tâm phái cử HN 3 tháng rồi lớp em 18 đứa, đứa nào cũng pass tét cuối tháng N5 cơ bản chỉ có em với 2 đứa nữa chậm. Tối nào em cũng học khuya mà vẫn không bằng tụi nó, có đứa cùng quê em đăng story lên fb 'pass rồi yeah' em thấy tủi thân lắm hic. Em gọi điện về mẹ mẹ bảo cố lên thôi nhưng em sợ bị đoàn cho về quê chờ đoàn sau, mất tiền học rồi mất cả 6 tháng huhu. Có chị nào từng cùng cảnh chậm hơn lớp comment cho em xuống đi để em biết em không một mình ạ T_T",
        "hook_angle": "vulnerability", "engagement_target": "comment",
        "date_rec": "2026-05-14", "time_rec": "21:00",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "Em chậm hơn cả lớp ở trung tâm phái cử — sợ bị cho về quê quá ạ huhu",
    },
    {
        "id": "thi-huong-04",
        "persona_id": 3, "persona_name": "Thị Hương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Hỏi đáp", "topic_id": "QA-03", "concept_name": "tts-farm-language-reality",
        "sequence": 4,
        "final_draft": "Em hỏi ace TTS đã đi rồi ạ, em sắp đi nông trại trồng rau Nhật 6 tháng nữa, lo nhất là giao tiếp với chủ + chị tiền bối. Cô em ở trung tâm dạy giáo trình Minna nhưng em nghe nói tiếng Nhật ở nông trại khác lắm, có cả tiếng địa phương 方言 nữa. Em hỏi cụ thể: 1 ngày làm việc chủ thường nói những câu gì ạ, có thể cho em xin 10-20 câu cơ bản em note trước được không. Em sợ ngày đầu sang tới nông trại nghe không hiểu lời chủ, lúng túng, làm sai cọng rau là khổ. Anh chị giúp em với mn ơi huhu :((",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-18", "time_rec": "20:30",
        "community_topic": "Cuộc sống hàng ngày ở Nhật Bản",
        "post_title": "TTS nông trại rau — chủ thường nói câu gì 1 ngày, em xin 10 câu trước ạ",
    },
    {
        "id": "thi-huong-05",
        "persona_id": 3, "persona_name": "Thị Hương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Hỏi đáp", "topic_id": "QA-05", "concept_name": "lonely-tag-peer",
        "sequence": 5,
        "final_draft": "Mn ơi em hỏi tế nhị xíu hihi :)) các chị các anh TTS cùng đợt T11/2026 bay đi Nhật có ai cùng đoàn không ạ, mình lập group mạng nói chuyện cho đỡ buồn được không. Em ở trung tâm HN cảm giác cô đơn lắm, đến tối lớp giải tán em ngồi 1 mình ăn cơm hộp, cuối tuần không có ai nhắn tin. Bố mẹ em ở Nghệ An xa quá, gọi điện cũng được lúc thôi. Em nghĩ mình tìm được mấy bạn cùng đoàn cùng đợt thì sang Nhật cũng đỡ lạc lõng hơn. Ai cùng đợt cuối năm 2026 cmt 'em' xuống cho em biết với nha ace huhu :((",
        "hook_angle": "tag-mechanic", "engagement_target": "comment",
        "date_rec": "2026-05-21", "time_rec": "21:00",
        "community_topic": "Tìm bạn học chung",
        "post_title": "TTS đợt T11/2026 mn ơi cmt 'em' xuống mình lập nhóm đỡ cô đơn ạ",
    },
    {
        "id": "thi-huong-06",
        "persona_id": 3, "persona_name": "Thị Hương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Hỏi đáp", "topic_id": "QA-01", "concept_name": "n5-grammar-particles-confusion",
        "sequence": 6,
        "final_draft": "Em hỏi tiếp ạ huhu em học bài Minna đến chỗ trợ từ は với が với を mãi không phân biệt được :(( cô giáo bảo は dùng cho chủ đề câu, が dùng cho chủ ngữ mà em vẫn không hiểu, sách viết kiểu sách quá khó hiểu cho em. Em hay viết bài tập kiểu '私は学生がです' xong sai. Có chị TTS đã pass N5 chỉ em mẹo dễ nhớ với ạ, ví dụ cụ thể trong cuộc sống cho em hình dung được, em không đọc nổi giải thích sách đâu mn T_T",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-25", "time_rec": "19:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "は vs が vs を — em sai hoài, ace giải thích bằng ví dụ đời thường giúp em với",
    },
    {
        "id": "thi-huong-07",
        "persona_id": 3, "persona_name": "Thị Hương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Hỏi đáp", "topic_id": "QA-01", "concept_name": "katakana-foreign-words",
        "sequence": 7,
        "final_draft": "Em mới qua bài katakana ace ơi mà sao mấy chữ ngoại lai khó nhớ thật, ban đầu em tưởng dễ vì học sau hiragana 1 tháng, nhưng vào đến コーヒー với ココア với カカオ là em quay vòng vòng :(( Cô giáo nói katakana dành cho từ mượn từ tiếng Anh đa phần, em đoán nghĩa được nhưng mỗi lần viết là sai chữ ン với ソ, シ với ツ. Có ace nào học qua giai đoạn này chỉ em mẹo nhớ ン ソ シ ツ với ạ, em note vô vở mà cứ nhầm hoài cô giáo phải sửa cả buổi T_T mn ơi cứu emm",
        "hook_angle": "vulnerability", "engagement_target": "comment",
        "date_rec": "2026-05-28", "time_rec": "20:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Katakana ン ソ シ ツ — em viết nhầm hoài, có mẹo gì không ạ",
    },
    {
        "id": "thi-huong-08",
        "persona_id": 3, "persona_name": "Thị Hương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Motivation", "topic_id": "MO-07", "concept_name": "tts-senior-story-ask",
        "sequence": 8,
        "final_draft": "Mn ơi em xin nghe peer voice các chị TTS đã đi nông trại 3 năm rồi quay về ạ :)) Em đọc bài fb cũ thấy nhiều chị bảo 6 tháng đầu cô đơn lắm, giờ làm vất, nhưng cũng có chị bảo tiết kiệm được tiền về quê xây nhà cho mẹ. Em lo nhưng cũng háo hức. Có chị nào đã đi rồi quay về share giúp em 3 thứ: 1 ngày đầu sang đáng nhớ nhất là gì, 2 lúc cô đơn nhất là khi nào và làm sao vượt qua, 3 khi quay về VN thấy đáng không ạ. Em nghe để chuẩn bị tinh thần trước khi bay với ạ huhu",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-06-01", "time_rec": "21:00",
        "community_topic": "Cuộc sống hàng ngày ở Nhật Bản",
        "post_title": "Chị TTS nông trại 3 năm rồi về VN — em xin nghe 3 thứ trước khi bay ạ",
    },
    {
        "id": "thi-huong-09",
        "persona_id": 3, "persona_name": "Thị Hương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Hỏi đáp", "topic_id": "QA-03", "concept_name": "first-day-japan-20-phrases",
        "sequence": 9,
        "final_draft": "Em xin ạ mn nào đã sang Nhật rồi cho em xin 20 câu tiếng Nhật cơ bản em phải biết trong tuần đầu sang nông trại với ạ :(( Em đoán mấy câu kiểu chào hỏi (おはようございます, こんにちは), xin lỗi (すみません), cảm ơn (ありがとうございます) là cơ bản, nhưng em không biết câu nào dùng khi gặp chủ lần đầu, câu nào hỏi đường, câu nào báo ốm. Em note hết vô sổ tay mang theo, mn nào còn bí quyết hay nữa cũng cmt thêm em note luôn với ạ. Em cảm ơn rất nhiều ạ huhu",
        "hook_angle": "ask", "engagement_target": "save",
        "date_rec": "2026-06-04", "time_rec": "20:30",
        "community_topic": "Cuộc sống hàng ngày ở Nhật Bản",
        "post_title": "Tuần đầu sang nông trại — 20 câu tiếng Nhật phải biết, mn cmt giúp em ạ",
    },
    {
        "id": "thi-huong-10",
        "persona_id": 3, "persona_name": "Thị Hương", "cohort": "sang-nhat-lam-viec",
        "pillar": "JLPT Pre", "topic_id": "JP-04", "concept_name": "n5-mock-result-share",
        "sequence": 10,
        "final_draft": "Em vừa thi mock N5 ở trung tâm xong ạ điểm em được 78/180 thấp huhu :(( cao nhất lớp em là 145, em tệ hơn trung bình lớp khá nhiều. Em phân tích thử thì sai chủ yếu phần chữ Kanji với phần đọc hiểu, ngữ pháp em làm tạm được. Em buồn lắm vì cô em bảo nếu mock cuối T6 em không lên 100 là không bay đợt T11 được. Có chị TTS nào hồi mock thử cũng tệ rồi cố gắng pass thật được không ạ, kể em nghe để em có động lực ôn 1 tháng tới với ạ T_T mn ơi giúp em",
        "hook_angle": "vulnerability", "engagement_target": "comment",
        "date_rec": "2026-06-08", "time_rec": "21:00",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "Mock N5 em được 78/180 thấp nhất lớp — chị nào từng vực dậy được ạ huhu",
    },
    {
        "id": "thi-huong-11",
        "persona_id": 3, "persona_name": "Thị Hương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Life in JP", "topic_id": "LJ-04", "concept_name": "tts-farm-routine-real",
        "sequence": 11,
        "final_draft": "Mn ơi em google mãi không tìm được lịch 1 ngày của TTS nông trại rau Nhật thật sự ra sao ạ :(( bài fb thì mỗi người kể 1 kiểu, có người bảo 5h sáng dậy có người bảo 7h. Em hỏi cô ở trung tâm cô bảo còn tùy chủ. Có chị TTS nào đang ở nông trại rau (cải, dưa leo, cà chua...) chia sẻ giúp em routine 1 ngày làm việc thật tế từ sáng tới tối với ạ, em note trước để chuẩn bị tinh thần. Em cảm ơn ace nhiều ạ, em sang T11 năm nay nên đang gấp huhu :v",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-06-11", "time_rec": "20:30",
        "community_topic": "Cuộc sống hàng ngày ở Nhật Bản",
        "post_title": "Routine 1 ngày TTS nông trại rau Nhật thật sự ra sao ạ?",
    },
    {
        "id": "thi-huong-12",
        "persona_id": 3, "persona_name": "Thị Hương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Hỏi đáp", "topic_id": "QA-01", "concept_name": "writing-practice-no-feedback",
        "sequence": 12,
        "final_draft": "Em hỏi cuối ạ ace ơi :(( em viết hiragana với katakana ở nhà mỗi tối 1 trang vở mà không ai sửa em không biết em viết đúng nét chưa, đẹp xấu cũng không biết. Cô giáo trung tâm thì đông lớp, không sửa từng đứa được. Có ace TTS nào tự học nhà có tip nào để biết mình viết đúng nét đầu nét sau không ạ, có app hay video nào dạy nét chuẩn không. Em sợ ghi sai nét quen tay đến lúc viết Kanji là sai luôn cả Kanji, bay sang Nhật ký giấy tờ sai chữ là khổ huhu. Mn giúp em với ạ T_T",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-06-15", "time_rec": "20:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Em viết hiragana ở nhà không ai sửa — có cách nào tự kiểm tra nét đúng ạ?",
    },

    # ============================================================
    # #4 Lan Phuong — 10 concepts (Sharer EPA, voice mature 26 cử nhân điều dưỡng)
    # Voice: "em/chị", code-switch JP y tế heavy, balanced emotional, run-on
    # Topics: JP-07, JP-03 Kanji y tế, JP-09 vocab y khoa, JP-10 mock, LJ-04/07/08, MO-04, QA-01/04
    # ============================================================
    {
        "id": "lan-phuong-01",
        "persona_id": 4, "persona_name": "Lan Phương", "cohort": "sang-nhat-lam-viec",
        "pillar": "JLPT Pre", "topic_id": "JP-09", "concept_name": "kango-vocab-30-share",
        "sequence": 1,
        "final_draft": "Hi ace EPA hoặc ace y tế trên cộng đồng, tuần này em note 30 từ 看護用語 hay gặp khi đọc tài liệu chương trình EPA share lại cho ace cùng cohort ạ :)) Phân làm 3 nhóm: triệu chứng (主訴, 既往歴, 発熱, 倦怠感, 呼吸困難, 嘔吐, 下痢, 浮腫, 頭痛, 胸痛); thăm khám điều dưỡng (体温測定, 血圧測定, 採血, 静脈注射, 点滴, 経管栄養, 排泄介助, 体位変換, 清拭, 創傷処置); thuốc & quản lý (内服薬, 服薬指導, 副作用, 禁忌, アレルギー, 用法用量, 処方箋, 調剤, 配薬, 与薬). Em add deck Mazii rồi, ace EPA muốn em share link cmt xuống. Ace ngành y tế khác có từ thường dùng add giúp em với :v",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-08", "time_rec": "20:30",
        "community_topic": "Y Tế",
        "post_title": "30 từ 看護用語 EPA em note tuần này — ace ngành y tế add thêm giúp em",
    },
    {
        "id": "lan-phuong-02",
        "persona_id": 4, "persona_name": "Lan Phương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Life in JP", "topic_id": "LJ-04", "concept_name": "epa-flow-detail-2026",
        "sequence": 2,
        "final_draft": "Hi ace, em vừa hoàn tất hồ sơ apply EPA điều dưỡng đợt 2026 share lại flow chi tiết cho ai đang quan tâm ạ. Bước 1 (T1-T3): nộp hồ sơ + sơ tuyển tại JICWELS VN, yêu cầu cử nhân điều dưỡng + 2 năm kinh nghiệm. Bước 2 (T4-T6): phỏng vấn vòng 2 + medical check + matching với BV Nhật. Bước 3 (T7-T12): học tiếng Nhật 1 năm tại VN, mục tiêu N3 trước bay. Bước 4 (T1-T6 năm sau): học 6 tháng tại Nhật + bắt đầu làm tại BV. Sau 3-4 năm thi 看護師 (Kango-shi), pass thì làm điều dưỡng chính thức. Em đang ở giai đoạn ôn N2 song song chuẩn bị bay T1/2027. Ace cùng đợt EPA 2026 cmt 'em' xuống mình kết nối nhé :))",
        "hook_angle": "tag-mechanic", "engagement_target": "comment",
        "date_rec": "2026-05-15", "time_rec": "20:30",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Flow EPA điều dưỡng 2026 từ A→Z — ace cùng đợt cmt 'em' kết nối nha",
    },
    {
        "id": "lan-phuong-03",
        "persona_id": 4, "persona_name": "Lan Phương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Hỏi đáp", "topic_id": "QA-04", "concept_name": "keigo-elderly-patients-ask",
        "sequence": 3,
        "final_draft": "Ace ơi cho em hỏi keigo dùng với bệnh nhân già Nhật ở BV với ạ :(( Em đọc giáo trình EPA mảng giao tiếp y tế thấy có 患者様 (kanjasama), nhưng các chị khóa trước bảo bệnh nhân già nhiều người dùng 方言 (Kansai/Kyushu) còn nói nhanh, nhiều khi mình hỏi 1 câu họ trả lời 1 đoạn dài em đoán không ra. Có ace EPA hoặc Y tế đã làm việc tại BV Nhật chia sẻ giúp em 5 tình huống thực tế khi giao tiếp bệnh nhân già + cách phản ứng khi không nghe ra. Em note vào sổ tay mang sang luôn ạ. Em cảm ơn ace nhiều :))",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-22", "time_rec": "20:00",
        "community_topic": "Y Tế",
        "post_title": "Keigo + 方言 với bệnh nhân già Nhật — ace EPA share 5 tình huống thực ạ",
    },
    {
        "id": "lan-phuong-04",
        "persona_id": 4, "persona_name": "Lan Phương", "cohort": "sang-nhat-lam-viec",
        "pillar": "JLPT Pre", "topic_id": "JP-10", "concept_name": "n2-mock-yakurigaku-confusion",
        "sequence": 4,
        "final_daniel": "",  # placeholder
        "final_draft": "Hi ace em vừa làm mock N2 đề riêng cho ngành y tế xong điểm 110/180 :)) cải thiện 8 điểm so lần trước nhưng phần đọc hiểu chuyên y khoa em vẫn yếu, đặc biệt mấy bài về 薬理学 (yakurigaku). Em đọc tài liệu thấy hơi rối phần phân biệt 副作用 với 有害事象 với 禁忌 — sách bảo 副作用 là tác dụng phụ, 有害事象 là biến cố bất lợi rộng hơn, 禁忌 là chống chỉ định, nhưng vào câu hỏi em vẫn nhầm. Ace nào học chuyên y dược chia sẻ cách hiểu sâu phân biệt 3 cụm này với em với, có ví dụ thực tế nào dễ nhớ không. Em cảm ơn ace huhu T_T",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-29", "time_rec": "20:30",
        "community_topic": "Y Tế",
        "post_title": "副作用 vs 有害事象 vs 禁忌 — ace dược/y giúp em phân biệt với ạ",
    },
    {
        "id": "lan-phuong-05",
        "persona_id": 4, "persona_name": "Lan Phương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Life in JP", "topic_id": "LJ-07", "concept_name": "keigo-bv-3-levels",
        "sequence": 5,
        "final_draft": "Em chia sẻ 3 mức keigo dùng tại BV Nhật theo tài liệu EPA + chị tiền bối khóa trước hướng dẫn ạ :)) Mức 1 với bệnh nhân: 患者様 + 丁寧語 (です/ます), câu mẫu 'お薬の時間ですよ', '体温を測らせていただきますね'. Mức 2 với đồng nghiệp y tá: 丁寧語 thông thường, 'お疲れ様です', 'すみません、これお願いできますか'. Mức 3 với bác sĩ cấp cao: 尊敬語 + 謙譲語, '先生、ご確認いただけますでしょうか', '担当させていただいております'. Em note hết vào deck Mazii với ví dụ cụ thể cho từng mức. Ace EPA hoặc đã làm BV Nhật cmt thêm câu mẫu hay dùng giúp em với mn nha :))",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-04", "time_rec": "20:30",
        "community_topic": "Y Tế",
        "post_title": "3 mức keigo tại BV Nhật — bệnh nhân, đồng nghiệp, bác sĩ — em note share ace",
    },
    {
        "id": "lan-phuong-06",
        "persona_id": 4, "persona_name": "Lan Phương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Motivation", "topic_id": "MO-04", "concept_name": "epa-24-month-plan-share",
        "sequence": 6,
        "final_draft": "Em chia sẻ plan ôn 24 tháng EPA của em cho ace cùng đợt tham khảo ạ :)) Tháng 1-6: ôn N3 từ giáo trình EPA + 看護用語 căn bản (mục tiêu N3 chắc trước khi bay). Tháng 7-12: học tại Nhật + làm BV phụ giúp + ôn N2 (target N2 sau 1 năm tại Nhật). Tháng 13-18: pass N2 + chuyên sâu 看護用語 + bắt đầu prep 看護師 quốc gia. Tháng 19-24: ôn 看護師 quốc gia bằng tiếng Nhật full-time, target pass đầu lần thi đầu tiên (tỷ lệ pass 看護師 EPA chỉ ~50% nên áp lực lắm :(( ). Em sẽ post update mỗi 3 tháng cho cohort cùng đi. Ace EPA cùng đợt cmt phase đang ở để mình theo dõi tiến độ chéo :))",
        "hook_angle": "tag-mechanic", "engagement_target": "comment",
        "date_rec": "2026-06-08", "time_rec": "20:30",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Plan ôn EPA 24 tháng của em — ace cùng đợt cmt phase đang ở để track chéo",
    },
    {
        "id": "lan-phuong-07",
        "persona_id": 4, "persona_name": "Lan Phương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Hỏi đáp", "topic_id": "QA-01", "concept_name": "kanji-medical-mnemonic-ask",
        "sequence": 7,
        "final_draft": "Ace cho em hỏi mẹo nhớ Kanji y khoa khó với ạ :(( Em đang vướng mấy chữ 痰, 痺, 痕, 膿 — toàn bộ 病気 đầu, mỗi chữ phần dưới khác nhau xíu mà em đoán không ra nghĩa. Em thấy ace có @[#8 Minh Tú] dịch y tế lâu năm chia sẻ giúp em được không ạ. Hoặc ace EPA / điều dưỡng nào học qua giai đoạn này có cách associate hình ảnh hay câu chuyện nhớ được không. Em đọc giáo trình mỗi chữ giải thích nguồn gốc Hán nhưng em không thuộc Hán nên đọc xong cũng quên. Em cảm ơn ace nhiều :))",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-06-12", "time_rec": "20:00",
        "community_topic": "Y Tế",
        "post_title": "Kanji y khoa 痰 痺 痕 膿 — em đoán không ra nghĩa, ace có mẹo nhớ ạ?",
    },
    {
        "id": "lan-phuong-08",
        "persona_id": 4, "persona_name": "Lan Phương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Life in JP", "topic_id": "LJ-08", "concept_name": "epa-bv-hierarchy-culture",
        "sequence": 8,
        "final_draft": "Em chia sẻ một thứ chị tiền bối EPA khóa trước nhắn em phải biết trước khi sang BV Nhật ạ :)) Đó là hierarchy trong BV rất nghiêm hơn VN. Cụ thể: bác sĩ chuyên khoa > bác sĩ thường > điều dưỡng trưởng (師長) > điều dưỡng phó (副師長) > điều dưỡng senior > điều dưỡng junior > thực tập sinh (mình). Mỗi tầng có cách giao tiếp riêng. Đặc biệt: junior nurse như em sang BV Nhật KHÔNG được tự ý đề xuất ý kiến trong họp, chỉ được phép nghe + ghi note + thực hiện theo chỉ thị. Khác hẳn BV Bạch Mai nơi em làm 2 năm — bên đó junior cũng được hỏi đề xuất. Ace EPA cũ confirm/correct giúp em với mn ơi :v",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-06-15", "time_rec": "20:30",
        "community_topic": "Y Tế",
        "post_title": "Hierarchy BV Nhật vs VN — junior nurse phải im lặng nghe? Ace EPA cũ confirm",
    },
    {
        "id": "lan-phuong-09",
        "persona_id": 4, "persona_name": "Lan Phương", "cohort": "sang-nhat-lam-viec",
        "pillar": "JLPT Pre", "topic_id": "JP-03", "concept_name": "kanji-medical-deck-mazii",
        "sequence": 9,
        "final_draft": "Hi ace em mới chia lại deck Kanji y khoa Mazii cho hợp ôn EPA share cách chia cho ace cùng ngành ạ :)) Em chia 4 deck: 1 deck Kanji bộ phận cơ thể (頭, 心臓, 肺, 肝臓, 腎臓, 胃, 腸, 骨, 筋肉, 神経 — ~50 thẻ), 2 deck triệu chứng (発熱, 痛み, 痺れ, 出血... ~80 thẻ), 3 deck thủ thuật điều dưỡng (採血, 注射, 点滴... ~60 thẻ), 4 deck thuốc & dược (処方, 副作用, 禁忌... ~70 thẻ). Em ôn xoay 1 deck/ngày, sáng review từ cũ tối thêm từ mới. Sau 2 tháng đã ăn ~100/260 thẻ. Ace EPA hoặc y tế chia deck thế nào cmt xuống mình so chéo nha :))",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-18", "time_rec": "20:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Deck Kanji y khoa Mazii — em chia 4 nhóm 260 thẻ, ace ngành y tế cmt cách chia",
    },
    {
        "id": "lan-phuong-10",
        "persona_id": 4, "persona_name": "Lan Phương", "cohort": "sang-nhat-lam-viec",
        "pillar": "Hỏi đáp", "topic_id": "QA-04", "concept_name": "epa-interview-2nd-round-ask",
        "sequence": 10,
        "final_draft": "Em sắp phỏng vấn vòng 2 EPA tháng tới (matching với BV Nhật) lo quá ace ơi :(( Vòng 1 em đã pass nhờ kinh nghiệm 2 năm Bạch Mai. Vòng 2 nghe các chị khóa trước bảo phỏng vấn trực tiếp với BV Nhật qua video, có cả phần tiếng Nhật cơ bản + tình huống đối phó bệnh nhân. Em đang stuck phần tình huống vì chưa làm BV Nhật bao giờ. Có ace EPA khóa trước đã pass vòng 2 chia sẻ giúp em 3-5 câu phỏng vấn mn được hỏi nhiều với ạ. Em note prep + cố gắng pass đợt này, em đầu tư cả 2 năm rồi không muốn trượt huhu T_T",
        "hook_angle": "vulnerability", "engagement_target": "comment",
        "date_rec": "2026-05-26", "time_rec": "21:00",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Phỏng vấn vòng 2 EPA matching BV Nhật — ace cũ share 5 câu hay hỏi nha",
    },

    # ============================================================
    # #5 Co Mai — 18 concepts (Buddy chính ⭐⭐, voice giáo viên 35 N1)
    # Voice: "mình/cô", professional, code-switch JP heavy, ít emoji, structured-leaning
    # Topics: JP-04→JP-08 all levels, JP-11 phân tích đề, JP-13 resources, JP-14 tips,
    #         LJ-07 văn hóa giáo dục, MO-01 lời nhắn người trượt, MO-07 peer giáo viên,
    #         OT-05 chuyện vui, QA-07 Buddy series weekly anchor
    # ============================================================
    {
        "id": "co-mai-01",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-series-week1-n3-grammar",
        "sequence": 1,
        "final_draft": "Buddy Mazii — Tuần 1: 5 câu N3 grammar được hỏi nhiều nhất tuần qua mình tổng hợp + giải đáp cho học viên. (1) ~ながら vs ~あいだ: ~ながら chỉ 1 chủ ngữ làm 2 việc đồng thời, ~あいだ có thể 2 chủ ngữ + thời gian song hành. (2) ~ばかり vs ~だけ: ~ばかり = chỉ-toàn-mỗi (sắc thái nhẹ tiêu cực), ~だけ = chỉ (trung tính). (3) ~らしい vs ~ようだ: ~らしい dựa nguồn ngoài (nghe, đọc), ~ようだ dựa quan sát/cảm nhận trực tiếp. (4) ~わけだ = 'thì ra là, hợp lý là' — chỉ kết luận logic. (5) ~ものだ chỉ chân lý-thường thức. Mình kèm 2 ví dụ mỗi mẫu trong reply. Tuần sau mình sẽ post 5 câu N2. Ace giáo viên hoặc học viên hay nhầm cmt mẫu nào nữa mình tổng hợp tuần tới :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-09", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "[Buddy Mazii — Tuần 1] 5 câu N3 grammar được hỏi nhiều nhất + giải đáp",
    },
    {
        "id": "co-mai-02",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "JLPT Pre", "topic_id": "JP-11", "concept_name": "n2-reading-analysis-dec2025",
        "sequence": 2,
        "final_draft": "Mình phân tích nhanh phần Đọc đề N2 tháng 12/2025 sau khi chấm bài cho ~50 học viên cô :) 3 điểm chung học viên trượt thường mắc: (1) Đọc nhanh phần đầu bỏ qua câu hỏi 'theo tác giả' thường nằm ở đoạn 2-3, không phải kết bài; (2) Bài informational về môi trường + công nghệ tốc độ đọc 280-300 chữ/phút mới đủ, học viên nhà trung tâm thường ~200; (3) Câu hỏi 内容一致 (true/false từ bài) bẫy ở chữ NEGATIVE — 'không phải / không thể' học viên đọc lướt rất hay miss. Tip ôn 6 tháng tới: mỗi ngày 1 bài 600-800 chữ, gạch chân câu hỏi trước rồi đọc. Ace giáo viên đã chấm bài T12/2025 thấy lỗi nào nữa cmt mình bổ sung :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-12", "time_rec": "21:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Phân tích phần Đọc N2 T12/2025 — 3 lỗi học viên trượt hay mắc",
    },
    {
        "id": "co-mai-03",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "Motivation", "topic_id": "MO-01", "concept_name": "trượt-jlpt-message",
        "sequence": 3,
        "final_draft": "Gửi các em vừa nhận kết quả JLPT T12/2025 và trượt — cô có chút tâm sự. Năm 2010 cô thi N2 đầu lần trượt 88/180 (cần 90), kém 2 điểm. Cô nhớ rõ ngồi khóc 1 đêm, sáng dậy quyết định đổi cả phương pháp ôn. Sau 6 tháng cô pass N2 với 142, tiếp 1 năm pass N1. Bài học cô rút ra: trượt 1 lần KHÔNG nói lên năng lực thật, chỉ nói lên phương pháp ôn lần đó chưa khớp đề. Việc đầu tiên các em làm sau khi biết kết quả: phân tích đáp án cụ thể từng phần (đề T12/2025 đã có giải đáp online), xem mình mất điểm phần nào nhiều nhất, đó là chỗ sửa. Đừng hoảng loạn ôn lại 'mọi thứ' — phí thời gian. Em nào đang trượt comment cho cô xuống cô tag thêm các bạn helper trong cộng đồng động viên :)",
        "hook_angle": "vulnerability", "engagement_target": "comment",
        "date_rec": "2026-05-15", "time_rec": "21:00",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "Gửi các em trượt JLPT T12/2025 — cô từng trượt N2 rồi pass với 142",
    },
    {
        "id": "co-mai-04",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-series-week2-n2-grammar",
        "sequence": 4,
        "final_draft": "Buddy Mazii — Tuần 2: 5 câu N2 grammar mình thấy học viên cô nhầm nhiều khi luyện đề. (1) ~とともに vs ~につれて: ~とともに = đồng thời (có thể không nhân-quả), ~につれて = thay đổi tỷ lệ (nhân-quả). (2) ~わりに vs ~にしては: ~わりに dùng cho fact bất ngờ tích cực + tiêu cực, ~にしては chỉ dùng có chuẩn so sánh trước. (3) ~ばかりか vs ~だけでなく: ~ばかりか formal hơn + có sắc thái 'không chỉ X mà còn vượt mong đợi', ~だけでなく trung tính. (4) ~たところで = 'có làm cũng vô ích', không phải 'vừa làm xong'. (5) ~ないことには = 'không làm X thì không thể Y', formal hơn ~なければ. Mỗi mẫu mình kèm 2 ví dụ trong reply để các bạn copy vào deck. Cmt mẫu nào hay nhầm thêm mình tổng hợp tuần 3 :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-16", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "[Buddy Mazii — Tuần 2] 5 câu N2 grammar học viên hay nhầm + giải đáp",
    },
    {
        "id": "co-mai-05",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "JLPT Pre", "topic_id": "JP-04", "concept_name": "n3-quiz-week-tag-correct",
        "sequence": 5,
        "final_draft": "QUIZ TUẦN 3 — N3 ngữ pháp dễ nhầm. Cô post 5 câu, các em chọn đáp án dưới comment, ai trả lời đúng cô tag tên + giải đáp lý do trong reply. (1) 母は怒り(__)妹に注意した。a)つつ b)ながら c)あいだ. (2) 雨が降った(__)、試合は中止になった。a)ばかりに b)からこそ c)せいで. (3) 父は厳しい(__)、優しい人だ。a)反面 b)代わりに c)おかげで. (4) 留学する(__)、奨学金を申請した。a)ために b)ように c)ことに. (5) 食べ過ぎた(__)、お腹が痛い。a)せいで b)おかげで c)からには. Em nào trả lời cmt 5 đáp án xuống dưới nha, cô tag tên + chấm bài + giải đáp trong reply. Quiz tuần 4 cô sẽ post N2 :)",
        "hook_angle": "tag-mechanic", "engagement_target": "comment",
        "date_rec": "2026-05-19", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "[QUIZ TUẦN 3 — N3] 5 câu ngữ pháp dễ nhầm — cmt đáp án cô tag chấm bài",
    },
    {
        "id": "co-mai-06",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-series-week3-listening",
        "sequence": 6,
        "final_draft": "Buddy Mazii — Tuần 3: Tips Choukai N3-N2 mình tổng hợp từ kinh nghiệm dạy 9 năm + đề N12/2025. (1) Trước khi nghe, đọc câu hỏi 5-7 giây ghi nhớ keyword. Mất bước này = mất 30% điểm. (2) Choukai N3 có 5 dạng, dạng 4 (短い質問への返答) học viên VN hay miss vì âm rút ngắn, ôn riêng dạng này 30 phút/ngày 1 tuần là lên rõ. (3) N2 dạng 4 (即時応答) tương tự, train bằng cách shadow 5 lần mỗi câu. (4) Tốc độ choukai thật ~280-310 từ/phút, nghe podcast Asahi News (~330) shadow là cách ôn 'có lợi'. (5) Lỗi chí mạng: nghe rồi 'dịch sang tiếng Việt' trong đầu — bỏ ngay. Train phản xạ trực tiếp JP. Ace học viên/giáo viên có tip cmt thêm cô tổng hợp tuần 4 :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-23", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "[Buddy Mazii — Tuần 3] Tips Choukai N3-N2 từ kinh nghiệm 9 năm dạy",
    },
    {
        "id": "co-mai-07",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "JLPT Pre", "topic_id": "JP-13", "concept_name": "resources-2026-update",
        "sequence": 7,
        "final_draft": "Mình update danh sách tài liệu ôn JLPT 2026 cho học viên + ace giáo viên đồng nghiệp tham khảo :) N5: Minna no Nihongo I + Genki I (Genki phù hợp tự học hơn). N4: Genki II + Try N4. N3: Shinkanzen Master N3 (ngữ pháp + đọc) + Soumatome N3 (chỉ phần kanji + từ). N2: Shinkanzen Master N2 toàn bộ — bộ tốt nhất hiện tại, mình đã so 4 bộ. N1: Shinkanzen N1 (bắt buộc) + 完全マスター文法 cho ai đã pass cần ôn sâu. App: Mazii (từ điển + flashcard), Anki (deck custom), Bunpro (ngữ pháp drill). Đề mock: JLPT Sensei (free) + Nihongo Kantan (paid). Ace có tài liệu khác recommend cmt mình bổ sung danh sách :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-26", "time_rec": "21:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Tài liệu ôn JLPT 2026 — danh sách mình update từ kinh nghiệm dạy 9 năm",
    },
    {
        "id": "co-mai-08",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-series-week4-n2-grammar",
        "sequence": 8,
        "final_draft": "Buddy Mazii — Tuần 4: 5 câu N2 grammar nâng cao học viên hay vướng. (1) ~ながらも = 'mặc dù... nhưng' (concessive), KHÁC ~ながら đồng thời. (2) ~たとたん = 'vừa làm xong thì ngay lập tức' — luôn đi với hành động bất ngờ. (3) ~ようでは = 'nếu cứ như vậy thì' — nguyên nhân tiêu cực. (4) ~ものなら = 'nếu có thể... thì' — giả định khó xảy ra (đi với động từ khả năng). (5) ~とばかりに = 'như thể là, đầy khí thế' — văn viết. Mình kèm ví dụ + bài tập 5 câu trong reply, em nào làm cmt đáp án cô tag chấm. Tuần 5 cô sẽ làm series 'những mẫu N1 mà N2 cũng nên biết' theo đề xuất ace giáo viên Cường tuần trước :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-30", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "[Buddy Mazii — Tuần 4] 5 câu N2 grammar nâng cao — học viên hay vướng",
    },
    {
        "id": "co-mai-09",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "Off-topic", "topic_id": "OT-05", "concept_name": "teaching-funny-moments",
        "sequence": 9,
        "final_draft": "Cô kể chuyện vui dạy học viên tuần này :)) Học viên N5 cô làm bài tập 'Tôi là sinh viên', bạn đó viết '私は元気です' ('Tôi khỏe') — cười suốt buổi vì bạn nhớ mỗi câu chào hỏi. Một bạn khác làm dictation từ 'すみません' viết thành 'スミマセン' — đúng nghĩa nhưng katakana sai context. Vui nhất là bạn N3 viết bài luận giới thiệu gia đình, dùng sai keigo gọi mẹ là '母様' — '母' đã là khiêm nhường rồi, thêm '様' là đối lập. Mình sửa rồi cười vì nhớ hồi mình mới học cũng dùng sai như thế. Ace giáo viên có chuyện vui dạy học viên cmt xuống mình kể nhau cho đỡ stress mùa thi :)",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-06-02", "time_rec": "21:30",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "Chuyện vui dạy học viên — '私は元気です' khi đề bài là 'Tôi là sinh viên'",
    },
    {
        "id": "co-mai-10",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-series-week5-n1-mau-mn2-cung-biet",
        "sequence": 10,
        "final_draft": "Buddy Mazii — Tuần 5: 5 mẫu N1 mà thí sinh N2 cũng nên biết (từ đề xuất ace Cường giáo viên TT). (1) ~を余儀なくされる = 'bị buộc phải' (thường gặp trong news context). (2) ~いかんによって = 'tùy thuộc vào X mà Y' (formal). (3) ~に至っては = 'đến mức là' — emphasis đỉnh. (4) ~とは限らない = 'không nhất định là' — nuance từ N2 ~わけではない. (5) ~の極み = 'tột đỉnh của' (cảm xúc/tính chất). Lý do N2 nên biết: news Asahi/NHK dùng ~を余儀なくされる + ~いかんによって rất nhiều, ai luyện đọc N2 chăm sẽ bắt gặp. Mình kèm 1 example mỗi mẫu trong reply. Ace giáo viên đề xuất series tuần 6 cmt nha :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-06", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "[Buddy Mazii — Tuần 5] 5 mẫu N1 mà thí sinh N2 nên biết khi đọc news",
    },
    {
        "id": "co-mai-11",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "JLPT Pre", "topic_id": "JP-14", "concept_name": "tips-reading-skim-scan",
        "sequence": 11,
        "final_draft": "Tips đọc N2-N1 mình thấy học viên rất ít được dạy bài bản: skim + scan technique. Skim = đọc lướt 30 giây để nắm CHỦ ĐỀ + lập trường tác giả. Scan = quét tìm KEYWORD cụ thể từ câu hỏi. Quy trình mình dạy học viên: (1) Đọc câu hỏi trước, gạch chân keyword (tên người, năm, sự vật, từ NEGATIVE). (2) Skim đoạn 1 + đoạn cuối — 90% ý chính nằm 2 đoạn này. (3) Scan đoạn giữa tìm keyword. (4) Đọc kỹ chỉ câu chứa keyword + 1 câu trước-sau. Tổng thời gian/bài 600-800 chữ: 4-5 phút thay vì 8-10 phút đọc tuần tự. Học viên cô áp dụng được 3 tuần thường tăng 5-8 điểm phần Đọc. Ace giáo viên cũng dạy method tương tự cmt cách của mn nha :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-09", "time_rec": "21:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Skim+Scan đọc N2-N1 — học viên cô lên 5-8 điểm sau 3 tuần áp dụng",
    },
    {
        "id": "co-mai-12",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-series-week6-vocabulary-study",
        "sequence": 12,
        "final_draft": "Buddy Mazii — Tuần 6: Phương pháp ôn từ vựng N2-N1 mình thấy hiệu quả nhất sau 9 năm dạy. (1) Học theo CỤM (集合語) thay vì rời. Ví dụ học 'kinh tế' phải có 業績/収益/利益/損失 cùng lúc, không học mỗi 業績. (2) Học theo NGỮ CẢNH thật. Mỗi từ kèm 1 câu thật từ news Nikkei hoặc Asahi (KHÔNG phải câu sách giáo khoa). (3) Spaced Repetition (SRS) — Mazii flashcard hoặc Anki. Set 5/15/30/60 ngày interval. (4) Active recall — viết từ ra giấy KHÔNG nhìn deck mới gọi là nhớ. Đọc lướt deck = ảo giác. (5) Output: viết 1 đoạn văn ngắn dùng 5 từ mới mỗi tuần. Ace học viên thử method này cmt feedback sau 1 tuần nha :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-13", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "[Buddy Mazii — Tuần 6] Method ôn từ vựng N2-N1 — 5 nguyên tắc cô dạy 9 năm",
    },
    {
        "id": "co-mai-13",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "Motivation", "topic_id": "MO-07", "concept_name": "teacher-peer-content-share",
        "sequence": 13,
        "final_draft": "Ace giáo viên tiếng Nhật ơi, mình post topic mình thấy ace giáo viên cũ và mới chúng ta nên chia sẻ với nhau — soạn giáo án, kho bài tập riêng, kinh nghiệm dạy học viên khó (loại tập trung kém, cohort người lớn tuổi, cohort cấp 3). Mình bắt đầu trước: kho bài tập grammar N3-N2 mình build qua 9 năm hiện ~400 bài, mình thường share trong group teachers nhỏ. Nếu ace giáo viên muốn mình export 1 tuần 1 bài lên đây cho cộng đồng, cmt 'có' xuống. Hoặc nếu ace có kho riêng share lại cho mình mình tổng hợp (ghi credit rõ). Mục tiêu: tạo kho bài tập cộng đồng giúp ace giáo viên trẻ vào nghề bớt vất vả buổi đầu :)",
        "hook_angle": "tag-mechanic", "engagement_target": "comment",
        "date_rec": "2026-06-16", "time_rec": "21:30",
        "community_topic": "Tìm gia sư tiếng nhật",
        "post_title": "Ace giáo viên ơi — share kho bài tập grammar N3-N2 cùng nhau, cmt 'có' nha",
    },
    {
        "id": "co-mai-14",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "JLPT Pre", "topic_id": "JP-08", "concept_name": "n1-mau-trong-news-2026",
        "sequence": 14,
        "final_draft": "Mình note 5 mẫu N1 hay xuất hiện trong news Nhật 2026 mà N1 sách 2010 ít đề cập :) (1) ~を皮切りに = 'mở đầu bằng X' — news kinh doanh dùng nhiều khi nói launch event. (2) ~を余儀なくされる = 'buộc phải' — news đại dịch / khủng hoảng. (3) ~を踏まえ = 'dựa trên X' — báo cáo chính sách. (4) ~とあって = 'do là X nên' (pre-existing reason) — news nóng. (5) ~を機に = 'nhân dịp X' — news doanh nghiệp/sự kiện. Ace học viên N1 đang luyện đọc news cmt mẫu nào ace gặp nhiều mà chưa hiểu rõ, mình tổng hợp post sau :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-19", "time_rec": "21:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "5 mẫu N1 trong news Nhật 2026 — sách N1 cũ ít đề cập",
    },
    {
        "id": "co-mai-15",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-series-week7-pronunciation",
        "sequence": 15,
        "final_draft": "Buddy Mazii — Tuần 7: Phát âm tiếng Nhật cho học viên VN — 4 lỗi phổ biến mình thấy. (1) つ phát thành 'tsu' đặc Việt — nên là âm /tsɯ/ (môi không tròn). Tip: kẹp tăm vào răng, đẩy hơi qua. (2) ら hàng phát thành 'ra' kiểu Việt — nên là âm flap /ɾ/ giữa L và R, lưỡi chạm ngắn vòm trên. (3) ふ phát thành 'fu' bằng môi-răng — nên dùng môi-môi, hơi đẩy qua khe môi. (4) Long vowel お vs おう vs おお — học viên hay rút ngắn (おばさん vs おばあさん). Tip: đếm 1 nhịp ngắn, 2 nhịp dài, có thể dùng metronome 80bpm tập. Cô dạy nhiều học viên áp dụng tip 1-2 cải thiện rõ trong 1 tuần. Ace giáo viên có tip phát âm khác cmt mình tổng hợp :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-20", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "[Buddy Mazii — Tuần 7] 4 lỗi phát âm học viên VN hay mắc + tip sửa",
    },
    {
        "id": "co-mai-16",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "JLPT Pre", "topic_id": "JP-04", "concept_name": "n3-quiz-week-difficult-particles",
        "sequence": 16,
        "final_draft": "QUIZ TUẦN 4 — N3 trợ từ ngữ pháp khó. Cô post 5 câu, em nào trả lời cmt 5 đáp án xuống cô tag tên + giải thích từng câu trong reply. (1) 田中さん(__)旅行に行きたい。 a)と b)で c)に. (2) 5 時(__)出かけます。a)に b)で c)が. (3) 友達(__)プレゼントをもらった。a)に b)から c)đều OK. (4) 雨(__)、試合は中止だ。a)で b)に c)から. (5) この本はあなた(__)書いた。a)に b)が c)để. Trợ từ N3 là phần học viên hay điểm thấp nhất vì nuance khó. Cô post quiz đều mỗi 2 tuần, em nào trả lời đủ 4 quiz cô tặng 1 file tổng hợp 50 trợ từ N3-N2 :)",
        "hook_angle": "tag-mechanic", "engagement_target": "comment",
        "date_rec": "2026-06-04", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "[QUIZ TUẦN 4 — N3] 5 câu trợ từ khó — đủ 4 quiz cô tặng file 50 trợ từ",
    },
    {
        "id": "co-mai-17",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "Life in JP", "topic_id": "LJ-07", "concept_name": "japanese-education-culture-difference",
        "sequence": 17,
        "final_draft": "Cô chia sẻ 3 khác biệt văn hóa giáo dục Nhật-Việt từ 9 năm dạy + 6 tháng học tại JP :) (1) Học sinh Nhật ít hỏi trong lớp — họ hỏi sau giờ riêng với giáo viên hoặc bạn cùng lớp. KHÁC học sinh VN giơ tay liên tục. (2) Giáo viên Nhật dạy theo template chặt từ Bộ — ít sáng tạo nhưng đảm bảo đồng đều cả nước. (3) Khen học sinh Nhật rất ít — phần lớn feedback là chỉ chỗ chưa đúng. Học sinh VN cần khen hơn để giữ động lực, nên giáo viên VN dạy học sinh ở phong cách JP cần điều chỉnh — vẫn khen mỗi tiến bộ nhỏ, nhưng cụ thể (KHÔNG nói chung chung 'em giỏi'). Ace giáo viên dạy lâu năm cmt thấy điểm nào đúng/sai :)",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-05-23", "time_rec": "21:30",
        "community_topic": "Văn Hóa Nhật Bản",
        "post_title": "3 khác biệt văn hóa giáo dục JP-VN — 9 năm dạy + 6 tháng học JP cô đúc kết",
    },
    {
        "id": "co-mai-18",
        "persona_id": 5, "persona_name": "Cô Mai", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-series-week8-content-2026",
        "sequence": 18,
        "final_draft": "Buddy Mazii — Tuần 8: 8 từ buzzword Nhật 2026 mình note từ Asahi/Nikkei tháng vừa rồi cho ace học viên N2-N1 + giáo viên cập nhật. (1) 生成AI — generative AI (xuất hiện ~daily news 2025). (2) リスキリング — re-skilling (khóa học chuyển nghề). (3) サステナビリティ — sustainability. (4) ESG経営 — quản trị ESG. (5) ジェンダー平等 — bình đẳng giới (news chính sách). (6) インバウンド消費 — du lịch inbound (post-COVID). (7) DX (デジタル・トランスフォーメーション) — chuyển đổi số (vẫn nóng 2026). (8) 円安 — yên yếu (kinh tế hằng ngày). Ace giáo viên dạy N2-N1 nên thêm vào kho từ 2026 + cập nhật giáo án. Ace học viên muốn từ chuyên ngành cụ thể nào cmt cô làm series riêng :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-11", "time_rec": "21:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "[Buddy Mazii — Tuần 8] 8 buzzword Nhật 2026 — N2-N1 cập nhật giáo án",
    },

    # ============================================================
    # #6 Duc Thang — 6 concepts (Lurker office, voice mature 29 có gia đình)
    # Voice: "em/mình", short 300-450 chars, business JP technical practical, light emoji
    # Topics: JP-07, JP-09 vocab công sở, JP-10, LJ-02 cty Nhật VN, LJ-07 keigo, QA-04
    # ============================================================
    {
        "id": "duc-thang-01",
        "persona_id": 6, "persona_name": "Đức Thắng", "cohort": "cong-viec-tai-vn",
        "pillar": "Life in JP", "topic_id": "LJ-07", "concept_name": "email-keigo-3-levels",
        "sequence": 1,
        "final_draft": "Em chia sẻ 3 mức email keigo báo trễ deadline cho ace cùng làm cty Nhật ạ. Mức 1 đồng nghiệp ngang cấp: '[Tên]さん、お世話になっております。本日のレポート、明日朝までに提出させていただきます。お手数おかけしますが、よろしくお願いいたします。' Mức 2 sếp trực tiếp: thêm '誠に申し訳ございませんが' đầu câu, lý do cụ thể, đề xuất action. Mức 3 sếp lớn / khách hàng: 拝啓 mở đầu, '深くお詫び申し上げます', cam kết rõ deadline mới + biện pháp tránh tái diễn, ký ngắn cuối. Em soạn template Word lưu sẵn dùng đỡ panic. Ace có template khác cmt share nhau :v",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-13", "time_rec": "21:30",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "3 mức email keigo báo trễ deadline — em soạn template lưu sẵn share ace",
    },
    {
        "id": "duc-thang-02",
        "persona_id": 6, "persona_name": "Đức Thắng", "cohort": "cong-viec-tai-vn",
        "pillar": "Hỏi đáp", "topic_id": "QA-04", "concept_name": "nomikai-small-talk-prep",
        "sequence": 2,
        "final_draft": "Tuần này em có nomikai với sếp Nhật + 3 đồng nghiệp Nhật, em panic phần small talk vì lần trước im lặng cả buổi nuốt cơm haizz. Ace có gợi ý 5-7 chủ đề an toàn small talk với người Nhật ngoài việc ăn uống không ạ. Em nghĩ sẽ né: chính trị, lương, gia đình cá nhân. Có thể được: thời tiết, du lịch trong nước, anime/J-pop, thực phẩm vùng (Hokkaido vs Kyushu...), thể thao (sumo? bóng chày?). Ace đã đi nomikai nhiều cmt giúp em với, em note prep từ thứ 5 đến thứ 6 ạ :)",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-20", "time_rec": "21:30",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Nomikai sếp Nhật thứ 6 — 5-7 chủ đề small talk an toàn ace có gợi ý ạ?",
    },
    {
        "id": "duc-thang-03",
        "persona_id": 6, "persona_name": "Đức Thắng", "cohort": "cong-viec-tai-vn",
        "pillar": "JLPT Pre", "topic_id": "JP-09", "concept_name": "vocab-office-30-share",
        "sequence": 3,
        "final_draft": "Em note 30 từ business JP đồng nghiệp Nhật cty em hay dùng share cho ace office worker ôn N3-N2 ạ. Họp + dự án: 議事録, 進捗, 案件, 工程, 納期, 仕様, 要件, レビュー, 承認, 決裁. Email + giao tiếp: 確認, 添付, 送付, ご査収, ご連絡, お疲れ様, よろしく, 早急に, 至急, ご対応. Báo cáo + chỉ tiêu: 業績, 売上, 目標, 達成, 報告, 共有, 課題, 改善, 対策, 検討. Em add deck Mazii rồi, ace có từ thường dùng cty mình cmt thêm em update. Cảm ơn ace :v",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-27", "time_rec": "21:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "30 từ office JP đồng nghiệp em hay dùng — ace cmt thêm từ cty mn nha",
    },
    {
        "id": "duc-thang-04",
        "persona_id": 6, "persona_name": "Đức Thắng", "cohort": "cong-viec-tai-vn",
        "pillar": "Life in JP", "topic_id": "LJ-02", "concept_name": "panasonic-vn-life-share",
        "sequence": 4,
        "final_draft": "Em chia sẻ life làm cty Nhật VN sau 3 năm cho ace đang cân nhắc apply ạ. Ưu: lương ổn (gross 25-32M/tháng tùy level), bảo hiểm tốt, đào tạo bài bản, văn hóa rõ rule (ít mơ hồ). Nhược: làm việc theo template chặt, ít sáng tạo, OT ngầm 1-2h/ngày phổ biến (không trả OT extra), keigo email mệt đầu, nomikai tốn thời gian gia đình. Khuyên ai có gia đình con nhỏ: cân nhắc cty Nhật VN OT + nomikai trước khi sign. Cty em Panasonic ổn nhưng đồng nghiệp 2 cty khác trải nghiệm khác. Ace ai làm Nidec/Honda/Canon VN cmt life của ace cho ae cùng tham khảo nha :)",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-06-03", "time_rec": "21:30",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Life cty Nhật VN sau 3 năm — ưu nhược, ace cty Nidec/Honda/Canon cmt nha",
    },
    {
        "id": "duc-thang-05",
        "persona_id": 6, "persona_name": "Đức Thắng", "cohort": "cong-viec-tai-vn",
        "pillar": "Hỏi đáp", "topic_id": "QA-04", "concept_name": "online-meeting-listening-tip",
        "sequence": 5,
        "final_draft": "Ace cho em hỏi tip nghe họp online tiếng Nhật với ạ :(( em họp video với HQ Tokyo 2 lần/tuần, mỗi lần ~1h, người Nhật nói nhanh chồng tiếng nhau em nghe được ~50%. Em đã thử bật transcript live (Google Meet, Teams) nhưng tiếng Nhật transcript sai khá nhiều. Có ace nào trick gì không, ví dụ xin agenda trước, ngồi gần mic, nhờ ai trong team take note giúp khi em miss? Em đang ở N3 mục tiêu N2 cuối năm, mong họp đỡ panic hơn. Cảm ơn ace nhiều ạ :v",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-06-10", "time_rec": "21:30",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Họp online JP với HQ Tokyo nghe ~50% — ace có tip nào để bắt kịp ạ?",
    },
    {
        "id": "duc-thang-06",
        "persona_id": 6, "persona_name": "Đức Thắng", "cohort": "cong-viec-tai-vn",
        "pillar": "JLPT Pre", "topic_id": "JP-07", "concept_name": "n2-grammar-business-context",
        "sequence": 6,
        "final_draft": "Em note 5 mẫu N2 grammar em hay gặp trong email business + họp ace cùng level ôn ạ. (1) ~に基づき = 'dựa trên' — báo cáo, 'データに基づきご報告いたします'. (2) ~に伴い = 'cùng với' — thay đổi cty, '組織変更に伴い、担当者が変わります'. (3) ~を踏まえ = 'dựa trên (đã cân nhắc)' — báo cáo policy. (4) ~に応じて = 'tùy thuộc vào' — đề xuất linh hoạt. (5) ~の上で = 'sau khi (đã làm)' — quy trình formal, 'ご確認の上、ご返信ください'. Mỗi mẫu em note 1 ví dụ thực từ email cty em. Ace cùng cohort office cmt mẫu khác hay gặp em note tiếp :v",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-17", "time_rec": "21:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "5 mẫu N2 grammar em hay gặp trong email business — ace office cmt thêm",
    },

    # ============================================================
    # #7 Ngoc Anh — 8 concepts (Creator anime, voice Gen Z 19 otaku)
    # Voice: "em/mình/tớ", JP slang otaku heavy, emoji rococo OK (顔文字 JP-style)
    # Topics: JP-06 N3 qua anime, JP-09 vocab anime, OT-01 anime/manga/VTuber, OT-02 idol, QA-01 slang
    # ============================================================
    {
        "id": "ngoc-anh-01",
        "persona_id": 7, "persona_name": "Ngọc Anh", "cohort": "hobby-passion",
        "pillar": "Off-topic", "topic_id": "OT-01", "concept_name": "anime-slang-jujutsu-week",
        "sequence": 1,
        "final_draft": "Fellow otaku ơiii tuần này em xem Jujutsu Kaisen tập mới note được 5 slang anime hay dùng share cho ae fan anime nha :)) (1) 草 (kusa) = lol/lmao trong chat anime/Twitter, KHÔNG phải 'cỏ'. (2) ガチ (gachi) = serious, 'ガチで強い' = mạnh thật. (3) やばい (yabai) = wow/oh no — context tích cực hoặc tiêu cực. (4) 神回 (kamikai) = 'tập thần thánh' — episode hay đến mức 神. (5) ぶっちゃけ (bucchake) = thật ra/honestly — rất casual. Em note hết vô deck Mazii anime slang riêng. Ae nào cũng xem anime cmt slang tuần này note được mn nha (´；ω；`)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-09", "time_rec": "22:00",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "5 slang anime tuần này em note từ Jujutsu Kaisen — 草 ガチ やばい 神回 ぶっちゃけ",
    },
    {
        "id": "ngoc-anh-02",
        "persona_id": 7, "persona_name": "Ngọc Anh", "cohort": "hobby-passion",
        "pillar": "JLPT Pre", "topic_id": "JP-06", "concept_name": "n3-grammar-anime-clip",
        "sequence": 2,
        "final_draft": "Em chia sẻ trick học ngữ pháp N3 qua anime cho ae otaku ngại đọc giáo trình :v Em pick câu nổi tiếng anime + identify mẫu ngữ pháp + làm clip 60s. Ví dụ tuần này: 'お前はもう死んでいる' (Hokuto no Ken) — mẫu ~ている chỉ trạng thái 'đã chết rồi (vẫn đang ở trạng thái chết)'. Hay 'やってみせる' (Mobile Suit Gundam) — ~てみせる = 'tao sẽ làm cho thấy'. Em đăng IG story format clip cắt anime + caption ngữ pháp, 30 follower otaku VN like nhiệt tình :)) Ae fan anime nào muốn em tag 1 anime favorite cmt 'em' xuống em làm tuần sau ⊂(◉‿◉)つ",
        "hook_angle": "tag-mechanic", "engagement_target": "comment",
        "date_rec": "2026-05-16", "time_rec": "22:30",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "Học ngữ pháp N3 qua câu anime — ae cmt 1 anime favorite em làm clip nha",
    },
    {
        "id": "ngoc-anh-03",
        "persona_id": 7, "persona_name": "Ngọc Anh", "cohort": "hobby-passion",
        "pillar": "Off-topic", "topic_id": "OT-01", "concept_name": "vtuber-hololive-stream-vocab",
        "sequence": 3,
        "final_draft": "Tớ vừa stream Hololive đêm qua note 7 slang VTuber chat hay dùng share fellow otaku nha (・ω・) (1) 推し (oshi) = idol/VTuber yêu thích. (2) 推し変 (oshi-hen) = đổi oshi (drama 内輪). (3) 同接 (douseki) = số viewer xem cùng lúc. (4) スパチャ (super chat) = donate có ghi chú. (5) 卒業 (sotsugyo) = 'graduation' = retire khỏi hoạt động (Hololive Coco 2021 cả ngành buồn ぴえん). (6) 神回 (đã giới thiệu post trước). (7) 切り抜き (kirinuki) = clip cắt từ stream dài. Ae fan VTuber Hololive/Nijisanji cmt oshi của mn xuống tớ làm chéo anime VTuber series :))",
        "hook_angle": "tag-mechanic", "engagement_target": "comment",
        "date_rec": "2026-05-23", "time_rec": "23:00",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "7 slang VTuber Hololive chat hay dùng — ae fan VTuber cmt oshi xuống nha",
    },
    {
        "id": "ngoc-anh-04",
        "persona_id": 7, "persona_name": "Ngọc Anh", "cohort": "hobby-passion",
        "pillar": "Hỏi đáp", "topic_id": "QA-01", "concept_name": "anime-slang-meaning-ask",
        "sequence": 4,
        "final_draft": "Ae otaku giúp tớ với (´；ω；`) tớ xem anime mới ra tập tuần này 'Frieren' nhân vật nói câu '勘弁してくれ' tớ đoán nghĩa là 'tha cho tao đi' nhưng search Mazii không thấy có cách dùng cụ thể. Câu này là grammar N3 N2 hay slang anime thuần hả ae? Còn câu '面倒くせえ' (mendokuse) tớ thấy nhiều anime nam dùng — chắc là 'mệt mỏi quá' kiểu casual N3 ね. Ae nào học JP qua anime lâu năm xác nhận giúp tớ + thêm 2-3 câu phim khác hay nói nha mn ✿",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-30", "time_rec": "22:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "勘弁してくれ + 面倒くせえ là grammar N3 hay slang anime ae?",
    },
    {
        "id": "ngoc-anh-05",
        "persona_id": 7, "persona_name": "Ngọc Anh", "cohort": "hobby-passion",
        "pillar": "Off-topic", "topic_id": "OT-02", "concept_name": "nogizaka46-mc-blog-vocab",
        "sequence": 5,
        "final_draft": "Tớ chéo idol nhánh today share ae fan Nogizaka46 / Hololive — 5 từ tớ note từ MC blog 齋藤飛鳥 卒コン ngày 5/5 (cả 推し ngân nga 卒業 nỗi buồn). (1) 卒業 (sotsugyo) — đã giới thiệu post trước. (2) 推しメン (oshimen) = member idol nhóm yêu thích. (3) 内輪ネタ (uchiwaneta) = in-jokes nội bộ fan biết. (4) ガチ恋 (gachikoi) = fan crush thật (sub-cohort fan). (5) 神回 đã có. Ai vừa khóc Asuka 卒コン như tớ cmt '推し' xuống mn nhau khóc cùng huhu T_T fellow Nogi fan + Hololive fan tag nhau gặp nhau ạ ʕ•ᴥ•ʔ",
        "hook_angle": "tag-mechanic", "engagement_target": "comment",
        "date_rec": "2026-06-06", "time_rec": "22:30",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "5 từ idol từ Asuka 卒コン — fan Nogi + Hololive cmt '推し' xuống nhau khóc nha",
    },
    {
        "id": "ngoc-anh-06",
        "persona_id": 7, "persona_name": "Ngọc Anh", "cohort": "hobby-passion",
        "pillar": "JLPT Pre", "topic_id": "JP-09", "concept_name": "vocab-anime-vs-textbook",
        "sequence": 6,
        "final_draft": "Tớ làm so sánh nhỏ vocab anime vs vocab giáo trình Minna cho ae otaku xem tại sao xem anime giúp nhưng KHÔNG ĐỦ cho JLPT :v Anime nói: 飯食う (meshi kuu = ăn cơm casual nam), giáo trình dạy: ご飯を食べます. Anime: 死ね (shine = chết đi — slang gắt), giáo trình: 死にます. Anime: 何だこいつ (nan da koitsu = thằng này gì vậy), giáo trình: この人は何ですか. Vocab anime = casual + masculine + slang. Vocab JLPT = formal + neutral. Học JP qua anime ok cho phản xạ + slang nhưng phải ôn giáo trình song song nếu muốn pass JLPT (đặc biệt phần 文法 + 読解). Ae cũng học qua anime cmt cảm nhận xuống :))",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-06-13", "time_rec": "23:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Vocab anime vs giáo trình Minna — học anime ok nhưng KHÔNG ĐỦ cho JLPT",
    },
    {
        "id": "ngoc-anh-07",
        "persona_id": 7, "persona_name": "Ngọc Anh", "cohort": "hobby-passion",
        "pillar": "Off-topic", "topic_id": "OT-01", "concept_name": "twitter-jp-meme-week",
        "sequence": 7,
        "final_draft": "Twitter JP tuần này có 3 meme đang trend ae otaku follow Twitter JP nắm để hiểu in-jokes nha (´∀｀)♡ (1) 'まじ卍' (maji manji) = 'thật sự là' nhưng bằng emoji 卍 — Gen Z JP siêu casual. (2) 'それな' (sore na) = 'đúng vậy đó' / 'truth' (giống Eng 'true that'). (3) 'ぴえん' (pien) = sad/emotional Gen Z JP — đã viral từ 2020 vẫn dùng 2026. Twitter JP otaku dùng mỗi câu này daily, follow follow follow @ Hololive @ ホロライブ_official học slang nhanh. Ae có meme khác đang trend Twitter JP cmt xuống nhau update :v",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-18", "time_rec": "22:00",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "3 meme Twitter JP đang trend tuần này — まじ卍 それな ぴえん",
    },
    {
        "id": "ngoc-anh-08",
        "persona_id": 7, "persona_name": "Ngọc Anh", "cohort": "hobby-passion",
        "pillar": "Hỏi đáp", "topic_id": "QA-01", "concept_name": "anime-recommendation-n3-level",
        "sequence": 8,
        "final_draft": "Ae otaku rec giúp em mấy anime N3 friendly với ạ ⊂(´• ω •`)つ em đang ở N4-N5 muốn nâng dần qua anime, không quá khó như Frieren cũng không quá kid như Doraemon. Em đã xem: Bocchi the Rock (N4 ok), Spy x Family (đa nhân vật khó), Komi-san (slow ổn N3). Em đang muốn anime: lời thoại tốc độ vừa, từ vựng đời thường (slice-of-life > shonen action toàn 必殺技), không có dialect Kansai mạnh. Ae fan anime senior cmt rec 5 anime fit nha em fap follow danh sách :))",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-26", "time_rec": "22:30",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "Em N4-N5 muốn nâng JP qua anime slice-of-life — ae rec 5 anime fit ạ?",
    },

    # ============================================================
    # #8 Minh Tu — 8 concepts (Helper niche y tế, voice 31 freelance dịch y tế N1)
    # Voice: "mình/tôi", code-switch JP y tế very heavy, ít emoji, structured-leaning
    # Topics: JP-03 Kanji y tế chuyên sâu, JP-09 vocab y khoa, LJ-08 dịch thuật, LJ-04 EPA, QA-07 Buddy
    # ============================================================
    {
        "id": "minh-tu-01",
        "persona_id": 8, "persona_name": "Minh Tú", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-medical-30-kango",
        "sequence": 1,
        "final_draft": "Buddy Mazii y tế #1 — 30 từ 看護用語 cho ace EPA + dịch y tế tham khảo. Cấp triệu chứng phổ thông: 主訴 (chủ tố — than phiền chính), 既往歴 (tiền sử bệnh), 現病歴 (bệnh sử hiện tại), 家族歴 (tiền sử gia đình). Cấp khám: 問診 (hỏi bệnh), 視診 (nhìn), 聴診 (nghe), 触診 (sờ), 打診 (gõ). Cấp xét nghiệm: 血液検査, 尿検査, 心電図, レントゲン, MRI, CT, 超音波. Cấp điều trị: 内服薬, 静脈注射, 点滴, 経管栄養, 手術. Cấp theo dõi: 経過観察, バイタル, 体温, 脈拍, 血圧, 呼吸数, SpO2. Mình note kỹ Hán-Nhật khác Hán-Việt rất nhiều — VD 主訴 Hán-Việt 'chủ tố' nghe lạ tai, đừng dịch tay. Ace EPA cmt từ chuyên ngành cụ thể nào muốn deep mình series riêng.",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-11", "time_rec": "22:00",
        "community_topic": "Y Tế",
        "post_title": "[Buddy y tế #1] 30 từ 看護用語 EPA cần biết — Hán-Nhật khác Hán-Việt",
    },
    {
        "id": "minh-tu-02",
        "persona_id": 8, "persona_name": "Minh Tú", "cohort": "chuyen-nghiep-n1",
        "pillar": "Life in JP", "topic_id": "LJ-08", "concept_name": "glossary-medical-build-cat",
        "sequence": 2,
        "final_draft": "Mình chia sẻ cách build glossary y tế Nhật-Việt sau 6 năm dịch cho ace freelance dịch + EPA tham khảo. Tool: Excel + Trados Studio (TM bộ nhớ dịch). Cấu trúc Excel 6 cột: JP term, Phát âm, JP định nghĩa, EN term (cross-check), VN term, Source paper. Mỗi term mình note source paper Nikkei Medical / Igaku Shoin. Sau 6 năm tích lũy ~3,400 term — covered ~85% paper y khoa thường gặp. Trados import 1 lần, mỗi paper mới chỉ cần dịch 15% từ chưa có. Mảng chuyên sâu mình chia subset: 病理学 (~600), 薬理学 (~500), 内科 (~700), 外科 (~600), 看護 (~400), 公衆衛生 (~600). Ace dịch y tế khác build ra sao cmt mình so chéo, có thể partner build glossary cộng đồng dịch y tế VN :)",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-18", "time_rec": "22:00",
        "community_topic": "Y Tế",
        "post_title": "Build glossary y tế Nhật-Việt sau 6 năm dịch — Excel + Trados, 3.4K term",
    },
    {
        "id": "minh-tu-03",
        "persona_id": 8, "persona_name": "Minh Tú", "cohort": "chuyen-nghiep-n1",
        "pillar": "JLPT Pre", "topic_id": "JP-09", "concept_name": "vocab-byorigaku-niche-20",
        "sequence": 3,
        "final_draft": "20 thuật ngữ 病理学 mà N1 thường KHÔNG biết — niche y khoa cho ace dịch y tế / EPA mảng病理 tham khảo. (1) 細胞学 (saibogaku — tế bào học). (2) 組織学 (soshikigaku — mô học). (3) 良性 (ryosei — lành tính), 悪性 (akusei — ác tính). (4) 浸潤 (shinjun — xâm lấn). (5) 転移 (ten'i — di căn). (6) 病変 (byohen — tổn thương bệnh lý). (7) 壊死 (eshi — hoại tử). (8) 萎縮 (ishuku — teo). (9) 肥大 (hidai — phì đại). (10) 化生 (kasei — chuyển sản). (11) 異形成 (ikei sei — loạn sản). (12) 病理組織診断 (byori soshiki shindan — chẩn đoán mô bệnh học). (13-20) thêm 8 từ kèm Vietnamese trong reply. Ace nào học chuyên 病理 / dịch sâu y tế cmt từ specific muốn deep nhau tổng hợp.",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-25", "time_rec": "22:00",
        "community_topic": "Y Tế",
        "post_title": "20 thuật ngữ 病理学 niche — N1 thường KHÔNG biết, ace dịch sâu cần",
    },
    {
        "id": "minh-tu-04",
        "persona_id": 8, "persona_name": "Minh Tú", "cohort": "chuyen-nghiep-n1",
        "pillar": "Life in JP", "topic_id": "LJ-08", "concept_name": "translation-medical-paper-flow",
        "sequence": 4,
        "final_draft": "Mình chia sẻ flow dịch 1 paper y khoa Nhật → Việt cho ace freelance đang vào nghề tham khảo. Bước 1 (10%): đọc abstract + conclusion để nắm thông điệp chính, KHÔNG dịch ngay. Bước 2 (15%): scan từ chuyên ngành chưa biết, lookup glossary có sẵn, từ mới note vào Trados TM. Bước 3 (50%): dịch tuần tự, ưu tiên sense-by-sense KHÔNG word-by-word — câu Nhật dài thường tách thành 2-3 câu Việt. Bước 4 (15%): proofread, check terminology consistency (nhờ Trados QA). Bước 5 (10%): review tổng — đọc lại bản Việt một lần để đảm bảo flow tự nhiên + đúng register y khoa. Tổng paper ~3000 từ Nhật ~1.5-2 ngày. Ace dịch y tế cmt flow của mn hoặc khác biệt nha mình so chéo.",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-06-01", "time_rec": "22:00",
        "community_topic": "Y Tế",
        "post_title": "Flow dịch 1 paper y khoa Nhật → Việt sau 6 năm — 5 bước 1.5-2 ngày",
    },
    {
        "id": "minh-tu-05",
        "persona_id": 8, "persona_name": "Minh Tú", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-medical-vocab-yakurigaku",
        "sequence": 5,
        "final_draft": "Buddy Mazii y tế #2 — 25 thuật ngữ 薬理学 (dược lý) cho ace EPA / dược / dịch y tế. Tác động dược: 薬効 (yakuko — tác dụng), 副作用 (fukusayo), 有害事象 (yugai jisho — biến cố bất lợi), 禁忌 (kinki — chống chỉ định), アレルギー反応, 過敏症 (kabinsho — phản ứng quá mẫn). Liều dùng: 用法 (yoho), 用量 (yoryo), 投与経路 (toyo keiro — đường dùng), 服薬指導 (fukuyaku shido). Phân loại thuốc: 内服薬 (uống), 注射薬 (tiêm), 外用薬 (bôi), 坐薬 (đặt). Tương tác: 薬物相互作用 (yakubutsu sogo sayo), 配合禁忌 (haigo kinki). Theo dõi: 血中濃度 (kecchu nodo), 治療指数 (chiryo shisu), 半減期 (hangenki). Mình note 50+ thuật ngữ dược lý đầy đủ trong Trados TM, ace dược / EPA dịch sang VN cmt thuật ngữ khó nhau giải đáp.",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-08", "time_rec": "22:00",
        "community_topic": "Y Tế",
        "post_title": "[Buddy y tế #2] 25 thuật ngữ 薬理学 — ace EPA/dược/dịch y tế cần biết",
    },
    {
        "id": "minh-tu-06",
        "persona_id": 8, "persona_name": "Minh Tú", "cohort": "chuyen-nghiep-n1",
        "pillar": "JLPT Pre", "topic_id": "JP-03", "concept_name": "kanji-medical-radicals-pattern",
        "sequence": 6,
        "final_draft": "Mẹo nhớ Kanji y khoa qua bộ thủ — chia sẻ cho ace EPA / điều dưỡng đang vướng giai đoạn này. (1) Bộ 疒 (yamai — bệnh) bao gồm: 病, 癌, 痛, 痺, 痕, 痰, 疲, 痩, 疾. Hầu như mọi Kanji bệnh đều chứa bộ này. (2) Bộ 月 (nguyệt = nhục — thịt) trong Kanji bộ phận cơ thể: 肝 (gan), 腎 (thận), 肺 (phổi), 胃 (dạ dày), 腸 (ruột), 膵 (tụy). Lưu ý: 月 ở vị trí trái = nhục, KHÁC 月 mặt trăng (vị trí phải/trên). (3) Bộ 血 trong Kanji liên quan máu: 血, 血管, 出血. Học theo bộ thủ + grouping → tốc độ học nhanh hơn 3 lần thuộc rời. Mình áp dụng dạy mấy bạn EPA mới, 1 tuần thuộc 50 Kanji y khoa thay vì 20. Ace EPA / điều dưỡng cmt thấy method nào hiệu quả share nhau.",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-15", "time_rec": "22:00",
        "community_topic": "Y Tế",
        "post_title": "Mẹo nhớ Kanji y khoa qua bộ thủ — học theo nhóm tốc 3 lần",
    },
    {
        "id": "minh-tu-07",
        "persona_id": 8, "persona_name": "Minh Tú", "cohort": "chuyen-nghiep-n1",
        "pillar": "Life in JP", "topic_id": "LJ-04", "concept_name": "freelance-translation-rate-jp-vn",
        "sequence": 7,
        "final_draft": "Chia sẻ rate freelance dịch y tế JP-VN cho ace cùng nghề tham khảo (số liệu của mình + 4 đồng nghiệp dịch lâu năm tổng hợp). Junior 1-2 năm: 200-280 yên/từ Nhật (~35-50K VND/từ). Mid 3-5 năm: 280-380 yên/từ. Senior 5+ năm chuyên ngành: 380-500 yên/từ với paper sâu, có thể lên 600 yên/từ với clinical trial protocol (cực niche). Cty trung gian (lo dispatch + thanh toán) lấy 25-35% commission, dịch trực tiếp client mạnh hơn nhưng cần có network. Khối lượng tốt cho freelance senior: ~1500-2200 từ/ngày. Mình suốt 3 năm gần đây trung bình 25-30 paper/tháng, doanh thu ổn 35-45M/tháng. Ace dịch nói chung (không chỉ y tế) cmt rate của mn xuống mn nhau update con số nha.",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-06-13", "time_rec": "22:00",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Rate freelance dịch y tế JP-VN — junior/mid/senior, 35-45M/tháng senior",
    },
    {
        "id": "minh-tu-08",
        "persona_id": 8, "persona_name": "Minh Tú", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-medical-clinical-trial",
        "sequence": 8,
        "final_draft": "Buddy Mazii y tế #3 — 20 thuật ngữ 治験 (clinical trial) cho ace dịch / EPA chuyên sâu. (1) 第I相試験 (giai đoạn I), 第II相, 第III相, 第IV相 (post-marketing). (2) 治験責任医師 (PI), 治験コーディネーター (CRC). (3) インフォームドコンセント (informed consent), 同意書. (4) 被験者 (đối tượng tham gia), 治験薬, プラセボ (placebo). (5) 主要評価項目 (primary endpoint), 副次評価項目 (secondary endpoint). (6) ランダム化 (randomization), 盲検 (blinding), 二重盲検 (double-blind). (7) 有害事象 (adverse event), 重篤 (serious AE). (8) 治験実施計画書 (protocol), 症例報告書 (case report form). Clinical trial là mảng dịch khó nhất nhưng rate cao nhất. Ace freelance senior nào đã dịch protocol clinical trial cmt note nha, xây buddy series chuyên sâu mảng này.",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-19", "time_rec": "22:00",
        "community_topic": "Y Tế",
        "post_title": "[Buddy y tế #3] 20 thuật ngữ 治験 clinical trial — mảng dịch rate cao nhất",
    },

    # ============================================================
    # #9 Hoang Nam — 10 concepts (Helper business, voice 33 PM remote N1)
    # Voice: "mình/tôi", senior insightful, JP business heavy, ít emoji, long-form OK
    # Topics: JP-08 N1 advanced, JP-09 buzzword business 2026, LJ-03 cty Nhật Tokyo, LJ-07 keigo, LJ-08 PM/IT, QA-07 Buddy business
    # ============================================================
    {
        "id": "hoang-nam-01",
        "persona_id": 9, "persona_name": "Hoàng Nam", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-business-interview-5",
        "sequence": 1,
        "final_draft": "Buddy Mazii business #1 — 5 câu hỏi 90% được hỏi khi phỏng vấn cty Nhật cho ace business / IT / kế toán cohort 27-35. (1) 自己紹介を3分でお願いします (3 phút giới thiệu). Tip: structure 'present role → past achievement → future motivation'. KHÔNG đọc CV. (2) なぜ当社を志望されたのですか (lý do apply). Tip: nghiên cứu kỹ company values + 1 specific case của họ trên Nikkei. (3) これまでの一番の困難は何ですか (khó khăn lớn nhất). Tip: STAR framework + cách giải quyết, KHÔNG nói 'không có'. (4) 弊社で何を成し遂げたいですか (muốn đạt gì tại đây). Tip: align với business plan của họ 1-3 năm tới. (5) 質問はありますか (có hỏi không). Tip: BẮT BUỘC có 2-3 câu hỏi sâu, không hỏi = mất điểm nặng. Ace đã phỏng vấn cmt câu hỏi khó khác để mình tổng hợp series 2.",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-10", "time_rec": "21:00",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "[Buddy business #1] 5 câu phỏng vấn cty Nhật — 90% hỏi, 27-35 cần",
    },
    {
        "id": "hoang-nam-02",
        "persona_id": 9, "persona_name": "Hoàng Nam", "cohort": "chuyen-nghiep-n1",
        "pillar": "Life in JP", "topic_id": "LJ-03", "concept_name": "remote-pm-tokyo-from-vn",
        "sequence": 2,
        "final_draft": "Mình làm remote PM cho cty SaaS Nhật từ Hà Nội 2 năm chia sẻ thuế thu nhập 2 chiều cho ace cùng remote / freelance Nhật quan tâm. Cty mình base Tokyo, mình resident VN. Cấu trúc: cty trả gross JPY transfer về account Nhật mình mở (Sumishin SBI), tự chuyển VND theo tháng. Thuế Nhật: nguồn thu nhập từ cty Nhật + resident ngoài Nhật → bị 20.42% withholding tax tại nguồn (源泉徴収). Thuế VN: thu nhập đã chịu thuế Nhật → tax credit, KHÔNG bị double tax (Hiệp định tránh đánh thuế hai lần JP-VN ký từ 1995). Phải khai thuế VN hàng năm với hồ sơ withholding cert từ cty. Mình thuê accountant VN $100/tháng làm hộ. Net về tay ~75% gross. Ace remote cty Nhật cmt mn cấu trúc thuế thế nào nha mình so chéo.",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-17", "time_rec": "21:30",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Remote PM cty Nhật từ HN — thuế 2 chiều, net 75% gross sau 2 năm",
    },
    {
        "id": "hoang-nam-03",
        "persona_id": 9, "persona_name": "Hoàng Nam", "cohort": "chuyen-nghiep-n1",
        "pillar": "JLPT Pre", "topic_id": "JP-09", "concept_name": "buzzword-business-2026",
        "sequence": 3,
        "final_draft": "8 buzzword business JP 2026 mình note từ Nikkei + Off Topic JP podcast cho ace business cohort cập nhật. (1) 生成AI (seisei AI — generative AI) — daily news, đã chuyển từ buzz sang mainstream. (2) リスキリング (re-skilling) — chính sách chính phủ thúc đẩy 2025-2030. (3) サステナビリティ + ESG経営 — quản trị bền vững, mỗi cty top phải có report. (4) 人的資本経営 (jin-teki shihon keieı — human capital management) — Nikkei dùng nhiều cuối 2025. (5) DX (デジタル・トランスフォーメーション) — vẫn nóng, đặc biệt SME. (6) インバウンド消費 — du lịch inbound boom. (7) 円安 — yên yếu vẫn topic kinh tế hằng ngày. (8) ジェンダー平等 — chính sách bình đẳng giới. Ace business cohort cập nhật vào lexicon ngay. Mình post deep dive 1 buzzword/tuần nếu có 5 ace muốn — cmt 'có' xuống.",
        "hook_angle": "tag-mechanic", "engagement_target": "comment",
        "date_rec": "2026-05-24", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "8 buzzword business JP 2026 — Nikkei + Off Topic, ace cmt 'có' deep dive nha",
    },
    {
        "id": "hoang-nam-04",
        "persona_id": 9, "persona_name": "Hoàng Nam", "cohort": "chuyen-nghiep-n1",
        "pillar": "Life in JP", "topic_id": "LJ-07", "concept_name": "japanese-meeting-culture-decision",
        "sequence": 4,
        "final_draft": "Insight văn hóa họp + ra quyết định cty Nhật cho ace business cohort apply. Khác biệt cốt lõi với startup Mỹ/EU: cty Nhật có 根回し (nemawashi — ngầm align trước họp). Quy trình thực tế: 1 ý tưởng → trao đổi 1-1 với mỗi stakeholder → align → mới đưa vào họp chính. Họp chính chỉ là CONFIRM, KHÔNG phải debate. Ace từ Mỹ/EU thường shock vì họp Mỹ debate gắt + decide tại bàn, họp Nhật như 'kịch'. Tip cho ace mới onsite: KHÔNG bỏ qua nemawashi — trao đổi với mỗi stakeholder trước. Hỏi 'お忙しいところ恐れ入りますが、ちょっとご相談したいことがあるのですが' qua Teams chat 1-1. Mình mất 6 tháng đầu mới hiểu rule này, sau đó việc trôi mượt hơn rất nhiều. Ace remote / onsite cty Nhật cmt nemawashi của mn ra sao nha.",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-05-31", "time_rec": "21:30",
        "community_topic": "Văn Hóa Nhật Bản",
        "post_title": "根回し — họp Nhật chỉ là CONFIRM, debate qua nemawashi 1-1 trước",
    },
    {
        "id": "hoang-nam-05",
        "persona_id": 9, "persona_name": "Hoàng Nam", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-business-keigo-email",
        "sequence": 5,
        "final_draft": "Buddy Mazii business #2 — 5 mẫu email keigo cao cấp cho ace business cohort senior level (PM, Lead, Sales với client Nhật). (1) Mở email với client cấp cao: '平素より大変お世話になっております。[Cty]の[Tên]でございます。' KHÁC '[Tên]です' của junior. (2) Đính kèm tài liệu: 'お手数ではございますが、添付資料をご査収のほど、よろしくお願い申し上げます'. (3) Báo deadline trễ: 'ご報告が遅くなり、誠に申し訳ございません. 進捗状況は以下のとおりでございます'. (4) Đề xuất họp: 'お打ち合わせのお時間を頂戴できればと存じますが、ご都合いかがでしょうか'. (5) Đóng email: 'ご多忙のところ恐縮ですが、何卒よろしくお願い申し上げます'. Mỗi mẫu mình note + variant ngắn cho 同僚 trong reply. Ace senior cmt mẫu khác hay dùng share cộng đồng.",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-07", "time_rec": "21:00",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "[Buddy business #2] 5 mẫu email keigo cao cấp — PM/Lead với client JP",
    },
    {
        "id": "hoang-nam-06",
        "persona_id": 9, "persona_name": "Hoàng Nam", "cohort": "chuyen-nghiep-n1",
        "pillar": "JLPT Pre", "topic_id": "JP-08", "concept_name": "n1-grammar-news-business",
        "sequence": 6,
        "final_draft": "5 mẫu N1 grammar đặc biệt phổ biến trong news business JP 2026. (1) ~を皮切りに = 'mở đầu bằng', news IPO + launch event. 'Anycolor社のIPOを皮切りに、VTuber業界の上場ラッシュが続いた'. (2) ~を余儀なくされる = 'buộc phải', news khủng hoảng. '円安により事業計画の見直しを余儀なくされた'. (3) ~を踏まえ = 'dựa trên', báo cáo chính sách. '新法を踏まえ、コンプライアンス体制を強化'. (4) ~に他ならない = 'không gì khác ngoài', emphasis. 'これは経営陣の判断ミスに他ならない'. (5) ~とあって = 'do là X nên', news context. '春闘とあって、各社労組が賃上げを要求'. Ace business cohort đọc Nikkei daily nên thuộc 5 mẫu này — mỗi tuần ít nhất gặp 3-4 lần. Cmt mẫu khác hay gặp share series tới.",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-14", "time_rec": "21:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "5 mẫu N1 grammar trong news business JP 2026 — đọc Nikkei phải biết",
    },
    {
        "id": "hoang-nam-07",
        "persona_id": 9, "persona_name": "Hoàng Nam", "cohort": "chuyen-nghiep-n1",
        "pillar": "Life in JP", "topic_id": "LJ-08", "concept_name": "saas-pm-jp-vn-cross-cultural",
        "sequence": 7,
        "final_draft": "Insight cross-cultural PM SaaS Nhật-VN từ 2 năm remote — cho ace IT business cohort tham khảo. Khác biệt phong cách work: (1) Nhật document EXTREMELY detailed — spec 1 feature 30-50 trang trước code, JS startup chỉ 3-5 trang. (2) Decision Nhật chậm hơn 2-3 lần (do nemawashi) nhưng implement nhanh hơn 1.5x do mọi người đã align. (3) Engineer Nhật ít push back trong họp nhưng pushback offline (Slack DM, 飲み会). Tip cho PM VN làm với team JP: TĂNG document, KHÔNG SHORTCUT. Có 1-1 mỗi tuần với engineer JP để bắt pushback offline. Lead retro 2 tuần/lần với template JP-friendly (Keep / Problem / Try thay vì Liked / Lacked / Learned). Sau 2 năm áp dụng team velocity ổn, NPS engineer 8.5/10. Ace PM IT VN làm với cty Nhật cmt experience mn nha.",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-06-10", "time_rec": "21:30",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Cross-cultural PM SaaS JP-VN sau 2 năm — 3 khác biệt + tip thực chiến",
    },
    {
        "id": "hoang-nam-08",
        "persona_id": 9, "persona_name": "Hoàng Nam", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-business-conversation-restart",
        "sequence": 8,
        "final_draft": "Buddy Mazii business #3 — restart phản xạ N1 sau 2 năm về VN. Vấn đề mình thấy ở cohort 27-35 đã onsite Nhật, sau về VN 1-2 năm thì keigo + business JP rỉ rất nhanh. Cách mình duy trì: (1) Nikkei Subscription daily — đọc 30 phút sáng cà phê, scan headlines + đọc kỹ 2 article ngành SaaS/PM. (2) Off Topic JP podcast 30 phút commute. (3) 1-1 với colleague Nhật weekly — thực tế giữ business JP nhất, không thay được. (4) Mỗi tháng 1 buổi nomikai online (90 phút Zoom với 3-5 colleague Nhật + 1 chai bia mỗi bên) — keep informal JP + relationship. (5) JLPT review level — không thi nhưng làm 1 mock N1 mỗi quý self-check. Ace 27-35 đã từng onsite cmt cách giữ business JP của mn xuống tổng hợp series.",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-18", "time_rec": "21:30",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "[Buddy business #3] Giữ business JP sau 2 năm về VN — 5 routine mình duy trì",
    },
    {
        "id": "hoang-nam-09",
        "persona_id": 9, "persona_name": "Hoàng Nam", "cohort": "chuyen-nghiep-n1",
        "pillar": "Life in JP", "topic_id": "LJ-03", "concept_name": "japanese-startup-vs-traditional-jp",
        "sequence": 9,
        "final_draft": "Phân biệt 2 thế giới làm việc Nhật cho ace cân nhắc apply: 大手 (traditional) vs スタートアップ. 大手 (Toyota, Sony, Mitsubishi...): salary fixed cao 700-900万 entry senior, OT trả thật, lifetime employment, slow promotion 5-10 năm/level, formal keigo, mandatory 飲み会, work-life balance phụ thuộc bộ phận. スタートアップ Tokyo (Mercari, Smart HR, Yappli, LayerX...): salary base 600-800 + stock option potential 1-3x, OT ngầm thường có, promotion 1-3 năm/level, casual keigo (お疲れ様 + さん nhưng skip '様'), 飲み会 ít hơn, remote work 2-3 ngày/tuần. Cohort 27-35 mình thấy: lifestyle modern + flexibility → startup; predictable career + safety → 大手. Mình về VN remote PM cty SaaS startup style → fit hơn nhiều. Ace nào đang phân vân cmt cohort + ngành mình input thêm.",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-05-27", "time_rec": "21:00",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "大手 vs スタートアップ Tokyo — salary, OT, văn hóa, work-life — cohort 27-35 chọn gì",
    },
    {
        "id": "hoang-nam-10",
        "persona_id": 9, "persona_name": "Hoàng Nam", "cohort": "chuyen-nghiep-n1",
        "pillar": "Hỏi đáp", "topic_id": "QA-07", "concept_name": "buddy-business-jp-news-curated",
        "sequence": 10,
        "final_draft": "Buddy Mazii business #4 — Curated news source JP cho ace business cohort 27-35 cập nhật mà không tốn 2-3h/ngày. (1) 日経電子版 (Nikkei Digital — paid 4,277 yên/tháng) — gold standard cho business news Nhật. Tip: chỉ đọc Top Stories + 1 ngành theo dõi. (2) NHK ビジネス (free) — overview tốt, ngắn gọn 5-7 phút clip. (3) Off Topic JP podcast (free) — 2 host Tokyo discuss tech / startup tuần. (4) NewsPicks JP (paid) — community + curation, comment Vietnamese-friendly. (5) MoneyForward Magazine (free) — financial literacy + business case. Stack mình dùng: Nikkei sáng (30p) + Off Topic commute (30p) + NewsPicks tối quick scan (15p). Total 75p/ngày, đủ cập nhật mainstream business + 1 ngành sâu. Ace business cohort cmt source khác recommend tổng hợp series.",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-17", "time_rec": "21:00",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "[Buddy business #4] Curated news JP — 75p/ngày đủ cập nhật business + 1 ngành",
    },

    # ============================================================
    # #10 Thu Hang — 14 concepts (Asker+Sharer đoàn tụ, voice 28 vợ trẻ pre-departure)
    # Voice: "em/mình/chị", basic vocab, light emoji :(( huhu T_T :v
    # Topics: JP-01 hiragana, JP-04 N5, JP-09 đời thường, LJ-06 Osaka, LJ-05 visa đoàn tụ,
    #         MO-02 cô đơn, QA-03 đời sống, QA-05 tâm sự, QA-01 entry
    # ============================================================
    {
        "id": "thu-hang-01",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "Hỏi đáp", "topic_id": "QA-05", "concept_name": "vợ-việt-osaka-9-month",
        "sequence": 1,
        "final_draft": "Mn ơi em xin chào ạ :)) em là Thu Hằng 28 tuổi vừa cưới chồng (chồng đang du học PhD Osaka), em đang ở SG còn 9 tháng nữa bay sang đoàn tụ. Em zero base tiếng Nhật mới biết hiragana, từ giờ tới ngày bay em mục tiêu N4 + biết giao tiếp đời thường tại Osaka. Em rất lo mn ơi — học một mình không có bạn, sợ qua bên đó cô đơn (chồng đi lab cả ngày), thủ tục ku-yakusho không biết tiếng. Có chị nào cũng vợ Việt theo chồng sang Nhật cmt 'em' xuống cho em biết mn không cô đơn ạ huhu T_T mn lập group chat tiếng Việt cùng học không ạ?",
        "hook_angle": "vulnerability", "engagement_target": "comment",
        "date_rec": "2026-05-06", "time_rec": "14:30",
        "community_topic": "Du Học Nhật Bản",
        "post_title": "Em vợ Việt 9 tháng nữa sang Osaka đoàn tụ — chị nào cmt 'em' lập group nha",
    },
    {
        "id": "thu-hang-02",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "Hỏi đáp", "topic_id": "QA-01", "concept_name": "hiragana-tu-hoc-1-thang-help",
        "sequence": 2,
        "final_draft": "Mn ơi em mới tự học hiragana được 1 tháng qua YouTube + app Mazii ạ :(( em thuộc được khoảng 30/46 chữ rồi nhưng mấy chữ ね と わ や ら ろ vẫn nhầm hoài, đặc biệt chữ ね với わ em viết ra trông giống nhau quá. Có chị/anh nào đã tự học giai đoạn này chỉ em mẹo phân biệt với ạ. Em ngày nào cũng tập viết 1 trang giấy mà không có ai sửa nên không biết em viết đúng nét đầu nét đuôi chưa, hơi nản huhu. Em cảm ơn mn ạ T_T",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-09", "time_rec": "14:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Em tự học hiragana 1 tháng — ね わ ら ろ vẫn nhầm, chị nào chỉ em với ạ",
    },
    {
        "id": "thu-hang-03",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "Hỏi đáp", "topic_id": "QA-03", "concept_name": "first-day-osaka-bank-account",
        "sequence": 3,
        "final_draft": "Mn ơi em hỏi ạ :(( em sang Osaka tháng 9 việc đầu tiên là mở tài khoản ngân hàng + đăng ký sim + đăng ký 住民登録 ku-yakusho. Em đọc fb thấy nhiều chị bảo phải tự đi 1 mình vì chồng đi lab — em sợ vì em zero tiếng Nhật. Có chị vợ Việt nào ở Osaka rồi share giúp em 3 thứ ạ: 1 ngân hàng nào dễ mở cho người mới sang (em đoán 三井住友 hay UFJ?), 2 sim nào rẻ + speak English ok cho người mới (LINEモバイル? IIJmio?), 3 thủ tục ku-yakusho cần gì + có người nói tiếng Anh không ạ. Em chuẩn bị từ giờ cho đỡ panic ngày sang :))",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-13", "time_rec": "14:30",
        "community_topic": "Cuộc sống hàng ngày ở Nhật Bản",
        "post_title": "Tháng 9 sang Osaka — ngân hàng, sim, ku-yakusho — chị vợ Việt giúp em ạ",
    },
    {
        "id": "thu-hang-04",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "Motivation", "topic_id": "MO-02", "concept_name": "cô-đơn-tự-học-bạn-cùng",
        "sequence": 4,
        "final_draft": "Em xin tâm sự mn ơi :(( em ở SG, chồng đã sang Osaka từ 4 tháng trước, em đang đếm từng ngày mong gặp lại. Tự học tiếng Nhật một mình ở phòng trọ tối nào cũng buồn, không có ai động viên, lúc bí ngữ pháp không biết hỏi ai. Bố mẹ em ở quê không hiểu sao em đang ngon nghề khách sạn lại nghỉ để học JP đi đoàn tụ. Có chị nào cũng đã trải qua giai đoạn pre-departure cô đơn này không ạ huhu, chị đã làm gì để vượt qua ạ. Em cần peer support thật sự, không phải lời khuyên kiểu 'cố lên' chung chung T_T",
        "hook_angle": "vulnerability", "engagement_target": "comment",
        "date_rec": "2026-05-16", "time_rec": "21:30",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "Em đếm từng ngày sang Osaka — pre-departure cô đơn, chị nào từng trải ạ",
    },
    {
        "id": "thu-hang-05",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "Hỏi đáp", "topic_id": "QA-03", "concept_name": "khám-bệnh-osaka-tieng-anh",
        "sequence": 5,
        "final_draft": "Mn ơi em hỏi tế nhị xíu ạ :(( em sắp sang Osaka, sức khỏe phụ nữ em hơi yếu, sợ qua bên đó ốm phải đi BV không biết tiếng Nhật. Có chị vợ Việt nào đã đi khám BV Osaka rồi chia sẻ giúp em ạ — bệnh viện nào có bác sĩ nói tiếng Anh hoặc có thông dịch viên không, thủ tục bảo hiểm 国民健康保険 thế nào, em có cần mang theo gì từ VN không (giấy tờ y tế cũ chẳng hạn). Em không biết tiếng Nhật nên rất lo. Em cảm ơn ace nhiều ạ huhu T_T",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-20", "time_rec": "14:30",
        "community_topic": "Y Tế",
        "post_title": "Khám BV Osaka không biết tiếng Nhật — chị vợ Việt giúp em với ạ huhu",
    },
    {
        "id": "thu-hang-06",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "Life in JP", "topic_id": "LJ-06", "concept_name": "20-cau-tuan-dau-osaka",
        "sequence": 6,
        "final_draft": "Em note 20 câu tiếng Nhật phải biết tuần đầu sang Osaka theo lời các chị vợ Việt fb + chồng em truyền lại :)) Chào: おはようございます (sáng), こんにちは (trưa), こんばんは (tối). Cảm ơn xin lỗi: ありがとうございます, すみません. Tự giới thiệu: はじめまして, [Tên]です, よろしくお願いします. Cửa hàng: いくらですか (bao nhiêu), カードで払えますか (trả thẻ được không), 袋ください (xin túi). Hỏi đường: 駅はどこですか, トイレはどこですか. Khẩn cấp: 助けてください, わかりません, 日本語が話せません. Em note hết vào sổ tay mang theo + add deck Mazii. Chị vợ Việt nào ở Osaka rồi cmt thêm câu hay dùng mn nha mn cùng note :))",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-05-23", "time_rec": "14:30",
        "community_topic": "Cuộc sống hàng ngày ở Nhật Bản",
        "post_title": "20 câu tiếng Nhật tuần đầu sang Osaka — em note share, chị nào thêm cmt nha",
    },
    {
        "id": "thu-hang-07",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "Hỏi đáp", "topic_id": "QA-01", "concept_name": "minna-vs-genki-cho-zero",
        "sequence": 7,
        "final_draft": "Mn cho em hỏi ạ :)) em zero base đang chọn giáo trình tự học giữa Minna no Nihongo với Genki, mỗi cuốn ~700K. Em google thấy: Minna 50 bài lecture + bài tập, dạy bằng tiếng Nhật là chính (tiếng Anh phần giải thích riêng); Genki 23 bài, dạy bằng tiếng Anh nhiều hơn, có context đời thường + manga style. Em là vợ trẻ tự học một mình + đoàn tụ Osaka, chị nào tự học từ zero đã dùng 1 hoặc 2 cuốn cho em xin lời khuyên với ạ. Em đoán Genki phù hợp tự học hơn vì có tiếng Anh nhưng nghe các chị du học bảo Minna chuẩn cho ai sang Nhật lâu dài. Mn giúp em với :))",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-05-27", "time_rec": "14:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Zero base chọn Minna hay Genki — chị nào tự học rồi giúp em với ạ",
    },
    {
        "id": "thu-hang-08",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "Life in JP", "topic_id": "LJ-05", "concept_name": "visa-doan-tu-flow-2026",
        "sequence": 8,
        "final_draft": "Em chia sẻ flow visa đoàn tụ vợ-chồng (家族滞在 visa) cập nhật T5/2026 cho ace cùng pre-departure ạ. Bước 1: chồng em ở Osaka nộp 在留資格認定証明書 (COE) tại Nyukan Osaka — yêu cầu giấy đăng ký kết hôn dịch công chứng + bằng chứng tài chính chồng (lương + scholarship). Mất ~1-3 tháng. Bước 2: chồng em gửi COE bản gốc về VN cho em (DHL ~1 tuần). Bước 3: em mang COE + hộ chiếu + form đến ĐSQ Nhật HCM, mất 5-10 ngày. Bước 4: nhận visa, book vé, bay. Tổng từ lúc nộp COE đến lúc bay ~3-5 tháng. Em đang ở bước 2 chờ COE. Ace nào cùng quy trình cmt phase đang ở mn nhau update nha :))",
        "hook_angle": "story", "engagement_target": "comment",
        "date_rec": "2026-05-30", "time_rec": "14:30",
        "community_topic": "Du Học Nhật Bản",
        "post_title": "Visa 家族滞在 đoàn tụ T5/2026 — em đang ở bước 2 chờ COE, ace cmt phase",
    },
    {
        "id": "thu-hang-09",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "JLPT Pre", "topic_id": "JP-01", "concept_name": "hiragana-katakana-1-month-progress",
        "sequence": 9,
        "final_draft": "Em update progress sau 1 tháng tự học mn ơi :)) Hiragana em thuộc 46/46 đọc được + viết được (vẫn nét xấu nhưng đúng), katakana em đang học được 25/46 — chữ ン vs ソ vẫn nhầm hoài. Em tự test mỗi tối 5p random từ thấy nhớ ~85%. Plan tháng tới: 100% katakana + bắt đầu 1 ngày 5 từ vựng cơ bản (đếm số, gia đình, chào hỏi). Mục tiêu 9 tháng: pass mock N4. Em tự chấm điểm chăm chỉ 7/10 (vẫn còn ngày lười) :v Chị nào cùng đang tự học cmt progress của mn xuống mn nhau peer pressure cho đỡ lười nha :))",
        "hook_angle": "tag-mechanic", "engagement_target": "comment",
        "date_rec": "2026-06-03", "time_rec": "14:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Update tự học 1 tháng — hiragana 46/46, ace cùng học cmt progress mn nha",
    },
    {
        "id": "thu-hang-10",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "Hỏi đáp", "topic_id": "QA-05", "concept_name": "vợ-việt-osaka-tâm-sự-ngày-bay",
        "sequence": 10,
        "final_draft": "Em xin tâm sự lần 2 mn ơi :(( cuối tuần em vừa về quê thăm bố mẹ, mẹ em khóc vì 'con đi 5-7 năm mới về'. Em cũng khóc theo. Bố em im lặng cả buổi cơm. Em là con gái út, đi lấy chồng đã xa nhà 4 năm rồi giờ lại sang Nhật nữa. Em nghĩ về việc xa bố mẹ đến lúc bố mẹ già không kề cận được, em buồn lắm dù em vẫn yêu chồng + muốn đoàn tụ. Có chị nào cũng đã trải qua khoảnh khắc này không ạ — nói gì với bố mẹ trước ngày bay, làm sao để bố mẹ yên tâm. Em không cần câu trả lời chuẩn, chỉ cần biết em không một mình huhu T_T",
        "hook_angle": "vulnerability", "engagement_target": "comment",
        "date_rec": "2026-06-06", "time_rec": "21:30",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "Mẹ em khóc 'con đi 5-7 năm mới về' — chị nào cũng từng qua khoảnh khắc này ạ",
    },
    {
        "id": "thu-hang-11",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "Hỏi đáp", "topic_id": "QA-03", "concept_name": "đi-chợ-osaka-rau-cá",
        "sequence": 11,
        "final_draft": "Mn ơi em hỏi đi chợ Osaka :)) chồng em bảo bên đó có 業務スーパー với イオン với 関西スーパー, mỗi nơi đặc thù. Em đoán: 業務 rẻ + đông Việt Nam mua, イオン chuẩn Nhật + đắt hơn, 関西スーパー local trung gian. Em hỏi cụ thể: 1 chợ rau Việt Nam ở Osaka có không (rau muống, rau thơm các loại), 2 mua thịt heo cá tươi nên đi đâu đỡ đắt + tươi, 3 sữa chua + sữa tươi loại nào ngon (em biết kg drink Nhật khác VN). Chị vợ Việt Osaka rồi cmt giúp em với ạ, em note plan đi chợ tuần đầu :v",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-06-09", "time_rec": "14:30",
        "community_topic": "Cuộc sống hàng ngày ở Nhật Bản",
        "post_title": "Đi chợ Osaka — 業務 vs イオン vs 関西, rau Việt + thịt cá, chị vợ Việt giúp em",
    },
    {
        "id": "thu-hang-12",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "JLPT Pre", "topic_id": "JP-09", "concept_name": "vocab-doi-thuong-30-share",
        "sequence": 12,
        "final_draft": "Em note 30 từ đời thường em nghĩ phải biết khi sang Osaka share cho chị nào cùng pre-departure ạ :)) Gia đình: 主人 (chồng), 妻 (vợ), 家族, 両親, 子供. Đi chợ: スーパー, 八百屋 (rau), 肉屋, 魚屋, パン屋. Đồ ăn: ご飯, パン, 野菜, 肉, 魚, 牛乳, 卵, りんご. Ku-yakusho: 役所, 住民票, 在留カード, マイナンバー. Khẩn cấp: 警察, 病院, 薬局, 救急車. Cảm xúc: 元気, 疲れた, 嬉しい, 寂しい, 大丈夫. Em add deck Mazii rồi, chị vợ Việt cmt thêm 5-10 từ hay dùng mỗi ngày em update list :))",
        "hook_angle": "utility", "engagement_target": "save",
        "date_rec": "2026-06-13", "time_rec": "14:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "30 từ đời thường em note pre-departure — chị vợ Việt cmt thêm em update",
    },
    {
        "id": "thu-hang-13",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "Motivation", "topic_id": "MO-02", "concept_name": "small-win-week-progress",
        "sequence": 13,
        "final_draft": "Em xin chia sẻ small win tuần này mn ơi :)) hôm nay em gọi điện video cho chồng + tự nói được 5 câu tiếng Nhật cơ bản (おはよう / 元気? / 今、勉強してる / 寂しい / 早く会いたい). Chồng em cười xinh khen 'em giỏi quá!' Em cảm thấy có động lực tự học tiếp. 9 tháng qua em đã: thuộc 46 hiragana, 30 katakana, 50 từ vựng, biết viết tự giới thiệu basic. Còn 8 tháng nữa em mục tiêu pass mock N5 + giao tiếp nói được. Chị nào cùng pre-departure đang lười học cmt 'em' xuống mn nhau peer support nha, em cũng có lúc lười lắm chỉ là hôm nay được khen nên hứng :v",
        "hook_angle": "vulnerability", "engagement_target": "comment",
        "date_rec": "2026-06-16", "time_rec": "21:30",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "Tuần này em nói được 5 câu JP với chồng — chị pre-departure cmt 'em' nha",
    },
    {
        "id": "thu-hang-14",
        "persona_id": 10, "persona_name": "Thu Hằng", "cohort": "doan-tu-doi-song",
        "pillar": "Hỏi đáp", "topic_id": "QA-03", "concept_name": "vợ-viet-osaka-part-time-job-ask",
        "sequence": 14,
        "final_draft": "Mn ơi em hỏi xa hơn xíu ạ :)) sau khi em sang Osaka 6-12 tháng đầu em ổn định nhà cửa + tiếng Nhật tới N4-N3, em muốn tìm part-time job để vừa thực hành tiếng vừa có thu nhập (visa 家族滞在 cho phép làm tối đa 28h/tuần em đọc rồi). Có chị vợ Việt nào đã làm part-time ở Osaka chia sẻ giúp em ạ — nghề nào dễ cho người N4-N3 (cafe? combini? phụ bếp nhà hàng? tour guide tiếng Việt?), giờ làm thường thế nào, mỗi giờ lương trung bình bao nhiêu yên (em đoán 1100-1300?), có cty nào support tiếng Việt không. Em note prep từ giờ. Em cảm ơn chị nhiều ạ :v",
        "hook_angle": "ask", "engagement_target": "comment",
        "date_rec": "2026-06-19", "time_rec": "14:30",
        "community_topic": "Việc Làm Tiếng Nhật",
        "post_title": "Part-time vợ Việt Osaka N4-N3 — nghề nào dễ + lương bao nhiêu, chị giúp em",
    },
]


def build_row(c: dict) -> list:
    """Build 24-col row matching CONCEPTS_HEADERS schema."""
    final_draft = c["final_draft"]
    return [
        c["id"],                          # A: id
        c["persona_id"],                  # B: persona_id
        c["persona_name"],                # C: persona_name
        c["cohort"],                      # D: cohort
        c["pillar"],                      # E: pillar
        c["topic_id"],                    # F: topic_id
        c["concept_name"],                # G: concept_name
        c["sequence"],                    # H: sequence
        final_draft,                      # I: final_draft
        len(final_draft),                 # J: char_count
        c["hook_angle"],                  # K: hook_angle
        c["engagement_target"],           # L: engagement_target
        c["date_rec"],                    # M: date_rec
        c["time_rec"],                    # N: time_rec
        "draft",                          # O: status
        "", "", "", "", "", "", "",       # P-V: empty
        c["community_topic"],             # W: community_topic
        c["post_title"],                  # X: post_title
    ]


def main():
    sheet = open_sheet()
    ws = sheet.worksheet(CONCEPTS_TAB)

    existing_ids = set(ws.col_values(1)[1:])
    print(f"Existing rows: {len(existing_ids)}")
    print(f"Concepts to push: {len(CONCEPTS_100)}")

    rows_to_push = []
    for c in CONCEPTS_100:
        if c["id"] in existing_ids:
            print(f"  [skip] {c['id']} already exists")
            continue
        rows_to_push.append(build_row(c))

    if not rows_to_push:
        print("No new rows. Done.")
        return

    print(f"\nPushing {len(rows_to_push)} concepts in batches...")
    # Batch in chunks of 25 to avoid hitting rate limit / row limit
    BATCH = 25
    for i in range(0, len(rows_to_push), BATCH):
        chunk = rows_to_push[i:i + BATCH]
        ws.append_rows(chunk, value_input_option="USER_ENTERED")
        print(f"  [+] batch {i//BATCH + 1}: pushed rows {i+1}..{i+len(chunk)}")

    print(f"\nDone. {len(rows_to_push)} concepts pushed.")
    print(f"View: https://docs.google.com/spreadsheets/d/{ws.spreadsheet.id}/edit#gid={ws.id}")


if __name__ == "__main__":
    main()
