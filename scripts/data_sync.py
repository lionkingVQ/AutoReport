#!/usr/bin/env python3
"""ĐẨY / KÉO dữ liệu nặng giữa repo và kho ngoài, theo sổ tay.

Cặp với `scripts/data_manifest.py`: sổ tay nói *có gì*, script này chuyển *byte*.

Nguyên tắc:
  * **Chỉ nhánh ĐÃ KHAI** trong `config/data_lake.json` → `managed` được đẩy ra ngoài. Ngoài
    danh sách đó thì từ chối, kèm lý do — để không ai lỡ đẩy dữ liệu đang dùng hằng ngày ra
    chỗ phải chờ tải mới đọc được.
  * **Nội dung định địa chỉ bằng mã băm** (`<2 ký tự đầu>/<mã băm>`): cùng nội dung thì chỉ
    một bản trên kho, đổi tên file không sinh bản mới, và kéo về luôn kiểm được đúng byte.
  * **Mặc định là DIỄN TẬP.** Muốn chạy thật thì `--apply`. Đẩy xong KHÔNG xoá bản local, trừ
    khi nói rõ `--prune`.
  * **Không bao giờ ghi đè im lặng.** Kéo về mà file local khác mã băm → báo và bỏ qua, chỉ
    ghi đè khi có `--force`.

Kho (khai ở `config/data_lake.json` → `backend`):
  * `local_dir`     — thư mục trên máy / ổ mạng (dùng để kiểm chứng vòng đẩy-kéo)
  * `gdrive_shared` — Google Drive (Shared Drive; tài khoản dịch vụ KHÔNG ghi được My Drive)
  * `gcs`           — Google Cloud Storage

CLI:
    python scripts/data_sync.py --push                      # diễn tập
    python scripts/data_sync.py --push --apply
    python scripts/data_sync.py --pull --apply              # kéo file trong sổ mà đĩa không có
    python scripts/data_sync.py --status
    python scripts/data_sync.py --roundtrip --store <thư mục>   # tự kiểm đẩy → xoá → kéo → so băm
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from data_manifest import (  # noqa: E402
    file_hash,
    is_managed,
    load_lake,
    managed_globs,
    read_manifest,
    write_manifest,
)
from registry import repo_root  # noqa: E402


class LakeError(RuntimeError):
    """Kho chưa khai đủ / không với tới được — báo rõ, không im lặng bỏ qua."""


def object_key(hash_str: str) -> str:
    """`<2 ký tự đầu>/<mã băm>` — chia thư mục để một kho không có 100.000 file cùng cấp."""
    h = str(hash_str).split(":", 1)[-1]
    if len(h) < 4:
        raise LakeError(f"Mã băm không hợp lệ trong sổ: {hash_str!r}")
    return f"{h[:2]}/{h}"


# --------------------------------------------------------------------- kho

class LocalDirStore:
    """Kho là một thư mục (máy hoặc ổ mạng)."""

    kind = "local_dir"

    def __init__(self, path: Path):
        self.root = Path(path)

    def describe(self) -> str:
        return f"thư mục {self.root}"

    def exists(self, key: str) -> bool:
        return (self.root / key).is_file()

    def put(self, key: str, src: Path) -> str:
        dst = self.root / key
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        return f"{self.kind}:{key}"

    def get(self, key: str, dst: Path) -> None:
        src = self.root / key
        if not src.is_file():
            raise LakeError(f"Kho không có object {key}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


class GcsStore:
    kind = "gcs"

    def __init__(self, bucket: str, prefix: str, creds: Path):
        try:
            from google.cloud import storage  # noqa: F401
            from google.oauth2 import service_account
        except ImportError:
            raise LakeError("Thiếu thư viện Google Cloud Storage. Chạy: python setup.py")
        from google.cloud import storage
        if not creds.exists():
            raise LakeError(f"Không tìm thấy chìa khoá {creds}")
        c = service_account.Credentials.from_service_account_file(str(creds))
        self.bucket = storage.Client(credentials=c, project=c.project_id).bucket(bucket)
        self.prefix = (prefix or "").strip("/")

    def _blob(self, key: str):
        return self.bucket.blob(f"{self.prefix}/{key}" if self.prefix else key)

    def describe(self) -> str:
        return f"gs://{self.bucket.name}/{self.prefix}"

    def exists(self, key: str) -> bool:
        return self._blob(key).exists()

    def put(self, key: str, src: Path) -> str:
        self._blob(key).upload_from_filename(str(src))
        return f"gs://{self.bucket.name}/{self.prefix}/{key}"

    def get(self, key: str, dst: Path) -> None:
        b = self._blob(key)
        if not b.exists():
            raise LakeError(f"Kho không có object {key}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        b.download_to_filename(str(dst))


class GDriveStore:
    """Google Drive trong Shared Drive. Cây thư mục 2 cấp theo mã băm, tra bằng tên."""

    kind = "gdrive_shared"

    def __init__(self, root_folder_id: str, creds: Path):
        try:
            from google.oauth2 import service_account
            from googleapiclient.discovery import build
        except ImportError:
            raise LakeError("Thiếu thư viện Google API. Chạy: python setup.py")
        if not creds.exists():
            raise LakeError(f"Không tìm thấy chìa khoá {creds}")
        c = service_account.Credentials.from_service_account_file(
            str(creds), scopes=["https://www.googleapis.com/auth/drive"])
        self.svc = build("drive", "v3", credentials=c)
        self.root = root_folder_id
        self._folders: dict = {}

    def describe(self) -> str:
        return f"Google Drive folder {self.root}"

    def _folder(self, name: str) -> str:
        if name in self._folders:
            return self._folders[name]
        q = (f"name = '{name}' and '{self.root}' in parents and "
             "mimeType = 'application/vnd.google-apps.folder' and trashed = false")
        r = self.svc.files().list(q=q, fields="files(id)", supportsAllDrives=True,
                                  includeItemsFromAllDrives=True).execute()
        files = r.get("files") or []
        if files:
            fid = files[0]["id"]
        else:
            fid = self.svc.files().create(
                body={"name": name, "mimeType": "application/vnd.google-apps.folder",
                      "parents": [self.root]},
                fields="id", supportsAllDrives=True).execute()["id"]
        self._folders[name] = fid
        return fid

    def _find(self, key: str):
        shard, name = key.split("/", 1)
        fid = self._folder(shard)
        q = f"name = '{name}' and '{fid}' in parents and trashed = false"
        r = self.svc.files().list(q=q, fields="files(id)", supportsAllDrives=True,
                                  includeItemsFromAllDrives=True).execute()
        files = r.get("files") or []
        return (files[0]["id"] if files else None), fid, name

    def exists(self, key: str) -> bool:
        return self._find(key)[0] is not None

    def put(self, key: str, src: Path) -> str:
        from googleapiclient.http import MediaFileUpload
        got, fid, name = self._find(key)
        if got:
            return f"drive:{got}"
        media = MediaFileUpload(str(src), resumable=False)
        created = self.svc.files().create(body={"name": name, "parents": [fid]},
                                          media_body=media, fields="id",
                                          supportsAllDrives=True).execute()
        return f"drive:{created['id']}"

    def get(self, key: str, dst: Path) -> None:
        from googleapiclient.http import MediaIoBaseDownload
        got, _fid, _name = self._find(key)
        if not got:
            raise LakeError(f"Kho không có object {key}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        req = self.svc.files().get_media(fileId=got, supportsAllDrives=True)
        with dst.open("wb") as fh:
            dl = MediaIoBaseDownload(fh, req)
            done = False
            while not done:
                _st, done = dl.next_chunk()


def open_store(lake: dict, root: Path, override_dir: str | None = None) -> object:
    if override_dir:
        p = Path(override_dir)
        return LocalDirStore(p if p.is_absolute() else root / p)
    name = str(lake.get("backend") or "").strip()
    if not lake.get("enabled", False):
        raise LakeError(
            f"{'config/data_lake.json'} đang `enabled: false` — kho ngoài chưa bật. "
            "Bật rồi khai tham số của kho, hoặc truyền --store <thư mục> để dùng tạm một thư mục."
        )
    spec = (lake.get("backends") or {}).get(name)
    if not spec:
        valid = ", ".join(k for k in (lake.get("backends") or {}) if not k.startswith("_"))
        raise LakeError(f"Kho '{name}' chưa khai trong config/data_lake.json. Hợp lệ: {valid}")
    if name == "local_dir":
        p = spec.get("path")
        if not p:
            raise LakeError(
                "Kho `local_dir` chưa khai `path` trong config/data_lake.json "
                "(hoặc truyền --store <thư mục>). Không có mặc định: đoán chỗ chứa dữ liệu "
                "là cách nhanh nhất để mất dữ liệu."
            )
        pp = Path(p)
        return LocalDirStore(pp if pp.is_absolute() else root / pp)
    if name == "gcs":
        if not spec.get("bucket"):
            raise LakeError("Kho `gcs` chưa khai `bucket` trong config/data_lake.json.")
        return GcsStore(spec["bucket"], spec.get("prefix") or "", root / (spec.get("credentials") or ""))
    if name == "gdrive_shared":
        if not spec.get("root_folder_id"):
            raise LakeError(
                "Kho `gdrive_shared` chưa khai `root_folder_id`. Lưu ý: tài khoản dịch vụ chỉ "
                "ghi được thư mục trong Shared Drive, KHÔNG ghi My Drive (lỗi 403 quota)."
            )
        return GDriveStore(spec["root_folder_id"], root / (spec.get("credentials") or ""))
    raise LakeError(f"Kho '{name}' chưa có bộ nối trong data_sync.py.")


# ------------------------------------------------------------------ hành động

def push(root: Path, lake: dict, store, apply: bool, prune: bool, only: str | None) -> int:
    man_rel = lake.get("manifest") or "manifests/data-lake.jsonl"
    entries = read_manifest(root, man_rel)
    globs = managed_globs(lake)
    sent = skipped = missing = refused = 0
    pruned_bytes = 0
    for rel, e in list(entries.items()):
        if only and not is_managed(rel, [only]):
            continue
        if not is_managed(rel, globs):
            print(f"  TỪ CHỐI {rel} — không nằm trong nhánh đã khai `managed`")
            refused += 1
            continue
        p = root / rel
        if not p.exists():
            missing += 1
            continue
        key = object_key(e["hash"])
        if store.exists(key):
            skipped += 1
        else:
            if apply:
                obj = store.put(key, p)
                e["object"] = obj
            sent += 1
        if apply and not e.get("object"):
            e["object"] = f"{getattr(store, 'kind', '?')}:{key}"
        if prune and apply and store.exists(key):
            pruned_bytes += p.stat().st_size
            p.unlink()
    if apply:
        write_manifest(root, man_rel, entries)
    verb = "ĐÃ ĐẨY" if apply else "SẼ ĐẨY (diễn tập)"
    print(f"[sync] {verb}: {sent} file mới · {skipped} đã có trên kho · {missing} không có trên đĩa"
          + (f" · {refused} bị từ chối" if refused else ""))
    if prune:
        print(f"[sync] {'đã xoá' if apply else 'sẽ xoá'} bản local: {pruned_bytes / 1048576:.1f} MB")
    if not apply:
        print("[sync] Đây là diễn tập. Thêm --apply để chạy thật.")
    return 0


def pull(root: Path, lake: dict, store, apply: bool, only: str | None, force: bool) -> int:
    man_rel = lake.get("manifest") or "manifests/data-lake.jsonl"
    entries = read_manifest(root, man_rel)
    verify_hash = bool((lake.get("policy") or {}).get("verify_hash", True))
    got = have = conflict = absent = bad = 0
    for rel, e in entries.items():
        if only and not is_managed(rel, [only]):
            continue
        p = root / rel
        key = object_key(e["hash"])
        if p.exists():
            algo, _, want = str(e["hash"]).partition(":")
            if not verify_hash or file_hash(p, algo) == want:
                have += 1
                continue
            if not force:
                print(f"  KHÁC BĂM (giữ nguyên) {rel} — dùng --force nếu muốn lấy bản trên kho")
                conflict += 1
                continue
        if not store.exists(key):
            print(f"  KHO THIẾU {rel} → object {key}")
            absent += 1
            continue
        if apply:
            store.get(key, p)
            if verify_hash:
                algo, _, want = str(e["hash"]).partition(":")
                if file_hash(p, algo) != want:
                    print(f"  BĂM SAI SAU KHI KÉO {rel} — đã xoá bản vừa tải, KHÔNG dùng file này")
                    p.unlink(missing_ok=True)
                    bad += 1
                    continue
        got += 1
    verb = "ĐÃ KÉO" if apply else "SẼ KÉO (diễn tập)"
    print(f"[sync] {verb}: {got} file · {have} đã đúng trên đĩa · {absent} kho thiếu"
          + (f" · {conflict} khác băm (giữ nguyên)" if conflict else "")
          + (f" · {bad} tải về sai băm" if bad else ""))
    if not apply:
        print("[sync] Đây là diễn tập. Thêm --apply để chạy thật.")
    return 1 if (absent or bad) else 0


def status(root: Path, lake: dict, store) -> int:
    man_rel = lake.get("manifest") or "manifests/data-lake.jsonl"
    entries = read_manifest(root, man_rel)
    on_disk = sum(1 for rel in entries if (root / rel).exists())
    bytes_disk = sum((root / rel).stat().st_size for rel in entries if (root / rel).exists())
    in_store = 0
    if store is not None:
        for e in entries.values():
            try:
                if store.exists(object_key(e["hash"])):
                    in_store += 1
            except Exception:
                break
    print(f"[sync] sổ: {len(entries)} file · trên đĩa: {on_disk} ({bytes_disk / 1073741824:.2f} GB)"
          + (f" · trên kho: {in_store}" if store is not None else " · kho: chưa mở được"))
    print(f"[sync] kho: {store.describe() if store is not None else 'chưa bật'}")
    return 0


def roundtrip(root: Path, lake: dict, store_dir: str) -> int:
    """Tự kiểm: đẩy 1 file → xoá bản local → kéo về → so mã băm. Không đụng dữ liệu thật."""
    import tempfile

    ok = True

    def chk(label, cond, extra=""):
        nonlocal ok
        print(f"  {'OK  ' if cond else 'FAIL'} {label} {extra}")
        ok = ok and bool(cond)

    tmp = Path(tempfile.mkdtemp(prefix="lake_roundtrip_"))
    try:
        work = tmp / "repo"
        rel = "Raw Data/Market Metrics/ja/2026/AppTweak/_raw/probe.json"
        p = work / rel
        p.parent.mkdir(parents=True)
        payload = json.dumps({"probe": "data-lake round-trip", "n": list(range(200))}, ensure_ascii=False)
        p.write_text(payload, encoding="utf-8")

        lake_t = {
            "enabled": True,
            "backend": "local_dir",
            "backends": {"local_dir": {"path": str(Path(store_dir) if store_dir else tmp / "store")}},
            "manifest": "manifests/data-lake.jsonl",
            "policy": {"hash": "sha256", "verify_hash": True},
            "managed": [{"glob": "Raw Data/Market Metrics/*/*/AppTweak/_raw/**"}],
        }
        from data_manifest import build as build_manifest
        entries, _stats = build_manifest(work, lake_t)
        write_manifest(work, lake_t["manifest"], entries)
        chk("lập sổ được file thử", len(entries) == 1)

        st = open_store(lake_t, work)
        push(work, lake_t, st, apply=True, prune=False, only=None)
        chk("đẩy xong thì kho CÓ object", st.exists(object_key(entries[rel]["hash"])))

        entries2 = read_manifest(work, lake_t["manifest"])
        chk("sổ ghi lại địa chỉ trên kho", bool(entries2[rel].get("object")), entries2[rel].get("object"))

        p.unlink()
        chk("đã xoá bản local (giả lập máy mới clone)", not p.exists())
        rc = pull(work, lake_t, st, apply=True, only=None, force=False)
        chk("kéo về không lỗi", rc == 0)
        chk("file trở lại đúng chỗ", p.exists())
        chk("nội dung giống từng byte", p.read_text(encoding="utf-8") == payload)
        algo, _, want = str(entries[rel]["hash"]).partition(":")
        chk("mã băm khớp sổ", file_hash(p, algo) == want)

        p.write_text("SỬA TAY", encoding="utf-8")
        rc = pull(work, lake_t, st, apply=True, only=None, force=False)
        chk("file local khác băm thì KHÔNG bị ghi đè im lặng", p.read_text(encoding="utf-8") == "SỬA TAY")
        rc = pull(work, lake_t, st, apply=True, only=None, force=True)
        chk("--force mới ghi đè", p.read_text(encoding="utf-8") == payload)

        bad = work / "Raw Data/Market Metrics/ja/2026/AppTweak/kw.csv"
        bad.write_text("a,b\n", encoding="utf-8")
        entries3 = read_manifest(work, lake_t["manifest"])
        entries3["Raw Data/Market Metrics/ja/2026/AppTweak/kw.csv"] = {
            "path": "Raw Data/Market Metrics/ja/2026/AppTweak/kw.csv",
            "size": bad.stat().st_size, "hash": f"sha256:{file_hash(bad)}", "scope": "vertical:ja", "object": None,
        }
        write_manifest(work, lake_t["manifest"], entries3)
        print("  — thử đẩy file NGOÀI nhánh đã khai:")
        push(work, lake_t, st, apply=True, prune=False, only=None)
        chk("file ngoài nhánh đã khai bị TỪ CHỐI đẩy",
            not st.exists(object_key(entries3["Raw Data/Market Metrics/ja/2026/AppTweak/kw.csv"]["hash"])))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Đẩy/kéo dữ liệu nặng giữa repo và kho ngoài")
    ap.add_argument("--push", action="store_true")
    ap.add_argument("--pull", action="store_true")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--roundtrip", action="store_true", help="tự kiểm vòng đẩy → xoá → kéo (không đụng dữ liệu thật)")
    ap.add_argument("--apply", action="store_true", help="chạy thật (mặc định là diễn tập)")
    ap.add_argument("--prune", action="store_true", help="đẩy xong thì xoá bản local")
    ap.add_argument("--force", action="store_true", help="kéo về ghi đè cả khi file local khác mã băm")
    ap.add_argument("--only", help="giới hạn theo glob")
    ap.add_argument("--store", help="dùng tạm một thư mục làm kho (bỏ qua khai báo backend)")
    args = ap.parse_args()

    root = repo_root()

    if args.roundtrip:
        return roundtrip(root, {}, args.store or "")

    lake = load_lake(root)
    try:
        store = open_store(lake, root, args.store)
    except LakeError as exc:
        if args.status:
            print(f"[sync] kho chưa dùng được: {exc}")
            return status(root, lake, None)
        print(f"[sync] {exc}", file=sys.stderr)
        return 2

    if args.push:
        return push(root, lake, store, args.apply, args.prune, args.only)
    if args.pull:
        return pull(root, lake, store, args.apply, args.only, args.force)
    return status(root, lake, store)


if __name__ == "__main__":
    raise SystemExit(main())
