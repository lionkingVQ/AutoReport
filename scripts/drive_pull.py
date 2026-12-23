"""Mirror Google Drive files/folders to a local repository directory.

Usage examples:
    python scripts/drive_pull.py --folder FOLDER_ID --out products/<MÃ>/product-info/brand-assets/logo
    python scripts/drive_pull.py --folder FOLDER_ID --out products/<MÃ>/product-info/brand-assets/mascot --recursive --dry-run
    python scripts/drive_pull.py --file FILE_ID_1 FILE_ID_2 --out products/<MÃ>/product-info

The CLI uses the workspace service account at config/sa-workspace.json with
Drive read-only scope. It is intentionally idempotent: files already present
with the same byte size are skipped.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")


REPO_ROOT = Path(__file__).resolve().parent.parent
SERVICE_ACCOUNT_PATH = REPO_ROOT / "config" / "sa-workspace.json"
DRIVE_SCOPE = ["https://www.googleapis.com/auth/drive.readonly"]
FOLDER_MIME = "application/vnd.google-apps.folder"
GOOGLE_APPS_PREFIX = "application/vnd.google-apps."
INVALID_FILENAME_CHARS = set('\\/:*?"<>|')


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Mirror Google Drive files/folders to a local directory via the workspace service account.",
    )
    parser.add_argument("--folder", help="Google Drive folder ID to mirror.")
    parser.add_argument("--file", nargs="+", help="Specific Google Drive file ID(s) to download.")
    parser.add_argument("--out", required=True, help="Output directory, resolved relative to the repository root.")
    parser.add_argument("--recursive", action="store_true", help="Recurse into subfolders and preserve folder names.")
    parser.add_argument(
        "--include-mime",
        default="image/,application/pdf",
        help='Comma-separated MIME prefixes to include. Default: "image/,application/pdf".',
    )
    parser.add_argument(
        "--skip-folder",
        action="append",
        default=[],
        help="Subfolder ID to skip entirely. Repeatable.",
    )
    parser.add_argument(
        "--skip-ext",
        default=".ai",
        help='Comma-separated file extensions to skip. Default: ".ai".',
    )
    parser.add_argument("--dry-run", action="store_true", help="List what would be pulled without downloading.")
    return parser


def resolve_out_dir(value: str) -> Path:
    raw = Path(value)
    out_dir = raw.resolve() if raw.is_absolute() else (REPO_ROOT / raw).resolve()
    try:
        out_dir.relative_to(REPO_ROOT)
    except ValueError as exc:
        raise ValueError(f"--out must resolve inside repository root: {out_dir}") from exc
    return out_dir


def csv_values(value: str) -> list[str]:
    return [part.strip() for part in value.split(",") if part.strip()]


def csv_extensions(value: str) -> set[str]:
    extensions: set[str] = set()
    for item in csv_values(value):
        ext = item.lower()
        if ext and not ext.startswith("."):
            ext = "." + ext
        if ext:
            extensions.add(ext)
    return extensions


def sanitize_filename(name: str) -> str:
    cleaned = "".join("_" if char in INVALID_FILENAME_CHARS else char for char in name)
    cleaned = cleaned.rstrip(" .")
    return cleaned or "unnamed"


def query_literal(value: str) -> str:
    return "'" + value.replace("\\", "\\\\").replace("'", "\\'") + "'"


def drive_service() -> Any:
    if not SERVICE_ACCOUNT_PATH.exists():
        raise FileNotFoundError("Missing config/sa-workspace.json.")
    from google.oauth2 import service_account
    from googleapiclient.discovery import build

    creds = service_account.Credentials.from_service_account_file(str(SERVICE_ACCOUNT_PATH), scopes=DRIVE_SCOPE)
    return build("drive", "v3", credentials=creds, cache_discovery=False)


def drive_size(item: dict[str, Any]) -> int | None:
    raw = item.get("size")
    if raw in (None, ""):
        return None
    try:
        return int(raw)
    except (TypeError, ValueError):
        return None


def matches_include_mime(mime_type: str, prefixes: list[str]) -> bool:
    return any(mime_type.startswith(prefix) for prefix in prefixes)


def skip_record(item: dict[str, Any], rel_path: str, reason: str) -> dict[str, Any]:
    record: dict[str, Any] = {
        "id": str(item.get("id") or ""),
        "name": str(item.get("name") or ""),
        "rel_path": rel_path,
        "reason": reason,
    }
    size = drive_size(item)
    if size is not None:
        record["bytes"] = size
    return record


def pulled_record(item: dict[str, Any], rel_path: str, size: int) -> dict[str, Any]:
    return {
        "id": str(item.get("id") or ""),
        "name": str(item.get("name") or ""),
        "rel_path": rel_path,
        "bytes": size,
    }


class DrivePuller:
    def __init__(
        self,
        *,
        out_dir: Path,
        recursive: bool,
        include_mime: list[str],
        skip_folders: set[str],
        skip_ext: set[str],
        dry_run: bool,
    ) -> None:
        self.service = drive_service()
        self.out_dir = out_dir
        self.recursive = recursive
        self.include_mime = include_mime
        self.skip_folders = skip_folders
        self.skip_ext = skip_ext
        self.dry_run = dry_run
        self.manifest: dict[str, list[dict[str, Any]]] = {"pulled": [], "skipped": [], "errors": []}

    def list_children(self, folder_id: str) -> list[dict[str, Any]]:
        items: list[dict[str, Any]] = []
        page_token: str | None = None
        while True:
            response = (
                self.service.files()
                .list(
                    q=f"{query_literal(folder_id)} in parents and trashed = false",
                    pageSize=1000,
                    fields="nextPageToken,files(id,name,mimeType,size,trashed)",
                    orderBy="folder,name_natural",
                    supportsAllDrives=True,
                    includeItemsFromAllDrives=True,
                    pageToken=page_token,
                )
                .execute()
            )
            items.extend(response.get("files") or [])
            page_token = response.get("nextPageToken")
            if not page_token:
                return items

    def get_file(self, file_id: str) -> dict[str, Any]:
        return (
            self.service.files()
            .get(fileId=file_id, fields="id,name,mimeType,size,trashed", supportsAllDrives=True)
            .execute()
        )

    def pull_folder(self, folder_id: str, relative_parts: tuple[str, ...] = ()) -> None:
        for item in self.list_children(folder_id):
            item_id = str(item.get("id") or "")
            name = str(item.get("name") or item_id)
            mime_type = str(item.get("mimeType") or "")

            if mime_type == FOLDER_MIME:
                folder_rel_parts = relative_parts + (sanitize_filename(name),)
                rel_path = str(Path(*folder_rel_parts)) if folder_rel_parts else ""
                if item_id in self.skip_folders:
                    print(f"skip folder: {rel_path or name} ({item_id})")
                    self.manifest["skipped"].append(skip_record(item, rel_path, "skip-folder"))
                    continue
                if self.recursive:
                    self.pull_folder(item_id, folder_rel_parts)
                else:
                    print(f"skip folder: {rel_path or name} (use --recursive)")
                    self.manifest["skipped"].append(skip_record(item, rel_path, "folder-not-recursed"))
                continue

            self.handle_file(item, relative_parts)

    def pull_files(self, file_ids: list[str]) -> None:
        for file_id in file_ids:
            try:
                self.handle_file(self.get_file(file_id), ())
            except Exception as exc:  # noqa: BLE001 - CLI should keep reporting per item.
                print(f"error: {file_id}: {exc}")
                self.manifest["errors"].append({"id": file_id, "error": str(exc)})

    def handle_file(self, item: dict[str, Any], relative_parts: tuple[str, ...]) -> None:
        item_id = str(item.get("id") or "")
        name = str(item.get("name") or item_id)
        mime_type = str(item.get("mimeType") or "")
        safe_name = sanitize_filename(name)
        rel_path = str(Path(*relative_parts, safe_name)) if relative_parts else safe_name
        suffix = Path(safe_name).suffix.lower()

        if item.get("trashed") is True:
            print(f"skip: {rel_path} (trashed)")
            self.manifest["skipped"].append(skip_record(item, rel_path, "trashed"))
            return
        if mime_type.startswith(GOOGLE_APPS_PREFIX) and mime_type != FOLDER_MIME:
            print(f"skip: {rel_path} (google-native: {mime_type})")
            self.manifest["skipped"].append(skip_record(item, rel_path, "google-native"))
            return
        if suffix in self.skip_ext:
            print(f"skip: {rel_path} (extension {suffix})")
            self.manifest["skipped"].append(skip_record(item, rel_path, f"skip-ext:{suffix}"))
            return
        if not matches_include_mime(mime_type, self.include_mime):
            print(f"skip: {rel_path} (mime {mime_type})")
            self.manifest["skipped"].append(skip_record(item, rel_path, f"mime:{mime_type}"))
            return

        expected_size = drive_size(item)
        target_path = self.out_dir / Path(*relative_parts) / safe_name if relative_parts else self.out_dir / safe_name

        if expected_size is not None and target_path.exists() and target_path.stat().st_size == expected_size:
            print(f"skip: {rel_path}")
            self.manifest["skipped"].append(skip_record(item, rel_path, "exists-same-size"))
            return

        if self.dry_run:
            print(f"dry-run: {rel_path} ({expected_size if expected_size is not None else 0} bytes)")
            self.manifest["pulled"].append(pulled_record(item, rel_path, expected_size or 0))
            return

        try:
            actual_size = self.download_file(item_id, target_path)
            print(f"pull: {rel_path} ({actual_size} bytes)")
            self.manifest["pulled"].append(pulled_record(item, rel_path, actual_size))
        except Exception as exc:  # noqa: BLE001 - CLI should keep reporting per item.
            print(f"error: {rel_path}: {exc}")
            self.manifest["errors"].append(
                {
                    "id": item_id,
                    "name": name,
                    "rel_path": rel_path,
                    "error": str(exc),
                }
            )

    def download_file(self, file_id: str, target_path: Path) -> int:
        from googleapiclient.http import MediaIoBaseDownload

        target_path.parent.mkdir(parents=True, exist_ok=True)
        temp_path = target_path.with_name(f".{target_path.name}.tmp")
        request = self.service.files().get_media(fileId=file_id, supportsAllDrives=True)
        try:
            with temp_path.open("wb") as handle:
                downloader = MediaIoBaseDownload(handle, request)
                done = False
                while not done:
                    _status, done = downloader.next_chunk()
            temp_path.replace(target_path)
            return target_path.stat().st_size
        finally:
            if temp_path.exists():
                temp_path.unlink()


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.folder and not args.file:
        parser.error("at least one of --folder or --file is required")

    try:
        out_dir = resolve_out_dir(args.out)
        if not args.dry_run:
            out_dir.mkdir(parents=True, exist_ok=True)
        puller = DrivePuller(
            out_dir=out_dir,
            recursive=args.recursive,
            include_mime=csv_values(args.include_mime),
            skip_folders=set(args.skip_folder),
            skip_ext=csv_extensions(args.skip_ext),
            dry_run=args.dry_run,
        )
        if args.folder:
            puller.pull_folder(args.folder)
        if args.file:
            puller.pull_files(args.file)
        print(json.dumps(puller.manifest, ensure_ascii=False, indent=2))
        return 0 if not puller.manifest["errors"] else 1
    except Exception as exc:  # noqa: BLE001 - top-level CLI error reporting.
        manifest = {"pulled": [], "skipped": [], "errors": [{"error": str(exc)}]}
        print(f"error: {exc}")
        print(json.dumps(manifest, ensure_ascii=False, indent=2))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
