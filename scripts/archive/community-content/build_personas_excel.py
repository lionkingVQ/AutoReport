"""Build 20 Japanese learners personas Excel workbook (single sheet).

Output: Reports/Research/global_research_personas_20260424_japanese-learners_20-personas.xlsx
"""

from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUT_PATH = Path("Reports/Research/global_research_personas_20260424_japanese-learners_20-personas.xlsx")

# ---------- Style palette ----------
HEADER_FILL = PatternFill("solid", fgColor="1F4E79")
HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
TITLE_FONT = Font(name="Calibri", size=16, bold=True, color="1F4E79")
SUBTITLE_FONT = Font(name="Calibri", size=10, italic=True, color="595959")
META_KEY_FONT = Font(name="Calibri", size=10, bold=True)
BORDER_SIDE = Side(border_style="thin", color="BFBFBF")
BORDER = Border(left=BORDER_SIDE, right=BORDER_SIDE, top=BORDER_SIDE, bottom=BORDER_SIDE)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT_WRAP = Alignment(horizontal="left", vertical="top", wrap_text=True)
CENTER_WRAP = Alignment(horizontal="center", vertical="center", wrap_text=True)

ARCHETYPE_COLORS = {
    "Sang Nhật làm việc": "FCE4D6",
    "Du học Nhật": "DDEBF7",
    "Đoàn tụ/đời sống": "FFF2CC",
    "Công việc tại VN": "E2EFDA",
    "Chuyên nghiệp N1": "EDEDED",
    "Hobby/passion": "F8CBAD",
}

# ---------- Data: 20 personas ----------
PERSONAS = [
    {
        "num": 1, "name": "Minh Anh", "age": 22, "location": "Hà Nội",
        "job": "Sinh viên năm cuối ĐH Ngoại thương",
        "archetype": "Du học Nhật",
        "purpose_full": "Nộp hồ sơ thạc sĩ MEXT tại ĐH Waseda/Osaka, ngành Business. Cần N2 để nộp hồ sơ + phỏng vấn bằng tiếng Nhật.",
        "level_now": "N3", "level_target": "N2",
        "timeline": "12 tháng",
        "pain_points": "• Viết luận nghiên cứu (研究計画書) bằng tiếng Nhật cực khó\n• Từ vựng chuyên ngành kinh tế N2 ít tài liệu VN hóa\n• Tự học không có người sửa bài luận",
        "learning_behavior": "2-3h/ngày, tối và cuối tuần. Điện thoại + laptop. Theo dõi YouTube du học sinh Nhật, group FB 'Du học Nhật Bản'.",
        "budget": "500K-1M/tháng", "commitment": "Cao",
        "paywall_trigger": "AI sửa bài luận, tài liệu JLPT N2, mock test có phân tích điểm yếu",
        "content_angle": "Lộ trình MEXT 12 tháng, viết 研究計画書, review trường top Nhật",
    },
    {
        "num": 2, "name": "Tuấn Kiên", "age": 27, "location": "TP.HCM",
        "job": "Software engineer 5 năm (cty outsource Nhật)",
        "archetype": "Sang Nhật làm việc",
        "purpose_full": "Apply job Senior Engineer tại cty Nhật (Rakuten, Mercari, CyberAgent). Visa kỹ sư (技術・人文知識・国際業務). Target lương 700-900万円/năm.",
        "level_now": "N4", "level_target": "N2",
        "timeline": "18 tháng",
        "pain_points": "• Nghe phỏng vấn kỹ thuật bằng tiếng Nhật (công nghệ + keigo)\n• Không có thời gian cố định (OT nhiều)\n• Keigo trong email business JP",
        "learning_behavior": "Học lúc commute (45 phút), giờ nghỉ trưa. Content ngắn 5-15 phút. Điện thoại 80%, laptop 20%. Nghe podcast IT Nhật.",
        "budget": "300-500K/tháng", "commitment": "Trung",
        "paywall_trigger": "Từ điển chuyên ngành IT, mock phỏng vấn tiếng Nhật, tài liệu keigo email",
        "content_angle": "CV tiếng Nhật cho dev VN, Keigo trong IT, lương dev Nhật vs VN",
    },
    {
        "num": 3, "name": "Thị Hương", "age": 24, "location": "Nghệ An → Hà Nội",
        "job": "Tốt nghiệp cấp 3, học tại trung tâm phái cử",
        "archetype": "Sang Nhật làm việc",
        "purpose_full": "Đi thực tập sinh kỹ năng (技能実習) ngành trồng rau/nông nghiệp, hợp đồng 3 năm. Visa TTS. Sau 6 tháng nhập cảnh.",
        "level_now": "Zero (3 tháng)", "level_target": "N5 → N4",
        "timeline": "6 tháng trước bay + năm 2 sang Nhật",
        "pain_points": "• Kanji quá khó (chưa học ngôn ngữ viết khác)\n• Nghe tiếng Nhật quá nhanh\n• Không quen dùng app học (chỉ Zalo, FB, TikTok)",
        "learning_behavior": "8h/ngày tại trung tâm (Minna no Nihongo). Tối xem TikTok. Học nhóm. Điện thoại 100%.",
        "budget": "<100K/tháng (trung tâm tài trợ)", "commitment": "Thấp",
        "paywall_trigger": "Miễn phí hoặc giá ID-level (~20-30K/tháng)",
        "content_angle": "Kanji đơn giản cho TTS, tiếng Nhật trang trại, peer stories người đi trước",
    },
    {
        "num": 4, "name": "Lan Phương", "age": 26, "location": "Hà Nội",
        "job": "Cử nhân Điều dưỡng ĐH Y HN, 2 năm BV Bạch Mai",
        "archetype": "Sang Nhật làm việc",
        "purpose_full": "Chương trình EPA điều dưỡng — học 1 năm VN, 6 tháng Nhật + làm việc tại BV. Phải pass Kango-shi (看護師) sau 3-4 năm.",
        "level_now": "N3", "level_target": "N2 → N1",
        "timeline": "24 tháng (N2 trước T10/2026, N1 trong 2 năm)",
        "pain_points": "• Từ vựng y tế (看護用語) Kanji y khoa rất khó\n• Giao tiếp bệnh nhân già (方言)\n• Keigo với đồng nghiệp + bác sĩ cấp cao",
        "learning_behavior": "4-5h/ngày (đã bỏ BV để ôn full-time). Giáo trình EPA + app + flashcard. Điện thoại + laptop. Join group EPA trên FB.",
        "budget": "200-400K/tháng", "commitment": "Trung",
        "paywall_trigger": "Bộ từ vựng y tế chuyên biệt + mock Kango-shi",
        "content_angle": "Từ vựng y khoa N2 EPA, Keigo bệnh viện, phỏng vấn chị EPA khóa trước",
    },
    {
        "num": 5, "name": "Cô Mai", "age": 35, "location": "TP.HCM",
        "job": "Giáo viên tiếng Nhật trung tâm",
        "archetype": "Chuyên nghiệp N1",
        "purpose_full": "Giữ và nâng cao N1 bản thân + soạn giáo án, tài liệu giảng dạy mới cho học viên N3-N1. Không học vì test.",
        "level_now": "N1 (từ 2016)", "level_target": "Duy trì + sâu",
        "timeline": "Ongoing",
        "pain_points": "• Cần tài liệu GIẢNG DẠY (bài tập, quiz) chứ không phải tài liệu học\n• Từ mới trong media Nhật 2026 (slang, buzzword)\n• Mất thời gian soạn giáo án",
        "learning_behavior": "Duy trì hàng ngày: đọc Asahi/Yomiuri, NHK News, podcast business Nhật. Laptop nhiều. Theo group giáo viên tiếng Nhật.",
        "budget": "500K-1M/tháng", "commitment": "Cao",
        "paywall_trigger": "Kho bài tập/quiz dùng cho học viên, từ điển chuyên ngành sâu, chia sẻ danh sách từ cho lớp",
        "content_angle": "Tài liệu N1 sensei 2026, soạn quiz nhanh, content chuyên môn (không fun)",
    },
    {
        "num": 6, "name": "Đức Thắng", "age": 29, "location": "TP.HCM",
        "job": "Nhân viên thương mại Panasonic VN",
        "archetype": "Công việc tại VN",
        "purpose_full": "Giao tiếp với đồng nghiệp/khách Nhật (email, họp online, business trip 2-3 lần/năm). KHÔNG sang Nhật. Lên Team Lead → cần N2.",
        "level_now": "N3 (3 năm tự học)", "level_target": "N2",
        "timeline": "12 tháng",
        "pain_points": "• Email keigo (尊敬語 vs 謙譲語) lẫn\n• Nomikai small talk không biết nói gì\n• Họp online chồng tiếng nghe không kịp",
        "learning_behavior": "30-60 phút/tối sau 9h (con ngủ). Cuối tuần 1-2h. Điện thoại 70%, laptop 30%. Theo page 'Tiếng Nhật Văn phòng'.",
        "budget": "300-500K/tháng", "commitment": "Trung",
        "paywall_trigger": "Bộ tài liệu business Japanese + mock email + AI chấm giao tiếp",
        "content_angle": "Email cty Nhật — lỗi 90% người Việt, Nomikai small talk, họp tiếng Nhật không panic",
    },
    {
        "num": 7, "name": "Ngọc Anh", "age": 19, "location": "TP.HCM",
        "job": "Sinh viên năm 1 ĐH KHXH&NV, ngành Nhật Bản học",
        "archetype": "Hobby/passion",
        "purpose_full": "Xem anime không cần sub, đọc manga chưa dịch VN, hiểu meme Nhật trên Twitter, theo VTuber Hololive/Nijisanji.",
        "level_now": "N5 → N4", "level_target": "N3 (không bắt buộc thi)",
        "timeline": "Theo chương trình học",
        "pain_points": "• Slang + tiếng lóng anime không có trong sách\n• Kanji trong manga có furigana → làm biếng học nghiêm túc\n• Giáo trình trường khô",
        "learning_behavior": "Học lắt nhắt — xem anime 2h/ngày học 'tự nhiên'. Smartphone chủ yếu. Active Twitter/X JP, Pixiv, Discord.",
        "budget": "<100K/tháng", "commitment": "Thấp",
        "paywall_trigger": "Từ điển tra nhanh trong lúc xem video, slang dictionary, không quảng cáo",
        "content_angle": "10 câu tiếng Nhật chỉ có trong anime, clip cắt anime dạy từ, KOL otaku VN",
    },
    {
        "num": 8, "name": "Minh Tú", "age": 31, "location": "Hà Nội",
        "job": "Freelance biên-phiên dịch y tế 6 năm",
        "archetype": "Chuyên nghiệp N1",
        "purpose_full": "Nâng cao chuyên ngành y tế — thuật ngữ thuốc, thiết bị, clinical trial. Đọc paper y khoa Nhật để dịch.",
        "level_now": "N1 (2021)", "level_target": "Chuyên ngành sâu",
        "timeline": "Ongoing theo dự án",
        "pain_points": "• Kanji y khoa chuyên sâu (病理学、薬理学) không có trong N1\n• Không có cộng đồng dịch thuật y tế VN\n• Từ điển y khoa giấy 2-3M/cuốn",
        "learning_behavior": "Học khi dự án yêu cầu (just-in-time). Laptop chính. CAT tool (Trados). Đọc Nikkei Medical.",
        "budget": "1-2M/tháng", "commitment": "Cao",
        "paywall_trigger": "Từ điển chuyên ngành y tế (cần verify Mazii có chưa), lưu/build glossary, import/export TM",
        "content_angle": "Niche — có thể skip core target. Nếu target: case study dịch y tế, partnership hội dịch thuật VN",
    },
    {
        "num": 9, "name": "Hoàng Nam", "age": 33, "location": "Hà Nội",
        "job": "Product Manager remote cho cty SaaS Nhật",
        "archetype": "Chuyên nghiệp N1",
        "purpose_full": "Duy trì level N1 giao tiếp công việc. Không ambition level mới. Sợ rỉ tiếng Nhật sau 2 năm về VN.",
        "level_now": "N1", "level_target": "Duy trì",
        "timeline": "Ongoing",
        "pain_points": "• Xa môi trường Nhật → phản xạ chậm\n• Keigo lỏng vì startup (ít formality), phỏng vấn cấp cao hơn thì yếu\n• Buzzword business JP 2026 (AI)",
        "learning_behavior": "Nikkei, podcast Off Topic JP, YouTube business Nhật 30 phút/ngày. Laptop + tablet. Ít app truyền thống. Trả Netflix JP, Nikkei subscription.",
        "budget": "1M+/tháng", "commitment": "Cao",
        "paywall_trigger": "Content news JP curated theo ngành + AI mock interview",
        "content_angle": "Giữ N1 sau về VN, Business Japanese 2026 trends, partnership media business Nhật",
    },
    {
        "num": 10, "name": "Thu Hằng", "age": 28, "location": "TP.HCM → Osaka",
        "job": "Từng receptionist khách sạn SG",
        "archetype": "Đoàn tụ/đời sống",
        "purpose_full": "Sống đời thường ở Nhật — đi chợ, đi khám bệnh, nói chuyện hàng xóm, thủ tục ku-yakusho. KHÔNG đi học, KHÔNG thi JLPT. Sau khi sang có thể tìm part-time.",
        "level_now": "Zero (biết hiragana)", "level_target": "N4 → N3",
        "timeline": "9 tháng trước bay + năm đầu tại Nhật",
        "pain_points": "• Zero base — không biết bắt đầu từ đâu\n• Học một mình, không có bạn học cùng\n• Lo sợ không giao tiếp được (cô đơn khi chồng đi làm)",
        "learning_behavior": "1-2h/ngày, tự học YouTube + app. Điện thoại chủ yếu. Theo page vợ Việt tại Nhật, group 'Cộng đồng Việt tại Osaka'.",
        "budget": "200-300K/tháng (chồng tài trợ)", "commitment": "Trung",
        "paywall_trigger": "Lộ trình zero → N4 trong 9 tháng, scenario đời thường, peer stories từ các chị đã sang",
        "content_angle": "9 tháng từ zero lên N4 đoàn tụ, ngày đầu Nhật 20 câu phải biết, KOL vợ Việt tại Nhật",
    },
    {
        "num": 11, "name": "Bảo Trân", "age": 17, "location": "Hà Nội",
        "job": "Học sinh lớp 11 chuyên Nhật (Chu Văn An)",
        "archetype": "Du học Nhật",
        "purpose_full": "Thi EJU (日本留学試験) + N2 để nộp hồ sơ ĐH top Nhật (Keio, Waseda, Tohoku). Bố mẹ bao tài chính.",
        "level_now": "N3 (T12/2025)", "level_target": "N2 + EJU 320+",
        "timeline": "Trước T6/2027",
        "pain_points": "• EJU (Toán + khoa học + tổng hợp bằng tiếng Nhật) không giống JLPT\n• Áp lực điểm cao (bố mẹ kỳ vọng Keio/Waseda)\n• Chưa biết mình muốn học ngành gì",
        "learning_behavior": "3-4h/ngày sau giờ chính quy. Cuối tuần trung tâm luyện EJU. Học cùng bạn lớp chuyên. Laptop + điện thoại. YouTube du học sinh Nhật.",
        "budget": "1-3M/tháng (bố mẹ)", "commitment": "Cao",
        "paywall_trigger": "Tài liệu EJU chuyên biệt (không chỉ JLPT), mock EJU, review trường ĐH Nhật",
        "content_angle": "EJU vs JLPT khác gì, chọn ngành ĐH Nhật, series review ĐH top Nhật",
    },
    {
        "num": 12, "name": "Anh Dũng", "age": 32, "location": "Hà Nội",
        "job": "HDV du lịch Nhật inbound 8 năm",
        "archetype": "Công việc tại VN",
        "purpose_full": "Business tourism Japanese — tiếng Nhật du lịch, lịch sử VN bằng tiếng Nhật, keigo đón khách. Muốn pass National Japanese Tour Guide license.",
        "level_now": "N2 (2020)", "level_target": "Giữ N2 + sâu du lịch",
        "timeline": "Ongoing, mùa thấp điểm học",
        "pain_points": "• Tiếng Nhật du lịch đặc thù (lịch sử, văn hóa, ẩm thực) ít tài liệu VN hóa\n• Khách Nhật già hỏi bất ngờ về lịch sử\n• Keigo phục vụ (接客日本語)",
        "learning_behavior": "Không đều — mùa cao điểm (T10-T3) ít học, mùa thấp điểm 2-3h/ngày. Điện thoại (đi tour mang theo). Podcast du lịch Nhật.",
        "budget": "300-500K/tháng", "commitment": "Trung",
        "paywall_trigger": "Glossary du lịch + lịch sử VN bằng tiếng Nhật, app offline (tour vùng sâu)",
        "content_angle": "Giới thiệu HN bằng tiếng Nhật, khách Nhật hay hỏi gì, partnership hội HDV",
    },
    {
        "num": 13, "name": "Quốc Hùng", "age": 34, "location": "Hải Dương",
        "job": "Thợ tiện/phay 10 năm + cựu TTS 3 năm",
        "archetype": "Sang Nhật làm việc",
        "purpose_full": "Pass Tokutei Ginou test (tiếng Nhật A2/N4 + kỹ năng nghề). Visa đặc định cơ khí chế tạo — có thể ở Nhật 5+ năm, sau này Tokutei Ginou số 2 → định cư.",
        "level_now": "N5 (chưa thi lại)", "level_target": "N4 + kỹ năng nghề",
        "timeline": "4-6 tháng",
        "pain_points": "• Lâu không học (3 năm nghỉ), quên nhiều\n• Kanji kỹ thuật cơ khí\n• Thi kỹ năng nghề có tiếng Nhật hướng dẫn",
        "learning_behavior": "Sau giờ làm 1-2h. Điện thoại 100%. Video ngắn. Group 'Tokutei Ginou Việt Nam' FB.",
        "budget": "100-200K/tháng", "commitment": "Thấp",
        "paywall_trigger": "Lộ trình Tokutei Ginou riêng, từ vựng kỹ thuật cơ khí, mock test, giá phải chăng",
        "content_angle": "Tokutei Ginou khác gì TTS, từ vựng cơ khí phải biết, peer voice người đã đi",
    },
    {
        "num": 14, "name": "Văn Toàn", "age": 27, "location": "Hải Phòng",
        "job": "Đầu bếp bếp Âu 5 năm khách sạn",
        "archetype": "Sang Nhật làm việc",
        "purpose_full": "Pass Tokutei Ginou test ngành 外食業. Chủ yếu giao tiếp khách trong nhà hàng + thuật ngữ ẩm thực Nhật + kỹ năng phục vụ.",
        "level_now": "Zero (2 tháng)", "level_target": "N4 + test",
        "timeline": "6-8 tháng",
        "pain_points": "• Bắt đầu zero, tốc độ chậm\n• Tiếng Nhật phục vụ (接客) có nhiều mẫu câu chuyên biệt\n• Không quen học online",
        "learning_behavior": "1-2h/ngày sau giờ làm. Điện thoại 100%. Học theo bạn (đi cùng đoàn). Video ngắn tình huống.",
        "budget": "<100K/tháng", "commitment": "Thấp",
        "paywall_trigger": "Miễn phí trial, giá rẻ, tình huống nhà hàng cụ thể",
        "content_angle": "Phục vụ khách Nhật trong 10 câu, video tình huống nhà hàng, peer voice service Nhật",
    },
    {
        "num": 15, "name": "Mỹ Linh", "age": 21, "location": "Hà Nội",
        "job": "Sinh viên năm 3 Marketing ĐH KTQD",
        "archetype": "Hobby/passion",
        "purpose_full": "Hiểu idol nói gì trong live (MC blog, Showroom, YouTube Nogizaka), tự mua goods Mercari/Yahoo Auction, sang Nhật xem concert (đang save tiền).",
        "level_now": "N5-N4 (2 năm tự học)", "level_target": "Hiểu 70% live",
        "timeline": "Không goal cứng",
        "pain_points": "• Ngôn ngữ tuổi teen Nhật (若者言葉) không trong sách\n• Tên idol + biệt danh + meme nội bộ (内輪ネタ)\n• Blog idol dài, nhiều Kanji",
        "learning_behavior": "2-3h/ngày xem live + clip, tra từ lúc xem. Active Twitter/X JP, Discord fan VN. Điện thoại + iPad.",
        "budget": "<100K/tháng", "commitment": "Thấp",
        "paywall_trigger": "Dictionary nhanh khi xem video, content tie-in idol/anime",
        "content_angle": "Nogizaka46 dạy tiếng Nhật, KOL otaku kể chuyện idol, slang young Japanese",
    },
    {
        "num": 16, "name": "Bích Ngọc", "age": 30, "location": "Hà Nội",
        "job": "Kế toán 7 năm công ty Việt",
        "archetype": "Công việc tại VN",
        "purpose_full": "Apply kế toán tại cty Nhật (Nidec, Honda, Canon VN). KHÔNG sang Nhật. Yêu cầu: N2 + 日商簿記.",
        "level_now": "N4 (1 năm tự học)", "level_target": "N2 + 日商簿記 N3",
        "timeline": "18 tháng",
        "pain_points": "• Kế toán bằng tiếng Nhật — thuật ngữ (簿記) cực lạ\n• Học một mình sau giờ làm, không có cộng đồng\n• Phỏng vấn tiếng Nhật chưa làm, sợ",
        "learning_behavior": "1.5-2h/ngày sau 8h tối. Cuối tuần trung tâm. Laptop cho 簿記, điện thoại cho app. Group 'Làm công ty Nhật'.",
        "budget": "400-600K/tháng", "commitment": "Trung",
        "paywall_trigger": "Từ vựng kế toán JP + mock phỏng vấn + content làm cty Nhật VN",
        "content_angle": "Lương cty Nhật VN, từ vựng kế toán phải biết, peer voice người đã chuyển",
    },
    {
        "num": 17, "name": "Hoài Linh", "age": 16, "location": "Hà Nội",
        "job": "Học sinh lớp 10 (trường công, không chuyên Nhật)",
        "archetype": "Du học Nhật",
        "purpose_full": "Mẹ gợi ý học tiếng Nhật (mẹ đọc báo VN-Nhật nhiều cơ hội). Thi N5 T7/2026 lần đầu để 'xác nhận' có đi tiếp được không. Nếu pass → chuyển nguyện vọng chuyên Nhật năm 12 + du học.",
        "level_now": "Bắt đầu 3 tháng trước", "level_target": "N5",
        "timeline": "Thi T7/2026",
        "pain_points": "• Áp lực học chính khóa (văn, toán) + tiếng Nhật song song\n• Không có bạn học tiếng Nhật cùng lớp → cô đơn\n• Không biết nên bắt đầu tự học gì trước",
        "learning_behavior": "1-1.5h/ngày sau giờ học chính + 2h cuối tuần. Điện thoại của mẹ mượn. TikTok + YouTube video ngắn. Hỏi group FB 'Học tiếng Nhật cho HS'.",
        "budget": "<100K/tháng (xin mẹ)", "commitment": "Thấp",
        "paywall_trigger": "Trial miễn phí, tính năng chống quên, hỏi-đáp nhanh từ cộng đồng",
        "content_angle": "Học tiếng Nhật từ zero cho HS, 7 ngày đầu tiên, KOL trẻ cỡ 18-20",
    },
    {
        "num": 18, "name": "Thanh Huyền", "age": 32, "location": "Đà Nẵng",
        "job": "Cựu marketer, đang ở nhà chăm con 18 tháng",
        "archetype": "Công việc tại VN",
        "purpose_full": "Con 18 tháng, trong 1 năm đi làm lại. Target cty Nhật tại VN (stable, lương cao hơn marketer VN). Thi N3 T7/2026 để có chứng chỉ khi phỏng vấn.",
        "level_now": "N4 (tự học 8 tháng khi con ngủ)", "level_target": "N3",
        "timeline": "Thi T7/2026",
        "pain_points": "• Con thức giấc đêm → học bị ngắt\n• Lâu không học → não 'ì' hơn sinh viên\n• Sợ bỏ cuộc vì không có mục tiêu đủ cứng",
        "learning_behavior": "1-2h lúc con ngủ trưa + 1-2h khuya (22h-24h). Điện thoại 100% (không dùng laptop được — con quấy). Group 'Mẹ bỉm học tiếng Nhật' FB.",
        "budget": "200-400K/tháng (tiết kiệm lương cũ)", "commitment": "Trung",
        "paywall_trigger": "Flashcard chống quên (SPR), bài học ngắn 5-10 phút, cộng đồng mẹ bỉm chống cô đơn",
        "content_angle": "Học tiếng Nhật kẹt con vẫn pass N3, KOL mẹ bỉm, nhóm đồng cảnh",
    },
    {
        "num": 19, "name": "Thành Đạt", "age": 26, "location": "Bắc Ninh",
        "job": "Kỹ thuật viên FPT Software (cty outsource Nhật)",
        "archetype": "Sang Nhật làm việc",
        "purpose_full": "Thi N2 T12/2025, trượt 15 điểm (yếu phần đọc). Đã tự học 2 năm, mất tự tin sau trượt. Thi lại T7/2026 — áp lực cao vì hẹn cuối 2026 apply job Tokyo.",
        "level_now": "Trượt N2 T12/2025 (yếu phần đọc)", "level_target": "N2 (pass)",
        "timeline": "Thi T7/2026",
        "pain_points": "• Mất tự tin sau trượt — sợ trượt lần 2 thì bỏ\n• Không biết mình yếu phần nào chính xác\n• Cô đơn: bạn cùng lứa đã pass, chỉ mình còn ôn",
        "learning_behavior": "2-3h/ngày sau giờ làm. Laptop + điện thoại. Đọc review trung tâm luyện JLPT online. Theo group 'JLPT N2 7/2026 cùng ôn'.",
        "budget": "400-600K/tháng (đầu tư quyết tâm)", "commitment": "Trung-Cao",
        "paywall_trigger": "Phân tích điểm yếu chi tiết, mock test giống đề thật, tính năng chống quên ngữ pháp",
        "content_angle": "Mình đã trượt N2 rồi pass như thế nào, peer voice người trượt-pass, phân tích đề N2",
    },
    {
        "num": 20, "name": "Hữu Phúc", "age": 23, "location": "Đà Nẵng",
        "job": "Streamer game PC 2 năm (40K follower Twitch+YT)",
        "archetype": "Hobby/passion",
        "purpose_full": "Giao tiếp live với người xem Nhật + đọc chat stream + clip Nhật YouTube + collab VTuber Nhật indie. Càng nhiều fan Nhật càng nhiều donation.",
        "level_now": "N4 (tự học)", "level_target": "N3",
        "timeline": "12 tháng",
        "pain_points": "• Chat live quá nhanh — đọc + phản ứng 2-3 giây\n• Slang game Nhật khác giáo trình\n• Sợ nói sai fan Nhật cười",
        "learning_behavior": "Học sau livestream (22h-1h sáng). Xem VTuber Nhật 3-4h/ngày. Điện thoại + PC. Active Twitter/X JP, Discord.",
        "budget": "300-500K/tháng", "commitment": "Trung",
        "paywall_trigger": "Slang game + streaming vocabulary, tra nhanh, từ điển chat realtime",
        "content_angle": "Tiếng Nhật stream game, collab VTuber VN, Discord community",
    },
]

COMMUNITY_DATA = {
    1: ("Sharer — hành trình MEXT", "JLPT Pre (N2) + Life in JP (du học)"),
    2: ("Lurker — đọc nhiều, ít post", "JLPT Pre (N2) + Life in JP (IT/business)"),
    3: ("Asker — hỏi cơ bản", "JLPT Pre (N5/N4 cơ bản) + Motivation"),
    4: ("Sharer — EPA journey", "JLPT Pre (N2) + Life in JP (y tế/EPA)"),
    5: ("Helper + Creator (Buddy Mazii)", "JLPT Pre (grammar, quiz, tips — all levels)"),
    6: ("Lurker", "JLPT Pre (N2) + Life in JP (business keigo)"),
    7: ("Creator (anime slang)", "Off-topic (anime) + JLPT Pre (N4/N3)"),
    8: ("Helper niche (Buddy chuyên ngành y tế)", "Life in JP (dịch thuật, y tế)"),
    9: ("Lurker → Sharer (business insight)", "Life in JP (business Japan hiện đại)"),
    10: ("Asker + Sharer (đoàn tụ)", "Life in JP (đời sống Osaka) + Motivation"),
    11: ("Sharer — EJU journey", "JLPT Pre (N2) + Life in JP (du học)"),
    12: ("Creator (văn hóa JP qua lens HDV)", "Life in JP (văn hóa, lịch sử)"),
    13: ("Sharer — peer voice cựu TTS", "JLPT Pre (N4) + Life in JP (Tokutei)"),
    14: ("Asker — zero base", "JLPT Pre (N5) + Life in JP (Tokutei ăn uống)"),
    15: ("Lurker + Off-topic creator (idol)", "Off-topic (idol J-pop) + JLPT Pre (N4)"),
    16: ("Asker — kế toán JP", "JLPT Pre (N2) + Life in JP (business VN)"),
    17: ("Asker — newbie hào hứng", "JLPT Pre (N5 cơ bản) + Motivation"),
    18: ("Sharer — mẹ bỉm story", "JLPT Pre (N3) + Motivation (chống cô đơn)"),
    19: ("Sharer + Asker (trượt-thi lại)", "JLPT Pre (N2 phân tích đề) + Motivation"),
    20: ("Creator (UGC video streamer)", "Off-topic (game, VTuber) + JLPT Pre (N3)"),
}

COLUMNS = [
    ("num", "#", 5, CENTER_WRAP),
    ("name", "Tên", 14, CENTER_WRAP),
    ("age", "Tuổi", 6, CENTER_WRAP),
    ("location", "Location", 18, LEFT_WRAP),
    ("job", "Nghề nghiệp", 32, LEFT_WRAP),
    ("archetype", "Archetype", 20, LEFT_WRAP),
    ("purpose_full", "Mục đích học", 40, LEFT_WRAP),
    ("level_now", "Level hiện tại", 16, LEFT_WRAP),
    ("level_target", "Target", 18, LEFT_WRAP),
    ("timeline", "Timeline", 20, LEFT_WRAP),
    ("pain_points", "Pain points", 40, LEFT_WRAP),
    ("learning_behavior", "Learning behavior", 36, LEFT_WRAP),
    ("budget", "Budget/tháng", 20, LEFT_WRAP),
    ("commitment", "Commitment", 12, CENTER_WRAP),
    ("paywall_trigger", "Paywall trigger", 38, LEFT_WRAP),
    ("content_angle", "Content angle", 36, LEFT_WRAP),
    ("community_role", "Role trong community", 30, LEFT_WRAP),
    ("community_topic", "Topic post/hỏi in-app", 34, LEFT_WRAP),
]


def main() -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "20 Personas"

    n_cols = len(COLUMNS)

    # Merge community data into personas
    for p in PERSONAS:
        role, topic = COMMUNITY_DATA[p["num"]]
        p["community_role"] = role
        p["community_topic"] = topic

    # Title + subtitle
    ws.cell(row=1, column=1, value="20 Personas — Người hoạt động trên Cộng đồng In-app Mazii").font = TITLE_FONT
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=n_cols)
    ws.cell(
        row=2,
        column=1,
        value=(
            "20 chân dung active trên community in-app Mazii, scope narrow cho campaign 'Người trong cộng đồng' JLPT T7/2026. "
            "Mỗi persona gồm mục đích học + community behavior (Role + Topic). Dùng để brief Buddies Mazii, UGC program, content pillar in-app."
        ),
    ).font = SUBTITLE_FONT
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=n_cols)

    # Metadata block (2 cols: key | value), rows 4-8
    meta_rows = [
        ("Report Date", "24/04/2026"),
        ("Campaign", "Người trong cộng đồng — JLPT T7/2026 (Holder: AnhBTN)"),
        ("Scope", "Narrow (JLPT T7/2026) — VN-centric"),
        ("Nguồn dữ liệu", "Knowledge-base Mazii + campaign master plan + khung persona research chuẩn"),
        ("Yêu cầu bởi", "Campaign Holder - AnhBTN"),
    ]
    for idx, (k, v) in enumerate(meta_rows):
        r = 4 + idx
        kc = ws.cell(row=r, column=1, value=k)
        kc.font = META_KEY_FONT
        kc.fill = PatternFill("solid", fgColor="DDEBF7")
        kc.alignment = Alignment(horizontal="left", vertical="center")
        kc.border = BORDER
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=n_cols)
        vc = ws.cell(row=r, column=2, value=v)
        vc.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        vc.border = BORDER

    # Archetype legend row
    legend_row = 10
    ws.cell(row=legend_row, column=1, value="Archetype legend:").font = META_KEY_FONT
    col_cursor = 2
    for arche, color in ARCHETYPE_COLORS.items():
        cell = ws.cell(row=legend_row, column=col_cursor, value=arche)
        cell.fill = PatternFill("solid", fgColor=color)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORDER
        cell.font = Font(size=10, bold=True)
        ws.merge_cells(
            start_row=legend_row, start_column=col_cursor,
            end_row=legend_row, end_column=col_cursor + 1,
        )
        col_cursor += 2
    ws.row_dimensions[legend_row].height = 25

    # Header row
    header_row = 12
    for i, (_, label, _, _) in enumerate(COLUMNS, 1):
        cell = ws.cell(row=header_row, column=i, value=label)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = CENTER
        cell.border = BORDER
    ws.row_dimensions[header_row].height = 32

    # Data rows
    for idx, p in enumerate(PERSONAS):
        r = header_row + 1 + idx
        row_color = ARCHETYPE_COLORS.get(p["archetype"], "FFFFFF")
        for c, (key, _, _, align) in enumerate(COLUMNS, 1):
            cell = ws.cell(row=r, column=c, value=p[key])
            cell.fill = PatternFill("solid", fgColor=row_color)
            cell.alignment = align
            cell.border = BORDER
            if key == "num":
                cell.font = Font(bold=True)
        ws.row_dimensions[r].height = 175

    # Column widths
    for i, (_, _, w, _) in enumerate(COLUMNS, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

    # Freeze: keep title + metadata + header visible, columns # + Tên frozen
    ws.freeze_panes = ws.cell(row=header_row + 1, column=3)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_PATH)
    print(f"Saved: {OUT_PATH}")


if __name__ == "__main__":
    main()
