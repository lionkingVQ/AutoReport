# Xu hướng thị trường ID — 2026-08-17 → 2026-08-21

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-08-21  
**Kỳ dữ liệu:** 2026-08-17 → 2026-08-21  
**Nguồn:** google_news, news_outlet, wikipedia, x_trends, youtube  
**Số tín hiệu quan sát được:** 956 (trong đó 8 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 730/948 (77.0%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u5  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Đã loại 895 dòng truy vấn từ khoá** khỏi mọi bảng (mẫu do người chạy tự gõ, không phải bảng do thị trường tạo ra); muốn xem thì chạy lại với --include-probe  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Thiên tai · thời tiết · tai nạn diện rộng** · **Tội phạm · pháp lý · điều tra** · **Chính trị · chính quyền · bầu cử**
- Hội tụ đa nguồn cao nhất: **Thiên tai · thời tiết · tai nạn diện rộng** — 3 nguồn độc lập, tổng 47 dòng (google_news (2 dòng), news_outlet (42 dòng), wikipedia (3 dòng))
- ⚠ **57 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **730/948 tín hiệu (77%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | news_outlet | wikipedia | x_trends | youtube |
|---|---|---|---|---|---|
| Khác / chưa phân loại | 50/74 (67.6%) | 122/250 (48.8%) | 147/192 (76.6%) | 234/249 (94.0%) | 177/183 (96.7%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2/74 (2.7%) | 42/250 (16.8%) | 4/192 (2.1%) | 6/249 (2.4%) | 0/183 (0.0%) |
| Tội phạm · pháp lý · điều tra | 4/74 (5.4%) | 35/250 (14.0%) | 3/192 (1.6%) | 0/249 (0.0%) | 1/183 (0.5%) |
| Chính trị · chính quyền · bầu cử | 2/74 (2.7%) | 23/250 (9.2%) | 14/192 (7.3%) | 2/249 (0.8%) | 0/183 (0.0%) |
| Thể thao | 3/74 (4.1%) | 7/250 (2.8%) | 8/192 (4.2%) | 2/249 (0.8%) | 1/183 (0.5%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 0/74 (0.0%) | 0/250 (0.0%) | 15/192 (7.8%) | 5/249 (2.0%) | 1/183 (0.5%) |
| Chiến tranh · xung đột · an ninh quốc tế | 3/74 (4.1%) | 5/250 (2.0%) | 0/192 (0.0%) | 0/249 (0.0%) | 1/183 (0.5%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 1/74 (1.4%) | 5/250 (2.0%) | 0/192 (0.0%) | 0/249 (0.0%) | 0/183 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 0/74 (0.0%) | 5/250 (2.0%) | 0/192 (0.0%) | 0/249 (0.0%) | 1/183 (0.5%) |
| Khoa học · môi trường · vũ trụ | 3/74 (4.1%) | 0/250 (0.0%) | 0/192 (0.0%) | 0/249 (0.0%) | 1/183 (0.5%) |
| Kinh tế · tài chính · giá cả · việc làm | 2/74 (2.7%) | 1/250 (0.4%) | 0/192 (0.0%) | 0/249 (0.0%) | 0/183 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 1/74 (1.4%) | 2/250 (0.8%) | 0/192 (0.0%) | 0/249 (0.0%) | 0/183 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 2/74 (2.7%) | 1/250 (0.4%) | 0/192 (0.0%) | 0/249 (0.0%) | 0/183 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 0/74 (0.0%) | 1/250 (0.4%) | 1/192 (0.5%) | 0/249 (0.0%) | 0/183 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 1/74 (1.4%) | 0/250 (0.0%) | 0/192 (0.0%) | 0/249 (0.0%) | 0/183 (0.0%) |
| Công nghệ · AI · sản phẩm số | 0/74 (0.0%) | 1/250 (0.4%) | 0/192 (0.0%) | 0/249 (0.0%) | 0/183 (0.0%) |
| **Tổng mục quan sát** | 74 | 250 | 192 | 249 | 183 |

> ⚠ Nguồn `wikipedia` cắt theo **NGÔN NGỮ, không theo NƯỚC** — số của nó là số của một cộng đồng ngôn ngữ, có thể trải nhiều quốc gia. Đừng đọc như số của thị trường này.

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Komisi X DPR Minta Seleksi PPPK Jadi PNS Prioritas di Wilaya | Chính trị · chính quyền · bầu cử | — | Komisi X DPR Minta Seleksi PPPK Jadi PNS Prioritas di Wilayah 3T |
| 2 | 5 Hal soal Rektor Unsoed Kena OTT KPK Terkait Suap Penerimaa | Khác / chưa phân loại | — | 5 Hal soal Rektor Unsoed Kena OTT KPK Terkait Suap Penerimaan Maba |
| 3 | Bantah Anggaran MBG Rp 480 Triliun, Purbaya: Yang Betul Rp 2 | Khác / chưa phân loại | — | Bantah Anggaran MBG Rp 480 Triliun, Purbaya: Yang Betul Rp 240 Triliun |
| 4 | Karhutla Kalimantan: Kemarahan warga Kalimantan yang 'tercek | Khác / chưa phân loại | — | Karhutla Kalimantan: Kemarahan warga Kalimantan yang 'tercekik' kabut asap seumur hidup |
| 5 | Bareskrim Buru Yuwanky Bandar Narkoba Kelab Malam yang Kabur | Khác / chưa phân loại | — | Bareskrim Buru Yuwanky Bandar Narkoba Kelab Malam yang Kabur ke Singapura |
| 6 | MA Terbitkan SEMA 4/2026: Tidak Ada Upaya Hukum Setelah Putu | Khác / chưa phân loại | — | MA Terbitkan SEMA 4/2026: Tidak Ada Upaya Hukum Setelah Putusan Bebas |
| 7 | Polisi Selidiki Aksi Matel yang Viral Masuk-masuk Kolong Mob | Tội phạm · pháp lý · điều tra | — | Polisi Selidiki Aksi Matel yang Viral Masuk-masuk Kolong Mobil di GBK |
| 8 | Trump Ngemis Mau Ketemu, Kim Jong Un Beri Syarat Super Berat | Khác / chưa phân loại | — | Trump Ngemis Mau Ketemu, Kim Jong Un Beri Syarat Super Berat |
| 9 | 2 Orang Tewas Tertemper KRL Hari Ini: Siswa SMA di Kalideres | Khác / chưa phân loại | — | 2 Orang Tewas Tertemper KRL Hari Ini: Siswa SMA di Kalideres dan Lansia di Tebet |
| 10 | Isu Camat Dimintai Sumbangan Demo Rp 12 Juta per Bus, Plt Ca | Xã hội · dân sinh · hạ tầng · giao thông | — | Isu Camat Dimintai Sumbangan Demo Rp 12 Juta per Bus, Plt Camat Tlogowungu Pati Buka Suara |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Kecewa Layanan Perbaikan Kulkas Beko | Khác / chưa phân loại | — | Kecewa Layanan Perbaikan Kulkas Beko · Pada 5 Juli 2026, saya membuat pengaduan terkait ke |
| 2 | Apple Music dikabarkan akan beri label untuk musik buatan AI | Công nghệ · AI · sản phẩm số | — | Apple Music dikabarkan akan beri label untuk musik buatan AI · Apple dikabarkan akan menye |
| 3 | Berapa Besaran Dana Otsus Papua dan Aceh di RAPBN 2027? | Khác / chưa phân loại | — | Berapa Besaran Dana Otsus Papua dan Aceh di RAPBN 2027? · Provinsi Aceh dan Papua akan men |
| 4 | Info Lalin dalam Tol Jakarta Pagi Ini: Dalkot-Janger Padat | Khác / chưa phân loại | — | Info Lalin dalam Tol Jakarta Pagi Ini: Dalkot-Janger Padat · Kepadatan lalu lintas terjadi |
| 5 | AS siapkan sanksi ekonomi terberat dalam sejarah untuk Iran | Chính trị · chính quyền · bầu cử | — | AS siapkan sanksi ekonomi terberat dalam sejarah untuk Iran · Menteri Keuangan Amerika Ser |
| 6 | Daftar Kementerian dan Lembaga dengan Anggaran Terkecil di R | Chính trị · chính quyền · bầu cử | — | Daftar Kementerian dan Lembaga dengan Anggaran Terkecil di RAPBN 2027 · Pemerintah menetap |
| 7 | BMKG Catat 4.256 Gempa Susulan di NTT, Terbesar M 6,2 | Thiên tai · thời tiết · tai nạn diện rộng | — | BMKG Catat 4.256 Gempa Susulan di NTT, Terbesar M 6,2 · Gempa susulan di NTT terus terjadi |
| 8 | BNPB terima bantuan 34,38 ton dari TNI AU dan Jakarta untuk  | Thiên tai · thời tiết · tai nạn diện rộng | — | BNPB terima bantuan 34,38 ton dari TNI AU dan Jakarta untuk gempa NTT · Badan Nasional Pen |
| 9 | Update Gempa NTT: 75 Meninggal, Ratusan Sekolah Rusak Berat | Thiên tai · thời tiết · tai nạn diện rộng | — | Update Gempa NTT: 75 Meninggal, Ratusan Sekolah Rusak Berat · Jumlah korban gempa NTT meni |
| 10 | Ngerinya Karhutla di Kalimantan hingga Berimbas ke Negara Te | Khác / chưa phân loại | — | Ngerinya Karhutla di Kalimantan hingga Berimbas ke Negara Tetangga · Kebakaran hutan di Ka |

### wikipedia

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Istimewa:Pencarian | Khác / chưa phân loại | 14780 pageviews |  |
| 2 | XNXX | Khác / chưa phân loại | 9730 pageviews | situs pornografi |
| 3 | Rachel Florencia | Khác / chưa phân loại | 3973 pageviews | selebritas internet asal Indonesia |
| 4 | Ratna Sari Dewi Soekarno | Khác / chưa phân loại | 3706 pageviews | pengusaha wanita, sosialita, tokoh televisi, YouTuber, dan dermawan asal Jepang |
| 5 | Rodri Hernández | Thể thao | 3351 pageviews | pemain sepak bola Spanyol |
| 6 | XHamster | Khác / chưa phân loại | 2935 pageviews |  |
| 7 | Soekarno | Chính trị · chính quyền · bầu cử | 2884 pageviews | Presiden Indonesia ke-1 (1945–1967) |
| 8 | Pradikta Wicaksono | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 2764 pageviews | vokalis dan aktor |
| 9 | Berkas:Stadion Dipta.jpg | Khác / chưa phân loại | 2559 pageviews |  |
| 10 | D'Academy (musim 8) | Khác / chưa phân loại | 2463 pageviews | musim seri televisi Indonesia |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Kamis | Thiên tai · thời tiết · tai nạn diện rộng | 12 hours_on_board |  |
| 2 | Kalimantan | Khác / chưa phân loại | 12 hours_on_board |  |
| 3 | Jarum | Khác / chưa phân loại | 12 hours_on_board |  |
| 4 | Trade $PIPEDOG | Khác / chưa phân loại | 12 hours_on_board |  |
| 5 | Hyundai | Khác / chưa phân loại | 11 hours_on_board |  |
| 6 | #Asahi25thKickOff | Thể thao | 9 hours_on_board |  |
| 7 | #朝光と紡ぐ夏のフィルム | Khác / chưa phân loại | 9 hours_on_board |  |
| 8 | #아사히_25번째여름 | Khác / chưa phân loại | 9 hours_on_board |  |
| 9 | #WishJASPERmv | Khác / chưa phân loại | 9 hours_on_board |  |
| 10 | #บวงสรวงMagicLover | Khác / chưa phân loại | 9 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Teh Hijau | Khác / chưa phân loại | 571342 views | Teh Hijau · Tulus · Tulus |
| 2 | Dunia Yang Nanti | Khác / chưa phân loại | 411549 views | Dunia Yang Nanti · Raim Laode · Raim laode |
| 3 | Sesi Potret | Khác / chưa phân loại | 403502 views | Sesi Potret · Aku eńau · eńau |
| 4 | MMG (My Mine Gueh) | Khác / chưa phân loại | 384830 views | MMG (My Mine Gueh) · antinrml · Naykilla |
| 5 | Tabola Bale | Khác / chưa phân loại | 293569 views | Tabola Bale · SILET OPEN UP · SILET OPEN UP, Jacson Zeran, Juan Reza, Diva Aurel |
| 6 | Iqro' | Khác / chưa phân loại | 258659 views | Iqro' · Raim Laode · Raim laode |
| 7 | MUTIARA | Khác / chưa phân loại | 252298 views | MUTIARA · IPANK PRO · Ipank, Kintani |
| 8 | Jangan Paksa Rindu (Beda) | Khác / chưa phân loại | 243017 views | Jangan Paksa Rindu (Beda) · RPM Music Official · Ifan Seventeen |
| 9 | Jatuh Suka | Khác / chưa phân loại | 207600 views | Jatuh Suka · Tulus · Tulus |
| 10 | Titik Nadir | Khác / chưa phân loại | 198889 views | Titik Nadir · Musica Studios · Kahitna, Monita Tahalea |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Thiên tai · thời tiết · tai nạn diện rộng | 3 | 47 | google_news (2 dòng), news_outlet (42 dòng), wikipedia (3 dòng) |
| Chính trị · chính quyền · bầu cử | 3 | 39 | google_news (2 dòng), news_outlet (23 dòng), wikipedia (14 dòng) |
| Thể thao | 3 | 18 | google_news (3 dòng), news_outlet (7 dòng), wikipedia (8 dòng) |
| Tội phạm · pháp lý · điều tra | 2 | 39 | google_news (4 dòng), news_outlet (35 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 2 | 20 | wikipedia (15 dòng), x_trends (5 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 2 | 8 | google_news (3 dòng), news_outlet (5 dòng) |
| Xã hội · dân sinh · hạ tầng · giao thông | 2 | 6 | google_news (1 dòng), news_outlet (5 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1 | 5 | news_outlet (5 dòng) |
| Khoa học · môi trường · vũ trụ | 1 | 3 | google_news (3 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 1 | 2 | google_news (2 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 1 | 2 | google_news (2 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 1 | 1 | google_news (1 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | Gempa NTT Hari Ini: BMKG Catat Ribuan Gempa Susula | Gempa NTT Hari Ini: BMKG Catat Ribuan Gempa Susulan di Flores, Apakah Masih Berpotensi Tsunami? |
| google_news | KSAD lepas bantuan kemanusian korban gempa di NTT | KSAD lepas bantuan kemanusian korban gempa di NTT |
| google_news | Perang dengan Iran Membuka Borok Kekuatan Militer  | Perang dengan Iran Membuka Borok Kekuatan Militer Amerika |
| google_news | Trump Minta Bertemu Kim Jong Un, Dijawab dengan Te | Trump Minta Bertemu Kim Jong Un, Dijawab dengan Tembakan Rudal |
| news_outlet | BMKG Catat 4.256 Gempa Susulan di NTT, Terbesar M  | BMKG Catat 4.256 Gempa Susulan di NTT, Terbesar M 6,2 · Gempa susulan di NTT terus terjadi, dengan t |
| news_outlet | Gempa M 4,6 Guncang Negekeo NTT | Gempa M 4,6 Guncang Negekeo NTT · Gempa magnitudo 4,6 mengguncang Negekeo, NTT pada 20 Agustus 2026, |
| news_outlet | Andre Rosiade Kawal Aspirasi Warga Pessel, Jembata | Andre Rosiade Kawal Aspirasi Warga Pessel, Jembatan Gantung Duku-Subarang Solok Segera Rampung · Wak |
| news_outlet | Diduga Sakit, Lansia Ditemukan Tewas di Halaman Ya | Diduga Sakit, Lansia Ditemukan Tewas di Halaman Yayasan Jonggol · Seorang wanita berinisial EN (60)  |
| news_outlet | 20 Perjalanan KA Sempat Berhenti Luar Biasa Imbas  | 20 Perjalanan KA Sempat Berhenti Luar Biasa Imbas Gempa M 3,5 di Bantul · Gempa magnitudo 3,5 menggu |
| news_outlet | Basement Jadi Tempat Berlindung Warga Saat Kyiv Di | Basement Jadi Tempat Berlindung Warga Saat Kyiv Diserang · Warga Kyiv berlindung di area bawah tanah |
| news_outlet | PDIP Lepas Kapal Laksamana Malahayati Bawa Bantuan | PDIP Lepas Kapal Laksamana Malahayati Bawa Bantuan untuk Korban Gempa NTT · PDIP mengirim Kapal Laks |
| news_outlet | Banjir-Longsor Terjang Chile, Presiden Langsung Te | Banjir-Longsor Terjang Chile, Presiden Langsung Tetapkan Status Bencana · Hujan deras memicu banjir  |
| news_outlet | Dari Posko ke Posko, PNM Salurkan Bantuan untuk Ko | Dari Posko ke Posko, PNM Salurkan Bantuan untuk Korban Gempa NTT · Gempa di Flores berdampak pada 47 |
| news_outlet | Kemensos Dirikan Tiga Dapur Umum Korban Gempa Mang | Kemensos Dirikan Tiga Dapur Umum Korban Gempa Manggarai Timur · Kemensos RI operasikan dapur umum un |
| news_outlet | Kemensos Beri Dukungan Psikososial bagi Anak Terda | Kemensos Beri Dukungan Psikososial bagi Anak Terdampak Bencana di Nagekeo · Kemensos laksanakan Laya |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
