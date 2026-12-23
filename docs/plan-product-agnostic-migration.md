# Kế hoạch agnostic-hoá repo

> **Cập nhật:** 02/08/2026 | **Phân tích bởi:** Claude | **Yêu cầu bởi:** Leader MKT - LuongTD
> **Hiện trạng làm căn cứ:** [product-agnostic-audit.md](product-agnostic-audit.md) — 3 lượt quét hợp nhất, 662 file tầng generic, 280 file dính token (42%).
> **Quy trình dựng kế hoạch:** 6 nhóm việc thiết kế song song độc lập → hợp nhất (gỡ 8 trùng lặp, giải 6 mâu thuẫn) → **phản biện Brutal** (chạy lệnh thật kiểm 12 claim, bắt 10 lỗi) → bản này đã sửa cả 10.
> **Trạng thái:** ĐÃ THI HÀNH 02/08/2026 — xem [§0 Trạng thái thi hành](#0-trạng-thái-thi-hành--02082026).

---

## 0. TRẠNG THÁI THI HÀNH — 02/08/2026

> Kế hoạch này **đã được thi hành**, không còn ở trạng thái chờ duyệt. Ghi lại đây thay vì sửa rải rác trong thân bài, để so được kế hoạch với thực tế.

| Phase | Trạng thái | Ghi chú thực thi |
|---|---|---|
| **P0** Cân & cổng | ✅ Xong | `agnostic_census.py` (2,5s, 11 tầng) · `pointer_lint.py` + gold set 20/20 · `agnostic_guard.py` 8/8 ca · 2 check cắm vào cổng commit · P0-1 dọn 79 mục README + 3 MCP server |
| **P1** Sửa cái đang chạy sai | ✅ Xong 8/8 | 5 script social chạy lại được (2.016 post, số dòng/cột khớp tuyệt đối) · 14 đường dẫn tuyệt đối → 5 · `meta_ads_pull` đúng 2 bước · `tiktok_ads_pull` 3 lỗi · dashboard ASO hết ghim ngày · Data Registry tự sinh · funnel/event đọc registry · `setup.py` kiểm đúng key đang chạy |
| **P2** Chặn ghi-ra-ngoài + vệ sinh | ✅ Xong 6/6 | Kênh IG ra registry + chặn đăng nhầm · 3 script đẩy ASO có `--dry-run` · 318 quyền tách 242 dùng chung / 76 local · 34 file lạc chỗ khỏi git · cổng chi phí BQ đọc registry (9/9 test) |
| **P3** Con trỏ + benchmark | ✅ Xong 3/3 | 45 con trỏ gãy → **0** · bộ sinh benchmark khớp bảng chép tay tới từng chữ số · gỡ 3 bảng đo thật + 2 bảng số ngành trong CÙNG commit |
| **P4** Nền registry | ✅ Xong 4/4 | `markets.json` (6 view giữ nguyên thứ tự cũ) · `projects.json` (13 mã + định danh app) · `registry.py` + `registry.mjs` song chiếu · `brand-tokens.json` (brand pack: MẤT 0 · ĐỔI 0) |
| **P5** Định danh app & MCP | ✅ Xong 4/4 | ASC MCP bỏ app id mặc định + bỏ `default` trong schema tool · Play MCP bỏ fallback · 21 script đọc registry · rebuild + commit bundle |
| **P6** Thị trường & engine | ✅ Xong 5/5 | 10 script gom về registry, output **IDENTICAL từng byte** · ngưỡng chi phí về 1 nguồn · ASA có `--project` · bộ luật keyword + campaign ra config |
| **P7** Tầng tri thức | ✅ Phần chính | 28 chỗ danh tính trong 10 SKILL.md · `mazii-context.md` cắt đôi (91% mẫu dùng chung / 9% trùng lặp đã xoá) · mùa vụ trỏ KB sau khi bổ sung dòng phân biệt tháng-thi ≠ tháng-cao-điểm. **Còn lại:** ví dụ minh hoạ (quyết định §4: không sửa tay) |
| **P8** Engine ảnh & app con | ✅ Xong 6/6 | brand token ra file · 48 ảnh **không đụng 1 byte** · thiếu gói OCR thì DỪNG kèm tên gói · ad-composer + aso-workspace |
| **P9** Văn bản luật + khoá cổng | ✅ Xong 4/4 | Rule 4 giữ 141% số từ / 9 mệnh lệnh · CLAUDE.md hết tự vi phạm · **cổng siết lên `block`**, chặn đúng và im lặng trên cây sạch |

**Số đo:** token product-specific ở tầng generic **1.762 → 1.514 lượt (−14%)**, file dính **250 → 228**.
Riêng nhóm nghiêm trọng: định danh app 55 → 17 (−69%) · domain sản phẩm 19 → 5 · đường dẫn tuyệt đối 14 → 5 · con trỏ gãy 45 → **0**.

**Phần cố ý chưa làm** (§4 giữ nguyên): ví dụ minh hoạ trong `copywriter` + `social-media-auditer`, `aso_copy_lint`/`review_tiktok_sheet`/`tiktok_campaign_rules`, `ga4_bq_query`/`sheet_config`/`campaign_sheet_fill`/`build_google_ads_dashboard`, đồng bộ 2 cây skill, hợp nhất tên credentials cũ.
Phần lớn 1.514 lượt còn lại là **neo lĩnh vực** (653) và **tên sản phẩm trong ví dụ** (592) — đúng nhóm quyết định không sửa tay, nay đã bị mốc chỉ-giảm khoá không cho tăng.

**Cách kiểm lại bất cứ lúc nào:**
```
python scripts/agnostic_census.py --baseline    # mốc: chỉ được giảm
python scripts/pointer_lint.py                  # con trỏ gãy mới
python scripts/pointer_lint.py --selftest       # gold set 20 mẫu
python scripts/agnostic_guard.py --selftest     # 8 ca hành vi cổng
python scripts/registry.py && node scripts/lib/registry.mjs
python scripts/repo_consistency_guard.py --scan
```

## 1. Bảng tóm tắt

Ký hiệu lợi ích: 🔴 **hôm nay** (sản phẩm hiện tại đang chịu thiệt) · 🟠 **phòng ngừa** (chưa xảy ra nhưng hậu quả không đảo ngược) · 🔵 **sản phẩm thứ hai / thị trường mới**

| Phase | Mục đích | Việc | Công | Lợi ích |
|---|---|---:|---:|:--:|
| **P0** | **Cân & cổng** — có thước đo tái lập được + chặn nợ mới | 6 | 16h | 🔴 gián tiếp |
| **P1** | **Sửa cái đang chạy sai** — 8 lỗi gây hại mỗi phiên | 8 | 19h | 🔴 |
| **P2** | **Chặn rủi ro ghi-ra-ngoài + vệ sinh** | 6 | 9h | 🟠🔴 |
| **P3** | **Con trỏ gãy + benchmark hết hạn** | 3 | 19,5h | 🔴 (P3-1) · 🟠 (P3-3/4) |
| **P4** | **Nền registry** — 1 nguồn sự thật thị trường/dự án/brand | 4 | 14h | 🔵 |
| **P5** | **Định danh app & MCP** | 4 | 8h | 🔵🟠 |
| **P6** | **Thị trường & engine số liệu** | 5 | 16h | 🔵 |
| **P7** | **Tầng tri thức** — danh tính, mùa vụ, context lạc chỗ | 6 | 17,5h | 🔵 |
| **P8** | **Engine ảnh & app con** | 6 | 14h | 🔵 |
| **P9** | **Văn bản luật + khoá cổng** | 4 | 8h | 🔵 + cơ chế |
| | **TỔNG** | **52** | **141h ≈ 17,5 ngày công** | |

**Cách đọc:** P0–P3 (63,5h) chứa **toàn bộ** phần sinh lợi hôm nay + **toàn bộ** cơ chế chống tái phát. P4–P9 (77,5h) chỉ sinh lợi khi có sản phẩm thứ hai — mà `Raw Data/` hiện có **58 file `_MA_`, 0 file `_MJ_`/`_HA_`**.

---

## 2. Bốn phương án — và khuyến nghị

| | **(A) Làm hết** | **(B) P0–P3** | **(B−) P0+P1+P2+P3-1** ⭐ | **(C) Chỉ cổng + 4 lỗi nặng** |
|---|---|---|---|---|
| Phạm vi | P0 → P9 | P0, P1, P2, P3 đủ | P0, P1, P2 + **chỉ con trỏ gãy** của P3 (hoãn phần benchmark) | P0 + P1-1, P1-3, P1-6, P2-1 |
| Công | 141h ≈ **17,5 ngày** | 63,5h ≈ **8 ngày** | **50h ≈ 6,5 ngày** | 27h ≈ **3,5 ngày** |
| Được gì | Repo chạy được cho sản phẩm 2 trong ~1 tuần thay vì ~1 tháng | Như B− + benchmark tự sinh (hết cảnh chấm creative bằng số cũ không rõ cũ bao nhiêu) | Hết 100% thiệt hại đang xảy ra hôm nay + hết rủi ro ghi-nhầm-ra-ngoài + nợ bị đóng băng | Nợ ngừng tăng; 4 lỗi tệ nhất được vá |
| Mất gì | 17,5 ngày trả trước cho sự kiện chưa có ngày | 13,5h cho việc có nhãn 🟠 (xem lý do bên dưới) | Benchmark trong playbook tiếp tục cũ dần | Con trỏ gãy tiếp tục đốt thời gian mỗi phiên |
| **Rủi ro** | **Cao** — đụng 200+ file trong 3–4 tuần | **Trung bình** — chứa 2/7 rủi ro nghiêm trọng nhất (P1-3 trộn tiền tệ, P1-1 ghi đè file phân loại tay), đã có bước chặn | **Trung bình** — cùng 2 rủi ro trên | **Thấp** |
| Rủi ro bỏ sót | Không | Không | Nếu quý này mở thị trường mới (HK/TH) thì thiếu P4 | Cao nếu mở thị trường mới |

### ⭐ Khuyến nghị: **(B−)** — 50h ≈ 6,5 ngày

Ba lý do:

1. **B− chứa trọn phần "đang chảy máu" và trọn phần "không đảo ngược được".** Mọi hạng mục 🔴 và 🟠 đều nằm trong đó. Phần cắt đi (P3-3/P3-4 benchmark) có nhãn 🟠 chứ không phải 🔴 — vì cả 3 playbook **đã có câu tự-cảnh-báo ngay cạnh bảng số**: `apple-search-ads.md:131` *"Tính lại mỗi kỳ trên file mới nhất"*, `meta-ads.md:96` *"tính lại mỗi kỳ từ spine mới nhất"*, `meta-ads.md:123` *"PHẢI tính lại theo từng market trước khi ra quyết định placement"*. Người dùng playbook không bị dẫn thẳng vào số cũ.
2. **Cổng chặn làm việc hoãn trở nên an toàn.** Đây là khác biệt căn bản với audit 30/07 (đề xuất 9 nhóm, 33 ngày sau chưa nhóm nào được làm). Sau P0, mỗi lần ai đó — kể cả Claude — đưa **thêm** token sản phẩm vào tầng chung sẽ bị hỏi ngay tại chỗ, và tổng nợ bị khoá bằng mốc chỉ-giảm lúc commit. Hoãn ≠ trôi tiếp.
3. **Phần hoãn sẽ tự tiêu dần.** Với cổng bật, file nào được đụng tới trong công việc bình thường sẽ được dọn luôn. 91h còn lại sẽ không bao giờ phải trả nguyên vẹn một lần.

**Biến thể "B−+P4" (64h ≈ 8 ngày):** thêm nền registry nếu quý này **có ý định mở thị trường mới**. Không có P4 thì mở 1 thị trường = sửa tay 19 danh sách rải rác ở 19 file, và `facts_aso_ios.py` sẽ **bỏ qua âm thầm** dữ liệu thị trường mới. Có P4 thì mở thị trường = thêm 1 khối vào 1 file.

**Không khuyến nghị (C)** trừ khi tuần này không ai rảnh — (C) bỏ lại đúng nhóm con trỏ gãy đang đốt thời gian mỗi phiên phân tích paid ads.

---

## 3. Chi tiết từng giai đoạn

### PHASE 0 — Cân & cổng · 6 việc · 16h · 🔴 gián tiếp

Trước khi sửa bất cứ thứ gì phải có (a) cái cân tái lập được, (b) cái cổng để nợ ngừng tăng. Hiện **cả hai đều không tồn tại** — audit đã hứa lệnh `python scripts/agnostic_census.py`, file đó chưa có, nên con số 662/280/2.094 hiện chưa ai tái lập được.

| Mã | Việc | File | Công |
|---|---|---|---:|
| **P0-0** | Danh sách token sản phẩm — thuần dữ liệu | TẠO `config/agnostic_tokens.json` | 0,5h |
| **P0-1** | Dọn nhiễu ở cổng commit | Phân loại 76 script chưa khai báo trong `scripts/README.md`; `config/credentials-registry.md` thiếu 3 MCP server | 3,5h |
| **P0-2** | Census đếm máy + baseline (mốc chỉ-giảm) | TẠO `scripts/agnostic_census.py`, `config/agnostic_baseline.json` | 2,5h |
| **P0-3** | Lint con trỏ gãy | TẠO `scripts/pointer_lint.py`, `config/pointer_lint.json` + **gold set 20 mẫu verify tay** | 4h |
| **P0-4** | Cắm census + con trỏ vào cổng commit, mức `warn` | `config/repo_consistency_checks.json` (+2 object), `scripts/repo_consistency_guard.py` (+2 hàm) | 1h |
| **P0-5** | Hook chặn token **mới** lúc ghi | Đổi tên `skill_creator_agnostic_guard.py` → `scripts/agnostic_guard.py`; `.claude/settings.json` | 4,5h |

**P0-0 tách riêng có lý do:** bản thiết kế đầu để census đọc danh sách token từ file của P0-5, mà P0-5 là việc cuối P0 → vòng tròn không chạy được. Tách danh sách token thành file dữ liệu riêng, cả census lẫn guard cùng đọc.

**P0-1 — đổi cách làm so với bản đầu.** Bản đầu định "viết mô tả cho 76 script còn thiếu, 1h" = 47 giây/script kể cả đọc để hiểu (trong đó có `asa_pull.py` 2.677 dòng). Không thực tế, và **sai hướng**: `scripts/README.md` tự khai *"Root chỉ chứa tool tái dùng nhiều kỳ; one-off → `archive/`"* — viết mô tả cho cả 76 file là **hợp thức hoá** 76 script one-off thành "đang dùng". Cách đúng: phân loại → chuyển one-off sang `archive/<domain>/` (cổng đã bỏ qua `archive`), chỉ mô tả phần thật sự còn dùng.
*Nghiệm thu:* `python scripts/repo_consistency_guard.py --scan` **không in dòng nào chứa "Phát hiện lệch"** *(lưu ý: cổng hiện exit 0 kể cả khi có lệch — nghiệm thu bằng exit code là vô nghĩa, phải bắt theo nội dung in ra; đồng thời sửa guard trả exit ≠0 khi lệch)*.

**P0-2 — Census.** Chỉ dùng thư viện chuẩn Python (không thêm dependency — giữ zero-setup). 11 tầng đúng theo bảng §0.5 của audit, **bao gồm `.agents/skills/` và `tools/`**. Loại `worktrees`, `__pycache__`, `scripts/archive`, `*-workspace`, eval fixture, vùng data/output. Cờ: `--json`, `--by-tier`, `--baseline`, `--fail-on-new`, `--update-baseline`. **Cấm hardcode chữ "mazii" trong chính script kiểm agnostic** — đọc từ `config/agnostic_tokens.json`.
*Nghiệm thu:* (a) chạy 2 lần ra file giống hệt; (b) dòng `skill — SKILL.md` cột File = **36**; (c) tổng lệch ≤2% so với bảng §0.5 của audit — lệch hơn thì **sửa bảng trong audit theo census, trong cùng commit** (một nguồn sự thật); (d) `--fail-over 0` → exit 1, `--fail-over 99999` → exit 0; (e) chạy dưới 3 giây.

**P0-3 — Lint con trỏ gãy.** Ba họ kiểm: (a) **con trỏ file** — chuỗi trong dấu backtick, phân giải nhiều gốc (thư mục file, thư mục skill, gốc repo, `knowledge-base/`, `references/`); (b) **neo mục `§`** — mở file đích kiểm heading có tồn tại (**bắt buộc**, vì 4 con trỏ benchmark trỏ vào `§Benchmark` chứ không phải file); (c) **đích DEPRECATED** — file tồn tại nhưng H1 ghi DEPRECATED (đã bắt được 1 ca thật: `ua-leader/modes/mode-1-health-review.md`).

> **Phải chốt chính sách TRƯỚC khi viết script:** tên-file-trần trong backtick (`` `asc_pull.py` ``) là **hợp lệ** (phân giải theo basename toàn repo) hay **vi phạm**? Chưa chốt thì con số "con trỏ gãy" chạy từ ~0 đến 557 tuỳ chính sách — và mọi ước lượng dựa trên con số đó vô nghĩa. **Khuyến nghị: hợp lệ** (đó là cách viết tự nhiên trong tài liệu), chỉ tính vi phạm khi chuỗi có dấu `/` hoặc phần mở rộng kèm thư mục.

*Nghiệm thu — theo HÀNH VI, không theo con số:* (1) chèn 1 pointer hỏng đã biết → bắt; xoá → hết; (2) chèn 1 tên-file-trần hợp lệ → **không** bắt; (3) chèn 1 neo `§` không tồn tại → bắt; (4) chạy trên **gold set 20 con trỏ đã verify tay** (file + dòng + đích thật, commit kèm script) → **20/20 đúng**. Con số tổng chốt vào baseline sau khi chính sách đã chốt — không đặt con số vào tiêu chí.

**P0-4 — Cắm vào cổng commit, mức `warn`.** **Không** đưa census vào `setup.py`: `setup.py --check` chạy mỗi phiên cho mọi người (hiện 0,88s); thêm 1,1s để in bảng không ai hành động = dạy người dùng bỏ qua cảnh báo môi trường thật.
*Nghiệm thu:* `git diff --stat setup.py` = rỗng; thêm 1 file thử chứa token → cổng bắt; xoá → hết.

**P0-5 — Hook chặn token mới lúc ghi.** Hook `skill_creator_agnostic_guard.py` **hiện có và chưa từng bắn lần nào** — nó loại mọi thứ không phải gọi Skill, tức bỏ lọt đúng cách sửa phổ biến nhất (Write/Edit thẳng vào file). Thêm nhánh Write/Edit + **1 khối matcher mới** `Skill|Write|Edit`.
> ⚠️ **Tuyệt đối không** đổi matcher `Write` hiện có thành `Write|Edit` — khối đó đang chứa `evil_gate_guard`, đổi sẽ kéo cổng The Evil chặn cả thao tác Edit (hành vi chặn mới chưa ai duyệt).

Cốt lõi là **lọc delta**: chỉ hỏi khi lần ghi này **đưa thêm** token chưa có trước đó. Nhờ vậy dọn dẹp/refactor file vốn đã bẩn sẽ không bị hỏi lần nào. Cho phép bỏ qua hợp lệ bằng ghi chú `agnostic-ok: <lý do>` cuối dòng. Fail-open tuyệt đối.
*Nghiệm thu:* bộ 8 ca thử → 8/8 PASS. Ca quan trọng nhất: sửa 1 file references vốn đã bẩn mà không thêm token mới → **im lặng hoàn toàn**.
*Cần khởi động lại Claude Code sau bước này.*

---

### PHASE 1 — Sửa cái đang chạy sai · 8 việc · 19h · 🔴

| Mã | Việc | Triệu chứng đang xảy ra | Công |
|---|---|---|---:|
| **P1-1** | 5 script audit social chết | 4 script văng lỗi thiếu file; `audit_all_social.py` **tạo thư mục rỗng ngoài repo rồi báo thành công**. Sổ tay lệnh vẫn quảng cáo đủ 5 lệnh. *(10 dòng đường dẫn tuyệt đối / 5 file — đã đếm)* | 3h |
| **P1-2** | 4 đường dẫn tuyệt đối trong ETL | `normalize_business_metrics.py`, `xlsx_to_csv_inplace.py`, `xlsx_cleanup_after_csv.py` chỉ chạy trên 1 máy; `community_batch_writer.py` **chết cả trên máy đó** | 1h |
| **P1-3** | `meta_ads_pull.py` bỏ dữ liệu âm thầm | Bỏ mọi tài khoản không phải VND nhưng vẫn thoát mã 0 và vẫn ghi file → lịch chạy tự động không có tín hiệu dừng | 4h |
| **P1-4** | `tiktok_ads_pull.py` 3 lỗi | Ngày kết thúc mặc định **đóng băng ở 05/07/2026** → mọi lần chạy không truyền tay đều thiếu data mới mà không báo | 2h |
| **P1-5** | Dashboard ASO iOS ghim ngày trong tên file | Ghim 2 khoảng ngày; kỳ kéo data kế tiếp là mục keyword trống mà dashboard không báo gì | 1,5h |
| **P1-6** | Bảng Data Registry trong CLAUDE.md sai | Thiếu hẳn `Raw Data/GA4/` và `Raw Data/Product Performance Metrics/`. Vì CLAUDE.md ra lệnh "check registry trước khi ghi không có data" → **đẻ ra Data Gap giả** | 4h |
| **P1-7** | Agent Performance đi tìm data không tồn tại | Workflow bảo agent phân tích 7 funnel, **5/7 đang tắt** trong registry | 2h |
| **P1-8** | `setup.py` kiểm nhầm key | Đòi key App Store Connect **backup** (không có quyền analytics), **không kiểm key đang chạy** → key active mất thì setup vẫn báo OK trong khi MCP iOS đã chết | 1,5h |

**Điểm cần chú ý:**

- **P1-1** ⚠️ *tạo lỗi mới nếu làm ẩu:* sửa xong 5 script sẽ **thực sự** ghi vào `Raw Data/Social Data/Audited/` và đè lên 11 file đang dùng — ít nhất 2 file đã được **phân loại lại bằng tay**. → Mặc định ghi ra `--out` riêng, chỉ đè khi truyền `--overwrite`; sao lưu trước.
  *Nghiệm thu:* chạy `python scripts/audit_all_social.py --out <tmp>` → exit 0 **và sau đó** `test ! -e "D:/eUp/Mazii/Raw Data"` (thứ tự là một phần tiêu chí — thư mục đó vốn không tồn tại nên test đơn lẻ luôn PASS kể cả chưa sửa gì); số dòng + header file mới khớp file đang dùng.
  *Phạm vi đóng:* **chỉ phần đường dẫn**. Phần phân loại Pillar neo JLPT/kanji/anime trong cùng file **để lại** (thuộc P7, nhãn 🔵) — ghi rõ để không hiểu nhầm là đã xong.
- **P1-3** ⚠️ **thứ tự 2 bước bắt buộc.** Bước 1 **chỉ** thêm cột `currency` + điền ngược cho các dòng đã có. Bước 2 mới nới bộ lọc và bắt dừng khi 1 lần chạy gom 2 loại tiền. Đảo thứ tự = cộng chi phí VND với USD vào cùng ô, sai ~26.000 lần và **trông vẫn hợp lệ**. 2 commit tách rời.
  *Nghiệm thu:* chạy kỳ đã đóng trước/sau → số dòng bằng nhau, tổng chi phí bằng nhau tới 2 chữ số, cột mới đúng bằng `{'currency'}`.
- **P1-6:** viết `scripts/data_registry_scan.py` sinh bảng tự động vào `knowledge-base/data-notes/data-registry.md`; CLAUDE.md **giữ nguyên văn** câu mệnh lệnh "BẮT BUỘC đọc trước khi viết report", chỉ bảng bị dời.
- **P1-8:** bỏ danh sách credentials cứng, suy từ `.mcp.json` + 1 file phụ.
  *Nghiệm thu:* tạm đổi tên key đang chạy → `setup.py --check` phải **báo lỗi đúng tên key đó**; đổi lại.
- **Mọi thay đổi `.gitignore` gom về P2** (1 commit duy nhất) — bản đầu để P1-8 và 2 hạng mục P2 cùng sửa file này ở 2 phase chạy song song → xung đột.

---

### PHASE 2 — Chặn rủi ro ghi-ra-ngoài + vệ sinh · 6 việc · 9h · 🟠🔴

| Mã | Việc | Vì sao | Công |
|---|---|---|---:|
| **P2-1** | Bỏ 2 mã tài khoản Instagram khỏi mã đăng bài | Hàm đăng bài chỉ kiểm "có mã" chứ không kiểm mã hợp lệ — 1 lần truyền nhầm là bài lên nhầm trang công khai | 1,5h |
| **P2-2** | Thêm chế độ thử (`--dry-run`) cho 3 script đẩy ASO | 3 script này **sửa thẳng tên/mô tả/từ khoá app trên App Store**, hiện **không có chế độ thử nào** | 1,5h |
| **P2-3** | Bỏ track `.claude/settings.local.json` | Đang bị git track, chứa positioning + giá sale + 126 tên miền nghiên cứu đối thủ + đường dẫn máy cũ | 2,5h |
| **P2-4** | Dọn 34 file lạc chỗ ở gốc repo (~13 MB) + gom `.gitignore` | `google_ads_pull.py` bản gốc repo là **bản duy nhất còn trong git** — trái chính sách "Google Ads luôn gitignore" | 1,25h |
| **P2-5** | Gộp 2 nơi ghép link banner + sinh file lịch tuần từ config | 2 bản sao cùng công thức / 5 mã lịch chép tay trùng config | 1,25h |
| **P2-6** | **`bq_query_guard.py:39-40` — cổng chi phí BQ nhận diện bằng regex dataset cứng** | Dataset khác **đi thẳng qua cổng** → query BQ không bị hỏi → hoá đơn. Đây là cơ chế tiêu tiền, không phải tài liệu | 1,5h |

**Điểm cần chú ý:**
- **P2-2 chỉ làm phần chế độ thử**, không đụng nội dung. Toàn bộ nghiệm thu chạy ở chế độ thử.
- **P2-3 thứ tự bắt buộc + đã sửa ước lượng:** file có **329 dòng / 318 quyền / 3 thư mục phụ** (audit ghi "41 dòng" là sai). Bỏ track = người pull về mất 318 quyền → **bị hỏi quyền liên tục = phá zero-setup**. Phải chuyển nhóm quyền an toàn sang `.claude/settings.json` và **chạy thử 1 phiên thật** TRƯỚC khi bỏ track.
  *Nghiệm thu:* chạy 10 lệnh thường dùng sau khi untrack → **số lần bị hỏi quyền = 0**. Không nghiệm thu bằng "đã chuyển".
- **P2-4** đã kiểm trước khi đề xuất xoá: `_composite_test/` mồ côi → xoá được; 12 ảnh gốc màn hình app là **đầu vào không tái tạo được** → **di chuyển**, không xoá; `google_ads_pull.py` bản gốc **giống hệt** (md5 khớp) bản trong `scripts/` → xoá không mất mã.
- **P2-6** là hạng mục bổ sung sau phản biện — bản đầu bỏ sót đúng một cơ chế đang có lỗ, trong khi tự tuyên bố "ưu tiên cơ chế hơn danh sách".

---

### PHASE 3 — Con trỏ gãy + benchmark hết hạn · 3 việc · 19,5h

| Mã | Việc | Công | Lợi ích |
|---|---|---:|:--:|
| **P3-1** | Sửa toàn bộ con trỏ gãy | 6h | 🔴 |
| **P3-3** | Bộ sinh benchmark tự động + KB `paid-ads-benchmarks.md/.json` | 11h | 🟠 |
| **P3-4** | Gỡ 4 bảng benchmark khỏi playbook + **gỡ bảng số ngành trong `google-ads.md`** + sửa 4 con trỏ `§Benchmark` | 2,5h | 🟠 |

**P3-1.** Ba cụm nặng nhất **đang đốt thời gian mỗi phiên phân tích paid ads**: `ua-paid-ads-specialist/SKILL.md:537` trỏ `Raw Data/Paid Ads Data/` (đường thật `Raw Data/UA/Paid Ads/Cleaned/`) → skill kết luận "không có data" rồi đi kéo lại thứ đã có; `:729` trỏ thư mục KPI không tồn tại; 11 vị trí trỏ 2 file Peer Voice nằm ở gốc repo chứ không trong thư mục skill.
Chia 3 kiểu, **không sửa đồng loạt bằng lệnh thay thế hàng loạt**: (a) đích tồn tại sai đường → sửa đường; (b) đích đổi tên → **mở file đích xác nhận nội dung khớp** rồi mới trỏ; (c) đích không còn → **không bịa đường mới**, xoá lời hứa khỏi skill và ghi rõ dùng gì thay thế.
> **Đã gỡ một phụ thuộc giả:** bản đầu để lại 3 con trỏ `brand-tokens.json` như "nợ đã biết" chờ P8 đóng, và đóng khung tiêu chí quanh con số `BROKEN: 3`. Kiểm thực tế: cả 3 mô tả một **file override tuỳ chọn** và `resolve_brand_pack.py:530` xử lý đúng như vậy (`if override_path.is_file()`). Đây **không phải con trỏ gãy** → cho vào allowlist ở P0-3, xoá phụ thuộc P4→P3, mọi tiêu chí về `BROKEN: 0`.

*Nghiệm thu:* `python scripts/pointer_lint.py` → `BROKEN: 0`; `grep -rn "Raw Data/Paid Ads Data\|Project Information/" .claude/skills` → 0.

**P3-3 — Bộ sinh benchmark (11h, đã sửa từ 6h).** Hôm nay 4 bảng benchmark trong playbook là **bảng chép tay**, và `SKILL.md` + `campaign-scoring.md` ra lệnh dùng chúng làm chuẩn chấm. Viết `scripts/paid_benchmarks_build.py` **import lại hàm nạp/tính của chính các engine** (không viết lại công thức — viết lại là sinh nguồn số thứ hai). Mọi dòng mang `n_days` + cờ `low_volume`. File `.md` mang dấu "TỰ SINH — sửa tay sẽ bị ghi đè" + mã kiểm.
> **Vì sao 11h chứ không 6h:** Google **chưa từng có bảng đo thật** — `google-ads.md:83-85` chỉ có số ngành mượn ("Benchmark (Education app)", CPI JP $3-8…). Bộ sinh không "import lại hàm" ra được thứ chưa ai định nghĩa: phải chọn chiều cắt, chọn định nghĩa install, đối chiếu BM. Đó là **công phân tích mới** (+4-6h), không phải công trích xuất. Ba engine còn lại cũng có schema rất lệch nhau (ASA 5 dòng × 5 metric; Meta **3 bảng**; TikTok 2 bảng × 11 metric gồm hook/hold/completion).

*Nghiệm thu:* (a) đủ 2 file, đủ 4 kênh, mọi dòng có `n_days`; (b) **đối chiếu 3 dòng ASA với kết quả in ra của chính engine → lệch ≤0,5%**; (c) chạy lại lần 2 → mọi con số giữ nguyên; (d) sửa tay 1 ký tự → thoát lỗi.

**P3-4 — Gỡ bảng.** ⚠️ **Chỉ làm sau khi P3-3 xanh.** Thay mỗi bảng bằng 3–5 dòng **phương pháp** + 1 dòng trỏ KB. **Giữ nguyên** 3 câu tự-cảnh-báo đã có (chúng là phương pháp, không phải số).
> ⚠️ **Bước bắt buộc trong CÙNG commit:** gỡ/đánh dấu luôn bảng số ngành `google-ads.md:83-85`. Nếu không, sau P3-4 **bảng benchmark duy nhất còn lại trong playbook là bảng số ngành mượn** — đúng thứ commit `0a09d8b` (29/07) vừa bỏ đi, tức lật ngược một cải thiện đã có.

*Nghiệm thu:* `python scripts/pointer_lint.py` vẫn `BROKEN: 0` (chứng minh 4 con trỏ `§Benchmark` không gãy — đây là chỗ kiểm neo mục của P0-3 trả tiền); `grep -n "Education app" .claude/skills/ua-paid-ads-specialist/references/google-ads.md` → 0.

---

### PHASE 4 — Nền registry · 4 việc · 14h · 🔵

| Mã | Việc | Công |
|---|---|---:|
| **P4-1** | Bộ đọc dùng chung `scripts/registry.py` + bản Node `scripts/lib/registry.mjs` | 3h |
| **P4-2** | `config/markets.json` (nhiều view) + 3 pilot chuyển đổi | 4h |
| **P4-3** | `config/projects.json` (13 mã, khoá theo mã) — thay `powerbi_projects.json` | 3h |
| **P4-4** | `references/product-info/brand-tokens.json` + mở hợp đồng brand pack | 4h |

**Nguyên tắc chung:** thứ tự tìm giá trị là **biến môi trường → registry → BÁO LỖI RÕ RÀNG**. Không có tầng thứ tư là giá trị mặc định của sản phẩm hiện tại.

> ⚠️ **Ràng buộc zero-setup (bổ sung sau phản biện):** `config/projects.json` phải mang **cả `asc_app_id` / `play_package` / `adam_id` / `org_id`**, không chỉ 13 mã đặt tên campaign. Lý do: 14 script Python/mjs (`asc_pull.py:40`, `asc_cpp_screenshots.py:362`, `asc_inapp_event.py:453`, `sensortower_pull.py`…) **không đọc `.mcp.json`** — nếu registry không mang app id và cũng cấm tầng mặc định thì chúng **chết trên bản clone sạch**. File phải được **commit**.
> *Nghiệm thu zero-setup:* `git clean -xdf && python setup.py && python scripts/asc_pull.py --dry-run` → chạy được, không phát sinh thao tác tay.

**P4-2 — ba cái bẫy đã biết:**
1. 5 script đang khai **3 thứ tự thị trường khác nhau** (`extract_bm_period.py:44` = JP,VN,TW,ID,US,Other,Total · `anomaly_scan.py:21` = JP,TW,VN,ID,US · `parse_busmetrics_v2.py:255` = JP,VN,ID,TW,US,Other). Đổi sang thứ tự chung sẽ đổi thứ tự cột/dòng mọi báo cáo. → Mỗi pilot **so từng byte output trước/sau**; script cần thứ tự riêng thì tự sắp tại chỗ.
2. `Other` và `Total` **không phải thị trường mà là nhóm gộp**. Để lẫn là mọi vòng lặp đếm `Total` thành 1 thị trường → **nhân đôi số, không crash**. → Gắn nhãn `tier: bucket`, bộ đọc mặc định chỉ trả `tier=core && active`.
3. Trình duyệt không đọc được file config → thêm 1 đường lấy dữ liệu cho trang web nội bộ.

**P4-3** ⚠️ xoá `config/powerbi_projects.json` làm gãy 2 script kéo Business Metrics hằng tháng → chuyển 2 nơi đọc trong **cùng commit**, nghiệm thu bằng chạy thật chế độ thử.
**P4-4** ⚠️ cơ chế trộn cấu hình hiện bỏ qua **lặng lẽ** khoá gõ sai → thêm cảnh báo "khoá không nhận diện". Nghiệm thu: so brand pack trước/sau → **chỉ được THÊM, cấm MẤT hoặc ĐỔI**.

---

### PHASE 5 — Định danh app & MCP · 4 việc · 8h · 🔵🟠

| Mã | Việc | Công |
|---|---|---:|
| **P5-1** | MCP App Store Connect: bỏ app id cứng → biến môi trường bắt buộc | 2h |
| **P5-2** | MCP Play Console: bỏ tên gói dự phòng | 45p |
| **P5-3** | 14 script + 5 chỗ mã dự án mặc định → đọc registry | 4h |
| **P5-4** | Cổng chặn "quên đóng gói lại" | 1,25h |

**P5-1** ⚠️ **thứ tự 2 commit, đảo là gãy MCP cho cả team.** Commit A **chỉ** thêm biến môi trường vào `.mcp.json` (bản đóng gói cũ bỏ qua biến lạ → an toàn). Commit B mới sửa nguồn. Phải xoá cả **trường mặc định trong khai báo tool** (dòng 838-839), không chỉ hằng số — giữ lại thì client vẫn tự điền app id cũ. Nhóm tool bị phủ gồm **đổi giá gói/đăng ký** → xếp 🟠.
**P5-4** chặn lỗi dễ mắc nhất của phase: sửa nguồn MCP mà quên đóng gói lại → người pull về vẫn chạy bản cũ (vi phạm ƯU TIÊN SỐ 1).
*Nghiệm thu:* `grep -n 933081417 tools/asc-mcp/src/index.ts` → 0; bản đóng gói nằm trong commit B; sau restart MCP vẫn trả đúng app; chạy với biến môi trường rỗng → **câu lỗi rõ ràng**, không im lặng trả app cũ.

---

### PHASE 6 — Thị trường & engine số liệu · 5 việc · 16h · 🔵

| Mã | Việc | Công |
|---|---|---:|
| **P6-1** | Gom 19 danh sách thị trường về registry — **4 đợt nhỏ** | 5h |
| **P6-2** | 4 engine phân rã funnel: thêm `--project` cho ASA, gom tiền tệ + ngưỡng chi phí về 1 chỗ | 4h |
| **P6-3** | 2 file dashboard: mã dự án trong logic quyết định phạm vi thị trường | 2h |
| **P6-4** | **`keyword_demand_classify.py:24-52`** — `THEME_RULES` neo Brand=/mazii/, loại Migii, theme JLPT/Kanji/Kana | 2h |
| **P6-5** | **`asa_pull.py`** (2.677 dòng) — `PROJECT_NAME_SUBSTRINGS`, adamId/orgId, taxonomy JLPT, assertion "Mazii-only" | 3h |

P6-4 và P6-5 là **hai finding mức nghiêm trọng của audit bị bản đầu bỏ sót**. P6-4 đặc biệt đáng chú ý: sản phẩm khác **phân loại sai 100% mà không báo lỗi**.

**P6-1 là bước dễ đẻ lỗi mới nhất trong cả kế hoạch** → làm sau cùng trong nhóm registry, chia 4 đợt, mỗi đợt 1 commit + 1 lần so số liệu. Lý do: 19 danh sách **không cùng nghĩa** (có cái thêm `Other`/`Total`, có cái là tên tiếng Pháp, có cái là nhãn tiếng Việt). File nào có view riêng không dùng lại ở đâu khác → **giữ tại chỗ**, chỉ thêm chú thích.
**P6-2 lưu ý đã kiểm:** ASA **đang xử lý đúng tiền tệ rồi** (`--min-spend-abs default=40.0`, help ghi "min spend USD (default $40 ~ 1M VND)") — **đừng "sửa" phần đang đúng**. Việc thật: ngưỡng chi phí Meta/TikTok đặt ở **2 nơi mỗi file** (meta `763`+`1138`, tiktok `476`+`783` — đã đếm), và ASA thiếu `--project` nên tên file ghim cứng 3 chỗ.
**P6-3** ⚠️ 2 file dashboard có đoạn mã **trùng nhau từng dòng**; sửa 1 quên 1 làm tab ASA và tab Google hành xử khác nhau mà **không crash** → cùng 1 commit.
*Nghiệm thu chung:* 3 engine in ra kết quả **IDENTICAL** trước/sau; `extract_bm_period` + `anomaly_scan` + `filter_data` cho file giống hệt.

---

### PHASE 7 — Tầng tri thức: skills & references · 6 việc · 17,5h · 🔵

| Mã | Việc | Công |
|---|---|---:|
| **P7-1** | Gỡ kẹt đồng bộ 2 cây skill cho riêng `visualizer` | 1h |
| **P7-2** | ~31 dòng danh tính/persona/positioning trong 15 SKILL.md | 4h |
| **P7-3** | 35 dòng mùa vụ ngành viết thành luật → 1 neo KB duy nhất | 2h |
| **P7-4** | Tách file context lạc chỗ (517 dòng) — **cắt đôi, không chuyển nguyên khối** | 2h |
| **P7-5** | Hồ sơ 5 thị trường + ngưỡng thẩm mỹ → KB | 7h |
| **P7-6** | **Đổi tên `peer-voice-vn-mazii-community-examples.md` + sửa 6 điểm trỏ tới nó** | 1,5h |

> **Tiêu chí nghiệm thu đã sửa.** Bản đầu đặt `grep -ri mazii .claude/skills/*/SKILL.md = 0`. Kiểm thật: 50 dòng / 15 file, trong đó chỉ ~31 dòng là danh tính (đúng scope), ~15 dòng là **ví dụ minh hoạ copy** (mà §4 dưới đây quyết định **không sửa**), và 4 dòng là **tên file có thật**. Tiêu chí `= 0` tự mâu thuẫn với chính quyết định của kế hoạch.
> **Tiêu chí đúng:** `grep -rn mazii .claude/skills/*/SKILL.md | grep -v "agnostic-ok:" | grep -v "peer-voice-vn-mazii"` = 0, cộng danh sách đúng 15 dòng ví dụ được miễn trừ khai trong `config/agnostic_tokens.json`. P7-6 xử lý phần tên file (rename + 6 điểm trỏ, đang bị trỏ từ 5 file tầng generic + `research-scout.md` + `copywriter/README.md`).

**P7-2** ⚠️ *rủi ro làm skill ngừng tự bật:* 2 file có tên sản phẩm nằm trong **dòng mô tả đầu file** — đó là cơ chế định tuyến, không phải văn xuôi. Chỉ bỏ đúng cụm tên sản phẩm, giữ 100% cụm kích hoạt.
**P7-3** ⚠️ *có thể lật ngược luật đấu giá:* repo đang chứa **2 mô hình mùa vụ trái nhau** — 3 file ghi "mùa vụ tháng 7, tháng 12", 3 file khác ghi "cao điểm tháng 4–6 và 9–11, đáy tháng 7–8". Chọn nhầm rồi viết thành 1 neo = **tăng giá thầu đúng vào tháng đáy**. Bản đúng đã có trong KB (tháng **thi** ≠ tháng **cao điểm nhu cầu**) → bổ sung 1 dòng phân biệt TRƯỚC khi sửa 35 dòng kia.
**P7-4** ⚠️ 73% file đó (380/517 dòng) là **5 mẫu output dùng được cho mọi sản phẩm** — xoá nguyên khối là mất tài sản. Cắt đôi: phần mẫu ở lại tầng chung; phần riêng gộp vào thư mục dự án **chỉ merge phần THIẾU**, in danh sách mâu thuẫn cho người quyết (đúng luật Surgical Edits).
**P7-5** ⚠️ hồ sơ 5 thị trường trong skill **trùng lấn** mục đã có trong KB. Ghi đè = mất insight cũ; chép thêm = 2 câu trái nhau. → Đối chiếu từng gạch đầu dòng.

---

### PHASE 8 — Engine ảnh & app con · 6 việc · 14h · 🔵

| Mã | Việc | Công |
|---|---|---:|
| **P8-1** | Nền ảnh ASO: chữ chìm + bảng màu + mô tả persona → đọc `brand-tokens.json` | 3h |
| **P8-2** | Bộ giải brand pack: tên font, alias màu → `brand-tokens.json` | 1,5h |
| **P8-3** | 6 chỗ mã màu thương hiệu cứng trong giao diện 2 công cụ nội bộ | 1h |
| **P8-4** | 2 danh sách ngôn ngữ trong engine ảnh + hàng rào báo thiếu gói OCR | 1,5h |
| **P8-5** | Ad Composer: 13 mã dự án + thị trường mặc định + link mặc định | 2,5h |
| **P8-6** | ASO Workspace: danh sách thị trường cứng · nội dung ASO ra khỏi mã đẩy store | 4,5h |

**P8-1 ⚠️ ba bẫy:**
- Chế độ cài đặt của script **xoá và ghi đè 48 ảnh + 12 file mô tả đang nằm trong git** (đã đếm: 48 PNG tracked). → **Cấm dùng chế độ cài đặt** trong phase này, chỉ render ra thư mục tạm. Nghiệm thu có bước kiểm `git status` thư mục ảnh = **rỗng**.
- Chuỗi phân loại đối tượng đi qua **5 chặng** và được dùng làm **luật chọn bộ ảnh**. Viết lại mô tả persona mà lỡ đổi giá trị phân loại là gãy chuỗi. → Chỉ sửa trường ghi chú.
- **Bước 0 bắt buộc:** render 2 lần với mã **chưa sửa** để **đo** bộ render có ổn định từng pixel không, rồi mới chốt tiêu chí. Không chốt tiêu chí bằng phỏng đoán.

**P8-4 ⚠️ lỗ hổng do chính việc sửa tạo ra:** đưa danh sách ngôn ngữ ra file khiến thêm ngôn ngữ dễ hơn, nhưng repo chỉ đóng gói sẵn 4 gói nhận dạng chữ. Thiếu gói thì công cụ **âm thầm tụt về tiếng Anh và đọc ra rác**. → Bắt buộc kiểm gói trước khi chạy, thiếu thì dừng kèm tên gói.
**P8-5 ⚠️** đọc cấu hình **lúc đóng gói**, không phải lúc chạy — đọc lúc chạy là thiếu file thì app trắng màn (phát sinh bước cài cho người pull về).

---

### PHASE 9 — Văn bản luật + khoá cổng · 4 việc · 8h

| Mã | Việc | Công |
|---|---|---:|
| **P9-1** | Viết lại P0 Rule 4 trong CLAUDE.md — gỡ cấu trúc doanh thu/target/mốc sự kiện ra KB | 1,5h |
| **P9-2** | CLAUDE.md §MCP (2 Key ID + enum thị trường) · `.claude/rules/` (12 chỗ mã dự án) · AGENTS.md (đường dẫn ổ đĩa) · quy trình đẩy ASO | 3h |
| **P9-3** | Siết cổng: `warn` → `block`; thêm danh sách token cấm; chốt lại baseline | 2,5h |
| **P9-4** | Cập nhật sổ tay lệnh cho các cờ mới sinh ra ở P1/P2/P6 | 1h |

**P9-1 ⚠️ cảnh báo có bằng chứng đo được:** repo đã đo được rằng **nén một rule nhiều-ràng-buộc thành văn phong điện tín làm tụt tỉ lệ tuân thủ xuống 83% và gây hiểu ngược** (ghi trong bộ nhớ dự án, 30/06). Rule 4 có ≥5 ràng buộc → **giữ văn phong đầy đủ**. Sàn định lượng vào nghiệm thu: số từ bản mới ≥70% bản cũ, số mệnh lệnh (BẮT BUỘC / KHÔNG / Default) không giảm.
**Ghi nhận, KHÔNG tự sửa:** ngưỡng Me/Re đang **lệch giữa 2 file KB** (một file ghi mục tiêu <30%, file kia xếp cùng thị trường đó ở ngưỡng <50–60%). Cần Leader MKT chốt trước khi báo cáo nào dựa vào ngưỡng đó.
**P9-3:** đổi mức cảnh báo sang chặn (**chỉ đổi 1 chữ trong file cấu hình**, không sửa mã).
*Nghiệm thu:* commit thử chèn token vào vùng đã dọn → **bị chặn kèm tên file + dòng**; commit sạch → qua, **không báo động giả**.

---

## 4. Những việc KHÔNG làm / hoãn lại

| Việc | Quyết định | Lý do |
|---|---|---|
| Sửa tay **967 lượt** token trong ví dụ minh hoạ ở skills | **Không làm** | Đây là danh sách, không phải cơ chế; audit tự xếp mức `low`. Thay bằng mốc chỉ-giảm: không bắt ai dọn 967 chỗ cũ, nhưng **cấm tuyệt đối chỗ mới** |
| `aso_copy_lint.py` (strip footer theo `mazii.net`) | **Hoãn — cố ý** | Là hook đang chạy nhưng chỉ ảnh hưởng lint nội dung, không ảnh hưởng số liệu hay hành động ra ngoài |
| `review_tiktok_sheet.py` (Sheet ID + 12 handle whitelist) | **Hoãn — cố ý** | Công cụ 1 chiến dịch cụ thể; sẽ dọn cùng đợt nếu chiến dịch tái diễn |
| `.agents/skills/tiktok-post-analysis/references/tiktok_campaign_rules.md` | **Hoãn — cố ý** | Cần thống nhất với Codex về chỗ đặt project-context bên `.agents/`; không phải việc sửa 1 file |
| `ga4_bq_query.py` ×3, `sheet_config.py`, `campaign_sheet_fill.py`, `build_google_ads_dashboard.py` | **Hoãn — cố ý** | Mức medium, không có đường ghi-ra-ngoài, không ảnh hưởng số liệu báo cáo |
| Đồng bộ `_shared/report-structure-v2.md` giữa 2 cây skill (lệch 656 dòng) | **Ngoài phạm vi** | Thực chất đã là 2 file khác nhau; ghi vào sổ theo dõi, chỉ sửa bản `.claude/` |
| Hợp nhất 2 bộ tên credentials (`svc-*` ↔ `sa-*`) rồi xoá bộ cũ | **Hoãn, cần quyết định riêng** | `.mcp.json` vẫn trỏ tên cũ — xoá là **chết MCP Play Console** |
| Viết lại lịch sử git để xoá positioning/pricing trong file cấu hình cá nhân | **Không làm** | Rủi ro cao, repo đang riêng tư. Ghi 1 dòng: nếu mở công khai thì phải làm sạch |
| Đưa census vào `setup.py` | **Không làm** | `setup.py` là bác sĩ zero-setup, không phải máy chấm điểm. +1,1s trên nền 0,88s để in bảng không ai hành động → người dùng học cách bỏ qua cả cảnh báo môi trường thật |
| Sửa 4 engine funnel để tự xuất benchmark mỗi lần chạy (*nguyên văn đề xuất của audit*) | **Không làm theo** | Engine chạy theo từng thị trường/kỳ → một lần chạy hẹp sẽ âm thầm thay bảng toàn cục. Dùng 1 bộ sinh riêng thay thế |
| Đổi matcher `Write` hiện có thành `Write\|Edit` cho tiện | **Không làm** | Sẽ kéo cổng The Evil chặn cả thao tác Edit — hành vi chặn mới chưa ai duyệt. Ghi nhận lỗ hổng "Edit lách được cổng The Evil" thành việc riêng |
| Bật cổng chặn ở mức `block` ngay từ đầu | **Không** | Còn 280 file dính → cổng bắn liên tục → **có người sẽ tắt hook**, mất luôn cổng thật. `warn` 1–2 tuần rồi siết (đúng lối `report_lint` đã đi trong repo này) |

---

## 5. Rủi ro + rollback

### 5.1. Bảy rủi ro nghiêm trọng nhất

| # | Rủi ro | Hậu quả | Chặn ở đâu |
|---|---|---|---|
| 1 | Trộn 2 loại tiền tệ vào cùng ô chi phí (P1-3) | Sai ~26.000 lần, **trông vẫn hợp lệ** | Bắt buộc 2 commit, so tổng chi phí trước/sau tới 2 chữ số |
| 2 | Gộp `Total`/`Other` vào danh sách thị trường (P4-2, P6-1) | Nhân đôi số trong mọi vòng lặp, **không crash** | Gắn nhãn nhóm gộp; bộ đọc mặc định chỉ trả thị trường thật; kiểm `len == 5` |
| 3 | Đổi thứ tự thị trường (P4-2) | Lệch cột/dòng mọi bảng so kỳ | So từng byte output trước/sau ở cả 3 pilot |
| 4 | Quên đóng gói lại MCP/app sau khi sửa nguồn (P5, P8) | Người pull về chạy bản cũ, hành vi khác nguồn, **cực khó chẩn đoán** — vi phạm ƯU TIÊN SỐ 1 | Cổng P5-4 chặn lúc commit |
| 5 | Gỡ bảng benchmark trước khi KB có số (P3-4) | Skill paid ads mất căn cứ chấm mà lint vẫn báo XANH | Thứ tự cứng P3-3 → P3-4 + kiểm neo mục `§` |
| 6 | Cổng báo động giả → có người tắt hook | Mất toàn bộ giá trị của kế hoạch | Lọc delta; phạm vi glob bó đúng 6 vùng mã; `warn` trước `block`; nghiệm thu bắt buộc có bước "cây sạch phải im lặng" |
| 7 | Ghi đè công chỉnh tay (P1-1 file phân loại social, P8-1 48 ảnh) | Mất công thủ công không tái tạo được | Mặc định ghi ra thư mục riêng, chỉ đè khi truyền cờ; sao lưu trước; `git status` thư mục ảnh = rỗng |

### 5.2. Rollback

**Nguyên tắc:** mỗi hạng mục = **1 commit riêng**, tiêu đề mở đầu bằng mã hạng mục (`agnostic(P3-3): …`) → hoàn tác lẻ bằng `git revert <mã commit>`.

| Nhóm | Cách hoàn tác |
|---|---|
| Thêm file mới (census, lint, registry, KB benchmark) | `git revert` là xong, không để lại rác |
| MCP (P5-1, P5-2) | **Phải revert cả nguồn lẫn bản đóng gói cùng lúc.** Tuyệt đối không revert riêng `.mcp.json` mà giữ bản đóng gói mới — bản mới đòi biến môi trường vừa bị gỡ → MCP chết. Sau revert: đóng gói lại + **restart Claude Code** |
| Cổng chặn (P0-4, P0-5, P9-3) | **Không cần revert mã**: xoá 1 object khỏi file cấu hình JSON, hoặc đổi `block`→`warn`→`off`. Guard fail-open nên script lỗi cũng không chặn ai làm việc |
| Brand pack (P4-4, P8) | Đổi tên `brand-tokens.json` → `.off` là bộ giải quay về hành vi cũ ngay. 48 ảnh + 12 file mô tả không bị đụng ở bất kỳ bước nào |

### 5.3. Điều kiện ngoài tầm công cụ

Hook mới **chỉ có hiệu lực sau khi khởi động lại Claude Code**. P0-5, P5-1, P5-2, P9-3 mỗi cái cần 1 lần restart — xen kẽ được vào việc khác, nhưng phải ghi vào lịch.

---

## 6. Làm sao biết kế hoạch này không chết như lần trước

Audit 30/07 đề xuất 9 nhóm việc. 33 ngày sau: **0 nhóm được làm**. Bốn cơ chế cụ thể để lần này khác:

1. **Nợ bị khoá bằng mốc chỉ-giảm, không dựa vào ý chí.** P0-2 chốt con số hiện tại vào baseline; cổng commit báo khi con số **tăng** ở bất kỳ tầng nào. Chấm theo **từng tầng** chứ không chỉ tổng — chặn trò "giảm chỗ dễ, tăng chỗ khó".
2. **Cổng bắt tại thời điểm ghi, không phải lúc review.** P0-5 hỏi ngay khi ai đó đưa thêm token vào tầng chung. Lọc delta nên dọn dẹp không bị hỏi lần nào — cổng chỉ đau đúng lúc đáng đau.
3. **Mỗi hạng mục có 1 lệnh nghiệm thu chạy được.** "Xong" là trạng thái máy kiểm được, không phải lời hứa. Lần trước không hạng mục nào có tiêu chí này.
4. **Cổng phải im lặng trên cây sạch.** Đây là điều kiện sống còn của cơ chế: cổng ồn → có người tắt → mất tất cả. Vì vậy P0-1 (dọn 76 dòng nhiễu đang có ở cổng commit) đứng **trước** P0-4, và mức `warn` đi trước `block` 1–2 tuần.

**Điều kiện dừng rõ ràng:** nếu sau 2 tuần kể từ khi bật cổng mà census **không giảm** ở bất kỳ tầng nào, thì kế hoạch này cũng đang chết như lần trước — lúc đó thảo luận lại phạm vi thay vì thêm hạng mục.

---

## 7. Bản này đã sửa gì sau phản biện

Bản hợp nhất đầu tiên bị phản biện Brutal chấm **"cần sửa 10 điểm rồi mới dùng"**. Đã sửa cả 10:

| # | Phản biện bắt | Sửa ở đâu |
|---|---|---|
| 1 | 3 tiêu chí nghiệm thu **PASS ngay bây giờ trước khi sửa gì** (P0-1 exit-code, P1-1 test-path) | P0-1 đổi sang bắt theo nội dung in ra; P1-1 thêm bước chạy script trước khi test |
| 2 | Con số "107 con trỏ gãy" là **số tự định nghĩa** — chạy thử ra 557 tuỳ chính sách | P0-3 bỏ con số khỏi tiêu chí, đổi sang **nghiệm thu hành vi + gold set 20 mẫu**; chốt chính sách tên-file-trần trước khi định giá |
| 3 | Tiêu chí P7 `grep = 0` **mâu thuẫn** với chính quyết định "không sửa ví dụ minh hoạ" | P7 đổi sang grep có loại trừ + thêm P7-6 (rename file, +1,5h) |
| 4 | P3-3 ước 6h nhưng Google **chưa từng có bảng đo thật** → là công phân tích mới | P3-3 6h → 11h; P3-4 thêm bước gỡ bảng số ngành `google-ads.md` trong cùng commit (nếu không sẽ **lật ngược** cải thiện 29/07) |
| 5 | P0-1 1h = 47 giây/script, và cách làm **hợp thức hoá** 76 script one-off | P0-1 1h → 3,5h, đổi cách làm sang phân loại + chuyển `archive/` |
| 6 | Bỏ sót ≥10 finding của audit, gồm **1 cổng chi phí BQ** | Thêm P2-6 (`bq_query_guard`), P6-4 (`keyword_demand_classify`), P6-5 (`asa_pull`); 6 mục còn lại ghi rõ **"hoãn — cố ý"** ở §4 thay vì im lặng |
| 7 | 3 lỗ hổng thứ tự: vòng tròn trong P0, `.gitignore` sửa ở 2 phase song song, phụ thuộc `brand-tokens.json` dựng trên **báo động giả** | Tách P0-0; gom `.gitignore` về P2-4; allowlist 3 con trỏ override, xoá phụ thuộc, mọi tiêu chí về `BROKEN: 0` |
| 8 | Nguy cơ phá zero-setup: registry không mang app id → script chết trên clone sạch; P2-3 làm mất 318 quyền | P4-3 khai rõ registry mang app id/package + nghiệm thu bằng clone sạch; P2-3 1h → 2,5h + nghiệm thu đếm số lần bị hỏi quyền |
| 9 | Bảng phương án **nghiêng có lợi** cho B: ô "rủi ro B: Thấp" mâu thuẫn bảng rủi ro; thiếu phương án ở giữa | Thêm phương án **B−** (khuyến nghị mới); ô rủi ro B/B− đổi thành "Trung bình — chứa 2/7 rủi ro nghiêm trọng nhất"; P3-3/P3-4 hạ xuống 🟠 kèm 3 câu tự-cảnh-báo làm bằng chứng |
| 10 | Số học sai: tổng công, số hạng mục, số ảnh, số hook, số dòng path | Đếm lại: **52 hạng mục / 141h / 48 ảnh / 12 script guard / 10 dòng path** |

*Phản biện cũng ghi nhận 1 điểm audit sai mà kế hoạch sửa đúng: audit §2.7 nói `google_ads_pull.py` bản gốc repo "khác nội dung" bản `scripts/` — kiểm md5 thì **giống hệt**, và bản gốc repo là bản **duy nhất còn trong git**.*
