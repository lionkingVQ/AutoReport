"""fakes — gốc repo GIẢ cho selftest (sản phẩm ZZ + app anh em YY cùng org giả). Không chạm repo thật.

Dựng chỉ bằng FILE KHAI BÁO (projects.json, policy, control, khoá giả) → engine chạy với 0 dòng sửa:
    with fakes.fake_root() as fr:            # CLAUDE_PROJECT_DIR → fr.root, xoá cache registry/product
        ...
Phần dữ liệu CSV giả: fake_data.py (make_scenario). Client ASA giả: fake_client.py (FakeAsaClient).
Thị trường giả M1/M2, mã/ID giả — không trùng sản phẩm thật nào."""
from __future__ import annotations

import contextlib
import json
import os
import shutil
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterator, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402

REAL_ROOT = _SCRIPTS.parent
FAKE_CODE = "ZZ"
FAKE_SIBLING = "YY"
FAKE_ORG = "900001"
FAKE_ADAM = "900000001"
FAKE_SIBLING_ADAM = "900000002"
FAKE_DOMAIN = "example.test"
FAKE_MAILBOX = f"bot@{FAKE_DOMAIN}"
FAKE_TZ = "UTC"
MARKETS = ("M1", "M2")
FAKE_SECRET_KEYS = {name: (f"fake-{name}-key-".encode() * 4)[:32] for name in M.SECRET_KEY_NAMES}


def sample_projects() -> dict[str, Any]:
    return {
        "_doc": "registry GIẢ cho selftest ASA Autopilot",
        "focus_project": FAKE_CODE,
        "default_project": FAKE_CODE,
        "strict_product_scope": True,
        "env_overrides": {"project": "PROJECT_CODE"},
        "projects": {
            FAKE_CODE: {"name": "Synthetic ZZ", "active": True, "tier": "test", "asa_adam_id": FAKE_ADAM,
                        "asa_org_id": FAKE_ORG, "asa_autopilot": True, "asa_autopilot_mailbox": FAKE_MAILBOX,
                        "brand_tokens": ["zzapp"], "markets": list(MARKETS), "taxonomy": {"language": "xx"}},
            FAKE_SIBLING: {"name": "Synthetic YY", "active": True, "tier": "test", "asa_adam_id": FAKE_SIBLING_ADAM,
                           "asa_org_id": FAKE_ORG, "brand_tokens": ["yyapp"], "markets": ["M1"],
                           "taxonomy": {"language": "xx"}},
        },
    }


def sample_control(code: str = FAKE_CODE, *, kpi: float = 2.0, budget: float = 3000.0) -> dict[str, Any]:
    return {
        "product": code, "network": "asa", "status": "DRAFT", "currency": "USD", "org_timezone": FAKE_TZ,
        "org_timezone_evidence": {"timezone": FAKE_TZ, "source": "GET /acls giả (selftest)", "checked_at": "2026-01-01"},
        "kpi_cpi": kpi, "kpi_cpi_by_market": {}, "install_metric": "installs",
        "budget_month": {"default": budget},
        "scope": {"campaign_ids": [], "exclude_campaign_ids": [], "markets": list(MARKETS)},
        "new_campaign_markets": list(MARKETS),
        "hold": [],
        "approvers": {"leader": ["ZzLead"], "owner": ["ZzOwner"]},
        "report_recipients": ["ZzLead"],
        "notes": "control GIẢ cho selftest",
    }


def sample_approvers() -> dict[str, Any]:
    return {"allowed_domains": [FAKE_DOMAIN],
            "approvers": {"ZzLead": {"emails": [f"lead@{FAKE_DOMAIN}"], "tier": "LEADER", "products": [FAKE_CODE]},
                          "ZzOwner": {"emails": [f"owner@{FAKE_DOMAIN}"], "tier": "OWNER", "products": ["ALL"]}}}


def sample_asa_portfolio() -> dict[str, Any]:
    """Alias brand theo khuôn config/asa_portfolio.json (regex)."""
    return {"owner_brand_aliases": {FAKE_CODE: "zzapp"}, "sibling_brand_aliases": {FAKE_SIBLING: "yyapp"},
            "rival_brand_terms": "rivalco"}


CORE_TERM = "xx dictionary"            # keyword cốt lõi GIẢ của ZZ (khớp `contains`)
CORE_FORBIDDEN = "forbidxx"            # chữ cấm GIẢ (asa_harvest)


def sample_core(code: str = FAKE_CODE, **over: Any) -> dict[str, Any]:
    """product_core.json GIẢ (schema autopilot_core.product_core): bảo vệ '<CORE_TERM>' ở M1/M2, chủ đề 'dictionary'."""
    core = {
        "product": code, "schema_version": 1, "status": "DRAFT", "_sources": ["selftest ASA (fakes.py)"],
        "protected_keywords": [
            {"id": "core-xx-dict", "pattern": CORE_TERM, "match": "contains", "markets": list(MARKETS),
             "theme": "dictionary", "never": ["pause", "negative", "campaign_pause", "adgroup_pause"],
             "min_enabled_per_market": 1, "bid_floor": {"x_cpt28": 1.0, "min_usd": None},
             "max_spend_share_cell": 0.35, "escalate_cpi_x_kpi": 2.0}],
        "core_themes": [{"name": "dictionary", "terms": {"en": ["dictionary"]},
                         "uac": {"min_text_assets": {"HEADLINE": 1, "DESCRIPTION": 1}, "per": "campaign"},
                         "asa": {"min_enabled_keywords_per_market": 1}}],
        "forbidden_terms": [{"pattern": CORE_FORBIDDEN, "scope": ["asa_harvest", "uac_text"],
                             "why": "chữ cấm giả (selftest)"}],
    }
    core.update(over)
    return core


def core_path(code: str = FAKE_CODE, root: Optional[Path] = None) -> Path:
    base = Path(root) if root else REAL_ROOT
    return base / "products" / code / "product-info" / M.CONTROL_SUBDIR / "product_core.json"


def core_obj(core: Optional[dict] = None, code: str = FAKE_CODE) -> Any:
    """ProductCore dựng TRONG BỘ NHỚ (cho selftest tự dựng Bundle) — cùng portfolio giả của fake root."""
    from autopilot_core import product_core as PC
    return PC.ProductCore(core or sample_core(code), sample_asa_portfolio(), code)


def sample_paid_ads_engines() -> dict[str, Any]:
    # cùng thứ tự với config/paid_ads_engines.json: cụm "advantage" đứng TRƯỚC "categor" (SPEC v3 §A.6.3)
    return {"campaign_taxonomy": {"_default": [["Brand", "brand"], ["Competitor", "compet"], ["Advantage", "advantage"],
                                               ["Category", "categor"], ["Discovery", "disco"], ["Search", "search"]]},
            FAKE_CODE: {"asa": {"currency": "USD", "min_spend_abs": 40}}}


def sample_control_v2(code: str = FAKE_CODE, *, campaigns: Optional[list] = None,
                      structure: Optional[dict] = None, **over: Any) -> dict[str, Any]:
    """Control v2 GIẢ (SPEC v3 §C.3): control mẫu + `campaigns[]` khai loại + khối `structure` (M1 opt-in đủ cờ, M2
    chỉ allow_create false). Truyền campaigns / structure để thay; khoá khác ghi đè trực tiếp."""
    c = sample_control(code)
    c["campaigns"] = campaigns if campaigns is not None else [
        {"campaign_id": "1002", "type": "CATEGORY", "market": "M1", "mixed": True, "note": "khai giả (selftest)",
         "ad_groups": [{"ad_group_id": "10021", "type_override": "ADVANTAGE", "key_content": "dictionary"}]},
        {"campaign_id": "2002", "type": "COMPETITOR", "market": "M2"}]
    c["type_inference"] = "declared_then_name"
    c["structure"] = structure if structure is not None else {
        "markets": {"M1": {"allow_create": True, "allow_split": True, "allow_cross_negative": True},
                    "M2": {"allow_create": False}},
        "template_default": {"BRAND": "required", "COMPETITOR": "optional", "CATEGORY": "required",
                             "ADVANTAGE": "required", "DISCOVERY": "required"},
        "template_by_market": {"M2": {"COMPETITOR": "required"}},
        "competitor_markets": "auto", "allow_test": True, "rebuild_after_human_pause": False}
    c.update(over)
    return c


def struct_created(*, campaign_id: str, ctype: str = "CATEGORY", market: str = "M1", purpose: str = "template",
                   kind: str = "campaign_create", test_id: Optional[str] = None, key_content: tuple = (),
                   ad_group_ids: tuple = (), keyword_ids: tuple = (), daily_budget: Optional[float] = 10.0,
                   end_date: Optional[str] = None, generation: int = 1, action_id: str = "AS-ZZ-20261111-01",
                   code: str = FAKE_CODE, adam_id: str = FAKE_ADAM, org_id: str = FAKE_ORG,
                   created_status: str = "PAUSED") -> dict[str, Any]:
    """Trường của một dòng STRUCT_CREATED ASA (đủ structops.STRUCT_CREATED_FIELDS, dạng phẳng như sổ ASA) — tên và
    intent_key dựng bằng chính lõi structops (tên camp máy tạo: [TEST] <MKT>_<MÃ>_<TYPE>[_<kc>]_ap<intent8>).
    Dùng: ledger.entry("STRUCT_CREATED", product=code, **struct_created(...))."""
    from autopilot_core import structops as SO
    ik = SO.intent_key({"product": code, "network": "ASA", "kind": kind, "parent": None, "purpose": purpose,
                        "key_content": list(key_content), "language": None, "market": market, "test_id": test_id,
                        "generation": generation})
    parts = [market, code, ctype] + ([key_content[0]] if len(key_content) == 1 else [])
    name = SO.machine_name(parts, ik[:8], prefix="[TEST] " if purpose == "test" else "")
    cell = f"{market}|{M.DECLARED_CTYPE[ctype].value}"
    return {"action_id": action_id, "intent_key": ik, "network": "ASA", "kind": kind, "account": org_id,
            "campaign_id": str(campaign_id), "ad_group_ids": [str(x) for x in ad_group_ids], "ad_ids": [],
            "keyword_ids": [str(x) for x in keyword_ids], "resource_names": [], "source_campaign_id": None,
            "cell": cell, "purpose": purpose, "test_id": test_id, "key_content": list(key_content), "language": None,
            "name": name, "created_status": created_status, "daily_budget": daily_budget, "end_date": end_date,
            "app_id": str(adam_id), "tree_sha256": None, "generation": generation,
            "allowed_levers": ["status", "daily_budget"] + (["end_time"] if purpose == "test" else [])}


def sample_seasonal() -> dict[str, Any]:
    return {"_doc": "lịch GIẢ", "version": "fake", "markets": {
        "M2": [{"loai_moc": "tuyen_sinh", "ten_moc": "Kỳ thi giả M2", "ngay_bat_dau": "2026-12-20",
                "ngay_ket_thuc": "2026-12-20", "trang_thai": "đã công bố", "nguon_url": "", "cau_nguyen_van": ""}]}}


def sample_core_settings(*, runner_here: bool = True, approval_people: Optional[dict] = None) -> dict[str, Any]:
    """config/autopilot_core.json GIẢ: runner = máy hiện tại (runner_here) hoặc máy khác; `approval_people` tuỳ chọn."""
    from autopilot_core import runner as CR
    me = CR.identity() if runner_here else {"host": "OTHER-HOST", "user": "otheruser"}
    d: dict[str, Any] = {"kill_switch": False, "kill_networks": [],
                         "runner": {"host": str(me.get("host") or ""), "user": str(me.get("user") or ""),
                                    "worktree": "", "secrets_root": ".secrets", "schedule_tz": "UTC"}}
    if approval_people is not None:
        d["approval_people"] = approval_people
    return d


class FakeMailbox:
    """Hộp thư bot GIẢ: thay run.send_mail / tham số `mailer` — ghi lại thư, không gửi gì. `fail` = chuỗi lỗi giả."""

    def __init__(self, fail: Optional[str] = None):
        self.sent: list[dict[str, Any]] = []
        self.fail = fail

    def __call__(self, code: str, msg: Any) -> Optional[str]:
        if self.fail:
            return self.fail
        body = msg.get_body(preferencelist=("plain",)) if hasattr(msg, "get_body") else None
        text = body.get_content() if body is not None else str(msg)
        self.sent.append({"code": code, "subject": str(msg.get("Subject", "")), "to": str(msg.get("To", "")),
                          "cc": str(msg.get("Cc", "") or ""), "text": text})
        return None

    def subjects(self) -> list[str]:
        return [m["subject"] for m in self.sent]


@dataclass
class FakeRoot:
    root: Path

    def product_dir(self, code: str = FAKE_CODE) -> Path:
        return self.root / "products" / code

    def control_path(self, code: str = FAKE_CODE) -> Path:
        return self.product_dir(code) / "product-info" / M.CONTROL_SUBDIR / M.CONTROL_FILE

    def policy_path(self) -> Path:
        return self.root / "config" / M.POLICY_FILE

    def secrets_dir(self) -> Path:
        return self.root.joinpath(*M.SECRETS_SUBDIR)

    def write_json(self, path: Path, data: Any) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        return path

    def write_control(self, data: dict[str, Any], code: str = FAKE_CODE) -> Path:
        return self.write_json(self.control_path(code), data)

    def write_policy(self, data: dict[str, Any]) -> Path:
        return self.write_json(self.policy_path(), data)

    def write_core_settings(self, data: Any) -> Path:
        """config/autopilot_core.json của gốc giả (chuỗi = ghi nguyên văn, để thử file hỏng)."""
        p = self.root / "config" / "autopilot_core.json"
        if isinstance(data, str):
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(data, encoding="utf-8")
            return p
        return self.write_json(p, data)

    def load_policy(self) -> dict[str, Any]:
        return json.loads(self.policy_path().read_text(encoding="utf-8"))


def build_fake_root(base: Optional[Path] = None, *, with_secrets: bool = True,
                    control: Optional[dict[str, Any]] = None) -> FakeRoot:
    root = Path(base) if base else Path(tempfile.mkdtemp(prefix="asa_fake_root_"))
    root.mkdir(parents=True, exist_ok=True)
    cfg = root / "config"
    cfg.mkdir(exist_ok=True)
    for name in ("data_scopes.json", "taxonomy.json"):           # cấu hình KHÔNG theo sản phẩm
        src = REAL_ROOT / "config" / name
        if src.exists():
            shutil.copyfile(src, cfg / name)
    shutil.copyfile(REAL_ROOT / "config" / M.POLICY_FILE, cfg / M.POLICY_FILE)   # policy thật (không riêng sản phẩm)
    fr = FakeRoot(root=root)
    fr.write_json(cfg / "projects.json", sample_projects())
    fr.write_json(cfg / "asa_portfolio.json", sample_asa_portfolio())
    fr.write_json(cfg / "paid_ads_engines.json", sample_paid_ads_engines())
    fr.write_json(cfg / "seasonal_calendar.json", sample_seasonal())
    for code in (FAKE_CODE, FAKE_SIBLING):
        for area in ("Raw Data", "Audited", "Reports", "knowledge-base", "product-info", "Finalized"):
            (root / "products" / code / area).mkdir(parents=True, exist_ok=True)
    for area in ("Audited", "Raw Data", "Reports"):
        (root / "Portfolio" / area).mkdir(parents=True, exist_ok=True)
    fr.write_control(control or sample_control())
    fr.write_json(core_path(FAKE_CODE, root), sample_core())
    pol = fr.load_policy()
    pol["global"]["company_domains"] = [FAKE_DOMAIN]
    # file thật BẬT tự kích hoạt bởi máy giữ khoá (16/11/2026); gốc giả để TẮT — mọi phép thử cũ giữ đường thư KICHHOAT,
    # phép thử tự kích hoạt (selftest_auto_activation) tự bật lại
    pol.setdefault("_default", {}).setdefault("activation", {})["auto_by_holder"] = False
    fr.write_policy(pol)
    if with_secrets:
        sd = fr.secrets_dir()
        sd.mkdir(parents=True, exist_ok=True)
        for name, key in FAKE_SECRET_KEYS.items():
            (sd / f"{name}-hmac.key").write_text(key.hex(), encoding="utf-8")
        fr.write_json(sd / M.APPROVERS_FILE, sample_approvers())
    return fr


def _clear_caches() -> None:
    for mod, fn in (("registry", "_load"), ("product", "_reset_caches")):
        try:
            m = __import__(mod)
            f = getattr(m, fn)
            (f.cache_clear if hasattr(f, "cache_clear") else f)()
        except Exception:
            pass


@contextlib.contextmanager
def activate_root(fr: FakeRoot, *, project_env: Optional[str] = None) -> Iterator[FakeRoot]:
    keys = ("CLAUDE_PROJECT_DIR", "PROJECT_CODE")
    saved = {k: os.environ.get(k) for k in keys}
    saved_argv = list(sys.argv)
    os.environ["CLAUDE_PROJECT_DIR"] = str(fr.root)
    if project_env:
        os.environ["PROJECT_CODE"] = project_env
    else:
        os.environ.pop("PROJECT_CODE", None)
    sys.argv = sys.argv[:1]
    _clear_caches()
    try:
        yield fr
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        sys.argv = saved_argv
        _clear_caches()


@contextlib.contextmanager
def fake_root(base: Optional[Path] = None, *, project_env: Optional[str] = None, **kw: Any) -> Iterator[FakeRoot]:
    tmp = None
    if base is None:
        tmp = Path(tempfile.mkdtemp(prefix="asa_fake_root_"))
        base = tmp
    fr = build_fake_root(base, **kw)
    try:
        with activate_root(fr, project_env=project_env):
            yield fr
    finally:
        if tmp is not None:
            shutil.rmtree(tmp, ignore_errors=True)
