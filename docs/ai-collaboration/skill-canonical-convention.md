# Skill Canonical Convention (D9/D15) — spec cho generator

> **Loại:** Architecture spec (Claude-owned). Generator `scripts/sync_skills.py` + `scripts/check_skill_drift.py` PHẢI implement đúng spec này. Quyết định gốc: [`decision-log.md`](./decision-log.md) D9/D10/D15.
> **Cập nhật:** 20/06/2026

---

## 1. Hướng & cây
- **Canonical** = `.agents/skills/<skill>/` (Codex đọc **trực tiếp** — phải Codex-ready as-is).
- **Generated target** = `.claude/skills/<skill>/` (cho Claude Code). Sinh 1 chiều `.agents` → `.claude`.
- **KHÔNG** generate `.codex/skills` (D9). **KHÔNG** đọc/sửa `.codex/skills` trong generator.
- `.claude/workflows/` = Claude-only, generator **KHÔNG** đụng.

## 2. Transform khi sinh `.claude` (chỉ áp cho text file)
1. **Doc-anchor:** canonical dùng `AGENTS.md` (vì Codex đọc canonical). Generator thay literal `AGENTS.md` → `CLAUDE.md` khi sinh `.claude`. (Chỉ thay token doc-anchor; KHÔNG đụng chuỗi khác.)
2. **Platform overlay (HTML-comment markers, inert với markdown):**
   - `<!-- claude:only -->` … `<!-- /claude:only -->`: khi sinh `.claude` → **giữ** nội dung (unwrap markers, bỏ 2 marker). **Ghi chú chính xác (P0.4c):** marker là HTML comment (inert), nhưng **nội dung GIỮA 2 marker vẫn là text hiển thị trong canonical** — KHÔNG bị byte-hidden. Codex đọc canonical sẽ THẤY khối này dưới dạng **vùng có nhãn `claude:only` → coi là không-áp-dụng cho Codex** (label-skip, không phải ẩn hoàn toàn). True byte-hide (gói toàn khối trong 1 HTML comment `<!-- claude:only … -->` và generator uncomment khi sinh `.claude`) là enhancement tương lai nếu cần; pilot dùng label-skip vì skill Claude-orchestration (vd social-media-leader) không được Codex invoke.
   - `<!-- codex:only -->` … `<!-- /codex:only -->`: khi sinh `.claude` → **strip** toàn bộ khối. Trong canonical → nội dung hiển thị cho Codex.
   - Skill thuần shared (đa số) KHÔNG cần marker.
3. **Line-ending:** normalize text → LF (chuẩn hoá; CRLF không phải logic — quản qua `.gitattributes` P0.1b).
4. **`agents/openai.yaml`:** KHÔNG copy sang `.claude` (Claude bỏ qua; để `.claude` sạch). Vẫn giữ trong canonical.

## 3. Binary safety (D15)
- File binary (detect: phần mở rộng known-binary HOẶC chứa NUL byte) → **copy byte-for-byte**, KHÔNG transform, KHÔNG đổi line-ending.

## 4. Ownership = sidecar manifest (D15) — KHÔNG per-file marker
- Manifest: `.claude/skills/.sync-manifest.json` (1 file, deterministic, sorted keys).
- Mỗi generated file ghi: `{ "source": "<rel path trong .agents>", "source_sha256": "...", "generated_sha256": "..." }`.
- **KHÔNG** chèn "AUTO-GENERATED" marker vào nội dung JSON/YAML/source. (Tùy chọn: warning text **chỉ** đặt SAU closing `---` của YAML frontmatter trong `SKILL.md`, và **chỉ khi** test chứng minh frontmatter parser vẫn OK.)

## 5. `--check` / `--dry-run` (read-only) & fail-loud
- `--dry-run`: in diff dự kiến, **KHÔNG ghi** file nào.
- `--check` (CI): recompute hash, **fail (exit≠0)** nếu:
  - generated file lệch `generated_sha256` trong manifest → **manual edit của generated** (fail loud).
  - canonical đổi so với `source_sha256` → cần regenerate.
- Mặc định KHÔNG có flag = **chỉ** in usage (không tự ghi đè production). Ghi thực sự cần flag `--write` (explicit write mode).

## 6. Preserve & an toàn
- File trong `.claude/skills/<skill>/` **không** có trong manifest (unknown/manual target) → **KHÔNG xoá, KHÔNG ghi đè**.
- **Path traversal** (`..`, absolute path) → reject.
- Deterministic output (traversal sorted; JSON sorted keys; không timestamp trong nội dung).
- Idempotent: chạy `--write` 2 lần liên tiếp → lần 2 không thay đổi gì.
- Generator **không** tự `git add`/commit (Claude commit sau review).

## 7. Phạm vi P0.1
- P0.1 **chỉ** xây tooling + unit test trên **fixture tạm** (`tempfile`). **KHÔNG** chạy `--write` lên production `.claude/skills` / `.agents/skills` trong P0.1. Generation thật bắt đầu ở P0.4 (pilot).

## 8. Migration-mode flags (P0.4-prep — bổ sung cho generator)
Mục tiêu: migrate **từng skill một** (theo batch model + per-skill review + per-skill `.codex` dedup), an toàn với production `.claude/skills` hiện có (chưa manifest).

- **`--only <skill>` (subset mode):** mọi thao tác (`--write`/`--dry-run`/`--check`) chỉ áp cho subtree `.agents/skills/<skill>` → `.claude/skills/<skill>`. Manifest vẫn 1 file `.claude/skills/.sync-manifest.json`: **chỉ add/update** entry có prefix `<skill>/`; **KHÔNG** process/refuse/delete file ngoài `<skill>/`. Delete chỉ trong `<skill>/`.
  - **Out-of-scope manifest guarantee:** DATA của entry ngoài scope (`source`, `source_sha256`, `generated_sha256`) được **giữ nguyên chính xác**. Manifest luôn được serialize **canonical** (sorted keys, indent=2) → vì manifest là artifact do generator sở hữu và luôn canonical, entry ngoài scope ra **byte-identical** (idempotent). Manifest non-canonical (bị inject thủ công) được normalize về canonical (data không đổi) — đây là hành vi đúng, không phải mất dữ liệu.
- **`--adopt` (first-write adoption):** với `--write`, file target in-scope **chưa** có trong manifest:
  - bytes == generated → **adopt** (ghi vào manifest, không cần rewrite). An toàn cho skill byte-identical đã tồn tại ở `.claude`.
  - bytes != generated → **refuse fail-loud** (bảo vệ manual work), TRỪ khi có thêm `--replace-unmanaged` (mới overwrite). 
  - Không có `--adopt`: mọi unknown target in-scope → refuse (hành vi P0.1 giữ nguyên).
  - Phát hiện manual-edit của file **đã-managed** (hash vs manifest) vẫn fail-loud trong mọi mode.
- **Codex-only exclusion:** skill có file marker `.agents/skills/<skill>/.codex-only` → **loại khỏi generation `.claude`** hoàn toàn (`--write`/`--dry-run` skip; `--check` bỏ qua; marker không copy sang `.claude`). Dùng cho skill Codex-native (vd `tiktok-post-analysis`) sống trong canonical `.agents` (Codex discover) mà KHÔNG cần bản `.claude`.
- Tất cả vẫn deterministic + idempotent + binary-safe + reparse/containment-safe + atomic + rollback như P0.1.
