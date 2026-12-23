"""handover — BÀN GIAO sổ ASA Autopilot khi khoá (ASA, MÃ) đổi máy (D4, 14/11/2026).

Sổ máy (chuỗi băm HMAC), file KILL và sổ writer của một sản phẩm chỉ nằm trên máy đang chạy (gitignore). Mọi máy chạy
được hệ thống (R1) nên khi khoá sản phẩm đổi chủ, máy mới phải NHẬN lại trạng thái máy cũ — nếu không: mất KILL
(nguy hiểm nhất), mất kích hoạt, cooldown/đóng băng vì người sửa, lịch sử đổi cho trần luỹ kế 28 ngày + thang ngân sách,
STRUCT_CREATED, test đang chạy, bộ nhớ học.

Lõi `autopilot_core/claims.py` chỉ VẬN CHUYỂN (nhánh `autopilot-claims` → mirror/ASA/<MÃ>/); module này chọn file
và NHẬP:

    mirror_files(code, *, bot_user_ids=None, machine_id=None) -> list[Path]
        Danh sách file máy GIỮ khoá đẩy lên mirror: cuối MỌI lượt có dòng sổ ghi mới (run.push_mirror_if_written —
        MUST-3, trễ vài giây; đẩy lỗi → lượt kế đẩy bù), nhịp tim MAIN khi tới hạn, và khi release: mọi file tháng của sổ máy
        (ledger/<YYYY-MM>.jsonl — chuỗi phải trọn từ dòng đầu), ledger/_handover.json (máy nào đẩy, userId bot của chìa
        ghi máy đó, đầu chuỗi — ghi lại mỗi lần gọi, nội dung TẤT ĐỊNH theo sổ), file KILL (nếu có), mọi file tháng của
        sổ writer sản phẩm. Sổ máy RỖNG → [] (claims giữ bản sao cũ: máy vừa nhận khoá mà chưa chạy không được xoá
        bản sao của máy trước). Không bao giờ có file bí mật (khoá HMAC, chìa ghi, danh bạ).
    receive(code, *, key, now, ...) -> ImportResult
        claims.download_mirror vào .autopilot-runtime/handover/ASA/<MÃ>/ rồi import_mirror (dưới đây).
    import_mirror(code, src_root, *, key, now, manifest=None, commit="", my_machine_id="") -> ImportResult
        Kiểm CẤU TRÚC chuỗi nguồn (seq liền, prev_hash nối, không dòng hỏng, đúng sản phẩm). HMAC của máy cũ KHÔNG kiểm
        được (khoá đối xứng của máy cũ không rời máy đó) → tin theo quyền ghi repo (R2). Rồi GHI LẠI vào sổ máy này bằng
        khoá máy này: giữ nguyên nội dung + `ts` từng dòng, giữ đúng tên file tháng, đánh lại seq/prev_hash/hash; mở
        đầu bằng dòng IMPORT {source: máy cũ, commit nhánh khoá, sha256 + số dòng từng file, đầu chuỗi nguồn, userId bot
        của máy cũ, mã cấp KICHHOAT/TIEPTUC của máy cũ bị huỷ}. Sau nhập: phiếu chờ duyệt (PENDING_APPROVAL — mã duyệt ký
        bằng khoá máy cũ) → dòng EXPIRED; máy mới gửi lại phiếu mới nếu kế hoạch còn sinh việc đó. Mã cấp
        KICHHOAT/TIEPTUC của máy cũ chưa dùng → dòng COMMAND {verb: BAN_GIAO_HUY_MA, ok, issue_id} (run._used_issues coi
        như đã dùng → máy này cấp mã mới ngay, không chờ mã cũ hết hạn). Phiếu XEM LẠI KPI của máy cũ (NOTIFIED scope
        KPI_REVIEW, mã ký khoá máy cũ) → liệt kê ở IMPORT.revoked_reviews; feasible không coi chúng là "đã gửi gần đây"
        (máy này gửi phiếu mới ngay lượt kế nếu còn cần) và DUYET mã cũ được báo "phiếu của máy trước — dùng phiếu mới".
        Phiếu TEST chờ xác nhận (REQUESTED/PLANNED — mã DUYET <test_id> ký khoá máy cũ, thư nằm ở hộp máy cũ) → dòng
        TEST_ABORT {reason: BAN_GIAO} (MAIL-ACTIVATION-3, 15/11/2026): máy này KHÔNG tự gửi lại phiếu; báo cáo ngày
        (handover_notes) + install nhắc người yêu cầu gửi lại TEST vào hộp của máy đang giữ khoá.
        Sổ cục bộ đã có: đã nhập đúng bản này → noop; sổ cục bộ MỚI hơn (dòng cuối muộn hơn) → KHÔNG ghi đè, chỉ báo;
        sổ cục bộ CŨ hơn → cất vào ledger/_superseded_<giờ>/ (không xoá) rồi nhập. KILL THẮNG: bản sao có file KILL →
        chép; sổ cục bộ cũ đang DỪNG mà sổ nguồn không chứa nó → thêm dòng KILL sau khi nhập; nhập lỗi mà bản sao
        đang DỪNG → tạo file KILL cục bộ. Sổ writer: thêm các dòng còn thiếu (không sửa dòng đã có).
    import_info(lines) -> dict      {imported, at, former_bot_user_ids, sources, revoked_issues}
        Đọc các dòng IMPORT của sổ (config.load_bundle tiêm vào policy.global.handover để facts / reconcile không coi
        lệnh của bot máy cũ là người sửa tay).
    revoked_issue_ids(lines) -> set[str]
        Mã cấp KICHHOAT/TIEPTUC do máy cũ phát (ký khoá approval máy cũ) — run.py coi như đã dùng để cấp mã mới.

Không mã sản phẩm, orgId, userId, tên người nào nằm trong file này.

    python scripts/asa_autopilot/selftest.py --area handover
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import paths  # noqa: E402

NETWORK = "ASA"
SCHEMA = 1
IMPORT_EVENT = "IMPORT"
HANDOVER_FILE = "_handover.json"                       # trong ledger/ (gitignore cùng sổ); _ledger_files không đọc nó
SUPERSEDED_PREFIX = "_superseded_"                     # ledger/_superseded_<giờ>/ — sổ cục bộ cũ đã cất (không xoá)
STAGE_REL = (".autopilot-runtime", "handover", NETWORK)   # nơi tải bản sao về (gitignore)
_MONTH_RE = re.compile(r"^\d{4}-\d{2}\.jsonl$")
_USER_ID_RE = re.compile(r"^[0-9]{1,20}$")
_HASH_RE = re.compile(r"^[0-9a-f]{64}$")
_RESERVED = ("seq", "prev_hash", "hash")
EXPIRE_REASON = ("bàn giao máy: phiếu do máy giữ khoá trước phát (mã duyệt ký bằng khoá máy cũ) — hết hiệu lực; máy mới "
                 "gửi lại phiếu mới nếu kế hoạch còn sinh việc này")
COMMAND_KINDS = ("KICHHOAT", "TIEPTUC")
REVOKE_VERB = "BAN_GIAO_HUY_MA"                       # dòng COMMAND đánh dấu mã cấp của máy cũ đã hết hiệu lực
REVIEW_KIND = "KPI_REVIEW"                            # = feasible.REVIEW_KIND (không nạp feasible ở đây)
TEST_ABORT_REASON = ("BAN_GIAO: phiếu xác nhận do máy giữ khoá trước phát (mã ký khoá máy cũ, thư ở hộp máy cũ) — hết "
                     "hiệu lực; người yêu cầu gửi lại TEST vào hộp thư của máy đang giữ khoá")
NOTES_DAYS = 3                                        # báo cáo ngày nhắc việc bàn giao trong 3 ngày sau IMPORT


def _L():
    from asa_autopilot.core import ledger as L
    return L


# ============================================================================================ đường dẫn
def _rel(p: Path, root: Path) -> str:
    return Path(p).resolve().relative_to(Path(root).resolve()).as_posix()


def ledger_files(code: str) -> list[Path]:
    d = paths.ledger_dir(code)
    if not d.is_dir():
        return []
    return sorted(p for p in d.iterdir() if p.is_file() and _MONTH_RE.match(p.name))


def writer_log_files(code: str) -> list[Path]:
    d = paths.writer_log_dir(code)
    if not d.is_dir():
        return []
    return sorted(p for p in d.iterdir() if p.is_file() and _MONTH_RE.match(p.name))


def handover_path(code: str) -> Path:
    return paths.ledger_dir(code) / HANDOVER_FILE


def stage_dir(code: str, *, root: Optional[Path] = None) -> Path:
    return Path(root or paths.repo_root()).joinpath(*STAGE_REL, str(code).upper())


def clean_user_ids(ids: Any) -> list[str]:
    """userId Apple Ads (chuỗi số) — bỏ giá trị lạ, khử trùng, sắp xếp."""
    out: set[str] = set()
    for x in (ids or []) if isinstance(ids, (list, tuple, set, frozenset)) else []:
        s = str(x).strip()
        if s.endswith(".0") and s[:-2].isdigit():
            s = s[:-2]
        if _USER_ID_RE.match(s):
            out.add(s)
    return sorted(out)


# ============================================================================================ đẩy (máy giữ khoá)
def _default_bot_ids(code: str) -> list[str]:
    """userId bot hiệu lực của máy này cho sản phẩm: control.bot_user_ids ∪ cache /me của chìa ghi (config)."""
    ids: list[str] = []
    try:
        from asa_autopilot import config as C
        org, _adam = C.product_ids(code)
        ids += C.cached_bot_user_ids(org)
        raw = json.loads(paths.control_path(code).read_text(encoding="utf-8-sig"))
        ids += [str(x) for x in (raw.get("bot_user_ids") or [])]
    except Exception:  # noqa: BLE001 — không đọc được: bản kê không có userId (máy mới coi mọi lệnh lạ như cũ)
        pass
    return clean_user_ids(ids)


def _head(lines: list[dict]) -> dict:
    last = lines[-1] if lines else {}
    return {"seq": last.get("seq") if isinstance(last.get("seq"), int) else 0,
            "hash": last.get("hash") if isinstance(last.get("hash"), str) else "",
            "ts": last.get("ts") if isinstance(last.get("ts"), str) else ""}


def handover_manifest(code: str, *, bot_user_ids: Optional[Iterable[Any]] = None,
                      machine_id: Optional[str] = None) -> dict:
    """Nội dung ledger/_handover.json — TẤT ĐỊNH theo sổ (không mang giờ hiện tại: đẩy lại không đổi bản sao vô cớ)."""
    lines = _L().read(paths.ledger_dir(code)) if paths.ledger_dir(code).is_dir() else []
    if machine_id is None:
        try:
            from autopilot_core import machine as MC
            machine_id = MC.machine_id(paths.repo_root())
        except Exception:  # noqa: BLE001
            machine_id = ""
    ids = clean_user_ids(list(bot_user_ids) if bot_user_ids is not None else _default_bot_ids(code))
    return {"schema": SCHEMA, "network": NETWORK, "product": str(code).upper(), "machine_id": str(machine_id or ""),
            "bot_user_ids": ids, "ledger_head": _head(lines), "ledger_lines": len(lines),
            "_doc": "Bản kê bàn giao sổ ASA (scripts/asa_autopilot/handover.py) — máy giữ khoá đẩy kèm sổ lên nhánh "
                    "autopilot-claims; máy nhận khoá đọc userId bot của máy cũ để đối soát không coi lệnh máy cũ là "
                    "người sửa tay. Không chứa bí mật."}


def mirror_files(code: str, *, bot_user_ids: Optional[Iterable[Any]] = None, machine_id: Optional[str] = None,
                 write_manifest: bool = True) -> list[Path]:
    """File đưa vào `claims.heartbeat/release(..., mirror_files=…)` (đường dẫn tuyệt đối dưới gốc repo). Sổ máy rỗng →
    [] (giữ bản sao cũ trên nhánh khoá — không bao giờ thay bản sao của máy trước bằng bản trống)."""
    led = ledger_files(code)
    if not led or not any(p.stat().st_size > 0 for p in led):
        return []
    out = list(led)
    if write_manifest:
        man = handover_manifest(code, bot_user_ids=bot_user_ids, machine_id=machine_id)
        hp = handover_path(code)
        body = json.dumps(man, ensure_ascii=False, sort_keys=True, indent=1) + "\n"
        try:
            old = hp.read_text(encoding="utf-8")
        except OSError:
            old = None
        if old != body:
            tmp = hp.with_name(hp.name + ".tmp")
            tmp.write_text(body, encoding="utf-8", newline="\n")
            os.replace(tmp, hp)
        out.append(hp)
    elif handover_path(code).is_file():
        out.append(handover_path(code))
    kf = paths.kill_file(code)
    if kf.is_file():
        out.append(kf)
    out += writer_log_files(code)
    return out


# ============================================================================================ đọc IMPORT
def import_lines(lines: Iterable[dict]) -> list[dict]:
    return [ln for ln in lines or [] if isinstance(ln, dict) and ln.get("event") == IMPORT_EVENT]


def import_info(lines: Iterable[dict]) -> dict:
    """{imported, at (ts dòng IMPORT mới nhất), former_bot_user_ids (hợp mọi dòng IMPORT), sources [máy nguồn],
    revoked_issues [mã cấp của máy cũ]}. Không có dòng IMPORT → imported False, danh sách rỗng."""
    imps = import_lines(lines)
    former: set[str] = set()
    revoked: set[str] = set()
    reviews: set[str] = set()
    sources: list[dict] = []
    for ln in imps:
        former |= set(clean_user_ids(ln.get("bot_user_ids")))
        revoked |= {str(x) for x in (ln.get("revoked_issues") or []) if str(x)}
        reviews |= {str(x) for x in (ln.get("revoked_reviews") or []) if str(x)}
        src = ln.get("source") if isinstance(ln.get("source"), dict) else {}
        sources.append({k: src.get(k) for k in ("machine_id", "host", "user", "handle") if src.get(k)}
                       | {"at": ln.get("ts"), "commit": ln.get("commit") or ""})
    return {"imported": bool(imps), "at": imps[-1].get("ts") if imps else None,
            "former_bot_user_ids": sorted(former), "sources": sources, "revoked_issues": sorted(revoked),
            "revoked_reviews": sorted(reviews)}


def last_import_at(lines: Iterable[dict]) -> Optional[datetime]:
    """Thời điểm dòng IMPORT cuối của sổ (None = chưa từng nhập). Mọi dòng ĐỨNG TRƯỚC nó là của máy khác (chuỗi máy cũ
    được ghi lại nguyên văn) — mã HMAC trong đó (phiếu duyệt, mã xác nhận) ký bằng khoá máy khác."""
    at = None
    for ln in import_lines(lines):
        t = _ts(ln.get("ts"))
        if t is not None and (at is None or t > at):
            at = t
    return at


def handover_notes(lines: Iterable[dict], now: datetime, *, days: int = NOTES_DAYS) -> list[str]:
    """Dòng cho báo cáo ngày trong `days` ngày sau lần nhập sổ cuối: phiếu test đã huỷ (người yêu cầu gửi lại TEST),
    phiếu xem lại KPI của máy cũ hết hiệu lực. Không email."""
    lines = list(lines or [])
    imps = import_lines(lines)
    if not imps:
        return []
    last = imps[-1]
    t = _ts(last.get("ts"))
    if t is None or now - t > timedelta(days=days):
        return []
    out: list[str] = []
    tests = [str(x) for x in (last.get("aborted_tests") or []) if str(x)]
    if tests:
        out.append(f"Bàn giao sổ lúc {last.get('ts')}: {len(tests)} phiếu thử nghiệm chờ xác nhận của máy trước đã HUỶ "
                   f"({', '.join(tests[:5])}) — mã xác nhận ký khoá máy cũ; người yêu cầu gửi lại lệnh TEST vào hộp "
                   "thư của máy đang giữ khoá (trả lời thư báo cáo ngày này)")
    revs = [str(x) for x in (last.get("revoked_reviews") or []) if str(x)]
    if revs:
        out.append(f"Bàn giao sổ lúc {last.get('ts')}: {len(revs)} phiếu xem lại KPI của máy trước hết hiệu lực — máy "
                   "này gửi phiếu mới (mã mới) nếu thị trường còn cần xem lại")
    return out


def _ledger_rel(rel: str) -> bool:
    parts = str(rel).replace("\\", "/").split("/")
    return len(parts) >= 2 and parts[-2] == "ledger" and bool(_MONTH_RE.match(parts[-1]))


def mirror_import_status(code: str, claim: Any, lines: Iterable[dict], *, my_machine_id: str = "",
                         ledger_dir: Optional[Path] = None) -> tuple[bool, Optional[str], str]:
    """(đã nhập, machine_id máy đã đẩy bản sao, lý do) — bản sao sổ đang nằm trên nhánh khoá (file khoá["mirror"]) có
    phải đã được sổ máy này NHẬP không (SAFETY-1, 15/11/2026):
      • không có bản sao / bản sao do CHÍNH máy này đẩy → (True, None, …);
      • bản sao do máy KHÁC đẩy → True chỉ khi sổ có dòng IMPORT nguồn = máy đó VÀ sha256 mọi file tháng của sổ khớp
        manifest của file khoá (đúng bản sao đang ở nhánh), hoặc file tháng của sổ máy này TRÙNG từng byte bản sao (cùng
        một chuỗi). Ngoài ra → False: máy này chưa biết KILL / cooldown / lịch sử của máy kia ⇒ run.py chỉ cho phanh/
        giảm + P1, và KHÔNG đẩy bản sao của mình đè lên (claims.heartbeat … imported_from)."""
    man = claim.get("mirror") if isinstance(claim, dict) else None
    if not isinstance(man, dict) or not man:
        return True, None, "nhánh khoá chưa có bản sao sổ"
    src = str(((man.get("holder") or {}) if isinstance(man.get("holder"), dict) else {}).get("machine_id") or "")
    if not src:
        return True, None, "bản sao sổ không ghi máy đẩy"
    if my_machine_id and src == my_machine_id:
        return True, None, "bản sao sổ do chính máy này đẩy"
    want = {rel: (v or {}).get("sha256") for rel, v in ((man.get("files") or {}) if isinstance(man.get("files"), dict)
                                                         else {}).items() if _ledger_rel(rel)}
    if not want:
        return True, src, "bản sao trên nhánh không có file sổ"
    for ln in reversed(import_lines(lines)):
        s = ln.get("source") if isinstance(ln.get("source"), dict) else {}
        if str(s.get("machine_id") or "") != src:
            continue
        got = {rel: (v or {}).get("sha256") for rel, v in ((ln.get("files") or {}) if isinstance(ln.get("files"), dict)
                                                            else {}).items() if _ledger_rel(rel)}
        if got == want:
            return True, src, f"đã nhập bản sao của máy {src[:8]}… (dòng IMPORT seq {ln.get('seq')})"
    d = Path(ledger_dir) if ledger_dir is not None else paths.ledger_dir(code)
    try:
        root = paths.repo_root()
        local = {_rel(p, root): _sha_file(p)[0] for p in sorted(d.iterdir())
                 if p.is_file() and _MONTH_RE.match(p.name)} if d.is_dir() else {}
    except (OSError, ValueError):
        local = {}
    if local and local == want:
        return True, src, "sổ máy này trùng từng byte bản sao trên nhánh"
    return False, src, (f"bản sao sổ trên nhánh khoá do máy {src[:8]}… đẩy lúc {man.get('at') or '?'} CHƯA được nhập "
                        "vào sổ máy này")


def import_info_from_dir(ledger_dir: Path) -> dict:
    """Như import_info nhưng chỉ parse dòng có chữ IMPORT (nhanh — config.load_bundle gọi khi bên gọi không đưa dòng sổ).
    Đọc lỗi → như chưa nhập."""
    out: list[dict] = []
    d = Path(ledger_dir)
    try:
        files = sorted(p for p in d.iterdir() if p.is_file() and _MONTH_RE.match(p.name)) if d.is_dir() else []
        for p in files:
            with open(p, "r", encoding="utf-8") as fh:
                for raw in fh:
                    if '"IMPORT"' not in raw:
                        continue
                    try:
                        obj = json.loads(raw)
                    except ValueError:
                        continue
                    if isinstance(obj, dict) and obj.get("event") == IMPORT_EVENT:
                        out.append(obj)
    except OSError:
        out = []
    return import_info(out)


def revoked_issue_ids(lines: Iterable[dict]) -> set[str]:
    return set(import_info(lines)["revoked_issues"])


# ============================================================================================ kiểm cấu trúc
def verify_structure(lines: list[dict], code: str) -> tuple[bool, str]:
    """Chuỗi nguồn liền mạch (KHÔNG kiểm HMAC — khoá máy cũ không có ở đây): mọi dòng đọc được, seq = 1..n, prev_hash
    dòng đầu = GENESIS và nối hash dòng trước, hash dạng sha256 hex, product = mã, có event + ts."""
    L = _L()
    prev = L.GENESIS
    for i, rec in enumerate(lines):
        if "_corrupt" in rec:
            return False, f"dòng {i + 1} không đọc được ({rec.get('_file')}:{rec.get('_lineno')})"
        if rec.get("seq") != i + 1:
            return False, f"dòng {i + 1}: seq={rec.get('seq')} (thiếu / chèn / đổi thứ tự)"
        if rec.get("prev_hash") != prev:
            return False, f"dòng {i + 1}: prev_hash không nối với dòng trước"
        h = rec.get("hash")
        if not isinstance(h, str) or not _HASH_RE.match(h):
            return False, f"dòng {i + 1}: thiếu / sai dạng hash"
        if str(rec.get("product") or "") != str(code):
            return False, f"dòng {i + 1}: product={rec.get('product')!r} không phải {code}"
        if not rec.get("event") or not isinstance(rec.get("ts"), str):
            return False, f"dòng {i + 1}: thiếu event / ts"
        prev = h
    return True, f"{len(lines)} dòng liền mạch"


# ============================================================================================ nhập
@dataclass
class ImportResult:
    ok: bool
    action: str            # imported | noop | local_newer | nothing | error
    message: str
    lines_imported: int = 0
    source: dict = field(default_factory=dict)
    files: dict = field(default_factory=dict)          # đường dẫn tương đối → {sha256, lines}
    kill_file_copied: bool = False
    kill_file_created: bool = False
    killed: bool = False                               # sổ sau nhập đang DỪNG (hoặc file KILL có mặt)
    writer_log: dict = field(default_factory=dict)     # tên file tháng → số dòng đã thêm
    expired: list = field(default_factory=list)        # action_id phiếu chờ duyệt đã đánh hết hiệu lực
    pending_tests: list = field(default_factory=list)  # (tên cũ) = aborted_tests
    aborted_tests: list = field(default_factory=list)  # test_id chờ xác nhận của máy cũ → TEST_ABORT (BAN_GIAO)
    revoked_reviews: list = field(default_factory=list)  # proposal_id phiếu xem lại KPI của máy cũ (hết hiệu lực)
    revoked_issues: list = field(default_factory=list)
    archived: str = ""                                 # thư mục cất sổ cục bộ cũ (tương đối gốc repo)
    warnings: list = field(default_factory=list)

    def __bool__(self) -> bool:
        return bool(self.ok)

    def to_dict(self) -> dict:
        return asdict(self)


def _src_dirs(code: str, src_root: Path) -> tuple[Path, Path, Path]:
    root = paths.repo_root()
    return (Path(src_root) / _rel(paths.ledger_dir(code), root), Path(src_root) / _rel(paths.writer_log_dir(code), root),
            Path(src_root) / _rel(paths.kill_file(code), root))


def _read_month_files(d: Path) -> list[tuple[str, dict]]:
    L = _L()
    out: list[tuple[str, dict]] = []
    if not d.is_dir():
        return out
    for p in sorted(x for x in d.iterdir() if x.is_file() and _MONTH_RE.match(x.name)):
        out.extend((p.name, rec) for rec in L._parse_file(p))  # noqa: SLF001 — cùng bộ đọc với sổ
    return out


def _sha_file(p: Path) -> tuple[str, int]:
    data = p.read_bytes()
    n = data.count(b"\n") + (0 if not data or data.endswith(b"\n") else 1)
    return hashlib.sha256(data).hexdigest(), n


def _ts(v: Any) -> Optional[datetime]:
    from autopilot_core import clock
    return clock.parse_ts(v)


def _last_ts(lines: Iterable[dict]) -> Optional[datetime]:
    best = None
    for ln in lines:
        t = _ts(ln.get("ts")) if isinstance(ln, dict) else None
        if t is not None and (best is None or t > best):
            best = t
    return best


def _pending_approval_ids(st: Any) -> list[str]:
    return sorted(aid for aid, a in (getattr(st, "actions", None) or {}).items()
                  if str(a.get("state") or "") == M.ActionState.PENDING_APPROVAL.value)


def _pending_tests(lines: list[dict], now: Optional[datetime] = None) -> list[str]:
    """test_id còn CHỜ người xác nhận (REQUESTED / PLANNED — chưa hết hạn xác nhận) theo sổ nguồn. Đọc trạng thái lỗi →
    lùi về sự kiện cuối TEST_REQUEST / TEST_PLAN."""
    last: dict[str, str] = {}
    for ln in lines:
        ev = str(ln.get("event") or "")
        if ev.startswith("TEST_") and ln.get("test_id"):
            last[str(ln["test_id"])] = ev
    cands = sorted(t for t, ev in last.items() if ev in ("TEST_REQUEST", "TEST_PLAN"))
    if now is None or not cands:
        return cands
    try:
        from asa_autopilot import testing_asa as TA
        return [t for t in cands if TA.state_of(lines, t, now=now) in ("REQUESTED", "PLANNED")]
    except Exception:  # noqa: BLE001
        return cands


def _open_reviews(lines: list[dict], code: str, now: datetime) -> list[str]:
    """proposal_id các phiếu XEM LẠI KPI (NOTIFIED scope KPI_REVIEW) còn hạn trong sổ nguồn — mã DUYET ký khoá máy cũ."""
    out: list[str] = []
    for ln in lines:
        if ln.get("event") != M.LedgerEvent.NOTIFIED.value or str(ln.get("product") or "") != code:
            continue
        sc = ln.get("scope") if isinstance(ln.get("scope"), dict) else {}
        if sc.get("kind") != REVIEW_KIND:
            continue
        exp = _ts(sc.get("expires_at") or ln.get("expires_at"))
        if exp is not None and exp <= now:
            continue
        pid = str(ln.get("proposal_id") or sc.get("proposal_id") or "")
        if pid and pid not in out:
            out.append(pid)
    return sorted(out)


def _issued_commands(lines: list[dict]) -> list[str]:
    used = {str(ln.get("issue_id")) for ln in lines if ln.get("event") == M.LedgerEvent.COMMAND.value
            and ln.get("ok") and ln.get("issue_id")}
    out = []
    for ln in lines:
        if ln.get("event") != M.LedgerEvent.NOTIFIED.value or ln.get("kind") not in COMMAND_KINDS:
            continue
        nonce = str((ln.get("scope") or {}).get("nonce") or ln.get("issue_id") or "")
        if nonce and nonce not in used:
            out.append(nonce)
    return sorted(set(out))


def _merge_writer_logs(src_dir: Path, dst_dir: Path) -> tuple[dict, list[str]]:
    """Thêm vào sổ writer cục bộ các dòng của bản sao còn thiếu (so nguyên văn dòng). Không sửa / xoá dòng đã có."""
    added: dict[str, int] = {}
    warns: list[str] = []
    if not src_dir.is_dir():
        return added, warns
    for p in sorted(x for x in src_dir.iterdir() if x.is_file() and _MONTH_RE.match(x.name)):
        try:
            src = [ln for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]
        except (OSError, UnicodeDecodeError) as e:
            warns.append(f"sổ writer {p.name} của bản sao không đọc được: {type(e).__name__}")
            continue
        bad = 0
        for ln in src:
            try:
                if not isinstance(json.loads(ln), dict):
                    bad += 1
            except ValueError:
                bad += 1
        if bad:
            warns.append(f"sổ writer {p.name} của bản sao có {bad} dòng hỏng — chép nguyên văn (writer từ chối khi đọc)")
        dst_dir.mkdir(parents=True, exist_ok=True)
        out = dst_dir / p.name
        have: list[str] = []
        if out.exists():
            have = [ln for ln in out.read_text(encoding="utf-8").splitlines() if ln.strip()]
        seen = set(have)
        new = [ln for ln in src if ln not in seen]
        if not new:
            continue
        with open(out, "a", encoding="utf-8", newline="\n") as fh:
            if have and not out.read_bytes().endswith(b"\n"):
                fh.write("\n")
            fh.write("".join(ln + "\n" for ln in new))
            fh.flush()
            os.fsync(fh.fileno())
        added[p.name] = len(new)
    return added, warns


def _archive_local(ledger_dir: Path, now: datetime) -> Path:
    base = f"{SUPERSEDED_PREFIX}{now.astimezone(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}"
    dest, n = ledger_dir / base, 1
    while dest.exists():
        n += 1
        dest = ledger_dir / f"{base}-{n}"
    dest.mkdir(parents=True)
    for p in sorted(x for x in ledger_dir.iterdir() if x.is_file() and _MONTH_RE.match(x.name)):
        os.replace(p, dest / p.name)
    return dest


def _write_chain(ledger_dir: Path, items: list[tuple[str, dict]], key: bytes) -> int:
    """Ghi lại `items` [(tên file tháng, dòng)] — đánh lại seq/prev_hash/hash bằng khoá máy này, giữ nguyên mọi trường
    khác (kể cả ts). Thư mục sổ phải đã rỗng file tháng (bên gọi giữ khoá sổ)."""
    L = _L()
    prev, seq = L.GENESIS, 0
    by_file: dict[str, list[str]] = {}
    order: list[str] = []
    for fname, rec in items:
        seq += 1
        body = {k: v for k, v in rec.items() if k not in _RESERVED}
        body = {k: L._clean(v) for k, v in body.items()}  # noqa: SLF001 — cùng chuẩn hoá với append
        body.update({"seq": seq, "prev_hash": prev})
        body["hash"] = L._line_hash(body, key)  # noqa: SLF001 — cùng hàm băm với sổ
        prev = body["hash"]
        if fname not in by_file:
            by_file[fname] = []
            order.append(fname)
        by_file[fname].append(json.dumps(body, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n")
    for fname in sorted(order):
        p = ledger_dir / fname
        with open(p, "x", encoding="utf-8", newline="\n") as fh:
            fh.write("".join(by_file[fname]))
            fh.flush()
            os.fsync(fh.fileno())
    return seq


def _touch_kill(code: str, reason: str, now: datetime, kill_file: Optional[Path]) -> bool:
    from asa_autopilot.core import kill as K
    kf = Path(kill_file) if kill_file is not None else paths.kill_file(code)
    if kf.exists():
        return False
    K.touch_kill_file(kf, reason, now=now)
    return True


def import_mirror(code: str, src_root: Path, *, key: bytes, now: datetime, manifest: Optional[Mapping] = None,
                  commit: str = "", my_machine_id: str = "", source: Optional[Mapping] = None,
                  ledger_dir: Optional[Path] = None, writer_log_dir: Optional[Path] = None,
                  kill_file: Optional[Path] = None) -> ImportResult:
    """Nhập bản sao sổ (đã tải về `src_root`, giữ đường dẫn tương đối gốc repo) vào sổ của máy này. `key` = khoá sổ
    (ledger-hmac) CỦA MÁY NÀY. `manifest` = file khoá["mirror"] (claims) — có thì đối chiếu sha256 từng file;
    `source` = máy đã đẩy (MirrorResult.source). Không bao giờ ném vì dữ liệu nguồn: lỗi → ImportResult(ok=False)."""
    L = _L()
    code = str(code).upper()
    if now.tzinfo is None:
        raise ValueError("now phải có tzinfo (UTC)")
    if not key:
        return ImportResult(False, "error", "thiếu khoá sổ (ledger) của máy này — chạy install --yes để tự sinh khoá")
    src_root = Path(src_root)
    s_led, s_wl, s_kill = _src_dirs(code, src_root)
    ldir = Path(ledger_dir) if ledger_dir is not None else paths.ledger_dir(code)
    wdir = Path(writer_log_dir) if writer_log_dir is not None else paths.writer_log_dir(code)
    kfile = Path(kill_file) if kill_file is not None else paths.kill_file(code)
    res = ImportResult(False, "error", "")
    # bản kê bàn giao của máy cũ (userId bot, đầu chuỗi) — thiếu / hỏng: vẫn nhập, không có userId
    hman: dict = {}
    try:
        raw = json.loads((s_led / HANDOVER_FILE).read_text(encoding="utf-8"))
        hman = raw if isinstance(raw, dict) else {}
    except (OSError, ValueError):
        pass
    src_items = _read_month_files(s_led)
    src_lines = [rec for _f, rec in src_items]
    # sha256 + số dòng từng file (đối chiếu manifest của file khoá nếu có)
    root = paths.repo_root()
    files: dict[str, dict] = {}
    want = dict(((manifest or {}).get("files") or {})) if isinstance(manifest, Mapping) else {}
    mismatch: list[str] = []
    for d in (s_led, s_wl):
        if not d.is_dir():
            continue
        for p in sorted(x for x in d.iterdir() if x.is_file() and (_MONTH_RE.match(x.name)
                                                                   or (d == s_led and x.name == HANDOVER_FILE))):
            rel = _rel(p, src_root)
            sha, n = _sha_file(p)
            files[rel] = {"sha256": sha, "lines": n}
            exp = (want.get(rel) or {}).get("sha256") if want else None
            if exp and exp != sha:
                mismatch.append(rel)
    if s_kill.is_file():
        files[_rel(s_kill, src_root)] = dict(zip(("sha256", "lines"), _sha_file(s_kill)))
    res.files = files
    src_info = {k: v for k, v in dict(source or {}).items() if k in ("machine_id", "host", "user", "handle")}
    if hman.get("machine_id") and not src_info.get("machine_id"):
        src_info["machine_id"] = str(hman["machine_id"])
    res.source = src_info
    src_killed = False
    if src_lines:
        try:
            src_killed = bool(L.derive_state(src_lines, now=now).killed)
        except Exception:  # noqa: BLE001
            src_killed = True                                    # đọc lỗi = coi như đang dừng
    # KILL thắng: bản sao có file KILL → chép (kể cả khi phần sổ không nhập được)
    if s_kill.is_file() and not kfile.exists():
        kfile.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(s_kill, kfile)
        res.kill_file_copied = True
    if mismatch:
        res.message = "bản sao lệch sha256 so với file khoá: " + ", ".join(mismatch[:5]) + " — KHÔNG nhập sổ"
        if src_killed:
            res.kill_file_created = _touch_kill(code, "bàn giao: sổ máy trước đang DỪNG nhưng bản sao lệch — "
                                                      "kiểm sổ trước khi TIEPTUC", now, kfile)
        res.killed = src_killed or kfile.exists()
        return res
    if not src_lines:
        wl_added, wl_warn = _merge_writer_logs(s_wl, wdir)
        res.writer_log, res.warnings = wl_added, wl_warn
        res.ok, res.action = True, "nothing"
        res.message = "bản sao không có sổ máy — không có gì để nhập" + (" (đã chép file KILL)" if res.kill_file_copied
                                                                          else "")
        res.killed = kfile.exists()
        return res
    ok, why = verify_structure(src_lines, code)
    if not ok:
        res.message = f"sổ của máy trước không liền mạch ({why}) — KHÔNG nhập"
        if src_killed:
            res.kill_file_created = _touch_kill(code, "bàn giao: sổ máy trước đang DỪNG nhưng không nhập được — kiểm "
                                                      "sổ trước khi TIEPTUC", now, kfile)
        res.killed = src_killed or kfile.exists()
        return res
    src_head = _head(src_lines)
    local = L.read(ldir) if ldir.is_dir() else []
    archived: Optional[Path] = None
    local_killed_lost = False
    if local:
        done = [ln for ln in import_lines(local)
                if ((ln.get("ledger_head") or {}).get("hash") == src_head["hash"])]
        if done or _head(local)["hash"] == src_head["hash"]:
            res.ok, res.action = True, "noop"
            res.message = (f"đã nhập bản sao này trước đó (dòng IMPORT seq {done[-1].get('seq')}) — không làm gì" if done
                           else "sổ cục bộ chính là bản sao này (cùng đầu chuỗi — máy này đẩy nó) — không làm gì")
            res.killed = bool(L.derive_state(local, now=now).killed) or kfile.exists()
            return res
        l_last, s_last = _last_ts(local), _last_ts(src_lines)
        if l_last is not None and (s_last is None or l_last >= s_last):
            res.ok, res.action = True, "local_newer"
            res.message = (f"sổ cục bộ MỚI hơn bản sao (dòng cuối {l_last.isoformat()} ≥ {s_last.isoformat() if s_last else '?'})"
                           " — KHÔNG ghi đè; kiểm lại nếu máy trước còn chạy sau lần đẩy này")
            res.killed = bool(L.derive_state(local, now=now).killed) or kfile.exists()
            return res
        local_head = _head(local)["hash"]
        contained = any((ln.get("ledger_head") or {}).get("hash") == local_head for ln in import_lines(src_lines))
        try:
            local_killed_lost = bool(L.derive_state(local, now=now).killed) and not contained
        except Exception:  # noqa: BLE001
            local_killed_lost = True
        if not contained:
            res.warnings.append("sổ cục bộ cũ KHÔNG nằm trong sổ của máy trước — đã cất riêng (không xoá), trạng thái "
                                "của nó không vào sổ mới")
    # ---- ghi (dưới khoá sổ)
    from autopilot_core.runner import exclusive_lock
    former = set(clean_user_ids(hman.get("bot_user_ids"))) | set(import_info(src_lines)["former_bot_user_ids"])
    revoked = _issued_commands(src_lines)
    reviews = _open_reviews(src_lines, code, now)
    tests = _pending_tests(src_lines, now)
    imp = L.entry(IMPORT_EVENT, product=code, network=NETWORK,
                  source={**src_info, "at": src_head["ts"]}, commit=str(commit or ""), files=files,
                  ledger_head={"seq": src_head["seq"], "hash": src_head["hash"]}, source_lines=len(src_lines),
                  bot_user_ids=sorted(former), revoked_issues=revoked, revoked_reviews=reviews, aborted_tests=tests,
                  imported_by=str(my_machine_id or ""),
                  hmac_verified=False,
                  note="chuỗi HMAC của máy trước không kiểm được ở máy này (khoá đối xứng không rời máy) — tin theo "
                       "quyền ghi repo (R2); nội dung + ts từng dòng giữ nguyên, ký lại bằng khoá máy này")
    imp["ts"] = now.astimezone(timezone.utc).isoformat(timespec="milliseconds")
    first_file = src_items[0][0]
    ldir.mkdir(parents=True, exist_ok=True)
    try:
        with exclusive_lock(ldir / L.LOCK_NAME, timeout=60.0):
            if local:
                archived = _archive_local(ldir, now)
            elif any(x.is_file() and _MONTH_RE.match(x.name) for x in ldir.iterdir()):
                archived = _archive_local(ldir, now)             # file rỗng / hỏng còn sót — cất, không xoá
            n = _write_chain(ldir, [(first_file, imp)] + src_items, key)
    except Exception as e:  # noqa: BLE001
        res.message = f"ghi sổ nhập lỗi: {type(e).__name__}: {e}"[:400]
        if src_killed:
            res.kill_file_created = _touch_kill(code, "bàn giao: ghi sổ nhập lỗi khi sổ máy trước đang DỪNG", now,
                                                kfile)
        res.killed = src_killed or kfile.exists()
        return res
    if archived is not None:
        try:
            res.archived = _rel(archived, root)
        except ValueError:
            res.archived = str(archived)
    # ---- sau nhập: phiếu chờ duyệt hết hiệu lực, KILL thắng
    new_lines = L.read(ldir)
    st = L.derive_state(new_lines, now=now)
    pending = _pending_approval_ids(st)
    post: list[dict] = []
    for aid in pending:
        post.append(L.entry(M.LedgerEvent.EXPIRED, product=code, action_id=aid, reason=EXPIRE_REASON,
                            source="handover"))
    for nonce in revoked:
        # mã cấp KICHHOAT/TIEPTUC của máy cũ (ký khoá approval máy cũ, máy này không kiểm được): đánh dấu ĐÃ DÙNG
        # (run._used_issues đọc COMMAND ok + issue_id) để máy này cấp mã mới thay vì chờ mã cũ hết hạn
        post.append(L.entry(M.LedgerEvent.COMMAND, product=code, verb=REVOKE_VERB, ok=True, issue_id=nonce,
                            source="handover", detail="mã cấp của máy giữ khoá trước — hết hiệu lực khi bàn giao"))
    for tid in tests:
        # MAIL-ACTIVATION-3: phiếu test chờ xác nhận ký khoá máy cũ (DUYET <test_id> <mã> không bao giờ khớp khoá máy
        # này; thư nằm ở hộp máy cũ) → huỷ rõ ràng thay vì kẹt PLANNED tới hết hạn xác nhận
        post.append(L.entry(M.LedgerEvent.TEST_ABORT, product=code, test_id=tid, reason=TEST_ABORT_REASON, by="máy"))
    if local_killed_lost and not st.killed:
        post.append(L.entry(M.LedgerEvent.KILL, product=code, source="handover",
                            reason="bàn giao: sổ cục bộ cũ của máy này đang DỪNG mà sổ máy trước không chứa nó — KILL "
                                   "thắng, cần người kiểm rồi TIEPTUC"))
    if post:
        L.append(ldir, post, key=key, now=now)
        new_lines = L.read(ldir)
        st = L.derive_state(new_lines, now=now)
    ok_v, _i, why_v = L.verify(new_lines, key)
    if not ok_v:
        res.message = f"sổ sau nhập không qua kiểm chuỗi bằng khoá máy này ({why_v}) — cần người kiểm"
        res.killed = True
        return res
    wl_added, wl_warn = _merge_writer_logs(s_wl, wdir)
    res.writer_log = wl_added
    res.warnings += wl_warn
    res.expired = pending
    res.pending_tests = list(tests)                    # (tên cũ) = các phiếu test đã HUỶ khi bàn giao
    res.aborted_tests = list(tests)
    res.revoked_reviews = list(reviews)
    res.revoked_issues = revoked
    res.lines_imported = n - 1
    res.killed = bool(st.killed) or kfile.exists()
    res.ok, res.action = True, "imported"
    res.message = (f"đã nhập {n - 1} dòng sổ ASA {code} của máy {src_info.get('host') or src_info.get('machine_id') or '?'}"
                   f" (ký lại bằng khoá máy này, mở đầu dòng IMPORT)"
                   + (f"; {len(res.expired)} phiếu chờ duyệt hết hiệu lực" if res.expired else "")
                   + (f"; {len(res.revoked_reviews)} phiếu xem lại KPI hết hiệu lực" if res.revoked_reviews else "")
                   + (f"; {len(res.aborted_tests)} phiếu test chờ xác nhận đã huỷ" if res.aborted_tests else "")
                   + (f"; sổ cục bộ cũ cất ở {res.archived}" if res.archived else "")
                   + ("; sản phẩm đang DỪNG (KILL giữ nguyên)" if res.killed else ""))
    return res


def receive(code: str, *, key: bytes, now: datetime, root: Optional[Path] = None,
            download: Optional[Callable[..., Any]] = None, fetch: bool = True,
            my_machine_id: Optional[str] = None) -> ImportResult:
    """Tải mirror/ASA/<MÃ>/ (claims.download_mirror) vào .autopilot-runtime/handover/ASA/<MÃ>/ rồi import_mirror.
    Gọi NGAY sau khi claims.claim(...) thành công, TRƯỚC lượt đầu. `download` tiêm được (selftest)."""
    code = str(code).upper()
    root = Path(root or paths.repo_root())
    dest = stage_dir(code, root=root)
    shutil.rmtree(dest, ignore_errors=True)
    dest.mkdir(parents=True, exist_ok=True)
    if download is None:
        from autopilot_core import claims as CL
        download = CL.download_mirror
    try:
        mr = download(NETWORK, code, dest, fetch=fetch, root=root)
    except Exception as e:  # noqa: BLE001
        return ImportResult(False, "error", f"không tải được bản sao sổ: {type(e).__name__}: {e}"[:300])
    if not getattr(mr, "ok", False):
        res = ImportResult(False, "error", f"tải bản sao sổ lỗi: {getattr(mr, 'message', '?')}"[:600])
        if not getattr(mr, "offline", False):
            # SAFETY-1 (15/11/2026): bản sao có nhưng KHÔNG kiểm được (sha256 lệch manifest, blob không đọc được…) ⇒
            # không chứng minh được sổ máy trước KHÔNG đang DỪNG ⇒ KILL thắng: tạo file KILL cục bộ (fail-closed như
            # nhánh lệch sha256 của import_mirror) — người kiểm bản sao rồi TIEPTUC. Lỗi mạng (offline) thì không: lượt
            # sau thử lại, tới lúc đó run.py chỉ cho phanh/giảm (cổng bàn giao).
            res.kill_file_created = _touch_kill(code, "bàn giao: bản sao sổ của máy trước không tải/kiểm được — không "
                                                      "chứng minh được sản phẩm KHÔNG đang dừng; kiểm bản sao rồi "
                                                      "TIEPTUC", now, None)
            res.killed = True
            res.message += " — đã tạo file KILL cục bộ (KILL thắng khi không kiểm được sổ máy trước)"
        return res
    if not getattr(mr, "files", None):
        return ImportResult(True, "nothing", getattr(mr, "message", "") or "không có bản sao sổ")
    if my_machine_id is None:
        try:
            from autopilot_core import machine as MC
            my_machine_id = MC.machine_id(root)
        except Exception:  # noqa: BLE001
            my_machine_id = ""
    return import_mirror(code, dest, key=key, now=now, manifest=getattr(mr, "manifest", None),
                         commit=str(getattr(mr, "commit", "") or ""), my_machine_id=my_machine_id or "",
                         source=getattr(mr, "source", None) or {})


__all__ = ["ImportResult", "mirror_files", "handover_manifest", "import_mirror", "receive", "import_info",
           "import_info_from_dir", "revoked_issue_ids", "verify_structure", "clean_user_ids", "stage_dir",
           "last_import_at", "handover_notes", "mirror_import_status", "IMPORT_EVENT", "HANDOVER_FILE"]
