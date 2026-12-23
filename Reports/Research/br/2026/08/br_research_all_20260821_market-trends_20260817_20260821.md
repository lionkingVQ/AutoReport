# Xu hướng thị trường BR — 2026-08-17 → 2026-08-21

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-08-21  
**Kỳ dữ liệu:** 2026-08-17 → 2026-08-21  
**Nguồn:** wikipedia  
**Số tín hiệu quan sát được:** 200 (trong đó 1 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 131/199 (65.8%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u5  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Đã loại 895 dòng truy vấn từ khoá** khỏi mọi bảng (mẫu do người chạy tự gõ, không phải bảng do thị trường tạo ra); muốn xem thì chạy lại với --include-probe  
**⚠ Cảnh báo khai báo:** BỘ LUẬT CHỦ ĐỀ CHƯA PHỦ NGÔN NGỮ: BR (pt) — config/topic_taxonomy_universal.json chỉ khai từ khoá cho en, id, ja, ko, th, vi, zh. Các ô này sẽ có tỷ lệ `OTHER` rất cao; đó là THIẾU TỪ KHOÁ, KHÔNG phải 'thị trường không quan tâm gì'. Bổ sung nhánh ngôn ngữ vào `topics[].pattern` (và thêm mã vào `languages`) trước khi đọc bảng tỷ trọng chủ đề.  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Thể thao** · **Chính trị · chính quyền · bầu cử** · **Giải trí · người nổi tiếng · phim · nhạc · truyền hình**
- ⚠ **5 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **131/199 tín hiệu (66%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | wikipedia |
|---|---|
| Khác / chưa phân loại | 131/199 (65.8%) |
| Thể thao | 43/199 (21.6%) |
| Chính trị · chính quyền · bầu cử | 9/199 (4.5%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 8/199 (4.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 5/199 (2.5%) |
| Kinh tế · tài chính · giá cả · việc làm | 1/199 (0.5%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 1/199 (0.5%) |
| Công nghệ · AI · sản phẩm số | 1/199 (0.5%) |
| **Tổng mục quan sát** | 199 |

> ⚠ Nguồn `wikipedia` cắt theo **NGÔN NGỮ, không theo NƯỚC** — số của nó là số của một cộng đồng ngôn ngữ, có thể trải nhiều quốc gia. Đừng đọc như số của thị trường này.

## 2. Mục nổi nhất theo từng nguồn

### wikipedia

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Wikipédia:Página principal | Khác / chưa phân loại | 136211 pageviews | página principal de projeto da Wikimedia |
| 2 | Glória Menezes | Khác / chưa phân loại | 92272 pageviews | atriz brasileira (1934–2026) |
| 3 | Laura Cardoso | Khác / chưa phân loại | 45289 pageviews | atriz brasileira (1927–2026) |
| 4 | Tarcísio Meira | Khác / chưa phân loại | 34485 pageviews | ator brasileiro (1935–2021) |
| 5 | Especial:Pesquisar | Khác / chưa phân loại | 24634 pageviews |  |
| 6 | Tarcísio Filho | Khác / chưa phân loại | 18880 pageviews | ator brasileiro |
| 7 | Hayden Panettiere | Khác / chưa phân loại | 12269 pageviews | atriz e cantora norte-americana (1989–2026) |
| 8 | Renan Santos | Chính trị · chính quyền · bầu cử | 11920 pageviews | fundador do Movimento Brasil Livre (MBL), ativista político brasileiro e 1.º presidente do |
| 9 | Nathalia Timberg | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 10595 pageviews | atriz, dama do teatro e da teledramaturgia brasileira |
| 10 | Fernando Balleroni | Khác / chưa phân loại | 9827 pageviews | ator brasileiro |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Thể thao | 1 | 43 | wikipedia (43 dòng) |
| Chính trị · chính quyền · bầu cử | 1 | 9 | wikipedia (9 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 1 | 8 | wikipedia (8 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 1 | 5 | wikipedia (5 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| wikipedia | Assassinato de Marcos Matsunaga | caso criminal brasileiro |
| wikipedia | Holocausto | genocídio de judeus pela Alemanha Nazi durante a Segunda Guerra Mundial |
| wikipedia | Charles Manson | fundador e líder de um grupo que cometeu vários assassinatos nos Estados Unidos |
| wikipedia | Adolf Hitler | ditador da Alemanha Nazista (1933–1945), principal instigador da Segunda Guerra Mundial e líder caus |
| wikipedia | Assassinato de Otávio Jordão da Silva |  |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
