# Daily Report Template — Cấu trúc + workflow báo cáo vận hành

> Reference cho `campaign-holder` Stage 8.3 — báo cáo vận hành daily trong lúc campaign chạy.

---

## Workflow báo cáo daily

```
Mỗi leader tự đánh giá + đề xuất
        │ (data từ dashboard + feedback từ execution)
        ▼
Campaign Holder tổng hợp thành report
        │
        ▼
User check LOGIC của báo cáo — [USER GATE 1]
   (kiểm tra data + suy luận hợp lý)
        │
        ▼
Campaign Holder đề xuất next step
        │
        ▼
User check đề xuất — [USER GATE 2]
   (approve action / review / propose khác)
```

Workflow này chạy **mỗi ngày** trong period campaign đang chạy. Có 2 USER GATE mỗi day report.

---

## Cấu trúc daily report

File lưu ở `projects/{campaign-slug}/daily-reports/YYYY-MM-DD.md`.

```markdown
# Daily Report — [Campaign Name] — YYYY-MM-DD

> **Day:** N/Total (Phase: X)
> **Campaign Holder:** [Vị trí - Tên]
> **Data timestamp:** DD/MM HH:MM

---

## 1. Số — Chỉ số theo mục tiêu

### Business KPI (tổng)
| Chỉ số | Target ngày | Actual | % đạt | Cumulative % (so target campaign) | Status |
|--------|-------------|--------|-------|------------------------------------|--------|
| Revenue | 50M | 42M | 84% | 65% (Day 12/21) | ⚠ Below |
| Số đơn | 200 | 180 | 90% | 70% | ⚠ Watch |

### Marketing KPI
| Chỉ số | Target ngày | Actual | % đạt | Cumulative % | Status |
|--------|-------------|--------|-------|--------------|--------|
| Active users | 5k | 5.2k | 104% | 78% | ✓ On track |
| Install | 800 | 750 | 94% | 72% | ⚠ Watch |

### Communication KPI (theo kênh × thị trường — từ Bảng 3 KPI Tracking)
| Kênh | Market | Target ngày | Actual | % đạt | Cumulative % | Status |
|------|--------|-------------|--------|-------|--------------|--------|
| FB Page | VN | 10k reach | 12k | 120% | 85% | ✓ On track |
| TikTok owned | VN | 8k reach | 5k | 62% | 40% | 🔴 Below |
| KOL micro | VN | 15k reach | 18k | 120% | 90% | ✓ On track |
| Meta Ads | VN | 5k reach | 4.8k | 96% | 68% | ⚠ Watch |
| … | … | … | … | … | … | … |

---

## 2. Action — Hiệu quả từng kênh + tỉ trọng đóng góp

| Kênh | Đóng góp % business KPI | Đóng góp % marketing KPI | Trend 3 ngày | Đề xuất leader phụ trách |
|------|--------------------------|--------------------------|--------------|--------------------------|
| FB Page VN | 25% | 30% | ↑ | Giữ pace hiện tại — social-media-leader |
| TikTok VN | 5% | 8% | ↓ | Cần adjust hook — post 2 content mới ngày mai — social-media-leader |
| KOL micro | 35% | 25% | ↑ | Boost thêm 2 KOL nữa nếu budget cho phép — social-booking-specialist |
| Meta Ads | 30% | 30% | → | Optimize creative — ua-leader flag CTR thấp T-3 |
| … | | | | |

### Kênh đạt mục tiêu ✓
- FB Page VN, KOL micro (đóng góp 60% total)

### Kênh chưa đạt ⚠🔴
- TikTok VN: reach chỉ 40% cumulative, cần intervention
- Meta Ads VN: CTR giảm, cần refresh creative

---

## 3. Đề xuất từng leader (leader tự đánh giá)

### social-media-leader
- FB Page: **Tiếp tục plan hiện tại** — content pillar work, tăng frequency tuần cuối.
- TikTok: **Adjust key hook** — hook hiện tại (khoe điểm) đang ít viral. Đề xuất pivot sang hook "nhả vía" — 2 content mới ngày mai, monitor ER 24h đầu.

### ua-leader
- Meta Ads: **Refresh creative** — CTR giảm 30% từ Day 5. Đã brief designer 3 creative mới, launch T+1.

### performance-leader
- Banner in-app: **Giữ nguyên** — CTR 12% (target 10%). Không cần adjust.
- Push noti: **Tăng frequency 1 ngày/lần** cho segment dormant.

### social-booking-specialist
- KOL micro: **Boost 2 KOL nữa** — 2 KOL current đang deliver 120% target. Budget hedge cho phép. Timeline: book trong 2 ngày, live T+3.

---

## 4. Next step Campaign Holder (tổng hợp)

Sau khi tổng hợp 4 leader:

**Action ngày mai (Day N+1):**
1. **HIGH PRIORITY** — TikTok VN pivot hook (social-media-leader lead)
2. **HIGH PRIORITY** — Meta Ads creative refresh launch (ua-leader lead)
3. **MEDIUM** — Book thêm 2 KOL micro (social-booking-specialist lead)
4. **LOW** — Continue plan hiện tại các kênh đạt target

**Cần user quyết định:**
- Budget bổ sung 15M cho 2 KOL micro thêm? (không nằm trong plan gốc)
- Nếu TikTok pivot hook không cải thiện trong 3 ngày → kích hoạt Back-up Plan?

**Signal cần theo dõi ngày mai:**
- TikTok new content ER 24h đầu ≥ 5% → hook mới work
- Meta Ads creative mới CTR ≥ 1.5% → creative refresh work

---

## 5. Trend & Risk

**Trend positive:**
- KOL micro over-delivering (+20%)
- FB Page VN steady growth

**Trend negative:**
- TikTok VN below plan (cumulative 40%)
- Meta Ads CTR decay

**Risk (từ cột 8 Master Plan):**
- Rủi ro "tuyến bài theo mùa vụ không đảm bảo reach" — hiện đang RISK cấp trung, cần theo dõi 3 ngày tới trước khi flag High.

---

## 6. Verdict tổng thể

| Dimension | Status |
|-----------|--------|
| Business KPI cumulative | ⚠ Below plan (70%) |
| Marketing KPI cumulative | ⚠ Watch (75%) |
| Communication KPI cumulative | Mixed — 2 kênh đạt, 2 kênh below |
| Risk level | Medium (1 rủi ro RISK cấp trung) |
| Recommendation | Continue plan + 3 interventions (TikTok pivot, Meta refresh, KOL scale) |

**Kích hoạt Back-up Plan?** Chưa (đợi 3 ngày sau intervention).
```

---

## 2 USER GATE mỗi daily report

### GATE 1 — User check LOGIC (mục 1-5)
Câu hỏi user:
- Data đúng không? (kiểm chứng với dashboard nguồn)
- Suy luận trend + risk hợp lý không?
- Có gì bị bỏ sót không?

Options:
- **Approve logic** → chuyển GATE 2
- **Review** → user chỉ ra data / suy luận sai, skill sửa
- **Reject** → skill viết lại toàn bộ report

### GATE 2 — User check ĐỀ XUẤT (mục 6 Next step)
Câu hỏi user:
- Action đề xuất khả thi không?
- Priority OK không?
- Budget/resource ổn?
- Signal theo dõi đủ chưa?

Options:
- **Approve action** → team execute
- **Review** → user chỉnh action / priority, skill sửa
- **Reject** → skill đề xuất action mới

---

## Frequency & Automation

Daily report chạy **1 lần/ngày**, ideally sáng hôm sau (data ngày N ổn định sau 6-12h).

**Bán automation possibility (tương lai):**
- Data từ dashboard auto-pull qua MCP (play-console, app-store-connect, meta-ads, tiktok-ads)
- Skill compile báo cáo từ data auto-pull + input đề xuất từ 4 leader (send qua Slack/email — hoặc leader tự update daily-report file)
- User check qua UI đơn giản (không cần chat)

**Hiện tại:** Skill compile bằng cách gọi 4 leader qua workflow leader-fanout (mode daily = light-touch, không phải full plan) → Campaign Holder tổng hợp → present qua chat.

---

## Anti-pattern (KHÔNG làm)

- ❌ Daily report chỉ có Số, thiếu Action + Đề xuất + Next step → user không quyết được gì
- ❌ Đề xuất chung chung ("cần tối ưu kênh X") → không action được, phải cụ thể ("refresh creative, launch T+1")
- ❌ Không có Signal theo dõi cho ngày sau → không đo được intervention có work không
- ❌ Kích hoạt Back-up quá sớm (chỉ 1-2 ngày below) → cần ít nhất 3-5 ngày data
- ❌ Skip USER GATE (compile + gửi thẳng team) → user mất control, decision không được duyệt
