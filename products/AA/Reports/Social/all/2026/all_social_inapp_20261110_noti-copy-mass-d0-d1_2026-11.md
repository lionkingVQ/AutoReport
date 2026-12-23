# Copy noti mass 13 ngôn ngữ — AA (Artasy): broadcast hằng ngày, nhắc quay lại 1/3/7 ngày và nhắc theo mốc cài đặt

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-10
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude. Bản gốc EN + VI do copywriter viết. 11 ngôn ngữ còn lại do một agent bản xứ viết, một agent bản xứ khác soát độc lập, rồi rà chéo cả 13 ngôn ngữ.
**Nguồn dữ liệu:** plan `products/AA/Reports/Performance/all_growth_inapp_20261110_noti-plan-d0-d1-retention_2026-09-17_2026-10-21.md` (mục 3 và 6); brand voice `products/AA/knowledge-base/brand/brand-voice.md`; chữ nhắc hiện tại và danh sách 13 ngôn ngữ ở `products/AA/Reports/Social/all/2026/Artasy_notification_logic_master_2026-09.xlsx`
**Scope:** push notification gửi mass cho mọi user đã cho phép thông báo, không A/B, không segment (quyết định của Leader MKT ngày 10/11/2026). 14 tin × 13 ngôn ngữ = 182 cặp tiêu đề/nội dung.
**File kèm (để nhập Console):** `products/AA/Reports/Social/all/2026/all_social_inapp_20261110_noti-copy-mass-d0-d1_2026-11.csv` (có cột độ dài và dịch ngược tiếng Việt)

---

## 0. Chốt (TL;DR — đọc 30 giây)

- **Gửi ngay được (không cần dev):** 7 tin broadcast hằng ngày cho mọi user, 19:00 giờ máy người nhận, mỗi thứ trong tuần một tin. Thêm 1 tin báo bộ tranh mới, chỉ gửi khi có bộ mới thật.
- **Thay chữ nhắc quay lại 1/3/7 ngày (N1, N2, N3) đang chạy.** Chữ cũ có "miss you", "Tap now & finish your art" và ẩn dụ chia tay "Heartbreak… get back together", trái brand voice v1. Bản mới mời nhẹ, không nhắc chuyện vắng mặt.
- **Chờ dev:** 3 tin nhắc theo mốc từ lúc cài (A0 +2h ngày cài, A1 ngày D1, A2 ngày D2). Chữ đã sẵn, dev ghép khi làm tính năng.
- **Độ dài:** mọi nội dung ≤50 ký tự; tiêu đề ≤30 ký tự, trừ 2 tiêu đề dài 31 ký tự (N1 tiếng Tây Ban Nha, N2 tiếng Pháp). Đếm bằng Python trên cả 13 ngôn ngữ; độ dài này vẫn hiện đủ trên màn khoá.
- **Đã soát:** không câu nào thúc giục, gây tội lỗi, dùng ngôn ngữ y khoa/trị liệu, nhắc người dưới 18 tuổi, hay hứa "trang của bạn" ở những tin chỉ mở Màn hình chính. Tiếng Ba Lan, Nga, Hindi, Ả Rập, Pháp, Tây Ban Nha, Ý, Bồ Đào Nha viết theo cách không lộ giới tính người nhận.
- **Rủi ro:** user không mở app có thể nhận tối đa 2 noti/ngày (broadcast + nhắc N1/N2/N3). Canh tỉ lệ vuốt bỏ trong 2 tuần đầu; nếu tăng rõ thì giãn broadcast xuống 3–4 ngày/tuần.

---

## 1. Lịch gửi

| Tin | Kênh | Thời điểm | Ai nhận | Chạm vào mở | Ai làm |
|---|---|---|---|---|---|
| D1_MON … D7_SUN | Firebase Console, 7 chiến dịch lặp hằng tuần | 19:00 giờ máy người nhận, mỗi thứ một tin | Mọi user đã cho phép thông báo | Màn hình chính | Team MKT, làm ngay |
| NEW_SET | Firebase Console, gửi một lần | 19:00 giờ máy, đúng ngày ra bộ mới; thay tin của ngày đó | Mọi user | Màn hình chính (hoặc bộ mới nếu dev thêm deep link) | Team MKT, khi có bộ mới thật |
| N1_1D, N2_3D, N3_7D | Nhắc tự động đang chạy (máy chủ) | Như hiện tại: +1, +3, +7 ngày từ lần mở cuối | User không mở app | Màn hình chính | Dev/backend thay chữ (nếu chữ nằm ở máy chủ thì không cần ra bản app) |
| A0_2H, A1_D1, A2_D2 | Noti local do app tự lên lịch | Theo mục 3.2 của plan | User mới | Tranh đang tô dở, không có thì tranh gợi ý | Dev, Giai đoạn 1 |

**Đặt tên trên Console** để đo từng tin: `AA_bc_<id>_v1` (vd `AA_bc_D1_MON_v1`), điền vào ô Notification name, và gắn cùng giá trị cho Analytics label. Mỗi ngôn ngữ là một biến thể ngôn ngữ trong cùng chiến dịch, chọn theo ngôn ngữ máy; máy dùng ngôn ngữ ngoài 13 thứ tiếng thì nhận bản tiếng Anh.

**Tiếng Ả Rập:** bản Ả Rập đã viết lại ý D3 (giữa tuần) và D7 (cuối tuần) cho đúng tuần làm việc ở Saudi, vốn bắt đầu từ Chủ nhật. Vẫn gửi đúng thứ như các ngôn ngữ khác.

---

## 2. Copy theo từng tin

### D1_MON — Broadcast hằng ngày (all user, 19:00 giờ máy)

- **Thời điểm:** Thứ Hai
- **Ý định:** Đầu tuần, chậm lại một chút. Thao tác đơn giản: chọn trang, chọn màu, xong. Không thúc ép.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | A slow minute for Monday | Pick a page, pick a color. That's it. 🎨 |
| Việt (`vi`) | Chậm lại một chút đầu tuần | Chọn một trang, chọn một màu. Vậy thôi 🎨 |
| Hindi (`hi`) | सोमवार है, ज़रा धीरे चलें | एक पन्ना चुनो, एक रंग चुनो। बस इतना ही 🎨 |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Segunda, um minutinho de calma | Escolhe uma página, escolhe uma cor. Só isso 🎨 |
| Pháp (`fr`) | Lundi, on ralentit un peu | Une page, une couleur. C'est tout. 🎨 |
| Đức (`de`) | Montag, ganz in Ruhe | Eine Seite, eine Farbe. Mehr braucht's nicht 🎨 |
| Tây Ban Nha (`es-ES`) | Un ratito con calma este lunes | Elige una página, elige un color. Y ya está. 🎨 |
| Tây Ban Nha (Mexico) (`es-MX`) | Un ratito de calma este lunes | Escoge una página, escoge un color. Y ya 🎨 |
| Ý (`it`) | Lunedì, con calma | Scegli una pagina, scegli un colore. Tutto qui 🎨 |
| Indonesia (`id`) | Senin, pelan-pelan aja | Pilih gambar, pilih warna. Sesimpel itu 🎨 |
| Ba Lan (`pl`) | Wolna chwila w poniedziałek | Wybierz obrazek, wybierz kolor. I tyle 🎨 |
| Nga (`ru`) | Понедельник без спешки | Выбери раскраску, выбери цвет. Вот и всё 🎨 |
| Ả Rập (`ar`) | دقيقة هادئة ليوم الاثنين | صفحة واحدة، لون واحد، وبس 🎨 |

### D2_TUE — Broadcast hằng ngày

- **Thời điểm:** Thứ Ba
- **Ý định:** Không cần kế hoạch hay áp lực; chỉ vài mảng màu buổi tối.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | No plan, no pressure | Just a few colors for tonight 🌙 |
| Việt (`vi`) | Không kế hoạch, không áp lực | Chỉ vài mảng màu cho tối nay 🌙 |
| Hindi (`hi`) | न कोई प्लान, न कोई दबाव | बस आज शाम के लिए थोड़े-से रंग 🌙 |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Sem plano, sem pressão | Só umas cores pra hoje à noite 🌙 |
| Pháp (`fr`) | Pas de plan, pas de pression | Juste quelques couleurs pour ce soir 🌙 |
| Đức (`de`) | Kein Plan, kein Druck | Nur ein paar Farben für heute Abend 🌙 |
| Tây Ban Nha (`es-ES`) | Sin planes, sin presión | Solo unos cuantos colores para esta noche 🌙 |
| Tây Ban Nha (Mexico) (`es-MX`) | Sin planes, sin presión | Solo unos cuantos colores para hoy en la noche 🌙 |
| Ý (`it`) | Niente piani, niente pressioni | Solo qualche colore per stasera 🌙 |
| Indonesia (`id`) | Tanpa rencana, tanpa tekanan | Cukup beberapa warna buat malam ini 🌙 |
| Ba Lan (`pl`) | Bez planu, bez presji | Po prostu trochę koloru na wieczór 🌙 |
| Nga (`ru`) | Без планов и без «надо» | Просто немного красок на вечер 🌙 |
| Ả Rập (`ar`) | بلا خطة، بلا ضغط | كم لون بسيط لهالليلة 🌙 |

### D3_WED — Broadcast hằng ngày

- **Thời điểm:** Thứ Tư
- **Ý định:** Giữa tuần; thêm chút màu vào một góc nhỏ của buổi tối.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | Midweek already? | Add a little color to your evening 🎨 |
| Việt (`vi`) | Đã giữa tuần rồi đó | Thêm chút màu cho buổi tối của bạn 🎨 |
| Hindi (`hi`) | आधा हफ़्ता बीत भी गया? | अपनी शाम में थोड़ा रंग भर लो 🎨 |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Já é quarta? | Um pouco de cor pra sua noite 🎨 |
| Pháp (`fr`) | Déjà mercredi ? | Un peu de couleur pour ta soirée 🎨 |
| Đức (`de`) | Schon Mittwoch? | Ein bisschen Farbe für deinen Abend 🎨 |
| Tây Ban Nha (`es-ES`) | ¿Ya estamos a miércoles? | Ponle un poco de color a tu tarde 🎨 |
| Tây Ban Nha (Mexico) (`es-MX`) | ¿Ya vamos a mitad de semana? | Dale un toque de color a tu noche 🎨 |
| Ý (`it`) | Già mercoledì? | Un tocco di colore per la tua serata 🎨 |
| Indonesia (`id`) | Nggak kerasa udah Rabu | Tambahin sedikit warna ke malammu 🎨 |
| Ba Lan (`pl`) | Już połowa tygodnia? | Pokoloruj sobie coś wieczorem 🎨 |
| Nga (`ru`) | Уже середина недели? | Добавь вечеру чуть-чуть красок 🎨 |
| Ả Rập (`ar`) | الأربعاء وصل بسرعة؟ | لمسة لون تحلّي مساءك 🎨 |

### D4_THU — Broadcast hằng ngày

- **Thời điểm:** Thứ Năm
- **Ý định:** Chất liệu cảm giác: nhạc nhẹ trong app + tô màu; vài phút yên tĩnh theo nhịp riêng. Không nói giảm stress.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | Soft music, a few colors | 10 quiet minutes at your own pace 🎧 |
| Việt (`vi`) | Nhạc nhẹ và vài mảng màu | 10 phút yên tĩnh, theo nhịp của bạn 🎧 |
| Hindi (`hi`) | हल्का संगीत, थोड़े-से रंग | 10 शांत मिनट, अपनी रफ़्तार से 🎧 |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Música suave e umas cores | 10 minutos tranquilos, no seu ritmo 🎧 |
| Pháp (`fr`) | Musique douce et couleurs | 10 minutes au calme, à ton rythme 🎧 |
| Đức (`de`) | Leise Musik, ein paar Farben | 10 ruhige Minuten in deinem Tempo 🎧 |
| Tây Ban Nha (`es-ES`) | Música suave y unos colores | 10 minutos tranquilos, a tu ritmo 🎧 |
| Tây Ban Nha (Mexico) (`es-MX`) | Música suave y unos colores | 10 minutos en calma, a tu ritmo 🎧 |
| Ý (`it`) | Musica soffusa, qualche colore | 10 minuti tranquilli, al tuo ritmo 🎧 |
| Indonesia (`id`) | Musik lembut, sedikit warna | 10 menit yang tenang, sesuai ritmemu 🎧 |
| Ba Lan (`pl`) | Łagodna muzyka, kilka kolorów | 10 spokojnych minut we własnym tempie 🎧 |
| Nga (`ru`) | Лёгкая музыка и пара красок | 10 тихих минут в своём темпе 🎧 |
| Ả Rập (`ar`) | موسيقى ناعمة وكم لون | 10 دقائق هادئة على راحتك 🎧 |

### D5_FRI — Broadcast hằng ngày

- **Thời điểm:** Thứ Sáu
- **Ý định:** Tối thứ Sáu nhẹ nhàng, không vội.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | Low-key Friday night | Your colors, your pace. No rush 🎨 |
| Việt (`vi`) | Tối thứ Sáu nhẹ nhàng | Màu của bạn, nhịp của bạn. Không cần vội 🎨 |
| Hindi (`hi`) | शुक्रवार की सुकून भरी रात | तुम्हारे रंग, तुम्हारी रफ़्तार। कोई जल्दी नहीं 🎨 |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Sexta à noite, de boa | Suas cores, seu ritmo. Sem pressa 🎨 |
| Pháp (`fr`) | Vendredi soir, en douceur | Tes couleurs, ton rythme. Rien ne presse 🎨 |
| Đức (`de`) | Gemütlicher Freitagabend | Deine Farben, dein Tempo. Ganz ohne Eile 🎨 |
| Tây Ban Nha (`es-ES`) | Viernes noche, en modo tranqui | Tus colores, tu ritmo. Sin prisa 🎨 |
| Tây Ban Nha (Mexico) (`es-MX`) | Una noche de viernes tranquila | Tus colores, tu ritmo. Sin prisas 🎨 |
| Ý (`it`) | Venerdì sera, senza impegni | I tuoi colori, i tuoi tempi. Nessuna fretta 🎨 |
| Indonesia (`id`) | Jumat malam yang santai | Warnamu, ritmemu. Nggak perlu buru-buru 🎨 |
| Ba Lan (`pl`) | Piątkowy wieczór na luzie | Twoje kolory, twoje tempo. Bez pośpiechu 🎨 |
| Nga (`ru`) | Пятничный вечер без суеты | Твои цвета, твой темп. Спешить некуда 🎨 |
| Ả Rập (`ar`) | مساء جمعة رايق | ألوانك، إيقاعك، وبلا عجلة 🎨 |

### D6_SAT — Broadcast hằng ngày

- **Thời điểm:** Thứ Bảy
- **Ý định:** Chủ đề cute (chủ đề được tô nhiều nhất): thú nhỏ, góc nhà ấm, đồ ngọt — có thật trong thư viện.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | Something cute to color 🐱 | Tiny animals, cozy rooms, sweet treats. |
| Việt (`vi`) | Có gì đó dễ thương để tô 🐱 | Thú nhỏ, góc nhà ấm, món ngọt xinh xinh. |
| Hindi (`hi`) | रंग भरने को कुछ प्यारा-सा 🐱 | नन्हे जानवर, घर के सुकून भरे कोने, मीठी चीज़ें। |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Algo fofo pra colorir 🐱 | Bichinhos, cantinhos aconchegantes e docinhos. |
| Pháp (`fr`) | Du mignon à colorier 🐱 | Petits animaux, intérieurs cosy, gourmandises. |
| Đức (`de`) | Was Niedliches zum Ausmalen 🐱 | Kleine Tiere, kuschelige Ecken, süße Naschereien. |
| Tây Ban Nha (`es-ES`) | Algo mono para colorear 🐱 | Animalitos, rincones acogedores y dulces. |
| Tây Ban Nha (Mexico) (`es-MX`) | Algo lindo para colorear 🐱 | Animalitos, rincones acogedores y postrecitos. |
| Ý (`it`) | Cose carine da colorare 🐱 | Animaletti, stanze accoglienti, dolcetti. |
| Indonesia (`id`) | Ada yang lucu buat diwarnai 🐱 | Hewan mungil, ruangan nyaman, camilan manis. |
| Ba Lan (`pl`) | Coś uroczego do kolorowania 🐱 | Małe zwierzaki, przytulne wnętrza, słodkości. |
| Nga (`ru`) | Раскрасим что-нибудь милое? 🐱 | Зверушки, уютные комнаты, сладости. |
| Ả Rập (`ar`) | شي لطيف للتلوين 🐱 | حيوانات صغيرة، زوايا دافئة، وحلويات. |

### D7_SUN — Broadcast hằng ngày

- **Thời điểm:** Chủ nhật
- **Ý định:** Chủ nhật chậm rãi; tô một trang trong lúc tuần khép lại.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | Sunday, slow mode | Color a page as the week winds down ☕ |
| Việt (`vi`) | Chủ nhật, chế độ chậm | Tô một trang trong lúc tuần dần khép lại ☕ |
| Hindi (`hi`) | रविवार है, सब धीमे-धीमे | हफ़्ते की ढलती शाम, एक पन्ने में रंग भर लो ☕ |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Domingo devagarzinho | Colore uma página com a semana chegando ao fim ☕ |
| Pháp (`fr`) | Un dimanche au ralenti | Une page à colorier pour clore la semaine ☕ |
| Đức (`de`) | Sonntag: einen Gang runter | Eine Seite ausmalen, während die Woche ausklingt ☕ |
| Tây Ban Nha (`es-ES`) | Un domingo sin reloj | Colorea una página mientras se despide la semana ☕ |
| Tây Ban Nha (Mexico) (`es-MX`) | Domingo a paso lento | Colorea una página mientras la semana se despide ☕ |
| Ý (`it`) | Domenica a ritmo lento | Una pagina, mentre la settimana si chiude ☕ |
| Indonesia (`id`) | Minggu, mode santai | Warnai satu gambar sebelum minggu berganti ☕ |
| Ba Lan (`pl`) | Leniwa niedziela | Pokoloruj obrazek, gdy tydzień powoli się kończy ☕ |
| Nga (`ru`) | Неспешное воскресенье | Раскрась картинку, пока неделя подходит к концу ☕ |
| Ả Rập (`ar`) | الأحد، على مهل | صفحة تلوين مع فنجان قهوتك ☕ |

### NEW_SET — Broadcast khi có bộ tranh mới THẬT (thay tin của ngày đó)

- **Thời điểm:** Ngày ra bộ mới
- **Ý định:** Báo có bộ tranh mới; {collection} là placeholder tên bộ, giữ nguyên ký hiệu {collection}. Mời xem lúc nào rảnh, không gấp.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | New pages: {collection} | Take a look whenever you like 🎨 |
| Việt (`vi`) | Bộ tranh mới: {collection} | Ghé xem lúc nào bạn rảnh nhé 🎨 |
| Hindi (`hi`) | नए पन्ने: {collection} | जब मन करे, एक नज़र डाल लेना 🎨 |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Páginas novas: {collection} | Dá uma olhada quando quiser 🎨 |
| Pháp (`fr`) | Nouvelles pages : {collection} | Jette un œil quand ça te dit 🎨 |
| Đức (`de`) | Neue Seiten: {collection} | Schau einfach rein, wann du magst 🎨 |
| Tây Ban Nha (`es-ES`) | Nuevas páginas: {collection} | Échales un vistazo cuando te apetezca 🎨 |
| Tây Ban Nha (Mexico) (`es-MX`) | Páginas nuevas: {collection} | Échales un ojo cuando tengas un rato 🎨 |
| Ý (`it`) | Nuove pagine: {collection} | Dai un'occhiata quando ti va 🎨 |
| Indonesia (`id`) | Gambar baru: {collection} | Intip aja kapan pun kamu sempat 🎨 |
| Ba Lan (`pl`) | Nowe obrazki: {collection} | Zajrzyj, kiedy tylko masz ochotę 🎨 |
| Nga (`ru`) | Новые раскраски: {collection} | Загляни, когда будет время 🎨 |
| Ả Rập (`ar`) | صفحات جديدة: {collection} | متاحة لك وقت ما يناسبك 🎨 |

### N1_1D — Nhắc tự động N1 (không mở app 1 ngày) — VIẾT LẠI

- **Thời điểm:** +1 ngày từ lần mở cuối, đúng khung giờ mở cuối
- **Ý định:** Mời nhẹ quay lại, KHÔNG nhắc chuyện vắng mặt, KHÔNG hứa 'trang của bạn' (chạm vào mở Màn hình chính).

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | A few colors today? 🎨 | There's always a page ready for you. |
| Việt (`vi`) | Tô vài màu hôm nay không? 🎨 | Luôn có một trang sẵn sàng cho bạn. |
| Hindi (`hi`) | आज थोड़े रंग हो जाएँ? 🎨 | एक पन्ना हमेशा तुम्हारे लिए तैयार है। |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Colorir um pouquinho hoje? 🎨 | Sempre tem uma página pronta pra você. |
| Pháp (`fr`) | Envie de colorier un peu ? 🎨 | Il y a toujours une page prête pour toi. |
| Đức (`de`) | Heute ein paar Farben? 🎨 | Eine passende Seite gibt's immer. |
| Tây Ban Nha (`es-ES`) | ¿Te apetece colorear un rato? 🎨 | Siempre hay una página lista para ti. |
| Tây Ban Nha (Mexico) (`es-MX`) | ¿Coloreamos un rato hoy? 🎨 | Siempre hay una página lista para ti. |
| Ý (`it`) | Un po' di colore, oggi? 🎨 | C'è sempre una pagina pronta per te. |
| Indonesia (`id`) | Sedikit warna hari ini? 🎨 | Selalu ada gambar yang siap kamu warnai. |
| Ba Lan (`pl`) | Kilka kolorów na dziś? 🎨 | Zawsze znajdzie się obrazek dla ciebie. |
| Nga (`ru`) | Немного красок сегодня? 🎨 | Здесь всегда найдётся раскраска для тебя. |
| Ả Rập (`ar`) | شوية ألوان اليوم؟ 🎨 | دايمًا فيه صفحة جاهزة لك. |

### N2_3D — Nhắc tự động N2 (không mở app 3 ngày) — VIẾT LẠI

- **Thời điểm:** +3 ngày
- **Ý định:** Không phán xét việc vắng mặt: không cần 'bắt kịp' gì cả, mở ra và tô.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | A quiet page, if you want 🌷 | No catching up needed. Just open and color. |
| Việt (`vi`) | Một trang yên tĩnh cho bạn 🌷 | Không cần bắt kịp gì cả. Mở ra và tô thôi. |
| Hindi (`hi`) | एक शांत पन्ना, अगर मन हो 🌷 | कोई हिसाब-किताब नहीं। बस खोलो और रंग भरो। |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Uma página calma, se quiser 🌷 | Nada pra pôr em dia. É só abrir e colorir. |
| Pháp (`fr`) | Une page au calme, si tu veux 🌷 | Rien à rattraper : tu ouvres, tu colories. |
| Đức (`de`) | Lust auf eine ruhige Seite? 🌷 | Nichts nachzuholen. Einfach öffnen und malen. |
| Tây Ban Nha (`es-ES`) | Una página tranquila para ti 🌷 | No hace falta ponerse al día. Abre y a colorear. |
| Tây Ban Nha (Mexico) (`es-MX`) | ¿Se te antoja una página? 🌷 | No hay nada pendiente. Nomás abre y colorea. |
| Ý (`it`) | Una pagina calma, se ti va 🌷 | Niente da recuperare. Apri e colora. |
| Indonesia (`id`) | Gambar santai, kalau mau 🌷 | Nggak perlu ngejar apa-apa. Buka, terus warnai. |
| Ba Lan (`pl`) | Coś spokojnego, jeśli chcesz 🌷 | Nie trzeba niczego nadrabiać. Otwórz i koloruj. |
| Nga (`ru`) | Раскраска под настроение 🌷 | Навёрстывать ничего не нужно. Просто раскрашивай. |
| Ả Rập (`ar`) | صفحة هادئة، متى ما ناسبك 🌷 | ما فاتك شي. صفحة وألوان، وبس. |

### N3_7D — Nhắc tự động N3 (không mở app 7 ngày, lần nhắc cuối) — VIẾT LẠI

- **Thời điểm:** +7 ngày
- **Ý định:** Lời nhắn cuối, nhẹ nhàng, để ngỏ: khi nào sẵn sàng thì màu vẫn ở đây. Không níu kéo, không ẩn dụ tình cảm.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | Whenever you're ready 🎨 | Your colors will be here. No pressure. |
| Việt (`vi`) | Khi nào bạn sẵn sàng 🎨 | Màu sắc vẫn ở đây. Không áp lực gì đâu. |
| Hindi (`hi`) | जब भी फ़ुरसत मिले 🎨 | रंग यहीं मिलेंगे। कोई दबाव नहीं। |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Quando der um tempo 🎨 | As cores continuam aqui. Sem pressão. |
| Pháp (`fr`) | Quand tu auras un moment 🎨 | Les couleurs restent là. Sans pression. |
| Đức (`de`) | Wann immer du magst 🎨 | Die Farben laufen dir nicht weg. Ganz ohne Druck. |
| Tây Ban Nha (`es-ES`) | Para cuando te venga bien 🎨 | Tus colores seguirán aquí. Sin presión. |
| Tây Ban Nha (Mexico) (`es-MX`) | Cuando tú quieras 🎨 | Aquí van a estar tus colores. Sin presión. |
| Ý (`it`) | Quando hai un attimo 🎨 | I colori restano qui. Nessuna pressione. |
| Indonesia (`id`) | Kapan pun kamu siap 🎨 | Warnanya tetap ada di sini. Santai aja. |
| Ba Lan (`pl`) | Kiedy znajdziesz chwilę 🎨 | Kolory nie uciekną. Bez presji. |
| Nga (`ru`) | Когда захочется 🎨 | Краски никуда не денутся. Всё в твоём темпе. |
| Ả Rập (`ar`) | متى ما سمح وقتك 🎨 | ألوانك هنا دايمًا. بلا أي ضغط. |

### A0_2H — Nhắc local A0 (cần dev): +2h sau khi rời app ở ngày cài

- **Thời điểm:** Ngày cài, +2h
- **Ý định:** Có một trang đang chờ (chạm mở tranh dở hoặc tranh gợi ý); vài phút là đủ, quay lại lúc nào cũng được. Câu phải đúng cả với người chưa tô.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | A page is waiting 🎨 | A few minutes is enough. Come back anytime. |
| Việt (`vi`) | Một trang màu đang chờ 🎨 | Vài phút là đủ. Quay lại lúc nào cũng được. |
| Hindi (`hi`) | एक पन्ना इंतज़ार में है 🎨 | कुछ मिनट काफ़ी हैं। जब चाहो, लौट आना। |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Uma página te esperando 🎨 | Uns minutinhos já bastam. Volta quando quiser. |
| Pháp (`fr`) | Une page t'attend 🎨 | Quelques minutes suffisent. Reviens quand tu veux. |
| Đức (`de`) | Eine Seite wartet auf dich 🎨 | Ein paar Minuten genügen. Schau jederzeit rein. |
| Tây Ban Nha (`es-ES`) | Una página te está esperando 🎨 | Con unos minutos basta. Vuelve cuando quieras. |
| Tây Ban Nha (Mexico) (`es-MX`) | Una página te espera 🎨 | Con unos minutitos basta. Regresa cuando gustes. |
| Ý (`it`) | Una pagina ti aspetta 🎨 | Bastano pochi minuti. Torna quando vuoi. |
| Indonesia (`id`) | Ada gambar yang nunggu kamu 🎨 | Beberapa menit udah cukup. Balik kapan aja. |
| Ba Lan (`pl`) | Czeka na ciebie obrazek 🎨 | Wystarczy kilka minut. Wpadnij, kiedy chcesz. |
| Nga (`ru`) | Раскраска ждёт тебя 🎨 | Пары минут достаточно. Возвращайся когда угодно. |
| Ả Rập (`ar`) | صفحة بانتظارك 🎨 | دقائق قليلة تكفي، وفي أي وقت. |

### A1_D1 — Nhắc local A1 (cần dev): trong cửa sổ D1, thay N1 cho user mới

- **Thời điểm:** Ngày D1
- **Ý định:** Giờ nghỉ tô màu của hôm nay: nhạc nhẹ, tranh dễ tô, không có luật lệ.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | Today's color break 🎨 | Soft music, easy pages, no rules. |
| Việt (`vi`) | Giờ nghỉ tô màu hôm nay 🎨 | Nhạc nhẹ, tranh dễ tô, không luật lệ gì cả. |
| Hindi (`hi`) | आज का रंगों वाला ब्रेक 🎨 | हल्का संगीत, आसान पन्ने, कोई नियम नहीं। |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Sua pausa colorida de hoje 🎨 | Música suave, páginas fáceis, sem regras. |
| Pháp (`fr`) | Ta pause coloriage du jour 🎨 | Musique douce, pages faciles, aucune règle. |
| Đức (`de`) | Kleine Farbpause für heute 🎨 | Leise Musik, einfache Seiten, keine Regeln. |
| Tây Ban Nha (`es-ES`) | Un respiro de color para hoy 🎨 | Música suave, dibujos sencillos, sin reglas. |
| Tây Ban Nha (Mexico) (`es-MX`) | Una pausa de color para hoy 🎨 | Música suave, dibujos sencillos y cero reglas. |
| Ý (`it`) | La pausa colore di oggi 🎨 | Musica soffusa, pagine semplici, nessuna regola. |
| Indonesia (`id`) | Jeda mewarnai hari ini 🎨 | Musik lembut, gambar gampang, tanpa aturan. |
| Ba Lan (`pl`) | Dziś przerwa na kolorowanie 🎨 | Spokojna muzyka, łatwe obrazki, zero zasad. |
| Nga (`ru`) | Перерыв на раскраску 🎨 | Лёгкая музыка, простые картинки, никаких правил. |
| Ả Rập (`ar`) | استراحة تلوين لليوم 🎨 | موسيقى هادئة، صفحات سهلة، وبلا قواعد. |

### A2_D2 — Nhắc local A2 (cần dev, giai đoạn sau): +44–46h

- **Thời điểm:** Ngày D2
- **Ý định:** Còn nhiều trang chưa mở: thú dễ thương, khung cảnh ấm áp và hơn nữa.

| Ngôn ngữ | Tiêu đề | Nội dung |
|---|---|---|
| Anh (`en`) | Haven't seen these yet? 🌿 | Cute animals, cozy scenes and more to color. |
| Việt (`vi`) | Những trang bạn chưa mở 🌿 | Thú dễ thương, khung cảnh ấm áp và hơn nữa. |
| Hindi (`hi`) | इन पर नज़र पड़ी? 🌿 | प्यारे जानवर, सुकून भरे नज़ारे और भी बहुत कुछ। |
| Bồ Đào Nha (Brazil) (`pt-BR`) | Ainda não viu essas? 🌿 | Bichinhos fofos, cenas aconchegantes e muito mais. |
| Pháp (`fr`) | Plein de pages à découvrir 🌿 | Animaux mignons, scènes cosy et bien plus encore. |
| Đức (`de`) | Schon gesehen? 🌿 | Süße Tiere, gemütliche Szenen und vieles mehr. |
| Tây Ban Nha (`es-ES`) | Páginas que aún no has visto 🌿 | Animales monos, escenas acogedoras y mucho más. |
| Tây Ban Nha (Mexico) (`es-MX`) | ¿Ya viste estas páginas? 🌿 | Animalitos, escenas acogedoras y más por colorear. |
| Ý (`it`) | Pagine ancora da scoprire 🌿 | Animali teneri, scene accoglienti e tanto altro. |
| Indonesia (`id`) | Belum lihat yang ini? 🌿 | Hewan lucu, suasana hangat, dan masih banyak lagi. |
| Ba Lan (`pl`) | Tych jeszcze nie znasz? 🌿 | Urocze zwierzaki, przytulne scenki i nie tylko. |
| Nga (`ru`) | Посмотри, что ещё есть 🌿 | Милые зверушки, уютные уголки и многое другое. |
| Ả Rập (`ar`) | صفحات ما انفتحت بعد 🌿 | حيوانات لطيفة، مشاهد دافئة، والمزيد للتلوين. |

---

## 3. Xưng hô đã chọn theo ngôn ngữ

| Ngôn ngữ | Lựa chọn |
|---|---|
| Anh | "you", câu ngắn, không xưng tên app |
| Việt | "bạn", giọng nhẹ, bỏ tiếng lóng tuổi teen của bản cũ ("tui", "rùi", "méc") |
| Hindi | Xưng "tum" (mệnh lệnh -o/-lo/-na), khớp với cách app đang xưng ở bản Hindi và là cách thân mật tự nhiên của app lifestyle cho người lớn. D1 dùng 'चलें' (ngôi "chúng ta", ý rủ rê) nên không trái với cách xưng "tum". Mọi câu dùng mệnh lệnh, danh từ hoặc chủ ngữ là vật ('रंग मिलेंगे', 'नज़र पड़ी') nên không lộ giới tính người dùng. Động từ tô màu thống nhất một từ là 'रंग भरना' trong cả 14 noti. |
| Bồ Đào Nha (Brazil) | Dùng "você" thân mật kiểu Brazil, mệnh lệnh khẩu ngữ (escolhe, colore, volta, dá) và "pra", giống cách bản pt hiện tại của app đang nói ("Clica aí", "Volta aqui", "Abre o app"). Cả 14 noti giữ nhất quán. Không có chỗ nào lộ giới: các câu đều dùng mệnh lệnh, "se quiser" hoặc danh từ, không có tính từ/phân từ chỉ người dùng. |
| Pháp | Dùng "tu" xuyên suốt 14 noti, khớp bản Pháp hiện tại của app ("tu nous manques") và chuẩn thân mật của app consumer lifestyle ở Pháp. D1 dùng "on" (ngôi chung, không lộ giới). Không có tính từ hay phân từ nào hợp giống theo người dùng: "prête" ở N1 hợp giống với "page". Khoảng trắng trước ? và : là U+00A0 theo chuẩn chính tả Pháp. |
| Đức | Xưng 'du' (duzen) xuyên suốt 14 noti, đây là chuẩn của app consumer/lifestyle ở Đức và cũng là cách app đang xưng hô ('Deine Seite wartet auf dich'). Ngôi 2 tiếng Đức không biến theo giới nên không phải xử lý trung lập giới. Tôi đã kiểm cả 14 noti: không noti nào dùng 'Sie', các từ dein/deinen/dich nhất quán. |
| Tây Ban Nha | Xưng 'tú' (tuteo) nhất quán cả 14 noti, khớp cách app đang xưng ('Tu dibujo te está esperando') và là chuẩn của app lifestyle ở Tây Ban Nha. Không câu nào lộ giới người dùng: tính từ chỉ hoà hợp với danh từ ('página lista', 'minutos tranquilos'); dùng cấu trúc vô nhân xưng ('No hace falta ponerse al día'); thay 'listo/a' bằng 'cuando te venga bien'. |
| Tây Ban Nha (Mexico) | Tú (tuteo informal kiểu Mexico, không dùng vos hay usted). Sheet \"Nhắc quay lại 13 ngôn ngữ\" cho thấy app hiện đã xưng tú ở bản es-MX (\"te extraña\", \"quieras volver\"), và đây là cách xưng tự nhiên của một app lifestyle cho người lớn. Cả 14 noti đều giữ tú. Đã kiểm lại: không câu nào lẫn usted. |
| Ý | "tu" thân mật, nhất quán cả 14 noti (đã đối chiếu: bản Ý cũ trong sheet "Nhắc quay lại 13 ngôn ngữ" cũng xưng tu, ví dụ "ti aspetta", "Torna"). Không dùng tính từ hay phân từ biến giới chỉ người dùng; "pronta" trong N1 hợp giống với "pagina", không lộ giới. |
| Indonesia | Dùng "kamu" / "-mu" thống nhất cho cả 14 noti, giọng bán-thân mật (nggak, aja, buat, udah), không dùng tiếng lóng tuổi teen nặng. Khớp với cách app đang xưng hô ở Indonesia trong sheet 13 ngôn ngữ ("kamu", "Gambarmu"). Chỉ lấy xưng hô từ sheet đó, không lấy giọng cũ ("kangen sama kamu", "balikan", "heartbreak" là giọng níu kéo, ẩn dụ chia tay, đã bị loại). Tiếng Indonesia không biến cách theo giới nên không có rủi ro lộ giới. |
| Ba Lan | Xưng "ty" thân mật, viết thường (ciebie/twoje), nhất quán cả 14 noti, khớp với bản cũ của app (cũng dùng ty). Không dùng động từ quá khứ ngôi 2 và tính từ hợp giống (gotowy/gotowa, zostawiłeś) để không lộ giới tính. Mệnh lệnh (Wybierz, Pokoloruj, Zajrzyj, Wpadnij, Otwórz) và động từ hiện tại (znasz, chcesz, zechcesz) đều không biến theo giới. |
| Nga | Gọi user là "ты" (thân mật, như bản ru cũ của app và chuẩn app consumer ở Nga), giữ nhất quán cả 14 noti. Toàn bộ dùng câu mệnh lệnh, câu vô nhân xưng, danh từ hoặc ngôi "мы" rủ rê (раскрасим); không có động từ quá khứ hay tính từ ngắn biến đổi theo giới (бросил/готов/видел), nên trung lập giới. Dùng chữ ё nhất quán (всё, ещё, ждёт, своём, лёгкая, найдётся). |
| Ả Rập | Tránh hẳn động từ ngôi thứ hai, vì loại động từ này lộ giới tính trong tiếng Ả Rập. Chỉ dùng hậu tố sở hữu -ك (viết không dấu nguyên âm nên đọc được cho cả nam lẫn nữ), đi cùng danh từ, thể bị động và động từ ngôi thứ ba. Giọng Vùng Vịnh nhẹ (وبس، شي، كم، دايمًا، هال-) pha MSA để người Saudi đọc thấy tự nhiên. Xưng hô nhất quán ở cả 14 noti và không cần dùng dạng giống cái mà app đang dùng. Các tính từ giống cái như جاهزة/متاحة chỉ hợp giống với danh từ صفحة/صفحات, không phải với người dùng. |

---

## 4. Đo từ lúc bật

- **Từng tin:** tỉ lệ mở và vuốt bỏ trên Firebase Console theo `AA_bc_<id>_v1`. Mốc so là nhắc không tên trên Android tháng 9/2026: chạm 1,10%, vuốt bỏ 31,4% (`products/AA/Raw Data/GA4/adhoc/ga4_notification_daily_AA_2026-05-14_2026-10-01.csv`).
- **D1 user mới:** so 4 tuần từ ngày bật với 4 tuần trước, tách nền tảng × loại máy × nhóm nước, như mục 5 của plan. Thay đổi dưới khoảng 2 điểm thì không quy được cho noti.
- **Sau 4 tuần:** tin nào có tỉ lệ mở thấp nhất trong 7 tin thì viết lại góc thông điệp. Mỗi bản viết lại tăng số phiên bản (`_v2`) để so được.

## 5. Câu hỏi mở

1. Chữ của N1/N2/N3 đang nằm ở máy chủ hay trong app? Nếu nằm trong app, bản thay chữ phải đi theo bản phát hành.
2. Console của artasy-68fd4 đã bật gửi theo giờ máy người nhận cho chiến dịch lặp hằng tuần chưa?
3. Lịch ra bộ tranh mới của team nội dung thế nào? Tin NEW_SET chỉ gửi khi có bộ mới thật.
