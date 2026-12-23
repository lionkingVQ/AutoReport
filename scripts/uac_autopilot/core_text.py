"""core_text — đặc tính cốt lõi theo sản phẩm (product_core, SPEC v2 §A) áp lên CHỮ QUẢNG CÁO của UAC. Chủ: decide.

Lõi dùng chung `autopilot_core.product_core` biết chủ đề cốt lõi (vd một app từ điển: chữ quảng cáo phải nói về
tra từ điển), ngưỡng `core_themes[].uac.min_text_assets` {HEADLINE, DESCRIPTION} và chữ cấm. Module này nối lõi đó
vào engine UAC, KHÔNG chứa mã sản phẩm, thuật ngữ hay ngôn ngữ nào (mọi thứ đọc từ control.product_core lúc chạy):

- `campaign_texts(extra)`        dòng chữ ĐANG CHẠY của camp (facts.load_assets → m.extra["asset_texts"]): chỉ
                                 HEADLINE/DESCRIPTION, đang bật, không bị từ chối — đây là thứ được đếm độ phủ.
- `coverage(control, extra)`     độ phủ chủ đề theo camp + dòng thiếu (D21 + mục báo cáo).
- `split_candidates(...)`        brief R9_ASSET: ứng viên chữ nào ĐƯỢC đề xuất gỡ, ứng viên nào phải GIỮ vì gỡ đi
                                 làm độ phủ chủ đề < tối thiểu (và giảm). Fail-closed: product_core không dùng được
                                 hoặc không đọc được chữ camp → không đề xuất gỡ dòng chữ nào (chỉ THÊM).
- `text_write_check(...)`        GUARD cho lệnh ghi chữ (đường thay chữ, SPEC v2 §E): độ phủ sau thay ≥ tối thiểu
                                 (hoặc tăng), dòng mới không trúng chữ cấm. Đọc lỗi = từ chối (product_core thiếu/hỏng,
                                 danh sách chữ hiện tại thiếu, dòng gỡ không có trong danh sách hiện tại…).

Độ phủ đếm ở cấp CAMP (dữ liệu asset_content không có chiều ad group); chủ đề khai `per: "ad_group"` vẫn đếm ở cấp
camp tới khi có dữ liệu chữ theo ad (bước thay chữ) — ghi rõ trong `coverage()["per_note"]`.
Ngôn ngữ của dòng: `lang=None` = khớp thuật ngữ MỌI ngôn ngữ đã khai (một camp chạy nhiều ngôn ngữ).

SPEC v3 §C.4.1 mục 6.6: mức tối thiểu chủ đề cốt lõi CẤP CAMP chỉ áp cho camp role core. Camp máy tạo purpose test /
thematic và camp của ô role thematic KHÔNG bị ép chữ chủ đề cốt lõi (`core_applies`): `coverage(..., campaign_id=)`
trả độ phủ để báo cáo nhưng không có `gaps` (D21 không bắn), `split_candidates(..., campaign_id=)` không giữ dòng vì
chủ đề cốt lõi. Không truyền `campaign_id` → hành vi v2 (người gọi cũ không đổi).
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import product_core as PC  # noqa: E402 — lõi dùng chung (không import engine)

TEXT_FIELDS = PC.TEXT_FIELDS                 # ("HEADLINE", "DESCRIPTION")
DISAPPROVED = ("DISAPPROVED", "AREA_OF_INTEREST_ONLY_DISAPPROVED")


def _ft(x: Any) -> str:
    return str(x or "").strip().upper()


def _enabled(v: Any) -> bool:
    if v is None or v == "":
        return True
    if isinstance(v, bool):
        return v
    return str(v).strip().lower() not in ("false", "0", "no", "paused", "removed", "disabled")


def core_of(control: Any) -> Any:
    """ProductCore đã kiểm của control (None = thiếu/hỏng → mọi đường gỡ/ghi chữ fail-closed)."""
    return getattr(control, "product_core", None)


def unavailable_reason(control: Any) -> str:
    r = str(getattr(control, "core_reason", "") or "")
    if r:
        return r
    return "" if core_of(control) is not None else "chưa nạp đặc tính cốt lõi sản phẩm (product_core)"


def _val(x: Any) -> str:
    return str(getattr(x, "value", x) or "").strip().lower()


def core_applies(control: Any, campaign_id: Any) -> bool:
    """Mức tối thiểu chủ đề cốt lõi cấp camp có áp cho camp này không (6.6). Camp máy đăng ký purpose test / thematic
    → không; camp của ô role thematic → không; còn lại (kể cả camp không có trong control, ô thiếu role) → có (v2)."""
    if campaign_id is None:
        return True
    camp = (getattr(control, "campaigns", None) or {}).get(str(campaign_id))
    if camp is None:
        return True
    if _val(getattr(camp, "purpose", None)) in ("test", "thematic"):
        return False
    cell = (getattr(control, "cells", None) or {}).get(str(getattr(camp, "cell", "") or ""))
    return _val(getattr(cell, "role", None) or "core") == "core"


def live_entries(extra: Optional[Mapping[str, Any]]) -> Optional[list[dict[str, Any]]]:
    """Dòng chữ của camp đã đọc (đủ trạng thái). None = lượt này không có dữ liệu chữ của camp."""
    rows = (extra or {}).get("asset_texts")
    if rows is None:
        return None
    return [dict(r) for r in rows if isinstance(r, Mapping)]


def _counted(r: Mapping[str, Any]) -> bool:
    return (_ft(r.get("field_type")) in TEXT_FIELDS and _enabled(r.get("enabled"))
            and _ft(r.get("approval_status")) not in DISAPPROVED and bool(str(r.get("text") or "").strip()))


def campaign_texts(extra: Optional[Mapping[str, Any]]) -> Optional[list[tuple[str, str]]]:
    """[(field_type, chữ)] đang chạy của camp — đầu vào đếm độ phủ. None = không có dữ liệu chữ."""
    rows = live_entries(extra)
    if rows is None:
        return None
    return [(_ft(r.get("field_type")), str(r.get("text"))) for r in rows if _counted(r)]


def coverage(control: Any, extra: Optional[Mapping[str, Any]], *, lang: Optional[str] = None,
             campaign_id: Any = None) -> Optional[dict]:
    """{"themes": {chủ đề: {HEADLINE: n, DESCRIPTION: n}}, "min": {chủ đề: {...}}, "gaps": [{theme, field, have,
    min}], "lines": n, "core_exempt": bool} — None khi product_core không dùng được hoặc camp không có dữ liệu chữ.
    `campaign_id` của camp không thuộc role core (6.6) → `gaps` rỗng, `core_exempt` True (vẫn đếm để báo cáo)."""
    core = core_of(control)
    texts = campaign_texts(extra)
    if core is None or texts is None:
        return None
    cov = core.text_coverage(texts, lang)
    per = sorted({th.per for th in core.themes})
    exempt = not core_applies(control, campaign_id)
    return {"themes": cov, "min": {th.name: dict(th.uac_min) for th in core.themes},
            "gaps": [] if exempt else core.text_gaps(texts, lang), "lines": len(texts), "status": core.status,
            "core_exempt": exempt,
            "per_note": ("độ phủ đếm ở cấp camp (dữ liệu chữ chưa có chiều ad group)" if "ad_group" in per else "")}


def theme_terms(control: Any, theme: str, limit: int = 6) -> list[str]:
    """Vài thuật ngữ của chủ đề (đọc từ product_core thô) để brief gợi ý — dữ liệu sản phẩm, không phải mã."""
    core = core_of(control)
    if core is None:
        return []
    for th in (core.raw.get("core_themes") or []):
        if th.get("name") == theme:
            out: list[str] = []
            for k, v in (th.get("terms") or {}).items():
                if str(k).startswith("_"):
                    continue
                for t in v or []:
                    if t not in out:
                        out.append(str(t))
            return out[:limit]
    return []


def split_candidates(control: Any, extra: Optional[Mapping[str, Any]], field_type: str, candidates: Sequence[str],
                     cap: int, *, lang: Optional[str] = None,
                     campaign_id: Any = None) -> tuple[list[str], list[dict[str, Any]]]:
    """(chọn gỡ ≤ cap, giữ lại [{asset_id, why, themes}]) cho một loại asset theo thứ tự ứng viên.

    Ảnh/video: không đụng chủ đề chữ → chọn như cũ. Chữ: gỡ lần lượt trên danh sách đang chạy, ứng viên làm độ phủ
    một chủ đề rơi xuống < tối thiểu (và giảm) thì GIỮ. Asset bị từ chối không nằm trong độ phủ → luôn gỡ được.
    Ứng viên chưa đọc được chữ: gỡ được khi MỌI chủ đề đang đủ tối thiểu chỉ bằng dòng đã đọc (gỡ nó không thể làm
    rơi dưới mức đó); ngược lại GIỮ. product_core không dùng được hoặc không có dữ liệu chữ → GIỮ mọi dòng chữ
    đang chạy (chỉ asset bị từ chối được đề xuất gỡ)."""
    ft = _ft(field_type)
    cands = [str(c) for c in candidates]
    if ft not in TEXT_FIELDS:
        return cands[:max(0, cap)], []
    core = core_of(control)
    rows = live_entries(extra)
    disapproved = {str(x) for x in (extra or {}).get("assets_disapproved") or []}
    if core is None or rows is None:
        # không kiểm được độ phủ → chỉ asset bị từ chối (không chạy, không nằm trong độ phủ) được đề xuất gỡ
        why = ("chưa kiểm được chủ đề cốt lõi (" + unavailable_reason(control) + ")" if core is None
               else "chưa đọc được chữ asset của camp — chưa kiểm được chủ đề cốt lõi")
        pick = [c for c in cands if c in disapproved][:max(0, cap)]
        return pick, [{"asset_id": c, "why": why, "themes": []} for c in cands if c not in pick]
    if not core_applies(control, campaign_id):
        return cands[:max(0, cap)], []          # camp không role core (6.6): không giữ dòng vì chủ đề cốt lõi
    current = [r for r in rows if _counted(r)]
    by_id: dict[str, list[dict[str, Any]]] = {}
    for r in rows:
        by_id.setdefault(str(r.get("asset_id") or ""), []).append(r)
    picked: list[str] = []
    kept: list[dict[str, Any]] = []
    for c in cands:
        if len(picked) >= max(0, cap):
            break
        mine = [r for r in by_id.get(c, []) if _ft(r.get("field_type")) == ft]
        if c in disapproved or (mine and all(_ft(r.get("approval_status")) in DISAPPROVED for r in mine)):
            picked.append(c)
            continue
        texts_now = [(_ft(r.get("field_type")), str(r.get("text"))) for r in current]
        counted_mine = [r for r in mine if _counted(r)]
        if not counted_mine:
            gaps = core.text_gaps(texts_now, lang)
            if any(g["field"] == ft for g in gaps):
                kept.append({"asset_id": c, "why": "chưa đọc được chữ của asset, camp đang thiếu chủ đề cốt lõi",
                             "themes": sorted({g["theme"] for g in gaps if g["field"] == ft})})
                continue
            picked.append(c)
            continue
        idx = next(i for i, r in enumerate(current) if r is counted_mine[0])
        if core.removable_text(texts_now, idx, lang):
            picked.append(c)
            current.pop(idx)
        else:
            kept.append({"asset_id": c, "why": "mang chủ đề cốt lõi — gỡ đi thì camp dưới mức tối thiểu",
                         "themes": core.theme_hits(str(counted_mine[0].get("text")), lang)})
    return picked, kept


def text_write_check(control: Any, *, field_type: str, scope_before: Optional[Sequence[tuple[str, str]]],
                     removed: Sequence[str], added: Sequence[str], lang: Optional[str] = None,
                     require_final: bool = False) -> list[str]:
    """GUARD lệnh ghi chữ (thay dòng HEADLINE/DESCRIPTION). Rỗng = qua. ĐỌC LỖI = TỪ CHỐI.

    `scope_before`: [(field_type, chữ)] đang chạy trong phạm vi đếm độ phủ (camp) TRƯỚC lệnh; `removed`/`added`:
    các dòng của `field_type` bị gỡ / thêm. Kiểm: product_core dùng được (FINAL nếu require_final); loại trường; dòng
    gỡ có thật trong phạm vi; dòng thêm không rỗng; độ phủ chủ đề SAU ≥ tối thiểu hoặc tăng; dòng mới không trúng chữ
    cấm (scope uac_text)."""
    core = core_of(control)
    if core is None:
        return [f"không ghi chữ: {unavailable_reason(control)}"]
    if require_final and not core.is_final:
        return [f"không ghi chữ: product_core đang ở trạng thái {core.status}, cần FINAL (người chốt)"]
    ft = _ft(field_type)
    if ft not in TEXT_FIELDS:
        return [f"không ghi chữ: loại trường {field_type!r} không phải HEADLINE/DESCRIPTION"]
    if scope_before is None:
        return ["không ghi chữ: thiếu danh sách chữ đang chạy của camp — không kiểm được độ phủ chủ đề cốt lõi"]
    before = [(_ft(f), str(t)) for f, t in scope_before]
    after = list(before)
    reasons: list[str] = []
    for t in removed or ():
        key = (ft, PC.norm(t))
        i = next((k for k, (f, x) in enumerate(after) if (f, PC.norm(x)) == key), None)
        if i is None:
            reasons.append(f"dòng gỡ '{t}' không có trong chữ đang chạy của camp")
        else:
            after.pop(i)
    for t in added or ():
        if not str(t or "").strip():
            reasons.append("dòng mới rỗng")
            continue
        after.append((ft, str(t)))
    if reasons:
        return reasons
    return core.text_swap_check(before, after, lang)


def report_rows(control: Any, metrics: Mapping[str, Any], names: Mapping[str, str]) -> list[dict[str, Any]]:
    """Mỗi camp có dữ liệu chữ: độ phủ từng chủ đề × loại so với tối thiểu (mục 'Chủ đề cốt lõi' của báo cáo)."""
    out: list[dict[str, Any]] = []
    for cid in sorted(metrics):
        m = metrics[cid]
        cov = coverage(control, getattr(m, "extra", None) or {}, campaign_id=cid)
        if cov is None:
            continue
        out.append({"campaign_id": cid, "name": names.get(cid, ""), "managed": cid in (control.campaigns or {}),
                    "lines": cov["lines"], "themes": cov["themes"], "min": cov["min"], "gaps": cov["gaps"],
                    "core_exempt": cov["core_exempt"]})
    return out


def doc_block(control: Any, metrics: Mapping[str, Any], names: Mapping[str, str]) -> dict[str, Any]:
    """Khối `product_core` của JSON quyết định (không chứa chữ asset — chỉ số đếm)."""
    core = core_of(control)
    return {"ok": core is not None, "status": getattr(control, "core_status", None),
            "reason": unavailable_reason(control),
            "sha256": getattr(control, "core_sha", None),
            "themes": ([{"name": th.name, "uac_min": dict(th.uac_min), "per": th.per} for th in core.themes]
                       if core is not None else []),
            "forbidden_n": len(core.forbidden) if core is not None else 0,
            "warnings": list(getattr(control, "core_warnings", None) or [])[:5],
            "campaigns": report_rows(control, metrics, names) if core is not None else []}


def strip_texts(metrics_json: Any) -> Any:
    """Bỏ chữ asset khỏi bản JSON của CampaignMetrics (JSON quyết định + gói gửi LLM chỉ mang số đếm)."""
    if isinstance(metrics_json, dict):
        ex = metrics_json.get("extra")
        if isinstance(ex, dict) and "asset_texts" in ex:
            ex = dict(ex)
            ex["asset_texts_n"] = len(ex.pop("asset_texts") or [])
            metrics_json = {**metrics_json, "extra": ex}
    return metrics_json
