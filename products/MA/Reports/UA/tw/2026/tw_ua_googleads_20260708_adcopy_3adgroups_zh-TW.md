# Google Ads (UAC) — Ad Copy zh-TW · Mazii · Đài Loan · 4 Ad Group

> **Sản phẩm:** Mazii (MA)
> **Ngày:** 08/07/2026 · **Người yêu cầu:** Leader MKT - LuongTD · **Người phân tích:** Copywriter (Claude)
> **Scope:** Ad copy text asset (tiêu đề + mô tả) cho Google Ads App Campaign (UAC) — Mazii, thị trường Đài Loan (TW), ngôn ngữ Trung phồn thể (zh-TW). Không gồm asset hình/video.
> **Nguồn:** Playbook `content--google-uac--new.md` §TW·zh + ledger `knowledge-base/insights/loops/content--google-uac--new/ledger.csv` (cost/chuyển-đổi thật tài khoản Mazii TW); giới hạn ký tự từ `.claude/skills/copywriter/references/platform-specs.md`.
> **Dùng cho:** Google Ads App Campaign (UAC) — Mazii TW · ngôn ngữ Trung phồn thể (zh-TW)

---

## Định hướng (chốt bởi Leader MKT - LuongTD, 08/07/2026)

4 ad group đều **neo vào thế mạnh Mazii = TRA CỨU & DỊCH**. 3 nhóm đầu (Từ điển, Dịch, Tình huống) thuần tra cứu–dịch. Nhóm thứ 4 **có đụng JLPT** — nhưng **dẫn về đúng thế mạnh**: Mazii là **công cụ TRA từ vựng + ngữ pháp JLPT theo cấp N5–N1** (+ sổ tay/flashcard/tích luỹ từ qua đọc), **KHÔNG hứa đậu thi, KHÔNG làm đề thi, KHÔNG định vị là app luyện thi**. Nói cách khác: bắt intent JLPT lớn của TW nhưng bán *"từ điển/sổ tay JLPT"*, không bán *"trung tâm luyện thi"* — vì cái sau không phải thế mạnh sản phẩm.

> **Vì sao khung này an toàn (theo playbook §TW·zh + nguyên tắc #5):** "token JLPT KHÔNG tự thắng — chỉ thắng khi đóng khung cụ thể/thuật ngữ chuẩn". Các câu chọn cho AG4 đều là **tra từ vựng/ngữ pháp N5–N1** (đã THẮNG trong data), **né** khung mock-exam/hứa-đậu (`JLPT一発合格`, `2025年新JLPT模擬考試`, `日檢題庫練習`) vốn định vị mình thành sản phẩm luyện thi.

**Ký hiệu độ tin (theo data TW của chính tài khoản):**
- ✅ **THẮNG** — câu đã test, cost/chuyển-đổi thấp (kèm số).
- ◐ **Đã convert, cost trung bình** — câu đã chạy có chuyển đổi nhưng giá nhỉnh; dùng được, theo dõi.
- 🧪 **Mới / biến thể** — viết theo đúng công thức thắng nhưng chưa test → **giả thuyết, chờ đo cost/chuyển-đổi sau ~2–3 tuần** mới chốt.

> ⚠️ **Lưu ý thật:** kho câu đã-test của tài khoản tập trung ở **từ điển + JLPT**. Khi bỏ JLPT/học, nhóm **Dịch (AG2)** và **Tình huống (AG3)** ít câu THẮNG verbatim hơn → nhiều dòng 🧪 hơn. Em bám sát công thức thắng (chính xác/nhanh, 2 vế hành-động + kết-quả, cặp Trung–Nhật, tránh tính năng nêu trần) và **đánh dấu rõ dòng nào cần đo**.

---

## Nguyên tắc đã áp (rút từ data TW·zh)

- **Gắn "chính xác / tốt nhất / nhanh" vào từ điển–dịch** → thắng (`最好的日語詞典` 5.544đ conv 1399; `準確的日語字典，快速學習` 5.548đ) · tránh tính năng nêu trần (`智慧詞典` 11.989đ, `超快速日語查找` 13.335đ, `即時日文翻譯` trần 11.790đ).
- **"Tức thì/instant" phải kèm phẩm chất cụ thể**: `即時日語翻譯，快速準確` (◐ 6.874đ) sống, còn `即時日文翻譯` trần thì CUT (11.790đ).
- **Cặp ngôn ngữ 中日 / 日漢 (Trung–Nhật)** = đòn định danh bản địa (giống bài học "Nhật–Việt" thắng ở VN) → dùng làm điểm khác biệt.
- **Cấu trúc 2 vế: [hành động cụ thể] + [kết quả thấy được]** (`搭日本電車不迷路，日語學起來` ✅ 4.985đ — câu rẻ nhất ngoài JLPT/từ điển).
- **CẤM clickbait:** câu tò mò rỗng (`新聞刺激多巴胺` 12.380đ), phủ định đối thủ (`不再靠翻譯軟體…` 13.586đ), tính năng đa-phương-thức nêu trần (`使用手寫去找到漢字讀音` 11.114đ).

---

## Thiết kế test độ dài mô tả (chốt 08/07/2026)

Giới hạn mô tả của Google = 90 (≈45 chữ Hán); bản đầu em để ngắn (~11–25 chữ) vì **data TW cho thấy câu ngắn thắng, mô tả liệt kê kỹ năng dài là câu ĐẮT NHẤT đã CUT** (`…全面提升單字、文法、閱讀與聽力` 13.806đ). Theo ý anh, dựng test **NGẮN vs DÀI**:

- **AG1 (Từ điển) = control an toàn** → giữ mô tả **NGẮN** (câu đã thắng, volume lớn). Không đổi.
- **AG2 / AG3 / AG4 = biến thể test** → mô tả **DÀI** (~18–25 chữ Hán, gần gấp đôi control).
- **Cách viết câu dài (quan trọng):** dài theo cấu trúc THẮNG = [hành động/tình huống cụ thể] + [kết quả thấy được], **KHÔNG nhồi liệt kê tính năng** (kiểu liệt kê = đã CUT). Tất cả câu dài = 🧪 chờ đo.
- **Đọc kết quả sau ~2–3 tuần:** so cost/chuyển-đổi mô-tả-dài (AG2/3/4) vs mô-tả-ngắn (AG1). Nếu dài không rẻ hơn (hoặc đắt hơn) → data TW đúng, quay về ngắn. Nếu dài rẻ hơn → nhân rộng sang AG1.
  > ⚠️ *Lưu ý so sánh:* AG1–AG4 khác nhau CẢ intent lẫn độ dài, nên đây là test "có hướng", chưa phải A/B cô lập. Muốn kết luận chắc về độ dài → chạy 2 biến thể ngắn/dài **trong cùng 1 ad group**. Bản này cho tín hiệu nhanh trước.

---

## AD GROUP 1 — 日語詞典・查詞 (Từ điển – Tra từ) · mô tả NGẮN (control)
*Intent: user muốn TRA nghĩa từ tiếng Nhật. Nhóm volume lớn nhất, câu "từ điển tốt/chính xác" hút install nhiều nhất.*

**Tiêu đề (5):**
| # | zh-TW | Nghĩa | Độ tin |
|---|---|---|---|
| 1 | 日語學習辭典 | Từ điển học tiếng Nhật | ✅ 6.152đ |
| 2 | 最好的日語詞典 | Từ điển tiếng Nhật tốt nhất | ✅ 5.544đ (conv 1399) |
| 3 | 準確的日語字典，快速學習 | Từ điển tiếng Nhật chính xác, học nhanh | ✅ 5.548đ (conv 972) |
| 4 | 日語字典，快速查詢單字 | Từ điển tiếng Nhật, tra từ nhanh | ◐ conv 2089 |
| 5 | 日漢辭典，中日對譯精準 | Từ điển Nhật–Hán, đối dịch Trung–Nhật chính xác | 🧪 (đòn cặp ngôn ngữ) |

**Mô tả (5):**
| # | zh-TW | Nghĩa | Độ tin |
|---|---|---|---|
| 1 | 最好的日語學習詞典工具 | Công cụ từ điển học tiếng Nhật tốt nhất | ✅ 7.341đ |
| 2 | 支持學習日語的最佳詞典 | Từ điển tốt nhất hỗ trợ học tiếng Nhật | ✅ 6.393đ |
| 3 | 日語字典，輕鬆理解每個單字 | Từ điển tiếng Nhật, hiểu nhẹ từng từ | ◐ conv 1389 |
| 4 | 簡單快速查找日語單字和語法 | Tra từ & ngữ pháp tiếng Nhật nhanh gọn | ◐ conv 868 |
| 5 | 用 Mazii 字典學習日語 | Học tiếng Nhật bằng từ điển Mazii | ◐ conv 1316 |

---

## AD GROUP 2 — 日語翻譯 (Dịch tiếng Nhật) · mô tả DÀI (test)
*Intent: user cần DỊCH tiếng Nhật (câu/đoạn), hiểu nội dung gặp phải — không chỉ tra 1 từ.*

**Tiêu đề (5):** *(giữ ngắn — tiêu đề trần 15 chữ nên không nới dài)*
| # | zh-TW | Nghĩa | Độ tin |
|---|---|---|---|
| 1 | 準確的日語翻譯 | Dịch tiếng Nhật chính xác | ✅ 7.046đ (conv 703) |
| 2 | 即時日語翻譯，快速準確 | Dịch tiếng Nhật tức thì, nhanh & chuẩn | ◐ 6.874đ |
| 3 | 準確的日文翻譯 | Dịch tiếng Nhật chính xác | ◐ 9.245đ (conv 548) |
| 4 | 中日互譯，一秒看懂日語 | Dịch Trung–Nhật 2 chiều, hiểu tiếng Nhật trong 1 giây | 🧪 |
| 5 | 拍照即譯，看懂招牌菜單 | Chụp là dịch, hiểu biển hiệu & menu | 🧪 (tình huống + chức năng) |

**Mô tả (5) — bản DÀI để test:**
| # | zh-TW | Nghĩa | Độ tin |
|---|---|---|---|
| 1 | 準確翻譯日語句子與文章，貼上文字就能看懂完整意思 | Dịch chính xác câu & bài tiếng Nhật, dán chữ là hiểu trọn ý | 🧪 dài |
| 2 | 中日雙向翻譯，看得懂日語，也說得出正確的中文意思 | Dịch Trung–Nhật 2 chiều, hiểu tiếng Nhật & nói đúng nghĩa tiếng Trung | 🧪 dài |
| 3 | 拍照或貼上日文立刻翻成中文，看懂招牌、菜單與訊息 | Chụp/dán tiếng Nhật là dịch ngay ra tiếng Trung, hiểu biển hiệu, menu & tin nhắn | 🧪 dài |
| 4 | 遇到看不懂的日語，拍照一貼就翻，馬上懂對方在說什麼 | Gặp tiếng Nhật không hiểu, chụp dán là dịch, hiểu ngay đối phương nói gì | 🧪 dài |
| 5 | 準確的日語翻譯，連語氣和慣用語都能正確傳達意思 | Dịch tiếng Nhật chính xác, cả sắc thái & thành ngữ đều truyền đúng nghĩa | 🧪 dài |

---

## AD GROUP 3 — 情境即時查詢 (Tra cứu theo tình huống thực tế) · mô tả DÀI (test)
*Intent: gặp tiếng Nhật trong đời thực (du lịch, xem phim/manga, đọc báo, menu) → tra/hiểu ngay tại chỗ. Vẫn là tra cứu–dịch, nhưng gắn khoảnh khắc dùng.*

**Tiêu đề (5):** *(giữ ngắn)*
| # | zh-TW | Nghĩa | Độ tin |
|---|---|---|---|
| 1 | 搭日本電車不迷路，日語學起來 | Đi tàu ở Nhật không lạc, học tiếng Nhật thôi | ✅ 4.985đ |
| 2 | 在日本迷路？日語求助不用慌 | Lạc ở Nhật? Cần trợ giúp tiếng Nhật đừng lo | ◐ 10.151đ |
| 3 | 追劇看漫畫，隨手查日語 | Xem phim, đọc manga, tra tiếng Nhật liền tay | 🧪 |
| 4 | 看懂日文菜單，點餐不靠猜 | Hiểu menu tiếng Nhật, gọi món không đoán mò | 🧪 |
| 5 | 懂日語，真正融入日本生活 | Hiểu tiếng Nhật, thật sự hoà vào đời sống Nhật | ◐ ~8.489đ |

**Mô tả (5) — bản DÀI để test:**
| # | zh-TW | Nghĩa | Độ tin |
|---|---|---|---|
| 1 | 在日本旅遊、追劇或生活中遇到日語，隨手一查馬上就懂 | Du lịch Nhật, xem phim hay trong đời sống gặp tiếng Nhật, tra liền là hiểu ngay | 🧪 dài |
| 2 | 看日文菜單、路標或告示不再靠猜，拍照即查安心出行 | Menu, biển chỉ đường, bảng thông báo không còn đoán mò, chụp là tra, đi lại yên tâm | 🧪 dài |
| 3 | 追劇、看漫畫、讀新聞卡在生字，馬上查就能繼續看下去 | Xem phim, manga, đọc báo kẹt từ mới, tra ngay là xem tiếp được | 🧪 dài |
| 4 | 全功能日語字典，隨時隨地查單字、片語與例句用法 | Từ điển đầy đủ, tra từ, cụm & cách dùng qua ví dụ mọi lúc mọi nơi | 🧪 dài |
| 5 | 在日本迷路也不怕，查路標與問路對話，一支手機搞定 | Lạc ở Nhật không sợ, tra biển chỉ đường & hội thoại hỏi đường, một điện thoại là xong | 🧪 dài |

---

## AD GROUP 4 — JLPT 詞彙・文法查詢 (Tra từ vựng & ngữ pháp JLPT) · mô tả DÀI (test)
*Intent: người ôn JLPT tại TW (intent lớn nhất thị trường). Dẫn về thế mạnh: Mazii = **công cụ tra từ vựng + ngữ pháp theo cấp N5–N1** + sổ tay/flashcard, KHÔNG hứa đậu, KHÔNG làm đề thi.*

**Tiêu đề (5):** *(giữ ngắn — phần lớn là câu đã thắng)*
| # | zh-TW | Nghĩa | Độ tin |
|---|---|---|---|
| 1 | JLPT詞彙與文法 | Từ vựng & ngữ pháp JLPT | ✅ 3.808đ |
| 2 | 掌握文法，征服JLPT | Nắm ngữ pháp, chinh phục JLPT | ✅ 4.843đ |
| 3 | JLPT強化文法 | Củng cố ngữ pháp JLPT | ✅ 4.908đ |
| 4 | 透過JLPT，無需擔心詞彙量 | Với JLPT, không lo lượng từ vựng | ✅ 7.046đ |
| 5 | N5–N1單字，一查就懂 | Từ N5–N1, tra là hiểu | 🧪 |

**Mô tả (5) — bản DÀI để test:**
| # | zh-TW | Nghĩa | Độ tin |
|---|---|---|---|
| 1 | 查 JLPT N5–N1 單字與文法，每個都附例句、發音與詳細解釋 | Tra từ & ngữ pháp JLPT N5–N1, mỗi mục kèm ví dụ, phát âm & giải thích chi tiết | 🧪 dài (thế mạnh: ví dụ + phát âm) |
| 2 | 常用 N5–N1 單字整理成筆記與單字卡，邊查邊記更有效率 | Từ N5–N1 thông dụng gom thành sổ tay & flashcard, vừa tra vừa nhớ hiệu quả hơn | 🧪 dài |
| 3 | 線上備考 JLPT，透過新聞文章自然累積 N5–N1 單字量 | Ôn JLPT online, tích luỹ tự nhiên lượng từ N5–N1 qua bài báo | ✅→🧪 (nới từ câu thắng 7.421đ) |
| 4 | 遇到不會的 JLPT 單字或文法，一查就看到用法與例句 | Gặp từ/ngữ pháp JLPT chưa biết, tra là thấy cách dùng & ví dụ | 🧪 dài |
| 5 | 建立個人筆記本，把查過的 JLPT 單字文法整理起來複習 | Tạo sổ tay cá nhân, gom từ/ngữ pháp JLPT đã tra để ôn lại | 🧪 dài |

---

## Bản dán nhanh vào Google Ads (plain text)

**AG1 · 日語詞典・查詞 — Headlines**
```
日語學習辭典
最好的日語詞典
準確的日語字典，快速學習
日語字典，快速查詢單字
日漢辭典，中日對譯精準
```
**AG1 — Descriptions**
```
最好的日語學習詞典工具
支持學習日語的最佳詞典
日語字典，輕鬆理解每個單字
簡單快速查找日語單字和語法
用 Mazii 字典學習日語
```

**AG2 · 日語翻譯 — Headlines**
```
準確的日語翻譯
即時日語翻譯，快速準確
準確的日文翻譯
中日互譯，一秒看懂日語
拍照即譯，看懂招牌菜單
```
**AG2 — Descriptions (DÀI)**
```
準確翻譯日語句子與文章，貼上文字就能看懂完整意思
中日雙向翻譯，看得懂日語，也說得出正確的中文意思
拍照或貼上日文立刻翻成中文，看懂招牌、菜單與訊息
遇到看不懂的日語，拍照一貼就翻，馬上懂對方在說什麼
準確的日語翻譯，連語氣和慣用語都能正確傳達意思
```

**AG3 · 情境即時查詢 — Headlines**
```
搭日本電車不迷路，日語學起來
在日本迷路？日語求助不用慌
追劇看漫畫，隨手查日語
看懂日文菜單，點餐不靠猜
懂日語，真正融入日本生活
```
**AG3 — Descriptions (DÀI)**
```
在日本旅遊、追劇或生活中遇到日語，隨手一查馬上就懂
看日文菜單、路標或告示不再靠猜，拍照即查安心出行
追劇、看漫畫、讀新聞卡在生字，馬上查就能繼續看下去
全功能日語字典，隨時隨地查單字、片語與例句用法
在日本迷路也不怕，查路標與問路對話，一支手機搞定
```

**AG4 · JLPT 詞彙・文法查詢 — Headlines**
```
JLPT詞彙與文法
掌握文法，征服JLPT
JLPT強化文法
透過JLPT，無需擔心詞彙量
N5–N1單字，一查就懂
```
**AG4 — Descriptions (DÀI)**
```
查 JLPT N5–N1 單字與文法，每個都附例句、發音與詳細解釋
常用 N5–N1 單字整理成筆記與單字卡，邊查邊記更有效率
線上備考 JLPT，透過新聞文章自然累積 N5–N1 單字量
遇到不會的 JLPT 單字或文法，一查就看到用法與例句
建立個人筆記本，把查過的 JLPT 單字文法整理起來複習
```

---

## Ghi chú cho anh

- **AG1 (từ điển) chắc nhất** — phần lớn là câu đã THẮNG/đã convert với volume lớn. AG1 nên là nhóm nhận ngân sách chính.
- **AG4 (JLPT tra cứu) cũng chắc** — 4/5 tiêu đề + 3/5 mô tả là câu JLPT đã THẮNG trong data, đều thuộc khung **tra từ vựng/ngữ pháp N5–N1** (không phải mock-exam). Đây là cách "chặn cửa" intent JLPT lớn của TW mà vẫn trung thành thế mạnh sản phẩm. Theo dõi: nếu AG4 hút click nhưng install rẻ kém AG1 → giảm ngân sách, vì JLPT vẫn là intent "mượn", không phải lõi.
- **AG2 (dịch) + AG3 (tình huống) nhiều dòng 🧪 hơn** vì kho test cũ nghiêng về từ điển + JLPT. Chạy ~2–3 tuần, dòng 🧪 nào cost/chuyển-đổi cao bất thường (đắt hơn ~1,5x nhóm) thì cắt, thay bằng câu ✅/◐.
- **Tránh lặp chéo:** đã bỏ trùng câu giữa các nhóm; câu `準確的日語翻譯` chuyển từ AG1 (bản cũ) sang AG2 cho đúng nhà.
- **Google ghép ngẫu nhiên** tiêu đề/mô tả trong 1 ad group → mỗi dòng đứng độc lập vẫn có nghĩa.
- **Chức năng chụp/dán để dịch (AG2)** là thế mạnh Mazii nhưng data cũ cho thấy "đa-phương-thức nêu trần" dễ đắt → em đã đóng khung theo **tình huống + kết quả** (biển hiệu/menu, dịch ra tiếng Trung) thay vì nêu tính năng suông; vẫn là 🧪, cần đo.
- Bộ này chỉ là **phần chữ**; UAC còn cần ảnh + video → cần thì em chuyển designer-aso.
