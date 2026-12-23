# Build Plan — Skill per-iam (In-App Marketing / Messaging Execution)

> **Cập nhật:** 28/06/2026 | **Yêu cầu bởi:** Leader MKT - LuongTD | **Trạng thái:** PLAN ĐÃ PHẢN BIỆN (verdict needs-fix → đã vá), chờ chốt 3 quyết định trước khi build
> Plan build skill `per-iam` theo kiến trúc Hybrid agents. Đọc kèm [`performance-3skill-architecture.md`](performance-3skill-architecture.md) (§1/§5/§6/§8/§9/§10) — file này là single source of truth ranh giới. Plan dựng từ workflow khảo sát 7 vùng + tổng hợp + phản biện The Evil.

---

## 1. Mục tiêu & bản chất per-iam

per-iam = lớp **EXECUTE kênh giao tiếp** (push + banner/popup + email Phase 2) trong bộ 3 Performance. Thuần vận hành: "Gửi gì, cho ai, lúc nào, qua kênh nào? Kênh chạy hiệu quả không?". **KHÔNG** chẩn đoán hành vi (per-growth), **KHÔNG** quyết kinh tế (per-monet).

**Khác biệt kiến trúc cốt lõi so với per-growth/per-monet:** per-iam **KHÔNG feed Performance Scorecard 100đ** (nó là executor, không sản xuất dimension nào). Vì vậy nó **KHÔNG** chạy qua `performance-specialist-fanout.js`. Thay vào đó có **1 nhánh fan-out RIÊNG** cho Channel Health (`iam-channel-fanout.js`), theo khuôn 1-stage parallel của `ua-attribution-fanout.js`.

---

## 2. Phát hiện then chốt từ khảo sát (chi phối plan)

| # | Phát hiện | Hệ quả |
|---|-----------|--------|
| F1 | `lifecycle-stages.md` **ĐÃ tồn tại** (6 stage thật: New/Activated/Engaged/Lapsed/Subscriber/Churned Subscriber, do per-growth ghi 28/06) | per-iam tiêu thụ segment được **ngay** — KHÔNG còn blocking dependency segment. |
| F2 | per-monet Mode 1 **đã có template** "Brief cho In-App Marketing Specialist" đủ field (offer/timeline/segment/channel priority/freq cap/key message/guardrail) | Contract offer-brief ổn định — per-iam Mode 2 nhận brief được ngay. |
| F3 | Banner execution **đã có tool thật**: `scripts/banner/generate.py` (CLI positional), `server.py` (editor localhost:5111), `data/campaigns/*.json` → CSV Adsinhouse | Mode 1/2/3 (execution) **build & chạy độc lập được ngay**, không chờ data plumbing. |
| F4 🚩 | **CỔNG CHẶN:** events_slim cache là **whitelist** (event_name_union = step trong `ga4_funnels.json` + UQS config + core events), **KHÔNG phải superset**. Đã verify cache **KHÔNG chứa** `Notification_*`/`Banner_*`/`Popup_*`. | **Mode 4 Channel Health KHÔNG chạy được trên cache as-is.** Phải nối data TRƯỚC (xem §6). |
| F5 🚩 | **CỔNG CHẶN param:** cache chỉ kéo param `[ga_session_id, session_engaged, engagement_time_msec, price, revenue, value]` — KHÔNG có `type/notification_id/sale_type/name` | Không breakdown được open-rate theo loại noti / banner theo sale_type. Phải mở rộng param keys. |
| F6 | `performance-specialist-fanout.js` HIỆN còn `retentionThunk` + agentType `per-iam-analyzer` + `RETENTION_SCHEMA`; funnel vẫn trỏ `per-funnel-analyzer` (chưa thành `per-growth-analyzer`) | Đổi tên/retire `per-iam-analyzer.md` **trước** khi per-growth gỡ retentionThunk → fanout cũ gọi agentType không tồn tại = **fail**. Phải giữ file cũ (O1). |
| F7 | `performance-scorecard.md` Dim2 "Retention & Engagement" (20đ) hiện owner = **In-App Marketing Specialist**; sub-metric cộng lại **> 20đ** (bảng đang lệch nội tại) | Gỡ ownership per-iam + reconcile lại sub-weight, KHÔNG chỉ đổi tên owner. |
| F8 | Event GA4 thật có 2 họ: snake_case legacy (`notification_open/shown/dismiss`) vs PascalCase mới (`Notification_Local_*`, `Notification_Remote_*`, có param `type`). Gap `Local_Shown 4.99M` vs `Local_Clicked 11.9K` = 0.24% → nghi lệch dân số instrumentation | Agent phải khử legacy (dùng PascalCase) + verify cohort khớp trước khi tính rate. |

---

## 3. Modes cuối của per-iam (SKILL.md)

| Mode | Nội dung | Phụ thuộc data plumbing? |
|------|----------|:---:|
| **1 — Planning** | Content calendar push + banner/popup định kỳ; áp daily cap + suppression (`noti-frequency-rules.md`); message **direction** per slot (KHÔNG copy); target segment đọc từ `lifecycle-stages.md`. | Không — chạy ngay |
| **2 — Sale Camp Execution** | Nhận brief offer từ per-monet → distribution plan (push 8h/12h/20h + banner all-day) + suppression ngày sale. Thiếu brief → **pushback**, KHÔNG tự đặt offer. | Không — chạy ngay |
| **3 — Banner Setup** | Config banner daily đa thị trường qua `scripts/banner/` → `python scripts/banner/generate.py campaigns/<file>.json output.csv` (positional, KHÔNG flag). Verify banner ID + naming. | Không — chạy ngay |
| **4 — Channel Health Report** | Đo KPI kênh mình phát: push open/CTR/dismiss/opt-out/deliverability + banner/popup impression/click; tách market×platform; PoP-only (YoY=N/A). Chạy qua `iam-channel-fanout.js`. Cấp số cho per-growth correlate push×retention. **KHÔNG feed Scorecard 100đ.** | **CÓ** — chặn bởi F4/F5 |
| Email (Phase 2) | per-iam owner-on-paper email; execution + open/CTR/deliverability = **N/A** tới khi có ESP/CRM + event pipeline. Ghi caveat, **KHÔNG fabricate số**. | Hoãn |

---

## 4. Ranh giới SỞ HỮU vs KHÔNG (chống chồng lấn §6)

**SỞ HỮU (sản xuất):**
- Content calendar push + banner/popup + distribution plan sale camp.
- Suppression / daily cap + **message direction/angle** per slot (angle = chủ đề + mục tiêu thuyết phục + segment, **KHÔNG phải câu chữ hoàn chỉnh**).
- Banner config (`scripts/banner/`) + generate CSV Adsinhouse.
- **Channel Health KPI** (open/CTR/dismiss/opt-out/deliverability + banner/popup impression/click) — operational scorecard riêng, **NGOÀI 100đ**.
- Email owner-on-paper (Phase 2, execution N/A).

**KHÔNG (→ skill khác):**
- Retention D1-D30 outcome + engagement decay + churn → **per-growth** *(đây là phần BỎ khỏi per-iam)*.
- Funnel drop / activation / CR paywall → **per-growth**.
- Aha + lifecycle/segment **definition** → **per-growth** (per-iam chỉ ĐỌC/CHỌN).
- Offer/discount/pricing/ARPPU/LTV → **per-monet** (per-iam NHẬN brief).
- Viết copy hoàn chỉnh → **copywriter** (per-iam ra direction).
- Scorecard tổng + cross-domain + arbitration → **performance-leader**.

---

## 5. Danh sách file (create / modify / retire)

| # | Path | Action | Owner | Chi tiết |
|---|------|:---:|:---:|----------|
| 1 | `.claude/skills/per-iam-specialist/SKILL.md` | modify | Claude | BỎ Mode 3 Retention (section + template Retention Report + Quality Gate Mode 3); sửa frontmatter (bỏ trigger retention/engagement/session-freq, `per-funnel-specialist`→`per-growth`); sửa H1; chuyển retention/engagement OUTCOME từ Sở-hữu sang KHÔNG; thêm email Phase 2; thêm Mode 4 Channel Health; thêm block "Execution path (Hybrid)" đầu file; sửa Data Scan bỏ Retention csv. |
| 2 | `.claude/agents/per-iam-analyzer.md` | **giữ nguyên + flag nợ** | Claude | KHÔNG retire/đổi tên session này (F6/O1). Retire trong đợt đồng bộ với per-growth gỡ retentionThunk. |
| 3 | `.claude/agents/per-iam-channel-analyzer.md` | create | Claude | Agent lá MỚI, chỉ Channel Health. Định nghĩa open-rate đúng (cùng-họ-event Local/Remote, verify cohort), loại ad-network banner (Pangle/AppLovin/Yandex/PAG), khử event legacy snake_case, tách market×platform. name PASS `agent_name_guard` (object=channel, role=analyzer). |
| 4 | `.claude/skills/per-iam-specialist/references/channel-health-contract.md` | create | Claude | Contract RIÊNG (tách khỏi `input-contracts.md` scorecard): Input Readiness Gate + `IAM_CHANNEL_SCHEMA` + tiêu đề rõ "NGOÀI Performance Scorecard 100đ". |
| 5 | `config/iam_channel_events.json` | create | Claude | **Nguồn event channel-health RIÊNG của per-iam** (giữ luật §0: KHÔNG ghi vào `ga4_funnels.json` của per-growth). Liệt kê event push/banner/popup + param cần (type/notification_id/sale_type). |
| 6 | `scripts/ga4_single_pass_extract.py` | modify | Codex | Union thêm `iam_channel_events.json` vào `event_name_union` + mở rộng param keys (type/notification_id/sale_type/name). **Cổng chặn F4/F5.** |
| 7 | `.claude/workflows/iam-channel-fanout.js` | create | Codex | 1-stage parallel per market×platform (khuôn `ua-attribution-fanout.js`), fail-loud status ok/partial/failed, return per_market array. agentType `per-iam-channel-analyzer`. `IAM_CHANNEL_SCHEMA` inline đồng bộ contract (#4). KHÔNG đụng `performance-specialist-fanout.js`. |
| 8 | `knowledge-base/product/noti-frequency-rules.md` | create | Claude | CHƯA tồn tại. Gom priority queue (P3/P4) + daily cap + suppression + buffer ≥3 ngày từ `noti-system.md` + Quality Gate. SKILL đã reference 3 lần → tạo là khớp, gỡ fallback tạm. |
| 9 | `.claude/skills/performance-leader/references/performance-scorecard.md` | modify | Claude | Gỡ **HẲN** 3 dòng push open / session freq / opt-out khỏi Dim2 (= Channel Health, NGOÀI 100đ → về contract #4); GIỮ D1/D7/D30 cho per-growth; reconcile sub-weight Dim2 (đang lệch nội tại); ghi "per-iam Channel Health = operational KPI NGOÀI 100đ"; flag hụt điểm cho O3. |
| 10 | `.claude/workflows/performance-specialist-fanout.js` | (nợ session per-growth) | Codex | KHÔNG sửa ở session per-iam. Chỉ FLAG: gỡ retentionThunk + đổi `per-funnel-analyzer`→`per-growth-analyzer` thuộc session per-growth. |

---

## 6. Cổng chặn DATA cho Mode 4 (phải làm TRƯỚC khi build Mode 4)

> Đây là fix quan trọng nhất từ phản biện: B verify cache phải lên **đầu**, không để cuối.

1. **Xác minh** event push/banner/popup KHÔNG có trong events_slim cache (đã verify: đúng, không có).
2. **Tạo** `config/iam_channel_events.json` (per-iam own) — danh sách event + param.
3. **Codex sửa** `ga4_single_pass_extract.py`: union thêm danh sách này + mở rộng param keys.
4. **Verify** sau khi extract: grep cache part file → có event `Notification_Local_*`/`Banner_*` + cột param `type`/`sale_type` non-null cho ≥1 loại.
5. Chỉ khi (4) pass → Mode 4 + `iam-channel-fanout.js` mới chạy thật. Nếu không, correlation push×retention của per-growth cũng mất nguồn.

**Methodology open-rate (bắt buộc ghi vào agent + contract):** Shown vs Clicked có thể lệch dân số instrumentation (Local_Shown 4.99M vs Clicked 11.9K). Ưu tiên báo **CTR cùng surface/cùng họ + caveat**, KHÔNG báo open-rate tuyệt đối như số chốt nếu chưa khử lệch. Dùng họ PascalCase Local/Remote (có param `type`), loại snake_case legacy.

---

## 7. Tương tác Scorecard

- per-iam **KHÔNG** có dòng nào trong `performance-scorecard.md` (executor).
- Channel Health KPI = **operational scorecard riêng**, sống trong `channel-health-contract.md`.
- performance-leader CÓ THỂ consume số channel-health (qua `iam-channel-fanout` output) để correlate cross-domain — nhận như input tham khảo, **KHÔNG chấm điểm**.
- per-growth tiêu thụ channel-health (open/CTR) để correlate retention — quan hệ sản-xuất/tiêu-thụ hợp lệ.
- Rebalance trọng số 100đ (O3) **thuộc session per-monet** — session per-iam chỉ gỡ ownership + flag hụt điểm, KHÔNG tự quyết trọng số.

---

## 8. Build sequence (đã reorder theo phản biện — cổng data lên đầu)

1. **B0 (Claude) — Cổng data:** verify event channel-health KHÔNG có trong cache (xong). Quyết kiến trúc nạp event qua `config/iam_channel_events.json` (KHÔNG đụng `ga4_funnels.json`/UQS).
2. **B1 (Claude+Codex) — Nối data:** tạo `iam_channel_events.json`; Codex sửa `ga4_single_pass_extract.py` (union + param keys); extract thử 1 tháng; verify event + param có trong cache. *(Đây là cổng khả thi của Mode 4.)*
3. **B2 (Claude)** — Tạo `noti-frequency-rules.md`.
4. **B3 (Claude)** — Tạo `channel-health-contract.md` + `IAM_CHANNEL_SCHEMA`.
5. **B4 (Claude)** — Sửa `SKILL.md` per-iam (bỏ Mode 3, thêm Mode 4 + email Phase 2 + block Hybrid + chốt định nghĩa angle vs copy).
6. **B5 (Claude)** — Tạo `per-iam-channel-analyzer.md` (file MỚI; giữ `per-iam-analyzer.md`).
7. **B6 (Codex)** — Build `iam-channel-fanout.js` (đồng bộ schema với #4). `node --check`.
8. **B7 (Claude)** — Sửa `performance-scorecard.md` (gỡ 3 dòng channel-health khỏi Dim2, reconcile sub-weight, flag O3).
9. **B8 (Claude)** — Nghiệm thu §9 architecture + cập nhật handoff + memory. Restart → chạy thử `iam-channel-fanout` status=ok.

> Nếu chọn **scope Execution-first** (xem §10 Q1): làm B2→B5 (phần Mode 1/2/3 + khung Mode 4) ngay, hoãn B0/B1/B6 (data plumbing + fanout Mode 4) thành đợt sau.

---

## 9. Acceptance (verify được)

- `agent_name_guard.py` PASS với `per-iam-channel-analyzer.md`.
- `node --check iam-channel-fanout.js` không lỗi.
- grep từ-cấm no-bias trong SKILL/agent/KB = 0 hit ở phần số liệu.
- SKILL.md KHÔNG còn `Mode 3`/`Retention Analysis` ở phần Sở-hữu; frontmatter không còn trigger retention/engagement; pointer `per-funnel-specialist`→`per-growth`.
- `noti-frequency-rules.md` tồn tại + đúng KB format; SKILL gỡ fallback tạm.
- `channel-health-contract.md` tiêu đề "NGOÀI Scorecard 100đ" + `IAM_CHANNEL_SCHEMA` khớp 0% lệch field với `iam-channel-fanout.js`.
- `performance-scorecard.md`: per-iam KHÔNG còn chủ feed dimension nào; 3 dòng channel-health đã rời Dim2; tổng vẫn 100 (reconcile 0% lệch); có dòng "Channel Health NGOÀI 100đ".
- open-rate trong agent định nghĩa bằng cùng-họ-event Local/Remote (KHÔNG snake_case legacy); có caveat cohort.
- **(Mode 4)** cache chứa event `Notification_Local_*`/`Banner_*` + param `type`/`sale_type` non-null (grep/dry-run chứng minh).
- Sau restart: `iam-channel-fanout.js` ≥1 market×platform → status=ok, schema đúng, email_channel=N/A + caveat, YoY=N/A + caveat.

---

## 10. Quyết định cần chốt (open questions)

- **Q1 (scope session này):** Mode 4 Channel Health bị chặn bởi data plumbing (Codex nối GA4 extractor). Chọn: **(A)** làm trọn gói cả data plumbing → Mode 4 chạy live ngay session này; **(B)** Execution-first — build Mode 1/2/3 chạy ngay + viết sẵn khung Mode 4, hoãn data plumbing thành đợt sau.
- **Q2 (tên thư mục):** Giữ `per-iam-specialist` (surgical, ít đụng ref) hay rename `per-iam` cho nhất quán `per-growth` (đụng nhiều file ref + hook). Default GIỮ.
- **Q3 (email):** Xác nhận để email ở Phase 2 (owner-on-paper, không build ESP/CRM lần này). Default ĐÚNG.
- **O1 (đã quyết — kỹ thuật):** GIỮ `per-iam-analyzer.md`, tạo `per-iam-channel-analyzer.md` là file mới. Retire deferred sang đợt đồng bộ per-growth.
- **O3 (không thuộc session này):** Rebalance trọng số 100đ — chốt ở session per-monet. Session per-iam chỉ gỡ ownership + flag.

---

## 11. Phân vai Claude ↔ Codex

- **Claude (.md + spec + nghiệm thu):** SKILL.md, `noti-frequency-rules.md`, `channel-health-contract.md` + `IAM_CHANNEL_SCHEMA` (spec), `per-iam-channel-analyzer.md`, `performance-scorecard.md`, `config/iam_channel_events.json`, verify cache (đọc config/script — context lớn), nghiệm thu.
- **Codex (.js + extractor):** `iam-channel-fanout.js`; sửa `ga4_single_pass_extract.py` (union event + param keys). Sandbox `danger-full-access` khi cần `node --check` + extract test.
- Phiên "Chỉ Claude" → Claude tự build .js (degraded, không flag thay-Codex). Phiên hiện tại = **Claude + Codex**.
