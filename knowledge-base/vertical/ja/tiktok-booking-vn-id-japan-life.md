# Insights â€” TikTok Booking Scan (VN/ID Japan-Life & JLPT)

> **Cáº­p nháº­t:** 17/06/2026 | **Nguá»“n:** TikTok public search/user result pages, shortlist scan by Codex
> Ghi chÃº ngá»¯ cáº£nh cho booking KOL/KOC vá» tiáº¿ng Nháº­t, JLPT, cuá»™c sá»‘ng táº¡i Nháº­t cho thá»‹ trÆ°á»ng VN vÃ  ID. DÃ¹ng Ä‘á»ƒ táº­i scan nhanh vÃ  trá» láº¡i cÃ¡c query Ä‘Ã£ thá»­.
> **Valid until:** 31/08/2026
> **Last analyzed:** 17/06/2026

---

## CÃ¡ch lá»c shortlist

- Query VN: `hoc tieng nhat`, `tieng nhat`, `jlpt`, `on jlpt`, `song o nhat`, `cuoc song o nhat`, `du hoc nhat`, `xkld nhat`, `kaiwa tieng nhat`, `hoc kanji`, `luyen thi jlpt`
- Query ID: `belajar bahasa jepang`, `bahasa jepang`, `jlpt`, `belajar jlpt`, `hidup di jepang`, `kerja di jepang`, `orang indonesia di jepang`, `magang jepang`, `ssw jepang`, `japan life`, `vlog jepang`
- ÄÃ£ loáº¡i trÃ¹ng vá»›i list Ä‘Ã£ book do user cung cáº¥p.
- Uu tiÃªn tÃ i khoáº£n cÃ³ public profile search-visible, topic match vÃ  cÃ³ follower/likes hiá»‡n diá»‡n.

## Caveat dá»¯ liá»‡u

- TikTok public pages khÃ´ng cho trÃ­ch xuáº¥t á»n Ä‘á»‹nh ngÃ y Ä‘Äƒng gáº§n nháº¥t tá»« public JSON á»Ÿ nhiá»u profile.
- VÃ¬ váº­y shortlist nÃ y lÃ  `public-search-visible shortlist`, chÆ°a pháº£i xÃ¡c nháº­n 100% báº±ng timestamp bÃ i Ä‘Äƒng trong 30 ngÃ y.
- Khi duyá»‡t booking cá»‘i, nÃªn check thÃªm thá»§ cÃ´ng trực tiếp trÃªn profile TikTok Ä‘á»ƒ xÃ¡c nháº­n recency.

## Theme map

- VN: há»c tiáº¿ng Nháº­t, JLPT, sá»‘ng á»Ÿ Nháº­t, du há»c/XKLÄ, study-tok/Japan life
- ID: belajar bahasa Jepang, JLPT, hidup/kerja di Jepang, SSW, magang, vlog Japan

## Reusable query clusters

- VN discovery cluster: `hoc tieng nhat`, `jlpt`, `tieng nhat co ban`, `ngu phap tieng nhat`, `hoc tieng nhat giao tiep`, `nhat ban cuoc song`
- ID discovery cluster: `belajar jepang`, `kursus bahasa jepang`, `bahasa jepang n5`, `bahasa jepang n4`, `tinggal di jepang`, `kerja ke jepang`

## Exclusion patterns

- Loại ngay các profile center/brand rõ ràng: `DUNGMORI`, `Riki`, `Hikari`, `Sugi`, `SOFL`, `Trung tâm`, `online class`, `official`, `academy`, `edu`, `group`.
- Với VN, ưu tiên `creator cá nhân` hoặc `người Việt ở Nhật` nếu display/handle có dấu hiệu đời sống thật, không phải page bán khóa học.
- Khi cần mở rộng, tách list thành `clean shortlist` cho booking chính và `extra shortlist` làm backup pool.

## Follower threshold

- Khi user yêu cầu list bookable hơn, ưu tiên thêm filter `followers >= 10k`.
- Với VN, filter này vẫn đủ volume để ra shortlist 50 handle nếu lấy từ pool rộng + query sống ở Nhật / học tiếng Nhật / JLPT.
