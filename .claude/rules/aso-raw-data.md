---
paths:
  - "Raw Data/UA/ASO/**"
  - "products/*/Raw Data/UA/ASO/**"
---

# ASO Raw Data Structure

> Path-scoped rule — tự nạp khi Claude đụng file khớp glob (đã probe xác nhận). Tách từ CLAUDE.md để giữ core gọn; hiệu lực rule không đổi.

---

### ASO Raw Data Structure

```
Raw Data/UA/ASO/
├── App Store Connect/              # iOS — 1 metric per file
│   ├── Impression/                 # Impression_iOS_{Source}_{period}.csv
│   ├── Install/                    # Install_iOS_{Source}_{period}.csv
│   └── ProductPageView/            # ProductPageView_iOS_{Source}_{period}.csv
│       Source: StoreSearch, Browse, AppReferrer, WebReferrer
│
├── AppTweak/                       # visibility footprint — TotalKW_{Adr|iOS}_{Breakdown}_{Market}_Daily_{YYYY-MM-DD_YYYY-MM-DD}.csv
│                                   # Breakdown: Rank, Volume, BrandType. Đọc README của folder TRƯỚC khi dùng
│                                   # (2 mốc AppTweak đổi cách chấm volume + ngày nhiễm do add keyword list).
│
├── Play Console/                   # Android — PPV+Install+CR combined per file
│   ├── Keyword/                    # PPV+Install_Adr_KW_{Market}_{Daily|Total}_{period}.csv
│   ├── UTM/                        # PPV+Install_Adr_UTM_{Source}_{Daily|Total}_{period}.csv
│   ├── TrafficType/                # PPV+Install_Adr_{Type}_{Daily|Total}_{period}.csv
│   │   Type: Search, Explore, Ads
│   ├── Store/                      # PPV+Install_Adr_Store_{Market}_{Daily|Total}_{period}.csv
│   └── GCS/                        # PlayGCS_{dataset}_Daily_{YYYY-MM}.csv — bulk export, schema KHÁC 4 folder trên
│       dataset: StorePerf_byCountry, StorePerf_byTrafficSource,
│                TotalStoreAcq_byCountry, TotalStoreAcq_byTrafficSource
```

- **Daily**: time series theo ngày, có cột Notes (release events). TrafficType & Store có benchmark peer apps.
- **Total**: tổng hợp toàn kỳ, breakdown theo dimension chính (keyword, UTM source, quốc gia...), có % so với kỳ trước.
- **GCS/**: bản bulk export của Google (`scripts/play_gcs_pull.py`, service account — không cần login). Số khớp tuyệt đối với 4 folder trên nhưng **UTF-8, dấu `.` là THẬP PHÂN** → KHÔNG dùng `parse_vn_number.py`. Trễ hơn UI-export và có thể đứt nhiều ngày; KHÔNG có keyword theo market, crosstab country × traffic source, benchmark CR ngành. `filter_data.py --type aso_android` KHÔNG quét folder này → đọc trực tiếp path. **Nhiều sản phẩm dùng chung bộ kéo:** `--product <MÃ>` / `PROJECT_CODE=<MÃ>` quyết định file rơi vào `products/<MÃ>/…`; tên file không mang mã sản phẩm nên gọi sai mã là ghi sang cây sản phẩm khác. Chi tiết + đánh đổi: `.claude/skills/extractor/references/source-registry.md` §3b.
