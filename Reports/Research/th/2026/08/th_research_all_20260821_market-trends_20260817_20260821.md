# Xu hướng thị trường TH — 2026-08-17 → 2026-08-21

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-08-21  
**Kỳ dữ liệu:** 2026-08-17 → 2026-08-21  
**Nguồn:** google_news  
**Số tín hiệu quan sát được:** 38 (trong đó 0 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 31/38 (81.6%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u5  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Đã loại 895 dòng truy vấn từ khoá** khỏi mọi bảng (mẫu do người chạy tự gõ, không phải bảng do thị trường tạo ra); muốn xem thì chạy lại với --include-probe  
**⚠ Cảnh báo khai báo:** BỘ LUẬT CHỦ ĐỀ PHỦ MỎNG: TH (th) đang ở mức `partial` trong config/topic_taxonomy_universal.json — mức `partial` do cổng đo `taxonomy_script_coverage()` chấm (số nhánh từ khoá trên mỗi nhóm quá thưa). Bảng tỷ trọng chủ đề của các ô này nói về ĐỘ MỎNG CỦA TỪ ĐIỂN nhiều hơn nói về thị trường; tỷ lệ `OTHER` THẬT do bước gộp tự tính và in ngay trong báo cáo — đọc số đó, đừng đoán. Bổ sung nhánh ngôn ngữ vào `topics[].pattern` rồi mới dùng số.  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Thiên tai · thời tiết · tai nạn diện rộng** · **Kinh tế · tài chính · giá cả · việc làm** · **Công nghệ · AI · sản phẩm số**
- ⚠ **3 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **31/38 tín hiệu (82%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news |
|---|---|
| Khác / chưa phân loại | 31/38 (81.6%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2/38 (5.3%) |
| Kinh tế · tài chính · giá cả · việc làm | 2/38 (5.3%) |
| Công nghệ · AI · sản phẩm số | 1/38 (2.6%) |
| Chiến tranh · xung đột · an ninh quốc tế | 1/38 (2.6%) |
| Khoa học · môi trường · vũ trụ | 1/38 (2.6%) |
| **Tổng mục quan sát** | 38 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | “ยศชนัน”ต่อสายตรง รมว.กลาโหม ขอดึงทหารช่างเร่งฟื้นฟู อ.ปัว จ | Khác / chưa phân loại | — | “ยศชนัน”ต่อสายตรง รมว.กลาโหม ขอดึงทหารช่างเร่งฟื้นฟู อ.ปัว จ.น่าน ให้พ้นวิกฤตใน 7 วัน |
| 2 | “ป้าดา” ผิดหวัง! บุกสำนักพุทธฯ ขอดูหลักฐานตั้งวัด สุดท้ายไม่ | Khác / chưa phân loại | — | “ป้าดา” ผิดหวัง! บุกสำนักพุทธฯ ขอดูหลักฐานตั้งวัด สุดท้ายไม่ได้ดู อ้างเป็นเอกสารลับ |
| 3 | กรมอุตุฯ เตือนฉบับ 13 เหนือ-กลางยังเจอฝนหนัก ระวังน้ำท่วมฉับ | Thiên tai · thời tiết · tai nạn diện rộng | — | กรมอุตุฯ เตือนฉบับ 13 เหนือ-กลางยังเจอฝนหนัก ระวังน้ำท่วมฉับพลัน |
| 4 | “อรรถวิชช์” แจงชัดปมดราม่า TH-AI Passport การันตี TOR มีกำแพ | Công nghệ · AI · sản phẩm số | — | “อรรถวิชช์” แจงชัดปมดราม่า TH-AI Passport การันตี TOR มีกำแพงกั้น ห้ามนำข้อมูลส่วนบุคคลไปเ |
| 5 | ย่างก้าวของ 'ซาบีดา' | Khác / chưa phân loại | — | ย่างก้าวของ 'ซาบีดา' |
| 6 | พงศกร ข้องใจ อนุทิน เอี่ยวโกงสอบท้องถิ่นหรือไม่ หลังตั้งคนมี | Khác / chưa phân loại | — | พงศกร ข้องใจ อนุทิน เอี่ยวโกงสอบท้องถิ่นหรือไม่ หลังตั้งคนมีคดีทุจริตสอบนั่ง กสถ. |
| 7 | ผู้ว่าฯแม่ฮ่องสอน ลงติดตามน้ำท่วม พร้อมเยี่ยมครอบครัวผู้เสีย | Thiên tai · thời tiết · tai nạn diện rộng | — | ผู้ว่าฯแม่ฮ่องสอน ลงติดตามน้ำท่วม พร้อมเยี่ยมครอบครัวผู้เสียชีวิตจากดินถล่ม |
| 8 | ล็อกเป้ากวาดล้าง! “เท้ง” จ่อถกฝ่ายค้านยื่นซักฟอก ลั่นเตรียมต | Khác / chưa phân loại | — | ล็อกเป้ากวาดล้าง! “เท้ง” จ่อถกฝ่ายค้านยื่นซักฟอก ลั่นเตรียมตีแผ่ “ระบอบสีน้ำเงิน” กัดกินปร |
| 9 | ผบ.มทบ.39 ประชุมเน้นย้ำการช่วยเหลือประชาชนต้องมาก่อน | Khác / chưa phân loại | — | ผบ.มทบ.39 ประชุมเน้นย้ำการช่วยเหลือประชาชนต้องมาก่อน |
| 10 | เริ่มมีฝน! บางขุนเทียน บางบอน เช็กจราจร กับ เจาะ จุด แจม : 2 | Khác / chưa phân loại | — | เริ่มมีฝน! บางขุนเทียน บางบอน เช็กจราจร กับ เจาะ จุด แจม : 21 สิงหาคม 2569 / สวพ.FM91 |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Thiên tai · thời tiết · tai nạn diện rộng | 1 | 2 | google_news (2 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 1 | 2 | google_news (2 dòng) |
| Công nghệ · AI · sản phẩm số | 1 | 1 | google_news (1 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 1 | 1 | google_news (1 dòng) |
| Khoa học · môi trường · vũ trụ | 1 | 1 | google_news (1 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | กรมอุตุฯ เตือนฉบับ 13 เหนือ-กลางยังเจอฝนหนัก ระวัง | กรมอุตุฯ เตือนฉบับ 13 เหนือ-กลางยังเจอฝนหนัก ระวังน้ำท่วมฉับพลัน |
| google_news | ผู้ว่าฯแม่ฮ่องสอน ลงติดตามน้ำท่วม พร้อมเยี่ยมครอบค | ผู้ว่าฯแม่ฮ่องสอน ลงติดตามน้ำท่วม พร้อมเยี่ยมครอบครัวผู้เสียชีวิตจากดินถล่ม |
| google_news | อิหร่าน ย้ำ ถึงเวลาที่จะยุติทำสงคราม-สหรัฐเตรียมคว | อิหร่าน ย้ำ ถึงเวลาที่จะยุติทำสงคราม-สหรัฐเตรียมคว่ำบาตร จันทร์นี้ |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
