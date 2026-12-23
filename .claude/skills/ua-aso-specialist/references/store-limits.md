# Store Metadata Limits & Specifications

> Reference cho UA ASO Specialist khi cần tra cứu giới hạn ký tự, kích thước asset, và thông số kỹ thuật của từng field trên App Store và Play Store.

---

## Apple App Store

| Field | Ky tu toi da | Indexed? | Ghi chu |
|-------|-------------|----------|---------|
| App Name | 30 | Co | Primary keyword dat dau tot hon. Khong lap voi Subtitle |
| Subtitle | 30 | Co | Bo sung cho Title, secondary keyword. Khong lap voi Title |
| Keyword Field | 100 | Co (AN) | Phan cach bang dau phay, KHONG space sau phay, KHONG lap voi Title/Subtitle (Apple khong index trung) |
| Promotional Text | 170 | Khong | Cap nhat khong can review moi. Dung cho seasonal CTA |
| Long Description | 4,000 | **KHONG** | Apple KHONG index description cho search. Chi anh huong conversion |
| What's New | 4,000 | Khong chinh thuc | Co the chua keyword. Nhieu dev lang phi viet "Bug fixes" |

### Visual Assets — Apple

| Asset | Spec | Ghi chu |
|-------|------|---------|
| Icon | 1024x1024 px | PNG, no transparency, no rounded corners (Apple tu lam) |
| Screenshots | Toi da 10/device type (thuc te hien thi ~8) | Bat buoc: 6.9" iPhone (1290x2796) + 13" iPad (2064x2752). **First 3 hien thi tren search results** — quyet dinh CTR |
| App Preview Video | Toi da 3/ngon ngu | 15-30 giay, H.264, .mov/.mp4/.m4v, max 500MB |

### Luu y quan trong — Apple
- "30-30-100 Rule": Title (30) + Subtitle (30) + Keywords (100) = 160 ky tu indexed. Khong duoc co trung lap giua 3 fields nay
- Keywords: dung dau phay phan cach, KHONG co space ("a,b,c" khong phai "a, b, c"). Moi space thua = 1 ky tu lang phi
- Promotional Text co the thay doi bat ky luc nao ma khong can submit app review moi
- Custom Product Pages: toi da 70/app. Tu 2025 xuat hien trong organic search

---

## Google Play Store

| Field | Ky tu toi da | Indexed? | Ghi chu |
|-------|-------------|----------|---------|
| App Title | **30** | Co | Indexed. Primary keyword + brand. Google ha tu 50 xuong 30 tu 2021 — KHONG con 50 |
| Short Description | 80 | Co | Indexed. Nen co CTA. Hien thi truoc "Read more" |
| Long Description | 4,000 | **CO** | Google Play INDEX description! Keyword density: 2-3% primary, 1-2% secondary. Semantic diversity quan trong |
| App Launcher Name | 30 | Khong | Ten hien thi tren home screen (khac Title) |

### Visual Assets — Google Play

| Asset | Spec | Ghi chu |
|-------|------|---------|
| Icon | 512x512 px | PNG 32-bit, co alpha |
| Feature Graphic | 1024x500 px | JPEG hoac 24-bit PNG. Hien thi khi duoc feature hoac co video |
| Screenshots | Toi da 8/device type | Phone, tablet, Chromebook, Android TV, Wear OS rieng |
| Video | YouTube URL | Khong co gioi han so luong, nhung 1 video chinh |

### Luu y quan trong — Google Play
- Description DUOC index — keyword density QUAN TRONG (khac Apple)
- Ho tro emoji, bullet points, line breaks trong description
- Formatting giup readability + tang conversion
- Short Description (80 ky tu) la "above-the-fold" — phai compelling nhat
- Store Listing Experiments: A/B test native (icon, screenshots, description)
- Custom Store Listings: tuong tu Apple CPP

---

## Khac biet chinh giua 2 Store

| Yeu to | Apple App Store | Google Play Store |
|--------|-----------------|-------------------|
| Description indexed? | **KHONG** | **CO** |
| Keyword field rieng? | **CO** (100 ky tu an) | **KHONG** (dung trong description) |
| Title limit | 30 | 30 |
| Short desc | Subtitle (30) | Short Description (80) |
| Screenshots max | 10 (hien thi ~8) | 8 |
| A/B test native | PPO (Product Page Optimization) | Store Listing Experiments |
| CPP/Custom Listings | 70 pages, organic search tu 2025 | Custom Store Listings |
| In-App Events | Co, indexed | Promotional Content |

---

## Above-the-Fold — Phan hien thi truoc khi user scroll

### Apple App Store (search results)
- Icon + Title + Subtitle + Rating stars + **First 3 screenshots** (ngang)
- Day la tat ca user thay TRUOC KHI tap vao listing
- First 3 screenshots = CTR driver

### Google Play (search results)
- Icon + Title + Developer name + Rating stars + Short description (1 dong)
- Screenshots KHONG hien thi trong search results (chi khi vao listing)
- Short Description (80 ky tu) la yeu to duy nhat "above-the-fold" ngoai title

### Apple App Store (product page, truoc "Read more")
- ~3 dong dau description

### Google Play (product page, truoc "Read more")
- Short Description (80 ky tu) + ~3 dong dau Long Description
