import pathlib
p = pathlib.Path(__file__).resolve().parent / "reddit_coding.py"
s = p.read_text(encoding="utf-8")
new_entries = '''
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
'''
marker = "# ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\ncodes_vi"
assert marker in s
s = s.replace(marker, new_entries + "\n" + marker, 1)
s = s.replace('"AI_FEATURE": "tính năng AI"}', '"AI_FEATURE": "tính năng AI", "SOUND_HAPTIC": "âm thanh/rung như tô thật", "CO_COLORING": "tô cùng nhau", "DEAL_POST": "bài ưu đãi/deal", "DISCOVERY_YOUTUBE": "biết qua YouTube"}', 1)
p.write_text(s, encoding="utf-8")
print("patched; entries now", s.count("\ne("))
