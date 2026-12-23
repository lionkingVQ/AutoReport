#!/usr/bin/env python3
"""Tự đổi tên file creative MỚI upload lên Drive theo quy tắc đặt tên của sản phẩm.

Quy tắc: products/<MÃ>/product-info/creative-file-naming.md  →  AA_[Loại]_[DDMM]_[nội-dung].<đuôi>
Khai báo (thư mục gốc Drive, chu kỳ quét...): products/<MÃ>/product-info/creative-drive-watch.json

Mỗi lượt chạy:
  1. quét cả cây thư mục gốc (kể cả thư mục con tạo sau này) bằng bot Drive `config/sa-workspace.json`;
  2. file nào chưa đúng mẫu tên → tải về, dựng ảnh xem trước (video: 4 khung hình; ảnh: bản thu nhỏ;
     playable: đoạn mã đầu), nhờ `claude -p` (chỉ quyền Read/Grep/Glob) xác định Loại + nội dung;
  3. kiểm lại kết quả bằng luật cứng (đúng loại theo đuôi, 2–3 từ, không trùng tên) rồi đổi tên trên Drive.
Không có file mới → thoát ngay, không gọi Claude. Mọi lần đổi tên ghi sổ để lần ngược được.

Ví dụ:
  python scripts/drive_rename_creatives.py --product <MÃ> --dry-run   # chỉ in kế hoạch, chưa đổi tên
  python scripts/drive_rename_creatives.py --product <MÃ>             # đổi tên thật
  python scripts/drive_rename_creatives.py --product <MÃ> --install   # đăng ký lịch quét định kỳ của hệ điều hành
  python scripts/drive_rename_creatives.py --product <MÃ> --uninstall
"""
import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

for _s in (sys.stdout, sys.stderr):  # pythonw (lịch chạy ngầm) không có stdout
    if _s is not None and sys.platform == "win32":
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:
            pass

ROOT = Path(__file__).resolve().parent.parent
SA_FILE = ROOT / "config" / "sa-workspace.json"
TASK = "Claude-Drive-Rename-Creatives-{p}"
LOG_DIR = Path.home() / ".claude" / "logs"
LOG_FILE = LOG_DIR / "drive_rename_creatives.log"
LEDGER = LOG_DIR / "drive_rename_creatives_ledger.jsonl"
STATE_FILE = LOG_DIR / "drive_rename_creatives_state.json"
LOCK_FILE = LOG_DIR / "drive_rename_creatives.lock"
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
API = "https://www.googleapis.com/drive/v3"
FOLDER = "application/vnd.google-apps.folder"
LOAI = ("Timelapse", "Video", "Playable", "Image")
OK_NAME = re.compile(r"^AA_(Timelapse|Video|Playable|Image)_\d{4}_[a-z0-9]+(-[a-z0-9]+)*\.[A-Za-z0-9]+$")
OK_CONTENT = re.compile(r"^[a-z0-9]+(-[a-z0-9]+){1,2}$")  # 2–3 từ
MAX_FAILS = 5
MIME_EXT = {"video/quicktime": "mov", "video/mp4": "mp4", "image/jpeg": "jpg", "image/png": "png",
            "image/heif": "heif", "image/heic": "heic", "image/webp": "webp", "text/html": "html",
            "application/zip": "zip", "application/x-zip-compressed": "zip"}


def log(msg):
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S} {msg}"
    if sys.stdout is not None:
        print(line)
    with open(LOG_FILE, "a", encoding="utf-8") as fh:
        fh.write(line + "\n")


def cfg(product):
    f = ROOT / "products" / product / "product-info" / "creative-drive-watch.json"
    if not f.exists():
        sys.exit(f"Thiếu khai báo {f}.")
    return json.loads(f.read_text(encoding="utf-8"))


def session():
    from google.auth.transport.requests import AuthorizedSession
    from google.oauth2 import service_account
    cred = service_account.Credentials.from_service_account_file(
        str(SA_FILE), scopes=["https://www.googleapis.com/auth/drive"])
    return AuthorizedSession(cred)


def api(sess, method, url, **kw):
    """Gọi Drive, thử lại khi lỗi tạm (429/5xx)."""
    for i in range(4):
        r = sess.request(method, url, timeout=120, **kw)
        if r.status_code in (429, 500, 502, 503, 504):
            time.sleep(5 * (i + 1))
            continue
        return r
    return r


def walk(sess, root_id):
    """Mọi file (không phải thư mục) dưới thư mục gốc, kèm đường dẫn thư mục."""
    out, stack = [], [(root_id, "")]
    while stack:
        fid, path = stack.pop()
        token = None
        while True:
            p = {"q": f"'{fid}' in parents and trashed=false", "pageSize": 1000, "supportsAllDrives": "true",
                 "includeItemsFromAllDrives": "true",
                 "fields": "nextPageToken,files(id,name,mimeType,createdTime,size)"}
            if token:
                p["pageToken"] = token
            r = api(sess, "GET", f"{API}/files", params=p)
            if r.status_code != 200:
                raise RuntimeError(f"Không liệt kê được thư mục {fid}: HTTP {r.status_code} {r.text[:300]}")
            j = r.json()
            for f in j["files"]:
                if f["mimeType"] == FOLDER:
                    stack.append((f["id"], f"{path}/{f['name']}"))
                else:
                    f["path"] = path or "/"
                    out.append(f)
            token = j.get("nextPageToken")
            if not token:
                break
    return out


def kind_of(f):
    m = f["mimeType"]
    if m.startswith("video/"):
        return "video"
    if m.startswith("image/"):
        return "image"
    if m in ("text/html", "application/zip", "application/x-zip-compressed"):
        return "playable"
    return None


def ext_of(f):
    e = Path(f["name"]).suffix.lstrip(".").lower()
    return e or MIME_EXT.get(f["mimeType"], "")


def ffbin(name):
    exe = ROOT / "tools" / "bin" / (name + (".exe" if sys.platform == "win32" else ""))
    return str(exe) if exe.exists() else (shutil.which(name) or name)


def download(sess, fid, dest):
    r = api(sess, "GET", f"{API}/files/{fid}", params={"alt": "media", "supportsAllDrives": "true"}, stream=True)
    if r.status_code != 200:
        raise RuntimeError(f"Tải file {fid} lỗi HTTP {r.status_code}")
    with open(dest, "wb") as fh:
        for chunk in r.iter_content(1 << 20):
            fh.write(chunk)


def run_quiet(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          creationflags=NO_WINDOW, **kw)


def preview_video(src, dst):
    from PIL import Image
    r = run_quiet([ffbin("ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)])
    dur = float(r.stdout.strip() or 0)
    if dur <= 0:
        raise RuntimeError("ffprobe không đọc được thời lượng")
    frames = []
    for i, frac in enumerate((0.08, 0.35, 0.65, 0.96)):
        fp = dst.with_suffix(f".f{i}.jpg")
        run_quiet([ffbin("ffmpeg"), "-v", "error", "-ss", f"{dur * frac:.2f}", "-i", str(src), "-frames:v", "1",
                   "-vf", "scale=360:-2", "-y", str(fp)])
        if fp.exists():
            frames.append(Image.open(fp).convert("RGB"))
    if not frames:
        raise RuntimeError("ffmpeg không tách được khung hình")
    w, h = frames[0].size
    sheet = Image.new("RGB", (w * 2, h * 2), "white")
    for i, im in enumerate(frames):
        sheet.paste(im.resize((w, h)), ((i % 2) * w, (i // 2) * h))
    sheet.save(dst, quality=85)
    for i in range(4):
        dst.with_suffix(f".f{i}.jpg").unlink(missing_ok=True)
    return f"{dur:.0f}s"


def preview_image(src, dst):
    from PIL import Image, ImageOps
    try:
        import pillow_heif
        pillow_heif.register_heif_opener()
    except ImportError:
        pass
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    im.thumbnail((1280, 1280))
    im.save(dst, quality=85)


def preview_playable(src, dst):
    if zipfile.is_zipfile(src):
        with zipfile.ZipFile(src) as z:
            names = z.namelist()
            idx = next((n for n in names if n.lower().endswith("index.html")), None)
            head = "ZIP gồm: " + ", ".join(names[:40]) + "\n\n"
            text = z.read(idx).decode("utf-8", "replace") if idx else ""
    else:
        head, text = "", Path(src).read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"data:[a-z/+.-]+;base64,[A-Za-z0-9+/=]+", "data:<base64 đã cắt>", text)
    dst.write_text(head + text[:6000], encoding="utf-8")


def prepare(sess, f, work):
    """Tải + dựng bản xem trước. Trả (đường dẫn xem trước hoặc None, ghi chú)."""
    kind = kind_of(f)
    raw = work / f"{f['id']}.raw"
    try:
        download(sess, f["id"], raw)
        if kind == "video":
            dst = work / f"{f['id']}.jpg"
            return dst, "lưới 4 khung hình theo thứ tự thời gian (trái→phải, trên→dưới), thời lượng " + preview_video(raw, dst)
        if kind == "image":
            dst = work / f"{f['id']}.jpg"
            preview_image(raw, dst)
            return dst, "ảnh thu nhỏ"
        dst = work / f"{f['id']}.txt"
        preview_playable(raw, dst)
        return dst, "mã nguồn HTML (đã cắt base64)"
    except Exception as e:  # file hỏng/không đọc được → vẫn cho Claude thử đặt theo tên + ngữ cảnh
        return None, f"không dựng được bản xem trước: {e}"
    finally:
        raw.unlink(missing_ok=True)


def build_prompt(c, rules, existing, items, catalog, errors=None):
    lines = [
        f"Bạn đặt tên file creative cho sản phẩm {c.get('product_code', '')} trên Google Drive. Làm đúng QUY TẮC dưới đây, không sáng tạo thêm.",
        "", "=== QUY TẮC ĐẶT TÊN (nguồn sự thật) ===", rules, "=== HẾT QUY TẮC ===", "",
        "Bổ sung cho loại file ảnh (quy tắc gốc chưa nêu): Loại = `Image` cho mọi ảnh tĩnh (ảnh chụp, ảnh before/after, ảnh thành phẩm...); "
        f"vẫn theo mẫu {c.get('product_code', '')}_Image_[DDMM]_[nội-dung] và mọi lưu ý còn lại.", "",
        "Với video: phân loại `Timelapse` (quá trình tô tranh tua nhanh TRONG app, thường toàn màn hình app/tranh) hay `Video` "
        "(quay/dựng thao tác thật: người, tay cầm iPad, hướng dẫn, ASMR, đồ vật ngoài đời). Playable (.html/.zip) luôn là `Playable`.",
        "Phần nội dung: tiếng Anh, 2–3 từ, chữ thường, nối bằng '-', mô tả thứ NHÌN THẤY (đối tượng chính + hành động/đồ vật). "
        "Cùng một tranh ở nhiều file thì dùng đúng cùng nội dung — XEM DANH SÁCH TÊN ĐÃ CÓ dưới đây và dùng lại nguyên văn khi nhận ra cùng tranh. "
        "Nếu tên file gốc chứa mã tranh (dãy 6–10 chữ số) thì tra danh mục tranh để lấy tên tranh: "
        f"`{catalog}` (cột picture_id, title_en) bằng Grep, rồi rút gọn thành 2–3 từ. "
        "KHÔNG đưa chữ tôn giáo/LGBTQ+/hôn nhân vào nội dung. Chỉ trả `noi_dung`, KHÔNG tự thêm Loại/ngày/đuôi/hậu tố -2 (hệ thống tự thêm).", "",
        "=== TÊN ĐÃ CÓ TRONG THƯ MỤC (để dùng lại nội dung cho cùng tranh) ===", *existing, "=== HẾT ===", "",
        "=== FILE CẦN ĐẶT TÊN ===",
    ]
    for it in items:
        lines.append(f"- id: {it['id']} | tên gốc: {it['name']} | thư mục: {it['path']} | định dạng: {it['mimeType']} | "
                     f"xem trước: {it['preview'] or '(không có)'} ({it['note']})")
    if errors:
        lines += ["", "LẦN TRƯỚC các id sau bị loại, sửa theo lý do:", *errors]
    lines += ["", "Dùng Read để NHÌN từng file xem trước (ảnh/lưới khung hình/văn bản) trước khi đặt tên. "
              "Trả về DUY NHẤT một mảng JSON, không chữ nào khác, mỗi phần tử: "
              '{"id": "...", "loai": "Timelapse|Video|Playable|Image", "noi_dung": "two-or-three-words"}. '
              'Không xác định được thì đặt "noi_dung": null.']
    return "\n".join(lines)


def ask_claude(prompt, work):
    claude = shutil.which("claude")
    if not claude:
        raise RuntimeError("Không thấy lệnh `claude` trong PATH của lịch chạy.")
    r = subprocess.run(
        [claude, "-p", "--permission-mode", "acceptEdits", "--allowedTools", "Read", "Grep", "Glob",
         "--add-dir", str(work), "--max-turns", "40"],
        input=prompt, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
        timeout=1500, creationflags=NO_WINDOW)
    if r.returncode != 0:
        raise RuntimeError(f"claude -p exit={r.returncode}: {(r.stdout + r.stderr)[-600:]}")
    m = re.search(r"\[.*\]", r.stdout, re.S)
    if not m:
        raise RuntimeError("Claude không trả mảng JSON: " + r.stdout[-400:])
    return json.loads(m.group(0))


def validate(it, ans, kind):
    """Luật cứng sau Claude. Trả (loai, noi_dung) hoặc raise ValueError(lý do)."""
    loai = (ans.get("loai") or "").strip().capitalize() if ans else ""
    nd = (ans.get("noi_dung") or "") if ans else ""
    nd = nd.strip().lower()
    if not nd:
        raise ValueError("chưa xác định được nội dung")
    if loai not in LOAI:
        raise ValueError(f"Loại `{loai}` không hợp lệ (chỉ {', '.join(LOAI)})")
    if kind == "image" and loai != "Image":
        raise ValueError("file ảnh phải là Loại Image")
    if kind == "playable" and loai != "Playable":
        raise ValueError("file .html/.zip phải là Loại Playable")
    if kind == "video" and loai not in ("Video", "Timelapse"):
        raise ValueError("file video chỉ là Video hoặc Timelapse")
    if not OK_CONTENT.match(nd):
        raise ValueError(f"nội dung `{nd}` sai dạng: phải 2–3 từ tiếng Anh, chữ thường, nối bằng '-', không dấu/ký tự lạ")
    return loai, nd


def unique_stem(loai, ddmm, nd, taken):
    base = f"AA_{loai}_{ddmm}_{nd}"
    stem, n = base, 1
    while stem.lower() in taken:
        n += 1
        stem = f"{base}-{n}"
    taken.add(stem.lower())
    return stem


def lock():
    if LOCK_FILE.exists() and time.time() - LOCK_FILE.stat().st_mtime < 3600:
        return False
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    LOCK_FILE.write_text(str(os.getpid()), encoding="utf-8")
    return True


def run(product, dry_run, limit):
    c = cfg(product)
    sess = session()
    files = walk(sess, c["root_folder_id"])
    taken = {Path(f["name"]).stem.lower() for f in files if OK_NAME.match(f["name"])}
    existing = sorted(f"{f['path']}/{f['name']}" for f in files if OK_NAME.match(f["name"]))
    tz = timezone(timedelta(hours=c["tz_offset_hours"]))
    now = datetime.now(timezone.utc)
    state = json.loads(STATE_FILE.read_text(encoding="utf-8")) if STATE_FILE.exists() else {}

    todo = []
    for f in files:
        if OK_NAME.match(f["name"]):
            continue
        if not kind_of(f):
            log(f"Bỏ qua (không phải video/ảnh/playable): {f['path']}/{f['name']} [{f['mimeType']}]")
            continue
        created = datetime.fromisoformat(f["createdTime"].replace("Z", "+00:00"))
        if now - created < timedelta(minutes=c["min_age_minutes"]):
            continue  # đang upload dở
        if state.get(f["id"], {}).get("fails", 0) >= MAX_FAILS:
            continue
        f["ddmm"] = f"{created.astimezone(tz):%d%m}"
        f["created_dt"] = created
        todo.append(f)
    todo.sort(key=lambda f: (f["created_dt"], f["name"]))
    if limit:
        todo = todo[:limit]
    if not todo:
        log(f"Quét {len(files)} file — không có file mới cần đổi tên.")
        return 0
    log(f"Quét {len(files)} file — {len(todo)} file cần đổi tên.")

    catalogs = sorted(glob.glob(str(ROOT / c["picture_catalog_glob"])))
    catalog = Path(catalogs[-1]).relative_to(ROOT).as_posix() if catalogs else "(không có danh mục)"
    rules = (ROOT / c["naming_doc"]).read_text(encoding="utf-8")
    work = Path(tempfile.mkdtemp(prefix="drive_rename_"))
    failed = renamed = 0
    try:
        for i in range(0, len(todo), c["batch_size"]):
            batch = todo[i:i + c["batch_size"]]
            for f in batch:
                prev, note = prepare(sess, f, work)
                f["preview"], f["note"] = (str(prev) if prev else None), note
            answers, errors = {}, None
            for attempt in (1, 2):
                pending = [f for f in batch if f["id"] not in answers]
                if not pending:
                    break
                try:
                    got = ask_claude(build_prompt(c, rules, existing, pending, catalog, errors), work)
                except Exception as e:
                    log(f"LỖI gọi Claude (lượt {attempt}): {e}")
                    break
                errors = []
                by_id = {a.get("id"): a for a in got if isinstance(a, dict)}
                for f in pending:
                    try:
                        answers[f["id"]] = validate(f, by_id.get(f["id"]), kind_of(f))
                    except ValueError as e:
                        errors.append(f"- {f['id']}: {e}")
            for f in batch:
                if f["id"] not in answers:
                    st = state.setdefault(f["id"], {"fails": 0})
                    st["fails"] += 1
                    failed += 1
                    log(f"KHÔNG đặt được tên (lần {st['fails']}/{MAX_FAILS}): {f['path']}/{f['name']}")
                    continue
                loai, nd = answers[f["id"]]
                new = f"{unique_stem(loai, f['ddmm'], nd, taken)}.{ext_of(f)}"
                if dry_run:
                    log(f"[DRY-RUN] {f['path']}/{f['name']}  →  {new}")
                    continue
                r = api(sess, "PATCH", f"{API}/files/{f['id']}", params={"supportsAllDrives": "true"}, json={"name": new})
                if r.status_code != 200:
                    st = state.setdefault(f["id"], {"fails": 0})
                    st["fails"] += 1
                    failed += 1
                    log(f"LỖI đổi tên {f['name']} → {new}: HTTP {r.status_code} {r.text[:300]}")
                    continue
                renamed += 1
                existing.append(f"{f['path']}/{new}")
                log(f"ĐỔI TÊN {f['path']}/{f['name']}  →  {new}")
                with open(LEDGER, "a", encoding="utf-8") as fh:
                    fh.write(json.dumps({"time": datetime.now().isoformat(timespec="seconds"), "id": f["id"],
                                         "old": f["name"], "new": new, "path": f["path"]}, ensure_ascii=False) + "\n")
            for p in work.iterdir():
                p.unlink(missing_ok=True)
    finally:
        shutil.rmtree(work, ignore_errors=True)
        STATE_FILE.write_text(json.dumps(state, indent=1), encoding="utf-8")
    log(f"Xong: đã đổi {renamed}, lỗi {failed}.")
    return 1 if failed else 0


def install(product, remove=False):
    name = TASK.format(p=product)
    if sys.platform != "win32":
        line = f"*/{cfg(product)['interval_minutes']} * * * * cd {ROOT} && {sys.executable} scripts/drive_rename_creatives.py --product {product}"
        sys.exit("Gỡ dòng tương ứng trong `crontab -e`." if remove else f"Máy không phải Windows — thêm dòng này vào `crontab -e`:\n{line}")
    if remove:
        r = subprocess.run(["schtasks", "/Delete", "/TN", name, "/F"], capture_output=True, text=True)
        sys.exit(r.stdout + r.stderr)
    py = Path(sys.executable)
    pyw = py.with_name("pythonw.exe")  # không bật cửa sổ đen mỗi lần quét
    exe = pyw if pyw.exists() else py
    n = int(cfg(product)["interval_minutes"])
    ps = f"""
$a = New-ScheduledTaskAction -Execute '{exe}' -Argument 'scripts\\drive_rename_creatives.py --product {product}' -WorkingDirectory '{ROOT}'
$t = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval (New-TimeSpan -Minutes {n}) -RepetitionDuration (New-TimeSpan -Days 3650)
$s = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 1) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName '{name}' -Action $a -Trigger $t -Settings $s -Description 'Tự đổi tên file creative mới upload lên Drive (quy tắc AA_[Loại]_[DDMM]_[nội-dung])' -Force | Out-Null
Get-ScheduledTask -TaskName '{name}' | Select-Object TaskName,State | Format-List
(Get-ScheduledTaskInfo -TaskName '{name}').NextRunTime
"""
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True, encoding="utf-8")
    print(r.stdout + r.stderr)
    sys.exit(r.returncode)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True)
    ap.add_argument("--dry-run", action="store_true", help="Chỉ in kế hoạch đổi tên, không đổi")
    ap.add_argument("--limit", type=int, help="Chỉ xử lý N file đầu (chạy thử)")
    ap.add_argument("--install", action="store_true", help="Đăng ký lịch quét định kỳ theo interval_minutes trong creative-drive-watch.json")
    ap.add_argument("--uninstall", action="store_true")
    a = ap.parse_args()
    if a.install or a.uninstall:
        install(a.product, remove=a.uninstall)
    if not lock():
        log("Đang có lượt chạy khác — bỏ qua.")
        return
    try:
        code = run(a.product, a.dry_run, a.limit)
    except BaseException:  # lịch chạy ngầm không có màn hình → phải để lại dấu vết trong log
        import traceback
        log("DỪNG BẤT THƯỜNG:\n" + traceback.format_exc())
        raise
    finally:
        LOCK_FILE.unlink(missing_ok=True)
    sys.exit(code)


if __name__ == "__main__":
    main()
