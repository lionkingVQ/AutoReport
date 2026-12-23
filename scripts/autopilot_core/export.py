"""export — MỘT khuôn bản xuất sổ ĐÃ LÀM SẠCH cho mọi engine Autopilot (network-agnostic).

VÌ SAO KHÔNG GỘP HAI SỔ MÁY: sổ UAC băm `HMAC(khoá, prev_hash + JSON(dòng bỏ hash))` theo khuôn dòng
types.LEDGER_FIELDS; sổ ASA băm `HMAC(khoá, JSON chuẩn tắc của dòng KHÔNG gồm hash)` (prev_hash nằm trong dòng) với
khuôn sự kiện riêng. Hai công thức + hai bộ JSON chuẩn tắc khác nhau ⇒ dời một engine sang công thức kia là đổi mã băm
MỌI dòng đã ghi (chuỗi cũ mất kiểm được) — không có phép thử nào chứng minh "giữ nguyên" được. Vì vậy mỗi engine GIỮ
sổ + công thức của mình; phần DÙNG CHUNG là bản xuất cho người + learning loop:

- Thư mục: knowledge-base/actions/<area>/ của sản phẩm (area = 'uac-autopilot' | 'asa-autopilot').
- Tên file: `<MÃ>_<area>-ledger_<kỳ>.jsonl`, kỳ = 'YYYY-MM' (UAC, tháng) hoặc 'YYYY-Www' (ASA, tuần ISO).
- Mỗi dòng giữ trường gốc của engine (adapter riêng của engine đọc như cũ) + PHONG BÌ chung:
      export_schema = "autopilot-ledger-export/v1" · network = "GG" | "ASA"
  và đã qua `scrub()` (bỏ khoá nhạy cảm, che email + mã lệnh). Còn sót → `assert_clean()` ném lỗi, không ghi.
- `normalize()` dựng KHUNG NHÌN chung {network, product, ts, event, action_id, parent_id, rule_id, field, entity,
  before, after, direction, verdict} từ dòng của bất kỳ engine nào — learning loop / báo cáo tuần đọc chung một kiểu.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Iterable, Iterator, Optional

from .networks import NETWORKS, check_network

EXPORT_SCHEMA = "autopilot-ledger-export/v1"
AREAS = {"GG": "uac-autopilot", "ASA": "asa-autopilot"}
_PERIOD_RE = re.compile(r"^\d{4}-(?:\d{2}|W\d{2})$")
_FILE_RE = re.compile(r"^(?P<code>[A-Z0-9]{1,8})_(?P<area>[a-z-]+)-ledger_(?P<period>\d{4}-(?:\d{2}|W\d{2}))\.jsonl$")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
CMD_TOKEN_RE = re.compile(r"\b(DUYET|TUCHOI|TIEPTUC|KICHHOAT|HOAN|VETO)(\s+\S+)?\s+[A-Z2-7]{10}\b")
SENSITIVE_KEYS = frozenset({"from_addr", "email", "emails", "to", "cc", "headers", "message_id", "auth_results",
                            "token", "permit", "raw", "html", "text", "body", "secret", "key", "token_sha256",
                            "header_sha256", "message_id_sha256", "mail_hash", "issue", "prev_hash", "hash"})


def file_name(code: str, network: str, period: str) -> str:
    if not _PERIOD_RE.match(str(period)):
        raise ValueError(f"kỳ xuất `{period}` phải dạng YYYY-MM hoặc YYYY-Www")
    return f"{str(code).upper()}_{AREAS[check_network(network)]}-ledger_{period}.jsonl"


def parse_file_name(name: str) -> Optional[dict[str, str]]:
    m = _FILE_RE.match(name)
    if not m:
        return None
    net = next((k for k, v in AREAS.items() if v == m.group("area")), None)
    return {**m.groupdict(), "network": net} if net else None


def scrub(v: Any) -> Any:
    """Bỏ khoá nhạy cảm (đệ quy) + che email / mã lệnh trong chuỗi."""
    if isinstance(v, dict):
        return {k: scrub(x) for k, x in v.items() if str(k).lower() not in SENSITIVE_KEYS}
    if isinstance(v, list):
        return [scrub(x) for x in v]
    if isinstance(v, str):
        return CMD_TOKEN_RE.sub(lambda m: f"{m.group(1)} <mã đã ẩn>", EMAIL_RE.sub("<email>", v))
    return v


def assert_clean(records: Iterable[dict]) -> None:
    blob = json.dumps(list(records), ensure_ascii=False)
    if EMAIL_RE.search(blob) or CMD_TOKEN_RE.search(blob):
        raise ValueError("bản xuất còn chuỗi giống email / mã lệnh — không ghi")


def envelope(records: Iterable[dict], network: str) -> list[dict]:
    """scrub + phong bì chung; kiểm sạch trước khi trả (lỗi → ValueError, bên gọi không ghi file)."""
    net = check_network(network)
    out = [{**scrub(dict(r)), "export_schema": EXPORT_SCHEMA, "network": net} for r in records]
    assert_clean(out)
    return out


def write_jsonl(path: Path, records: Iterable[dict]) -> Path:
    """Ghi nguyên tử (tmp + fsync + replace), LF."""
    import os
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        for r in records:
            fh.write(json.dumps(r, ensure_ascii=False, default=str) + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)
    return path


def iter_export(directory: Path, code: str, network: str, stats: Optional[dict] = None) -> Iterator[dict]:
    """Đọc mọi bản xuất của (sản phẩm, network) trong thư mục, theo thứ tự kỳ. Dòng hỏng / của sản phẩm khác bị bỏ và
    đếm vào `stats` (files, lines, bad_lines, foreign_lines). Mỗi dòng thêm `_src` = 'file:dòng'."""
    st = stats if stats is not None else {}
    for k in ("files", "lines", "bad_lines", "foreign_lines"):
        st.setdefault(k, 0)
    d = Path(directory)
    if not d.exists():
        return
    want_area = AREAS[check_network(network)]
    files = []
    for p in d.glob(f"{str(code).upper()}_*-ledger_*.jsonl"):
        meta = parse_file_name(p.name)
        if meta and meta["area"] == want_area and meta["code"] == str(code).upper():
            files.append((meta["period"], p))
    for _, p in sorted(files):
        st["files"] += 1
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                r = json.loads(line)
                if not isinstance(r, dict):
                    raise ValueError
            except ValueError:
                st["bad_lines"] += 1
                continue
            if str(r.get("product", "")).upper() != str(code).upper():
                st["foreign_lines"] += 1
                continue
            st["lines"] += 1
            yield {**r, "_src": f"{p.name}:{i}"}


def normalize(rec: dict, network: Optional[str] = None) -> dict:
    """Khung nhìn chung cho một dòng bản xuất của BẤT KỲ engine nào."""
    net = check_network(network or rec.get("network") or "")
    a = rec.get("action") if isinstance(rec.get("action"), dict) else {}
    detail = rec.get("detail") if isinstance(rec.get("detail"), dict) else {}
    if net == "GG":
        entity = rec.get("campaign_id")
        verdict = detail.get("verdict") if rec.get("event") == "WATCH_RESULT" else None
        parent = rec.get("parent_id")
        rule = rec.get("rule_id")
        fld, before, after = rec.get("field"), rec.get("before"), rec.get("after")
        direction = rec.get("direction")
    else:
        entity = rec.get("entity_key") or a.get("entity_key")
        verdict = rec.get("verdict")
        parent = a.get("parent_action_id") or rec.get("parent_action_id") or rec.get("parent")
        rule = a.get("rule_id") or rec.get("rule_id")
        fld = a.get("field") or rec.get("field")
        before, after = a.get("before", rec.get("before")), a.get("after", rec.get("after"))
        direction = a.get("direction") or rec.get("direction")
    return {"network": net, "product": rec.get("product"), "ts": rec.get("ts"), "event": rec.get("event"),
            "action_id": rec.get("action_id"), "parent_id": parent, "rule_id": rule, "field": fld,
            "entity": entity, "before": before, "after": after, "direction": direction, "verdict": verdict,
            "label": NETWORKS[net]["label"]}
