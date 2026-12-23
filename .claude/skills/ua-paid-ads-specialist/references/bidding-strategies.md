# Bidding Strategies — Cross-Platform Reference

> Reference cho UA Paid Ads Specialist khi chọn bid strategy, điều chỉnh bid, và xử lý learning phase across platforms.

---

## Mục lục
1. [Cơ chế đấu giá](#co-che-dau-gia)
2. [Bid types theo platform](#bid-types)
3. [Khi nào dùng bid type nào](#khi-nao-dung)
4. [Learning phase](#learning-phase)
5. [Seasonal bidding](#seasonal)

---

## Cơ chế đấu giá

Mọi ad platform đều chạy auction. Hiểu cơ chế giúp bid thông minh hơn:

```
Ad Rank = Bid × Quality Score × Expected Impact
```

- **Bid**: Giá bạn sẵn sàng trả (CPC, CPA, CPM)
- **Quality Score**: Platform đánh giá chất lượng ad (CTR history, relevance, landing page)
- **Expected Impact**: Platform dự đoán ad có tạo action không (click, install, purchase)

→ Creative tốt (Quality Score cao) = bid thấp hơn vẫn thắng. Đây là lý do tối ưu creative TRƯỚC khi tăng bid.

## Bid types theo platform

### Google Ads (UAC/ACi)
| Bid type | Cơ chế | Khi nào dùng |
|----------|--------|-------------|
| Target CPI | Google tự tối ưu để đạt CPI mục tiêu | Campaign mới, muốn kiểm soát cost |
| Target CPA | Tối ưu cho in-app event (purchase, trial) | Campaign mature, có đủ conversion data (>30 events/tuần) |
| Target ROAS | Tối ưu revenue/spend | E-commerce, subscription app có revenue tracking |
| Maximize Conversions | Chi hết budget để maximize install | Khi cần volume, chấp nhận CPI cao hơn |

### Meta Ads
| Bid type | Cơ chế | Khi nào dùng |
|----------|--------|-------------|
| Lowest Cost | Meta tối ưu cost tự động, không giới hạn | Campaign mới, exploration phase |
| Cost Cap | Giới hạn CPA trung bình | Kiểm soát cost mà vẫn cho Meta flexibility |
| Bid Cap | Giới hạn max bid mỗi auction | Kiểm soát chặt, nhưng có thể miss opportunity |
| ROAS target | Tối ưu purchase value | Subscription/IAP app |

### TikTok Ads
| Bid type | Cơ chế | Khi nào dùng |
|----------|--------|-------------|
| Cost Cap | Giới hạn CPA | Kiểm soát cost |
| Lowest Cost | Tự động tối ưu | Exploration, volume play |
| Bid Cap | Max bid per conversion | Strict budget control |

### Apple Search Ads
| Bid type | Cơ chế | Khi nào dùng |
|----------|--------|-------------|
| CPT Max | Giá max per tap | Mặc định — kiểm soát cost per tap |
| CPA Goal | Target cost per install | Campaign mature, có conversion data |

## Khi nào dùng bid type nào

### Phase 1: Launch (tuần 1-2)
- **Dùng**: Lowest Cost / Target CPI thấp hơn benchmark 20%
- **Mục tiêu**: Thu thập data, để platform "học" audience
- **Budget**: Nhỏ ($20-50/ngày)
- **KHÔNG**: Dùng Bid Cap (quá restrictive, platform không học được)

### Phase 2: Optimize (tuần 3-6)
- **Dùng**: Cost Cap / Target CPA
- **Mục tiêu**: Tối ưu cho conversion event quan trọng nhất
- **Budget**: Trung bình, tăng dần 20-30%/tuần nếu CPI ổn
- **Điều kiện**: Cần ít nhất 30-50 conversions/tuần để algorithm hoạt động

### Phase 3: Scale (tuần 6+)
- **Dùng**: Target ROAS hoặc Cost Cap
- **Mục tiêu**: Maximize volume tại CPI chấp nhận được
- **Budget**: Tăng mạnh, nhưng monitor marginal CPI
- **Cảnh báo**: Khi tăng budget > 50% → CPI sẽ tăng 10-30% tạm thời

## Learning Phase

Mỗi platform có "learning phase" — giai đoạn algorithm đang tìm audience tối ưu.

| Platform | Trigger | Thời gian | Hành vi |
|----------|---------|-----------|---------|
| Google UAC | Tạo mới, đổi bid > 20%, đổi budget > 30% | 3-7 ngày | CPI biến động, không ổn định |
| Meta | Tạo mới, đổi bid, đổi audience, đổi creative | 3-7 ngày (50 conversions) | "Learning" status trên dashboard |
| TikTok | Tương tự Meta | 3-5 ngày | CPI cao bất thường → bình thường |
| Apple Search Ads | Tạo mới, đổi bid lớn | 1-3 ngày | TTR/CR không ổn định |

**Quy tắc**: KHÔNG đánh giá performance, KHÔNG thay đổi bid, KHÔNG kill creative trong learning phase. Chờ ra khỏi learning → đánh giá 3-5 ngày ổn định → quyết định.

## Seasonal Bidding

CPM và CPI biến động theo mùa:

| Giai đoạn | CPM trend | Lý do | Hành động |
|-----------|-----------|-------|-----------|
| Q4 (T10-T12) | +30-80% | Holiday shopping, advertisers đẩy mạnh | Tăng bid hoặc giảm volume, focus winning creative |
| Q1 (T1-T2) | -20-40% | Post-holiday, advertisers giảm spend | Cơ hội scale với CPI thấp! |
| Mùa cao điểm của ngành (đọc `knowledge-base/insights/global.md` §Mùa vụ) | +10-20% | Đối thủ cùng ngành cùng đẩy | Tăng bid cho keyword lõi, chuyển creative sang thông điệp mùa vụ. ⚠️ Dùng **tháng cao điểm nhu cầu**, KHÔNG dùng tháng diễn ra sự kiện |
| Summer (T6-T8) | Phụ thuộc market | Travel season ở JP, vacation ở global | Monitor, không assume |

**Quy tắc**: Đặt bid dựa trên LTV, không dựa trên CPI alone. CPI tăng Q4 nhưng nếu users Q4 có LTV cao hơn → vẫn đáng.
