# Xu hướng thị trường ID — 2026-09-07 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-08  
**Kỳ dữ liệu:** 2026-09-07 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 576 (trong đó 0 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 403/576 (70.0%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u6  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Thiên tai · thời tiết · tai nạn diện rộng** · **Chính trị · chính quyền · bầu cử** · **Tội phạm · pháp lý · điều tra**
- Hội tụ đa nguồn cao nhất: **Tội phạm · pháp lý · điều tra** — 3 nguồn độc lập, tổng 29 dòng (google_news (2 dòng), google_trends (2 dòng), news_outlet (25 dòng))
- ⚠ **56 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **403/576 tín hiệu (70%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 89/113 (78.8%) | 5/10 | 118/238 (49.6%) | 13/21 | 148/164 (90.2%) | 30/30 (100.0%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 1/113 (0.9%) | 0/10 | 50/238 (21.0%) | 0/21 | 9/164 (5.5%) | 0/30 (0.0%) |
| Chính trị · chính quyền · bầu cử | 0/113 (0.0%) | 0/10 | 29/238 (12.2%) | 0/21 | 2/164 (1.2%) | 0/30 (0.0%) |
| Tội phạm · pháp lý · điều tra | 2/113 (1.8%) | 2/10 | 25/238 (10.5%) | 0/21 | 0/164 (0.0%) | 0/30 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1/113 (0.9%) | 0/10 | 1/238 (0.4%) | 8/21 | 0/164 (0.0%) | 0/30 (0.0%) |
| Thể thao | 5/113 (4.4%) | 3/10 | 1/238 (0.4%) | 0/21 | 0/164 (0.0%) | 0/30 (0.0%) |
| Công nghệ · AI · sản phẩm số | 1/113 (0.9%) | 0/10 | 1/238 (0.4%) | 0/21 | 3/164 (1.8%) | 0/30 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 3/113 (2.7%) | 0/10 | 1/238 (0.4%) | 0/21 | 0/164 (0.0%) | 0/30 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 4/113 (3.5%) | 0/10 | 0/238 (0.0%) | 0/21 | 0/164 (0.0%) | 0/30 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 1/113 (0.9%) | 0/10 | 1/238 (0.4%) | 0/21 | 2/164 (1.2%) | 0/30 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 3/113 (2.7%) | 0/10 | 0/238 (0.0%) | 0/21 | 0/164 (0.0%) | 0/30 (0.0%) |
| Khoa học · môi trường · vũ trụ | 0/113 (0.0%) | 0/10 | 3/238 (1.3%) | 0/21 | 0/164 (0.0%) | 0/30 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 0/113 (0.0%) | 0/10 | 3/238 (1.3%) | 0/21 | 0/164 (0.0%) | 0/30 (0.0%) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 2/113 (1.8%) | 0/10 | 0/238 (0.0%) | 0/21 | 0/164 (0.0%) | 0/30 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 1/113 (0.9%) | 0/10 | 1/238 (0.4%) | 0/21 | 0/164 (0.0%) | 0/30 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 0/113 (0.0%) | 0/10 | 2/238 (0.8%) | 0/21 | 0/164 (0.0%) | 0/30 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 0/113 (0.0%) | 0/10 | 2/238 (0.8%) | 0/21 | 0/164 (0.0%) | 0/30 (0.0%) |
| **Tổng mục quan sát** | 113 | 10 | 238 | 21 | 164 | 30 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Turis-turis Mulai Cancel Nepal | Khác / chưa phân loại | — | Turis-turis Mulai Cancel Nepal |
| 2 | BMKG Tak Lagi Cantumkan Jakarta Terdampak Abu Vulkanik Anak  | Khác / chưa phân loại | — | BMKG Tak Lagi Cantumkan Jakarta Terdampak Abu Vulkanik Anak Krakatau |
| 3 | K/L Minta Tambah Anggaran, Purbaya: Kalau Uangnya Banyak kay | Khác / chưa phân loại | — | K/L Minta Tambah Anggaran, Purbaya: Kalau Uangnya Banyak kayak di Surga, Saya Kasih Semua |
| 4 | Samsung resmi boyong Galaxy S26 FE ke pasar Indonesia, diban | Khác / chưa phân loại | — | Samsung resmi boyong Galaxy S26 FE ke pasar Indonesia, dibandrol mulai Rp11 jutaan |
| 5 | Lolos Piala Asia U-20, Nova Arianto Ingin Timnas Indonesia L | Thể thao | — | Lolos Piala Asia U-20, Nova Arianto Ingin Timnas Indonesia Lebih Siap! |
| 6 | Karbon Organik Ditemukan di Mars, Bukti Kehidupan Makin Kuat | Khác / chưa phân loại | — | Karbon Organik Ditemukan di Mars, Bukti Kehidupan Makin Kuat tapi Ilmuwan Masih Geleng Kep |
| 7 | Benarkah Cat Rambut Tingkatkan Risiko Kanker Payudara hingga | Khác / chưa phân loại | — | Benarkah Cat Rambut Tingkatkan Risiko Kanker Payudara hingga 60 Persen |
| 8 | Pramono Perpanjang PJJ di Jakarta Antisipasi Abu Vulkanik An | Khác / chưa phân loại | — | Pramono Perpanjang PJJ di Jakarta Antisipasi Abu Vulkanik Anak Krakatau |
| 9 | 8 HP Gaming Rp3 Jutaan dengan Performa Kencang, RAM Besar da | Khác / chưa phân loại | — | 8 HP Gaming Rp3 Jutaan dengan Performa Kencang, RAM Besar dan Layar hingga 144 Hz - malang |
| 10 | Mourinho: Saya Tidak Berutang kepada Real Madrid, Mereka Tak | Thể thao | — | Mourinho: Saya Tidak Berutang kepada Real Madrid, Mereka Tak Pernah Capai Semifinal Sebelu |
| 11 | Kehidupan Laut Bumi 540 Juta Tahun Lalu Berubah Gegara Tahi  | Khác / chưa phân loại | — | Kehidupan Laut Bumi 540 Juta Tahun Lalu Berubah Gegara Tahi Hewan |
| 12 | Edukasi Warga Gampong Adan, Puskesmas Tangan-Tangan Sosialis | Khác / chưa phân loại | — | Edukasi Warga Gampong Adan, Puskesmas Tangan-Tangan Sosialisasi Bahaya dan Pencegahan TBC  |
| 13 | Bukan Masker Basah, Kemenkes Ungkap Jenis Masker yang Ampuh  | Sức khoẻ · dịch bệnh · y tế | — | Bukan Masker Basah, Kemenkes Ungkap Jenis Masker yang Ampuh Tangkal Abu Vulkanik |
| 14 | 7 Alasan Apocalypse Now Jadi Film Kontroversial | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | 7 Alasan Apocalypse Now Jadi Film Kontroversial |
| 15 | Manchester United medioker milik Michael Carrick sedang berj | Khác / chưa phân loại | — | Manchester United medioker milik Michael Carrick sedang berjalan dalam tidur menuju krisis |
| 16 | Kangen Bertengkar di Kompasiana Halaman 1 | Khác / chưa phân loại | — | Kangen Bertengkar di Kompasiana Halaman 1 |
| 17 | Rakordasi Puskesmas Depok II Perkuat Kewaspadaan Kesehatan M | Khác / chưa phân loại | — | Rakordasi Puskesmas Depok II Perkuat Kewaspadaan Kesehatan Masyarakat |
| 18 | Pesawat di Bandara Soetta Dibersihkan dari Abu Vulkanik | Khác / chưa phân loại | — | Pesawat di Bandara Soetta Dibersihkan dari Abu Vulkanik |
| 19 | Rafi Pangestu Anak Annisa Trihapsari Resmi Nikah, Sultan Djo | Khác / chưa phân loại | — | Rafi Pangestu Anak Annisa Trihapsari Resmi Nikah, Sultan Djorghi Ikut Dampingi di Pelamina |
| 20 | Dokter Perkirakan Kondisi Lengan Marc Marquez: Sekitar 50 Pe | Khác / chưa phân loại | — | Dokter Perkirakan Kondisi Lengan Marc Marquez: Sekitar 50 Persen |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | rubin kazan | Thể thao | 200+ bucket | Rubin Kazan vs Akhmat Grozny: Premier League stats &amp; head-to-head |
| 2 | penerbangan | Khác / chưa phân loại | 2000+ bucket | Imbas Sebaran Abu Vulknaik Anak Krakatau, 8 Bandara Ditutup Sementara, BMKG Minta Waspada  |
| 3 | getafe vs celta | Khác / chưa phân loại | 1000+ bucket | Al Hilal vs AL Suqoor: First Half Spread |
| 4 | al khaleej vs al riyadh | Khác / chưa phân loại | 500+ bucket | Prediksi Al Khaleej Saihat vs Al Riyadh: Tim tuan rumah berupaya kembali meraih kemenangan |
| 5 | bmri dividen | Khác / chưa phân loại | 500+ bucket | Bank Mandiri: Dividen interim Rp6,16 triliun cerminkan keyakinan fundamental |
| 6 | toba pulp lestari | Tội phạm · pháp lý · điều tra | 200+ bucket | Kejagung Tetapkan PT TPL Tersangka Korupsi Transfer Pricing Rugikan Negara Rp 2 T |
| 7 | tim nasional bola voli putri indonesia | Thể thao | 1000+ bucket | Pebola Voli Putri Indonesia Umumkan Berganti Gender setelah Eksis Semusim pada Proliga |
| 8 | wakil kepala kepolisian negara republik indonesia | Tội phạm · pháp lý · điều tra | 200+ bucket | Polri Tetapkan 138 Tersangka Karhutla, 8 Korporasi Masih Diproses |
| 9 | jadwal liga champion | Thể thao | 1000+ bucket | Jadwal Liga Champions Pekan Ini: Real Madrid Vs Inter, Napoli Vs Arsenal! |
| 10 | jason gunawan | Khác / chưa phân loại | 200+ bucket | 5 Pemain Nonunggulan Terakhir yang Menjuarai China Masters per 2026 |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Polisi Ungkap Motif Pembunuhan Kakak-Adik yang Ditemukan Tin | Tội phạm · pháp lý · điều tra | — | Polisi Ungkap Motif Pembunuhan Kakak-Adik yang Ditemukan Tinggal Kerangka · Polisi ungkap  |
| 2 | Komnas perempuan minta pemerintah beri peran perempuan penja | Khác / chưa phân loại | — | Komnas perempuan minta pemerintah beri peran perempuan penjaga hutan · Komisi Nasional Ant |
| 3 | Kejagung Ambil Alih Kasus Penyerobotan Lahan Inhutani di Lam | Tội phạm · pháp lý · điều tra | — | Kejagung Ambil Alih Kasus Penyerobotan Lahan Inhutani di Lampung · Kejagung ambil alih kas |
| 4 | Baleg Setuju RUU Reforma Agraria Jadi Usul Inisiatif DPR, Di | Chính trị · chính quyền · bầu cử | — | Baleg Setuju RUU Reforma Agraria Jadi Usul Inisiatif DPR, Dibawa ke Paripurna · Baleg DPR  |
| 5 | Kualanamu beroperasi normal meski 49 penerbangan batal dampa | Khác / chưa phân loại | — | Kualanamu beroperasi normal meski 49 penerbangan batal dampak vulkanik · PT Angkasa Pura A |
| 6 | Asap Karhutla Mulai Selimuti Padanglawas hingga Labuhanbatu  | Khác / chưa phân loại | — | Asap Karhutla Mulai Selimuti Padanglawas hingga Labuhanbatu Sumut · BBMKG deteksi kabut as |
| 7 | BNPB Lapor Penanganan 4 Bencana ke Prabowo, Fokus Percepatan | Thiên tai · thời tiết · tai nạn diện rộng | — | BNPB Lapor Penanganan 4 Bencana ke Prabowo, Fokus Percepatan Pemulihan · Kepala BNPB Suhar |
| 8 | CUKTECH pamerkan prototipe eksoskeleton bertenaga power bank | Khác / chưa phân loại | — | CUKTECH pamerkan prototipe eksoskeleton bertenaga power bank · Perusahaan teknologi pengis |
| 9 | BMKG Buka Suara soal Peluang Abu Vulkanik Anak Krakatau ke D | Khác / chưa phân loại | — | BMKG Buka Suara soal Peluang Abu Vulkanik Anak Krakatau ke DIY-Jateng · BMKG terus memanta |
| 10 | Kantor di Jaksel Kembalikan Uang Pelamar, Dalih Uang Komitme | Tội phạm · pháp lý · điều tra | — | Kantor di Jaksel Kembalikan Uang Pelamar, Dalih Uang Komitmen · Polisi selidiki dugaan pen |
| 11 | Kapasitas waduk Sri Lanka menjadi 47,3 persen di tengah cuac | Khác / chưa phân loại | — | Kapasitas waduk Sri Lanka menjadi 47,3 persen di tengah cuaca kering · Kapasitas total wad |
| 12 | FOTO: Gotong Royong Bersihkan Abu Gunung Anak Krakatau di Se | Thiên tai · thời tiết · tai nạn diện rộng | — | FOTO: Gotong Royong Bersihkan Abu Gunung Anak Krakatau di Sekolah · Pemadam kebakaran, wal |
| 13 | Dari MPP-Zona Integritas, MenPAN-RB Dorong Transformasi Pela | Tôn giáo · lễ hội · ngày lễ | — | Dari MPP-Zona Integritas, MenPAN-RB Dorong Transformasi Pelayanan Publik · Pemerintah mend |
| 14 | Timwas perkuat pengawasan pasca hasil lab MBG Tulungagung ke | Khác / chưa phân loại | — | Timwas perkuat pengawasan pasca hasil lab MBG Tulungagung keluar · Tim pengawas Program Ma |
| 15 | Peradi Profesional Ingatkan RUU Perampasan Aset Tak Jadi Ala | Khác / chưa phân loại | — | Peradi Profesional Ingatkan RUU Perampasan Aset Tak Jadi Alat Tekan · Peradi Profesional m |
| 16 | Dimediasi Polisi, Ini Alasan Kantor Loker di Jaksel Minta Ua | Tội phạm · pháp lý · điều tra | — | Dimediasi Polisi, Ini Alasan Kantor Loker di Jaksel Minta Uang ke Pelamar · Polisi selidik |
| 17 | Bandara Soetta kembali ditutup sementara hingga pukul 24.00  | Khác / chưa phân loại | — | Bandara Soetta kembali ditutup sementara hingga pukul 24.00 WIB · ANTARA - Operasional pen |
| 18 | Hujan Deras, Empat Kecamatan di Nias Barat Terendam Banjir | Thiên tai · thời tiết · tai nạn diện rộng | — | Hujan Deras, Empat Kecamatan di Nias Barat Terendam Banjir · Hujan deras di Nias Barat men |
| 19 | Driver Ojol Pelanggar Lalin di Bogor Bakal Disanksi, Bisa Ke | Khác / chưa phân loại | — | Driver Ojol Pelanggar Lalin di Bogor Bakal Disanksi, Bisa Kena Suspend · Pemkot Bogor dan  |
| 20 | Kemenkeu siap tambah dana mitigasi bencana | Khác / chưa phân loại | — | Kemenkeu siap tambah dana mitigasi bencana · ANTARA - Menkeu Purbaya Yudhi Sadewa mengatak |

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
| 11 | @paskibraprajuritkartika_ | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | Paskibra Smk Nurul Huda Baros · #pestakulinermerdeka |
| 12 | original sound - Promag_id - Promag_id | Khác / chưa phân loại | — | video hạng 4 của @promagid |
| 13 | @anton_diskongacor | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | anton_diskongacor · #pestakulinermerdeka |
| 14 | @ombot.aun | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | ombot · #pestakulinermerdeka |
| 15 | @klara_tania | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | Klara Tania · #promoguncang99 |
| 16 | @modifin.aja | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | ModifinAja · #promoguncang99 |
| 17 | @promo50ribudapat3pcs | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | florin.shp · #promoguncang99 |
| 18 | @mobilelegends_id | Khác / chưa phân loại | — | Mobile Legends Indonesia · #mlbb10th, video hạng 3 |
| 19 | @clipper_quotes | Khác / chưa phân loại | — | MLBB update · #mlbb10th |
| 20 | @cupacupcipaa | Khác / chưa phân loại | — | CUPP MLBB · #mlbb10th |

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
| 11 | Jakarta | Khác / chưa phân loại | 14 hours_on_board |  |
| 12 | YOUR THIRD SERIES EP7 | Khác / chưa phân loại | 14 hours_on_board |  |
| 13 | SERVING MATCH POINT 7TH EP | Khác / chưa phân loại | 14 hours_on_board |  |
| 14 | Banten | Thiên tai · thời tiết · tai nạn diện rộng | 14 hours_on_board |  |
| 15 | selat sunda | Thiên tai · thời tiết · tai nạn diện rộng | 14 hours_on_board |  |
| 16 | kelud | Khác / chưa phân loại | 14 hours_on_board |  |
| 17 | #GeminiConcertD3 | Công nghệ · AI · sản phẩm số | 13 hours_on_board |  |
| 18 | MR FANBOY CHAPTER 2 | Khác / chưa phân loại | 13 hours_on_board |  |
| 19 | STAY SAFE | Khác / chưa phân loại | 13 hours_on_board |  |
| 20 | NAMPING AMUSE GLOW LIVE | Khác / chưa phân loại | 13 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | SaWaDiKa (Official Music Video) | Khác / chưa phân loại | — | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 2 | for Revenge, YB, Tepe - Museum Duka (Official Music Video) | Khác / chưa phân loại | — | for Revenge, YB, Tepe - Museum Duka (Official Music Video) · for Revenge · for Revenge |
| 3 | CLICK | Khác / chưa phân loại | — | CLICK · JISOO · JISOO |
| 4 | 2001x | Khác / chưa phân loại | — | 2001x · Adrian Khalif · Adrian Khalif |
| 5 | DIRANTAI DIGELANGI RINDU - LAILA AYU FT IRWAN KRISDIYANTO -  | Khác / chưa phân loại | — | DIRANTAI DIGELANGI RINDU - LAILA AYU FT IRWAN KRISDIYANTO - SIMPATIK MUSIC · SIMPATIK MUSI |
| 6 | Tajamnya Karang | Khác / chưa phân loại | — | Tajamnya Karang · Aratana Tunez - Topic · Aratana Tunez |
| 7 | MAHALINI - PERCUMA (OFFICIAL MUSIC VIDEO) | Khác / chưa phân loại | — | MAHALINI - PERCUMA (OFFICIAL MUSIC VIDEO) · HITS Records · HITS Records |
| 8 | AUTO BIKIN CANDU🥀 Cinta Tasikmalaya - Asahan / Cover Bang Br | Khác / chưa phân loại | — | AUTO BIKIN CANDU🥀 Cinta Tasikmalaya - Asahan / Cover Bang Brokey ft Syariva · Bang Brokey  |
| 9 | APAKAH ITU CINTA - Ipank / Cover by ALOtone / Lagu Slow Rock | Khác / chưa phân loại | — | APAKAH ITU CINTA - Ipank / Cover by ALOtone / Lagu Slow Rock Melayu Viral · ALOtone · Alot |
| 10 | SALAH APA - MAULANA ARDIANSYAH (Ska Reggae Version) / Salah  | Khác / chưa phân loại | — | SALAH APA - MAULANA ARDIANSYAH (Ska Reggae Version) / Salah apa yang tak kumaafkan · Maula |
| 11 | Yeni Inka ft. Yesa Oktavia - NGAMEN 88 (Official Music Yi Pr | Khác / chưa phân loại | — | Yeni Inka ft. Yesa Oktavia - NGAMEN 88 (Official Music Yi Production) · Yeni Inka Channel  |
| 12 | AUTO BIKIN NANGIS! 🥀 Rindu Serindu Rindunya - Spoon / Cover  | Khác / chưa phân loại | — | AUTO BIKIN NANGIS! 🥀 Rindu Serindu Rindunya - Spoon / Cover Bang Brokey ft Syariva · Bang  |
| 13 | Ngamen 88 - Dike Sabrina ft. Agel Jowo (Official Live Music) | Khác / chưa phân loại | — | Ngamen 88 - Dike Sabrina ft. Agel Jowo (Official Live Music) · Dangdut Everywhere · Dangdu |
| 14 | GERHANA DALAM CINTA - TIARA AMORA FT IRWAN KRISDIYANTO - SIM | Khác / chưa phân loại | — | GERHANA DALAM CINTA - TIARA AMORA FT IRWAN KRISDIYANTO - SIMPATIK MUSIC · SIMPATIK MUSIC O |
| 15 | DJ AKU ANAK KAMPUNG KERJAKU KERJA MOTONG / DJ ANAK KAMPUNG S | Khác / chưa phân loại | — | DJ AKU ANAK KAMPUNG KERJAKU KERJA MOTONG / DJ ANAK KAMPUNG SLOW VIRAL TIKTOK FULL MAMAN FV |
| 16 | DJ BAK SERUMPUN SUMPAH JANJI BERDUA  / MIMPI MANIS REMIX FUL | Khác / chưa phân loại | — | DJ BAK SERUMPUN SUMPAH JANJI BERDUA  / MIMPI MANIS REMIX FULL BASS VIRAL TIKTOK TERBARU 20 |
| 17 | AUTO BAPER MERINDING! 🥀 Gaun Merah - Sonia / Syariva Solo Co | Khác / chưa phân loại | — | AUTO BAPER MERINDING! 🥀 Gaun Merah - Sonia / Syariva Solo Cover Aransemen Bang Brokey · Ba |
| 18 | Yura Yunita - Pertiwi (Official Music Video) | Khác / chưa phân loại | — | Yura Yunita - Pertiwi (Official Music Video) · YURA YUNITA · Yura Yunita |
| 19 | On Bended Knee | Khác / chưa phân loại | — | On Bended Knee · LatinNow · Boyz II Men |
| 20 | BREAKBEAT BAILAR / WHERE DO WE BEGIN / REMIX DJ TELOOR | Khác / chưa phân loại | — | BREAKBEAT BAILAR / WHERE DO WE BEGIN / REMIX DJ TELOOR · DJ TELOOR · DJ TELOOR |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Tội phạm · pháp lý · điều tra | 3 | 29 | google_news (2 dòng), google_trends (2 dòng), news_outlet (25 dòng) |
| Thể thao | 2 | 8 | google_news (5 dòng), google_trends (3 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 1 | 50 | news_outlet (50 dòng) |
| Chính trị · chính quyền · bầu cử | 1 | 29 | news_outlet (29 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1 | 8 | tiktok (8 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 1 | 4 | google_news (4 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 1 | 3 | google_news (3 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 1 | 3 | google_news (3 dòng) |
| Công nghệ · AI · sản phẩm số | 1 | 3 | x_trends (3 dòng) |
| Khoa học · môi trường · vũ trụ | 1 | 3 | news_outlet (3 dòng) |
| Xã hội · dân sinh · hạ tầng · giao thông | 1 | 3 | news_outlet (3 dòng) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 1 | 2 | google_news (2 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | Bersitegang soal Drone, Rusia Tuduh Jerman 'Ingin  | Bersitegang soal Drone, Rusia Tuduh Jerman 'Ingin Perang Lagi' |
| google_news | Israel Gelar Latihan Militer Skala Besar di Dekat  | Israel Gelar Latihan Militer Skala Besar di Dekat Perbatasan Yordania |
| google_news | Militer Korsel Merapat ke Teluk Persia, Iran Beri  | Militer Korsel Merapat ke Teluk Persia, Iran Beri Ultimatum |
| google_news | Enam Gunung Api Erupsi di Hari yang Sama, Apakah T | Enam Gunung Api Erupsi di Hari yang Sama, Apakah Tanda Bencana Besar? |
| news_outlet | BNPB Lapor Penanganan 4 Bencana ke Prabowo, Fokus  | BNPB Lapor Penanganan 4 Bencana ke Prabowo, Fokus Percepatan Pemulihan · Kepala BNPB Suharyanto mela |
| news_outlet | Ramai-ramai Berburu Masker Imbas Abu Vulkanik Krak | Ramai-ramai Berburu Masker Imbas Abu Vulkanik Krakatau · Jakarta termasuk wilayah yang terkena papar |
| news_outlet | Badan Geologi: Peta Merah SO2 Bukan Berarti Udara  | Badan Geologi: Peta Merah SO2 Bukan Berarti Udara Jakarta Berbahaya · Badan Geologi ESDM menjelaskan |
| news_outlet | Selama 2 Jam, 9 Gempa di Gunung Anak Krakatau Tere | Selama 2 Jam, 9 Gempa di Gunung Anak Krakatau Terekam Siang Tadi · Aktivitas erupsi Gunung Anak Krak |
| news_outlet | AHY Ungkap Penyeberangan Merak-Bakauheni Normal: T | AHY Ungkap Penyeberangan Merak-Bakauheni Normal: Tak Ada Potensi Tsunami · Menteri AHY memastikan ta |
| news_outlet | Mendagri Kirim Tim Bantu Kependudukan Korban Gempa | Mendagri Kirim Tim Bantu Kependudukan Korban Gempa NTT, 11 Ribu Dokumen Terbit · Mendagri mengirimka |
| news_outlet | Tito Minta Bantuan Presiden Rp 200 M Segera Dipaka | Tito Minta Bantuan Presiden Rp 200 M Segera Dipakai untuk Pascagempa NTT · Tito Karnavian minta kepa |
| news_outlet | Mendagri Ingatkan Pemda di NTT Segera Salurkan Ban | Mendagri Ingatkan Pemda di NTT Segera Salurkan Bantuan Gempa untuk Warga · Mendagri Tito Karnavian m |
| news_outlet | Pesawat di Bandara Soetta Dibersihkan dari Abu Vul | Pesawat di Bandara Soetta Dibersihkan dari Abu Vulkanik · Petugas membersihkan pesawat di Bandara So |
| news_outlet | Viral Air Laut Surut di Pesisir Dekat Anak Krakata | Viral Air Laut Surut di Pesisir Dekat Anak Krakatau, Ini Penjelasan BMKG · Video menunjukkan air lau |
| news_outlet | Ateng Sutisna Desak Pemerintah Perkuat Mitigasi Er | Ateng Sutisna Desak Pemerintah Perkuat Mitigasi Erupsi Anak Krakatau · Anggota DPR Ateng Sutisna men |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
