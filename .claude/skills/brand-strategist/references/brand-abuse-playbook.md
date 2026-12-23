# Brand Abuse Detection & Takedown Playbook (Mobile App)

Mobile app dễ bị giả mạo hơn FMCG. Skill chính (SKILL.md) đã liệt kê 3 tầng abuse — tài liệu này hướng dẫn chi tiết cách detect và takedown.

---

## 1. Loại abuse phổ biến

### 1.1 Clone Apps (giả mạo trực diện)
- Cùng tên hoặc tên khác 1-2 ký tự (homoglyph: "Migii" → "Migll", "Mazii" → "Mazil")
- Cùng icon hoặc icon biến thể (đảo màu, thêm chấm)
- Mô tả copy paste 80%+

**Detect:**
- Search trực tiếp tên brand trên Apple App Store + Google Play (mỗi market user đang dùng)
- Tools: AppFigures, AppMagic, data.ai (nếu có), Appknox, FairFigures
- Reverse image search icon trên Google

### 1.2 Trademark Violation trong Metadata
- Đối thủ nhét tên brand mình vào: title, subtitle, keyword field, description
- Đối thủ chạy ASA/UAC bid trên brand keyword

**Detect:**
- Search "[Brand Name]" trên App Store search → app nào hiện ra ngoài app chính?
- Tools ASO (AppFollow, AppTweak, Sensor Tower) → keyword ranking cho brand keyword: app nào đang rank?
- ASA dashboard → check competitor bidding (chỉ nếu có quyền access).

### 1.3 Fake Reviews
- Burst review trong 1-2 ngày, nội dung template, ngôn ngữ máy dịch
- Profile reviewer mới tạo, chỉ review 1 app
- 1★ không kèm lý do hoặc lý do phi lý

**Detect:**
- Review timeline analysis: spike abnormal trong 1-3 ngày
- Text similarity score giữa các review
- Reviewer history: profile trống / 1 app reviewed only

### 1.4 Phishing / Scam ngoài store
- Website giả lookalike (vd: migii-jlpt.io thay vì migii.jp)
- App được bán/share qua link APK ngoài store
- Social account giả mạo dùng logo

---

## 2. Takedown Workflow

### 2.1 Apple App Store
- **Form:** [reportaproblem.apple.com](https://reportaproblem.apple.com) → "Report Suspected Trademark Infringement"
- **Hồ sơ chuẩn bị:**
  - Trademark certificate (đăng ký nhãn hiệu — bắt buộc)
  - Screenshot app vi phạm (hiển thị tên + icon + metadata)
  - Link app store của bên vi phạm
  - Link app gốc của mình
  - Mô tả vi phạm (1 đoạn)
- **Timeline:** Apple thường phản hồi 7-14 ngày

### 2.2 Google Play
- **Form:** [support.google.com/legal](https://support.google.com/legal) → "Trademark complaint" hoặc "Copyright complaint"
- **Hồ sơ:** giống Apple
- **Timeline:** 5-10 ngày, đôi khi nhanh hơn nếu có trademark filing

### 2.3 DMCA Takedown
Áp dụng cho copy nội dung (description, screenshot, video):
- Hosting platform có form DMCA riêng (Apple/Google đều có)
- Cần: bằng chứng quyền sở hữu (copyright registration / created date) + bằng chứng vi phạm

### 2.4 Cease & Desist Letter
- Dành cho vi phạm nghiêm trọng / tái phạm
- Outsource cho luật sư IP — chi phí 200-1000 USD/letter
- Bước này thường đủ để buộc đối thủ gỡ trước khi escalate ra tòa

---

## 3. Phòng ngừa (Brand Protection trước khi bị abuse)

| Action | Khi nào | Owner |
|--------|---------|-------|
| Đăng ký trademark ở các market chính (VN, JP, KR, ID, TH) | Trước launch / năm đầu | Legal |
| Đăng ký domain biến thể (.com, .io, .vn, .jp + typo variants) | Cùng lúc đăng ký domain chính | IT/Legal |
| Đăng ký social handle ở mọi platform — kể cả không dùng | Lúc launch | Marketing |
| Reserve app store name trên cả 2 platform | Lúc launch | Product |
| Brand monitoring tool (Mention, Brandwatch, BrandShield) | Sau khi đạt mid-scale | Marketing |
| Periodic store search ("brand abuse audit") | 1 lần/quý | Marketing |
| Watermark trên screenshot + video độc quyền | Asset creation | Design |
| Education internal team — cách nhận biết clone | Onboarding | Marketing/Legal |

---

## 4. Output trong báo cáo Brand Audit

Khi phát hiện vi phạm, ghi trong PART 4.3 của báo cáo:

```
🚨 BRAND ABUSE FINDINGS

| # | Loại | App/Site vi phạm | Link | Severity | Action đề xuất | Owner |
|---|------|------------------|------|----------|----------------|-------|
| 1 | Clone | "Mazil JP Dictionary" | [link] | 🔴 Critical | Apple takedown form + trademark proof | Legal |
| 2 | Keyword bid | "App X" bid "migii" | [ASA dashboard] | 🟡 Medium | Increase bid để giữ #1 / file vào Apple | Marketing |
| 3 | Fake reviews | 47 reviews 1★ trong 3 ngày | [review IDs] | 🟡 Medium | Report Apple "violation of guidelines" | Marketing |
| 4 | Phishing | migii-jlpt.io | [link] | 🔴 Critical | Domain takedown via registrar + DMCA | IT/Legal |

Severity matrix:
- 🔴 Critical: gây install loss / user nhầm lẫn → fix trong 7 ngày
- 🟡 Medium: cản trở marketing / SEO → fix trong 30 ngày  
- 🟢 Low: chưa gây tổn hại nhưng cần theo dõi → monitor monthly
```

---

## 5. KPI track sau takedown

- Branded search ranking — sau gỡ clone, app gốc có lên #1 không?
- Organic install share — có hồi phục không?
- Negative review rate — có giảm sau xử lý fake reviews?
- Brand sentiment trên social — có cải thiện?

→ Đo lường 4-8 tuần sau takedown để đảm bảo không tái phạm.
