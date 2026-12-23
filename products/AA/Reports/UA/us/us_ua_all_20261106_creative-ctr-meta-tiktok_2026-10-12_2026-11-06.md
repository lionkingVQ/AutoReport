# BÁO CÁO CTR CREATIVE META + TIKTOK — US iOS 12/10–06/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-06
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** Claude (ua-paid-ads, phân tích creative)
**Period so sánh:** Top 5 CTR vs bottom 5 CTR trong cùng kỳ | YoY: không áp dụng (creative mới)
**Nguồn dữ liệu:** Meta Ads API (act_2284374015311688, level ad + retention curve) · TikTok Ads API (advertiser 7491946626748170248, AUCTION_AD) · video tải từ bài IG/TikTok và thư viện TikTok Ads · số đã chuẩn hoá: `products/AA/Audited/ua/creative_ctr_meta_tiktok_running_imp1000_2026-10-12_2026-11-06.csv` · khung hình: `products/AA/Audited/ua/creative_frames_ctr_2026-10-12_2026-11-06/` · bản trực quan: `us_ua_all_20261106_creative-ctr-meta-tiktok_2026-10-12_2026-11-06.html` (cùng thư mục)
**Scope:** Creative đang chạy tại 06/11 (Meta `effective_status = ACTIVE`; TikTok `AD_STATUS_DELIVERY_OK` + ENABLE), impression > 1.000 cộng dồn cả kỳ, gộp các ad cùng một video. CTR Meta = CTR link; CTR TikTok = clicks / impressions. Meta có 10 creative đủ điều kiện (top 5 + bottom 5 là toàn bộ); TikTok có 14.

---

## 0. Chốt

- **Meta:** top 5 CTR TB 1,71% vs bottom 5 1,00%; TikTok: top 5 1,26% vs bottom 5 0,45%.
- **Khác biệt chính:** nhóm cao mở bằng tranh có màu ở giây 0, hook nêu vấn đề/lời hứa, tranh biến đổi giây 2–6.
- **Bằng chứng:** TikTok xem ≥6s 9,9% vs 4,1%; Meta xem hết 4,1% vs 2,6%; cùng campaign chênh lệch vẫn giữ.
- **Cần quyết:** sửa 3 giây đầu của 8 creative CTR thấp (mục 5.1); nhân bản khung "Tired of this?" và "How to improve…".
- **Rủi ro lớn nhất:** vị trí hiển thị Meta làm CTR cùng một video lệch 1,86% vs 0,98%; nhiều creative mới 1–5 nghìn impression.

---

## 1. Executive Summary

| Network | Vấn đề | Root cause (đã kiểm trên khung hình + số) | Giải pháp |
|---|---|---|---|
| Meta | Bottom 5 CTR 0,70–1,27% | Tranh hiện sau giây 3–8, mở bằng rút iPad / màn khoá; hook tả không khí; 1 creative do vị trí hiển thị | Cắt đoạn mở đầu, đổi hook; dùng IG Reels cho video đã thắng |
| TikTok | Bottom 5 CTR 0,31–0,59% | 0/5 có tranh màu ở giây 0; giây 2–6 còn dựng bối cảnh hoặc ảnh đứng yên | Mở bằng khung có màu, chèn From → To trong giây 2–6 |

---

## 2. Meta

### 2.1 Top 5 CTR cao nhất

| # | Creative | Campaign | Imp | CTR link | Giữ 3s | Giữ 6s | Xem hết | Install | CPI (VND) | Hook | 3 giây đầu |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Dots pattern | 26/10_IGreel | 1.761 | 2,16% | 22,8% | 13,3% | 2,3% | 12 | 39.451 | "Tired of this?" | Tranh phòng khách đã tô, tay chấm bi thủ công; 1,5s chuyển sang tranh màu đầy đủ |
| 2 | Brush | 26/10_IGreel, claude_5/11 | 4.097 | 1,86% | 29,1% | 17,7% | 3,6% | 17 | 50.538 | "Tired of this?" | Cùng khung Dots; phần sau demo tính năng brush |
| 3 | Cat 2 | 26/10_IGreel | 1.374 | 1,75% | 31,9% | 19,7% | 5,8% | 7 | 47.345 | "How to improve your coloring pages? :3" | Tranh pastel đã tô ở giây 0; "From this" → ~3s "To this" |
| 4 | Thỏ xem phim | anhdm_22/9 | 84.382 | 1,42% | 26,9% | 15,4% | 4,2% | 359 | 43.628 | "Let's color a late night page" | 0,5–2s màn hình chủ + hộp bút; 2,5s mới thấy tranh nét |
| 5 | Thỏ xem phim | Test creative 15/10 | 12.692 | 1,36% | 28,6% | 16,2% | 4,6% | 51 | 44.290 | "Let's color a late night page" | Cùng video với #4 |

### 2.2 Top 5 CTR thấp nhất

| # | Creative | Campaign | Imp | CTR link | Giữ 3s | Giữ 6s | Xem hết | Install | CPI (VND) | Hook | 3 giây đầu |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | Chó sofa | anhdm_22/9 | 3.550 | 1,27% | 37,7% | 18,9% | 3,1% | 17 | 43.972 | "Late night cozy coloring on my iPad" | Rút iPad khỏi túi, mở hộp bút, 2s bấm icon app |
| 7 | Chó 2 | Test creative 15/10 | 3.516 | 1,22% | 30,4% | 16,2% | 4,3% | 14 | 51.487 | Như #6 | Gần như cùng video với #6 |
| 8 | Thỏ gấu_Brush | huonglnq_26/10 | 9.601 | 0,98% | 25,4% | 16,0% | 2,0% | 39 | 42.520 | "Tired of this?" | Cùng file video với Brush (#2) |
| 9 | red-hood-wolf | claude_2/11 | 1.080 | 0,83% | 18,5% | 10,2% | 2,0% | 4 | 66.541 | "Pick a palette & Just create" | Phòng tối, màn hình chủ; tranh hiện ~giây 8 |
| 10 | bear-beanbag-laptop | claude_2/11 | 2.725 | 0,70% | 30,6% | 13,4% | 1,6% | 7 | 70.963 | "Officially an iPad girly" | Màn khoá, splash app; tranh hiện ~giây 5–7 |

### 2.3 Meta — nhóm cao khác nhóm thấp ở đâu

| Tiêu chí | Top 5 | Bottom 5 |
|---|---|---|
| CTR link trung bình | 1,71% | 1,00% |
| Tranh có màu ở giây 0 | 3/5 (Dots, Brush, Cat 2); 2 bài Thỏ xem phim hiện tranh nét ở giây 2,5 | 1/5 (Thỏ gấu_Brush, cùng video Brush); còn lại tranh hiện sau giây 3–8 |
| Hook text | 3/5 vấn đề/lời hứa | 4/5 tả không khí |
| Giữ 3s (TB) | 27,9% | 28,5% |
| Giữ 6s (TB) | 16,5% | 14,9% |
| Xem hết (TB) | 4,1% | 2,6% |
| Vị trí hiển thị | 3 creative đầu cùng campaign IG Reels | Thỏ gấu_Brush ngoài IG Reels: cùng video Brush, CTR 0,98% vs 1,86% |

Giữ 3s của hai nhóm gần bằng nhau: khác biệt CTR nằm ở thứ người xem thấy khi dừng lại (tranh màu + hook vấn đề vs cảnh dựng bối cảnh) và ở vị trí hiển thị. #6–#7 có khoảng tin cậy chồng với #4–#5; phần chắc chắn là top 3 so với red-hood và bear.

---

## 3. TikTok

### 3.1 Top 5 CTR cao nhất

| # | Creative | Imp | CTR | Xem ≥2s | Xem ≥6s | Xem hết | Install | CPI (VND) | Hook | 3 giây đầu |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | "What do you wanna learn next" | 1.417 | 1,55% | 20,8% | 13,6% | 0,7% | 2 | 117.197 | "How to improve your coloring pages? :3" | Cùng video Cat 2 bên Meta |
| 2 | "Need a cozy night?" | 2.718 | 1,43% | – | – | – | 3 | 99.313 | "Need a cozy night? Artasy got you" | Bài ảnh carousel |
| 3 | Color Peek | 4.665 | 1,24% | 13,9% | 8,8% | 1,3% | 20 | 34.609 | "Color with me (beginner edition)" | Tranh nét + bảng màu; giây 2 có ô màu tham chiếu |
| 4 | Blanket | 21.710 | 1,06% | 23,2% | 7,5% | 2,3% | 82 | 34.149 | Không chữ | Quay màn hình, giây 0,5 đã đổ màu |
| 5 | Polka dots | 19.400 | 1,04% | 21,9% | 9,9% | 1,5% | 81 | 27.617 | "Manually tapping 500 polka dots? Stop doing that" | Cùng video Dots pattern bên Meta |

### 3.2 Top 5 CTR thấp nhất

| # | Creative | Imp | CTR | Xem ≥2s | Xem ≥6s | Xem hết | Install | CPI (VND) | Hook | 3 giây đầu |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | Study reset | 3.566 | 0,59% | 14,5% | 4,7% | 0,8% | 3 | 54.784 | "POV: Turning off academic stress in 30 seconds" | Cô gái gục đầu; tranh hiện ~giây 8 |
| 11 | Gấu thỏ 2 | 5.126 | 0,55% | 13,3% | 3,7% | 0,8% | 19 | 21.983 | Không chữ | Tranh nét trắng đen, 3s chỉ tô một chi tiết |
| 12 | "Way to make your day" | 2.533 | 0,43% | 18,4% | 5,2% | 0,4% | 6 | 22.570 | "POV: you can customize your coloring piece" | Cốc thật che màn hình; tranh cốc ở giây 3 |
| 13 | "5 brushes" | 2.183 | 0,37% | 17,1% | 4,3% | 0,4% | 2 | 42.901 | "5 brushes for every piece" | TV, cửa sổ, màn hình chủ; tranh ~giây 5 |
| 14 | Capybara timelapse | 4.803 | 0,31% | 14,9% | 2,5% | 0,5% | 6 | 34.508 | "before / after" | Hai ảnh nhỏ đứng yên |

### 3.3 TikTok — nhóm cao khác nhóm thấp ở đâu

| Tiêu chí | Top 5 | Bottom 5 |
|---|---|---|
| CTR trung bình | 1,26% | 0,45% |
| Tranh có màu ở giây 0 | 3/4 video; Color Peek có ô màu ở giây 2; Cozy night là bài ảnh | 0/5 |
| Hook text | Vấn đề / lời hứa | POV / liệt kê / không chữ |
| Xem ≥2s (TB) | 20,0% | 15,6% |
| Xem ≥6s (TB) | 9,9% | 4,1% |
| Xem hết (TB) | 1,5% | 0,6% |
| Giây 2–6 | From → To, Step 1-4, màu lan dần | Bối cảnh hoặc ảnh đứng yên |

So trong cùng campaign, chênh lệch vẫn giữ: Polka dots 1,04% vs "5 brushes" 0,37% (26/10); Blanket 1,06% vs Capybara 0,31% (21/10, khoảng tin cậy 95% không chồng nhau).

---

## 4. Khác biệt giữa nhóm CTR cao và nhóm CTR thấp (gộp 2 network)

| Đặc điểm | Nhóm CTR cao | Nhóm CTR thấp |
|---|---|---|
| Giây 0 | Tay đang tô trên tranh có màu | Rút iPad, màn khoá, cảnh người, tranh nét trắng đen |
| Hook text | Vấn đề / lời hứa kỹ năng: "Tired of this?", "Stop doing that", "How to improve…" | Tả không khí, POV, liệt kê |
| Giây 2–6 | From → To, Step, Here's how | Dựng bối cảnh hoặc đứng yên |
| Video dùng ở cả 2 network | Dots pattern = Polka dots; Cat 2 = Learn next — top ở cả hai | – |

| Nhóm | Creative | CTR | CPI (VND) | Hướng xử lý |
|---|---|---|---|---|
| CTR cao, CPI thấp | Polka dots, Blanket, Color Peek (TikTok); Dots pattern (Meta) | 1,04–2,16% | 27,6–39,5 nghìn | Khuôn mẫu để nhân bản |
| CTR cao, CPI cao | Learn next, Cozy night (TikTok) | 1,43–1,55% | 99–117 nghìn | Hook kéo click nhưng người click không cài; chưa nhân bản |
| CTR thấp, CPI thấp | Gấu thỏ 2, Way to make your day (TikTok) | 0,43–0,55% | 22,0–22,6 nghìn | Không tắt theo CTR; giữ thân video, chỉ sửa 3 giây đầu |
| CTR thấp, CPI cao | red-hood, bear-beanbag (Meta); Study reset, "5 brushes" (TikTok) | 0,37–0,83% | 42,9–71,0 nghìn | Sửa 3 giây đầu trước; không cải thiện thì thay |

---

## 5. Đề xuất cải thiện (chưa thực thi)

### 5.1 Theo từng creative CTR thấp

| Network | Creative | Vấn đề ở 3 giây đầu | Sửa thế nào | Priority |
|---|---|---|---|---|
| Meta | Chó sofa / Chó 2 | Rút iPad, mở hộp bút, bấm icon app | Cắt 3 giây đầu; đặt khung tranh đã tô xong ở giây 0; đổi hook sang vấn đề/lời hứa | P2 |
| Meta | Thỏ gấu_Brush | Nội dung giống Brush (top 2) | Không sửa video; dùng vị trí IG Reels như campaign của Brush | P1 |
| Meta | red-hood-wolf | Phòng tối, màn hình chủ; tranh ~giây 8 | Cắt ~8 giây đầu, mở từ đoạn chọn palette; hook ví dụ "One palette, a whole new mood" | P1 |
| Meta | bear-beanbag | Màn khoá, splash app; tranh ~giây 5–7 | Cắt 5–7 giây đầu; hook ví dụ "Your coloring looks flat? Try this" | P1 |
| TikTok | Study reset | Cô gái gục đầu; tranh ~giây 8 | Giữ hook POV, chèn tranh màu ở giây 0 (chia đôi màn) | P2 |
| TikTok | Gấu thỏ 2 | Tranh trắng đen | CPI thấp nhất: giữ thân; đặt bản đã tô ở giây 0 kiểu From → To, thêm hook | P1 |
| TikTok | Way to make your day | Cốc thật che màn hình | Mở bằng tranh cốc đã tô đặt cạnh cốc thật | P2 |
| TikTok | "5 brushes" | TV, cửa sổ, màn hình chủ; tranh ~giây 5 | Cắt 5 giây đầu; hook ví dụ "Stop using 1 brush for everything" | P2 |
| TikTok | Capybara timelapse | Ảnh trước/sau nhỏ, đứng yên | Thay bằng đoạn tô toàn màn hình có màu lan dần (như Blanket), thêm hook | P2 |

### 5.2 Áp dụng chung cho creative mới

1. Giây 0 là tranh có màu đang được tô; không mở bằng màn khoá, splash app, hộp bút hay cảnh người.
2. Hook text nêu vấn đề hoặc lời hứa kỹ năng.
3. Giây 2–6 có biến đổi rõ: From → To, Step 1-2-3, Here's how.
4. Nhân bản hai khung đã thắng ở cả hai network: "Tired of this? → Try this instead → Here's how" và "How to improve your coloring pages: From this → To this".
5. Chấm creative bằng CTR và CPI cùng lúc; trên Meta ưu tiên IG Reels cho Dots pattern, Brush, Cat 2.

---

## 6. Note

- **Giữ chân:** Meta giữ 3s/6s = người còn xem ở giây 3/6 theo retention curve ÷ impression. TikTok = video_watched_2s / 6s ÷ impression. Hai network đo khác mốc nên chỉ so trong cùng network.
- **Gộp creative:** các ad cùng video_id (Meta) / cùng video hoặc bài TikTok được cộng dồn; chỉ tính ad đang chạy. Meta có 2 bài "Thỏ xem phim" cùng video ở 2 campaign, giữ riêng.
- **Cỡ mẫu:** khoảng tin cậy 95% của Dots pattern 1,58–2,95%, Chó sofa 0,95–1,69%.
- **Install:** số tổng của từng network (TikTok đã cộng phần install báo riêng cho iOS), chưa đối chiếu với MMP.
- Số ngày 06/11 là số trong ngày, chưa đủ 24 giờ.
