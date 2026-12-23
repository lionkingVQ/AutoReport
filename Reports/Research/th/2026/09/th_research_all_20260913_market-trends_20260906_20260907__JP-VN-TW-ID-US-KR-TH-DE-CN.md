# Xu hướng thị trường TH — 2026-09-06 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-13  
**Kỳ dữ liệu:** 2026-09-06 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 738 (trong đó 0 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 315/738 (42.7%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u8  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** · **Công nghệ · AI · sản phẩm số** · **Kinh tế · tài chính · giá cả · việc làm**
- Hội tụ đa nguồn cao nhất: **Công nghệ · AI · sản phẩm số** — 6 nguồn độc lập, tổng 35 dòng (google_news (26 dòng), google_trends (1 dòng), news_outlet (1 dòng), tiktok (2 dòng), x_trends (3 dòng), youtube (2 dòng))
- ⚠ **39 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **315/738 tín hiệu (43%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 90/243 (37.0%) | 4/10 | 25/80 (31.2%) | 21/24 | 175/205 (85.4%) | 0/176 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 17/243 (7.0%) | 0/10 | 2/80 (2.5%) | 1/24 | 18/205 (8.8%) | 170/176 (96.6%) |
| Công nghệ · AI · sản phẩm số | 26/243 (10.7%) | 1/10 | 1/80 (1.2%) | 2/24 | 3/205 (1.5%) | 2/176 (1.1%) |
| Kinh tế · tài chính · giá cả · việc làm | 25/243 (10.3%) | 0/10 | 4/80 (5.0%) | 0/24 | 0/205 (0.0%) | 0/176 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 11/243 (4.5%) | 1/10 | 7/80 (8.8%) | 0/24 | 0/205 (0.0%) | 2/176 (1.1%) |
| Thể thao | 9/243 (3.7%) | 1/10 | 8/80 (10.0%) | 0/24 | 1/205 (0.5%) | 0/176 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 15/243 (6.2%) | 0/10 | 1/80 (1.2%) | 0/24 | 0/205 (0.0%) | 1/176 (0.6%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 12/243 (4.9%) | 1/10 | 3/80 (3.8%) | 0/24 | 0/205 (0.0%) | 0/176 (0.0%) |
| Chính trị · chính quyền · bầu cử | 4/243 (1.6%) | 0/10 | 12/80 (15.0%) | 0/24 | 0/205 (0.0%) | 0/176 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 14/243 (5.8%) | 0/10 | 0/80 (0.0%) | 0/24 | 0/205 (0.0%) | 0/176 (0.0%) |
| Tội phạm · pháp lý · điều tra | 4/243 (1.6%) | 1/10 | 8/80 (10.0%) | 0/24 | 0/205 (0.0%) | 0/176 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 2/243 (0.8%) | 1/10 | 5/80 (6.2%) | 0/24 | 1/205 (0.5%) | 0/176 (0.0%) |
| Khoa học · môi trường · vũ trụ | 5/243 (2.1%) | 0/10 | 0/80 (0.0%) | 0/24 | 3/205 (1.5%) | 0/176 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 2/243 (0.8%) | 0/10 | 1/80 (1.2%) | 0/24 | 2/205 (1.0%) | 0/176 (0.0%) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 3/243 (1.2%) | 0/10 | 0/80 (0.0%) | 0/24 | 1/205 (0.5%) | 0/176 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 2/243 (0.8%) | 0/10 | 2/80 (2.5%) | 0/24 | 0/205 (0.0%) | 0/176 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 1/243 (0.4%) | 0/10 | 1/80 (1.2%) | 0/24 | 1/205 (0.5%) | 1/176 (0.6%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 1/243 (0.4%) | 0/10 | 0/80 (0.0%) | 0/24 | 0/205 (0.0%) | 0/176 (0.0%) |
| **Tổng mục quan sát** | 243 | 10 | 80 | 24 | 205 | 176 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | อุตุฯ ฉบับ 2 เตือนฝนตกหนักหลายพื้นที่ ช่วง 8-13 ก.ย. เริ่มที | Thiên tai · thời tiết · tai nạn diện rộng | — | อุตุฯ ฉบับ 2 เตือนฝนตกหนักหลายพื้นที่ ช่วง 8-13 ก.ย. เริ่มที่ "อีสาน" ก่อน |
| 2 | อัปเดตราคาทอง 7 ก.ย. 69 ปิดตลาดราคาลดลง ทองรูปพรรณขายออก 69, | Kinh tế · tài chính · giá cả · việc làm | — | อัปเดตราคาทอง 7 ก.ย. 69 ปิดตลาดราคาลดลง ทองรูปพรรณขายออก 69,350 บาท |
| 3 | Nintendo เตรียมจัด 2 Direct วันที่ 8 และ 9 กันยายน โดยงานแรก | Khác / chưa phân loại | — | Nintendo เตรียมจัด 2 Direct วันที่ 8 และ 9 กันยายน โดยงานแรกฉลองครบรอบ 40 ปี The Legend of |
| 4 | ตำนานปะทะดาวรุ่ง ! "บัลลังก์หมอลำ" จัดเต็ม 2 โชว์ใหญ่ เปิดศึ | Khác / chưa phân loại | — | ตำนานปะทะดาวรุ่ง ! "บัลลังก์หมอลำ" จัดเต็ม 2 โชว์ใหญ่ เปิดศึก 6 หนุ่มโปรไฟล์ปัง ชิงตำแหน่ง |
| 5 | อันดับโลกวอลเลย์บอลชายไทยล่าสุด หลังชนะเกาหลีใต้ ศึกเอเชีย 2 | Thể thao | — | อันดับโลกวอลเลย์บอลชายไทยล่าสุด หลังชนะเกาหลีใต้ ศึกเอเชีย 2026 ทีมชาติไทย พุ่งขึ้นอีก |
| 6 | 3 กระทรวง ยกระดับสาธารณสุขเรือนจำ! เปิดตัวนวัตกรรม “Traffy F | Sức khoẻ · dịch bệnh · y tế | — | 3 กระทรวง ยกระดับสาธารณสุขเรือนจำ! เปิดตัวนวัตกรรม “Traffy Fondue” เฝ้าระวัง-ควบคุมโรคระบา |
| 7 | ดินถล่มในทิเบตยังสูญหายอีก 519 คน เสียชีวิตพุ่งอย่างน้อย 43  | Thiên tai · thời tiết · tai nạn diện rộng | — | ดินถล่มในทิเบตยังสูญหายอีก 519 คน เสียชีวิตพุ่งอย่างน้อย 43 ราย |
| 8 | สนธิ ลิ้มทองกุล แถลงข่าว "เอาประเทศไทยของเราคืนมา" | Khác / chưa phân loại | — | สนธิ ลิ้มทองกุล แถลงข่าว "เอาประเทศไทยของเราคืนมา" |
| 9 | LHSEC มองเงินเฟ้อชี้ชะตาดอกเบี้ย “เฟด” แนะเก็บหุ้น Defense-A | Kinh tế · tài chính · giá cả · việc làm | — | LHSEC มองเงินเฟ้อชี้ชะตาดอกเบี้ย “เฟด” แนะเก็บหุ้น Defense-AI-ทองคำ / ข่าวหุ้นธุรกิจ |
| 10 | ORIENT STAR เผยโฉมเรือนเวลา 3 รุ่น Limited Edition สะท้อนควา | Khác / chưa phân loại | — | ORIENT STAR เผยโฉมเรือนเวลา 3 รุ่น Limited Edition สะท้อนความงามแห่งดวงจันทร์ และช่วงโมเมน |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | weather tomorrow | Thiên tai · thời tiết · tai nạn diện rộng | 500+ bucket | Maui Weather Forecast for September 07, 2026 |
| 2 | กายารี่ | Thể thao | 200+ bucket | การทำนายผลการแข่งขันระหว่างกายารีกับเลชเช: จุดสนใจสำคัญในการแข่งขันระดับสูงสุด |
| 3 | วิมานอากาศ ep 11 | Khác / chưa phân loại | 200+ bucket | วิมานอากาศ Sky Castle Thailand EP.11-12 : &quot;ปาว&quot; ตกจากระเบียงตึกสูง ใครเป็นคนทำ |
| 4 | ช่องวัน | Khác / chưa phân loại | 200+ bucket | &quot;หนุ่ม-แอน-เชอรี่&quot; คว้ารางวัลใหญ่งาน Praew Awards 2026 |
| 5 | โผทหารตุลาคม 2569 | Chiến tranh · xung đột · an ninh quốc tế | 500+ bucket | ตัดจบ โผทหาร &apos;บิ๊กปู&apos; หักดิบ เก้าอี้สุดท้าย &apos;บิ๊กใหญ่&apos; เซอร์ไพรส์ 5 เส |
| 6 | ศาลอุทธรณ์ | Tội phạm · pháp lý · điều tra | 100+ bucket | ‘ศาลอุทธรณ์’พิพากษากลับจำคุก‘อดีตปลัด อบจ.พิษณุโลก-พวก’3 ปี จ้างทำหนังสือฯ‘แพงเกินจริง’ |
| 7 | ภูริพล บุญสอน | Công nghệ · AI · sản phẩm số | 500+ bucket | &quot;บิว&quot; ภูริพล นำทัพกรีฑาไทยลุยเอเชียนเกมส์ 2026 ตั้งเป้าล่าทองวิ่ง 100 ม. ลุ้นทุบ |
| 8 | อินโดนีเซียภูเขาไฟปะทุ | Xã hội · dân sinh · hạ tầng · giao thông | 1000+ bucket | &apos;อานักกรากะตัว&apos; พ่นพิษ! เถ้าภูเขาไฟทำอินโดนีเซียปิดสนามบิน 7 แห่ง กระทบผู้โดยสาร |
| 9 | nathan fielder | Khác / chưa phân loại | 200+ bucket | Nathan Fielder&apos;s Elizabeth Holmes Doc Met With Shock and Awe at Secret Screening |
| 10 | อิสราเอล | Khác / chưa phân loại | 200+ bucket | อิสราเอลโจมตีหมู่บ้านในเลบานอน ดับอย่างน้อย 12 ศพ |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Mayor says US Navy leisure visit created 'new Pattaya image' | Chiến tranh · xung đột · an ninh quốc tế | — | Mayor says US Navy leisure visit created 'new Pattaya image' · The five-day leisure visit  |
| 2 | รัสเซีย-เกาหลีเหนือ จัดพิธีเปิดสะพานรถวิ่ง เชื่อมชายแดน 2 ปร | Chiến tranh · xung đột · an ninh quốc tế | — | รัสเซีย-เกาหลีเหนือ จัดพิธีเปิดสะพานรถวิ่ง เชื่อมชายแดน 2 ประเทศ · ทางการรัสเซียกับเกาหลีเ |
| 3 | ส.กีฬาเทคบอล ประกาศรายชื่อนักกีฬาเข้าร่วม อชก. เริ่มชิงชัย 2 | Thể thao | — | ส.กีฬาเทคบอล ประกาศรายชื่อนักกีฬาเข้าร่วม อชก. เริ่มชิงชัย 20 ก.ย.นี้ |
| 4 | 109 illegal rosewood logs seized in Chiang Rai | Khác / chưa phân loại | — | 109 illegal rosewood logs seized in Chiang Rai · A total of 109 large logs of illegally ha |
| 5 | จีนกระตุ้นเศรษฐกิจ อัดฉีดเงิน 3.6 แสนล้านหยวน เข้าธนาคาร-บ.ป | Chính trị · chính quyền · bầu cử | — | จีนกระตุ้นเศรษฐกิจ อัดฉีดเงิน 3.6 แสนล้านหยวน เข้าธนาคาร-บ.ประกัน · จีนเตรียมอัดฉีดเงินหลา |
| 6 | รมว.สุรศักดิ์ นั่งหัวโต๊ะประชุม Prime Minister’s Youth Cup เ | Chính trị · chính quyền · bầu cử | — | รมว.สุรศักดิ์ นั่งหัวโต๊ะประชุม Prime Minister’s Youth Cup เตรียมชง ครม. จัดต่อเนื่อง 5 ปี |
| 7 | Bodies will be removed from unlicensed jewish cemetery, says | Chính trị · chính quyền · bầu cử | — | Bodies will be removed from unlicensed jewish cemetery, says minister · &nbsp;At least thr |
| 8 | โปรดเกล้าฯ ให้ “อนุทิน” เป็นผู้แทนพระองค์ ร่วมพระราชพิธีพระบ | Chính trị · chính quyền · bầu cử | — | โปรดเกล้าฯ ให้ “อนุทิน” เป็นผู้แทนพระองค์ ร่วมพระราชพิธีพระบรมศพกษัตริย์นอร์เวย์ · พระบาทส |
| 9 | ผู้ว่าฯฉะเชิงเทรา สั่งรื้อสุสานยิว เร่งย้ายศพที่เก็บไว้ ภายใ | Khác / chưa phân loại | — | ผู้ว่าฯฉะเชิงเทรา สั่งรื้อสุสานยิว เร่งย้ายศพที่เก็บไว้ ภายใน 7 วัน |
| 10 | Tokyo's Shinjuku to ban vacation rentals in residential area | Khác / chưa phân loại | — | Tokyo's Shinjuku to ban vacation rentals in residential areas · Tokyo's Shinjuku ward plan |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | อู๋จุน | Khác / chưa phân loại | 764228831 views | 189661 bài đăng; industry IDs: 23000000000 |
| 2 | mlbb100mthb | Khác / chưa phân loại | 83056798 views | 22857 bài đăng |
| 3 | ilovetiktokshop99 | Khác / chưa phân loại | 80254543 views | 84687 bài đăng |
| 4 | คุณยังใช้ AI แค่ถามตอบอยู่ใช่ไหม👀 กั๊กพาไปดู 1 วันจริงๆ ที่ใ | Công nghệ · AI · sản phẩm số | 51298205 views | ไม่เคยกั๊ก · @gakneversitup · Technology & Finance |
| 5 | สูตรแหนมปลาแซลมอนจาก ai #กำลังอิน #dola #ai | Khác / chưa phân loại | 48435565 views | เชฟอิน กำลังอิน · @ins_kamlangin |
| 6 | กดติดตามถ้าคุณอยากจะพัฒนาตัวเอง 🤓❤️ ##talay##dola##ai##แรงบั | Khác / chưa phân loại | 46607435 views | Talay._th · @talay.th |
| 7 | สิงหาคมนี้ไม่มีเหงา เพราะเราคัดมาให้แล้วกับ 10 เรื่องน่าดูใน | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 44076660 views | TikTok Entertainment TH · @tiktokent_th · Music & Entertainment |
| 8 | Epic Music(863502) - Draganov89 | Khác / chưa phân loại | — | video hạng 1 của @gakneversitup |
| 9 | @gakneversitup | Khác / chưa phân loại | — | ไม่เคยกั๊ก · video hạng 1 |
| 10 | เสียงต้นฉบับ - เชฟอิน กำลังอิน - เชฟอิน กำลังอิน | Khác / chưa phân loại | — | video hạng 2 của @ins_kamlangin |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | #ยัวร์ทูบเบอร์Q3 | Khác / chưa phân loại | 15 hours_on_board |  |
| 2 | YOURTUBER Q3 | Khác / chưa phân loại | 15 hours_on_board |  |
| 3 | ENGFA THE BELOVED STAR07 | Khác / chưa phân loại | 15 hours_on_board |  |
| 4 | PRECIOUS TIME CHARLOTTE07 | Khác / chưa phân loại | 15 hours_on_board |  |
| 5 | KONGPHON MINI Q1 | Khác / chưa phân loại | 14 hours_on_board |  |
| 6 | #YourtuberSeries | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 13 hours_on_board |  |
| 7 | Mchoice & Mint Awards 2026 | Khác / chưa phân loại | 12 hours_on_board |  |
| 8 | OFFROAD IFYF PRESSTOUR | Khác / chưa phân loại | 12 hours_on_board |  |
| 9 | The Crow Club Q19 | Khác / chưa phân loại | 12 hours_on_board |  |
| 10 | #HeartboundSeries | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 11 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | SaWaDiKa (Official Music Video) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 3277556 views | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 2 | มีตังค์หมุน | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 890322 views | มีตังค์หมุน · YONIA · YONIA |
| 3 | ไม่รักดีกว่า | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 857971 views | ไม่รักดีกว่า · Z9 · Z9 |
| 4 | นาฬิกาทราย (sign) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 705247 views | นาฬิกาทราย (sign) · Whattheduck · BOWKYLION |
| 5 | บ่มีสิทธิ์ - ธีร์ ทีเร็กซ์ x หยุด สาละวัน  : เซิ้ง/Music 【Of | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 691641 views | บ่มีสิทธิ์ - ธีร์ ทีเร็กซ์ x หยุด สาละวัน  : เซิ้ง/Music 【Official MV】 · SERNG MUSiC OFFIC |
| 6 | ทิ้งกันไม่ได้หรอก | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 585624 views | ทิ้งกันไม่ได้หรอก · แจ๊ส สปุ๊กนิค ปาปิยอง กุ๊กกุ๊ก · JSPKK, แจ๊ส สปุ๊กนิค ปาปิยอง กุ๊กกุ๊ก |
| 7 | เมื่อไหร่จะมี (มีใจให้กัน) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 547188 views | เมื่อไหร่จะมี (มีใจให้กัน) · BLVCKHEART · BLVCKHEART |
| 8 | เพราะพี่รักจริง | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 483300 views | เพราะพี่รักจริง · iboom music · หนึ่ง บีเคแบนด์ |
| 9 | Keun Jai (3am call) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 429564 views | Keun Jai (3am call) · Mirrr · Mirrr |
| 10 | พอได้เสียว - ดิด คิตตี้ / Official MV | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 370234 views | พอได้เสียว - ดิด คิตตี้ / Official MV · ดิด คิตตี้ official · DID KITTY |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Công nghệ · AI · sản phẩm số | 6 | 35 | google_news (26 dòng), google_trends (1 dòng), news_outlet (1 dòng), tiktok (2 dòng), x_trends (3 dòng), youtube (2 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 5 | 207 | google_news (17 dòng), news_outlet (2 dòng), tiktok (1 dòng), x_trends (17 dòng), youtube (170 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 4 | 21 | google_news (11 dòng), google_trends (1 dòng), news_outlet (7 dòng), youtube (2 dòng) |
| Thể thao | 3 | 18 | google_news (9 dòng), google_trends (1 dòng), news_outlet (8 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 3 | 16 | google_news (12 dòng), google_trends (1 dòng), news_outlet (3 dòng) |
| Tội phạm · pháp lý · điều tra | 3 | 13 | google_news (4 dòng), google_trends (1 dòng), news_outlet (8 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 2 | 29 | google_news (25 dòng), news_outlet (4 dòng) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 2 | 16 | google_news (15 dòng), news_outlet (1 dòng) |
| Chính trị · chính quyền · bầu cử | 2 | 16 | google_news (4 dòng), news_outlet (12 dòng) |
| Khoa học · môi trường · vũ trụ | 2 | 8 | google_news (5 dòng), x_trends (3 dòng) |
| Xã hội · dân sinh · hạ tầng · giao thông | 2 | 6 | google_trends (1 dòng), news_outlet (5 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 1 | 14 | google_news (14 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | ดินถล่มในทิเบตยังสูญหายอีก 519 คน เสียชีวิตพุ่งอย่ | ดินถล่มในทิเบตยังสูญหายอีก 519 คน เสียชีวิตพุ่งอย่างน้อย 43 ราย |
| google_news | เซเลนสกีคาดสงครามลากยาวถึงฤดูหนาว หลังเสร็จสิ้นการ | เซเลนสกีคาดสงครามลากยาวถึงฤดูหนาว หลังเสร็จสิ้นการหารือกับทูตสหรัฐฯ |
| google_news | ควันไฟป่าอินโดนีเซียยังวิกฤต กระแสลมพัดข้ามพรมแดนป | ควันไฟป่าอินโดนีเซียยังวิกฤต กระแสลมพัดข้ามพรมแดนปกคลุมเบตงอีกระลอก |
| google_news | ตึก 5 ชั้นถล่มในเดลี ดับแล้ว 1 ศพ คาดสูญหายกว่า 50 | ตึก 5 ชั้นถล่มในเดลี ดับแล้ว 1 ศพ คาดสูญหายกว่า 50 คน |
| google_news | ข่าวฝนถล่มญี่ปุ่น จมน้ำตายคารถยนต์ในอุโมงค์ 1 คน | ข่าวฝนถล่มญี่ปุ่น จมน้ำตายคารถยนต์ในอุโมงค์ 1 คน |
| google_news | ยูเครน พิจารณายกเลิกกฎหมายแบนหนังโป๊ เล็งเก็บภาษีห | ยูเครน พิจารณายกเลิกกฎหมายแบนหนังโป๊ เล็งเก็บภาษีหาเงินซื้อโดรนสู้รัสเซีย |
| google_news | ทรัมป์ทักทายชาวอเมริกัน เนื่องในวันแรงงาน โวรีพับล | ทรัมป์ทักทายชาวอเมริกัน เนื่องในวันแรงงาน โวรีพับลิกันชนะเลือกตั้งถล่มทลาย! : อินโฟเควสท์ |
| google_news | เยอรมนีวางแผนมาตรการป้องกันวินาศกรรม หลังโดรนป่วนส | เยอรมนีวางแผนมาตรการป้องกันวินาศกรรม หลังโดรนป่วนสนามบินเดือนที่แล้ว |
| google_news | สเปนยึดท่าเรือเซวตา วิกฤตผู้อพยพกระทบยุโรป | สเปนยึดท่าเรือเซวตา วิกฤตผู้อพยพกระทบยุโรป |
| google_news | น้ำท่วมไม่อาจขวาง บ่าว-สาวลุยน้ำเข้าพิธีแต่งงาน บร | น้ำท่วมไม่อาจขวาง บ่าว-สาวลุยน้ำเข้าพิธีแต่งงาน บรรยากาศสุดหวาน แม้ม้านั่งไร้แขก |
| google_news | อุตุฯ ฉบับ 2 เตือนฝนตกหนักหลายพื้นที่ ช่วง 8-13 ก. | อุตุฯ ฉบับ 2 เตือนฝนตกหนักหลายพื้นที่ ช่วง 8-13 ก.ย. เริ่มที่ "อีสาน" ก่อน |
| google_news | อดีตส.ว. ชี้ปมดาต้าเซ็นเตอร์ ไม่ควรเป็นสงคราม ฝ่าย | อดีตส.ว. ชี้ปมดาต้าเซ็นเตอร์ ไม่ควรเป็นสงคราม ฝ่ายเอา-ไม่เอา หนุนรัฐเปิดลงทุน แต่ต้องคุมให้ถูกจุด |
| google_news | นายกพัทยาชี้ทหารสหรัฐฯ เยือน 5 วัน เงินสะพัด 100 ล | นายกพัทยาชี้ทหารสหรัฐฯ เยือน 5 วัน เงินสะพัด 100 ล้าน ดันภาพใหม่ “Pattaya Variety” ลบภาพจำเมืองเบียร |
| google_news | สบส.สอบเหตุ "อินฟลูฯ อังกฤษ" เสียชีวิตหลังฉีดเพิ่ม | สบส.สอบเหตุ "อินฟลูฯ อังกฤษ" เสียชีวิตหลังฉีดเพิ่มขนาดอวัยวะเพศ |
| google_news | รัฐบาลตั้งเป้า ‘ระบบประกันภัยพิบัติฯ’ ทำให้เสร็จ ก | รัฐบาลตั้งเป้า ‘ระบบประกันภัยพิบัติฯ’ ทำให้เสร็จ ก.ย. 69 นี้ เผยเบี้ยประกันปีละ 1.55 หมื่นล้าน |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
