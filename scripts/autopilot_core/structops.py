#!/usr/bin/env python3
"""structops — lõi CẤU TRÚC dùng chung cho UAC + ASA Autopilot (SPEC v3.1 §A.7, LuongTD cấp quyền 11/11/2026).

Máy được TẠO camp / ad group / ad / keyword / negative và TẠM DỪNG / BẬT LẠI; KHÔNG BAO GIỜ xoá (muốn "gỡ" thì tạm
dừng để giữ lịch sử). Module này gom phần tất định mà writer, executor và engine của CẢ HAI network cùng cần:

    intent_key / generation / generation_allowed   khoá chống tạo trùng + chống vòng "tạo → thua → dừng → tạo lại"
    machine_name / name_intent                     tên thực thể máy tạo (Python dựng, luôn có _ap<intent8>)
    scan_forbidden                                 quét toàn payload trước MỌI lần gửi (khoá xoá, trạng thái xoá,
                                                   khoá body cấm, operation ngoài danh sách trắng, OP_SCOPE)
    registry / count_created / rollback_target     đọc bản ghi STRUCT_CREATED trên sổ máy
    test_commitment / budget_floor28               cam kết test (§A.5.1 bước 6) + mẫu số trần luỹ kế 28 ngày
    struct_permit_message / spec_sha256            thông điệp chuẩn tắc để ký giấy phép lệnh cấu trúc (I5)
    STRUCT_CREATED_FIELDS / validate_struct_record hợp đồng trường `detail` của dòng STRUCT_CREATED

Chỉ hàm thuần: không I/O, không mạng, không import engine. Lõi KHÔNG chứa hằng số trần: writer gọi scan_forbidden
với hằng số CỦA writer (khoá xoá, trạng thái xoá, danh sách trắng operation); khoá HMAC chỉ ở writer / runner.
Ca selftest dựng khoá operation xoá bằng ghép chuỗi (khuôn các file guard).

    python scripts/autopilot_core/structops.py --selftest
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import sys
from datetime import date, datetime, timedelta, timezone
from typing import Any, Iterable, Mapping, Optional, Sequence

INTENT_KEYS = ("product", "network", "kind", "parent", "purpose", "key_content", "language", "market", "test_id",
               "generation")
NETWORKS = ("GG", "ASA")
CAMPAIGN_KINDS = ("campaign_clone", "campaign_create")
KINDS = CAMPAIGN_KINDS + ("ad_group_create", "keyword_create", "negative_create")
PURPOSES = ("thematic", "key_content", "template", "split", "test", "merge")
CREATED_STATUSES = ("PAUSED", "ENABLED")
STRUCT_EVENT = "STRUCT_CREATED"
# Dòng "dừng vì thua": luật tạm dừng thực thể máy tạo vì hiệu suất (UAC STRUCT_PAUSE_LOSER, ASA S6) và đóng test thua
LOSER_RULES = ("STRUCT_PAUSE_LOSER", "S6_PAUSE_LOSER")
TEST_CLOSE_RULES = ("T_CLOSE",)
TEST_CLOSE_EVENTS = ("TEST_CLOSE", "TEST_RESULT")
LOSE_VERDICTS = ("LOSE", "LOSE_VOLUME")
DONE_EVENTS = ("EXECUTED",)
STRUCT_CREATED_FIELDS = ("action_id", "intent_key", "network", "kind", "account", "campaign_id", "ad_group_ids",
                         "ad_ids", "keyword_ids", "resource_names", "source_campaign_id", "cell", "purpose", "test_id",
                         "key_content", "language", "name", "created_status", "daily_budget", "end_date", "app_id",
                         "tree_sha256", "generation", "allowed_levers")
def _op(entity: str) -> str:
    """Tên loại operation ghép bằng hậu tố — file ngoài writer không viết liền khoá operation của payload ghi."""
    return entity + "Operation"


# Trường trỏ cha của từng loại operation tạo (OP_SCOPE). Tên loại operation là cấu trúc API Google Ads (không phải
# định danh sản phẩm); writer có thể đưa bảng riêng qua `parent_fields`.
PARENT_FIELDS = {
    _op("campaign"): ("campaignBudget",),
    _op("campaignCriterion"): ("campaign",),
    _op("adGroup"): ("campaign",),
    _op("adGroupAd"): ("adGroup",),
    _op("adGroupCriterion"): ("adGroup",),
}
_OPS_LIST_KEYS = ("mutate" + "operations", "operations")   # danh sách operation của request (so chữ thường)
_OP_KEY_RE = re.compile(r"^[a-z][A-Za-z0-9]*Operation$")
_TEMP_RN_RE = re.compile(r"/-\d+$")
_HEX_RE = re.compile(r"^[0-9a-f]+$")
_INTENT8_RE = re.compile(r"^[0-9a-f]{8}$")
_NAME_INTENT_RE = re.compile(r"_ap([0-9a-f]{8})$")
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_ENVELOPE = ("seq", "ts", "prev_hash", "hash", "event", "product", "action", "note", "run_id")
_TOL = 1e-9


# --------------------------------------------------------------------------------------------- chuẩn tắc
def canonical_json(obj: Any) -> str:
    """JSON khoá sắp xếp, không khoảng trắng, giữ Unicode — MỘT cách chuẩn hoá cho mọi phép băm cấu trúc."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def spec_sha256(spec: Any) -> str:
    """sha256 hex của tệp spec chuẩn tắc (executor ghi vào APPROVED/INTENT, writer băm lại để so)."""
    return hashlib.sha256(canonical_json(spec).encode("utf-8")).hexdigest()


def _norm_intent(intent: Mapping) -> dict:
    if not isinstance(intent, Mapping):
        raise ValueError("intent phải là object")
    extra = sorted(str(k) for k in intent if k not in INTENT_KEYS)
    if extra:
        raise ValueError(f"intent có khoá lạ: {extra}")
    out: dict = {k: intent.get(k) for k in INTENT_KEYS}
    for k in ("product", "network"):
        if out[k] is not None:
            out[k] = str(out[k]).strip().upper()
    kc = out["key_content"]
    if isinstance(kc, str):
        kc = [kc]
    if kc is not None:
        if not isinstance(kc, (list, tuple)) or not all(isinstance(x, str) for x in kc):
            raise ValueError("intent.key_content phải là chuỗi hoặc danh sách chuỗi")
        out["key_content"] = sorted({x.strip() for x in kc if x.strip()})
    g = out["generation"]
    if g is None:
        out["generation"] = 1
    elif isinstance(g, bool) or not isinstance(g, int) or g < 1:
        raise ValueError("intent.generation phải là số nguyên ≥ 1")
    for k in ("kind", "parent", "purpose", "language", "market", "test_id"):
        if out[k] is not None:
            out[k] = str(out[k]).strip()
    return out


def intent_key(intent: Mapping) -> str:
    """sha256(canonical(intent))[:10]. intent = {product, network, kind, parent, purpose, key_content, language,
    market, test_id, generation}; khoá thiếu = None (generation thiếu = 1), khoá lạ → ValueError; key_content được
    sắp xếp (tập, không phải thứ tự)."""
    return hashlib.sha256(canonical_json(_norm_intent(intent)).encode("utf-8")).hexdigest()[:10]


# --------------------------------------------------------------------------------------------- dòng sổ
def _parse_ts(v: Any) -> Optional[datetime]:
    if isinstance(v, datetime):
        dt = v
    elif isinstance(v, date):
        dt = datetime(v.year, v.month, v.day)
    elif isinstance(v, str) and v.strip():
        try:
            dt = datetime.fromisoformat(v.strip().replace("Z", "+00:00"))
        except ValueError:
            return None
    else:
        return None
    return dt if dt.tzinfo is not None else dt.replace(tzinfo=timezone.utc)


def _utc(dt: datetime) -> datetime:
    return dt if dt.tzinfo is not None else dt.replace(tzinfo=timezone.utc)


def _to_date(v: Any) -> Optional[date]:
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    if isinstance(v, str) and _DATE_RE.match(v.strip()):
        try:
            return date.fromisoformat(v.strip())
        except ValueError:
            return None
    return None


def _struct_rec(line: Any) -> Optional[dict]:
    """Bản ghi STRUCT_CREATED của một dòng sổ (UAC: trong `detail`; dạng phẳng: các khoá ngoài phong bì)."""
    if not isinstance(line, Mapping) or line.get("event") != STRUCT_EVENT:
        return None
    d = line.get("detail")
    if isinstance(d, Mapping):
        return dict(d)
    return {k: v for k, v in line.items() if k not in _ENVELOPE}


def _line_ts(line: Mapping, rec: Optional[Mapping] = None) -> Optional[datetime]:
    for src in (line, rec or {}):
        for k in ("ts", "created_at"):
            t = _parse_ts(src.get(k)) if isinstance(src, Mapping) else None
            if t is not None:
                return t
    return None


def _records(lines: Iterable[Any]) -> list[tuple[dict, Optional[datetime]]]:
    out = []
    for ln in lines or ():
        rec = _struct_rec(ln)
        if rec is not None:
            out.append((rec, _line_ts(ln, rec)))
    return out


def _ids(v: Any) -> list[str]:
    if v is None:
        return []
    if isinstance(v, (list, tuple, set)):
        return [str(x) for x in v if x is not None and str(x) != ""]
    return [str(v)] if str(v) != "" else []


def _created_ids(rec: Mapping) -> list[str]:
    """id các thực thể DO lần tạo này sinh ra. Lệnh tạo ad group: camp chứa KHÔNG phải của máy."""
    ids = []
    if rec.get("kind") in CAMPAIGN_KINDS:
        ids += _ids(rec.get("campaign_id"))
    for k in ("ad_group_ids", "ad_ids", "keyword_ids"):
        ids += _ids(rec.get(k))
    return ids


def generation(lines: Iterable[Any], base_intent: Mapping) -> int:
    """Số thế hệ đã tạo của ý định gốc (bỏ `generation`): đếm các giá trị generation khác nhau của STRUCT_CREATED mà
    intent_key = intent_key(ý định gốc + generation đó). Thế hệ kế tiếp = kết quả + 1."""
    base = {k: v for k, v in dict(base_intent).items() if k != "generation"}
    gens: set[int] = set()
    for rec, _ in _records(lines):
        g = rec.get("generation")
        if isinstance(g, bool) or not isinstance(g, int) or g < 1:
            continue
        if rec.get("intent_key") == intent_key({**base, "generation": g}):
            gens.add(g)
    return len(gens)


def _rule_of(line: Mapping) -> str:
    for src in (line, line.get("action"), line.get("detail")):
        if isinstance(src, Mapping) and src.get("rule_id"):
            return str(src.get("rule_id"))
    return ""


def _refs(line: Mapping) -> set[str]:
    """Mọi intent_key / test_id / id thực thể mà một dòng trỏ tới (ở dòng, detail, evidence, after, action)."""
    out: set[str] = set()
    srcs = [line]
    for k in ("detail", "evidence", "after", "before", "action"):
        v = line.get(k)
        if isinstance(v, Mapping):
            srcs.append(v)
            if isinstance(v.get("evidence"), Mapping):
                srcs.append(v["evidence"])
    for s in srcs:
        for k in ("intent_key", "test_id", "campaign_id", "ad_group_id", "ad_id", "keyword_id", "entity_id",
                  "entity_key"):
            for x in _ids(s.get(k)):
                out.add(x)
                if ":" in x:                       # entity_key dạng "<loại>:<id>"
                    out.add(x.split(":", 1)[1])
        for k in ("ad_group_ids", "ad_ids", "keyword_ids"):
            out.update(_ids(s.get(k)))
    return out


def _verdict_of(line: Mapping) -> str:
    for src in (line, line.get("detail"), line.get("after"), line.get("evidence"), line.get("action")):
        if isinstance(src, Mapping) and src.get("verdict"):
            return str(src.get("verdict")).upper()
    return ""


def _loser_stops(lines: Iterable[Any], rec: Mapping) -> list[datetime]:
    """Thời điểm thế hệ `rec` bị dừng vì thua: dòng EXECUTED của luật STRUCT_PAUSE_LOSER / S6_PAUSE_LOSER trỏ tới
    intent_key / thực thể của thế hệ; dòng EXECUTED của T_CLOSE hoặc dòng TEST_CLOSE / TEST_RESULT có test_id của
    thế hệ với verdict ∈ LOSE_VERDICTS. Dòng không đọc được thời điểm → coi là vừa xảy ra (khoá, chiều an toàn)."""
    ik = str(rec.get("intent_key") or "")
    ents = set(_created_ids(rec))
    tid = str(rec.get("test_id") or "")
    out = []
    for ln in lines or ():
        if not isinstance(ln, Mapping):
            continue
        ev = str(ln.get("event") or "")
        rule = _rule_of(ln)
        refs = _refs(ln)
        hit = False
        if ev in DONE_EVENTS and rule in LOSER_RULES and ((ik and ik in refs) or (ents & refs)):
            hit = True
        elif tid and tid in refs and _verdict_of(ln) in LOSE_VERDICTS and (
                (ev in DONE_EVENTS and rule in TEST_CLOSE_RULES) or ev in TEST_CLOSE_EVENTS):
            hit = True
        if hit:
            out.append(_line_ts(ln) or datetime.max.replace(tzinfo=timezone.utc))
    return out


def generation_allowed(lines: Iterable[Any], base_intent: Mapping, *, now: datetime, max_generations: int,
                       relock_days: int) -> tuple[bool, str]:
    """Được tạo thế hệ kế tiếp của ý định gốc? False khi đã đủ max_generations thế hệ, hoặc một thế hệ bị dừng vì
    thua (STRUCT_PAUSE_LOSER, S6_PAUSE_LOSER, T_CLOSE / TEST_CLOSE thua) trong relock_days ngày qua. Chống vòng
    "tạo → thua → dừng → tạo lại"."""
    lines = list(lines or ())
    base = {k: v for k, v in dict(base_intent).items() if k != "generation"}
    n = generation(lines, base)
    if n >= int(max_generations):
        return False, f"đã tạo {n} thế hệ cho ý định này (trần {max_generations})"
    now_u = _utc(now)
    lim = now_u - timedelta(days=int(relock_days))
    for rec, _ in _records(lines):
        g = rec.get("generation")
        if isinstance(g, bool) or not isinstance(g, int) or rec.get("intent_key") != intent_key({**base, "generation": g}):
            continue
        for t in _loser_stops(lines, rec):
            if t >= lim:
                when = "không rõ ngày" if t.year == datetime.max.year else t.date().isoformat()
                return False, (f"thế hệ {g} bị dừng vì thua ({when}) — khoá tạo lại {relock_days} ngày")
    return True, f"được tạo thế hệ {n + 1}"


# --------------------------------------------------------------------------------------------- tên
def machine_name(parts: Sequence[Any], intent8: str, *, prefix: str = "[AP] ", max_len: int = 100,
                 allowed: str = r"[A-Za-z0-9 _.\-]", body_max: int = 81) -> str:
    """Tên thực thể máy tạo: prefix + "_".join(parts) + "_ap<intent8>". Ký tự ngoài `allowed` → "_"; quá dài thì
    cắt THÂN (giữa prefix và đuôi), luôn giữ đuôi _ap<intent8>. body_max = thân tối đa của MACHINE_CAMPAIGN_NAME_RE
    ở writer (81 ký tự); ad group: prefix="" (khớp MACHINE_AD_GROUP_NAME_RE). Chữ LLM không bao giờ vào đây."""
    if not isinstance(intent8, str) or not _INTENT8_RE.match(intent8):
        raise ValueError("intent8 phải là 8 ký tự hex thường")
    ok = re.compile(allowed)
    body = "_".join(str(p) for p in parts if p is not None and str(p) != "")
    body = "".join(ch if ok.fullmatch(ch) else "_" for ch in body)
    suffix = "_ap" + intent8
    room = min(int(body_max), int(max_len) - len(prefix) - len(suffix))
    if room <= 0:
        raise ValueError("max_len quá nhỏ cho prefix + đuôi _ap<intent8>")
    body = body[:room].rstrip(" ")
    if not body or not re.match(r"[A-Za-z0-9]", body[0]):
        raise ValueError("thân tên phải mở đầu bằng chữ / số")
    return prefix + body + suffix


def name_intent(name: Any) -> Optional[str]:
    """intent8 tách từ đuôi _ap<8 hex> của tên; không có → None."""
    m = _NAME_INTENT_RE.search(str(name or ""))
    return m.group(1) if m else None


# --------------------------------------------------------------------------------------------- quét payload
def scan_forbidden(obj: Any, *, op_keys: tuple, status_values: tuple, op_whitelist: Optional[Mapping] = None,
                   body_keys: tuple = (), temp_parent_only: bool = False,
                   real_parents: Optional[Mapping[str, Iterable[str]]] = None,
                   parent_fields: Optional[Mapping[str, Sequence[str]]] = None) -> list[str]:
    """Quét TOÀN payload trước mọi lần gửi. Trả danh sách vi phạm dạng "<MÃ> <đường dẫn> — <chi tiết>":
      REMOVE_KEY          khoá nằm trong op_keys (so không phân biệt hoa thường), ở bất kỳ độ sâu nào
      REMOVED_STATUS      giá trị chuỗi bằng một trong status_values (cả trong list); chữ chứa "remove" không tính
      BODY_KEY            khoá nằm trong body_keys (vd "deleted" của Apple), bất kể giá trị
      PARTIAL_FAILURE     khoá partialFailure / partial_failure khác False
      OP_NOT_WHITELISTED  (khi có op_whitelist) khoá loại operation (…Operation) ngoài danh sách trắng, khoá con ngoài
                          tập cho phép, hoặc phần tử của danh sách operation có khoá không thuộc danh sách trắng
      OP_SCOPE            (khi temp_parent_only) operation tạo trỏ cha không phải id tạm (…/-N) dựng TRƯỚC nó trong
                          CÙNG request — trừ cha thật được phép theo real_parents[loại operation] (camp chứa của lệnh
                          tạo ad group); thực thể tạo mang id thật; criterion `negative` khác False
    Lõi không giữ hằng số: op_keys / status_values / op_whitelist / body_keys là hằng số CỦA writer."""
    ops_l = {str(k).lower() for k in op_keys}
    st_u = {str(s).upper() for s in status_values}
    body_l = {str(k).lower() for k in body_keys}
    wl = {str(k): tuple(v) for k, v in (op_whitelist or {}).items()}
    pf = dict(PARENT_FIELDS if parent_fields is None else parent_fields)
    allowed_real = {str(k): {str(x) for x in v} for k, v in (real_parents or {}).items()}
    out: list[str] = []
    creates: list[tuple[str, str, dict]] = []      # (loại operation, đường dẫn, thân create) theo thứ tự gặp

    def walk(o: Any, path: str) -> None:
        if isinstance(o, Mapping):
            for k, v in o.items():
                ks = str(k)
                p = f"{path}.{ks}"
                kl = ks.lower()
                if kl in ops_l:
                    out.append(f"REMOVE_KEY {p} — khoá thao tác xoá")
                if kl in body_l:
                    out.append(f"BODY_KEY {p} — khoá body bị cấm")
                if kl in ("partialfailure", "partial_failure") and v is not False:
                    out.append(f"PARTIAL_FAILURE {p} — phải là false")
                if _OP_KEY_RE.match(ks):
                    if op_whitelist is not None:
                        if ks not in wl:
                            out.append(f"OP_NOT_WHITELISTED {p} — loại operation ngoài danh sách trắng")
                        elif isinstance(v, Mapping):
                            for sub in v:
                                if str(sub) not in wl[ks]:
                                    out.append(f"OP_NOT_WHITELISTED {p}.{sub} — thao tác ngoài tập cho phép")
                        else:
                            out.append(f"OP_NOT_WHITELISTED {p} — operation phải là object")
                    if isinstance(v, Mapping) and isinstance(v.get("create"), Mapping):
                        creates.append((ks, f"{p}.create", dict(v["create"])))
                if op_whitelist is not None and kl in _OPS_LIST_KEYS and isinstance(v, list):
                    for i, item in enumerate(v):
                        if not isinstance(item, Mapping) or not item:
                            out.append(f"OP_NOT_WHITELISTED {p}[{i}] — phần tử operation rỗng / sai kiểu")
                            continue
                        for ik in item:
                            if str(ik) not in wl and not _OP_KEY_RE.match(str(ik)):
                                out.append(f"OP_NOT_WHITELISTED {p}[{i}].{ik} — khoá lạ trong operation")
                walk(v, p)
        elif isinstance(o, (list, tuple)):
            for i, v in enumerate(o):
                walk(v, f"{path}[{i}]")
        elif isinstance(o, str):
            if o.strip().upper() in st_u:
                out.append(f"REMOVED_STATUS {path} — trạng thái xoá '{o}'")

    walk(obj, "$")
    if temp_parent_only:
        defined: dict[str, int] = {}
        for idx, (ot, p, body) in enumerate(creates):
            rn = body.get("resourceName")
            if rn is not None:
                if isinstance(rn, str) and _TEMP_RN_RE.search(rn):
                    defined.setdefault(rn, idx)
                else:
                    out.append(f"OP_SCOPE {p}.resourceName — thực thể tạo phải mang id tạm, gặp '{rn}'")
        for idx, (ot, p, body) in enumerate(creates):
            for fld in pf.get(ot, ()):
                ref = body.get(fld)
                if not isinstance(ref, str) or not ref:
                    out.append(f"OP_SCOPE {p}.{fld} — thiếu cha")
                elif ref in defined:
                    if defined[ref] >= idx:
                        out.append(f"OP_SCOPE {p}.{fld} — cha tạm '{ref}' phải được tạo TRƯỚC trong cùng request")
                elif ref in allowed_real.get(ot, set()):
                    continue
                else:
                    out.append(f"OP_SCOPE {p}.{fld} — cha '{ref}' không phải id tạm dựng trong cùng request")
            if ot.endswith("CriterionOperation") and "negative" in body and body.get("negative") is not False:
                out.append(f"OP_SCOPE {p}.negative — criterion phải negative = false")
    return out


def violation_codes(violations: Iterable[str]) -> set[str]:
    """Tập MÃ của danh sách vi phạm scan_forbidden (chữ đầu mỗi dòng)."""
    return {str(v).split(" ", 1)[0] for v in violations or ()}


# --------------------------------------------------------------------------------------------- sổ STRUCT_CREATED
def registry(lines: Iterable[Any]) -> dict[str, dict]:
    """id thực thể (camp với lệnh tạo camp; ad group / ad / keyword) → bản ghi STRUCT_CREATED mới nhất. Camp chứa của
    lệnh tạo ad group KHÔNG vào sổ (camp người tạo không thành "của máy")."""
    out: dict[str, dict] = {}
    for rec, _ in _records(lines):
        for i in _created_ids(rec):
            out[i] = rec
    return out


def count_created(lines: Iterable[Any], *, kind: str, since: datetime, until: datetime) -> int:
    """Số thực thể đã tạo trong [since, until]. kind = loại thực thể ("campaign" | "ad_group" | "ad" | "keyword") —
    ad group gồm cả ad group trong camp nhân bản — hoặc loại bản ghi (vd "campaign_clone"). Dòng không đọc được thời
    điểm vẫn đếm (đọc lỗi không được làm trần về 0)."""
    s, u = _utc(since), _utc(until)
    n = 0
    for rec, ts in _records(lines):
        if ts is not None and not (s <= ts <= u):
            continue
        k = rec.get("kind")
        if kind == "campaign":
            n += 1 if k in CAMPAIGN_KINDS else 0
        elif kind == "ad_group":
            c = len(_ids(rec.get("ad_group_ids")))
            n += c if c else (1 if k == "ad_group_create" else 0)
        elif kind == "ad":
            n += len(_ids(rec.get("ad_ids")))
        elif kind == "keyword":
            n += len(_ids(rec.get("keyword_ids")))
        elif kind in KINDS:
            n += 1 if k == kind else 0
        else:
            raise ValueError(f"kind lạ: {kind!r}")
    return n


def rollback_target(rec: Mapping) -> dict:
    """MỘT thực thể đỉnh cần tạm dừng để hoàn một lần tạo: {kind: campaign, id} cho lệnh tạo / nhân bản camp;
    {kind: ad_group, id, campaign_id} cho lệnh tạo ad group (ad bên trong không chi khi cha dừng). Loại khác hoặc
    thiếu id → ValueError (không có thực thể đỉnh duy nhất)."""
    k = rec.get("kind")
    if k in CAMPAIGN_KINDS:
        cid = _ids(rec.get("campaign_id"))
        if len(cid) != 1:
            raise ValueError("bản ghi tạo camp thiếu campaign_id")
        return {"kind": "campaign", "id": cid[0]}
    if k == "ad_group_create":
        ags = _ids(rec.get("ad_group_ids"))
        if len(ags) != 1:
            raise ValueError("lệnh tạo ad group phải sinh đúng một ad group")
        cid = _ids(rec.get("campaign_id"))
        return {"kind": "ad_group", "id": ags[0], "campaign_id": cid[0] if cid else None}
    raise ValueError(f"loại tạo '{k}' không có thực thể đỉnh duy nhất để tạm dừng")


# --------------------------------------------------------------------------------------------- tiền
def _money(v: Any, what: str) -> float:
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(float(v)) or float(v) < 0:
        raise ValueError(f"{what} phải là số ≥ 0")
    return float(v)


def test_commitment(tests: Iterable[Mapping], *, now: datetime, spent: Mapping[str, Optional[float]]) -> float:
    """Cam kết test (§A.5.1 bước 6) — Σ trên mọi test CÒN MỞ hoặc ĐÃ ĐÓNG trong 30 ngày qua (không lọc theo tháng):
        chi live từ lúc mở tới nay (spent[id]; None → ngân sách ngày × số ngày đã chạy)
      + (còn mở) ngân sách ngày × số ngày còn tới end_date.
    Test dạng ad group: thay phần "ngân sách ngày × ngày còn lại" bằng test_budget_total − chi live (tức còn mở =
    max(test_budget_total, chi live)); chưa đọc được chi → test_budget_total.
    Mỗi test: {"id", "kind": "campaign"|"ad_group", "daily_budget" (camp), "test_budget_total" (ad group),
    "start": ngày mở, "end_date": ngày nền tảng dừng (ngày phục vụ = [start, end_date)), "closed_on": ngày có RESULT
    tạm dừng thành công hoặc None}. Test "đóng" khi closed_on ≤ hôm nay hoặc end_date ≤ hôm nay. Trường thiếu / sai →
    ValueError (writer từ chối: đọc lỗi = từ chối). Cả hai writer và guard dùng chung hàm này.
    Tuỳ chọn (camp) "daily_budget_max": ngân sách ngày LỚN NHẤT từng đặt từ lúc mở — phần "đã chạy" khi chưa đọc được
    chi tính theo mức này, không theo ngân sách hiện tại (money F2: camp test bị hạ giữa kỳ không được làm cam kết
    phần đã chi co lại); phần "còn lại" vẫn theo ngân sách hiện tại."""
    today = _utc(now).date() if isinstance(now, datetime) else now
    total = 0.0
    for t in tests or ():
        if not isinstance(t, Mapping):
            raise ValueError("mỗi test phải là object")
        tid = str(t.get("id") or "")
        if not tid:
            raise ValueError("test thiếu id")
        kind = str(t.get("kind") or "").lower()
        if kind in ("camp", "campaign"):
            kind = "campaign"
        elif kind in ("adgroup", "ad_group"):
            kind = "ad_group"
        else:
            raise ValueError(f"test {tid}: kind phải là campaign | ad_group")
        start, end = _to_date(t.get("start")), _to_date(t.get("end_date"))
        if start is None or end is None or end < start:
            raise ValueError(f"test {tid}: start / end_date thiếu hoặc sai")
        closed_on = _to_date(t.get("closed_on")) if t.get("closed_on") is not None else None
        if t.get("closed_on") is not None and (closed_on is None or closed_on < start):
            raise ValueError(f"test {tid}: closed_on sai")
        closed_day = None
        if closed_on is not None and closed_on <= today:
            closed_day = closed_on
        if end <= today:
            closed_day = end if closed_day is None else min(closed_day, end)
        if closed_day is not None and closed_day < today - timedelta(days=30):
            continue                                            # đóng quá 30 ngày → không tính
        live = spent.get(tid) if isinstance(spent, Mapping) else None
        live_v = None if live is None else _money(live, f"chi live của test {tid}")
        if kind == "campaign":
            daily = _money(t.get("daily_budget"), f"daily_budget của test {tid}")
            ran_daily = daily if t.get("daily_budget_max") is None else \
                max(daily, _money(t.get("daily_budget_max"), f"daily_budget_max của test {tid}"))
            if closed_day is not None:
                ran = (closed_day - start).days + (1 if closed_on is not None and closed_day == closed_on else 0)
                total += live_v if live_v is not None else ran_daily * max(0, ran)
            else:
                ran = max(0, (today - start).days)
                total += (live_v if live_v is not None else ran_daily * ran) + daily * max(0, (end - today).days)
        else:
            tbt = _money(t.get("test_budget_total"), f"test_budget_total của test {tid}")
            if closed_day is not None:
                total += live_v if live_v is not None else tbt
            else:
                total += max(tbt, live_v) if live_v is not None else tbt
    return total


def budget_floor28(writer_befores: Iterable[tuple[datetime, float]], live: float, *, now: datetime) -> float:
    """Ngân sách thấp nhất 28 ngày = min(các giá trị `before` trong sổ writer 28 ngày qua, ngân sách live) — mẫu số
    của MAX_BUDGET_CUM28_X ở writer. Giá trị không hợp lệ (None, ≤ 0, NaN) hoặc thời điểm không đọc được → ValueError
    (writer từ chối: đọc lỗi = từ chối)."""
    lv = live
    if isinstance(lv, bool) or not isinstance(lv, (int, float)) or not math.isfinite(float(lv)) or float(lv) <= 0:
        raise ValueError("ngân sách live phải là số > 0")
    lim = _utc(now) - timedelta(days=28)
    lo = float(lv)
    for item in writer_befores or ():
        try:
            ts, val = item[0], item[1]
        except (TypeError, IndexError):
            raise ValueError("mỗi mục sổ writer phải là (thời điểm, ngân sách trước)") from None
        t = _parse_ts(ts)
        if t is None:
            raise ValueError(f"thời điểm sổ writer không đọc được: {ts!r}")
        if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(float(val)) or val <= 0:
            raise ValueError(f"ngân sách trước trong sổ writer không hợp lệ: {val!r}")
        if t >= lim:
            lo = min(lo, float(val))
    return lo


# --------------------------------------------------------------------------------------------- giấy phép
def struct_permit_message(*, product: Any, customer_id: Any, campaign_id: Any, field: Any, spec_sha256: Any,
                          intent_key: Any, action_id: Any) -> bytes:
    """Thông điệp chuẩn tắc (bytes UTF-8 của JSON khoá sắp xếp) để ký HMAC giấy phép lệnh cấu trúc (I5): {product,
    customer_id, campaign_id, field, spec_sha256, intent_key, action_id}. Writer và executor cùng gọi; khoá ở writer /
    runner. spec_sha256 phải là 64 hex, intent_key 10 hex; sai → ValueError."""
    sha = str(spec_sha256 or "").strip().lower()
    ik = str(intent_key or "").strip().lower()
    if len(sha) != 64 or not _HEX_RE.match(sha):
        raise ValueError("spec_sha256 phải là 64 ký tự hex")
    if len(ik) != 10 or not _HEX_RE.match(ik):
        raise ValueError("intent_key phải là 10 ký tự hex")
    prod = str(product or "").strip().upper()
    cid = re.sub(r"[\s-]", "", str(customer_id or ""))
    camp = str(campaign_id or "").strip()
    fld = str(field or "").strip()
    if not prod or not cid or not camp or not fld:
        raise ValueError("thiếu product / customer_id / campaign_id / field")
    msg = {"product": prod, "customer_id": cid, "campaign_id": camp, "field": fld, "spec_sha256": sha,
           "intent_key": ik, "action_id": (str(action_id).strip() if action_id else None)}
    return canonical_json(msg).encode("utf-8")


# --------------------------------------------------------------------------------------------- hợp đồng bản ghi
def _str_list(v: Any) -> bool:
    return isinstance(v, list) and all(isinstance(x, str) and x for x in v)


def validate_struct_record(rec: Any) -> list[str]:
    """Kiểm `detail` của dòng STRUCT_CREATED. Rỗng = hợp lệ. Thiếu trường (kể cả trường được phép null) → lỗi."""
    if not isinstance(rec, Mapping):
        return ["bản ghi STRUCT_CREATED phải là object"]
    errs = [f"thiếu trường `{k}`" for k in STRUCT_CREATED_FIELDS if k not in rec]
    if errs:
        return errs
    g = rec.get

    def need_str(k: str, nullable: bool = False) -> None:
        v = g(k)
        if v is None and nullable:
            return
        if not isinstance(v, str) or not v.strip():
            errs.append(f"`{k}` phải là chuỗi không rỗng" + (" hoặc null" if nullable else ""))

    for k in ("action_id", "account", "campaign_id", "name", "app_id"):
        need_str(k)
    for k in ("source_campaign_id", "cell", "test_id", "language"):
        need_str(k, nullable=True)
    ik = g("intent_key")
    if not isinstance(ik, str) or len(ik) != 10 or not _HEX_RE.match(ik):
        errs.append("`intent_key` phải là 10 ký tự hex thường")
    if g("network") not in NETWORKS:
        errs.append(f"`network` phải là một trong {list(NETWORKS)}")
    if g("kind") not in KINDS:
        errs.append(f"`kind` phải là một trong {list(KINDS)}")
    if g("purpose") not in PURPOSES:
        errs.append(f"`purpose` phải là một trong {list(PURPOSES)}")
    if g("created_status") not in CREATED_STATUSES:
        errs.append(f"`created_status` phải là một trong {list(CREATED_STATUSES)}")
    for k in ("ad_group_ids", "ad_ids", "keyword_ids", "resource_names", "allowed_levers"):
        if not isinstance(g(k), list) or not all(isinstance(x, str) and x for x in g(k)):
            errs.append(f"`{k}` phải là danh sách chuỗi")
    kc = g("key_content")
    if not isinstance(kc, list) or not all(isinstance(x, str) and x for x in kc):
        errs.append("`key_content` phải là danh sách chuỗi")
    gen = g("generation")
    if isinstance(gen, bool) or not isinstance(gen, int) or gen < 1:
        errs.append("`generation` phải là số nguyên ≥ 1")
    db = g("daily_budget")
    if db is not None and (isinstance(db, bool) or not isinstance(db, (int, float)) or not math.isfinite(float(db))
                           or db <= 0):
        errs.append("`daily_budget` phải là số > 0 hoặc null")
    if g("kind") in CAMPAIGN_KINDS and db is None:
        errs.append("lệnh tạo camp phải ghi `daily_budget`")
    ed = g("end_date")
    if ed is not None and _to_date(ed) is None:
        errs.append("`end_date` phải là YYYY-MM-DD hoặc null")
    ts = g("tree_sha256")
    if ts is not None and (not isinstance(ts, str) or len(ts) != 64 or not _HEX_RE.match(ts)):
        errs.append("`tree_sha256` phải là 64 ký tự hex hoặc null")
    if g("purpose") == "test":
        if not g("test_id"):
            errs.append("purpose = test phải có `test_id`")
        if g("kind") in CAMPAIGN_KINDS and ed is None:
            errs.append("camp test phải có `end_date` (hạn phía nền tảng)")
    if g("kind") == "ad_group_create" and isinstance(g("ad_group_ids"), list) and len(g("ad_group_ids")) != 1:
        errs.append("lệnh tạo ad group phải sinh đúng một ad group")
    name = g("name")
    if isinstance(name, str) and isinstance(ik, str):
        if name_intent(name) != ik[:8]:
            errs.append("`name` phải kết thúc bằng _ap<intent_key[:8]>")
        if g("kind") in CAMPAIGN_KINDS and name.startswith("[TEST] ") != (g("purpose") == "test"):
            errs.append("tiền tố '[TEST] ' của tên camp phải khớp purpose = test")
    return errs


# --------------------------------------------------------------------------------------------- selftest
def selftest() -> int:
    ok = bad = 0

    def chk(label: str, cond: Any, detail: Any = "") -> None:
        nonlocal ok, bad
        if cond:
            ok += 1
        else:
            bad += 1
            print(f"  FAIL {label}" + (f" — {detail}" if detail != "" else ""))

    now = datetime(2026, 11, 12, 3, 0, tzinfo=timezone.utc)
    # ---- intent_key
    base = {"product": "ZZ", "network": "GG", "kind": "ad_group_create", "parent": "501", "purpose": "key_content",
            "key_content": ["quiz"], "language": "vi", "market": "M1", "test_id": None}
    rev = dict(reversed(list({**base, "generation": 1}.items())))
    k1 = intent_key({**base, "generation": 1})
    chk("intent_key ổn định khi đổi thứ tự khoá; thiếu generation = 1",
        k1 == intent_key(rev) == intent_key(base) and len(k1) == 10 and _HEX_RE.match(k1))
    chk("intent_key khác khi đổi generation", intent_key({**base, "generation": 2}) != k1)
    chk("intent_key: key_content là tập (thứ tự không đổi khoá)",
        intent_key({**base, "key_content": ["b", "a"]}) == intent_key({**base, "key_content": ["a", "b"]}))
    try:
        intent_key({**base, "foo": 1})
        chk("intent_key: khoá lạ → ValueError", False)
    except ValueError:
        chk("intent_key: khoá lạ → ValueError", True)

    # ---- generation / generation_allowed
    def created(gen: int, ts: datetime, ag: str, **kw: Any) -> dict:
        ik = intent_key({**base, "generation": gen})
        return {"event": STRUCT_EVENT, "ts": ts.isoformat(), "detail": {
            "action_id": f"GA-ZZ-20261101-0{gen}", "intent_key": ik, "network": "GG", "kind": "ad_group_create",
            "account": "1234567890", "campaign_id": "501", "ad_group_ids": [ag], "ad_ids": [f"ad{ag}"],
            "keyword_ids": [], "resource_names": [], "source_campaign_id": None, "cell": "M1|android|install",
            "purpose": "key_content", "test_id": None, "key_content": ["quiz"], "language": "vi",
            "name": f"quiz_vi_ap{ik[:8]}", "created_status": "PAUSED", "daily_budget": None, "end_date": None,
            "app_id": "zz.app", "tree_sha256": "a" * 64, "generation": gen, "allowed_levers": ["ad_group_status"],
            **kw}}

    def loser(ag: str, ts: datetime, ik: str) -> dict:
        return {"event": "EXECUTED", "ts": ts.isoformat(), "rule_id": "STRUCT_PAUSE_LOSER", "campaign_id": "501",
                "field": "ad_group_status", "after": "PAUSED", "evidence": {"ad_group_id": ag, "intent_key": ik}}

    g3 = [created(1, now - timedelta(days=200), "9001"), created(2, now - timedelta(days=150), "9002"),
          created(3, now - timedelta(days=120), "9003")]
    chk("generation đếm đúng 3 thế hệ cùng ý định", generation(g3, base) == 3)
    chk("generation: ý định khác (ngôn ngữ khác) không tính", generation(g3, {**base, "language": "en"}) == 0)
    a4 = generation_allowed(g3, base, now=now, max_generations=3, relock_days=90)
    chk("generation_allowed: thế hệ thứ 4 → False", a4[0] is False and "3 thế hệ" in a4[1], a4)
    ik1 = intent_key({**base, "generation": 1})
    lost30 = [created(1, now - timedelta(days=40), "9001"), loser("9001", now - timedelta(days=30), ik1)]
    a30 = generation_allowed(lost30, base, now=now, max_generations=3, relock_days=90)
    chk("generation_allowed: thế hệ trước thua 30 ngày trước → False (khoá 90)", a30[0] is False, a30)
    lost100 = [created(1, now - timedelta(days=110), "9001"), loser("9001", now - timedelta(days=100), ik1)]
    a100 = generation_allowed(lost100, base, now=now, max_generations=3, relock_days=90)
    chk("generation_allowed: thua 100 ngày trước → True, thế hệ 2", a100 == (True, "được tạo thế hệ 2"), a100)
    by_ent = [created(1, now - timedelta(days=40), "9001"),
              {"event": "EXECUTED", "ts": (now - timedelta(days=10)).isoformat(), "rule_id": "STRUCT_PAUSE_LOSER",
               "detail": {"ad_group_id": "9001"}}]
    chk("generation_allowed: dòng thua trỏ id thực thể (không intent_key) vẫn khoá",
        generation_allowed(by_ent, base, now=now, max_generations=3, relock_days=90)[0] is False)
    other = [created(1, now - timedelta(days=40), "9001"),
             {"event": "PROPOSED", "ts": (now - timedelta(days=10)).isoformat(), "rule_id": "STRUCT_PAUSE_LOSER",
              "detail": {"ad_group_id": "9001"}},
             {"event": "EXECUTED", "ts": (now - timedelta(days=10)).isoformat(), "rule_id": "R3_PAUSE",
              "detail": {"ad_group_id": "9001"}}]
    chk("generation_allowed: đề xuất chưa chạy / luật khác không khoá",
        generation_allowed(other, base, now=now, max_generations=3, relock_days=90)[0] is True)
    tb = {**base, "purpose": "test", "test_id": "GA-ZZ-20261101-9001", "kind": "campaign_clone"}
    tik = intent_key({**tb, "generation": 1})
    tlines = [{"event": STRUCT_EVENT, "ts": (now - timedelta(days=30)).isoformat(),
               "detail": {"intent_key": tik, "generation": 1, "kind": "campaign_clone", "campaign_id": "777",
                          "test_id": "GA-ZZ-20261101-9001"}},
              {"event": "TEST_CLOSE", "ts": (now - timedelta(days=5)).isoformat(),
               "detail": {"test_id": "GA-ZZ-20261101-9001", "verdict": "LOSE_VOLUME"}}]
    chk("generation_allowed: test đóng thua (TEST_CLOSE LOSE_VOLUME) → khoá",
        generation_allowed(tlines, tb, now=now, max_generations=3, relock_days=90)[0] is False)
    twin = [tlines[0], {**tlines[1], "detail": {"test_id": "GA-ZZ-20261101-9001", "verdict": "WIN"}}]
    chk("generation_allowed: test thắng không khoá",
        generation_allowed(twin, tb, now=now, max_generations=3, relock_days=90)[0] is True)

    # ---- machine_name / name_intent
    camp_re = re.compile(r"^(\[TEST\] |\[AP\] )[A-Za-z0-9][A-Za-z0-9 _.\-]{0,80}_ap[0-9a-f]{8}$")   # chép §A.5.1
    ag_re = re.compile(r"^[a-z][a-z_]{0,15}_[A-Za-z-]{2,10}_ap[0-9a-f]{8}$")                      # chép §A.5.1
    n1 = machine_name(["M1", "ZZ", "AND", "quiz/glyph?"], "1a2b3c4d")
    chk("machine_name: ký tự lạ → '_', đuôi _ap<intent8>, khớp mẫu tên camp",
        n1 == "[AP] M1_ZZ_AND_quiz_glyph__ap1a2b3c4d" and camp_re.match(n1), n1)
    n2 = machine_name(["M1", "ZZ", "AND", "x" * 300], "1a2b3c4d", prefix="[TEST] ")
    chk("machine_name: cắt thân, giữ đuôi, ≤ 100, khớp mẫu tên camp",
        len(n2) <= 100 and n2.endswith("_ap1a2b3c4d") and n2.startswith("[TEST] ") and camp_re.match(n2), n2)
    n3 = machine_name(["quiz", "zh-Hant"], "1a2b3c4d", prefix="")
    chk("machine_name prefix='' → khớp MACHINE_AD_GROUP_NAME_RE (kể cả zh-Hant)",
        n3 == "quiz_zh-Hant_ap1a2b3c4d" and ag_re.match(n3), n3)
    chk("machine_name: chữ tiếng Việt / emoji → '_'", machine_name(["M1", "luyện thi🎌"], "0f0f0f0f")
        == "[AP] M1_luy_n thi__ap0f0f0f0f")
    chk("machine_name: max_len 200 (Apple) vẫn giữ trần thân 81", len(machine_name(["a" * 300], "1a2b3c4d",
                                                                                 max_len=200)) == 5 + 81 + 11)
    for bad_in in (("x", "1A2B3C4D"), ("x", "123"), ("_", "1a2b3c4d")):
        try:
            machine_name([bad_in[0]], bad_in[1])
            chk(f"machine_name từ chối {bad_in}", False)
        except ValueError:
            chk(f"machine_name từ chối {bad_in}", True)
    chk("name_intent tách intent8", name_intent(n1) == "1a2b3c4d" and name_intent("Camp người tạo") is None)

    # ---- scan_forbidden (khoá xoá dựng bằng ghép chuỗi; tên loại operation ghép với hậu tố)
    O = _op
    C, RM, MO = "create", "rem" + "ove", "mutate" + "Operations"
    cu = "customers/1234567890"
    wl = {O("campaignBudget"): (C,), O("campaign"): (C,), O("campaignCriterion"): (C,), O("adGroup"): (C,),
          O("adGroupAd"): (C,)}
    st = ("REM" + "OVED",)

    def clone() -> dict:
        return {MO: [
            {O("campaignBudget"): {C: {"resourceName": cu + "/campaignBudgets/-1", "amountMicros": 1,
                                       "explicitlyShared": False}}},
            {O("campaign"): {C: {"resourceName": cu + "/campaigns/-2", "campaignBudget": cu + "/campaignBudgets/-1",
                                 "status": "PAUSED"}}},
            {O("campaignCriterion"): {C: {"campaign": cu + "/campaigns/-2", "negative": False,
                                          "location": {"geoTargetConstant": "geoTargetConstants/1"}}}},
            {O("adGroup"): {C: {"resourceName": cu + "/adGroups/-3", "campaign": cu + "/campaigns/-2",
                                "status": "ENABLED", "name": "quiz_vi_ap1a2b3c4d"}}},
            {O("adGroupAd"): {C: {"adGroup": cu + "/adGroups/-3", "status": "ENABLED", "ad": {"appAd": {
                "headlines": [{"text": "Remove ads, learn fast"}, {"text": RM}],
                "descriptions": [{"text": "Removed nothing"}]}}}}}],
            "partialFailure": False, "validateOnly": True}

    def scan(p: Any, **kw: Any) -> list:
        return scan_forbidden(p, op_keys=(RM,), status_values=st, op_whitelist=wl, temp_parent_only=True, **kw)

    chk("scan_forbidden: payload nhân bản hợp lệ → rỗng (chữ 'remove' trong headline không bị báo nhầm)",
        scan(clone()) == [], scan(clone()))
    p = clone()
    p[MO][4][O("adGroupAd")][C]["ad"]["appAd"]["x"] = [{"y": {RM: {"z": 1}}}]
    chk("scan_forbidden bắt khoá xoá lồng sâu", "REMOVE_KEY" in violation_codes(scan(p)), scan(p))
    p = clone()
    p[MO].append({O("campaign"): {RM: cu + "/campaigns/55"}})
    v = scan(p)
    chk("scan_forbidden: operation xoá → REMOVE_KEY + ngoài tập cho phép",
        {"REMOVE_KEY", "OP_NOT_WHITELISTED"} <= violation_codes(v), v)
    p = clone()
    p[MO][1][O("campaign")][C]["x"] = ["ENABLED", "REM" + "OVED"]
    chk("scan_forbidden bắt trạng thái xoá trong list", "REMOVED_STATUS" in violation_codes(scan(p)))
    chk("scan_forbidden bắt khoá body cấm (deleted) bất kể giá trị",
        violation_codes(scan_forbidden({"status": "PAUSED", "dele" + "ted": False}, op_keys=(), status_values=(),
                                       body_keys=("dele" + "ted",))) == {"BODY_KEY"})
    p = clone()
    p[MO].append({O("customerAsset"): {C: {"asset": "x"}}})
    chk("scan_forbidden: operation ngoài danh sách trắng", "OP_NOT_WHITELISTED" in violation_codes(scan(p)))
    p = clone()
    p[MO].append({"foo": {C: {}}})
    chk("scan_forbidden: phần tử operation có khoá lạ", "OP_NOT_WHITELISTED" in violation_codes(scan(p)))
    p = clone()
    p[MO][4][O("adGroupAd")][C]["adGroup"] = cu + "/adGroups/888"
    chk("OP_SCOPE: ad trỏ ad group thật", "OP_SCOPE" in violation_codes(scan(p)), scan(p))
    p = clone()
    p[MO][2][O("campaignCriterion")][C]["campaign"] = cu + "/campaigns/501"
    chk("OP_SCOPE: criterion trỏ camp thật", "OP_SCOPE" in violation_codes(scan(p)))
    p = clone()
    p[MO][2][O("campaignCriterion")][C]["negative"] = True
    chk("OP_SCOPE: criterion negative = true", "OP_SCOPE" in violation_codes(scan(p)))
    p = clone()
    p[MO][1][O("campaign")][C]["campaignBudget"] = cu + "/campaignBudgets/42"
    chk("OP_SCOPE: camp mới trỏ ngân sách thật (dùng chung)", "OP_SCOPE" in violation_codes(scan(p)))
    p = clone()
    p[MO][1], p[MO][3] = p[MO][3], p[MO][1]
    chk("OP_SCOPE: cha tạm tạo SAU con", "OP_SCOPE" in violation_codes(scan(p)))
    p = clone()
    p[MO][3][O("adGroup")][C]["resourceName"] = cu + "/adGroups/77"
    chk("OP_SCOPE: thực thể tạo mang id thật", "OP_SCOPE" in violation_codes(scan(p)))
    p = clone()
    p["partialFailure"] = True
    chk("scan_forbidden: partialFailure true", "PARTIAL_FAILURE" in violation_codes(scan(p)))
    agc = {MO: [
        {O("adGroup"): {C: {"resourceName": cu + "/adGroups/-1", "campaign": cu + "/campaigns/501",
                            "status": "PAUSED"}}},
        {O("adGroupAd"): {C: {"adGroup": cu + "/adGroups/-1", "status": "ENABLED"}}}], "partialFailure": False}
    chk("OP_SCOPE: tạo ad group trong camp chứa = cha thật được phép (real_parents)",
        scan(agc, real_parents={O("adGroup"): [cu + "/campaigns/501"]}) == []
        and "OP_SCOPE" in violation_codes(scan(agc))
        and "OP_SCOPE" in violation_codes(scan(agc, real_parents={O("adGroup"): [cu + "/campaigns/502"]})))
    chk("scan_forbidden không bật OP_SCOPE / danh sách trắng khi không yêu cầu",
        scan_forbidden(agc, op_keys=(RM,), status_values=st) == [])

    # ---- registry / count_created / rollback_target
    clone_rec = {"event": STRUCT_EVENT, "ts": (now - timedelta(hours=2)).isoformat(), "detail": {
        **created(1, now, "x")["detail"], "kind": "campaign_clone", "campaign_id": "777", "ad_group_ids": ["71", "72"],
        "ad_ids": ["a71", "a72"], "source_campaign_id": "501", "daily_budget": 498000.0,
        "name": "[AP] M1_ZZ_AND_quiz_ap" + k1[:8]}}
    agrec = created(1, now - timedelta(days=3), "9001")
    lines = [clone_rec, agrec, created(2, now - timedelta(days=20), "9002"), {"event": "EXECUTED", "ts": now.isoformat()}]
    reg = registry(lines)
    chk("registry: camp nhân bản + ad group của máy; camp chứa của lệnh tạo ad group KHÔNG vào sổ",
        reg.get("777", {}).get("kind") == "campaign_clone" and reg.get("71") is reg.get("777") and "9001" in reg
        and "501" not in reg, sorted(reg))
    w = lambda d: dict(since=now - timedelta(days=d), until=now)  # noqa: E731
    chk("count_created camp 1d / 7d / 30d", (count_created(lines, kind="campaign", **w(1)),
                                            count_created(lines, kind="campaign", **w(7)),
                                            count_created(lines, kind="campaign", **w(30))) == (1, 1, 1))
    chk("count_created ad group 1d / 7d / 30d (gồm ad group trong camp nhân bản)",
        (count_created(lines, kind="ad_group", **w(1)), count_created(lines, kind="ad_group", **w(7)),
         count_created(lines, kind="ad_group", **w(30))) == (2, 3, 4))
    nots = [{"event": STRUCT_EVENT, "detail": {"kind": "campaign_clone", "campaign_id": "9"}}]
    chk("count_created: dòng không đọc được thời điểm vẫn đếm", count_created(nots, kind="campaign", **w(1)) == 1)
    chk("rollback_target: nhân bản → camp; tạo ad group → ad group (kèm camp chứa)",
        rollback_target(clone_rec["detail"]) == {"kind": "campaign", "id": "777"}
        and rollback_target(agrec["detail"]) == {"kind": "ad_group", "id": "9001", "campaign_id": "501"})
    try:
        rollback_target({"kind": "keyword_create", "keyword_ids": ["1", "2"]})
        chk("rollback_target: loại không có thực thể đỉnh → ValueError", False)
    except ValueError:
        chk("rollback_target: loại không có thực thể đỉnh → ValueError", True)

    # ---- test_commitment
    td = now.date()
    tests = [
        {"id": "C1", "kind": "campaign", "daily_budget": 100.0, "start": (td - timedelta(days=10)).isoformat(),
         "end_date": (td + timedelta(days=11)).isoformat(), "closed_on": None},                     # mở
        {"id": "C2", "kind": "campaign", "daily_budget": 100.0, "start": td - timedelta(days=40),
         "end_date": td + timedelta(days=5), "closed_on": td - timedelta(days=20)},                 # đóng 20 ngày
        {"id": "C3", "kind": "campaign", "daily_budget": 100.0, "start": td - timedelta(days=80),
         "end_date": td - timedelta(days=40), "closed_on": None},                                   # đóng 40 ngày
        {"id": "G1", "kind": "ad_group", "test_budget_total": 5000.0, "start": td - timedelta(days=5),
         "end_date": td + timedelta(days=16), "closed_on": None}]                                   # ad group mở
    tc = test_commitment(tests, now=now, spent={"C1": None, "C2": 950.0, "C3": 3000.0, "G1": 1200.0})
    chk("test_commitment: mở (chi None → ngân sách × ngày chạy + ngày còn lại) + đóng 20 ngày + bỏ đóng 40 ngày "
        "+ ad group dùng test_budget_total", tc == 100 * 10 + 100 * 11 + 950 + 5000, tc)
    tc2 = test_commitment(tests[1:2], now=now, spent={})
    chk("test_commitment: test đóng không đọc được chi → ngân sách × số ngày đã chạy (gồm ngày dừng)",
        tc2 == 100 * 21, tc2)
    chk("test_commitment: ad group chi vượt dự trù → tính chi thật",
        test_commitment(tests[3:], now=now, spent={"G1": 6100.0}) == 6100.0)
    # money F2: camp test mở 14 ngày ở 100 / ngày rồi bị hạ còn 50, còn 7 ngày; không đọc được chi → phần đã chạy
    # theo mức LỚN NHẤT từng đặt (100 × 14), phần còn lại theo mức hiện tại (50 × 7)
    cut = {"id": "C5", "kind": "campaign", "daily_budget": 50.0, "daily_budget_max": 100.0,
           "start": td - timedelta(days=14), "end_date": td + timedelta(days=7), "closed_on": None}
    tc_cut = test_commitment([cut], now=now, spent={})
    chk("test_commitment (money F2): camp test bị hạ giữa kỳ, không đọc được chi → đã chạy × ngân sách LỚN NHẤT",
        tc_cut == 100 * 14 + 50 * 7, tc_cut)
    chk("test_commitment (money F2): đọc được chi live → dùng chi thật, không dùng daily_budget_max",
        test_commitment([cut], now=now, spent={"C5": 900.0}) == 900 + 50 * 7)
    try:
        test_commitment([{"id": "C9", "kind": "campaign", "start": td, "end_date": td}], now=now, spent={})
        chk("test_commitment: thiếu daily_budget → ValueError", False)
    except ValueError:
        chk("test_commitment: thiếu daily_budget → ValueError", True)

    # ---- budget_floor28
    befs = [(now - timedelta(days=30), 50.0), (now - timedelta(days=20), 80.0), (now - timedelta(days=2), 120.0)]
    chk("budget_floor28 = min(before trong 28 ngày, live)", budget_floor28(befs, 130.0, now=now) == 80.0
        and budget_floor28([], 130.0, now=now) == 130.0 and budget_floor28(befs[2:], 100.0, now=now) == 100.0)
    for bad_b in ([(now, None)], [("hỏng", 10.0)], [(now, 0)]):
        try:
            budget_floor28(bad_b, 100.0, now=now)
            chk(f"budget_floor28 đọc lỗi → ValueError {bad_b}", False)
        except ValueError:
            chk(f"budget_floor28 đọc lỗi → ValueError {bad_b}", True)

    # ---- struct_permit_message
    sp = spec_sha256({"b": 1, "a": "chữ"})
    m1 = struct_permit_message(product="zz", customer_id="123-456-7890", campaign_id="777", field="campaign_clone",
                               spec_sha256=sp, intent_key=k1, action_id="GA-ZZ-20261112-01")
    m2 = struct_permit_message(product="ZZ", customer_id="1234567890", campaign_id=" 777", field="campaign_clone",
                               spec_sha256=sp.upper(), intent_key=k1, action_id="GA-ZZ-20261112-01")
    chk("struct_permit_message: bytes, chuẩn tắc (hoa/thường, gạch ngang tài khoản)",
        isinstance(m1, bytes) and m1 == m2 and json.loads(m1)["spec_sha256"] == sp)
    chk("struct_permit_message: đổi spec / ý định → khác", m1 != struct_permit_message(
        product="ZZ", customer_id="1234567890", campaign_id="777", field="campaign_clone",
        spec_sha256=spec_sha256({"b": 2}), intent_key=k1, action_id="GA-ZZ-20261112-01"))
    try:
        struct_permit_message(product="ZZ", customer_id="1", campaign_id="7", field="x", spec_sha256="ab",
                              intent_key=k1, action_id=None)
        chk("struct_permit_message: băm sai → ValueError", False)
    except ValueError:
        chk("struct_permit_message: băm sai → ValueError", True)
    chk("spec_sha256 không phụ thuộc thứ tự khoá", spec_sha256({"a": 1, "b": [1, 2]}) == spec_sha256({"b": [1, 2],
                                                                                                    "a": 1}))

    # ---- validate_struct_record
    good = dict(agrec["detail"])
    chk("validate_struct_record: bản ghi đủ → rỗng", validate_struct_record(good) == [], validate_struct_record(good))
    chk("validate_struct_record: bản ghi nhân bản đủ → rỗng", validate_struct_record(clone_rec["detail"]) == [],
        validate_struct_record(clone_rec["detail"]))
    miss = {k: v for k, v in good.items() if k != "tree_sha256"}
    chk("validate_struct_record: thiếu trường trong detail → lỗi",
        any("tree_sha256" in e for e in validate_struct_record(miss)))
    chk("validate_struct_record: tên không mang _ap<intent8> → lỗi",
        any("_ap" in e for e in validate_struct_record({**good, "name": "quiz_vi_ap00000000"})))
    chk("validate_struct_record: camp test thiếu end_date / thiếu nhãn [TEST] → lỗi",
        len(validate_struct_record({**clone_rec["detail"], "purpose": "test", "test_id": "GA-ZZ-20261112-9001"})) >= 2)
    chk("validate_struct_record: kind / purpose lạ → lỗi",
        len(validate_struct_record({**good, "kind": "delete_all", "purpose": "x"})) >= 2)
    print(f"structops selftest: {ok}/{ok + bad} ĐẠT" if not bad else f"structops selftest: {ok}/{ok + bad} — ĐỎ")
    return 0 if not bad else 1


def main(argv: Optional[list[str]] = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args == ["--selftest"]:
        return selftest()
    print("dùng: python scripts/autopilot_core/structops.py --selftest  (module hàm thuần, writer / engine nạp trực tiếp)")
    return 2


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    sys.exit(main())
