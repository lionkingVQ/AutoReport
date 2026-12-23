# Handoff — Đánh giá kiến trúc repo theo Graph Engineering + kế hoạch bịt khoảng trống

> **Cập nhật:** 29/07/2026 | **Nguồn:** phiên làm việc với Leader MKT - LuongTD; đối chiếu bài "Prompt Engineering chưa hết nóng, Graph Engineering đã ra lò" (Jack Vĩ / cộng đồng Nghiện AI, 28-29/07/2026) + Turing Post FOD#159 + What's AI
> **Trạng thái: ĐÁNH GIÁ — CHƯA build gì.** Mục 1-4 là kết quả quét repo có bằng chứng. Mục 5 là **đề xuất chờ duyệt**, không phải quyết định đã chốt. Không file nào trong `.claude/` bị sửa trong phiên này.
> Đọc cùng: [repo-architecture-audit.md](repo-architecture-audit.md) (audit kiến trúc tổng, góc khác), [knowledge-base/methodology/skill-system-architecture.md](../knowledge-base/methodology/skill-system-architecture.md)

---

## 1. Vì sao có doc này

Ngày 29/07/2026 anh Lương đưa một bài viết đang lan trong cộng đồng AI về **Graph Engineering** và hỏi: repo `mazii-strategy` đã tốt chưa, đã là một dạng graph engineering chưa.

Doc này ghi lại: (a) bộ tiêu chí dùng để đánh giá và nguồn của nó, (b) kết quả quét repo kèm bằng chứng để người sau tái lập được, (c) 3 khoảng trống thật, (d) kế hoạch bịt từng khoảng trống ở mức chi tiết đủ để bắt tay làm.

### Bài viết nói gì (tóm nội dung, để không phải mở lại link)

Dòng tiến hoá: **Prompt Engineering** (cách ra lệnh) → **Context Engineering** (chuẩn bị đúng dữ liệu/ngữ cảnh) → **Loop Engineering** (agent tự nghĩ, tự dùng công cụ, tự kiểm tra, lặp tới khi xong) → **Graph Engineering**.

Luận điểm gốc bài dẫn, gán cho Andrew Ng: *"Architecture matters more than the model"* — khi khoảng cách giữa các model thu hẹp, lợi thế nằm ở thiết kế hệ thống, không ở việc chọn model nào.

Bottleneck của Loop Engineering: một agent phải vừa lập kế hoạch, vừa làm, vừa kiểm thử, vừa phản biện, vừa quyết — toàn bộ trạng thái dồn vào một cửa sổ ngữ cảnh; việc càng lớn thì càng phình, càng chậm, càng khó soát lỗi.

Graph Engineering chia việc thành **nút có vai duy nhất**, và điểm cốt lõi **không phải số lượng agent mà là cách các nút trao đổi thông tin**: trạng thái được đưa ra ngoài thành **Shared State** (ví như file Google Docs cả nhóm dùng chung), cộng với **chạy song song rồi hợp về một nút tổng hợp**. Bài dẫn một nhận xét gán cho Anthropic: *"Agent có thể quên, nhưng Graph thì không quên."*

Cần ghi rõ để người sau khỏi trích sai: chính tác giả bài viết ghi ở comment rằng bài được tổng hợp lại từ các post trên X rồi nhờ AI viết lại. **Hai câu trích Andrew Ng và Anthropic chưa verify được nguồn nguyên văn** — đừng dùng làm căn cứ cứng. Phần bối cảnh thì khớp với nguồn ngoài: thuật ngữ nổi lên trên X quãng 18-19/07/2026, và có tranh luận rằng đây **không phải phát minh kỹ thuật mới** (LangGraph đã làm graph-based agent 3 năm), chỉ là dịch chuyển trọng tâm thiết kế sang phân định vai, chạy song song, cổng kiểm duyệt, bàn giao trạng thái.

---

## 2. Bộ tiêu chí đánh giá (6 mục)

4 mục đầu lấy từ bài viết. 2 mục sau lấy từ các bài phân tích ngoài (Turing Post, What's AI) vì bài gốc không nói tới mà chúng là phần thực chất của graph.

| # | Tiêu chí | Câu hỏi kiểm tra |
|---|---|---|
| T1 | Nút có vai chuyên biệt | Mỗi nút có đúng một vai, ranh giới không chồng lấn? |
| T2 | Cạnh có kiểu (contract giữa nút) | Dữ liệu đi giữa 2 nút có schema bắt buộc, hay chỉ là văn xuôi tự do? |
| T3 | Chạy song song + điểm hợp | Có fan-out thật và một nút join, hay vẫn tuần tự? |
| T4 | Shared State | Trạng thái nằm ngoài trí nhớ từng nút? Đứt giữa đường có mất không? |
| T5 | Cổng kiểm duyệt trong graph | Có nút chuyên phản biện/verify **bên trong** luồng, trước khi ra ngoài? |
| T6 | Graph ở tầng toàn hệ | Nút điều phối cao nhất cũng là graph, hay vẫn là một loop gánh hết? |

---

## 3. Kết quả — bảng tổng

| # | Tiêu chí | Trạng thái | Bằng chứng |
|---|---|---|---|
| T1 | Nút có vai chuyên biệt | **Đạt** | 32 `SKILL.md` + 16 persona trong `.claude/agents/` + 14 graph trong `.claude/workflows/`. Ranh giới viết cứng ở CLAUDE.md Rule 5 (UA = User + Cost Ads, KHÔNG chạm CR/ARPPU/Admob; Performance = CR/ARPPU/Retention; Social = posts/reach, không tự correlate với UA) |
| T2 | Cạnh có kiểu | **Đạt — xa hơn bài viết** | Mỗi `agent()` gắn JSON Schema, validate ở tầng tool nên model buộc retry khi trả sai hình. Vd `GROWTH_SCHEMA` / `MONET_SCHEMA` / `SYNTHESIS_SCHEMA` trong [performance-specialist-fanout.js](../.claude/workflows/performance-specialist-fanout.js); `SCOPE_SCHEMA` / `UNIT_SCHEMA` / `ANTI_RAT_SCHEMA` / `MERGED_FINDING` trong [the-evil.js](../.claude/workflows/the-evil.js) |
| T3 | Song song + điểm hợp | **Đạt** | `parallel()` có ở cả 14 workflow. `pipeline()` (không rào chắn giữa chặng) ở 3: [meta-ads-creative-review.js](../.claude/workflows/meta-ads-creative-review.js#L145), [researcher-fanout.js](../.claude/workflows/researcher-fanout.js#L177), [social-weekly-fanout.js](../.claude/workflows/social-weekly-fanout.js#L141) |
| T4 | Shared State | **Đạt một phần** | Dài hạn: đạt và xa hơn bài viết. Trong một lần chạy: chưa. Chi tiết §4.2 |
| T5 | Cổng kiểm duyệt trong graph | **Đạt — xa hơn bài viết** | [the-evil.js](../.claude/workflows/the-evil.js) là nút phản biện nằm trong luồng: 3 pha, luật độc lập chống anchoring, nhiều góc xác nhận chéo rồi mới nâng mức nghiêm trọng, có trần verdict khi fail nguyên tắc P1/P5/P7. Cộng 6 sự kiện hook / 12 lượt gọi script chặn cứng ở [settings.json](../.claude/settings.json) |
| T6 | Graph ở tầng toàn hệ | **Chưa đạt** | Không có `leader-mkt-fanout.js`. Chi tiết §4.1 |

### Điểm bài viết không nói tới mà repo đã có

**Xử lý hỏng một phần (fail-loud).** [performance-specialist-fanout.js](../.claude/workflows/performance-specialist-fanout.js) phân biệt `ok` / `partial` / `failed`, và khi Stage 1 fail toàn bộ thì **bỏ luôn Stage 2 thay vì chấm scorecard từ data rỗng**. Đây là thứ phần lớn hệ multi-agent bỏ qua.

**Bộ nhớ hai tầng có cơ chế nén.** [learning-loop SCHEMA](../knowledge-base/insights/loops/SCHEMA.md): `ledger.csv` (episodic, sổ thô) → `aggregates.json` (số tổng sống mãi) → `playbook.md` (semantic, bài học), đủ 100 dòng chưa hấp thụ thì nén rồi cất dòng thô sang `_archive/`. Có cả cơ chế audit chính verifier (`verifier_health.md`). Bài viết mới chỉ nói tới mức "Shared State như file Google Docs" — repo đã đi qua bước đó.

---

## 4. Ba khoảng trống thật, xếp theo mức quan trọng

### 4.1 Tầng cao nhất vẫn là một vòng lặp duy nhất — quan trọng nhất

**Quan sát.** [leader-mkt/SKILL.md](../.claude/skills/leader-mkt/SKILL.md) §Giai đoạn 2 ghi quy trình: *"Trigger Dept Leader → Nhận kết luận → Cross-dept hypotheses → Tổng hợp báo cáo cuối"*. Toàn bộ chuỗi này chạy trong context của **một** Claude ở main loop. Trong repo không có file graph nào ở tầng đó — `.claude/workflows/` chỉ có graph tầng bộ phận (ua, performance, social, aso, researcher, extractor, creative).

**Vì sao đáng sửa.** Mọi thứ Leader MKT cần để correlate cross-dept đều phải cùng nằm trong một cửa sổ ngữ cảnh: số phân rã Giai đoạn 1, output từng dept, KB context, Data Registry. Đúng mô tả bottleneck trong bài. Thêm nữa CLAUDE.md Rule 5 yêu cầu **route PARALLEL, không sequential**, nhưng ở tầng đó không có cơ chế thực thi việc song song — gọi Skill là nạp instruction vào lượt hiện tại, không phải bung nút chạy riêng, nên "parallel" hiện là mô tả ý định chứ không phải hành vi.

**Không phải lỗi thiết kế cũ.** Từng dept đã có graph riêng; đây là mảnh còn lại chưa nâng, không phải phần làm sai.

### 4.2 "Graph không quên" đúng với bộ nhớ dài hạn, chưa đúng trong một lần chạy

**Đạt:** `knowledge-base/` (76 file .md), 12 registry JSON trong `config/` (không tính credentials), `Raw Data/` immutable, `Reports/`, và learning-loop 3 tầng ở §3.

**Chưa đạt:** state Stage 1 → Stage 2 được truyền bằng cách nhồi `JSON.stringify` vào prompt của nút sau ([performance-specialist-fanout.js](../.claude/workflows/performance-specialist-fanout.js#L302-L303)). Không workflow nào ghi file state trung gian. Chạy đứt giữa đường là mất findings Stage 1; cứu được chỉ nhờ tính năng resume của harness (`resumeFromRunId`) — đó là năng lực nền tảng, không phải thiết kế của repo. Quét `.claude/workflows/` cho `resumeFromRunId` / `workflow(` / `budget.` / `isolation` → **0 kết quả**.

**Ràng buộc kỹ thuật cần biết trước khi sửa:** script workflow **không có quyền filesystem**, và `Date.now()` / `Math.random()` bị chặn (để resume tái lập được). Nên muốn ghi state phải để **agent** ghi (agent có Write), với đường dẫn do vòng điều phối truyền vào qua `args` — không tự sinh trong script.

### 4.3 Không có vòng lặp hội tụ, không co giãn theo ngân sách

Quét 14 workflow: **0 lần** dùng `budget.*`, **0 lần** dùng vòng lặp-tới-cạn. Mọi fan-out là một vòng, độ rộng cố định.

Rõ nhất ở the-evil: chạy đúng **một vòng** units rồi tổng hợp. Nghĩa là lỗi tầng 2 — loại chỉ lộ ra sau khi đã vá lỗi tầng 1 — không bao giờ được tìm. Với báo cáo trình leadership (intensity `Brutal`), một vòng lặp "chạy lại tới khi 2 vòng liền không ra finding mới" sẽ cho kết quả khác.

**Về `parallel()` dùng ở 11/14 workflow:** chưa kết luận đây là lỗi. Chỗ như performance (2 domain → 1 scorecard) thì rào chắn là **đúng**, vì điểm hợp cần đủ cả hai đầu vào. Chỉ những workflow có chặng sau chạy theo từng item mới nên đổi sang `pipeline()`. Cần soi từng file, chưa làm trong phiên này.

### Thứ đã kiểm tra và kết luận KHÔNG phải vấn đề

**Cách ly worktree.** 0 workflow dùng `isolation: 'worktree'`. Đã soi 2 nhóm agent có quyền Write chạy song song (`social-content-analyzer` ghi report riêng theo từng kênh; `aso-screenshot-builder` ghi PNG riêng theo từng frame × locale) — đường dẫn không giao nhau nên không có nguy cơ ghi đè. Thêm worktree ở đây chỉ tốn thời gian dựng và dung lượng đĩa. **Không đề xuất sửa.**

---

## 5. Kế hoạch bịt khoảng trống — ĐỀ XUẤT, chờ duyệt

Ba việc độc lập nhau, làm được riêng lẻ. V1 là việc có sức nặng nhất.

### V1 — Dựng `leader-mkt-fanout.js` (bịt §4.1)

**Mục tiêu:** đưa Giai đoạn 2 của leader-mkt thành graph, để mỗi dept chạy trong context riêng và Leader MKT chỉ nhận JSON đã validate về correlate.

**Hình dạng:**

```
Phase 'Dept'      → parallel theo dept được flag, mỗi dept gọi workflow() lồng:
                      ua           → workflow('ua-specialist-fanout', {...})
                      performance  → workflow('performance-specialist-fanout', {...})
                      social       → [CẦN CHỐT — xem rủi ro R2]
Phase 'Correlate' → 1 agent persona MỚI (leader-mkt-correlator):
                      nhận toàn bộ dept JSON → cross-dept hypotheses
                      + tiebreaker khi dept xung đột → CROSS_SCHEMA
Return            → { status, failed_depts, dept_outputs, cross_dept, scope_echo }
```

**Đầu vào (`args`)** — theo mẫu Input Readiness Gate đã có ở performance-leader: `markets`, `platform`, `period`, `period_pop`, `period_yoy`, `root_cause_metrics` (map dept → danh sách metric), `re_scope` (kết quả Rule 4), `data_paths`, `actions_log`, `kb_context`, `requested_by`, `state_dir`.

**Ràng buộc bắt buộc giữ:**

1. **Lồng chỉ 1 cấp.** Đã verify: `ua-specialist-fanout`, `performance-specialist-fanout`, `the-evil` đều **không** gọi `workflow()` (0 kết quả khi quét) → lồng từ tầng leader là hợp lệ. Nếu sau này thêm `workflow()` vào một dept fanout thì V1 sẽ vỡ — ghi cảnh báo này vào comment đầu file.
2. **Rule 5 phải được graph bảo đảm, không chỉ bằng lời.** Các nút dept **không** thấy output của nhau; chỉ nút `Correlate` thấy tất cả. Đây chính là điểm mà graph thực thi được rule mà văn bản không thực thi được.
3. **Mọi cổng hỏi user phải xong TRƯỚC khi dispatch.** `AskUserQuestion` không dùng được trong workflow. Nghĩa là session identity, Rule 4 (Re-scope), duplicate report check, và cổng "metric chính đổi >20% PoP" đều phải hoàn tất ở main loop rồi truyền kết quả vào `args` — giống hệt cách performance-leader làm với Bước 0.5.
4. **Fail-loud.** Copy nguyên khuôn `ok / partial / failed` của performance-specialist-fanout. Dept nào trả null thì nút Correlate nhận `null` kèm chỉ thị bỏ nhánh đó, **không** được suy diễn thay.
5. **the-evil vẫn ở main loop, không nhồi vào graph này.** Lý do: hook `evil_gate_guard.py` đã chặn theo hành vi Write file report, và số agent sẽ vượt hướng dẫn quy mô nếu gộp.

**Rủi ro đã thấy:**

- **R1 — số agent.** Hướng dẫn quy mô phiên hiện tại là dưới 15 agent. 3 dept fanout lồng có thể tự bung 2-6 agent mỗi cái, cộng correlator. Cách xử lý: `leader-mkt-fanout` chỉ dispatch **dept được flag từ routing table**, không chạy cả 3 mặc định; và `log()` rõ dept nào bị bỏ để không đọc nhầm thành "đã phủ hết".
- **R2 — chưa có cửa vào chuẩn cho Social.** `social-weekly-fanout.js` được thiết kế cho báo cáo tuần, không phải chế độ cấp thông tin theo yêu cầu của Leader MKT (Mode 2 của social-media-leader). **Cần chốt** trước khi code: hoặc thêm tham số mode cho graph social hiện có, hoặc dựng persona `social-context-provider` riêng. Chưa quyết → V1 tạm chạy 2 dept (ua + performance) và flag social là chưa nối.
- **R3 — routing table nằm trong văn bản.** Bảng "Root cause metrics → Dept Leader" hiện ở [leader-mkt/SKILL.md](../.claude/skills/leader-mkt/SKILL.md) dạng bảng markdown. Nếu graph cần đọc bảng này bằng máy thì phải rút ra `config/` dạng JSON. Việc này **chạm CLAUDE.md và SKILL.md** → thuộc loại phải duyệt riêng, không tự làm kèm.

**Cách nghiệm thu:** chạy trên một period đã có report cũ trong `Reports/Business/`, đối chiếu cross-dept hypotheses của graph với report làm tay. Lệch thì soi nguyên nhân trước khi tin. Cộng `node --check` cho file mới.

### V2 — State trung gian ghi ra file (bịt §4.2)

**Cách làm được với ràng buộc hiện có:** vòng điều phối truyền `state_dir` (vd `Reports/_state/<period>-<market>/`) vào `args`. Prompt của agent Stage 1 thêm một câu: ngoài việc trả JSON theo schema, **ghi luôn cùng JSON đó ra `<state_dir>/<label>.json`**. Nút Stage 2 nhận cả đường dẫn lẫn nội dung — đứt giữa đường thì lần chạy sau đọc lại từ file thay vì chạy lại toàn bộ.

**Quy mô:** nhỏ, additive, không đổi schema. Áp trước cho `performance-specialist-fanout` và `ua-specialist-fanout`.

**Việc kèm theo:** thêm `Reports/_state/` vào `.gitignore` (state trung gian không phải deliverable), và ghi vào `.claude/rules/file-naming.md` để không ai nhầm đó là report.

### V3 — Vòng lặp hội tụ cho the-evil (bịt §4.3)

**Cách làm:** bọc pha Analysis trong vòng lặp, dừng khi **2 vòng liền không ra finding mới**. Dedup theo tập `seen` (khoá = title + severity gốc), **không** dedup theo tập đã confirmed — nếu dedup theo confirmed thì finding bị synthesizer loại sẽ quay lại mỗi vòng và không bao giờ hội tụ. Chặn bằng `budget.total` khi có, và giới hạn cứng số vòng để không chạy vô hạn khi không đặt ngân sách.

**Chỉ bật cho intensity `Brutal` và `Sharp`.** `Standard` / `Light` giữ một vòng — draft nội bộ không cần trả giá đó.

**Rủi ro:** vòng sau dễ ra finding vụn để "có cái mà trả". Phải giữ nguyên câu trong `INDEPENDENCE_RULE`: không tìm thấy issue thật thì trả rỗng, không force-fit.

---

## 6. Số quét được, để tái lập

| Hạng mục | Số | Lệnh tái lập |
|---|---|---|
| Workflow (graph) | 14 | glob `.claude/workflows/*` |
| Persona sub-agent | 16 | glob `.claude/agents/*` |
| Skill | 32 | glob `.claude/skills/*/SKILL.md` |
| File KB | 76 | glob `knowledge-base/**/*.md` |
| Registry JSON (không tính credentials) | 12 | glob `config/*` |
| Sự kiện hook / lượt gọi script | 6 / 12 | đọc `.claude/settings.json` |
| Workflow dùng `pipeline()` | 3 | grep `pipeline\(` trong `.claude/workflows` |
| Workflow dùng `parallel()` | 14 | grep `parallel\(` |
| Dùng `budget.` / `workflow(` / `isolation` / `resumeFromRunId` | 0 | grep cả 4 pattern |

## 7. Trạng thái chốt phiên

- **Đã làm:** quét + đánh giá + viết doc này. Không sửa file `.claude/`, không sửa skill, không sửa CLAUDE.md.
- **Chờ duyệt:** V1, V2, V3 ở §5. V1 còn 1 câu hỏi cần anh Lương chốt (R2 — cửa vào cho Social).
- **Không đề xuất làm:** thêm worktree isolation (đã kết luận không cần, §4 cuối); đổi 11 workflow từ `parallel()` sang `pipeline()` khi chưa soi từng file.
