# Xu hướng thị trường ID — 2026-09-06 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-13  
**Kỳ dữ liệu:** 2026-09-06 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 904 (trong đó 0 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 322/904 (35.6%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u8  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** · **Thiên tai · thời tiết · tai nạn diện rộng** · **Chính trị · chính quyền · bầu cử**
- Hội tụ đa nguồn cao nhất: **Chính trị · chính quyền · bầu cử** — 4 nguồn độc lập, tổng 63 dòng (google_news (9 dòng), google_trends (1 dòng), news_outlet (50 dòng), x_trends (3 dòng))
- ⚠ **154 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 151/304 (49.7%) | 3/10 | 22/250 (8.8%) | 13/21 | 133/164 (81.1%) | 0/155 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 8/304 (2.6%) | 0/10 | 1/250 (0.4%) | 0/21 | 5/164 (3.0%) | 149/155 (96.1%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 16/304 (5.3%) | 0/10 | 110/250 (44.0%) | 0/21 | 14/164 (8.5%) | 0/155 (0.0%) |
| Chính trị · chính quyền · bầu cử | 9/304 (3.0%) | 1/10 | 50/250 (20.0%) | 0/21 | 3/164 (1.8%) | 1/155 (0.6%) |
| Sức khoẻ · dịch bệnh · y tế | 34/304 (11.2%) | 0/10 | 8/250 (3.2%) | 0/21 | 0/164 (0.0%) | 0/155 (0.0%) |
| Tội phạm · pháp lý · điều tra | 3/304 (1.0%) | 1/10 | 24/250 (9.6%) | 0/21 | 2/164 (1.2%) | 0/155 (0.0%) |
| Thể thao | 18/304 (5.9%) | 4/10 | 2/250 (0.8%) | 0/21 | 0/164 (0.0%) | 0/155 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 10/304 (3.3%) | 0/10 | 10/250 (4.0%) | 0/21 | 1/164 (0.6%) | 2/155 (1.3%) |
| Công nghệ · AI · sản phẩm số | 12/304 (3.9%) | 0/10 | 2/250 (0.8%) | 0/21 | 3/164 (1.8%) | 1/155 (0.6%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 11/304 (3.6%) | 0/10 | 2/250 (0.8%) | 0/21 | 3/164 (1.8%) | 0/155 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 8/304 (2.6%) | 0/10 | 5/250 (2.0%) | 0/21 | 0/164 (0.0%) | 0/155 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 4/304 (1.3%) | 1/10 | 7/250 (2.8%) | 0/21 | 0/164 (0.0%) | 0/155 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 3/304 (1.0%) | 0/10 | 0/250 (0.0%) | 8/21 | 0/164 (0.0%) | 0/155 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 7/304 (2.3%) | 0/10 | 3/250 (1.2%) | 0/21 | 0/164 (0.0%) | 0/155 (0.0%) |
| Khoa học · môi trường · vũ trụ | 6/304 (2.0%) | 0/10 | 2/250 (0.8%) | 0/21 | 0/164 (0.0%) | 2/155 (1.3%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 1/304 (0.3%) | 0/10 | 2/250 (0.8%) | 0/21 | 0/164 (0.0%) | 0/155 (0.0%) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 2/304 (0.7%) | 0/10 | 0/250 (0.0%) | 0/21 | 0/164 (0.0%) | 0/155 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 1/304 (0.3%) | 0/10 | 0/250 (0.0%) | 0/21 | 0/164 (0.0%) | 0/155 (0.0%) |
| **Tổng mục quan sát** | 304 | 10 | 250 | 21 | 164 | 155 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Turis-turis Mulai Cancel Nepal | Khác / chưa phân loại | — | Turis-turis Mulai Cancel Nepal |
| 2 | BMKG Tak Lagi Cantumkan Jakarta Terdampak Abu Vulkanik Anak  | Thiên tai · thời tiết · tai nạn diện rộng | — | BMKG Tak Lagi Cantumkan Jakarta Terdampak Abu Vulkanik Anak Krakatau |
| 3 | K/L Minta Tambah Anggaran, Purbaya: Kalau Uangnya Banyak kay | Khác / chưa phân loại | — | K/L Minta Tambah Anggaran, Purbaya: Kalau Uangnya Banyak kayak di Surga, Saya Kasih Semua |
| 4 | Samsung resmi boyong Galaxy S26 FE ke pasar Indonesia, diban | Khoa học · môi trường · vũ trụ | — | Samsung resmi boyong Galaxy S26 FE ke pasar Indonesia, dibandrol mulai Rp11 jutaan |
| 5 | Lolos Piala Asia U-20, Nova Arianto Ingin Timnas Indonesia L | Thể thao | — | Lolos Piala Asia U-20, Nova Arianto Ingin Timnas Indonesia Lebih Siap! |
| 6 | Karbon Organik Ditemukan di Mars, Bukti Kehidupan Makin Kuat | Khoa học · môi trường · vũ trụ | — | Karbon Organik Ditemukan di Mars, Bukti Kehidupan Makin Kuat tapi Ilmuwan Masih Geleng Kep |
| 7 | Benarkah Cat Rambut Tingkatkan Risiko Kanker Payudara hingga | Sức khoẻ · dịch bệnh · y tế | — | Benarkah Cat Rambut Tingkatkan Risiko Kanker Payudara hingga 60 Persen |
| 8 | Pramono Perpanjang PJJ di Jakarta Antisipasi Abu Vulkanik An | Thiên tai · thời tiết · tai nạn diện rộng | — | Pramono Perpanjang PJJ di Jakarta Antisipasi Abu Vulkanik Anak Krakatau |
| 9 | Adu Kuat China vs AS Jadi Penentu Harga Emas Pekan Ini, Bisa | Khác / chưa phân loại | — | Adu Kuat China vs AS Jadi Penentu Harga Emas Pekan Ini, Bisa Naik? |
| 10 | 8 HP Gaming Rp3 Jutaan dengan Performa Kencang, RAM Besar da | Công nghệ · AI · sản phẩm số | — | 8 HP Gaming Rp3 Jutaan dengan Performa Kencang, RAM Besar dan Layar hingga 144 Hz - malang |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | rubin kazan | Thể thao | 200+ bucket | Rubin Kazan vs Akhmat Grozny: Premier League stats &amp; head-to-head |
| 2 | penerbangan | Xã hội · dân sinh · hạ tầng · giao thông | 2000+ bucket | Imbas Sebaran Abu Vulknaik Anak Krakatau, 8 Bandara Ditutup Sementara, BMKG Minta Waspada  |
| 3 | getafe vs celta | Khác / chưa phân loại | 1000+ bucket | Al Hilal vs AL Suqoor: First Half Spread |
| 4 | al khaleej vs al riyadh | Khác / chưa phân loại | 500+ bucket | Prediksi Al Khaleej Saihat vs Al Riyadh: Tim tuan rumah berupaya kembali meraih kemenangan |
| 5 | bmri dividen | Khác / chưa phân loại | 500+ bucket | Bank Mandiri: Dividen interim Rp6,16 triliun cerminkan keyakinan fundamental |
| 6 | toba pulp lestari | Tội phạm · pháp lý · điều tra | 200+ bucket | Kejagung Tetapkan PT TPL Tersangka Korupsi Transfer Pricing Rugikan Negara Rp 2 T |
| 7 | tim nasional bola voli putri indonesia | Thể thao | 1000+ bucket | Pebola Voli Putri Indonesia Umumkan Berganti Gender setelah Eksis Semusim pada Proliga |
| 8 | wakil kepala kepolisian negara republik indonesia | Chính trị · chính quyền · bầu cử | 200+ bucket | Polri Tetapkan 138 Tersangka Karhutla, 8 Korporasi Masih Diproses |
| 9 | jadwal liga champion | Thể thao | 1000+ bucket | Jadwal Liga Champions Pekan Ini: Real Madrid Vs Inter, Napoli Vs Arsenal! |
| 10 | jason gunawan | Thể thao | 200+ bucket | 5 Pemain Nonunggulan Terakhir yang Menjuarai China Masters per 2026 |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Polisi Ungkap Motif Pembunuhan Kakak-Adik yang Ditemukan Tin | Tội phạm · pháp lý · điều tra | — | Polisi Ungkap Motif Pembunuhan Kakak-Adik yang Ditemukan Tinggal Kerangka · Polisi ungkap  |
| 2 | Komnas perempuan minta pemerintah beri peran perempuan penja | Chính trị · chính quyền · bầu cử | — | Komnas perempuan minta pemerintah beri peran perempuan penjaga hutan · Komisi Nasional Ant |
| 3 | Kejagung Ambil Alih Kasus Penyerobotan Lahan Inhutani di Lam | Tội phạm · pháp lý · điều tra | — | Kejagung Ambil Alih Kasus Penyerobotan Lahan Inhutani di Lampung · Kejagung ambil alih kas |
| 4 | Baleg Setuju RUU Reforma Agraria Jadi Usul Inisiatif DPR, Di | Chính trị · chính quyền · bầu cử | — | Baleg Setuju RUU Reforma Agraria Jadi Usul Inisiatif DPR, Dibawa ke Paripurna · Baleg DPR  |
| 5 | Kualanamu beroperasi normal meski 49 penerbangan batal dampa | Sức khoẻ · dịch bệnh · y tế | — | Kualanamu beroperasi normal meski 49 penerbangan batal dampak vulkanik · PT Angkasa Pura A |
| 6 | Asap Karhutla Mulai Selimuti Padanglawas hingga Labuhanbatu  | Xã hội · dân sinh · hạ tầng · giao thông | — | Asap Karhutla Mulai Selimuti Padanglawas hingga Labuhanbatu Sumut · BBMKG deteksi kabut as |
| 7 | BNPB Lapor Penanganan 4 Bencana ke Prabowo, Fokus Percepatan | Thiên tai · thời tiết · tai nạn diện rộng | — | BNPB Lapor Penanganan 4 Bencana ke Prabowo, Fokus Percepatan Pemulihan · Kepala BNPB Suhar |
| 8 | CUKTECH pamerkan prototipe eksoskeleton bertenaga power bank | Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | — | CUKTECH pamerkan prototipe eksoskeleton bertenaga power bank · Perusahaan teknologi pengis |
| 9 | BMKG Buka Suara soal Peluang Abu Vulkanik Anak Krakatau ke D | Thiên tai · thời tiết · tai nạn diện rộng | — | BMKG Buka Suara soal Peluang Abu Vulkanik Anak Krakatau ke DIY-Jateng · BMKG terus memanta |
| 10 | Kantor di Jaksel Kembalikan Uang Pelamar, Dalih Uang Komitme | Tội phạm · pháp lý · điều tra | — | Kantor di Jaksel Kembalikan Uang Pelamar, Dalih Uang Komitmen · Polisi selidiki dugaan pen |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | pestakulinermerdeka | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 2926288689 views | 1725833 bài đăng |
| 2 | mlbb10th | Khác / chưa phân loại | 1355208075 views | 113257 bài đăng |
| 3 | promoguncang99 | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1163521834 views | 1117603 bài đăng; industry IDs: 22000000000 |
| 4 | TikTok video 7664452151229336852 | Khác / chưa phân loại | 276369518 views | TikTok Indonesia · @tiktokofficialindonesia · Technology & Finance |
| 5 | TikTok video 7664451958194867477 | Khác / chưa phân loại | 258962948 views | TikTok Indonesia · @tiktokofficialindonesia · Technology & Finance |
| 6 | Ulang Tahun ke-10 MLBB Dimulai pada 04/09! All in MLBB! #MLB | Khác / chưa phân loại | 251143041 views | Mobile Legends Indonesia · @mobilelegends_id |
| 7 | Sakit maag emang gak nanggung-nanggung, bisa tiba-tiba kumat | Khác / chưa phân loại | 189503497 views | Promag_id · @promagid · Sports & Outdoor |
| 8 | original sound - TikTok Indonesia - TikTok Indonesia | Khác / chưa phân loại | — | video hạng 1 của @tiktokofficialindonesia, video hạng 2 của @tiktokofficialindonesia |
| 9 | @tiktokofficialindonesia | Khác / chưa phân loại | — | TikTok Indonesia · video hạng 1, video hạng 2 |
| 10 | original sound - Mobile Legends Indonesia - Mobile Legends I | Khác / chưa phân loại | — | video hạng 3 của @mobilelegends_id |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | YOURTUBER Q3 | Khác / chưa phân loại | 15 hours_on_board |  |
| 2 | GEMINI ART VENTURE FINALE | Công nghệ · AI · sản phẩm số | 14 hours_on_board |  |
| 3 | Senin | Khác / chưa phân loại | 14 hours_on_board |  |
| 4 | JAEMIN FIRST PITCH | Khác / chưa phân loại | 14 hours_on_board |  |
| 5 | GEMINI JOURNEY CONTINUE | Công nghệ · AI · sản phẩm số | 14 hours_on_board |  |
| 6 | Arsenal | Khác / chưa phân loại | 14 hours_on_board |  |
| 7 | ITSSKIN POPUP WITH DUNK | Khác / chưa phân loại | 14 hours_on_board |  |
| 8 | Ya Allah | Khác / chưa phân loại | 14 hours_on_board |  |
| 9 | BMKG | Thiên tai · thời tiết · tai nạn diện rộng | 14 hours_on_board |  |
| 10 | Lampung | Khác / chưa phân loại | 14 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | SaWaDiKa (Official Music Video) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 3941900 views | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 2 | Teh Hijau | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 1675124 views | Teh Hijau · Tulus · Tulus |
| 3 | Sesi Potret | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 855460 views | Sesi Potret · Aku eńau · eńau |
| 4 | Dunia Yang Nanti | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 737754 views | Dunia Yang Nanti · Raim Laode · Raim laode |
| 5 | MMG (My Mine Gueh) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 673062 views | MMG (My Mine Gueh) · antinrml · Naykilla |
| 6 | Tabola Bale | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 630603 views | Tabola Bale · SILET OPEN UP · SILET OPEN UP, Jacson Zeran, Juan Reza, Diva Aurel |
| 7 | MUTIARA | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 580115 views | MUTIARA · IPANK PRO · Ipank, Kintani |
| 8 | for Revenge, YB, Tepe - Museum Duka (Official Music Video) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 548670 views | for Revenge, YB, Tepe - Museum Duka (Official Music Video) · for Revenge · for Revenge |
| 9 | Iqro' | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 481645 views | Iqro' · Raim Laode · Raim laode |
| 10 | Jangan Paksa Rindu (Beda) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 461878 views | Jangan Paksa Rindu (Beda) · RPM Music Official · Ifan Seventeen |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Chính trị · chính quyền · bầu cử | 4 | 63 | google_news (9 dòng), google_trends (1 dòng), news_outlet (50 dòng), x_trends (3 dòng) |
| Tội phạm · pháp lý · điều tra | 4 | 30 | google_news (3 dòng), google_trends (1 dòng), news_outlet (24 dòng), x_trends (2 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 3 | 162 | google_news (8 dòng), x_trends (5 dòng), youtube (149 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 3 | 130 | google_news (16 dòng), news_outlet (110 dòng), x_trends (4 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 3 | 22 | google_news (10 dòng), news_outlet (10 dòng), youtube (2 dòng) |
| Xã hội · dân sinh · hạ tầng · giao thông | 3 | 12 | google_news (4 dòng), google_trends (1 dòng), news_outlet (7 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 2 | 42 | google_news (34 dòng), news_outlet (8 dòng) |
| Thể thao | 2 | 22 | google_news (18 dòng), google_trends (4 dòng) |
| Công nghệ · AI · sản phẩm số | 2 | 15 | google_news (12 dòng), x_trends (3 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 2 | 14 | google_news (11 dòng), x_trends (3 dòng) |
| Giáo dục · thi cử · tuyển sinh | 2 | 13 | google_news (8 dòng), news_outlet (5 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 2 | 11 | google_news (3 dòng), tiktok (8 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | Iran Klaim Kapal Induk AS Rusak usai Diserang Ruda | Iran Klaim Kapal Induk AS Rusak usai Diserang Rudal Balistik |
| google_news | Perang Iran Bisa Berlanjut 6 Bulan Lagi, Eks Menha | Perang Iran Bisa Berlanjut 6 Bulan Lagi, Eks Menhan AS Sebut Trump Terjebak |
| google_news | Menantu Trump Bertemu Putin, Bahas Langkah Akhiri  | Menantu Trump Bertemu Putin, Bahas Langkah Akhiri Perang Ukraina |
| google_news | Bersitegang soal Drone, Rusia Tuduh Jerman 'Ingin  | Bersitegang soal Drone, Rusia Tuduh Jerman 'Ingin Perang Lagi' |
| google_news | Israel Gelar Latihan Militer Skala Besar di Dekat  | Israel Gelar Latihan Militer Skala Besar di Dekat Perbatasan Yordania |
| google_news | Tentara Al-Jolani, Seragam Boleh Sama tapi Otaknya | Tentara Al-Jolani, Seragam Boleh Sama tapi Otaknya Berbeda |
| google_news | Bentrokan Sengit Houthi vs Pasukan Yaman Berlanjut | Bentrokan Sengit Houthi vs Pasukan Yaman Berlanjut, 300 Orang Tewas |
| google_news | Ikan Misterius Berukuran 45 Kg Muncul Usai Banjir  | Ikan Misterius Berukuran 45 Kg Muncul Usai Banjir Nepal, dari Mana Asalnya? |
| google_news | Militer Korsel Merapat ke Teluk Persia, Iran Beri  | Militer Korsel Merapat ke Teluk Persia, Iran Beri Ultimatum |
| google_news | BMKG Tak Lagi Cantumkan Jakarta Terdampak Abu Vulk | BMKG Tak Lagi Cantumkan Jakarta Terdampak Abu Vulkanik Anak Krakatau |
| google_news | Pramono Perpanjang PJJ di Jakarta Antisipasi Abu V | Pramono Perpanjang PJJ di Jakarta Antisipasi Abu Vulkanik Anak Krakatau |
| google_news | Bukan Masker Basah, Kemenkes Ungkap Jenis Masker y | Bukan Masker Basah, Kemenkes Ungkap Jenis Masker yang Ampuh Tangkal Abu Vulkanik |
| google_news | Pesawat di Bandara Soetta Dibersihkan dari Abu Vul | Pesawat di Bandara Soetta Dibersihkan dari Abu Vulkanik |
| google_news | Enam Gunung Api Erupsi di Hari yang Sama, Apakah T | Enam Gunung Api Erupsi di Hari yang Sama, Apakah Tanda Bencana Besar? |
| google_news | Cerita Warga Alami Pembuluh Darah Pecah di Mata us | Cerita Warga Alami Pembuluh Darah Pecah di Mata usai Kelilipan Abu Vulkanik |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
