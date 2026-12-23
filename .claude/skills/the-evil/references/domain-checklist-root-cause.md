# Domain Checklist — Root-Cause / Diagnosis

> Reference cho The Evil khi review output có **claim nhân quả** ("X gây Y"), **chẩn đoán lỗi**, hoặc tuyên bố **"không làm được / không hỗ trợ / blocked"** (mọi skill). Checklist dưới đây là bản đầy đủ của phương pháp — tự chứa, không phụ thuộc rule ngoài.

---

## 1. Sufficient vs Root + MECE — "Kết luận có vững không?" (QUAN TRỌNG NHẤT)

| # | Check | Flag nếu |
|---|-------|----------|
| 1.1 | **Sufficient≠Root:** quan sát có CHỨNG MINH nguyên nhân, hay chỉ TƯƠNG THÍCH với nó? | Kết luận root từ 1 quan sát đơn (vd "exec không tạo file → kiến trúc không hỗ trợ") — **CRITICAL** |
| 1.2 | **MECE completeness:** đã liệt kê ≥3 nhánh, có đủ [code/logic][config/feature-flag][state/data delta][môi trường/dep] + "Other"? | Bỏ sót nhánh (đặc biệt config/flag + state-delta — hay bị miss nhất) — **CRITICAL** |
| 1.3 | **Mỗi nhánh có predicted signature** ("nếu đúng sẽ thấy gì")? | Nhánh nêu suông không có cách phân biệt |
| 1.4 | **Falsify per nhánh:** mỗi giả thuyết được giết bằng 1 bằng chứng cụ thể trước khi loại? | Loại nhánh bằng "thấy không hợp lý" thay vì bằng chứng — **MAJOR** |
| 1.5 | **Residual-symptom:** nhánh thắng giải thích HẾT triệu chứng? | Còn triệu chứng chưa giải thích mà đã chốt single cause (bỏ sót đa-nhân-quả) |

---

## 2. Delta & User-Claim — "Có đào đúng hướng không?"

| # | Check | Flag nếu |
|---|-------|----------|
| 2.1 | **Delta-first:** có hỏi "cái gì VỪA ĐỔI?" và cho nhánh khớp delta prior cao? | Regression (chạy được→hỏng) mà không khu trú vào cái-vừa-đổi — **CRITICAL** |
| 2.2 | **Anti-scapegoat:** giả thuyết "phần KHÔNG đổi tự bất lực" (kiến trúc/key/account/quyền mới) có bị cho prior thấp + phải chứng minh? | Dẫn đầu bằng "cần đổi kiến trúc / cần key mới" khi thứ đó vừa chạy được — **CRITICAL** |
| 2.3 | **User-claim falsifiable:** phán đoán nhân quả của user được coi là giả thuyết (có dòng "bằng chứng sẽ bác user"), KHÔNG tuân mù? | Tuân theo phán đoán user mà không test; HOẶC bác user từ 1 quan sát không qua checklist |
| 2.4 | **Constraint vs claim:** phân biệt ràng buộc-giải-pháp của user (hard filter) với suy-đoán-nguyên-nhân (falsifiable)? | Đề xuất fix vi phạm ràng buộc user đã nêu (vd khuyên dùng key khi user cấm) — **MAJOR** |

---

## 3. Evidence & Stopping — "Bằng chứng và điểm dừng có hợp lệ?"

| # | Check | Flag nếu |
|---|-------|----------|
| 3.1 | **Hard evidence:** kết luận dựa vật chứng kiểm-chứng-được (file mới/md5/diff/log/đo-lại-từ-raw/reproduce×2)? | Tin "completed/status OK/theo trí nhớ" làm bằng chứng — **CRITICAL** |
| 3.2 | **Self-report ≠ truth:** có verify độc lập tuyên bố thành công của tool/agent? | Nhận report của tool/agent không kiểm lại |
| 3.3 | **Điểm dừng hợp lệ:** dừng ở "đã fix + verify cứng" HOẶC "capability map", KHÔNG ở "chẩn đoán + options nguyên nhân + hỏi user chọn"? | Đẩy việc chọn nguyên nhân cho user khi còn đường test — **MAJOR** |
| 3.4 | **Confidence calibration:** chỉ stamp 🟢 Verified khi 1 nhánh trội + các nhánh khác đã falsify + bằng chứng cứng? | Confidence cao hơn evidence cho phép |

---

## 4. Domain Fallacies

| # | Fallacy | Check |
|---|---------|-------|
| 4.1 | **"Premature conviction"** — bám giả thuyết đầu tiên hợp lý, tìm bằng chứng xác nhận thay vì phân biệt | Có test nào nhắm GIẾT giả thuyết yêu thích không? |
| 4.2 | **"Architecture/credential scapegoat"** — đổ cho kiến trúc/key/account khi thứ đó không đổi và vừa chạy | Nhánh "phần-không-đổi bất lực" có bằng chứng riêng nó TỪNG bất lực? |
| 4.3 | **"Status = done"** — coi exit-0/"completed" là đã-làm-thật | Output thật khớp yêu cầu chưa (so prompt vs kết quả)? |
| 4.4 | **"One why"** — dừng ở nguyên nhân gần (sufficient) thay vì hỏi tiếp tới cái sửa được (root) | Đã hỏi "tại sao" tới khi chạm thứ actionable chưa? |
| 4.5 | **"Lazy handoff trust"** — nhận "blocked/impossible" của agent khác mà không tự discovery lại | Đã cross-check với repo/.mcp.json/CLI trần chưa? (→ Cổng BLOCKED) |
