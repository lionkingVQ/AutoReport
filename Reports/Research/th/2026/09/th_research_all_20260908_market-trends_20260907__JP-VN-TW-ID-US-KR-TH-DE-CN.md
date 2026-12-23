# Xu hướng thị trường TH — 2026-09-07 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-08  
**Kỳ dữ liệu:** 2026-09-07 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 481 (trong đó 0 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 399/481 (83.0%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u6  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**⚠ Cảnh báo khai báo:** BỘ LUẬT CHỦ ĐỀ PHỦ MỎNG: TH (th) đang ở mức `partial` trong config/topic_taxonomy_universal.json — mức `partial` do cổng đo `taxonomy_script_coverage()` chấm (số nhánh từ khoá trên mỗi nhóm quá thưa). Bảng tỷ trọng chủ đề của các ô này nói về ĐỘ MỎNG CỦA TỪ ĐIỂN nhiều hơn nói về thị trường; tỷ lệ `OTHER` THẬT do bước gộp tự tính và in ngay trong báo cáo — đọc số đó, đừng đoán. Bổ sung nhánh ngôn ngữ vào `topics[].pattern` rồi mới dùng số.  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Chính trị · chính quyền · bầu cử** · **Kinh tế · tài chính · giá cả · việc làm** · **Công nghệ · AI · sản phẩm số**
- Hội tụ đa nguồn cao nhất: **Công nghệ · AI · sản phẩm số** — 4 nguồn độc lập, tổng 12 dòng (google_news (7 dòng), news_outlet (1 dòng), tiktok (1 dòng), x_trends (3 dòng))
- ⚠ **8 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **399/481 tín hiệu (83%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 96/132 (72.7%) | 9/10 | 50/80 (62.5%) | 23/24 | 193/205 (94.1%) | 28/30 (93.3%) |
| Chính trị · chính quyền · bầu cử | 3/132 (2.3%) | 0/10 | 11/80 (13.8%) | 0/24 | 0/205 (0.0%) | 0/30 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 11/132 (8.3%) | 0/10 | 1/80 (1.2%) | 0/24 | 0/205 (0.0%) | 0/30 (0.0%) |
| Công nghệ · AI · sản phẩm số | 7/132 (5.3%) | 0/10 | 1/80 (1.2%) | 1/24 | 3/205 (1.5%) | 0/30 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 4/132 (3.0%) | 0/10 | 0/80 (0.0%) | 0/24 | 5/205 (2.4%) | 1/30 (3.3%) |
| Tội phạm · pháp lý · điều tra | 1/132 (0.8%) | 1/10 | 7/80 (8.8%) | 0/24 | 0/205 (0.0%) | 0/30 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 3/132 (2.3%) | 0/10 | 1/80 (1.2%) | 0/24 | 0/205 (0.0%) | 0/30 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1/132 (0.8%) | 0/10 | 3/80 (3.8%) | 0/24 | 0/205 (0.0%) | 0/30 (0.0%) |
| Thể thao | 0/132 (0.0%) | 0/10 | 4/80 (5.0%) | 0/24 | 0/205 (0.0%) | 0/30 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 3/132 (2.3%) | 0/10 | 0/80 (0.0%) | 0/24 | 0/205 (0.0%) | 0/30 (0.0%) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 1/132 (0.8%) | 0/10 | 0/80 (0.0%) | 0/24 | 1/205 (0.5%) | 0/30 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 1/132 (0.8%) | 0/10 | 0/80 (0.0%) | 0/24 | 1/205 (0.5%) | 0/30 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 0/132 (0.0%) | 0/10 | 0/80 (0.0%) | 0/24 | 2/205 (1.0%) | 0/30 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 1/132 (0.8%) | 0/10 | 0/80 (0.0%) | 0/24 | 0/205 (0.0%) | 0/30 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 0/132 (0.0%) | 0/10 | 1/80 (1.2%) | 0/24 | 0/205 (0.0%) | 0/30 (0.0%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 0/132 (0.0%) | 0/10 | 1/80 (1.2%) | 0/24 | 0/205 (0.0%) | 0/30 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 0/132 (0.0%) | 0/10 | 0/80 (0.0%) | 0/24 | 0/205 (0.0%) | 1/30 (3.3%) |
| **Tổng mục quan sát** | 132 | 10 | 80 | 24 | 205 | 30 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | อุตุฯ ฉบับ 2 เตือนฝนตกหนักหลายพื้นที่ ช่วง 8-13 ก.ย. เริ่มที | Khác / chưa phân loại | — | อุตุฯ ฉบับ 2 เตือนฝนตกหนักหลายพื้นที่ ช่วง 8-13 ก.ย. เริ่มที่ "อีสาน" ก่อน |
| 2 | อัปเดตราคาทอง 7 ก.ย. 69 ปิดตลาดราคาลดลง ทองรูปพรรณขายออก 69, | Khác / chưa phân loại | — | อัปเดตราคาทอง 7 ก.ย. 69 ปิดตลาดราคาลดลง ทองรูปพรรณขายออก 69,350 บาท |
| 3 | Nintendo เตรียมจัด 2 Direct วันที่ 8 และ 9 กันยายน โดยงานแรก | Khác / chưa phân loại | — | Nintendo เตรียมจัด 2 Direct วันที่ 8 และ 9 กันยายน โดยงานแรกฉลองครบรอบ 40 ปี The Legend of |
| 4 | ตำนานปะทะดาวรุ่ง ! "บัลลังก์หมอลำ" จัดเต็ม 2 โชว์ใหญ่ เปิดศึ | Khác / chưa phân loại | — | ตำนานปะทะดาวรุ่ง ! "บัลลังก์หมอลำ" จัดเต็ม 2 โชว์ใหญ่ เปิดศึก 6 หนุ่มโปรไฟล์ปัง ชิงตำแหน่ง |
| 5 | อันดับโลกวอลเลย์บอลชายไทยล่าสุด หลังชนะเกาหลีใต้ ศึกเอเชีย 2 | Khác / chưa phân loại | — | อันดับโลกวอลเลย์บอลชายไทยล่าสุด หลังชนะเกาหลีใต้ ศึกเอเชีย 2026 ทีมชาติไทย พุ่งขึ้นอีก |
| 6 | 3 กระทรวง ยกระดับสาธารณสุขเรือนจำ! เปิดตัวนวัตกรรม “Traffy F | Sức khoẻ · dịch bệnh · y tế | — | 3 กระทรวง ยกระดับสาธารณสุขเรือนจำ! เปิดตัวนวัตกรรม “Traffy Fondue” เฝ้าระวัง-ควบคุมโรคระบา |
| 7 | สนธิ ลิ้มทองกุล แถลงข่าว "เอาประเทศไทยของเราคืนมา" | Khác / chưa phân loại | — | สนธิ ลิ้มทองกุล แถลงข่าว "เอาประเทศไทยของเราคืนมา" |
| 8 | LHSEC มองเงินเฟ้อชี้ชะตาดอกเบี้ย “เฟด” แนะเก็บหุ้น Defense-A | Kinh tế · tài chính · giá cả · việc làm | — | LHSEC มองเงินเฟ้อชี้ชะตาดอกเบี้ย “เฟด” แนะเก็บหุ้น Defense-AI-ทองคำ / ข่าวหุ้นธุรกิจ |
| 9 | ORIENT STAR เผยโฉมเรือนเวลา 3 รุ่น Limited Edition สะท้อนควา | Khác / chưa phân loại | — | ORIENT STAR เผยโฉมเรือนเวลา 3 รุ่น Limited Edition สะท้อนความงามแห่งดวงจันทร์ และช่วงโมเมน |
| 10 | ‘บอล 20 ปีดาวทอง’ ตกรอบ แถมตกชั้น ต้องไปเล่นกลุ่มระยะพัฒนา-  | Khác / chưa phân loại | — | ‘บอล 20 ปีดาวทอง’ ตกรอบ แถมตกชั้น ต้องไปเล่นกลุ่มระยะพัฒนา- ‘กัมพูชา’ ด้วย |
| 11 | แผนผังการเชื่อมต่อของสมองแมลงวันอาจให้เบาะแสเกี่ยวกับโรคอะไร | Khác / chưa phân loại | — | แผนผังการเชื่อมต่อของสมองแมลงวันอาจให้เบาะแสเกี่ยวกับโรคอะไรได้บ้าง |
| 12 | อดีตส.ว. ชี้ปมดาต้าเซ็นเตอร์ ไม่ควรเป็นสงคราม ฝ่ายเอา-ไม่เอา | Chiến tranh · xung đột · an ninh quốc tế | — | อดีตส.ว. ชี้ปมดาต้าเซ็นเตอร์ ไม่ควรเป็นสงคราม ฝ่ายเอา-ไม่เอา หนุนรัฐเปิดลงทุน แต่ต้องคุมให |
| 13 | Chart of the Day: USDJPY ร่วงต่ำสุดนับตั้งแต่เดือนกุมภาพันธ์ | Khác / chưa phân loại | — | Chart of the Day: USDJPY ร่วงต่ำสุดนับตั้งแต่เดือนกุมภาพันธ์ – อะไรอยู่เบื้องหลังการปรับตั |
| 14 | ฮาน่า แอบเมาท์ 2 หนุ่ม เวลล์-บอม ในละคร ทุกอณูฤทัย | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | ฮาน่า แอบเมาท์ 2 หนุ่ม เวลล์-บอม ในละคร ทุกอณูฤทัย |
| 15 | ONE ลุมพินี : ปรมาจารย์มวยหมัด “อ.ปุ๋ย” มั่นใจ ยอดไอคิว อ.พิ | Khác / chưa phân loại | — | ONE ลุมพินี : ปรมาจารย์มวยหมัด “อ.ปุ๋ย” มั่นใจ ยอดไอคิว อ.พิมลศรี มีทีเด็ดโค่น “แรมโบ้เล็ก |
| 16 | นายกพัทยาชี้ทหารสหรัฐฯ เยือน 5 วัน เงินสะพัด 100 ล้าน ดันภาพ | Khác / chưa phân loại | — | นายกพัทยาชี้ทหารสหรัฐฯ เยือน 5 วัน เงินสะพัด 100 ล้าน ดันภาพใหม่ “Pattaya Variety” ลบภาพจำ |
| 17 | หลุดสเปค iQOO Pad Ultra แท็บเล็ตเกมมิ่งจอ 8.8 นิ้ว ชิป Snapd | Khác / chưa phân loại | — | หลุดสเปค iQOO Pad Ultra แท็บเล็ตเกมมิ่งจอ 8.8 นิ้ว ชิป Snapdragon 8 Elite Gen 6 พร้อมแบต 9 |
| 18 | เปิด 12 รายชื่อศิลปินแห่งชาติ ประจำปี 2568 | Khác / chưa phân loại | — | เปิด 12 รายชื่อศิลปินแห่งชาติ ประจำปี 2568 |
| 19 | ทำความรู้จัก "มาริโอ ซิลวา" กุนซือใหม่ "บุรีรัมย์ ยูไนเต็ด"- | Khác / chưa phân loại | — | ทำความรู้จัก "มาริโอ ซิลวา" กุนซือใหม่ "บุรีรัมย์ ยูไนเต็ด"-"มูริณโญ่" ใช้ลงเล่น 34 นัด |
| 20 | เราใช้กล้องโทรทรรศน์อวกาศตัวไหนบ้างเพื่อตามหาดาวเคราะห์นอกระ | Khác / chưa phân loại | — | เราใช้กล้องโทรทรรศน์อวกาศตัวไหนบ้างเพื่อตามหาดาวเคราะห์นอกระบบสุริยะ |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | weather tomorrow | Khác / chưa phân loại | 500+ bucket | Maui Weather Forecast for September 07, 2026 |
| 2 | กายารี่ | Khác / chưa phân loại | 200+ bucket | การทำนายผลการแข่งขันระหว่างกายารีกับเลชเช: จุดสนใจสำคัญในการแข่งขันระดับสูงสุด |
| 3 | วิมานอากาศ ep 11 | Khác / chưa phân loại | 200+ bucket | วิมานอากาศ Sky Castle Thailand EP.11-12 : &quot;ปาว&quot; ตกจากระเบียงตึกสูง ใครเป็นคนทำ |
| 4 | ช่องวัน | Khác / chưa phân loại | 200+ bucket | &quot;หนุ่ม-แอน-เชอรี่&quot; คว้ารางวัลใหญ่งาน Praew Awards 2026 |
| 5 | โผทหารตุลาคม 2569 | Khác / chưa phân loại | 500+ bucket | ตัดจบ โผทหาร &apos;บิ๊กปู&apos; หักดิบ เก้าอี้สุดท้าย &apos;บิ๊กใหญ่&apos; เซอร์ไพรส์ 5 เส |
| 6 | ศาลอุทธรณ์ | Tội phạm · pháp lý · điều tra | 100+ bucket | ‘ศาลอุทธรณ์’พิพากษากลับจำคุก‘อดีตปลัด อบจ.พิษณุโลก-พวก’3 ปี จ้างทำหนังสือฯ‘แพงเกินจริง’ |
| 7 | ภูริพล บุญสอน | Khác / chưa phân loại | 500+ bucket | &quot;บิว&quot; ภูริพล นำทัพกรีฑาไทยลุยเอเชียนเกมส์ 2026 ตั้งเป้าล่าทองวิ่ง 100 ม. ลุ้นทุบ |
| 8 | อินโดนีเซียภูเขาไฟปะทุ | Khác / chưa phân loại | 1000+ bucket | &apos;อานักกรากะตัว&apos; พ่นพิษ! เถ้าภูเขาไฟทำอินโดนีเซียปิดสนามบิน 7 แห่ง กระทบผู้โดยสาร |
| 9 | nathan fielder | Khác / chưa phân loại | 200+ bucket | Nathan Fielder&apos;s Elizabeth Holmes Doc Met With Shock and Awe at Secret Screening |
| 10 | อิสราเอล | Khác / chưa phân loại | 200+ bucket | อิสราเอลโจมตีหมู่บ้านในเลบานอน ดับอย่างน้อย 12 ศพ |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Mayor says US Navy leisure visit created 'new Pattaya image' | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | Mayor says US Navy leisure visit created 'new Pattaya image' · The five-day leisure visit  |
| 2 | รัสเซีย-เกาหลีเหนือ จัดพิธีเปิดสะพานรถวิ่ง เชื่อมชายแดน 2 ปร | Khác / chưa phân loại | — | รัสเซีย-เกาหลีเหนือ จัดพิธีเปิดสะพานรถวิ่ง เชื่อมชายแดน 2 ประเทศ · ทางการรัสเซียกับเกาหลีเ |
| 3 | ส.กีฬาเทคบอล ประกาศรายชื่อนักกีฬาเข้าร่วม อชก. เริ่มชิงชัย 2 | Thể thao | — | ส.กีฬาเทคบอล ประกาศรายชื่อนักกีฬาเข้าร่วม อชก. เริ่มชิงชัย 20 ก.ย.นี้ |
| 4 | 109 illegal rosewood logs seized in Chiang Rai | Khác / chưa phân loại | — | 109 illegal rosewood logs seized in Chiang Rai · A total of 109 large logs of illegally ha |
| 5 | จีนกระตุ้นเศรษฐกิจ อัดฉีดเงิน 3.6 แสนล้านหยวน เข้าธนาคาร-บ.ป | Chính trị · chính quyền · bầu cử | — | จีนกระตุ้นเศรษฐกิจ อัดฉีดเงิน 3.6 แสนล้านหยวน เข้าธนาคาร-บ.ประกัน · จีนเตรียมอัดฉีดเงินหลา |
| 6 | รมว.สุรศักดิ์ นั่งหัวโต๊ะประชุม Prime Minister’s Youth Cup เ | Chính trị · chính quyền · bầu cử | — | รมว.สุรศักดิ์ นั่งหัวโต๊ะประชุม Prime Minister’s Youth Cup เตรียมชง ครม. จัดต่อเนื่อง 5 ปี |
| 7 | Bodies will be removed from unlicensed jewish cemetery, says | Chính trị · chính quyền · bầu cử | — | Bodies will be removed from unlicensed jewish cemetery, says minister · &nbsp;At least thr |
| 8 | โปรดเกล้าฯ ให้ “อนุทิน” เป็นผู้แทนพระองค์ ร่วมพระราชพิธีพระบ | Chính trị · chính quyền · bầu cử | — | โปรดเกล้าฯ ให้ “อนุทิน” เป็นผู้แทนพระองค์ ร่วมพระราชพิธีพระบรมศพกษัตริย์นอร์เวย์ · พระบาทส |
| 9 | ผู้ว่าฯฉะเชิงเทรา สั่งรื้อสุสานยิว เร่งย้ายศพที่เก็บไว้ ภายใ | Khác / chưa phân loại | — | ผู้ว่าฯฉะเชิงเทรา สั่งรื้อสุสานยิว เร่งย้ายศพที่เก็บไว้ ภายใน 7 วัน |
| 10 | Tokyo's Shinjuku to ban vacation rentals in residential area | Khác / chưa phân loại | — | Tokyo's Shinjuku to ban vacation rentals in residential areas · Tokyo's Shinjuku ward plan |
| 11 | โปรดเกล้าฯ พระราชทานยศตำรวจชั้นนายพล ปฏิบัติหน้าที่ด้วยความเ | Chính trị · chính quyền · bầu cử | — | โปรดเกล้าฯ พระราชทานยศตำรวจชั้นนายพล ปฏิบัติหน้าที่ด้วยความเรียบร้อย 131 ราย · เว็บไซต์ราช |
| 12 | ศุภจี หนุน ‘การแข่งขัน’ ให้เป็นพลังขับเคลื่อนศก. เร่งกขค.ปฏิ | Khác / chưa phân loại | — | ศุภจี หนุน ‘การแข่งขัน’ ให้เป็นพลังขับเคลื่อนศก. เร่งกขค.ปฏิรูป ยกระดับ รับความท้าทายโลก |
| 13 | Veteran protester Sondhi targets govt and troublesome Israel | Xã hội · dân sinh · hạ tầng · giao thông | — | Veteran protester Sondhi targets govt and troublesome Israelis · Veteran protest organiser |
| 14 | “กรุณพล” เห็นด้วยกับมาตรการปืนที่เข้มงวด แต่ค้านรัฐบาล ออกร่ | Chính trị · chính quyền · bầu cử | — | “กรุณพล” เห็นด้วยกับมาตรการปืนที่เข้มงวด แต่ค้านรัฐบาล ออกร่าง พ.ร.ก. ข้ามหัวสภา |
| 15 | ชัชชาติ รุดตรวจถนนเชื้อเพลิง หลังปชช.ร้อง ได้กลิ่นน้ำมัน พบม | Khác / chưa phân loại | — | ชัชชาติ รุดตรวจถนนเชื้อเพลิง หลังปชช.ร้อง ได้กลิ่นน้ำมัน พบมีค่าน้ำมันสูง เร่งหาสาเหตุด่วน |
| 16 | S.Korea lifts travel alert for Thailand | Khác / chưa phân loại | — | S.Korea lifts travel alert for Thailand · South Korea has lifted a travel alert advising i |
| 17 | “จุลพันธ์” เคลียร์ชัด เดินหน้าเลือกตั้งบอร์ดประกันสังคม 27 ก | Chính trị · chính quyền · bầu cử | — | “จุลพันธ์” เคลียร์ชัด เดินหน้าเลือกตั้งบอร์ดประกันสังคม 27 ก.ย. แน่นอน ไม่เลื่อน-ไม่ล้ม ·  |
| 18 | กังฟู ฟาดรัฐบาล ถอดหน้ากากรักชาติ ตัดงบทหารตัวเล็ก แต่งบนายพ | Chính trị · chính quyền · bầu cử | — | กังฟู ฟาดรัฐบาล ถอดหน้ากากรักชาติ ตัดงบทหารตัวเล็ก แต่งบนายพลเพิ่ม · “วสวรรธน์” ฟาดรัฐบาล  |
| 19 | Nepal holds day of mourning as families pray missing still a | Thiên tai · thời tiết · tai nạn diện rộng | — | Nepal holds day of mourning as families pray missing still alive · KATHMANDU (NEPAL) - Nep |
| 20 | คาดเข้าครม.สัปดาห์หน้า ข้อสรุป “ไทยเที่ยวไทย พลัส”  แจก 1 ล้ | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | คาดเข้าครม.สัปดาห์หน้า ข้อสรุป “ไทยเที่ยวไทย พลัส”  แจก 1 ล้านสิทธิ์ · รมว.ท่องเที่ยวฯ เตร |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | อู๋จุน | Khác / chưa phân loại | 764228831 views | 189661 bài đăng; industry IDs: 23000000000 |
| 2 | mlbb100mthb | Khác / chưa phân loại | 83056798 views | 22857 bài đăng |
| 3 | ilovetiktokshop99 | Khác / chưa phân loại | 80254543 views | 84687 bài đăng |
| 4 | คุณยังใช้ AI แค่ถามตอบอยู่ใช่ไหม👀 กั๊กพาไปดู 1 วันจริงๆ ที่ใ | Công nghệ · AI · sản phẩm số | 51298205 views | ไม่เคยกั๊ก · @gakneversitup · Technology & Finance |
| 5 | สูตรแหนมปลาแซลมอนจาก ai #กำลังอิน #dola #ai | Khác / chưa phân loại | 48435565 views | เชฟอิน กำลังอิน · @ins_kamlangin |
| 6 | กดติดตามถ้าคุณอยากจะพัฒนาตัวเอง 🤓❤️ ##talay##dola##ai##แรงบั | Khác / chưa phân loại | 46607435 views | Talay._th · @talay.th |
| 7 | สิงหาคมนี้ไม่มีเหงา เพราะเราคัดมาให้แล้วกับ 10 เรื่องน่าดูใน | Khác / chưa phân loại | 44076660 views | TikTok Entertainment TH · @tiktokent_th · Music & Entertainment |
| 8 | Epic Music(863502) - Draganov89 | Khác / chưa phân loại | — | video hạng 1 của @gakneversitup |
| 9 | @gakneversitup | Khác / chưa phân loại | — | ไม่เคยกั๊ก · video hạng 1 |
| 10 | เสียงต้นฉบับ - เชฟอิน กำลังอิน - เชฟอิน กำลังอิน | Khác / chưa phân loại | — | video hạng 2 của @ins_kamlangin |
| 11 | @tiktokshop_th | Khác / chưa phân loại | — | TikTokShop_TH · #ilovetiktokshop99 |
| 12 | เสียงต้นฉบับ - Talay._th - Talay._th | Khác / chưa phân loại | — | video hạng 3 của @talay.th |
| 13 | @toystoryeiei | Khác / chưa phân loại | — | ทอยสตอรี่อิ_อิ · #ilovetiktokshop99 |
| 14 | original sound - TikTok Entertainment TH - TikTok Entertainm | Khác / chưa phân loại | — | video hạng 4 của @tiktokent_th |
| 15 | @disneymakemenomoney | Khác / chưa phân loại | — | DISNEY เมคมีNOมันนี่💸 · #ilovetiktokshop99 |
| 16 | @ins_kamlangin | Khác / chưa phân loại | — | เชฟอิน กำลังอิน · video hạng 2 |
| 17 | @hengdays | Khác / chưa phân loại | — | เฮงเฮงพ่อมดเล่าข่าว · #อู๋จุน |
| 18 | @fwchrap | Khác / chưa phân loại | — | เซนโยไม่กินเผ็ด · #อู๋จุน |
| 19 | @bomoo.shop | Khác / chưa phân loại | — | บอมอป้ายยา🐰✨ · #อู๋จุน |
| 20 | @talay.th | Khác / chưa phân loại | — | Talay._th · video hạng 3 |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | #ยัวร์ทูบเบอร์Q3 | Khác / chưa phân loại | 15 hours_on_board |  |
| 2 | YOURTUBER Q3 | Khác / chưa phân loại | 15 hours_on_board |  |
| 3 | ENGFA THE BELOVED STAR07 | Khác / chưa phân loại | 15 hours_on_board |  |
| 4 | PRECIOUS TIME CHARLOTTE07 | Khác / chưa phân loại | 15 hours_on_board |  |
| 5 | KONGPHON MINI Q1 | Khác / chưa phân loại | 14 hours_on_board |  |
| 6 | #YourtuberSeries | Khác / chưa phân loại | 13 hours_on_board |  |
| 7 | Mchoice & Mint Awards 2026 | Khác / chưa phân loại | 12 hours_on_board |  |
| 8 | OFFROAD IFYF PRESSTOUR | Khác / chưa phân loại | 12 hours_on_board |  |
| 9 | The Crow Club Q19 | Khác / chưa phân loại | 12 hours_on_board |  |
| 10 | #HeartboundSeries | Khác / chưa phân loại | 11 hours_on_board |  |
| 11 | #BUSxHOPE | Khác / chưa phân loại | 11 hours_on_board |  |
| 12 | #JanJingJingFancon | Khác / chưa phân loại | 10 hours_on_board |  |
| 13 | The Grim Lover Q34 | Khác / chưa phân loại | 10 hours_on_board |  |
| 14 | HBD BEVER PATSAPON 28TH | Khác / chưa phân loại | 10 hours_on_board |  |
| 15 | 8 YEARS OF LINGLING | Khác / chưa phân loại | 9 hours_on_board |  |
| 16 | HBD LOLO 1 YEAR | Khác / chưa phân loại | 9 hours_on_board |  |
| 17 | GBA YIBOxPechoin NewGen | Khác / chưa phân loại | 9 hours_on_board |  |
| 18 | Whalien 52 | Khác / chưa phân loại | 9 hours_on_board |  |
| 19 | #วอลเลย์บอลชาย | Khác / chưa phân loại | 8 hours_on_board |  |
| 20 | JOSSGAWIN IN DC R2 | Khác / chưa phân loại | 8 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | SaWaDiKa (Official Music Video) | Khác / chưa phân loại | — | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 2 | ไม่รักดีกว่า | Khác / chưa phân loại | — | ไม่รักดีกว่า · Z9 · Z9 |
| 3 | CLICK | Khác / chưa phân loại | — | CLICK · JISOO · JISOO |
| 4 | ฝันพ้อ - ไหมไทย หัวใจศิลป์【NEW VERSION】 | Khác / chưa phân loại | — | ฝันพ้อ - ไหมไทย หัวใจศิลป์【NEW VERSION】 · ไหมไทย หัวใจศิลป์ · Maithai Jaitawan |
| 5 | Nene Royal Never-Before-Seen AGT Footage from Judges' Callba | Khác / chưa phân loại | — | Nene Royal Never-Before-Seen AGT Footage from Judges' Callbacks (Full Performance) · Black |
| 6 | PROXIE x SAUCE BKK - ขี้แง (Boys Don't Cry) / Another Sessio | Khác / chưa phân loại | — | PROXIE x SAUCE BKK - ขี้แง (Boys Don't Cry) / Another Session · PROXIE · PROXIE |
| 7 | พระจันทร์ที่ไม่เต็มดวง | Khác / chưa phân loại | — | พระจันทร์ที่ไม่เต็มดวง · Genierock · KLEAR |
| 8 | MAIYARAP feat. SEXSKI - วนวาย ;( / Official MV | Khác / chưa phân loại | — | MAIYARAP feat. SEXSKI - วนวาย ;( / Official MV · MAIYARAP · MAIYARAP |
| 9 | เก็บทรง - FULL「Official MV」 | Khác / chưa phân loại | — | เก็บทรง - FULL「Official MV」 · Genierock · Genierock |
| 10 | อวยพรย้อนจำเป็น | Khác / chưa phân loại | — | อวยพรย้อนจำเป็น · Youd Salavan · YOUD SALAVAN |
| 11 | เพราะพี่รักจริง | Khác / chưa phân loại | — | เพราะพี่รักจริง · iboom music · หนึ่ง บีเคแบนด์ |
| 12 | คะนึงนิตย์ - ปราง ปรางทิพย์ [Official MV] | Khác / chưa phân loại | — | คะนึงนิตย์ - ปราง ปรางทิพย์ [Official MV] · MACHg · Prang Prangthip |
| 13 | ฮู้สึกง่าย - น้ำแข็ง ทิพวรรณ【OFFICIAL MV】 | Khác / chưa phân loại | — | ฮู้สึกง่าย - น้ำแข็ง ทิพวรรณ【OFFICIAL MV】 · น้ําแข็ง ทิพวรรณ · น้ำแข็ง ทิพวรรณ |
| 14 | บ่คือแล้วเนาะ - ปลาย กนกพร【OFFICIAL MV】 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | บ่คือแล้วเนาะ - ปลาย กนกพร【OFFICIAL MV】 · GRAMMY GOLD OFFICIAL · PLAI KANOKPORN |
| 15 | นาฬิกาทราย (sign) (SPECIAL VERSION) | Khác / chưa phân loại | — | นาฬิกาทราย (sign) (SPECIAL VERSION) · Whattheduck · BOWKYLION |
| 16 | Keun Jai (3am call) | Khác / chưa phân loại | — | Keun Jai (3am call) · Mirrr · Mirrr |
| 17 | GAVIN:D x Nap the Nap - นิรันดร์ [IN MY ROOM SESSION] | Khác / chưa phân loại | — | GAVIN:D x Nap the Nap - นิรันดร์ [IN MY ROOM SESSION] · GAVIN:D · GAVIND |
| 18 | Sexski, SIMON - TikToc (Official Music Video) | Khác / chưa phân loại | — | Sexski, SIMON - TikToc (Official Music Video) · S3XSK1 · SEXSKI |
| 19 | เงินมันคม - [Thai Rock / Isan Folk Rock] / "เงินมันคม มันบาด | Khác / chưa phân loại | — | เงินมันคม - [Thai Rock / Isan Folk Rock] / "เงินมันคม มันบาดทุกคนไม่เลือกหน้า" [Official M |
| 20 | PERSES 'Free Wifi' feat. ฮาย อาภาพร - OFFICIAL MV | Khác / chưa phân loại | — | PERSES 'Free Wifi' feat. ฮาย อาภาพร - OFFICIAL MV · gnest_official · gnest_official |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Công nghệ · AI · sản phẩm số | 4 | 12 | google_news (7 dòng), news_outlet (1 dòng), tiktok (1 dòng), x_trends (3 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 3 | 10 | google_news (4 dòng), x_trends (5 dòng), youtube (1 dòng) |
| Chính trị · chính quyền · bầu cử | 2 | 14 | google_news (3 dòng), news_outlet (11 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 2 | 12 | google_news (11 dòng), news_outlet (1 dòng) |
| Tội phạm · pháp lý · điều tra | 2 | 8 | google_trends (1 dòng), news_outlet (7 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 2 | 4 | google_news (3 dòng), news_outlet (1 dòng) |
| Thể thao | 1 | 4 | news_outlet (4 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1 | 3 | news_outlet (3 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 1 | 3 | google_news (3 dòng) |
| Xã hội · dân sinh · hạ tầng · giao thông | 1 | 1 | news_outlet (1 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 1 | 1 | news_outlet (1 dòng) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 1 | 1 | youtube (1 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | อดีตส.ว. ชี้ปมดาต้าเซ็นเตอร์ ไม่ควรเป็นสงคราม ฝ่าย | อดีตส.ว. ชี้ปมดาต้าเซ็นเตอร์ ไม่ควรเป็นสงคราม ฝ่ายเอา-ไม่เอา หนุนรัฐเปิดลงทุน แต่ต้องคุมให้ถูกจุด |
| google_news | สบส.สอบเหตุ "อินฟลูฯ อังกฤษ" เสียชีวิตหลังฉีดเพิ่ม | สบส.สอบเหตุ "อินฟลูฯ อังกฤษ" เสียชีวิตหลังฉีดเพิ่มขนาดอวัยวะเพศ |
| google_news | ตลาดหุ้นยุโรปเปิดลบ หวั่นสงครามอิหร่านหนุนราคาน้ำม | ตลาดหุ้นยุโรปเปิดลบ หวั่นสงครามอิหร่านหนุนราคาน้ำมันสูง : อินโฟเควสท์ |
| google_news | ชาวอเมริกันอ่วม! ดีเซลพุ่งเป็นประวัติการณ์จากพิษสง | ชาวอเมริกันอ่วม! ดีเซลพุ่งเป็นประวัติการณ์จากพิษสงครามอิหร่าน |
| news_outlet | Nepal holds day of mourning as families pray missi | Nepal holds day of mourning as families pray missing still alive · KATHMANDU (NEPAL) - Nepal held a  |
| news_outlet | อิสราเอลโจมตีหมู่บ้านในเลบานอน ดับอย่างน้อย 12 ศพ | อิสราเอลโจมตีหมู่บ้านในเลบานอน ดับอย่างน้อย 12 ศพ · อิสราเอลโจมตีทางอากาศเข้าใส่หมู่บ้านทางตอนใต้ของ |
| news_outlet | อดีตส.ว. ชี้ปมดาต้าเซ็นเตอร์ ไม่ควรเป็นสงคราม ฝ่าย | อดีตส.ว. ชี้ปมดาต้าเซ็นเตอร์ ไม่ควรเป็นสงคราม ฝ่ายเอา-ไม่เอา หนุนรัฐเปิดลงทุน แต่ต้องคุมให้ถูกจุด ·  |
| news_outlet | ศาลไม่ให้ประกันตัว พ.ต.ท.ชนแล้วหนี ทำหนุ่มวัย 16 เ | ศาลไม่ให้ประกันตัว พ.ต.ท.ชนแล้วหนี ทำหนุ่มวัย 16 เสียชีวิต คุมตัวเข้าเรือนจำ · ศาลไม่ให้ประกันตัว พ. |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
