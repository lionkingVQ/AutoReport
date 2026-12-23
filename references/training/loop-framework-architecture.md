# Loop Framework — Kiến trúc (build spec)

> **Loại:** Training
> **Cập nhật:** 27/06/2026 | **Nguồn:** Thiết kế Generic Loop Framework cho Marketing Hub (mở rộng từ Content Learning Loop). Spec để build refactor — đã chốt qua các quyết định của Leader MKT - LuongTD.

---

## 1. Mục tiêu
Một bộ khung loop **dùng chung** để: (a) thêm network ads cho content (Meta/TikTok/ASA) = thêm adapter; (b) thêm loop dept khác (ASO, paid-pacing, social) = thêm family. **KHÔNG tạo skill mới mỗi lần.** Mỗi loop bị **ép governance** (verifier có version + audit + measure + gate).

## 2. Mô hình 3 tầng

```
ENGINE (universal — mọi domain)
  state · ngưỡng nén · ledger episodic · playbook semantic · archive · aggregates ·
  HARNESS audit-verifier · orchestrator (1 skill) · registry
└─ FAMILY (domain): content · aso · social · paid-pacing ...
     (chung: "unit" là gì, archetype EVAL, hình dạng APPLY)
   └─ CONTEXT (loop instance) = channel × audience-stage
        (riêng: adapter+filter, VERIFIER, playbook, ledger namespace, gate_level)
```

## 3. CONTEXT — đơn vị tách playbook/verifier (đã chốt: `channel × (new/retarget)`)

**Nguyên lý:** vị trí trên customer journey → mục tiêu khác → "content tốt" nghĩa khác → **verifier khác → playbook phải tách**. Không gộp Meta-TOFU (tạo nhu cầu, intent thấp) với Google-search/UAC (high intent). Tách thêm new-user vs retarget.

→ Mỗi context có **verifier riêng + playbook riêng + ledger riêng**. Verifier metric do người/strategy khai theo funnel (engine không tự suy, vì UAC vốn đa mạng).

## 4. Hợp đồng GOVERNANCE — mỗi loop BẮT BUỘC khai (engine từ chối chạy nếu thiếu)

| Khai | Nội dung |
|---|---|
| `verifier` | tiêu chí chấm + **version + approved_by + approved_date** |
| `audit()` | hook kiểm verifier: trục discrimination, định nghĩa "leak", gold set |
| `measure()` | đo **ground truth** (thực tế chấm lại verifier) |
| `gate_level` | 🟢 tự chạy / 🟡 bán tự động (người gác) / 🔴 giữ tay |
| `hard_stop` | trần chi phí / số vòng |

## 5. Storage + Registry

```
knowledge-base/insights/loops/
  _registry.json                         # context + family + verifier version + gate_level
  content--google-uac--new/              # = loop hiện tại (dời từ content-learning/)
    ledger.csv · loop_state.json · aggregates.json · gold_set.json · verifier_health.md · _archive/
  content--meta--prospecting/   (sau)
  content--meta--retargeting/   (sau)
knowledge-base/frameworks/playbooks/
  content--google-uac--new.md            # = content-winning-playbook.md hiện tại
  content--meta--prospecting.md (sau)
```

`_registry.json` (ví dụ 1 entry):
```json
{ "id": "content--google-uac--new", "family": "content", "channel": "google-uac",
  "stage": "new", "verifier": "capture-v1", "gate_level": "green", "status": "active" }
```

## 6. Code (✅ ĐÃ BUILD 27/06 — flat layout, regression xanh)

```
scripts/loops/
  core.py        # ENGINE: paths(namespace) · state · ledger · upsert · archive
  registry.py    # đọc _registry.json, resolve context → family/verifier/adapter
  loop.py        # CLI 1 cửa + orchestration: --context <id> <run|distill-prepare|distill-finalize|apply|measure|audit> · --list
  family_content.py            # FAMILY content: unit=text, lang, features, build_units, apply, segments
  verifier_capture.py          # VERIFIER high-intent (capture-v1, đã duyệt)
  verifier_tofu.py             # VERIFIER demand-gen (tofu-v0, chờ data Meta)
  adapter_google_ads_content.py  # ADAPTER nguồn: collect + measure
```
*(Dùng flat-with-prefix thay vì subfolder để zero-setup import gọn trên Win/Mac — phân tầng thể hiện qua tiền tố tên file.)*

Engine lo phần CHUNG (gom undistilled, snapshot+archive, đánh dấu distilled, bump cycle, ngưỡng 100, aggregates, scaffold audit, orchestration). Family + verifier + adapter cắm vào qua registry.

## 7. Loop Spec interface (mỗi context khai)
```
context_id, family, channel, stage, namespace, playbook_path
adapter(period, filters) -> list[Unit]        # COLLECT + normalize về unit schema của family
unit_schema                                    # content: text/slot/placement
verifier: { score(units)->units, criteria, version, approved_by, approved_date }
audit(rows) -> report                          # hook kiểm verifier riêng
apply(rows) -> worksheet
measure(applied) -> report                     # ground truth
gate_level, hard_stop
```

## 8. Archetype EVAL (engine không ép 1 khuôn)

| Archetype | Loop | EVAL ra |
|---|---|---|
| Ranking (WIN/MID/CUT) | content, ASO keyword | playbook pattern thắng/thua |
| Monitoring (phát hiện lệch) | paid-pacing, crash/ANR | luật cảnh báo |
| Classification | social audit | taxonomy + điểm chất lượng |

## 9. VERIFIER SPECS

### 9a. CAPTURE — verifier-capture-v1 ✅ ĐÃ DUYỆT (LuongTD, 27/06)
Context high-intent (google-uac·new; sau: google-search, *·retargeting).
- Trục: **cost/chuyển-đổi 50% · CTR 30% · lượng conv 20%**.
- Gate: impr≥500 & clicks≥30 & conv≥10. Bậc WIN/CUT = top/bottom 25%.
- Anti-clickbait: CTR top≥66pct & hiệu-quả-tiền bottom≤33pct → CUT.
- Peer group: market × language × slot. KHÔNG dùng nhãn nền tảng.

### 9b. TOFU — verifier-tofu (đề xuất, chờ data Meta để calibrate)
Context demand-gen (meta·prospecting, tiktok·prospecting).
- **Outcome đo được = ThruPlay (giữ attention), KHÔNG phải conversion.**
- Trục: **cost/ThruPlay 45% · hold-rate (ThruPlay÷3s-view) 35% · ThruPlay-volume 20%**.
- Gate: impr≥2.000 & ThruPlay≥50.
- Anti-bait: hook-rate (3s÷impr) top tertile & hold-rate bottom tertile → CUT ("hook lừa, không giữ").
- **Conversion + outbound-CTR: chỉ THEO DÕI ở MEASURE, KHÔNG chấm** (không trừng phạt content TOFU vì chưa convert).
- Peer group: market × language × **placement** (feed/reels/story) × slot.
- ⚠️ ThruPlay là tín hiệu cấp VIDEO → gán per text-asset kiểu "tham gia" (Dynamic Creative). Metric chính xác + per-asset chốt lúc nối Meta; thiếu → lùi cost/3s-view.
- Hook/hold cấp video thuần → thuộc **family "creative" tương lai**, không nhét vào family content.

## 10. Skill — 1 skill generic
`learning-loop` thành orchestrator: `Skill learning-loop` → chọn context → chạy bước. Thêm context/family KHÔNG đụng skill.

## 11. Migration (refactor — giữ nguyên hành vi content)

| Hiện tại | Về đâu | Lưu ý |
|---|---|---|
| `eval_google_ads.py` | `adapters/google_ads_content.py` (pull) + `verifiers/capture.py` (scorer) | **verifier v1 giữ nguyên giá trị** — chỉ re-scope thành verifier của context `content--google-uac--new` |
| `loop_lib.py` | `engine/ledger.py` + `state.py` (tham số namespace) | |
| `loop_run/distill/apply/measure/audit.py` | `engine/` + subcommand `loop.py` | hành vi giữ nguyên |
| `insights/content-learning/` | `insights/loops/content--google-uac--new/` | dời data 1 lần |
| `content-winning-playbook.md` | `frameworks/playbooks/content--google-uac--new.md` | nội dung giữ nguyên |
| family-level gộp đa nguồn (v1 ý tưởng) | **BỎ** | không gộp playbook xuyên context |

**Regression check sau refactor:** chạy lại `loop_run` + `loop_audit` cho context cũ → số phải khớp y hệt (discrimination, tier counts) trước/sau.

## 12. Scale
- Thêm network content (Meta) = 1 adapter + đăng ký 2 context (prospecting+retargeting) + duyệt verifier (TOFU + capture). KHÔNG skill mới.
- Thêm dept (ASO) = family mới + verifier + context. Chung engine + skill.

## 13. Scope build / không / rủi ro
- **Làm:** tách engine/specs/verifiers/adapters + registry + namespaced storage + CLI 1 cửa + governance contract + dời content thành context đầu tiên.
- **KHÔNG:** đổi verifier capture-v1; nối Meta/TikTok (chưa); build creative-family.
- **Rủi ro:** đổi path data → regression check bằng số bắt buộc.

## 14. Decision log
- 27/06: context key = **channel × (new/retarget)** (LuongTD).
- 27/06: **tách playbook theo context**, không gộp xuyên kênh (LuongTD) — lý do: platform = vị trí customer journey khác nhau.
- 27/06: verifier-capture-v1 **đã duyệt** (cost/conv 50/CTR 30/vol 20).
- 27/06: verifier-tofu = **ThruPlay-led** (45/35/20), conversion chỉ theo dõi (LuongTD) — chờ data Meta calibrate.
- 27/06: thiết kế verifier TOFU ngay (không đợi nối nguồn).
