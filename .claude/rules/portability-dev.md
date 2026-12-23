---
paths:
  - "scripts/**"
  - "tools/**"
  - ".mcp.json"
  - "setup.py"
  - "build.py"
  - "requirements.txt"
---

# Portability — Pull về là chạy (cross-platform Win + Mac)

> Path-scoped rule — tự nạp khi Claude đụng file khớp glob (đã probe xác nhận). Tách từ CLAUDE.md để giữ core gọn; hiệu lực rule không đổi.

---

### Portability — Pull về là chạy (cross-platform Win + Mac)

> Chi tiết kỹ thuật của [ƯU TIÊN SỐ 1](#ưu-tiên-số-1--zero-setup-pull-về-là-chạy). Áp dụng cho mọi phụ thuộc (deps Python, bundle MCP/Node, config path, credentials), không riêng MCP. Khi xung đột với tối ưu/refactor khác → rule này thắng.

**1. MCP/tool Node — bundle sẵn:**
- Mỗi MCP có 1 bundle tự chứa đã commit (`tools/<tool>/server.mjs`); người pull về chỉ cần Node.js LTS. KHÔNG bắt họ `npm install`.
- Sửa `tools/*/src/index.ts` → rebuild + commit lại bundle: `python build.py [<tool>]`. Commit `server.mjs`, KHÔNG commit `node_modules/` (đã gitignore).

**2. Config portable — path tương đối:**
- `.mcp.json` và script dùng path tương đối từ repo root (vd `config/sa-workspace.json`), KHÔNG hardcode `d:\...` / `/Users/...`.
- Python: định vị root bằng `Path(__file__).resolve().parent`, dùng `pathlib`/`os.path`, không `/tmp` cứng (dùng `tempfile`/scratchpad).
- Credentials đọc từ `config/` qua path tương đối (`config/credentials-registry.md`).

**3. Cross-platform Win + Mac:**
- Script in tiếng Việt trên Windows phải set UTF-8 (`sys.stdout.reconfigure(encoding="utf-8")` khi `sys.platform=="win32"`).
- Hướng dẫn/lệnh cài phụ thuộc phải cover cả 2 OS (vd Node: Mac `brew install node`, Win `winget`/nodejs.org). Tránh lệnh shell chỉ chạy 1 OS trong script dùng chung.

**4. Dependency Python — `requirements.txt` là single source of truth:**
- Mọi import third-party phải có trong `requirements.txt`; thêm import mới → thêm dòng cùng commit. `setup.py` đọc file này để tự cài thứ thiếu.

**5. Entrypoint (2 lệnh, phân vai):**
- `python setup.py` = doctor đầu session. Idempotent (đủ rồi → chỉ kiểm tra, không cài lại / không ghi đè bundle). Best-effort tự cài: deps Python (`pip`), Node.js (Win `winget`/`choco`, Mac `brew`, Linux `apt`), bundle MCP thiếu (`build.py`). Chỉ build bundle khi THIẾU (không theo mtime vì git pull reset mtime). `--check` = chỉ kiểm tra.
- `python build.py` = rebuild bundle MCP sau khi sửa source (dev-only).

**6. Hành vi đầu session:**
- SessionStart hook (`.claude/settings.json`, đã commit) tự chạy `setup.py --check` mỗi phiên. KHÔNG tạo hook trùng.
- Sau session identity: nếu hook báo thiếu → tự chạy `python setup.py` (bản đầy đủ) để cài, không hỏi. Đủ rồi → im lặng làm tiếp.
- Chỉ báo user khi thật sự ngoài tầm tự xử lý: (a) Node vừa cài cần restart để nhận PATH, (b) không có package manager (vd Mac chưa có Homebrew), (c) thiếu credentials (phải xin file), (d) thiếu Python. Báo bằng tác động (theo rule Audience), không kể cơ chế.

**7. Thêm MCP/tool/dependency mới:** tuân pattern trên (bundle commit + `requirements.txt` + path tương đối + cross-platform) và verify `setup.py` tự phát hiện+cài được TRƯỚC khi push.

**8. Mọi tool/binary phục vụ repo này phải sống TRONG repo này:**
- **Nguyên tắc:** không cài system-wide nếu có thể tránh. Mọi thứ phục vụ repo này → đặt trong repo này (kể cả gitignored — "trong repo" = trong thư mục repo, không nhất thiết commit).
- **Binary tools** (ffmpeg, yt-dlp, v.v.) → `tools/bin/` (gitignored). `setup.py` tự tải về đây khi thiếu; tự kéo từ PATH vào đây nếu đã có sẵn. Scripts dùng `TOOLS_BIN` path thay vì expect trên system PATH.
- **Data files** (tessdata lang packs, model weights nhỏ) → commit vào repo nếu ≤100 MB; gitignored + `setup.py` tự tải nếu lớn hơn.
- **Python packages** → hướng đến `.venv/` trong repo (gitignored); hiện tại vẫn dùng system pip nhưng `requirements.txt` là single source of truth.
- **Ngoại lệ cài system:** binary cần installer + nhiều DLL (Tesseract, Node.js) → vẫn cài system, nhưng `setup.py` tự cài. Data của chúng (tessdata) vẫn commit vào repo.
- **Kiểm tra khi thêm tool mới:** "Tool này có đang tồn tại ngoài repo không?" → nếu có, kéo vào `tools/bin/` hoặc commit vào repo trước khi coi là hoàn tất.
