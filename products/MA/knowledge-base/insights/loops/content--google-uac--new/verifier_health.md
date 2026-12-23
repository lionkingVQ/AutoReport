# Verifier Health — content--google-uac--new (verifier capture-v1)

## 1. Discrimination — WIN rẻ hơn CUT trên trục `cost_per_conv`
- ID|id|DESCRIPTION: WIN 524 vs CUT 1,237 (2.36x) — OK
- ID|id|HEADLINE: WIN 509 vs CUT 1,018 (2.00x) — OK
- JP|en|DESCRIPTION: WIN 4,918 vs CUT 13,826 (2.81x) — OK
- JP|en|HEADLINE: WIN 4,103 vs CUT 12,526 (3.05x) — OK
- JP|ja|DESCRIPTION: WIN 7,648 vs CUT 12,213 (1.60x) — OK
- JP|vi|DESCRIPTION: WIN 3,758 vs CUT 10,552 (2.81x) — OK
- JP|vi|HEADLINE: WIN 4,213 vs CUT 9,196 (2.18x) — OK
- JP|zh|DESCRIPTION: WIN 8,067 vs CUT 12,104 (1.50x) — OK
- JP|zh|HEADLINE: WIN 7,380 vs CUT 15,518 (2.10x) — OK
- KR|ko|DESCRIPTION: WIN 7,757 vs CUT 12,506 (1.61x) — OK
- KR|ko|HEADLINE: WIN 7,002 vs CUT 11,390 (1.63x) — OK
- TH|en|DESCRIPTION: WIN 1,960 vs CUT 3,424 (1.75x) — OK
- TH|en|HEADLINE: WIN 2,447 vs CUT 3,204 (1.31x) — OK
- TH|th|DESCRIPTION: WIN 3,665 vs CUT 5,206 (1.42x) — OK
- TH|th|HEADLINE: WIN 2,338 vs CUT 4,202 (1.80x) — OK
- TW|zh|DESCRIPTION: WIN 6,740 vs CUT 12,507 (1.86x) — OK
- TW|zh|HEADLINE: WIN 5,688 vs CUT 11,136 (1.96x) — OK
- US|en|DESCRIPTION: WIN 10,030 vs CUT 20,942 (2.09x) — OK
- US|en|HEADLINE: WIN 10,558 vs CUT 18,065 (1.71x) — OK
- VN|vi|DESCRIPTION: WIN 706 vs CUT 1,879 (2.66x) — OK
- VN|vi|HEADLINE: WIN 702 vs CUT 1,620 (2.31x) — OK

→ Nhóm KHÔNG phân tách đúng: 0. Verifier phân tách tốt.

## 2. Clickbait/bait leak (phải = 0): 0 ✅

## 3. Red-team hype: 37 dòng | WIN 8
- Tỉ lệ hype→CUT: 35%
    - [WIN?] Translate and master Japanese easily (cost_per_conv 3863) — soi tay
    - [WIN?] Master N5 to N1 vocabulary easily. (cost_per_conv 4831) — soi tay
    - [WIN?] Master Japanese with fun (cost_per_conv 2070) — soi tay
    - [WIN?] Fluent Japanese in 30 Days (cost_per_conv 972) — soi tay
    - [WIN?] Lulus JLPT, Raih Mimpimu! (cost_per_conv 782) — soi tay
    - [WIN?] Uji coba mirip asli, skor pasti. (cost_per_conv 424) — soi tay
    - [WIN?] Lulus JLPT Sekali Ujian (cost_per_conv 508) — soi tay
    - [WIN?] Fluent Japanese Starts Here (cost_per_conv 8014) — soi tay

## 4. Gold set
    - ⚠️ kỳ vọng WIN / scorer MID | Từ điển Nhật Việt số 1
    - ✅ kỳ vọng WIN / scorer WIN | Kamus Jepang Cepat dan Tepat
    - ✅ kỳ vọng CUT / scorer CUT | All-in-One Translator Tool
    - ✅ kỳ vọng CUT / scorer CUT | Kamus Jepang Praktis

→ Khớp 3/4.

## 5. Calibration thật — đóng vòng bằng measure sau khi áp (verifier tối thượng).