import re

with open('brand-positioning-evaluation-2025.html', 'r', encoding='utf-8') as f:
    c = f.read()

# Fix remaining conclusion boxes
fixes = {
    'monetization va chiến lược gia de chuyển đổi thanh doanh thu tot hon':
    'monetization và chiến lược giá để chuyển đổi thành doanh thu tốt hơn',
    'trong cac thị trường. Cần mở kênh Transfer va tăng cường':
    'trong các thị trường. Cần mở kênh Transfer và tăng cường',
    'voi 89.6% download va 83.3% revenue':
    'với 89.6% download và 83.3% revenue',
    'CPI thấp nhất va rating cao nhất trong tất cả thị trường':
    'CPI thấp nhất và rating cao nhất trong tất cả thị trường',
    'Giai đoạn som': 'Giai đoạn sớm',
    'từ điển truoc': 'từ điển trước',
}
for old, new in fixes.items():
    c = c.replace(old, new)

# Inject qualitative section before radar (section 07)
radar_marker = '<span class="section-num">07</span> Radar'
qual_html = """
<div class="section" style="margin-bottom:32px;background:#fff;border-radius:14px;padding:32px;box-shadow:0 2px 16px rgba(0,0,0,.06)">
<div style="display:flex;align-items:center;gap:12px;margin-bottom:24px">
<span class="section-number" style="background:#1371E2;color:#fff;width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:14px">07</span>
<span style="font-size:20px;font-weight:700">Đánh Giá Định Tính Từ Người Dùng</span>
</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-bottom:24px">
<div style="background:#eafaf0;border-radius:10px;padding:20px;border:1px solid #31CC66">
<h3 style="color:#1e7c3e;font-size:15px;margin-bottom:12px">Chủ đề tích cực</h3>
<ul style="font-size:13px;line-height:2;padding-left:16px">
<li><strong>AI Chat & Hội thoại</strong> (720+ mentions) &mdash; luyện tập tương tác</li>
<li><strong>Hỗ trợ khách hàng</strong> (805 mentions) &mdash; phản hồi nhanh</li>
<li><strong>Giá trị Premium</strong> (659 mentions) &mdash; giá hợp lý, đáng đầu tư</li>
<li><strong>Hỗ trợ ôn thi JLPT</strong> &mdash; "Nice! I passed N5 by using this app"</li>
<li><strong>Hỗ trợ cuộc sống tại Nhật</strong> &mdash; du học, làm việc, giao tiếp</li>
</ul>
</div>
<div style="background:#fbebea;border-radius:10px;padding:20px;border:1px solid #D9362A">
<h3 style="color:#D9362A;font-size:15px;margin-bottom:12px">Chủ đề tiêu cực</h3>
<ul style="font-size:13px;line-height:2;padding-left:16px">
<li><strong>Lỗi app & hiệu suất</strong> (175 mentions) &mdash; bugs, crash, scanner</li>
<li><strong>AI không hiểu ngữ cảnh</strong> (137 mentions) &mdash; lặp lại, không nhớ</li>
<li><strong>Nhận diện giọng nói</strong> (37 mentions) &mdash; không nhận dạng phát âm</li>
<li><strong>Chất lượng dịch</strong> (34 mentions) &mdash; dịch máy, camera lỗi</li>
<li><strong>Giá Premium</strong> (33 mentions) &mdash; giới hạn thiết bị</li>
</ul>
</div>
</div>
<div style="margin-bottom:20px">
<h3 style="font-size:15px;margin-bottom:12px">Nhận thức thương hiệu từ người dùng</h3>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px">
<div style="background:#e7f1fc;border-radius:8px;padding:16px;text-align:center">
<div style="font-size:11px;color:#888;font-weight:600;text-transform:uppercase">Nhận thức chính</div>
<div style="font-size:16px;font-weight:700;color:#1371E2;margin:8px 0">Từ điển tiếng Nhật</div>
<div style="font-size:11px;color:#666">Tra cứu, dịch thuật</div>
</div>
<div style="background:#fff8e6;border-radius:8px;padding:16px;text-align:center">
<div style="font-size:11px;color:#888;font-weight:600;text-transform:uppercase">Nhận thức phụ</div>
<div style="font-size:16px;font-weight:700;color:#9c7000;margin:8px 0">Công cụ học tập</div>
<div style="font-size:11px;color:#666">Ôn thi JLPT, du học, làm việc tại Nhật</div>
</div>
<div style="background:#f4eafa;border-radius:8px;padding:16px;text-align:center">
<div style="font-size:11px;color:#888;font-weight:600;text-transform:uppercase">Nhận thức mới nổi</div>
<div style="font-size:16px;font-weight:700;color:#571c7c;margin:8px 0">AI Chat Partner</div>
<div style="font-size:11px;color:#666">Luyện nói &mdash; chất lượng chưa đều</div>
</div>
</div>
</div>
<div style="background:#e7f1fc;border-left:4px solid #1371E2;border-radius:0 8px 8px 0;padding:16px 20px;font-size:13px;line-height:1.7">
<strong>Đánh giá:</strong> Người dùng đã nhận thức Mazii vượt ra ngoài từ điển &mdash; họ nói về ôn thi JLPT, du học, làm việc tại Nhật. Tuy nhiên, <strong>lỗi app (175 mentions) là rào cản lớn nhất cho brand perception</strong>. AI chưa đủ thông minh để đóng vai bạn đồng hành &mdash; ưu tiên: fix bugs &gt; nâng cấp AI &gt; cải thiện voice recognition.
</div>
</div>
"""

if radar_marker in c:
    # Insert qualitative section before radar, and change radar to 08
    c = c.replace(radar_marker, qual_html + '\n<span class="section-num">08</span> Radar')
    print("Qualitative section injected, radar changed to 08")
else:
    print("WARNING: radar marker not found")

# Update section numbers: 08 matrix -> 09, existing deep dive/recommendations stay
# Actually let's check what numbers exist after our change
nums = re.findall(r'class="section-num">(\d+)</span>', c)
print(f"Section numbers found: {nums}")

with open('brand-positioning-evaluation-2025.html', 'w', encoding='utf-8') as f:
    f.write(c)

print(f"Done! File size: {len(c):,} chars")
