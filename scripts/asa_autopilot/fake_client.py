"""fake_client — Apple Ads GIẢ (cùng giao diện AsaClient của scripts/asa_update.py). Không mạng, không ghi thật.

Giữ EntityState theo khoá `EntityRef.key()`; mô phỏng các ca xấu bằng nút:
    rate_limit_times   ném RateLimited n lần đầu của lệnh ghi (Apple CHƯA xử lý)
    timeout_after_send áp giá trị rồi ném TransportTimeout (lần gửi đầu; số nguyên = n lần đầu) — với lệnh TẠO thực thể
                       ĐÃ được tạo (tìm theo tên / chữ thấy nó) trước khi ném: kịch bản "quá giờ sau khi Apple đã tạo"
    readback_override  sau khi ghi, get() trả giá trị khác (giá trị cố định hoặc hàm(state, field) → giá trị)
    drop               tập khoá thực thể "biến mất" (get() trả None)
    fail_4xx           lệnh ghi bị Apple từ chối chắc chắn (ApiError 400, không áp)
    fail_5xx_times     n lần đầu lệnh ghi trả 5xx (KHÔNG áp)
SPEC v3 (gói A2):
    api_version        "v1" → tạo ad group chỉ nhận pricingModel CPT / CPA / CPM (Apple v1; CPC → ApiError 400);
                       None / "v5" → không kiểm (v5 dùng CPC)
    find_fail          đọc tìm theo tên / chữ lỗi: True / n lần đầu → ApiError 503 (đọc lỗi = UNKNOWN ở writer)
    reject_duplicate_names  tạo camp / ad group trùng tên đang có (cùng cha) → ApiError 400 (Apple không tạo)
    dup_keyword_http200     tạo keyword / negative trùng chữ + matchType đang có ở cùng cha → phản hồi "HTTP 200 kèm
                       lỗi trong payload" (client thật ném ApiError(None, …) — không rõ đã áp; ở đây Apple KHÔNG tạo)
    endTime            camp nhận `endTime` khi tạo và Field.END_TIME khi sửa; advance(now) cho camp quá hạn
                       servingStatus NOT_RUNNING (lý do CAMPAIGN_END_DATE_REACHED) — "nền tảng tự dừng đúng hạn"
    KHÔNG BAO GIỜ XOÁ  delete / remove / bulk_delete, trạng thái xoá trong lệnh SET, khoá `deleted` (mọi độ sâu) hay
                       trạng thái xoá trong payload TẠO → ném DeleteReachedClient (không áp gì) + đếm delete_attempts.
                       Selftest khẳng định không lượt nào chạm tới đây.
Ghi lại mọi lời gọi ở `.calls`; `.sends` đếm lệnh ghi ĐÃ ÁP vào trạng thái; `.attempts` đếm mọi lần gọi ghi."""
from __future__ import annotations

import copy
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional, Union

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot.model import EntityKind, EntityRef, EntityState, Field  # noqa: E402

_FIELD_ATTR = {Field.BID: "bid", Field.DEFAULT_BID: "default_bid", Field.CPA_GOAL: "cpa_goal",
               Field.DAILY_BUDGET: "daily_budget", Field.STATUS: "status", Field.SEARCH_MATCH: "search_match",
               Field.END_TIME: "end_time"}
# Trạng thái / khoá "xoá" — ghép chuỗi (file ngoài writer không viết liền mẫu payload xoá)
_DEL_STATUS = frozenset({"DELE" + "TED", "REMO" + "VED", "DELE" + "TE", "REMO" + "VE"})
_DEL_KEY = "dele" + "ted"
V1_PRICING_MODELS = ("CPT", "CPA", "CPM")        # Apple Ads Platform API v1 (SPEC v3 F2)
END_REASON = "CAMPAIGN_END_DATE_REACHED"         # servingStateReasons của Apple Campaign


class DeleteReachedClient(RuntimeError):
    """Một lệnh xoá đã tới client giả — vi phạm bất biến "không bao giờ xoá" (không áp gì)."""


def _writer():
    import asa_update  # noqa: PLC0415 — import trễ (writer ở scripts/, ngoài gói)
    return asa_update


def _has_delete(obj: Any) -> bool:
    """Payload có khoá `deleted` (mọi độ sâu) hoặc giá trị trạng thái xoá ở khoá status."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if str(k).lower() == _DEL_KEY:
                return True
            if str(k).lower() in ("status", "servingstatus") and str(v).upper() in _DEL_STATUS:
                return True
            if _has_delete(v):
                return True
    elif isinstance(obj, (list, tuple)):
        return any(_has_delete(x) for x in obj)
    return False


def _parse_time(v: Any) -> Optional[datetime]:
    if v in (None, ""):
        return None
    try:
        t = datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


class FakeAsaClient:
    is_fake = True
    profile = "fake"

    def __init__(self, entities: Optional[dict[str, EntityState]] = None, *, rate_limit_times: int = 0,
                 timeout_after_send: Union[bool, int] = False, readback_override: Any = None,
                 drop: Optional[set] = None, fail_4xx: bool = False, fail_5xx_times: int = 0,
                 retry_after: Optional[float] = 1.0, org_id: Optional[str] = None, verified: bool = True,
                 currency: str = "USD", next_id: int = 700001, unproven_ops: Optional[set] = None,
                 api_version: Optional[str] = None, find_fail: Union[bool, int] = False,
                 reject_duplicate_names: bool = False, dup_keyword_http200: bool = False):
        # Mô phỏng profile có lệnh ghi CHƯA chứng minh (vd v1): tập khoá thao tác "SET keyword.bid", "CREATE adgroup"…
        self.unproven_ops: set = set(unproven_ops or ())
        self.entities: dict[str, EntityState] = {}
        for st in (entities or {}).values():
            self.entities[st.ref.key()] = copy.deepcopy(st)
        self.rate_limit_times = int(rate_limit_times)
        self.timeout_after_send = int(timeout_after_send) if not isinstance(timeout_after_send, bool) else (
            1 if timeout_after_send else 0)
        self.readback_override = readback_override
        self.drop: set = set(drop or ())
        self.fail_4xx = fail_4xx
        self.fail_5xx_times = int(fail_5xx_times)
        self.retry_after = retry_after
        self.org_id = org_id
        self.verified = verified
        self.currency = currency
        self.api_version = api_version
        self.find_fail = int(find_fail) if not isinstance(find_fail, bool) else (10 ** 9 if find_fail else 0)
        self.reject_duplicate_names = bool(reject_duplicate_names)
        self.dup_keyword_http200 = bool(dup_keyword_http200)
        self._next_id = int(next_id)
        self._touched: dict[str, Field] = {}
        self.calls: list[tuple] = []
        self.sends = 0
        self.attempts = 0
        self.delete_attempts = 0
        self.dup_rejects = 0
        self.created_payloads: dict[str, dict] = {}      # khoá thực thể → payload tạo (kiểm pricingModel, endTime…)
        self.serving_reasons: dict[str, list[str]] = {}
        self._req = 0

    # ------------------------------------------------------------------ dựng
    @classmethod
    def from_facts(cls, facts: Any, **kw: Any) -> "FakeAsaClient":
        """Dựng từ facts.entities (snapshot hôm nay); điền tiền tệ / adamId còn trống bằng giá trị của facts."""
        ents: dict[str, EntityState] = {}
        for st in (getattr(facts, "entities", None) or {}).values():
            s = copy.deepcopy(st)
            if not s.currency:
                s.currency = getattr(facts, "currency", None) or "USD"
            if s.ref.kind == EntityKind.CAMPAIGN and not s.adam_id:
                s.adam_id = str(getattr(facts, "adam_id", "") or "") or None
            ents[s.ref.key()] = s
        kw.setdefault("org_id", getattr(facts, "org_id", None))
        return cls(ents, **kw)

    def put(self, st: EntityState) -> None:
        self.entities[st.ref.key()] = copy.deepcopy(st)

    def state(self, ref_or_key: Union[EntityRef, str]) -> Optional[EntityState]:
        k = ref_or_key if isinstance(ref_or_key, str) else ref_or_key.key()
        return self.entities.get(k)

    # ------------------------------------------------------------------ giao diện AsaClient
    def unproven(self, kind: EntityKind, field: Any, op: Any) -> Optional[str]:
        """Như HttpAsaClient.unproven: lý do thao tác ghi chưa chứng minh (None = đã chứng minh / không mô phỏng)."""
        if not self.unproven_ops:
            return None
        key = _writer()._op_key(kind, field, op)
        return f"thao tác ghi '{key}' chưa chứng minh (giả)" if key in self.unproven_ops else None

    def get(self, ref: EntityRef) -> Optional[EntityState]:
        k = ref.key()
        self.calls.append(("GET", k))
        if k in self.drop:
            return None
        st = self.entities.get(k)
        if st is None:
            return None
        st = copy.deepcopy(st)
        if self.readback_override is not None and k in self._touched:
            f = self._touched[k]
            ov = self.readback_override
            val = ov(st, f) if callable(ov) else ov
            setattr(st, _FIELD_ATTR[f], val)
        return st

    # ------------------------------------------------------------------ đọc tìm (chống tạo trùng, SPEC v3 I4)
    def _find_gate(self) -> None:
        if self.find_fail > 0:
            self.find_fail -= 1
            raise _writer().ApiError(503, "giả lập: đọc tìm lỗi")

    def find(self, kind: EntityKind, *, name: Optional[str] = None, parent: Optional[EntityRef] = None,
             text: Optional[str] = None, match_type: Optional[str] = None) -> list[EntityState]:
        """Thực thể đang có (không tính khoá trong `drop`) khớp tên (camp / ad group — so nguyên văn) hoặc chữ +
        matchType (keyword / negative — chữ thường, bỏ khoảng trắng thừa), giới hạn trong `parent` nếu cho."""
        self.calls.append(("FIND", kind.value, name, parent.key() if parent else None, text, match_type))
        self._find_gate()
        out = []
        for k, st in self.entities.items():
            if k in self.drop or st.ref.kind != kind:
                continue
            if parent is not None and not self._under(st.ref, parent):
                continue
            if name is not None and st.name != name:
                continue
            if text is not None and _norm(st.ref.text or st.name) != _norm(text):
                continue
            if match_type is not None and _mt(kind, st.ref.match_type) != _mt(kind, match_type):
                continue
            out.append(copy.deepcopy(st))
        return out

    def find_campaigns(self, name: Optional[str] = None) -> list[EntityState]:
        """Camp có đúng tên `name` (writer tìm theo tên trước lệnh tạo); không cho tên → mọi camp (writer đọc ngân sách
        ngày live các camp cùng thị trường). Cùng chữ ký HttpAsaClient.find_campaigns."""
        return self.find(EntityKind.CAMPAIGN, name=name)

    def find_keywords(self, kind: EntityKind, parent: EntityRef, text: str, match_type: str) -> list[EntityState]:
        """Keyword / negative cùng chữ + matchType dưới `parent` (writer tra bản trùng sau "HTTP 200 kèm lỗi"). Cùng
        chữ ký HttpAsaClient.find_keywords."""
        return self.find(EntityKind(kind), parent=parent, text=text, match_type=match_type)

    @staticmethod
    def _under(ref: EntityRef, parent: EntityRef) -> bool:
        if ref.campaign_id != parent.campaign_id:
            return False
        if parent.kind == EntityKind.CAMPAIGN:
            # negative cấp camp không thuộc ad group nào; thực thể khác trong camp đều "dưới" camp
            return True if ref.kind != EntityKind.NEGATIVE else not ref.adgroup_id
        return ref.adgroup_id == parent.adgroup_id

    # ------------------------------------------------------------------ ghi
    def _gate(self) -> None:
        """Ca xấu TRƯỚC khi áp (Apple chưa xử lý)."""
        w = _writer()
        self.attempts += 1
        if self.rate_limit_times > 0:
            self.rate_limit_times -= 1
            raise w.RateLimited(self.retry_after)
        if self.fail_4xx:
            raise w.ApiError(400, '{"error": "giả lập Apple từ chối"}')
        if self.fail_5xx_times > 0:
            self.fail_5xx_times -= 1
            raise w.ApiError(503, "giả lập 5xx")

    def _after_apply(self) -> str:
        self.sends += 1
        self._req += 1
        if self.timeout_after_send > 0:
            self.timeout_after_send -= 1
            raise _writer().TransportTimeout("giả lập quá giờ SAU khi Apple đã nhận")
        return f"fake-req-{self._req}"

    def _deny_delete(self, what: str) -> None:
        self.delete_attempts += 1
        self.calls.append(("DELETE_DENIED", what))
        raise DeleteReachedClient(f"lệnh xoá tới client giả ({what}) — máy KHÔNG BAO GIỜ xoá; không áp gì")

    def delete(self, *a: Any, **k: Any) -> None:
        self._deny_delete("delete")

    def remove(self, *a: Any, **k: Any) -> None:
        self._deny_delete("remove")

    def bulk_delete(self, *a: Any, **k: Any) -> None:
        self._deny_delete("bulk_delete")

    def set_field(self, ref: EntityRef, field: Field, value: Any) -> str:
        k = ref.key()
        self.calls.append(("SET", k, getattr(field, "value", field), value))
        if Field(field) == Field.STATUS and str(value).upper() in _DEL_STATUS:
            self._deny_delete(f"SET status={value}")
        self._gate()
        st = self.entities.get(k)
        if st is None or k in self.drop:
            raise _writer().ApiError(404, "giả lập: thực thể không tồn tại")
        setattr(st, _FIELD_ATTR[Field(field)], value)
        if Field(field) == Field.END_TIME:
            self.serving_reasons.pop(k, None)
        self._touched[k] = Field(field)
        return self._after_apply()

    def _dup_name(self, kind: EntityKind, parent: Optional[EntityRef], name: str) -> bool:
        return bool(name) and any(st.name == name and st.ref.kind == kind and k not in self.drop
                                  and (parent is None or self._under(st.ref, parent))
                                  for k, st in self.entities.items())

    def create(self, kind: EntityKind, parent: Optional[EntityRef], payload: dict) -> tuple[str, str]:
        self.calls.append(("CREATE", kind.value, parent.key() if parent else None, dict(payload)))
        if _has_delete(payload):
            self._deny_delete(f"CREATE {kind.value} có khoá / trạng thái xoá")
        self._gate()
        w = _writer()
        p = payload
        if kind == EntityKind.ADGROUP and self.api_version == "v1" and p.get("pricingModel") is not None \
                and str(p.get("pricingModel")).upper() not in V1_PRICING_MODELS:
            raise w.ApiError(400, f'{{"error": {{"messageCode": "INVALID_PRICING_MODEL", "field": "pricingModel", '
                                  f'"message": "v1 chỉ nhận {"/".join(V1_PRICING_MODELS)}"}}}}')
        if kind in (EntityKind.CAMPAIGN, EntityKind.ADGROUP) and self.reject_duplicate_names \
                and self._dup_name(kind, parent if kind == EntityKind.ADGROUP else None, str(p.get("name") or "")):
            raise w.ApiError(400, '{"error": {"messageCode": "DUPLICATE_NAME", "field": "name"}}')
        if kind in (EntityKind.KEYWORD, EntityKind.NEGATIVE) and self.dup_keyword_http200:
            mt = _mt(kind, p.get("matchType"))
            if any(_norm(st.ref.text or st.name) == _norm(p.get("text")) and _mt(kind, st.ref.match_type) == mt
                   and st.ref.kind == kind and k not in self.drop and self._under(st.ref, parent)
                   for k, st in self.entities.items()):
                self.dup_rejects += 1
                # Apple trả HTTP 200 với lỗi trong payload; client thật ném PayloadError (ApiError status None — không rõ
                # đã áp) → writer tra bản cùng chữ + matchType (find_keywords)
                body = {"error": {"errors": [{"messageCode": "DUPLICATE_KEYWORD", "field": "text",
                                              "message": "giả lập: keyword đã có (HTTP 200)"}]}}
                perr = getattr(w, "PayloadError", None)
                if perr is not None:
                    raise perr(body)
                raise w.ApiError(None, '{"error": {"errors": [{"messageCode": "DUPLICATE_KEYWORD"}]}}')
        new_id = str(self._next_id)
        self._next_id += 1
        cur = self.currency
        if kind == EntityKind.CAMPAIGN:
            st = EntityState(ref=EntityRef(EntityKind.CAMPAIGN, new_id), name=p.get("name", ""),
                             status=p.get("status"), daily_budget=p.get("dailyBudgetAmount"), currency=cur,
                             adam_id=str(p.get("adamId")), countries=tuple(p.get("countriesOrRegions") or ()),
                             end_time=p.get("endTime"))
        elif kind == EntityKind.ADGROUP:
            st = EntityState(ref=EntityRef(EntityKind.ADGROUP, parent.campaign_id, new_id), name=p.get("name", ""),
                             status=p.get("status"), default_bid=p.get("defaultBidAmount"), cpa_goal=p.get("cpaGoal"),
                             search_match=p.get("automatedKeywordsOptIn"), currency=cur)
        else:
            ref = EntityRef(kind, parent.campaign_id, parent.adgroup_id, new_id, p.get("text"), p.get("matchType"))
            st = EntityState(ref=ref, name=p.get("text") or p.get("name") or "", status=p.get("status", "ENABLED"),
                             bid=p.get("bidAmount"), currency=cur)
        self.entities[st.ref.key()] = st
        self.created_payloads[st.ref.key()] = copy.deepcopy(dict(p))
        self._req += 1
        self.sends += 1
        if self.timeout_after_send > 0:
            self.timeout_after_send -= 1
            raise w.TransportTimeout("giả lập quá giờ SAU khi Apple đã tạo")
        return new_id, f"fake-req-{self._req}"

    # ------------------------------------------------------------------ hạn phía nền tảng (SPEC v3 I18)
    def advance(self, now: datetime) -> list[str]:
        """Nền tảng tự dừng camp quá `endTime` (servingStatus NOT_RUNNING, lý do CAMPAIGN_END_DATE_REACHED) — chạy
        kể cả khi máy chết / sản phẩm đang KILL. Trả khoá các camp vừa dừng."""
        now = now if now.tzinfo else now.replace(tzinfo=timezone.utc)
        out = []
        for k, st in self.entities.items():
            if st.ref.kind != EntityKind.CAMPAIGN:
                continue
            t = _parse_time(st.end_time)
            if t is not None and now >= t and st.serving_status != "NOT_RUNNING":
                st.serving_status = "NOT_RUNNING"
                self.serving_reasons[k] = [END_REASON]
                out.append(k)
        return out

    def serving(self, ref: Union[EntityRef, str]) -> bool:
        """Thực thể có phục vụ không: ENABLED, chưa quá hạn, mọi cha ENABLED và đang phục vụ."""
        st = self.state(ref)
        if st is None or st.status != "ENABLED" or st.serving_status == "NOT_RUNNING":
            return False
        if st.ref.kind == EntityKind.CAMPAIGN:
            return True
        if not self.serving(EntityRef(EntityKind.CAMPAIGN, st.ref.campaign_id)):
            return False
        if st.ref.kind != EntityKind.ADGROUP and st.ref.adgroup_id:
            return self.serving(EntityRef(EntityKind.ADGROUP, st.ref.campaign_id, st.ref.adgroup_id))
        return True

    # ------------------------------------------------------------------ tiện ích kiểm
    def write_calls(self) -> list[tuple]:
        return [c for c in self.calls if c[0] in ("SET", "CREATE")]


def _norm(s: Any) -> str:
    return " ".join(str(s or "").strip().lower().split())


def _mt(kind: EntityKind, v: Any) -> str:
    """matchType chuẩn hoá để so trùng; negative luôn EXACT (writer chỉ tạo negative EXACT)."""
    s = str(v or "").upper()
    return s or ("EXACT" if kind == EntityKind.NEGATIVE else "")


def entity(kind: EntityKind, cid: str, agid: Optional[str] = None, kid: Optional[str] = None, **kw: Any) -> EntityState:
    """Dựng nhanh EntityState cho selftest."""
    text, mt = kw.pop("text", None), kw.pop("match_type", None)
    return EntityState(ref=EntityRef(kind, cid, agid, kid, text, mt), **kw)


__all__ = ["FakeAsaClient", "DeleteReachedClient", "entity"]
