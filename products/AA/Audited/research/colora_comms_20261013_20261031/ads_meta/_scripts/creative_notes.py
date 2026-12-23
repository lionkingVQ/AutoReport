#!/usr/bin/env python3
"""Ghi chú tay về từng VIDEO DUY NHẤT (theo sha16 của file mp4) — dựa trên bảng khung hình đã MỞ XEM (T1) + lời thoại whisper + OCR.
Trích dẫn nguyên văn bằng tiếng gốc; mô tả bằng tiếng Việt có dấu. Lời thoại tiếng không phải Anh do whisper nhận dạng nên có lỗi chính tả
(đã đối chiếu phụ đề trên khung hình cho các câu chủ chốt).
"""

BODY_COMMON_VI = (
    "Thân chung ~40 giây: quay màn hình app trên iPad + Apple Pencil (trang tô hũ mật ong + gấu ngủ, gói 'Cozy Shops'), "
    "bảng 'Palettes' của cộng đồng, bút/ marker cồn thật; lời đọc + phụ đề từng chữ nhấn màu tím; kết bằng thẻ trang getcolora.com "
    "(logo colora, nút App Store, ô email 'Notify Me')."
)

QUOTES_BODY_EN = [
    "I know, a screen isn't paper. So we made the colors act like your markers.",
    "More than 15,000 palettes made by other colorists.",
    "A new page every day by a real artist. Never AI.",
    "No layers, no complicated menus, nothing to set up.",
    "Your page is already waiting.",
]

CN = {
    # ---------------- EN: ba hook trên cùng một thân ----------------
    "0dadff7e7c943a67": dict(
        label="EN-A", lang="en", family="A",
        hook_quote="Ever been scared to ruin a page you love? So we made a place where you can color it. Again and again.",
        hook_vi=("0–2 s: cảnh từ trên xuống một trang tô in sẵn (hũ mật ong + gấu ngủ) trên nền hồng, marker cồn lơ lửng, phụ đề "
                 "'EVER BEEN SCARED TO / RUIN A PAGE YOU LOVE'; 2–3 s: iPad trượt vào phủ lên trang giấy, phụ đề 'SO / WHERE YOU CAN COLOR IT'."),
        audio="giọng đọc + phụ đề",
        claims=["15,000+ palettes", "Never AI", "real artist", "alcohol markers"],
    ),
    "5d471de60a97cf2f": dict(
        label="EN-B", lang="en", family="B",
        hook_quote="What if you could color anywhere? No book, no markers, no table, just your pages and your colors.",
        hook_vi=("0–3 s: tay cầm Apple Pencil trên màn hình chủ iPad (hình nền sa mạc) rồi mở trang tô; phụ đề 'WHAT IF / YOU COULD COLOR ANYWHERE'; "
                 "3–7 s: tô trên iPad rồi trên iPhone ('NO BOOKS, NO MARKERS / NO TABLE / JUST YOUR PAGES / AND YOUR COLORS')."),
        audio="giọng đọc + phụ đề",
        claims=["15,000+ palettes", "Never AI", "real artist", "alcohol markers"],
    ),
    "749866dd1440e99f": dict(
        label="EN-C", lang="en", family="C",
        hook_quote="Practice copy number seven, eight, and still too scared to touch the real one. So we made a place where you can color it again and again.",
        hook_vi=("0–5 s: trang tô in sẵn trên nền hồng với các cục giấy vo tròn rơi xuống; phụ đề 'PRACTICE COPY / N. 7 / 8... / AND STILL TOO / "
                 "SCARED TO TOUCH THE REAL ONE'; 5–7 s: iPad trượt vào, phụ đề 'SO WE MADE A PLACE WHERE YOU CAN' / 'AGAIN AND AGAIN'."),
        audio="giọng đọc + phụ đề",
        claims=["15,000+ palettes", "Never AI", "real artist", "alcohol markers"],
    ),
    # ---------------- EN: lô 9 creative mới (đồng loạt 30/10) ----------------
    "79da3b79a418cbb9": dict(
        label="EN-N1 'Made for marker colorists'", lang="en", family="N",
        hook_quote="Alcohol marker colorist? Then most coloring apps let you down. Too flat... or way too complicated.",
        hook_vi=("0–3 s: quay màn hình app trên iPad (hũ mật ong + gấu) kèm khung chữ trắng xếp dần: 'Alcohol marker colorist?' → 'Then most coloring apps let you down.' → "
                 "'Too flat... or way too complicated.' → 'Here: tap a palette, color. That's it.' → 'It layers and blends like real markers.' → 'Your page is waiting.'"),
        audio="chỉ có nhạc, KHÔNG có lời đọc (whisper trả 'Music'); thông điệp hoàn toàn bằng chữ trên màn hình",
        claims=["alcohol marker niche", "tap a palette"],
    ),
    "3d6533beb747ac67": dict(
        label="EN-N2 'Be inspired by their colors'", lang="en", family="N",
        hook_quote="Ever saved someone's finished page just to be inspired by their colors?",
        hook_vi=("0–3 s: iPad đặt trên bàn phím, khung chữ trắng 'Ever saved someone's finished page... just to be inspired by their colors?' phủ lên màn hình app "
                 "(trang chủ 'colora' với kệ sách tô, rồi bảng 'Markers'/'Palettes')."),
        audio="giọng đọc + phụ đề",
        claims=["thousands of palettes", "palettes with the creator's name"],
    ),
    "f027d3a3aed722ff": dict(
        label="EN-N3 'Your quiet hour to color'", lang="en", family="N",
        hook_quote="The best hour to color? Before anyone else is up.",
        hook_vi=("0–3 s: tay cầm iPad trên chăn/ghế, khung chữ 'The best hour to color? / Before anyone else is up.'; "
                 "3–5 s phụ đề 'COFFEE' / 'A BLANKET' / 'COZY PAGE'."),
        audio="giọng đọc + phụ đề",
        claims=["real artist", "new page every day"],
    ),
    "cfa4ba1c5352990a": dict(
        label="EN-N4 'Color tonight, don't scroll'", lang="en", family="N",
        hook_quote="Remember when quiet evenings meant coloring... not scrolling?",
        hook_vi=("0–3 s: iPad trong phòng tối, trang tô mèo ngủ trên chồng chăn (bút xanh ngọc, KHÁC cảnh gấu-mật ong của các video còn lại), "
                 "khung chữ 'Remember when quiet evenings meant coloring... not scrolling?'."),
        audio="giọng đọc + phụ đề",
        claims=["real artist", "alcohol markers"],
    ),
    "43c765f09564da95": dict(
        label="EN-N5 'Just coloring. Nothing to learn.'", lang="en", family="N",
        hook_quote="Not a game. Not a complicated art app. Just... coloring.",
        hook_vi=("0–3 s: cận cảnh tay cầm Apple Pencil trên trang gấu-mật ong, khung chữ 'Not a game. / Not a complicated art app. / Just... coloring.'."),
        audio="giọng đọc + phụ đề",
        claims=["real artist", "alcohol markers", "no settings"],
    ),
    "b5e837c617302ef8": dict(
        label="EN-N6 'Borrow another colorist's eye'", lang="en", family="N",
        hook_quote="Every colorist owns a hundred markers... and always uses the same ones.",
        hook_vi=("0–3 s: bó marker nhiều màu trước màn hình iPad, khung chữ 'Every colorist owns / a hundred markers... / and always uses the same / ones.'; "
                 "6–9 s bảng 'Markers' rồi 'SO WE PLAY IT SAFE'."),
        audio="giọng đọc + phụ đề",
        claims=["thousands of palettes", "palettes with the creator's name"],
    ),
    "dd7a4e0ac6a377ca": dict(
        label="EN-N7 'Not one page wasted'", lang="en", family="N",
        hook_quote="One wrong color... and the page you loved is gone.",
        hook_vi=("0–5 s: trang tô in sẵn trên nền hồng + cục giấy vo tròn (cùng bối cảnh hook EN-C), khung chữ 'One wrong color... / and the page you loved / is gone.'; "
                 "phụ đề 'MARKERS DON'T ERASE' → 'HERE / THAT CAN'T HAPPEN'."),
        audio="giọng đọc + phụ đề",
        claims=["undo", "alcohol markers"],
    ),
    "4071e366858c8ab2": dict(
        label="EN-N8 'Too dark? Go back'", lang="en", family="N",
        hook_quote="You can always go darker. Never lighter.",
        hook_vi=("0–3 s: cận cảnh trang tô gấu rồi iPad có bàn phím, khung chữ 'You can always go darker. / Never lighter.'; 3–7 s: trang in sẵn + giấy vo tròn "
                 "('ONE LAYER TOO MANY / YOU LOVE IS RUINED') rồi 'HERE ... YOU CAN GO BACK'."),
        audio="giọng đọc + phụ đề",
        claims=["undo", "alcohol markers", "thousands of palettes"],
    ),
    "29cb2037248f24bb": dict(
        label="EN-N9 'Finally, coloring without stress' (POV)", lang="en", family="N",
        hook_quote="POV: I finally found a coloring app that doesn't stress me out.",
        hook_vi=("0–3 s: iPad + bàn phím, khung chữ 'POV: I finally found a coloring app that / doesn't stress me out'; giọng kể ngôi thứ nhất kiểu creator; "
                 "3–11 s cảnh tô trên iPad/iPhone ('Some felt like games for kids / Others had so many settings')."),
        audio="giọng kể ngôi thứ nhất + phụ đề (đây là bản dài 50 s duy nhất của lô 30/10)",
        claims=["thousands of palettes", "no layers/menus"],
    ),
    # ---------------- Bản địa hoá (cùng cảnh quay, lồng tiếng + phụ đề theo ngôn ngữ) ----------------
    "ad0d15e9eaf7e9d6": dict(label="DE-B", lang="de", family="B", hook_quote="Was wäre, wenn du überall ausmalen könntest? Ohne Malbuch, ohne Stifte, ohne Tisch.",
                             hook_vi="Bản tiếng Đức của hook EN-B (phụ đề 'WAS WÄRE, / WENN DU ÜBERALL AUSMALEN KÖNNTEST / OHNE MALBUCH, OHNE STIFTE'); thẻ cuối chỉ thấy nút App Store.",
                             audio="lồng tiếng Đức + phụ đề", claims=["15.000 Farbpaletten", "Niemals von KI"]),
    "38551ac37a188731": dict(label="DE-A", lang="de", family="A", hook_quote="Angst, eine Seite zu ruinieren, die du liebst? Wir haben einen Ort geschaffen, an dem du sie ausmalen kannst.",
                             hook_vi="Bản tiếng Đức của hook EN-A (phụ đề 'ANGST, EINE SEITE ZU RUINIEREN, / DIE DU LIEBST'); thẻ cuối chỉ thấy nút App Store.",
                             audio="lồng tiếng Đức + phụ đề", claims=["15.000 Farbpaletten", "Niemals von KI"]),
    "82c70ce7eb657e2f": dict(label="FR-B", lang="fr", family="B", hook_quote="Et si vous pouviez colorier partout ? Sans livre, sans feutre, sans table.",
                             hook_vi="Bản tiếng Pháp của hook EN-B (phụ đề 'ET SI VOUS POUVIEZ / COLORIER PARTOUT / SANS LIVRE, SANS FEUTRES').",
                             audio="lồng tiếng Pháp + phụ đề", claims=["15 000 palettes", "Jamais une IA"]),
    "3dcade315eeaef72": dict(label="FR-A", lang="fr", family="A", hook_quote="peur de gâcher une page que vous adorez? On a créé un endroit où la colorier. Encore et encore!",
                             hook_vi="Bản tiếng Pháp của hook EN-A (phụ đề 'PEUR DE GÂCHER UNE PAGE...').",
                             audio="lồng tiếng Pháp + phụ đề", claims=["15 000 palettes", "Jamais une IA"]),
    "7df7b21c60b887d4": dict(label="ES-B", lang="es", family="B", hook_quote="¿Colorear donde quieras? Sin libro, sin rotuladores, sin mesa.",
                             hook_vi="Bản tiếng Tây Ban Nha của hook EN-B (phụ đề '¿COLOREAR DONDE QUIERAS / SIN LIBRO, SIN ROTULADORES').",
                             audio="lồng tiếng Tây Ban Nha + phụ đề", claims=["15.000 paletas", "Nunca una IA"]),
    "31d39551cb2a8673": dict(label="ES-A", lang="es", family="A", hook_quote="¿Miedo a estropear esa página que adoras? Creamos un rincón donde pintarla una y otra vez.",
                             hook_vi="Bản tiếng Tây Ban Nha của hook EN-A (phụ đề '¿MIEDO A ESTROPEAR ESA PÁGINA QUE ADORAS?').",
                             audio="lồng tiếng Tây Ban Nha + phụ đề", claims=["15.000 paletas", "Nunca una IA"]),
    "0cab01f879bab0da": dict(label="NL-B", lang="nl", family="B", hook_quote="Wat als je overal kon kleuren? Geen boek, geen markers, geen tafel.",
                             hook_vi="Bản tiếng Hà Lan của hook EN-B (phụ đề 'WAT ALS JE OVERAL KON KLEUREN / GEEN TAFEL').",
                             audio="lồng tiếng Hà Lan + phụ đề", claims=["15.000 paletten", "Nooit door AI"]),
    "ee71f0fd4e083666": dict(label="NL-A", lang="nl", family="A", hook_quote="Ook bang dat je een mooie pagina verpest? Dus maakten we een plek waar je kunt kleuren. Steeds opnieuw!",
                             hook_vi="Bản tiếng Hà Lan của hook EN-A (phụ đề 'OOK BANG DAT JE EEN MOOIE PAGINA VERPEST').",
                             audio="lồng tiếng Hà Lan + phụ đề", claims=["15.000 paletten", "Nooit door AI"]),
    "0e3379aa6cac92c8": dict(label="FI-B", lang="fi", family="B", hook_quote="Entä jos värität missä vain? Ei kirjaa, ei tusseja, ei pöytää.",
                             hook_vi="Bản tiếng Phần Lan của hook EN-B (phụ đề 'ENTÄ JOS VÄRITÄT MISSÄ VAIN').",
                             audio="lồng tiếng Phần Lan + phụ đề", claims=["15 000 palettia", "ei tekoälyltä"]),
    "1c2c7c4b5a362033": dict(label="FI-A", lang="fi", family="A", hook_quote="Pelkätkö pilata lempisivusi? Teimme paikan, jossa värität sen yhä uudelleen!",
                             hook_vi="Bản tiếng Phần Lan của hook EN-A (phụ đề 'PELKÄÄTKÖ PILATA LEMPISIVUSI?').",
                             audio="lồng tiếng Phần Lan + phụ đề", claims=["15 000 palettia", "ei tekoälyltä"]),
    "38d803827610fb06": dict(label="SV-B", lang="sv", family="B", hook_quote="Tänk att färglägga var som helst! Ingen bok, inga pennor, inget bord, dina sidor, dina färger.",
                             hook_vi="Bản tiếng Thụy Điển của hook EN-B (phụ đề 'TÄNK ATT FÄRGLÄGGA VAR SOM HELST / INGEN BOK, INGA PENNOR').",
                             audio="lồng tiếng Thụy Điển + phụ đề", claims=["15 000 paletter", "Aldrig av AI"]),
    "378f94defe65504f": dict(label="SV-A", lang="sv", family="A", hook_quote="Rädda att förstöra en sida du älskar. Vi byggde en plats där du kan måla den. Om och om igen!",
                             hook_vi="Bản tiếng Thụy Điển của hook EN-A (phụ đề 'RÄDD ATT FÖRSTÖRA EN SIDA DU ÄLSKAR').",
                             audio="lồng tiếng Thụy Điển + phụ đề", claims=["15 000 paletter", "Aldrig av AI"]),
    # ---------------- Tháng 9 (chỉ để tham chiếu — dừng trước cửa sổ) ----------------
    "c907d2d7fa1daed5": dict(label="EN-S1 (18–24/09, 360p)", lang="en", family="S", hook_quote="New art app you need to try",
                             hook_vi="Trang tô mèo ngủ trên chồng chăn trên iPad, chữ đè 'New art / New art app you need to try'; không có lời đọc; không có thẻ getcolora.com ở cuối (khung cuối là bàn phím/touchpad).",
                             audio="không có lời đọc", claims=[]),
    "e96cd2def8b8a654": dict(label="EN-S2 DCO (18–24/09)", lang="en", family="S", hook_quote="New art app you need to try",
                             hook_vi=("Video thẻ của quảng cáo DCO tháng 9: iPad + bàn phím trắng, mở app (trang chủ 'colora' mục 'Sunday Drive') rồi tô trang mèo ngủ trên chồng chăn; "
                                      "chữ đè 'New art / New art app you need to try'; whisper chỉ trả câu rác trên nền nhạc ('I'm not sure what to do with this.') — KHÔNG phải lời đọc thật."),
                             audio="không có lời đọc (chỉ nhạc)", claims=[]),
}
