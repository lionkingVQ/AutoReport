# Xu hướng thị trường DE — 2026-09-06 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-13  
**Kỳ dữ liệu:** 2026-09-06 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 941 (trong đó 4 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 362/937 (38.6%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u8  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** · **Chính trị · chính quyền · bầu cử** · **Chiến tranh · xung đột · an ninh quốc tế**
- Hội tụ đa nguồn cao nhất: **Chiến tranh · xung đột · an ninh quốc tế** — 4 nguồn độc lập, tổng 43 dòng (google_news (25 dòng), google_trends (1 dòng), news_outlet (14 dòng), youtube (3 dòng))
- ⚠ **58 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 192/419 (45.8%) | 6/10 | 20/133 (15.0%) | 12/12 | 132/183 (72.1%) | 0/180 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 16/419 (3.8%) | 0/10 | 0/133 (0.0%) | 0/12 | 0/183 (0.0%) | 172/180 (95.6%) |
| Chính trị · chính quyền · bầu cử | 30/419 (7.2%) | 0/10 | 56/133 (42.1%) | 0/12 | 47/183 (25.7%) | 0/180 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 25/419 (6.0%) | 1/10 | 14/133 (10.5%) | 0/12 | 0/183 (0.0%) | 3/180 (1.7%) |
| Thể thao | 26/419 (6.2%) | 1/10 | 10/133 (7.5%) | 0/12 | 0/183 (0.0%) | 0/180 (0.0%) |
| Tội phạm · pháp lý · điều tra | 16/419 (3.8%) | 1/10 | 10/133 (7.5%) | 0/12 | 1/183 (0.5%) | 1/180 (0.6%) |
| Sức khoẻ · dịch bệnh · y tế | 27/419 (6.4%) | 0/10 | 0/133 (0.0%) | 0/12 | 1/183 (0.5%) | 0/180 (0.0%) |
| Công nghệ · AI · sản phẩm số | 26/419 (6.2%) | 0/10 | 1/133 (0.8%) | 0/12 | 0/183 (0.0%) | 1/180 (0.6%) |
| Kinh tế · tài chính · giá cả · việc làm | 10/419 (2.4%) | 0/10 | 6/133 (4.5%) | 0/12 | 0/183 (0.0%) | 1/180 (0.6%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 9/419 (2.1%) | 0/10 | 6/133 (4.5%) | 0/12 | 0/183 (0.0%) | 0/180 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 6/419 (1.4%) | 1/10 | 2/133 (1.5%) | 0/12 | 2/183 (1.1%) | 1/180 (0.6%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 10/419 (2.4%) | 0/10 | 1/133 (0.8%) | 0/12 | 0/183 (0.0%) | 0/180 (0.0%) |
| Khoa học · môi trường · vũ trụ | 8/419 (1.9%) | 0/10 | 3/133 (2.3%) | 0/12 | 0/183 (0.0%) | 0/180 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 8/419 (1.9%) | 0/10 | 2/133 (1.5%) | 0/12 | 0/183 (0.0%) | 0/180 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 6/419 (1.4%) | 0/10 | 0/133 (0.0%) | 0/12 | 0/183 (0.0%) | 0/180 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 4/419 (1.0%) | 0/10 | 1/133 (0.8%) | 0/12 | 0/183 (0.0%) | 0/180 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 0/419 (0.0%) | 0/10 | 1/133 (0.8%) | 0/12 | 0/183 (0.0%) | 1/180 (0.6%) |
| **Tổng mục quan sát** | 419 | 10 | 133 | 12 | 183 | 180 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Von Moskau direkt nach Kiew: Trumps Gesandte wollen Putins K | Chiến tranh · xung đột · an ninh quốc tế | — | Von Moskau direkt nach Kiew: Trumps Gesandte wollen Putins Krieg beenden – Selenskyj mit b |
| 2 | Wahl in Sachsen-Anhalt 2026: Merz spricht von „schwerster Ni | Chính trị · chính quyền · bầu cử | — | Wahl in Sachsen-Anhalt 2026: Merz spricht von „schwerster Niederlage seit Jahrzehnten“ - P |
| 3 | Übernahme von VW-Werk rückt näher: 75 Prozent der Arbeitsplä | Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | — | Übernahme von VW-Werk rückt näher: 75 Prozent der Arbeitsplätze bleiben vorerst erhalten |
| 4 | Berlin-Hack: Hier prüfen Sie, ob Ihr Name in den Daten aufta | Khác / chưa phân loại | — | Berlin-Hack: Hier prüfen Sie, ob Ihr Name in den Daten auftaucht |
| 5 | Nach 19 Jahren: Berichte: Wayne und Annemarie Carpendale hab | Khác / chưa phân loại | — | Nach 19 Jahren: Berichte: Wayne und Annemarie Carpendale haben sich getrennt |
| 6 | Deutschland vs. Mali heute live: Basketball-WM der Frauen 20 | Khác / chưa phân loại | — | Deutschland vs. Mali heute live: Basketball-WM der Frauen 2026 in Berlin im Free-TV und Jo |
| 7 | „Wir behandeln nur 15 Prozent der Menschen, die eine Psychot | Sức khoẻ · dịch bệnh · y tế | — | „Wir behandeln nur 15 Prozent der Menschen, die eine Psychotherapie nötig hätten“ |
| 8 | Muskel-Botenstoffe und Krebs: ERC Starting Grant für DDZ-For | Sức khoẻ · dịch bệnh · y tế | — | Muskel-Botenstoffe und Krebs: ERC Starting Grant für DDZ-Forscherin |
| 9 | Signal an die USA: EU plant mehr Investitionen in Grönland | Khác / chưa phân loại | — | Signal an die USA: EU plant mehr Investitionen in Grönland |
| 10 | VW-Werk in Osnabrück wird Rüstungsstandort – andere Autobaue | Chiến tranh · xung đột · an ninh quốc tế | — | VW-Werk in Osnabrück wird Rüstungsstandort – andere Autobauer könnten folgen |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | universitatea craiova - „u” cluj | Khác / chưa phân loại | 200+ bucket | Cristiano Bergodi știe cum o poate învinge ”U” Cluj pe Universitatea Craiova: ”E singura ș |
| 2 | meghan, duchess of sussex | Khác / chưa phân loại | 200+ bucket | Prince Harry and Meghan not working royals, says King |
| 3 | ulrich siegmund kinder | Tôn giáo · lễ hội · ngày lễ | 200+ bucket | „Bevor ein Kind im Heim aufwächst“ Ulrich Siegmund verheddert sich bei Frage nach Weidels  |
| 4 | iga świątek | Khác / chưa phân loại | 500+ bucket | Iga Świątek - Qinwen Zheng [RELACJA NA ŻYWO] |
| 5 | kai havertz | Thể thao | 200+ bucket | Kai Havertz wird wieder Papa – Süße Baby-News bei DFB-Star und Sophia |
| 6 | göztepe – gaziantep | Khác / chưa phân loại | 200+ bucket | Canlı Anlatım: Göztepe Gaziantep FK (Süper Lig maçı) |
| 7 | beethovenhalle bonn | Tội phạm · pháp lý · điều tra | 200+ bucket | Person schwer verletzt: Mann stürzt bei Polizeieinsatz an der Beethovenhalle mehrere Meter |
| 8 | sperrung a4 | Chiến tranh · xung đột · an ninh quốc tế | 500+ bucket | Mutmaßlicher Umweltterrorist hatte wohl psychische Probleme |
| 9 | getafe – celta | Khác / chưa phân loại | 200+ bucket | Hugo González y Aspas, en el once inicial en Getafe |
| 10 | deutschland – mali | Khác / chưa phân loại | 1000+ bucket | Irre WM-Konstellation: Gruppensieger? Raus? Alles ist möglich! |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | AfD-Wahlerfolg: Polen fürchtet Instabilität und Geschichtsre | Chính trị · chính quyền · bầu cử | — | AfD-Wahlerfolg: Polen fürchtet Instabilität und Geschichtsrelativierung · Der Wahlausgang  |
| 2 | Reaktionen auf AFD-Sieg: „Es ist ein unvorstellbarer Moment“ | Chính trị · chính quyền · bầu cử | — | Reaktionen auf AFD-Sieg: „Es ist ein unvorstellbarer Moment“ · Von Gelassenheit bis hin zu |
| 3 | Friedrich Merz: Was die CDU-Pleite in Sachsen-Anhalt für ihn | Chính trị · chính quyền · bầu cử | — | Friedrich Merz: Was die CDU-Pleite in Sachsen-Anhalt für ihn bedeutet · »Das macht etwas m |
| 4 | Sachsen-Anhalt: Russland: »Deutschland ist erwacht!« | Chính trị · chính quyền · bầu cử | — | Sachsen-Anhalt: Russland: »Deutschland ist erwacht!« · Noch nie hat eine Landtagswahl inte |
| 5 | Sachsen-Anhalt: Diese fragwürdigen AfD-Abgeordneten kommen i | Chính trị · chính quyền · bầu cử | — | Sachsen-Anhalt: Diese fragwürdigen AfD-Abgeordneten kommen in den Landtag · Einer hat in P |
| 6 | News des Tages: Friedrich Merz, Sachsen-Anhalt, Falkland-Ins | Chính trị · chính quyền · bầu cử | — | News des Tages: Friedrich Merz, Sachsen-Anhalt, Falkland-Inseln, Sachsen · Friedrich Merz  |
| 7 | Geldtransfers über deutsche Firma: Staatsanwaltschaft ermitt | Tội phạm · pháp lý · điều tra | — | Geldtransfers über deutsche Firma: Staatsanwaltschaft ermittelt gegen früheren Bürgermeist |
| 8 | F.A.Z. Podcast für Deutschland: Wahlsieg mit Tücken: „Die Af | Chính trị · chính quyền · bầu cử | — | F.A.Z. Podcast für Deutschland: Wahlsieg mit Tücken: „Die AfD kann vor Kraft kaum laufen“  |
| 9 | Volkswagen-Werk Osnabrück: Israels »Iron Dome« soll Standort | Chiến tranh · xung đột · an ninh quốc tế | — | Volkswagen-Werk Osnabrück: Israels »Iron Dome« soll Standort sichern · Ein VW-Standort ist |
| 10 | Judo-Eklat: Nach Prügel-Attacke beim Judo: Polizei ermittelt | Tội phạm · pháp lý · điều tra | — | Judo-Eklat: Nach Prügel-Attacke beim Judo: Polizei ermittelt |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | sonnenfinsternis | Khác / chưa phân loại | 170929368 views | 23295 bài đăng; industry IDs: 22000000000 |
| 2 | пантера | Khác / chưa phân loại | 84117111 views | 14592 bài đăng; industry IDs: 23000000000,19000000000 |
| 3 | 1сентября | Khác / chưa phân loại | 35508162 views | 13838 bài đăng; industry IDs: 25000000000 |
| 4 | @faz | Khác / chưa phân loại | — | Frankfurter Allgemeine · #sonnenfinsternis |
| 5 | @jasonwats.ofc | Khác / chưa phân loại | — | jasonwats.ofc · #sonnenfinsternis |
| 6 | @wdr | Khác / chưa phân loại | — | WDR · #sonnenfinsternis |
| 7 | @sotkameow | Khác / chưa phân loại | — | ТГК: СОТКАМИУ · #1сентября |
| 8 | @gala_gis1 | Khác / chưa phân loại | — | 🌺➰Галина➰🌺 · #1сентября |
| 9 | @user212109091 | Khác / chưa phân loại | — | repostmaker · #1сентября |
| 10 | @.5234624 | Khác / chưa phân loại | — | 🐆 52 · #пантера |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Neuwahlen | Chính trị · chính quyền · bầu cử | 18 hours_on_board |  |
| 2 | Reformen | Chính trị · chính quyền · bầu cử | 14 hours_on_board |  |
| 3 | Wüst | Khác / chưa phân loại | 14 hours_on_board |  |
| 4 | The AfD | Chính trị · chính quyền · bầu cử | 13 hours_on_board |  |
| 5 | brandmauer | Khác / chưa phân loại | 12 hours_on_board |  |
| 6 | Überläufer | Khác / chưa phân loại | 12 hours_on_board |  |
| 7 | Didi | Khác / chưa phân loại | 12 hours_on_board |  |
| 8 | Wochenstart | Khác / chưa phân loại | 11 hours_on_board |  |
| 9 | Musk | Khác / chưa phân loại | 11 hours_on_board |  |
| 10 | Koalition | Chính trị · chính quyền · bầu cử | 11 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | SaWaDiKa (Official Music Video) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 1040453 views | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 2 | Dai Dai | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 282187 views | Dai Dai · shakiraVEVO · Shakira, Burna Boy |
| 3 | ISSA | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 100969 views | ISSA · Sido · Sido |
| 4 | An meiner Seite | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 91328 views | An meiner Seite · Helene Fischer (Official) · Helene Fischer |
| 5 | Çok Güzel Gülüyorsun | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 71493 views | Çok Güzel Gülüyorsun · Blok3 · BLOK3, Poizi |
| 6 | Sebebi Yar | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 68548 views | Sebebi Yar · Blok3 · BLOK3 |
| 7 | Kırgınım | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 64117 views | Kırgınım · Blok3 · BLOK3 |
| 8 | Gut Genug | Chiến tranh · xung đột · an ninh quốc tế | 60086 views | Gut Genug · KITSCHKRIEG · KITSCHKRIEG, Blumengarten, Shirin David |
| 9 | Kayıp Kalp | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 60078 views | Kayıp Kalp · Blok3 · BLOK3 |
| 10 | Mi Chico | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 52265 views | Mi Chico · Jason Derulo · Jason Derulo |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Chiến tranh · xung đột · an ninh quốc tế | 4 | 43 | google_news (25 dòng), google_trends (1 dòng), news_outlet (14 dòng), youtube (3 dòng) |
| Tôn giáo · lễ hội · ngày lễ | 4 | 11 | google_news (6 dòng), google_trends (1 dòng), news_outlet (2 dòng), x_trends (2 dòng) |
| Chính trị · chính quyền · bầu cử | 3 | 126 | google_news (30 dòng), news_outlet (56 dòng), x_trends (40 dòng) |
| Thể thao | 3 | 37 | google_news (26 dòng), google_trends (1 dòng), news_outlet (10 dòng) |
| Tội phạm · pháp lý · điều tra | 3 | 27 | google_news (16 dòng), google_trends (1 dòng), news_outlet (10 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 2 | 188 | google_news (16 dòng), youtube (172 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 2 | 16 | google_news (10 dòng), news_outlet (6 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2 | 15 | google_news (9 dòng), news_outlet (6 dòng) |
| Khoa học · môi trường · vũ trụ | 2 | 11 | google_news (8 dòng), news_outlet (3 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 2 | 10 | google_news (8 dòng), news_outlet (2 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 1 | 27 | google_news (27 dòng) |
| Công nghệ · AI · sản phẩm số | 1 | 26 | google_news (26 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | Von Moskau direkt nach Kiew: Trumps Gesandte wolle | Von Moskau direkt nach Kiew: Trumps Gesandte wollen Putins Krieg beenden – Selenskyj mit bitterem Se |
| google_news | Massaker von Srebrenica : EU kritisiert Beerdigung | Massaker von Srebrenica : EU kritisiert Beerdigung von Kriegsverbrecher Ratko Mladić in Serbien |
| google_news | Irans Seekrieg in der Straße von Hormus Teherans H | Irans Seekrieg in der Straße von Hormus Teherans Hoffnung auf einen spektakulären Treffer |
| google_news | Deutschland wegen Rüstungsexporten an Israel vor U | Deutschland wegen Rüstungsexporten an Israel vor UN-Gericht |
| google_news | Ukraine-Krieg: Die geheimen Lieferungen aus China, | Ukraine-Krieg: Die geheimen Lieferungen aus China, die Russlands Kriegswirtschaft am Leben halten |
| google_news | Folge eines Vulkanausbruchs: Ascheregen lässt 270. | Folge eines Vulkanausbruchs: Ascheregen lässt 270.000 Passagiere in Indonesien stranden |
| google_news | Meteorologen warnen vor Gesundheitsschäden durch G | Meteorologen warnen vor Gesundheitsschäden durch Großfeuer |
| google_news | Rohstoffe: 97 statt 200 Dollar – warum der Öl-Scho | Rohstoffe: 97 statt 200 Dollar – warum der Öl-Schock im Iran-Krieg ausbleibt |
| google_news | Libanon: Mindestens elf Tote bei israelischen Luft | Libanon: Mindestens elf Tote bei israelischen Luftangriffen im Süden |
| google_news | Luftabwehr neutralisiert 71 russische Kamikaze-Dro | Luftabwehr neutralisiert 71 russische Kamikaze-Drohnen |
| google_news | +++ 15:30 UN-Kommissar "entsetzt" über Einsatz töd | +++ 15:30 UN-Kommissar "entsetzt" über Einsatz tödlicher autonomer Drohne in der Ukraine +++ |
| google_news | Foto auf dem Matterhorn war ihr letztes Lebenszeic | Foto auf dem Matterhorn war ihr letztes Lebenszeichen: Bergläuferin seit Tagen spurlos verschwunden |
| google_news | Der neue Krieg: Wenn Deckung allein nicht mehr sch | Der neue Krieg: Wenn Deckung allein nicht mehr schützt |
| google_news | Ukraine-Krieg aktuell: Russland: Haben Frachter at | Ukraine-Krieg aktuell: Russland: Haben Frachter attackiert – wertvolle Ausrüstung an Bord |
| google_news | „Beim jetzigen Tempo nicht vor 2032“ Militäranalys | „Beim jetzigen Tempo nicht vor 2032“ Militäranalysten sehen Russlands geplante Donezk-Einnahme in we |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
