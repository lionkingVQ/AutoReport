# Xu hướng thị trường DE — 2026-09-07 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-08  
**Kỳ dữ liệu:** 2026-09-07 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 589 (trong đó 2 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 387/587 (65.9%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u6  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**⚠ Cảnh báo khai báo:** BỘ LUẬT CHỦ ĐỀ PHỦ MỎNG: DE (de) đang ở mức `partial` trong config/topic_taxonomy_universal.json — mức `partial` do cổng đo `taxonomy_script_coverage()` chấm (số nhánh từ khoá trên mỗi nhóm quá thưa). Bảng tỷ trọng chủ đề của các ô này nói về ĐỘ MỎNG CỦA TỪ ĐIỂN nhiều hơn nói về thị trường; tỷ lệ `OTHER` THẬT do bước gộp tự tính và in ngay trong báo cáo — đọc số đó, đừng đoán. Bổ sung nhánh ngôn ngữ vào `topics[].pattern` rồi mới dùng số.  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Chính trị · chính quyền · bầu cử** · **Thể thao** · **Chiến tranh · xung đột · an ninh quốc tế**
- Hội tụ đa nguồn cao nhất: **Chính trị · chính quyền · bầu cử** — 3 nguồn độc lập, tổng 95 dòng (google_news (17 dòng), news_outlet (49 dòng), x_trends (29 dòng))
- ⚠ **19 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **387/587 tín hiệu (66%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 165/242 (68.2%) | 8/10 | 29/110 (26.4%) | 12/12 | 144/183 (78.7%) | 29/30 (96.7%) |
| Chính trị · chính quyền · bầu cử | 17/242 (7.0%) | 0/10 | 49/110 (44.5%) | 0/12 | 36/183 (19.7%) | 0/30 (0.0%) |
| Thể thao | 13/242 (5.4%) | 1/10 | 6/110 (5.5%) | 0/12 | 0/183 (0.0%) | 0/30 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 7/242 (2.9%) | 0/10 | 3/110 (2.7%) | 0/12 | 0/183 (0.0%) | 0/30 (0.0%) |
| Tội phạm · pháp lý · điều tra | 4/242 (1.7%) | 0/10 | 6/110 (5.5%) | 0/12 | 0/183 (0.0%) | 0/30 (0.0%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 5/242 (2.1%) | 0/10 | 4/110 (3.6%) | 0/12 | 0/183 (0.0%) | 0/30 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 7/242 (2.9%) | 0/10 | 1/110 (0.9%) | 0/12 | 0/183 (0.0%) | 1/30 (3.3%) |
| Tôn giáo · lễ hội · ngày lễ | 2/242 (0.8%) | 1/10 | 3/110 (2.7%) | 0/12 | 2/183 (1.1%) | 0/30 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 4/242 (1.7%) | 0/10 | 3/110 (2.7%) | 0/12 | 0/183 (0.0%) | 0/30 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 5/242 (2.1%) | 0/10 | 2/110 (1.8%) | 0/12 | 0/183 (0.0%) | 0/30 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 5/242 (2.1%) | 0/10 | 0/110 (0.0%) | 0/12 | 1/183 (0.5%) | 0/30 (0.0%) |
| Công nghệ · AI · sản phẩm số | 4/242 (1.7%) | 0/10 | 0/110 (0.0%) | 0/12 | 0/183 (0.0%) | 0/30 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 2/242 (0.8%) | 0/10 | 1/110 (0.9%) | 0/12 | 0/183 (0.0%) | 0/30 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1/242 (0.4%) | 0/10 | 1/110 (0.9%) | 0/12 | 0/183 (0.0%) | 0/30 (0.0%) |
| Khoa học · môi trường · vũ trụ | 0/242 (0.0%) | 0/10 | 2/110 (1.8%) | 0/12 | 0/183 (0.0%) | 0/30 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 1/242 (0.4%) | 0/10 | 0/110 (0.0%) | 0/12 | 0/183 (0.0%) | 0/30 (0.0%) |
| **Tổng mục quan sát** | 242 | 10 | 110 | 12 | 183 | 30 |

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
| 7 | „Wir behandeln nur 15 Prozent der Menschen, die eine Psychot | Khác / chưa phân loại | — | „Wir behandeln nur 15 Prozent der Menschen, die eine Psychotherapie nötig hätten“ |
| 8 | Muskel-Botenstoffe und Krebs: ERC Starting Grant für DDZ-For | Khác / chưa phân loại | — | Muskel-Botenstoffe und Krebs: ERC Starting Grant für DDZ-Forscherin |
| 9 | VW-Werk in Osnabrück wird Rüstungsstandort – andere Autobaue | Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | — | VW-Werk in Osnabrück wird Rüstungsstandort – andere Autobauer könnten folgen |
| 10 | Millionenklage: Deutsche Bank erzielt Vergleich mit Ex-Manag | Khác / chưa phân loại | — | Millionenklage: Deutsche Bank erzielt Vergleich mit Ex-Manager |
| 11 | „Höhle der Löwen“-Investorin Ensthaler: Start-up wird nicht  | Khác / chưa phân loại | — | „Höhle der Löwen“-Investorin Ensthaler: Start-up wird nicht besser, weil man Geld reinpump |
| 12 | Harry und Meghan sind zurück in Großbritannien. »Non-working | Khác / chưa phân loại | — | Harry und Meghan sind zurück in Großbritannien. »Non-working royals« bleiben sie aber |
| 13 | HSV: Nach historischer Klatsche! Video-Klartext in der Kabin | Thể thao | — | HSV: Nach historischer Klatsche! Video-Klartext in der Kabine |
| 14 | Spatzenbestände gehen drastisch zurück – gerade in Berlin | Khác / chưa phân loại | — | Spatzenbestände gehen drastisch zurück – gerade in Berlin |
| 15 | 140 Menschen an Land gebracht: Polizei muss in Portsmouth Fl | Xã hội · dân sinh · hạ tầng · giao thông | — | 140 Menschen an Land gebracht: Polizei muss in Portsmouth Flüchtlinge vor Protesten schütz |
| 16 | AfD-Spitzenkandidat Siegmund lehnt BSW ab: Wer wird sein Koa | Chính trị · chính quyền · bầu cử | — | AfD-Spitzenkandidat Siegmund lehnt BSW ab: Wer wird sein Koalitionspartner? |
| 17 | Automobilindustrie: Jaguar Land Rover streicht 4.000 Arbeits | Khác / chưa phân loại | — | Automobilindustrie: Jaguar Land Rover streicht 4.000 Arbeitsplätze |
| 18 | Stefan Mross rechnet nach letzter "Immer wieder sonntags"-Sh | Khác / chưa phân loại | — | Stefan Mross rechnet nach letzter "Immer wieder sonntags"-Show mit dem Sender ab |
| 19 | Zwei Stammspieler verpassen BVB-Abschlusstraining Champions- | Thể thao | — | Zwei Stammspieler verpassen BVB-Abschlusstraining Champions-League-Start gegen Villarreal |
| 20 | Adipositas und Rheuma: Entzündliche Veränderungen im Immunsy | Khác / chưa phân loại | — | Adipositas und Rheuma: Entzündliche Veränderungen im Immunsystem sind umkehrbar |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | universitatea craiova - „u” cluj | Khác / chưa phân loại | 200+ bucket | Cristiano Bergodi știe cum o poate învinge ”U” Cluj pe Universitatea Craiova: ”E singura ș |
| 2 | meghan, duchess of sussex | Khác / chưa phân loại | 200+ bucket | Prince Harry and Meghan not working royals, says King |
| 3 | ulrich siegmund kinder | Tôn giáo · lễ hội · ngày lễ | 200+ bucket | „Bevor ein Kind im Heim aufwächst“ Ulrich Siegmund verheddert sich bei Frage nach Weidels  |
| 4 | iga świątek | Khác / chưa phân loại | 500+ bucket | Iga Świątek - Qinwen Zheng [RELACJA NA ŻYWO] |
| 5 | kai havertz | Thể thao | 200+ bucket | Kai Havertz wird wieder Papa – Süße Baby-News bei DFB-Star und Sophia |
| 6 | göztepe – gaziantep | Khác / chưa phân loại | 200+ bucket | Canlı Anlatım: Göztepe Gaziantep FK (Süper Lig maçı) |
| 7 | beethovenhalle bonn | Khác / chưa phân loại | 200+ bucket | Person schwer verletzt: Mann stürzt bei Polizeieinsatz an der Beethovenhalle mehrere Meter |
| 8 | sperrung a4 | Khác / chưa phân loại | 500+ bucket | Mutmaßlicher Umweltterrorist hatte wohl psychische Probleme |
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
| 9 | Volkswagen-Werk Osnabrück: Israels »Iron Dome« soll Standort | Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | — | Volkswagen-Werk Osnabrück: Israels »Iron Dome« soll Standort sichern · Ein VW-Standort ist |
| 10 | Judo-Eklat: Nach Prügel-Attacke beim Judo: Polizei ermittelt | Khác / chưa phân loại | — | Judo-Eklat: Nach Prügel-Attacke beim Judo: Polizei ermittelt |
| 11 | Internationale Reaktionen: „Nur Idioten freuen sich über den | Chiến tranh · xung đột · an ninh quốc tế | — | Internationale Reaktionen: „Nur Idioten freuen sich über den Triumph der AfD“ · Französisc |
| 12 | Russland schließt deutsches Generalkonsulat in Sankt Petersb | Khác / chưa phân loại | — | Russland schließt deutsches Generalkonsulat in Sankt Petersburg · Moskau entzieht dem deut |
| 13 | Angst vor der Schule: Zur Schule gehen? Die Hölle für Emily | Khác / chưa phân loại | — | Angst vor der Schule: Zur Schule gehen? Die Hölle für Emily · Emily ist 14 und hat die ges |
| 14 | Nach Wahlsieg: Das ist die realistischste Machtoption der Af | Chính trị · chính quyền · bầu cử | — | Nach Wahlsieg: Das ist die realistischste Machtoption der AfD in Sachsen-Anhalt · Nach ihr |
| 15 | Remscheid-Wuppertal: Polizeieinsatz wegen Sabotageaktionen | Tội phạm · pháp lý · điều tra | — | Remscheid-Wuppertal: Polizeieinsatz wegen Sabotageaktionen · Seit Tagen fahndet die Polize |
| 16 | Sachsen-Anhalt-Wahl: Großprotest am Brandenburger Tor nach A | Chính trị · chính quyền · bầu cử | — | Sachsen-Anhalt-Wahl: Großprotest am Brandenburger Tor nach AfD-Erfolg |
| 17 | Sachsen-Anhalt-Wahl 2026: Auf diese fünf Köpfe beim BSW komm | Chính trị · chính quyền · bầu cử | — | Sachsen-Anhalt-Wahl 2026: Auf diese fünf Köpfe beim BSW kommt es jetzt an · Das BSW zieht  |
| 18 | Bundesinnenministerium bedauert »Identitätsdiebstähle« und z | Chính trị · chính quyền · bầu cử | — | Bundesinnenministerium bedauert »Identitätsdiebstähle« und zieht Konsequenzen · Etliche Be |
| 19 | Landtagswahl Sachsen-Anhalt: Merz und Frei kritisieren Union | Chính trị · chính quyền · bầu cử | — | Landtagswahl Sachsen-Anhalt: Merz und Frei kritisieren Unionsfraktionsvize Sepp Müller |
| 20 | Reporter ohne Grenzen: AfD greift Infrastruktur der Demokrat | Chính trị · chính quyền · bầu cử | — | Reporter ohne Grenzen: AfD greift Infrastruktur der Demokratie an · Nach dem Wahlsieg der  |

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
| 11 | @b1polyarov | Khác / chưa phân loại | — | Биполяров / #Кочдвиж · #пантера |
| 12 | @shapka_4 | Khác / chưa phân loại | — | ЯРИК · #пантера |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Neuwahlen | Khác / chưa phân loại | 18 hours_on_board |  |
| 2 | Reformen | Khác / chưa phân loại | 14 hours_on_board |  |
| 3 | Wüst | Khác / chưa phân loại | 14 hours_on_board |  |
| 4 | The AfD | Chính trị · chính quyền · bầu cử | 13 hours_on_board |  |
| 5 | brandmauer | Khác / chưa phân loại | 12 hours_on_board |  |
| 6 | Überläufer | Khác / chưa phân loại | 12 hours_on_board |  |
| 7 | Didi | Khác / chưa phân loại | 12 hours_on_board |  |
| 8 | Wochenstart | Khác / chưa phân loại | 11 hours_on_board |  |
| 9 | Musk | Khác / chưa phân loại | 11 hours_on_board |  |
| 10 | Koalition | Chính trị · chính quyền · bầu cử | 11 hours_on_board |  |
| 11 | Verlierer | Khác / chưa phân loại | 11 hours_on_board |  |
| 12 | Wählerwillen | Chính trị · chính quyền · bầu cử | 11 hours_on_board |  |
| 13 | Briefwahl | Chính trị · chính quyền · bầu cử | 10 hours_on_board |  |
| 14 | Merz | Chính trị · chính quyền · bầu cử | 10 hours_on_board |  |
| 15 | Soli | Khác / chưa phân loại | 10 hours_on_board |  |
| 16 | Wählern | Chính trị · chính quyền · bầu cử | 10 hours_on_board |  |
| 17 | Amthor | Khác / chưa phân loại | 10 hours_on_board |  |
| 18 | Floskeln | Khác / chưa phân loại | 10 hours_on_board |  |
| 19 | Sitze | Khác / chưa phân loại | 10 hours_on_board |  |
| 20 | Start in die Woche | Khác / chưa phân loại | 9 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Helene Fischer - An meiner Seite  (Live von der 360° Stadion | Khác / chưa phân loại | — | Helene Fischer - An meiner Seite  (Live von der 360° Stadiontour, 2026) (Offizielles Musik |
| 2 | SaWaDiKa (Official Music Video) | Khác / chưa phân loại | — | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 3 | ISSA | Khác / chưa phân loại | — | ISSA · Sido · Sido |
| 4 | Peter Maffay & Johannes Oerding – Dir gehört die Welt (Lyri | Khác / chưa phân loại | — | Peter Maffay & Johannes Oerding – Dir gehört die Welt (Lyric Video) / Nashville · Johanne |
| 5 | 7 MANN | Khác / chưa phân loại | — | 7 MANN · HARDWICK - Topic · HARDWICK |
| 6 | Bass Persuades | Khác / chưa phân loại | — | Bass Persuades · MILEY · Miley Cyrus |
| 7 | CLICK | Khác / chưa phân loại | — | CLICK · JISOO · JISOO |
| 8 | 18 KARAT - IMMORTALE | Khác / chưa phân loại | — | 18 KARAT - IMMORTALE · SupremosTV · SupremosTV |
| 9 | Saifond Kali Feat Djelykaba Bintou (clip Officiel By Mintigu | Khác / chưa phân loại | — | Saifond Kali Feat Djelykaba Bintou (clip Officiel By Mintigui Prod · SAIFOND · SAIFOND |
| 10 | JAMAL - GEH VON HIER (OFFICIAL VIDEO) | Khác / chưa phân loại | — | JAMAL - GEH VON HIER (OFFICIAL VIDEO) · HOODBLAQ · HoodBlaq |
| 11 | Max Giesinger & SOPHIA - Irgendwer Anders (Offizielles Video | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | Max Giesinger & SOPHIA - Irgendwer Anders (Offizielles Video) · Max Giesinger · Max Giesin |
| 12 | MICHAŁ WIŚNIEWSKI & MANDARYNA / BĘDZIE BYŁO / 🍒 & 🍊 | Khác / chưa phân loại | — | MICHAŁ WIŚNIEWSKI & MANDARYNA / BĘDZIE BYŁO / 🍒 & 🍊 · Michał Wiśniewski · Michał Wiśniewsk |
| 13 | Break Free / Mostafa Elsaadi (Lyric Video) | Khác / chưa phân loại | — | Break Free / Mostafa Elsaadi (Lyric Video) · Mostafa Elsaadi · Mostafa Elsaadi |
| 14 | THIZZY52 – AC (Official Video) | Khác / chưa phân loại | — | THIZZY52 – AC (Official Video) · THIZZY52 · THIZZY52 |
| 15 | Maddix & Bassjackers - Rave Therapy | Khác / chưa phân loại | — | Maddix & Bassjackers - Rave Therapy · Maddix · Maddix |
| 16 | Antonia Cercel ❌️ Florin Cercel - Pe cine am la inimioara [O | Khác / chưa phân loại | — | Antonia Cercel ❌️ Florin Cercel - Pe cine am la inimioara [Official Video] 2026 · FLORIN C |
| 17 | An meiner Seite | Khác / chưa phân loại | — | An meiner Seite · Helene Fischer - Topic · Helene Fischer |
| 18 | Unheilig - Meilenweit (Goldene Henne 2026) | Khác / chưa phân loại | — | Unheilig - Meilenweit (Goldene Henne 2026) · Unheilig · Unheilig |
| 19 | Böse Jungs | Khác / chưa phân loại | — | Böse Jungs · Capital Bra · Samra, LACAZETTE, Capital Bra |
| 20 | ADÉLA - Nicole Kidman (Official Music Video) | Khác / chưa phân loại | — | ADÉLA - Nicole Kidman (Official Music Video) · ADÉLA · ADÉLA |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Chính trị · chính quyền · bầu cử | 3 | 95 | google_news (17 dòng), news_outlet (49 dòng), x_trends (29 dòng) |
| Thể thao | 3 | 20 | google_news (13 dòng), google_trends (1 dòng), news_outlet (6 dòng) |
| Tôn giáo · lễ hội · ngày lễ | 3 | 6 | google_trends (1 dòng), news_outlet (3 dòng), x_trends (2 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 2 | 10 | google_news (7 dòng), news_outlet (3 dòng) |
| Tội phạm · pháp lý · điều tra | 2 | 10 | google_news (4 dòng), news_outlet (6 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2 | 9 | google_news (5 dòng), news_outlet (4 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 2 | 8 | google_news (7 dòng), youtube (1 dòng) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 2 | 7 | google_news (4 dòng), news_outlet (3 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 2 | 7 | google_news (5 dòng), news_outlet (2 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 1 | 5 | google_news (5 dòng) |
| Công nghệ · AI · sản phẩm số | 1 | 4 | google_news (4 dòng) |
| Khoa học · môi trường · vũ trụ | 1 | 2 | news_outlet (2 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | Von Moskau direkt nach Kiew: Trumps Gesandte wolle | Von Moskau direkt nach Kiew: Trumps Gesandte wollen Putins Krieg beenden – Selenskyj mit bitterem Se |
| google_news | Massaker von Srebrenica : EU kritisiert Beerdigung | Massaker von Srebrenica : EU kritisiert Beerdigung von Kriegsverbrecher Ratko Mladić in Serbien |
| google_news | Ukraine-Krieg: Die geheimen Lieferungen aus China, | Ukraine-Krieg: Die geheimen Lieferungen aus China, die Russlands Kriegswirtschaft am Leben halten |
| google_news | Folge eines Vulkanausbruchs: Ascheregen lässt 270. | Folge eines Vulkanausbruchs: Ascheregen lässt 270.000 Passagiere in Indonesien stranden |
| google_news | Meteorologen warnen vor Gesundheitsschäden durch G | Meteorologen warnen vor Gesundheitsschäden durch Großfeuer |
| google_news | Libanon: Mindestens elf Tote bei israelischen Luft | Libanon: Mindestens elf Tote bei israelischen Luftangriffen im Süden |
| google_news | Der neue Krieg: Wenn Deckung allein nicht mehr sch | Der neue Krieg: Wenn Deckung allein nicht mehr schützt |
| google_news | „Ihr Land war nicht da“: Trump greift nach den Fal | „Ihr Land war nicht da“: Trump greift nach den Falklands – und riskiert, dass Verbündete seine eigen |
| google_news | Weinheim: Flugzeugabsturz fordert zwei Tote - Pilo | Weinheim: Flugzeugabsturz fordert zwei Tote - Pilot war Eberbacher Apotheker (mit Fotogalerie) |
| google_news | Berlin-Mitte: Umspannwerk durch Feuer beschädigt - | Berlin-Mitte: Umspannwerk durch Feuer beschädigt - Explosion in der Nacht |
| google_news | 65-Jähriger tödlich verletzt: 2,8 Promille Atemalk | 65-Jähriger tödlich verletzt: 2,8 Promille Atemalkohol beim Unfallgegner |
| google_news | Hitze: Nord- und Ostsee waren im Sommer deutlich z | Hitze: Nord- und Ostsee waren im Sommer deutlich zu warm |
| news_outlet | Proteste gegen Aufnahme von Migranten im südenglis | Proteste gegen Aufnahme von Migranten im südenglischen Portsmouth · Im südenglischen Portsmouth habe |
| news_outlet | Explosion in Umspannwerk: Berliner Polizei geht vo | Explosion in Umspannwerk: Berliner Polizei geht von Kurzschluss aus · Nach mehreren Sabotageaktionen |
| news_outlet | Nord- und Ostsee waren im Sommer deutlich zu warm | Nord- und Ostsee waren im Sommer deutlich zu warm · In Europas Meeren wurden in diesem Sommer ungewö |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
