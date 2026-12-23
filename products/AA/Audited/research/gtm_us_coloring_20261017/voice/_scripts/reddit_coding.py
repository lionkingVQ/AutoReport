"""Manual coding of Reddit threads (read by hand 2026-10-17 from reddit_app_talk_candidates.csv) -> ../reddit_threads_coded.csv
Quotes are extracted programmatically from the ORIGINAL post text around a hint phrase (<=15 words, verbatim). Hints that are not found are reported.
"""
import csv, sys, pathlib, re, datetime as dt, collections
sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(20_000_000)
VOICE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice")
DS = pathlib.Path(r"D:/eUp Workspace/arch/Raw Data/Social Data/research_voice/art/gtm_us_coloring_20261017")
RAWF = DS / "reddit_raw_posts_en.csv"
raw = {}
with RAWF.open(encoding="utf-8-sig", newline="") as fh:
    for r in csv.DictReader(fh):
        raw.setdefault(r["thread_id"], r)
NAMED = {"Lake": r"\blake\b(?= (app|coloring|is|was|has|for|on|vs|and|or|ipad|subscription)|\.|,)", "Pigment": r"\bpigment\b", "Recolor": r"\brecolor\b", "Colorfy": r"\bcolorfy\b", "Color Pop": r"color ?pop\b",
         "Happy Color": r"happy ?colou?r", "Zen Color": r"zen ?colou?r|zen art|\bzen app\b", "Colora": r"\bcolora\b", "Cozy Home": r"cozy home", "Procreate": r"procreate", "Tayasui": r"tayasui",
         "Ibis Paint": r"ibis ?paint", "Sketchbook": r"\bsketchbook\b", "Chroma": r"\bchroma\b", "Smarty Colours": r"smarty colou?rs", "Zenful": r"zenful", "Plume 3D": r"plume 3d"}
def norm(s): return s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')

# (thread_id, thread_type, user_need, codes, hint, gtm_implication_vi, extra{own_product})
E = []
def e(tid, ttype, need, codes, hint, impl, own=""): E.append((tid, ttype, need, codes, hint, impl, own))

# --- subscription / price fatigue (persistent 2018-2026) -------------------------------------------------------------------------------------------------------------
e("1qj765r", "yêu cầu gợi ý", "iPad + Apple Pencil, muốn mua một lần", "SUB_FATIGUE|TOOLS_REALISM", "$5 a week is insane", "Giá thuê bao tuần bị coi là vô lý; người dùng iPad+Pencil đòi mua một lần hoặc free tier thật")
e("1snmozu", "yêu cầu gợi ý", "hỏi thuê bao có đáng không", "SUB_FATIGUE|COMPARISON", "All seem to be subscription based", "Người mới vào iPad nhận ra mọi app đều thuê bao và hỏi có đáng tiền không")
e("1ugnfx5", "yêu cầu gợi ý", "app offline, chấp nhận trả một lần", "SUB_FATIGUE|OFFLINE_TRAVEL|ANDROID_GAP", "as long as it one time purchase", "Chấp nhận premium nhưng chỉ mua một lần; cần offline")
e("1phxk00", "yêu cầu gợi ý", "app có sẵn tranh, trả một lần", "SUB_FATIGUE", "I am fine with paying a one time fee", "Sẵn sàng trả một lần, từ chối thuê bao")
e("1i7mbao", "ý kiến về app", "thích tô digital nhưng cần thêm màu free", "SUB_FATIGUE|PRAISE", "if only the lake app had more free color options", "Thích Lake nhưng thiếu lựa chọn màu miễn phí")
e("1fglfg2", "chia sẻ tranh", "bỏ Recolor vì giá", "SUB_FATIGUE", "no longer have a subscription for due to the price", "Mất khách thuê bao Recolor vì giá")
e("1dhuer5", "yêu cầu gợi ý", "so Lake vs Pigment theo giá", "SUB_FATIGUE|COMPARISON", "which is a better colouring app for the price", "So sánh trực tiếp Lake và Pigment theo giá; Lake được cho là rẻ hơn")
e("1jcz4on", "yêu cầu gợi ý", "so Chroma vs Lake theo giá thuê bao", "SUB_FATIGUE|COMPARISON", "the more cheap in subscription", "Người mới hỏi app nào thuê bao rẻ hơn")
e("1kqs5ve", "yêu cầu gợi ý", "tô màu iPad, ưu tiên free", "SUB_FATIGUE", "Better free but if really good I can pay for it", "Ưu tiên miễn phí nhưng sẵn trả nếu thật tốt")
e("1mem9ju", "câu hỏi hành vi", "công tác không mang marker, thử app", "SUB_FATIGUE|CONVERSION", "how many colorings you finish before buying", "Hỏi cần tô bao nhiêu tranh trước khi trả tiền: điểm chuyển đổi mềm")
e("15zmn7s", "yêu cầu gợi ý", "iPad + Pencil, app free", "SUB_FATIGUE|TOOLS_REALISM", "they all have crazy high subscriptions", "Năm 2023 đã có than phiền thuê bao quá cao", "")
e("5d0287", "yêu cầu gợi ý", "iPad không tốn kém", "SUB_FATIGUE", "that subscription is a bit out of hand", "Than phiền thuê bao có từ 2016")
e("e4ua8p", "yêu cầu gợi ý", "tặng con gái iPad Pro + Pencil", "SUB_FATIGUE|SENIOR_FAMILY|NEW_DEVICE", "Have people lost their minds on the price", "2019: phụ huynh sốc vì giá app tô màu; 23 bình luận")
e("bq6cji", "yêu cầu gợi ý", "mua một lần", "SUB_FATIGUE|COMPARISON", "it’s all just a subscription now", "2019: Lake/Pigment đã chuyển sang thuê bao; người dùng cũ tiếc mô hình bán lẻ")
e("89q2xw", "yêu cầu gợi ý", "iPad mới, không thuê bao", "SUB_FATIGUE|NEW_DEVICE", "I have zero issue with paying for an app", "2018: sẵn trả tiền nhưng không thích thuê bao")
e("g5qsw7", "yêu cầu gợi ý", "sách tô người lớn, trả phí cố định", "SUB_FATIGUE", "It really irks me that subscriptions are now the norm", "2020: phản ứng với chuẩn thuê bao")
e("a59fvw", "yêu cầu gợi ý", "thư giãn, mua một lần, không ads", "SUB_FATIGUE|ADS_AVERSION|WELLNESS_USE", "single one time paid app", "2018: tô màu để thư giãn, đòi mua một lần và không ads")
e("f4lzpc", "yêu cầu gợi ý", "tặng ông bà iPad", "SUB_FATIGUE|ADS_AVERSION|SENIOR_FAMILY", "I **hate** subscriptions almost as I much as I hate ads", "2020: ghét thuê bao gần bằng ghét ads; tặng ông bà")
# --- AI backlash --------------------------------------------------------------------------------------------------------------------------------------------------------------
e("1w6nm79", "yêu cầu gợi ý", "tìm color-by-number không AI", "AI_BACKLASH", "so full of ai slop", "9/2026: tìm app color-by-number không AI; Zen Color bị coi 'AI slop'")
e("1tqby5v", "yêu cầu gợi ý", "tô theo số người lớn, không pixel, không AI", "AI_BACKLASH|COMPARISON", "don't use ai images", "5/2026: loại app dùng ảnh AI")
e("1no1ea1", "yêu cầu gợi ý", "tìm app không AI", "AI_BACKLASH|COMPARISON", "don't use AI for coloring pages", "9/2025: phát hiện Zen Color toàn ảnh AI và 'rất buồn'")
e("1o0b3t4", "yêu cầu gợi ý", "tìm app không AI, sẵn trả tiền", "AI_BACKLASH|SUB_FATIGUE", "I find them boring and unethical", "10/2025: AI bị coi 'nhàm chán và phi đạo đức'; vẫn sẵn trả cho app người vẽ")
e("1use3fd", "yêu cầu gợi ý", "Android, không ảnh AI", "AI_BACKLASH|ANDROID_GAP", "doesn't have AI images", "7/2026: khó tìm app người vẽ trên Android")
e("1vbw0ff", "yêu cầu gợi ý", "Android giống Happy Color, không AI", "AI_BACKLASH|ANDROID_GAP", "doesn't use Ai", "7/2026: nhu cầu 'giống Happy Color nhưng không AI'")
e("1pzpyf8", "yêu cầu gợi ý", "Android, app cũ dùng AI", "AI_BACKLASH|ANDROID_GAP", "lake isnt on android", "12/2025: Lake không có trên Android; app cũ dùng AI")
e("1pu01er", "yêu cầu gợi ý", "đang dùng Lake nhưng nghi AI", "AI_BACKLASH|COMPARISON", "the app uses ai I think", "12/2025: nghi ngờ AI ngay cả ở Lake; hỏi support xác nhận")
e("1fboskk", "câu hỏi", "dùng Zen Color nhiều năm, nghi AI", "AI_BACKLASH", "I’d rather support a coloring app that has people draw the pictures", "9/2024: sẵn ủng hộ app có người thật vẽ")
e("1sab997", "ý kiến cạnh tranh", "Pigment bắt chước Lake", "COMPARISON|PRAISE", "They work with real artists", "4/2026: Lake được khen vì 'làm việc với hoạ sĩ thật'; định vị 'real artists' hoạt động")
# --- tools realism / not tap-to-fill ----------------------------------------------------------------------------------------------------------------------------------
e("1hsit9s", "yêu cầu gợi ý", "iPad + Pencil, tô theo số kiểu nét", "TOOLS_REALISM", "is not tap to fill", "1/2025: nhu cầu tô bằng nét Pencil thay vì chạm-để-đổ-màu")
e("1kfm2i3", "yêu cầu gợi ý", "tô theo số nhưng dùng bút", "TOOLS_REALISM", "is tap to paint", "5/2025: mọi app color-by-number đều tap-to-paint")
e("14dxj42", "yêu cầu gợi ý", "iPad + Pencil", "TOOLS_REALISM", "actually requires you to move the pencil", "2023: cùng nhu cầu, lặp lại nhiều năm")
e("1bgjvat", "yêu cầu gợi ý", "Android tablet", "TOOLS_REALISM|ANDROID_GAP", "you actually use the brush", "3/2024")
e("1pisrny", "yêu cầu gợi ý", "tắt highlight màu theo số", "TOOLS_REALISM", "didn’t highlight all of a number", "12/2025: muốn tự tìm vùng cần tô")
e("1f5dsfd", "yêu cầu gợi ý", "iPad, tô sách người lớn", "TOOLS_REALISM", "doesn’t just fill in the space", "8/2024: không muốn đổ màu tự động")
e("1op7x0s", "thảo luận", "dùng Procreate để tô", "TOOLS_REALISM|IMPORT_OWN_PAGES|COMPARISON", "I want the feel of actually coloring", "11/2025: Procreate 'tốt hơn mọi app tô màu' vì cảm giác tô thật; 14 bình luận")
e("1hq2m7t", "yêu cầu gợi ý", "import tranh theo số vào Procreate/Pigment", "TOOLS_REALISM|IMPORT_OWN_PAGES", "color with streaks instead of taps", "12/2024")
e("1k16mev", "yêu cầu gợi ý", "không muốn color-by-number", "TOOLS_REALISM|COMPARISON", "I personally hate color by number", "4/2025: muốn tự do sáng tạo, từng thích Recolor")
e("1gsb3si", "yêu cầu gợi ý", "iPad, cozy coloring", "COZY_STYLE|TOOLS_REALISM", "it automatically stays inside the lines", "11/2024: Lake tự giữ trong nét, người dùng muốn tô ra ngoài")
e("1ictv29", "yêu cầu", "dùng Pigment và Lake", "TOOLS_REALISM|IMPORT_OWN_PAGES|COMPARISON", "their in app pages are much better", "1/2025: Lake thắng ở trang có sẵn; Pigment thắng ở import trang riêng và cọ")
e("1irp3qb", "yêu cầu gợi ý", "app tô nâng cao", "TOOLS_REALISM", "more advanced tools", "2/2025: muốn công cụ nâng cao (fade...)")
e("1r2l1nc", "yêu cầu gợi ý", "tô màu với stylus", "TOOLS_REALISM", "work well with a stylus", "2/2026")
e("16cj87q", "yêu cầu gợi ý", "thử màu trước khi tô", "COLOR_PLANNING", "struggling with planning my pages", "9/2023: nhu cầu xem trước phối màu; 19 bình luận")
e("1v2mmrg", "chia sẻ mẹo", "chọn màu khó", "COLOR_PLANNING", "found that most of them have drawbacks", "7/2026: chọn màu là điểm ma sát; điểm 145")
# --- import / cozy creators / marker bridge -----------------------------------------------------------------------------------------------------------------------------
e("1gp05ui", "yêu cầu gợi ý", "thấy Coco Wyo + Ohuhu marker, không muốn tốn hàng trăm USD", "MARKER_BRIDGE|COZY_STYLE", "I can’t spend $100’s on another temporary hobby", "11/2024: tô digital như bước thử trước khi mua marker; 22 bình luận")
e("1qo9iyf", "yêu cầu gợi ý", "thấy trang kiểu marker khắp nơi", "MARKER_BRIDGE|COZY_STYLE", "to not drop hundreds on markers", "1/2026: cùng kiểu, vẫn nguyên 2 năm sau")
e("1hpdav1", "chia sẻ tranh", "người mới tô digital trước", "MARKER_BRIDGE", "Digitally for now until I take the plunge", "12/2024: tô digital trước rồi mới mua marker; điểm 195")
e("1kws3g3", "yêu cầu gợi ý", "Samsung tablet, thấy trang digital trên TikTok", "DISCOVERY_TIKTOK|COZY_STYLE|ANDROID_GAP", "My Tiktok fyp lately has been full of digital coloring pages", "5/2025: TikTok là nơi người dùng thấy tô màu digital; app là bước tiếp theo")
e("1gi93f0", "hỗ trợ kỹ thuật", "mua bản in số Bobbie Goods", "IMPORT_OWN_PAGES|COZY_STYLE", "I purchased 3 digital prints from Bobbie Goods", "11/2024: người dùng mua tranh số của creator rồi mang vào app")
e("1ohuwvx", "yêu cầu gợi ý", "mua sách Colored Caramel, tô trên iPad", "IMPORT_OWN_PAGES|COZY_STYLE", "I recently purchased the cozy kitchen coloring book", "10/2025: sách cozy của creator + cần app nhập trang")
e("1k7j85i", "chia sẻ tranh", "tô trang creator bằng Lake", "COZY_STYLE|IMPORT_OWN_PAGES|PRAISE", "using the Lake coloring app on my iPad", "4/2025: cozy coloring + Lake; điểm 39")
e("1f8ra7x", "chia sẻ tranh", "dùng Recolor + tải từ Etsy", "IMPORT_OWN_PAGES|PRAISE", "digital downloads from Etsy", "9/2024: nguồn tranh số từ Etsy")
e("1izy9ok", "yêu cầu gợi ý", "vẽ iPad, tìm sách số", "COZY_STYLE|IMPORT_OWN_PAGES", "not really into the cutesy Bobbie Goods style", "2/2025: phong cách cozy không phải ai cũng thích")
e("1w1taq4", "chia sẻ tranh", "bộ Ohuhu + sách Diddl Cosy Life", "MARKER_BRIDGE|COZY_STYLE", "I’ve got the 320 Honolulu B alcohol marker set from Ohuhu", "8/2026: cộng đồng marker mua combo marker + sách cozy")
e("1iilx73", "yêu cầu gợi ý", "tìm sách thật giống tranh Lake", "COZY_STYLE", "I’m looking for similar books to these that I can color in real life", "2/2025: từ app sang sách giấy: hai chiều")
# --- wellness / sleep / stress / family -----------------------------------------------------------------------------------------------------------------------------------
e("1q3kwnv", "chia sẻ", "mất ngủ 03:30, tô để dịu não", "WELLNESS_USE|NIGHT_SLEEP|DISCOVERY_REDDIT|PRAISE", "tried Lake based on other Reddit users’ reviews", "1/2026: tìm app qua đánh giá trên Reddit; dùng để ngủ")
e("1vtzt1v", "yêu cầu gợi ý", "nam 23 tuổi, stress công việc tài chính", "WELLNESS_USE|WORK_STRESS", "feeling super stressed out at work", "8/2026: người trẻ đi làm stress; chọn tô màu")
e("1m5vacg", "yêu cầu gợi ý", "tô màu ở chỗ làm bằng Zen", "WELLNESS_USE|WORK_STRESS", "I do a lot of coloring on the Zen app at work", "7/2025: dùng giữa giờ làm; chán vì tranh/màu lặp")
e("1oc4ing", "yêu cầu gợi ý", "tô digital khi trầm cảm, nằm giường", "WELLNESS_USE", "when I’m depressed and stuck in bed", "10/2025")
e("1iq1v19", "chia sẻ tranh", "tô để giải toả cuối ngày", "WELLNESS_USE|PRAISE", "great way to destress at the end of the day", "2/2025")
e("1gxq4zt", "ý kiến về app", "mẹ có con nhỏ, tô trong tối trên điện thoại", "WELLNESS_USE|NIGHT_SLEEP|PRAISE", "in the dark and on my phone is the only way I have time", "11/2024: mẹ bỉm tô ban đêm; cần chế độ tối/thao tác một tay")
e("1g4lare", "yêu cầu gợi ý", "từng dùng Pigment khi lo âu, mất app trên Android", "WELLNESS_USE|ANDROID_GAP", "When my anxiety was bad a few years ago I downloaded Pigment", "10/2024")
e("dlc3x4", "chia sẻ", "tô để giảm cơn hoảng loạn", "WELLNESS_USE", "coloring helps mitigate anxiety attacks", "2019: thói quen kéo dài nhiều năm")
e("s0oxj7", "chia sẻ", "ADHD, tay cần bận khi xem TV", "WELLNESS_USE|ADHD_FOCUS", "I need to do something with my hands", "1/2022")
e("1eu87nb", "yêu cầu gợi ý", "đau cổ tay, tô digital", "ACCESSIBILITY", "Doc says carpal tunnel", "8/2024: tô digital vì đau tay")
e("1fhmjgn", "yêu cầu gợi ý", "tặng bà 93 tuổi iPad đầu tiên", "SENIOR_FAMILY|NEW_DEVICE", "93 year old grandmothers first iPad", "9/2024: người trẻ chọn app cho cụ cao tuổi; 20 bình luận")
e("1g3oa0m", "yêu cầu gợi ý", "tìm cho người lớn tuổi", "SENIOR_FAMILY|ADS_AVERSION", "for an elderly person", "10/2024: tiêu chí: iOS, rẻ, riêng tư, nội dung gia đình, dễ dùng")
e("1lyfpnj", "yêu cầu gợi ý", "cho bố bạn lớn tuổi, Android", "SENIOR_FAMILY|ADS_AVERSION|ANDROID_GAP", "we're happy to buy it, but no ads", "7/2025: trả tiền để không ads")
e("1rglewd", "yêu cầu gợi ý", "dùng chung cho con và người lớn", "SENIOR_FAMILY|ADS_AVERSION", "no ads, simple enough for kids", "2/2026: gia đình, không ads, sẵn trả")
e("1mzjoio", "yêu cầu gợi ý", "cả nhà nhiều tuổi", "SENIOR_FAMILY", "works for all ages in my family", "8/2025")
e("1h7cpvk", "yêu cầu gợi ý", "iPad M4 mới", "NEW_DEVICE", "just got my first, M4 11", "12/2024: khoảnh khắc mua iPad mới")
e("1ko13ju", "yêu cầu gợi ý", "vừa mua iPad", "NEW_DEVICE", "I just ordered one", "5/2025")
# --- ads / trust / scam -------------------------------------------------------------------------------------------------------------------------------------------------------
e("1gavoyd", "than phiền", "ads giả mạo trong app tô màu", "ADS_AVERSION|TRUST", "pop up ads that look like they", "10/2024: ads dạng cài đặt giả/lừa")
e("1f1n0t7", "yêu cầu gợi ý", "app tô màu toàn bản sao đáng ngờ", "TRUST|COMPARISON", "so scammy and looks like it’s a clone", "8/2024: kệ app đầy bản sao, người dùng mất niềm tin")
e("1o6aawi", "yêu cầu gợi ý", "không ads, offline", "ADS_AVERSION|OFFLINE_TRAVEL", "doesn't have any ads and can be used offline", "10/2025")
e("1em9eg7", "yêu cầu gợi ý", "chuyến bay dài, tô offline", "OFFLINE_TRAVEL", "I have a long flight coming up", "8/2024: ca dùng khi bay")
e("1j2walk", "chia sẻ", "ibisPaint X để tô", "ADS_AVERSION|PRAISE", "you just have to watch a short ad and they’re unlocked", "3/2025: mở khoá bằng xem quảng cáo được chấp nhận")
# --- discovery & GTM ---------------------------------------------------------------------------------------------------------------------------------------------------------
e("1ikmcf6", "chia sẻ tranh", "tải Lake vì thấy được giới thiệu", "DISCOVERY_APPSTORE_FEATURED|PRAISE", "I’ve seen it featured on the app store", "2/2025: người dùng mới biết Lake qua mục giới thiệu của App Store")
e("1d9m0ss", "chia sẻ app", "BuddyColo", "DISCOVERY_INSTAGRAM|COMMUNITY", "I only saw this app on French instagram", "6/2024: app tô màu nhỏ lan qua Instagram Pháp")
e("1owk4jh", "chia sẻ", "mới tải color-by-number", "DISCOVERY_AD|PRAISE", "I got those ads from color by number", "11/2025: biết app từ quảng cáo")
e("1nvycf3", "bài của nhân viên", "Lake đăng ở r/cozygames", "STAFF_SEEDING|COZY_STYLE", "full disclosure: I work at Lake", "10/2025: Lake có nhân viên chủ động đăng trong cộng đồng game cozy")
e("1wtzzzo", "chia sẻ danh sách", "game cozy trên iPad", "COZY_STYLE|COMMUNITY", "I’m still very much in my cozy iPad games era", "9/2026: cộng đồng game cozy iPad dùng Lake như một trong 3 game")
e("1tvctwt", "thảo luận", "app thư giãn/hobby trên iPad", "WELLNESS_USE|DISCOVERY_REDDIT", "I am more interested in using my iPad to unwind", "6/2026: thread gợi ý app thư giãn trên iPad; điểm 58")
e("1rrg00c", "thảo luận", "app khiến iPad hữu ích", "DISCOVERY_REDDIT|NEW_DEVICE", "color", "3/2026: thread nhiều app iPad (điểm 258) có nhắc tô màu")
e("1udoxyn", "chia sẻ tranh", "dùng thử Lake, trước đây tô bút chì giấy", "MARKER_BRIDGE|TRIAL|PRAISE", "I got a trial with the Lake app", "6/2026: chuyển từ giấy sang digital qua dùng thử")
e("1hgz57z", "yêu cầu gợi ý", "dùng Happy Color, muốn nhiều danh mục", "CONTENT_REQUEST|COMPARISON", "way more categories", "12/2024: muốn danh mục nhân vật (Marvel...)")
e("1n50rq8", "yêu cầu gợi ý", "Android, Happy Color được khen", "PRAISE|ANDROID_GAP|COMPARISON", "I know happy color is the best", "8/2025")
e("1gvb6q7", "ý kiến về app", "giới thiệu Recolor", "PRAISE", "I’ve had it for 3 years and it’s honestly the best", "11/2024: khen Recolor (3 năm dùng)")
e("1ld5wf5", "chia sẻ tranh", "tô thư giãn trên iPad", "WELLNESS_USE|PRAISE", "extremely relaxing and satisfying", "6/2025: 143 màu, 3 giờ")
e("1nys6wc", "yêu cầu gợi ý", "muốn tô trang thấy trên Reddit, chưa muốn mua sách", "SUB_FATIGUE|COZY_STYLE|ANDROID_GAP", "don't want to spend money on the books just yet", "10/2025: ngưỡng chi thấp khi mới vào")
e("1jt6kc1", "yêu cầu gợi ý", "không có tiền mua marker", "MARKER_BRIDGE|SUB_FATIGUE", "don't have the funds to start physically coloring", "4/2025: tô digital vì rào cản chi phí")
e("1tu37z7", "hướng dẫn", "tô trang số miễn phí bằng Infinite Painter", "FREE_WORKAROUND|IMPORT_OWN_PAGES", "NOT AN AD", "6/2026: cộng đồng có cách tô miễn phí bằng app vẽ chung")
e("1oh8892", "yêu cầu gợi ý", "người mới, iPad, chọn giữa Lake/Pigment/Artasy", "COMPARISON|NEW_DEVICE", "new to digital coloring", "10/2025: gợi ý nhu cầu 'đơn giản mà vui trên iPad'", "Artasy (chỉ dùng nhu cầu chung; không phân tích sản phẩm)")
# --- dev promos (indie coloring apps on r/iosapps, r/AppHookup ...) ----------------------------------------------------------------------------------------------------
e("1kfc5ps", "bài của nhà phát triển", "mời góp ý đổi premium", "DEV_PROMO", "free premium access to my app in return for honest feedback", "5/2025: Zenful Coloring dùng quyền premium để đổi góp ý; điểm 16/11 bình luận")
e("1jttj7n", "bài của nhà phát triển", "ra mắt Zenful, dùng thử 7 ngày", "DEV_PROMO|WELLNESS_USE", "manage their daily stress and anxiety", "4/2025: định vị giảm stress + trial 7 ngày")
e("1jygkap", "bài của nhà phát triển", "giảm 80% gói năm", "DEV_PROMO", "80% discount for one year", "4/2025: gói năm $8.99 sau giảm; 0 bình luận")
e("1n2p8wm", "bài của nhà phát triển", "mã khuyến mãi 1 năm Smarty Colours", "DEV_PROMO|ADS_AVERSION", "no ads & no gimmicks", "8/2025: định vị 'không ads, không chiêu' + Apple Pencil; 20 mã")
e("1p8d9jy", "bài ưu đãi", "deal app miễn phí trọn đời", "DEV_PROMO", "free for 3 days", "11/2025: deal 3 ngày; 36 điểm/17 bình luận (cao nhất nhóm bài promo)")
e("1rxownm", "bài của nhà phát triển", "tìm beta tester cho app 3D cozy", "DEV_PROMO|COZY_STYLE", "cozy 3D coloring app for iOS", "3/2026: Plume 3D tìm beta tester")
e("1sf9zew", "bài của nhà phát triển", "ra mắt Plume 3D", "DEV_PROMO", "I launched my first app today", "4/2026: điểm 22/24 bình luận")
e("1s6mqz5", "bài của nhà phát triển", "chi phí build app tô màu", "DEV_PROMO", "Thirty thousand dollars to build", "3/2026: tiêu đề nhấn chi phí build vs giá $3/tháng")
e("1nhi2fk", "bài của nhà phát triển", "app tạo trang tô bằng AI", "DEV_PROMO|AI_FEATURE", "turns any idea into a coloring page", "9/2025")
e("1pmy9vw", "bài của nhà phát triển", "cha làm app chuyển ảnh thành trang tô", "DEV_PROMO|SENIOR_FAMILY", "My daughter was asking for screen time", "12/2025")
e("1pw5vpn", "bài của nhà phát triển", "tặng iPad dịp lễ, app tô cho trẻ", "DEV_PROMO|NEW_DEVICE|SEASONAL", "Gifted an iPad This Holiday", "12/2025: bám khoảnh khắc iPad quà tặng dịp lễ")
e("1ugtjhy", "bài của nhà phát triển", "app in tranh cho người lớn", "DEV_PROMO", "I built a print-first coloring app for adults", "6/2026")
e("1x4gvwh", "bài của nhà phát triển", "game pixel coloring Android", "DEV_PROMO", "I’m an indie developer working on a game", "10/2026")
e("1l9u95j", "bài khó tin cậy", "khen Chroma (có thể là shill)", "PRAISE|AI_FEATURE", "I can use AI to make my own pages", "6/2025: khen app AI; 0 điểm; nghi tiếp thị ngầm")
e("1sislxu", "bài của nhà phát triển", "[DEV] Plume 3D trên r/iosgaming", "DEV_PROMO", "Cozy 3D coloring app", "4/2026")


# --- added after the retry of throttled query pairs (r/ipad etc.) -------------------------------------------------------------------------------------------------------
e("aqq96b", "yêu cầu gợi ý", "iPad Pencil, không đổ màu tự động", "TOOLS_REALISM", "where it doesn’t just fill in the color for you", "2/2019 nhưng điểm 112/27 bình luận: nhu cầu nét tô thật có từ 2019")
e("18lj7jk", "yêu cầu gợi ý", "muốn tô thật, không chạm đổ vùng", "TOOLS_REALISM", "actually lets you color not just taping", "12/2023")
e("1qzurng", "yêu cầu gợi ý", "tô ảnh đen trắng trong nét", "IMPORT_OWN_PAGES|TOOLS_REALISM", "color it within the lines", "2/2026")
e("1ik07uv", "ý kiến về app", "dùng Happy Color nhưng thấy ít tự do", "TOOLS_REALISM|COMPARISON", "your only “freedom” is what coloring image to choice", "2/2025: người dùng Happy Color tự nhận hạn chế tự do")
e("1jq1rew", "yêu cầu gợi ý", "Android, không color-by-number, không kiên nhẫn tô giấy", "ANDROID_GAP|TOOLS_REALISM", "don't really have the patience for physical coloring", "4/2025")
e("1i6rzmh", "thảo luận", "dùng Procreate để tô, cọ có sẵn nhàm", "TOOLS_REALISM|IMPORT_OWN_PAGES", "I’m big into coloring on procreate", "1/2025: Procreate thành chỗ tô; cần bộ cọ mới")
e("1m4zob4", "yêu cầu gợi ý", "tô có âm thanh/rung như thật", "TOOLS_REALISM|SOUND_HAPTIC", "makes noises like you’re actually coloring", "7/2025: nhu cầu âm thanh/haptic; khớp ASMR của Lake/Infinity")
e("1q6i9du", "yêu cầu gợi ý", "iPad a16 + Apple Pencil, mua một lần", "SUB_FATIGUE|TOOLS_REALISM|NEW_DEVICE", "preferably free or atleast not too expensive, one time purchase", "1/2026")
e("1hus1t0", "yêu cầu gợi ý", "vừa mua Pencil, free tier nhàm", "SUB_FATIGUE|NEW_DEVICE", "boring photos unless you pa", "1/2025: free tier toàn ảnh nhàm nếu không trả")
e("1pmlog3", "yêu cầu gợi ý", "iPad, không thuê bao tháng, muốn đăng tranh", "SUB_FATIGUE|COMMUNITY", "that I don’t have to pay a monthly subscription for", "12/2025")
e("ug47pk", "yêu cầu gợi ý", "mới có iPad, thích tô, ngân sách thấp", "SUB_FATIGUE|NEW_DEVICE", "without breaking the bank", "5/2022: 32 bình luận")
e("1qqwvoa", "yêu cầu gợi ý", "tìm app hoạ sĩ thật, giá vừa; yêu Lake", "AI_BACKLASH|SUB_FATIGUE|COMPARISON", "use real art, from the artists and not ai generated", "1/2026")
e("1ffzay1", "yêu cầu gợi ý", "Android, free hoặc rất rẻ", "ANDROID_GAP|SUB_FATIGUE", "free to very cheap price range", "9/2024")
e("1n6846l", "yêu cầu gợi ý", "app vẽ/tô cho trẻ, không ads", "SENIOR_FAMILY|ADS_AVERSION", "100% ad-free", "9/2025")
e("1l97eqs", "yêu cầu gợi ý", "color-by-number nhiều người chơi", "CO_COLORING|COMMUNITY", "Looking for multiplayer color by number type game", "6/2025: nhu cầu tô cùng nhau")
e("frlazv", "yêu cầu gợi ý", "tô cùng con ở xa trên hai iPad", "CO_COLORING|SENIOR_FAMILY", "color simultaneously with my son over the internet", "3/2020: nhu cầu đồng tô; sẵn trả")
e("1m3shd6", "yêu cầu gợi ý", "tìm tên app thấy trong video YouTube", "DISCOVERY_YOUTUBE|NEW_DEVICE", "I came across a YouTube video where a guy is using an iPad", "7/2025: người dùng thấy app qua video rồi phải hỏi tên")
e("1hkix95", "bài ưu đãi", "deal Tayasui Color miễn phí hôm nay", "DEAL_POST", "Digital coloring book with 54 drawings", "12/2024: deal $7,99 -> miễn phí đạt 98 điểm ở r/AppHookup: cộng đồng deal phản ứng mạnh với app tô một lần")

# ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
codes_vi = {"SUB_FATIGUE": "mệt mỏi vì thuê bao / muốn mua một lần", "ADS_AVERSION": "ghét quảng cáo / muốn không ads", "AI_BACKLASH": "phản đối ảnh AI / muốn người thật vẽ", "TOOLS_REALISM": "muốn nét tô thật, không tap-to-fill",
            "IMPORT_OWN_PAGES": "nhập trang tô của creator (Etsy/Patreon/Procreate)", "COZY_STYLE": "phong cách cozy (Bobbie Goods/Coco Wyo/...)", "MARKER_BRIDGE": "cầu nối marker cồn/hobby vật lý",
            "ANDROID_GAP": "khoảng trống Android", "WELLNESS_USE": "dùng cho stress/lo âu/ngủ", "NIGHT_SLEEP": "dùng ban đêm/trước ngủ", "SENIOR_FAMILY": "tìm cho người lớn tuổi/gia đình/trẻ", "NEW_DEVICE": "vừa có iPad mới",
            "DISCOVERY_TIKTOK": "biết qua TikTok", "DISCOVERY_REDDIT": "biết qua Reddit", "DISCOVERY_APPSTORE_FEATURED": "biết qua mục giới thiệu App Store", "DISCOVERY_AD": "biết qua quảng cáo", "DISCOVERY_INSTAGRAM": "biết qua Instagram",
            "DEV_PROMO": "bài quảng bá của nhà phát triển indie", "STAFF_SEEDING": "nhân viên thương hiệu đăng trong cộng đồng", "COMPARISON": "so sánh app với app", "PRAISE": "khen app", "OFFLINE_TRAVEL": "offline / đi lại",
            "COLOR_PLANNING": "ma sát chọn màu", "COMMUNITY": "cộng đồng", "FREE_WORKAROUND": "cách tô miễn phí", "CONVERSION": "điểm chuyển đổi", "TRIAL": "dùng thử", "ADHD_FOCUS": "ADHD / tập trung", "ACCESSIBILITY": "đau tay/khả năng tiếp cận",
            "TRUST": "mất tin tưởng / app nhái", "WORK_STRESS": "stress công việc", "CONTENT_REQUEST": "yêu cầu thêm nội dung", "SEASONAL": "dịp lễ/mùa", "AI_FEATURE": "tính năng AI", "SOUND_HAPTIC": "âm thanh/rung như tô thật", "CO_COLORING": "tô cùng nhau", "DEAL_POST": "bài ưu đãi/deal", "DISCOVERY_YOUTUBE": "biết qua YouTube"}
rows, missing = [], []
today = dt.date(2026, 10, 17)
for tid, ttype, need, codes, hint, impl, own in E:
    r = raw.get(tid)
    if not r:
        missing.append(("no_thread", tid)); continue
    title, text = r["title"], r["text"]
    full = (title + " . " + re.sub(r"\s+", " ", text)).strip()
    nf = norm(full); nh = norm(hint)
    m = re.search(re.escape(nh), nf, re.I)
    if not m:
        missing.append(("hint_not_found", tid, hint)); quote = ""
    else:
        toks_before = nf[:m.start()].split(); start_w = max(0, len(toks_before) - 3)
        words = full.split()
        # map using original text (norm keeps lengths) -> take words from start_w
        quote_words = words[start_w:start_w + 15]
        qtxt = " ".join(quote_words)
        if norm(hint).lower().split()[-1] not in norm(qtxt).lower():
            quote_words = words[len(toks_before):len(toks_before) + 15]; qtxt = " ".join(quote_words)
        quote = qtxt
    d = r["created_date_utc"][:10]
    y = int(d[:4])
    apps = [n for n, p in NAMED.items() if re.search(p, norm(full), re.I)]
    conf = "Thấp" if (y <= 2023 or "DEV_PROMO" in codes or ttype == "bài khó tin cậy") else "Trung bình"
    rows.append({"thread_id": tid, "permalink": r["permalink"], "subreddit": "r/" + r["subreddit"], "date_utc": d, "recency_bucket": (str(y) if y >= 2024 else "<=2023"),
                 "in_90d_window": int(dt.date(2026, 7, 18) <= dt.date.fromisoformat(d) <= today), "score": r["score"], "num_comments": r["num_comments"], "thread_type": ttype, "user_need_or_stage": need,
                 "theme_codes": codes, "theme_codes_vi": "; ".join(codes_vi.get(c, c) for c in codes.split("|")), "apps_named": "|".join(apps), "evidence_quote_le15w": quote,
                 "gtm_implication_vi": impl, "own_product_note": own,
                 "source": "Reddit public posts via Arctic Shift archive (scripts/reddit_voice_crawl.py + reddit_voice_filter.py; dataset gtm_us_coloring_20261017); posts only (no comments)",
                 "tier": "T3", "confidence": conf,
                 "caveat": "Lời kể công khai của người đăng, mẫu tự chọn; chỉ có bài đăng (không có bình luận); điểm/bình luận là số tại lúc kho lưu chụp; bài <=2023 chỉ để thấy độ bền của nhu cầu"})
cols = list(rows[0].keys())
with (VOICE / "reddit_threads_coded.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
print("coded threads:", len(rows), "| problems:", missing)
cnt = collections.Counter(c for r in rows for c in r["theme_codes"].split("|"))
print(dict(cnt.most_common()))
by_year = collections.Counter(r["recency_bucket"] for r in rows)
print("by recency:", dict(by_year))
subs = collections.Counter(r["subreddit"] for r in rows)
print("by subreddit:", dict(subs.most_common()))
