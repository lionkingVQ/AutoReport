"""text_swap — máy TỰ THAY MỘT dòng chữ quảng cáo (headline/description) của một ad (SPEC v2 §E, rep_35 §6). Chủ: decide.

LuongTD mở ngoại lệ 10/11/2026: ảnh/video vẫn chỉ gợi ý (R9_ASSET, MANUAL); chữ thì máy tự thay, mỗi lần ghi đúng
MỘT dòng của MỘT ad, qua đủ: chọn chỗ tất định (D12T) → sinh ứng viên (copygen, `claude -p` không công cụ — ứng
viên là dữ liệu không tin cậy) → bộ kiểm tất định (copy_gate) → phân lớp (`text_swap.class`, AUTO = cửa sổ VETO như
lệnh tăng; chế độ APPROVE cần DUYET) → guard G27 + writer `--text-swap` (so-và-đặt cả danh sách 5 dòng, copy_gate
chạy lại trong writer) → theo dõi (dòng mới DISAPPROVED/LIMITED → tự hoàn ngay; chấm ở `eval_days` ngày → hoàn nếu
không đạt; người đã sửa ad → không hoàn).

Không chứa mã sản phẩm, thị trường, ngôn ngữ hay thuật ngữ nào. Đầu vào chữ: `facts.load_ad_text` (preset ad_text).
Giá trị before/after của đề xuất = {"ad_id", "field_type", "texts": [5 dòng theo thứ tự live]}.

SPEC v3 §C.4.1 mục 6 — thay chữ theo KEY CONTENT (K) của ad group chứa dòng (`copy_gate.ad_group_anchor`): camp không
khai `ad_groups` → hành vi v2 nguyên vẹn; camp có khai → ad group chưa khai thì KHÔNG thay; `mixed` → luật cốt lõi v2;
K → độ phủ K theo CẢ ad group (phạm vi = chữ đang chạy của mọi ad trong ad group), ngôn ngữ khai phải trùng ngôn ngữ trội
của dòng anh em, gói gửi copygen mang `ad_group_name` / `key_content` / `required_terms` / `avoid_terms`. Camp / ad
group test đang mở (testing_uac.frozen_entities) không bị thay chữ (§D.5).

Hàm chính:
- `select_slots(...)`    chọn chỗ thay (tất định) → (slots, cờ D12T, ghi chú)
- `plan(...)`            dựng đề xuất TEXT_SWAP (mới) + đề xuất "mang theo" của action đang sống (cho G22)
- `watch(...)`           theo dõi + chấm action TEXT_SWAP đã chạy → WatchResult (+ đề xuất hoàn)
- `rollback_proposal()`  đề xuất hoàn chữ (before = danh sách đang chạy, after = danh sách cũ)
- `report_rows(...)`     mục "Chữ quảng cáo đã thay" của báo cáo
- `loop_rows(...)`       kết quả cho learning loop content (CSV trong Audited — loop đọc)
"""
from __future__ import annotations

import math
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import copy_gate as CG  # noqa: E402

R = T.RuleId
A = T.ActionState
TEXT_RULES = frozenset({R.TEXT_SWAP})
TEXT_ROLLBACK_RULES = frozenset({R.WATCH_ROLLBACK, R.EMAIL_ROLLBACK, R.STOP_ROLLBACK})
LIVE_STATES = frozenset({A.PROPOSED, A.PENDING_VETO, A.PENDING_APPROVAL, A.APPROVED, A.INTENT})
SWAP_COUNTED = frozenset(T.APPLIED_STATES | {A.INTENT, A.ROLLED_BACK, A.REVERTED_BY_HUMAN, A.UNKNOWN,
                                              A.READBACK_MISMATCH} | LIVE_STATES)
BAD_REVIEW = ("DISAPPROVED", "AREA_OF_INTEREST_ONLY_DISAPPROVED")
LIMITED = ("APPROVED_LIMITED", "LIMITED", "AREA_OF_INTEREST_ONLY")
NEVER_LABELS = ("BEST", "GOOD")
EQUAL_SHARE = 1.0 / CG.TEXT_LIST_LEN
_WEEKDAYS = ("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")


def _p(policy: T.PolicyBundle, key: str) -> Any:
    v = policy.get(f"text_swap.{key}")
    if v is None:
        raise T.ConfigError(f"policy thiếu text_swap.{key}")
    return v


def _d(x: Any) -> Optional[date]:
    if x in (None, ""):
        return None
    if isinstance(x, datetime):
        return (x if x.tzinfo else x.replace(tzinfo=timezone.utc)).date()
    if isinstance(x, date):
        return x
    try:
        s = str(x)
        if len(s) > 10:
            t = datetime.fromisoformat(s.replace("Z", "+00:00"))
            return (t if t.tzinfo else t.replace(tzinfo=timezone.utc)).date()
        return date.fromisoformat(s[:10])
    except ValueError:
        return None


def is_text(p: Optional[T.Proposal]) -> bool:
    return p is not None and p.field is not None and T.is_text_field(p.field)


def texts_of(v: Any) -> Optional[list[str]]:
    """Danh sách 5 dòng của giá trị before/after; sai dạng → None."""
    if isinstance(v, Mapping):
        v = v.get("texts")
    if isinstance(v, list) and all(isinstance(x, str) for x in v):
        return list(v)
    return None


def enabled_campaigns(control: T.ControlFile) -> list[str]:
    """Camp bật đòn chữ: `text_assets` trong allowed_levers VÀ có text_languages (OPT-IN)."""
    out = []
    for cid, c in sorted((control.campaigns or {}).items()):
        if T.Field.TEXT_ASSETS in [T.Field(x) for x in c.allowed_levers or []] and list(c.text_languages or []):
            out.append(cid)
    return out


# ----------------------------------------------------------------------------- sổ: lịch sử thay chữ
def text_actions(ledger: T.LedgerState, cid: Optional[str] = None) -> list[T.Action]:
    out = []
    for a in (ledger.actions or {}).values():
        if not is_text(a.proposal):
            continue
        if cid is not None and str(a.proposal.campaign_id) != str(cid):
            continue
        out.append(a)
    return sorted(out, key=lambda a: a.action_id)


def blacklist(ledger: T.LedgerState) -> set[str]:
    """Khoá dòng chữ từng bị hoàn / bị Google từ chối (dòng THÊM của action TEXT_SWAP đã hoàn hoặc phán HOÀN)."""
    out: set[str] = set()
    for a in text_actions(ledger):
        if a.proposal.rule_id not in TEXT_RULES:
            continue
        bad = a.state in (A.ROLLED_BACK, A.REVERTED_BY_HUMAN) or a.rolled_back_by or any(
            str((w or {}).get("verdict")) in ("REVERT", "HALF_REVERT") for w in a.watch or [])
        if bad:
            added = (a.proposal.evidence or {}).get("added_text")
            if added:
                out.add(CG.key(added))
    return out


def live_text_action(ledger: T.LedgerState, cid: str) -> Optional[T.Action]:
    for a in reversed(text_actions(ledger, cid)):
        if a.state in LIVE_STATES:
            return a
    return None


def _swap_dates(ledger: T.LedgerState, cid: str, ad_id: Optional[str] = None) -> list[date]:
    out = []
    for a in text_actions(ledger, cid):
        if a.proposal.rule_id not in TEXT_RULES or a.state not in SWAP_COUNTED:
            continue
        if ad_id is not None and str((a.proposal.evidence or {}).get("ad_id")) != str(ad_id):
            continue
        d = _d(a.executed_at or a.created_at)
        if d is not None:
            out.append(d)
    return out


def _human_quiet(ledger: T.LedgerState, cid: str, as_of: date, days: int) -> Optional[str]:
    """Lý do KHÔNG được thay (người vừa sửa camp/asset/ad, hoặc đòn chữ đang đóng băng) — None = yên."""
    for key in (f"{cid}|{T.Field.TEXT_ASSETS.value}", f"{cid}|*"):
        until = (ledger.lever_frozen_until or {}).get(key)
        if until and (_d(until) or date.min) >= as_of:
            return f"đòn chữ của camp {cid} đang đóng băng tới {str(until)[:10]} (người vừa sửa)"
    if f"{cid}|{T.Field.TEXT_ASSETS.value}" in (ledger.human_owned or {}):
        return f"đòn chữ của camp {cid} đang HUMAN_OWNED"
    for c in ledger.changes or []:
        if str(c.campaign_id) != str(cid) or c.actor_kind == "bot":
            continue
        d = _d(c.ts)
        if d is not None and (as_of - d).days < days:
            return f"người sửa camp {cid} {(as_of - d).days} ngày trước (yên ≥ {days} ngày mới thay chữ)"
    return None


# ----------------------------------------------------------------------------- chọn chỗ thay (D12T)
def _line_perf(ad_text: Mapping[str, Any], ad_id: str, ft: str, asset_id: str, start: date,
               end: date) -> tuple[float, list[tuple[str, str]]]:
    days = (ad_text.get("perf") or {}).get((str(ad_id), ft, str(asset_id))) or {}
    impr, labels = 0.0, []
    for ds, v in days.items():
        d = _d(ds)
        if d is None or not (start <= d <= end):
            continue
        impr += float(v.get("impressions") or 0.0)
        labels.append((ds, str(v.get("label") or "")))
    return impr, sorted(labels)


def _first_seen(ad_text: Mapping[str, Any], ad_id: str, ft: str, asset_id: str) -> Optional[date]:
    days = (ad_text.get("perf") or {}).get((str(ad_id), ft, str(asset_id))) or {}
    ds = [d for d in (_d(x) for x in days) if d is not None]
    return min(ds) if ds else None


def select_slots(control: T.ControlFile, policy: T.PolicyBundle, ad_text: Mapping[str, Any],
                 metrics: Mapping[str, T.CampaignMetrics], ledger: T.LedgerState, *, as_of: date,
                 frozen: Optional[Mapping[str, Any]] = None) -> tuple[list[dict[str, Any]], list[T.Flag], list[str]]:
    """Chỗ thay tất định (rep_35 §6 bước 2). Một chỗ = (camp, ad, loại dòng, vị trí). Ưu tiên: dòng DISAPPROVED trước,
    rồi phần impression thấp nhất. Không bao giờ chọn dòng BEST/GOOD. ≤ 1 chỗ/camp, ≤ max_slots_per_run chỗ/lượt."""
    notes: list[str] = []
    flags: list[T.Flag] = []
    cands: list[dict[str, Any]] = []
    camps = enabled_campaigns(control)
    if not camps:
        return [], [], []
    if not bool(_p(policy, "enabled")):
        return [], [], ["Thay chữ: policy text_swap.enabled = false — không chọn chỗ thay."]
    if not ad_text.get("snapshot_date"):
        return [], [], [f"Thay chữ: {ad_text.get('why') or 'không có bản chụp chữ theo ad'} — không thay chữ."]
    perf_end = _d(ad_text.get("perf_end"))
    if perf_end is None:
        return [], [], ["Thay chữ: thiếu số asset theo ad (asset_performance) — không chấm được dòng yếu."]
    low_days = int(_p(policy, "low_label_days"))
    share_days = int(_p(policy, "share_days"))
    share_x = float(_p(policy, "impr_share_x_equal"))
    min_conv = float(_p(policy, "min_conv_28d"))
    quiet = int(_p(policy, "human_quiet_days"))
    per_ad = int(_p(policy, "max_swaps_per_ad_days"))
    camp_share = float(_p(policy, "max_swaps_per_campaign_28d_share"))
    test_frozen = _test_frozen(ledger, as_of)
    if test_frozen is None:
        return [], [], ["Thay chữ: không đọc được danh sách thực thể test đang mở trên sổ — không thay chữ lượt này "
                        "(đọc lỗi = từ chối)."]
    for cid in camps:
        if frozen and frozen.get(cid):
            notes.append(f"Thay chữ camp {cid}: đang đóng băng ({'; '.join(map(str, frozen[cid]))[:160]}).")
            continue
        if cid in test_frozen:
            notes.append(f"Thay chữ camp {cid}: camp test đang mở — luật thay chữ không đụng (§D.5).")
            continue
        m = metrics.get(cid)
        ads = (ad_text.get("campaigns") or {}).get(cid) or {}
        if m is None or not ads:
            notes.append(f"Thay chữ camp {cid}: thiếu số camp hoặc chữ theo ad — bỏ qua.")
            continue
        if m.learning:
            notes.append(f"Thay chữ camp {cid}: đang learning — không thay chữ.")
            continue
        conv28 = (m.extra or {}).get("conv28")
        if conv28 is None:
            conv28 = (m.conv7 or 0.0) * 4.0 if m.conv7 is not None else None
        if conv28 is None or float(conv28) < min_conv:
            notes.append(f"Thay chữ camp {cid}: conversion 28 ngày dưới {min_conv:g} — chưa đủ số để thay chữ.")
            continue
        why = _human_quiet(ledger, cid, as_of, quiet)
        if why:
            notes.append(f"Thay chữ: {why}.")
            continue
        n_lines = sum(len(ad["lines"].get(ft) or []) for ad in ads.values() for ft in T.TEXT_FIELD_TYPES)
        cap = int(math.floor(camp_share * n_lines + 1e-9))
        used = [d for d in _swap_dates(ledger, cid) if (as_of - d).days < 28]
        if len(used) >= cap:
            notes.append(f"Thay chữ camp {cid}: đã thay {len(used)}/{cap} dòng trong 28 ngày — đủ trần.")
            continue
        for ad_id, ad in sorted(ads.items()):
            if ad.get("status") not in ("", "ENABLED"):
                continue
            if ad.get("review_status") in ("REVIEW_IN_PROGRESS", "UNDER_REVIEW"):
                continue
            if str(ad.get("ad_group_id") or "") in test_frozen:
                continue                                   # ad group test đang mở (§D.5)
            recent = [d for d in _swap_dates(ledger, cid, ad_id) if (as_of - d).days < per_ad]
            if recent:
                continue
            for ft in T.TEXT_FIELD_TYPES:
                lines = ad["lines"].get(ft) or []
                if len(lines) != CG.TEXT_LIST_LEN:
                    continue
                s0, s1 = perf_end - timedelta(days=share_days - 1), perf_end
                totals = [(_line_perf(ad_text, ad_id, ft, ln.get("asset_id") or "", s0, s1)[0]) for ln in lines]
                tot = sum(totals)
                for i, ln in enumerate(lines):
                    label = str(ln.get("label") or "").upper()
                    status = str(ln.get("approval_status") or "").upper()
                    # dòng bị Google từ chối không chạy (nhãn cũ không còn ý nghĩa) → ưu tiên thay trước; ngoài ra
                    # KHÔNG BAO GIỜ đụng dòng BEST/GOOD
                    if label in NEVER_LABELS and status not in BAD_REVIEW:
                        continue
                    if status in BAD_REVIEW:
                        cands.append({"campaign_id": cid, "ad_id": ad_id, "ad_group_id": ad.get("ad_group_id"),
                                      "field_type": ft, "position": i, "reason": "DISAPPROVED", "priority": 0,
                                      "share": totals[i] / tot if tot > 0 else 0.0, "label": label,
                                      "asset_id": ln.get("asset_id") or "", "texts": [x["text"] for x in lines],
                                      "conv28": float(conv28)})
                        continue
                    aid = ln.get("asset_id") or ""
                    if label != "LOW" or not aid or tot <= 0:
                        continue
                    first = _first_seen(ad_text, ad_id, ft, aid)
                    if first is None or (perf_end - first).days + 1 < low_days:
                        continue
                    _i, labs = _line_perf(ad_text, ad_id, ft, aid, perf_end - timedelta(days=low_days - 1), perf_end)
                    if not labs or any(lb not in ("LOW", "") for _ds, lb in labs):
                        continue
                    share = totals[i] / tot
                    if share >= share_x * EQUAL_SHARE:
                        continue
                    cands.append({"campaign_id": cid, "ad_id": ad_id, "ad_group_id": ad.get("ad_group_id"),
                                  "field_type": ft, "position": i, "reason": "LOW", "priority": 1, "share": share,
                                  "label": label, "asset_id": aid, "texts": [x["text"] for x in lines],
                                  "conv28": float(conv28)})
    cands.sort(key=lambda c: (c["priority"], c["share"], c["campaign_id"], c["ad_id"], c["field_type"],
                              c["position"]))
    seen_c: set[str] = set()
    slots: list[dict[str, Any]] = []
    limit = int(_p(policy, "max_slots_per_run"))
    for c in cands:
        if c["campaign_id"] in seen_c:
            continue
        seen_c.add(c["campaign_id"])
        slots.append(c)
        flags.append(T.Flag(code=T.DiagCode.D12T, p=T.Priority.P2 if c["reason"] == "DISAPPROVED" else T.Priority.P3,
                            where=f"camp {c['campaign_id']} · ad {c['ad_id']}",
                            flag=(f"Dòng {c['field_type'].lower()} số {c['position'] + 1} của ad {c['ad_id']} "
                                  + ("bị Google từ chối" if c["reason"] == "DISAPPROVED"
                                     else f"nhãn LOW suốt {low_days} ngày, phần hiển thị trong ad thấp")
                                  + " — máy đề xuất thay"),
                            detail={"ad_id": c["ad_id"], "field_type": c["field_type"], "position": c["position"],
                                    "reason": c["reason"], "share": round(c["share"], 4)},
                            campaign_id=c["campaign_id"]))
        if len(slots) >= limit:
            break
    return slots, flags, notes


def _test_frozen(ledger: T.LedgerState, as_of: date) -> Optional[set[str]]:
    """id camp / ad group test đang mở (testing_uac.frozen_entities_at, mốc trưa UTC của as_of). Đọc lỗi → None (người
    gọi không thay chữ lượt đó: không biết thực thể nào đang đóng băng thì không ghi chữ)."""
    try:
        from uac_autopilot import testing_uac
        return testing_uac.frozen_entities_at(ledger, datetime(as_of.year, as_of.month, as_of.day, 12,
                                                               tzinfo=timezone.utc))
    except Exception:  # noqa: BLE001
        return None


# ----------------------------------------------------------------------------- dựng đề xuất
def _ad_group_before(ad_text: Mapping[str, Any], cid: str, ad_group_id: Any) -> list[tuple[str, str]]:
    """Chữ đang chạy của MỘT ad group (mọi ad của nó, khử trùng, bỏ dòng bị từ chối) — phạm vi độ phủ K (§C.4.1 6.3)."""
    seen: set[tuple[str, str]] = set()
    out: list[tuple[str, str]] = []
    for ad in ((ad_text.get("campaigns") or {}).get(cid) or {}).values():
        if str(ad.get("ad_group_id") or "") != str(ad_group_id or "") or ad.get("status") not in ("", "ENABLED"):
            continue
        for ft in T.TEXT_FIELD_TYPES:
            for ln in ad["lines"].get(ft) or []:
                if str(ln.get("approval_status") or "").upper() in BAD_REVIEW:
                    continue
                k = (ft, CG.key(ln.get("text")))
                if k not in seen and ln.get("text"):
                    seen.add(k)
                    out.append((ft, str(ln["text"])))
    return out


def _scope_before(ad_text: Mapping[str, Any], cid: str) -> list[tuple[str, str]]:
    """Chữ đang chạy của camp (mọi ad, khử trùng theo loại + khoá chữ, bỏ dòng bị từ chối) — phạm vi độ phủ."""
    seen: set[tuple[str, str]] = set()
    out: list[tuple[str, str]] = []
    for ad in ((ad_text.get("campaigns") or {}).get(cid) or {}).values():
        for ft in T.TEXT_FIELD_TYPES:
            for ln in ad["lines"].get(ft) or []:
                if str(ln.get("approval_status") or "").upper() in BAD_REVIEW:
                    continue
                k = (ft, CG.key(ln.get("text")))
                if k not in seen and ln.get("text"):
                    seen.add(k)
                    out.append((ft, str(ln["text"])))
    return out


def _proposal(ctx: T.ProductCtx, control: T.ControlFile, policy: T.PolicyBundle, slot: Mapping[str, Any], new: str,
              *, lang: str, as_of: date, meta: Mapping[str, Any], rejected: Sequence[Mapping[str, Any]],
              m: Optional[T.CampaignMetrics]) -> T.Proposal:
    cid = slot["campaign_id"]
    camp = control.campaigns[cid]
    texts = list(slot["texts"])
    after = list(texts)
    after[slot["position"]] = new
    eval_days = int(_p(policy, "eval_days"))
    removed = texts[slot["position"]]
    ev = {"ad_id": slot["ad_id"], "ad_group_id": slot.get("ad_group_id"), "field_type": slot["field_type"],
          "position": slot["position"], "reason": slot["reason"], "label": slot.get("label"),
          "removed_asset_id": slot.get("asset_id"), "old_share": round(float(slot["share"]), 6),
          "equal_share": EQUAL_SHARE, "language": lang, "removed_text": removed, "added_text": new,
          "conv28": slot.get("conv28"), "cpi14_before": (m.cpi14.value if m is not None and m.cpi14 else None),
          "generator": {k: meta.get(k) for k in ("model", "prompt_sha", "output_sha", "prompt_version") if meta.get(k)},
          "rejected": [dict(x) for x in rejected][:6], "eval_days": eval_days}
    cond = T.RollbackCondition(
        f"Tự hoàn ngay nếu Google từ chối/giới hạn dòng mới (theo dõi {', '.join(str(h) for h in _p(policy, 'watch_hours'))}"
        f" giờ); chấm ở +{eval_days} ngày: nhãn LOW, phần hiển thị < {_p(policy, 'eval_min_impr_share_x_pred')} × dòng "
        f"cũ, hoặc CPI camp xấu đi > {_p(policy, 'eval_cpi_worse_max_pct')}% → hoàn. Người đã sửa ad → không hoàn.",
        [{"kind": "disapproved"}, {"kind": "eval", "days": eval_days}])
    return T.Proposal(
        product=ctx.code, customer_id=camp.customer_id, campaign_id=cid, app_id=camp.app_id, cell=camp.cell,
        rule_id=R.TEXT_SWAP, field=T.Field.TEXT_ASSETS,
        before={"ad_id": slot["ad_id"], "field_type": slot["field_type"], "texts": texts},
        after={"ad_id": slot["ad_id"], "field_type": slot["field_type"], "texts": after},
        step_pct=None, direction=T.Direction.NONE, currency=control.currency, evidence=ev, expectation=None,
        rollback_condition=cond, review_date=(as_of + timedelta(days=eval_days)).isoformat(),
        diag_codes=[T.DiagCode.D12T], campaign_name=(m.extra or {}).get("campaign_name", "") if m else "",
        manual_text="", is_increase=False, source="text_swap")


def plan(ctx: T.ProductCtx, control: T.ControlFile, policy: T.PolicyBundle, ad_text: Mapping[str, Any],
         metrics: Mapping[str, T.CampaignMetrics], ledger: T.LedgerState, *, as_of: date,
         generator: Optional[Callable[[Mapping[str, Any]], tuple[Optional[list[str]], dict]]] = None,
         frozen: Optional[Mapping[str, Any]] = None) -> dict[str, Any]:
    """{"proposals": [TEXT_SWAP mới], "carry": [đề xuất của action đang sống — chỉ cho G22, KHÔNG ghi lại],
    "flags": [D12T], "notes": [...], "slots": [...]}. `generator=None` (lượt chỉ báo cáo / máy không có claude) →
    không sinh chữ, chỉ báo chỗ thay."""
    out: dict[str, Any] = {"proposals": [], "carry": [], "flags": [], "notes": [], "slots": []}
    camps = enabled_campaigns(control)
    if not camps:
        return out
    try:
        wd = _WEEKDAYS[as_of.weekday()]
        if wd not in [str(x).upper() for x in _p(policy, "plan_weekdays")]:
            out["notes"].append(f"Thay chữ: {wd} không phải ngày lập kế hoạch thay chữ (text_swap.plan_weekdays).")
            return out
        slots, flags, notes = select_slots(control, policy, ad_text, metrics, ledger, as_of=as_of, frozen=frozen)
    except T.ConfigError as e:
        out["notes"].append(f"Thay chữ: cấu hình lỗi ({e}) — không thay chữ.")
        return out
    out["flags"], out["notes"], out["slots"] = flags, list(notes), slots
    # action thay chữ đang sống: mang đề xuất của nó theo (G22 đối chiếu), không sinh chữ mới cho camp đó
    live_camps: set[str] = set()
    for cid in camps:
        act = live_text_action(ledger, cid)
        if act is None:
            continue
        live_camps.add(cid)
        if act.proposal.rule_id in TEXT_RULES:
            ad = ((ad_text.get("campaigns") or {}).get(cid) or {}).get(str((act.proposal.evidence or {}).get("ad_id")))
            ft = str((act.proposal.evidence or {}).get("field_type") or "")
            live_now = [x["text"] for x in (ad or {}).get("lines", {}).get(ft, [])] if ad else None
            before = texts_of(act.proposal.before) or []
            if live_now is not None and [CG.key(x) for x in live_now] == [CG.key(x) for x in before]:
                out["carry"].append(act.proposal)
            else:
                out["notes"].append(f"Thay chữ camp {cid}: {act.action_id} đang chờ nhưng chữ live của ad đã khác "
                                    "lúc đề xuất — để action hết hạn, không mang theo.")
    for slot in slots:
        cid = slot["campaign_id"]
        if cid in live_camps:
            continue
        camp = control.campaigns[cid]
        siblings = [t for i, t in enumerate(slot["texts"]) if i != slot["position"]]
        lang = CG.dominant_language(siblings, list(camp.text_languages))
        if lang is None:
            out["notes"].append(f"Thay chữ camp {cid} ad {slot['ad_id']}: không xác định được ngôn ngữ trội của các "
                                "dòng anh em trong text_languages — không thay.")
            continue
        # SPEC v3 §C.4.1 mục 6.1–6.2: neo chữ theo key content của ad group chứa dòng
        anchor, why_a = CG.ad_group_anchor(control, cid, slot.get("ad_group_id"))
        if anchor is None:
            out["notes"].append(f"Thay chữ camp {cid} ad {slot['ad_id']}: {why_a}.")
            continue
        if anchor.get("language") and str(anchor["language"]).lower() != str(lang).lower():
            out["notes"].append(f"Thay chữ camp {cid} ad {slot['ad_id']}: ngôn ngữ trội của dòng anh em ('{lang}') khác "
                                f"ngôn ngữ khai của ad group ('{anchor['language']}') — không thay.")
            continue
        kx: dict[str, Any] = {}
        k_req: list[str] = []
        k_avoid: list[str] = []
        if anchor["mode"] == "k":
            k_req = CG.required_terms(control, anchor["k"], lang)
            k_avoid = CG.avoid_terms(control, anchor["k"], lang)
            kx = {"k": anchor["k"], "core_camp": bool(anchor["core_camp"]), "avoid": k_avoid,
                  "ad_group_before": _ad_group_before(ad_text, cid, slot.get("ad_group_id"))}
        ctx_g, errs = CG.build_context(control, field_type=slot["field_type"], language=lang, siblings=siblings,
                                       removed=slot["texts"][slot["position"]], blacklist=blacklist(ledger),
                                       scope_before=_scope_before(ad_text, cid),
                                       caps_max_share=float(_p(policy, "caps_max_share")),
                                       removed_inactive=slot.get("reason") == "DISAPPROVED",
                                       latin_strict=CG.latin_strict(camp.text_languages), **kx)
        if ctx_g is None:
            out["notes"].append(f"Thay chữ camp {cid}: bộ kiểm chữ không dựng được ({'; '.join(errs)}) — không ghi chữ.")
            continue
        if generator is None:
            out["notes"].append(f"Thay chữ camp {cid} ad {slot['ad_id']}: có chỗ thay ({slot['reason']}) nhưng lượt này "
                                "không sinh chữ (chỉ báo cáo / máy chạy không có bộ sinh chữ).")
            continue
        from uac_autopilot import copygen
        cp = control.copy_policy or {}
        kp: dict[str, Any] = {}
        if anchor["mode"] == "k":
            # 6.7: gói theo key content — thuật ngữ K / chữ cần tránh chỉ là DỮ LIỆU (cổng tất định mới quyết)
            ag_decl = control.campaigns[cid].ad_group(str(slot.get("ad_group_id") or ""))
            kp = {"ad_group_name": (getattr(ag_decl, "name_hint", None) or str(slot.get("ad_group_id") or "")),
                  "key_content": list(anchor["k"]), "required_terms": k_req, "avoid_terms": k_avoid}
        packet = copygen.build_packet(code=ctx.code, field_type=slot["field_type"], language=lang,
                                      max_width=CG.TEXT_MAX_WIDTH[slot["field_type"]],
                                      removed=slot["texts"][slot["position"]], siblings=siblings,
                                      anchors=(k_req or ctx_g.anchors) if kp else ctx_g.anchors,
                                      number_whitelist=(sorted(ctx_g.numbers) if kp
                                                        else list(cp.get("number_whitelist") or [])),
                                      n=int(_p(policy, "candidates_per_slot")), **kp)
        try:
            cands, meta = generator(packet)
        except Exception as e:  # noqa: BLE001 — bộ sinh hỏng chỉ bỏ chỗ này
            cands, meta = None, {"error": f"{type(e).__name__}: {e}"[:200]}
        if cands is None:
            out["notes"].append(f"Thay chữ camp {cid}: không sinh được ứng viên ({(meta or {}).get('error')}) — P3, "
                                "không ghi gì.")
            continue
        chosen, rejected = CG.pick(cands, ctx_g)
        if chosen is None:
            out["notes"].append(f"Thay chữ camp {cid} ad {slot['ad_id']}: {len(cands)} ứng viên đều không qua bộ kiểm "
                                "chữ — P3, không ghi gì.")
            continue
        prop = _proposal(ctx, control, policy, slot, chosen, lang=lang, as_of=as_of, meta=meta or {},
                         rejected=rejected, m=metrics.get(cid))
        prop.evidence["anchor_mode"] = anchor["mode"]
        if anchor["mode"] == "k":
            prop.evidence["key_content"] = list(anchor["k"])
        out["proposals"].append(prop)
    return out


# ----------------------------------------------------------------------------- hoàn
def rollback_proposal(action: T.Action, *, rule_id: T.RuleId, evidence: Optional[Mapping[str, Any]] = None
                      ) -> T.Proposal:
    """Hoàn chữ: before = danh sách máy đã đặt, after = danh sách TRƯỚC lệnh (đúng 1 dòng khác). parent_id = action."""
    p = action.proposal
    if not is_text(p):
        raise T.UacError(f"{action.action_id}: không phải lệnh thay chữ.")
    cur, orig = texts_of(p.after), texts_of(p.before)
    if cur is None or orig is None:
        raise T.UacError(f"{action.action_id}: danh sách chữ trên sổ sai dạng — không hoàn tự động.")
    ev = {"rollback_of": action.action_id, "ad_id": (p.evidence or {}).get("ad_id"),
          "field_type": (p.evidence or {}).get("field_type"), "removed_text": (p.evidence or {}).get("added_text"),
          "added_text": (p.evidence or {}).get("removed_text"), "restore": True}
    ev.update(dict(evidence or {}))
    return T.Proposal(
        product=p.product, customer_id=p.customer_id, campaign_id=p.campaign_id, app_id=p.app_id, cell=p.cell,
        rule_id=T.RuleId(rule_id), field=T.Field.TEXT_ASSETS, before=dict(p.after), after=dict(p.before),
        step_pct=None, direction=T.Direction.NONE, currency=p.currency, evidence=ev, expectation=None,
        rollback_condition=T.RollbackCondition("Lệnh hoàn chữ không tự hoàn lại.", []), review_date=None,
        diag_codes=list(p.diag_codes), campaign_name=p.campaign_name, parent_id=action.action_id,
        is_increase=False, source="watch")


def _has_live_rollback(ledger: T.LedgerState, action_id: str) -> bool:
    for x in (ledger.actions or {}).values():
        if x.proposal.parent_id == action_id and x.proposal.rule_id in TEXT_ROLLBACK_RULES and x.state in (
                LIVE_STATES | T.APPLIED_STATES):
            return True
    return False


# ----------------------------------------------------------------------------- theo dõi + chấm
def due(ledger: T.LedgerState, *, as_of: date, policy: T.PolicyBundle) -> list[str]:
    """Action TEXT_SWAP đã chạy, chưa hoàn, chưa có phán quyết cuối — chấm mỗi lượt tới khi có kết luận."""
    out = []
    for a in text_actions(ledger):
        if a.proposal.rule_id not in TEXT_RULES or a.state not in (A.EXECUTED, A.ALREADY_APPLIED) or a.rolled_back_by:
            continue
        if any(str((w or {}).get("verdict")) in ("KEEP", "REVERT") and ((w or {}).get("numbers") or {}).get("final")
               for w in a.watch or []):
            continue
        out.append(a.action_id)
    return out


def _ts_utc(x: Any) -> Optional[datetime]:
    try:
        t = datetime.fromisoformat(str(x).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


def human_ad_edit_after(ledger: T.LedgerState, cid: str, since: Optional[datetime]) -> Optional[str]:
    """Mốc NGƯỜI sửa ad/chữ của camp sau `since` (None = không). Chỉ tính sửa ad/asset (HUMAN_EDIT lever 'asset',
    actor người) và sửa đòn chữ — KHÔNG tính người đổi tiền/trạng thái camp hay tự động hoá Google (phản biện v2 E)."""
    t = _ts_utc((ledger.human_ad_edits or {}).get(str(cid)))
    if t is not None and (since is None or t > since):
        return t.isoformat()
    for c in ledger.changes or []:
        if str(c.campaign_id) != str(cid) or c.actor_kind != "human" or c.field is not T.Field.TEXT_ASSETS:
            continue
        t = _ts_utc(c.ts)
        if t is not None and (since is None or t > since):
            return t.isoformat()
    return None


def watch(action: T.Action, ad_text: Mapping[str, Any], metrics: Mapping[str, T.CampaignMetrics],
          ledger: T.LedgerState, policy: T.PolicyBundle, *, now: datetime) -> T.WatchResult:
    """Phán quyết một lệnh thay chữ đã chạy. HOÀN (an toàn, không cần duyệt) khi dòng mới bị Google từ chối/giới hạn,
    hoặc tới hạn chấm mà không đạt. Người đã sửa ad / chữ live khác danh sách máy đặt → GIỮ nguyên, KHÔNG hoàn."""
    p = action.proposal
    ev = p.evidence or {}
    cid, ad_id, ft = str(p.campaign_id), str(ev.get("ad_id")), str(ev.get("field_type") or "")
    added = str(ev.get("added_text") or "")
    try:
        t0 = datetime.fromisoformat(str(action.executed_at).replace("Z", "+00:00"))
        t0 = t0 if t0.tzinfo else t0.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, None, numbers={"why": "chưa có giờ thực thi"})
    hours = (now - t0).total_seconds() / 3600.0
    k = (now.date() - t0.date()).days
    nums: dict[str, Any] = {"hours_since": round(hours, 1), "kind": "text_swap", "ad_id": ad_id, "field_type": ft}

    def rb(why: str, extra: Mapping[str, Any]) -> T.WatchResult:
        prop = None if _has_live_rollback(ledger, action.action_id) else rollback_proposal(
            action, rule_id=R.WATCH_ROLLBACK, evidence={"why": why, **extra})
        return T.WatchResult(action.action_id, T.WatchVerdict.REVERT, k, numbers={**nums, **extra, "why": why,
                                                                                   "final": True},
                             rollback=prop)

    snap = _d(ad_text.get("snapshot_date"))
    ad = ((ad_text.get("campaigns") or {}).get(cid) or {}).get(ad_id)
    if snap is None or snap < t0.date() or ad is None:
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k,
                             numbers={**nums, "why": "chưa có bản chụp chữ của ad sau lệnh thay — chưa chấm"})
    lines = ad["lines"].get(ft) or []
    live = [x["text"] for x in lines]
    want = texts_of(p.after) or []
    if sorted(CG.key(x) for x in live) != sorted(CG.key(x) for x in want):
        return T.WatchResult(action.action_id, T.WatchVerdict.KEEP, k,
                             numbers={**nums, "why": "chữ live của ad đã khác danh sách máy đặt (người sửa) — không hoàn",
                                      "human": True, "final": True})
    new_ln = next((x for x in lines if CG.key(x["text"]) == CG.key(added)), None)
    st = str((new_ln or {}).get("approval_status") or "").upper()
    if st in BAD_REVIEW or st in LIMITED:
        # hoàn về danh sách cũ là phía an toàn → xét TRƯỚC dấu người sửa (người đổi ngân sách/tCPA không giữ một dòng
        # Google đã từ chối); chữ live của chính loại dòng này khác danh sách máy đặt thì đã GIỮ ở trên
        return rb("Google từ chối/giới hạn dòng mới", {"approval_status": st, "safety": True})
    hum = human_ad_edit_after(ledger, cid, t0)
    if hum:
        return T.WatchResult(action.action_id, T.WatchVerdict.KEEP, k,
                             numbers={**nums, "why": "người đã sửa ad sau lệnh thay chữ — không hoàn",
                                      "human": True, "human_at": hum, "final": True})
    eval_days = int(ev.get("eval_days") or _p(policy, "eval_days"))
    if k < eval_days:
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k,
                             numbers={**nums, "approval_status": st or None,
                                      "why": f"theo dõi duyệt; chấm hiệu quả ở +{eval_days} ngày"})
    perf_end = _d(ad_text.get("perf_end"))
    start = t0.date() + timedelta(days=1)
    end = min(perf_end, t0.date() + timedelta(days=eval_days)) if perf_end else None
    if end is None or (end - start).days + 1 < max(7, eval_days // 2):
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k,
                             numbers={**nums, "why": "chưa đủ ngày có số asset sau lệnh thay"})
    aid_new = str((new_ln or {}).get("asset_id") or "")
    totals = 0.0
    mine = 0.0
    for ln in lines:
        im, _labs = _line_perf(ad_text, ad_id, ft, str(ln.get("asset_id") or ""), start, end)
        totals += im
        if ln is new_ln:
            mine = im
    share = (mine / totals) if totals > 0 else None
    label = str((new_ln or {}).get("label") or "").upper()
    old = float(ev.get("old_share") or 0.0)
    need = float(_p(policy, "eval_min_impr_share_x_pred")) * old
    nums.update(share=None if share is None else round(share, 4), old_share=old, need_share=round(need, 4),
                label=label or None, asset_id=aid_new or None)
    m = metrics.get(cid)
    cpi_before, cpi_now = ev.get("cpi14_before"), (m.cpi14.value if m is not None and m.cpi14 else None)
    worse = None
    if cpi_before and cpi_now:
        worse = (float(cpi_now) / float(cpi_before) - 1.0) * 100.0
        nums.update(cpi14_before=cpi_before, cpi14_now=cpi_now, cpi_worse_pct=round(worse, 1))
    if share is None or not aid_new:
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k,
                             numbers={**nums, "why": "chưa nối được dòng mới với số asset — chưa chấm"})
    bad = []
    if label == "LOW":
        bad.append("nhãn LOW")
    if share < need:
        bad.append("phần hiển thị thấp hơn ngưỡng so với dòng cũ")
    if worse is not None and worse > float(_p(policy, "eval_cpi_worse_max_pct")):
        bad.append("CPI camp xấu đi quá ngưỡng")
    if bad:
        return rb("; ".join(bad), {})
    return T.WatchResult(action.action_id, T.WatchVerdict.KEEP, k, numbers={**nums, "why": "đạt", "final": True})


# ----------------------------------------------------------------------------- báo cáo
def report_rows(ledger: T.LedgerState, *, as_of: date, days: int = 35) -> list[dict[str, Any]]:
    """Mục "Chữ quảng cáo đã thay": mỗi lệnh thay chữ (và lệnh hoàn chữ) trong `days` ngày — cũ → mới, lý do, trạng
    thái, hạn chấm, phán quyết gần nhất."""
    out = []
    for a in text_actions(ledger):
        d = _d(a.created_at)
        if d is None or (as_of - d).days > days:
            continue
        p = a.proposal
        ev = p.evidence or {}
        last = (a.watch or [])[-1] if a.watch else {}
        out.append({"action_id": a.action_id, "campaign_id": p.campaign_id, "campaign_name": p.campaign_name,
                    "ad_id": ev.get("ad_id"), "field_type": ev.get("field_type"), "position": ev.get("position"),
                    "old": ev.get("removed_text"), "new": ev.get("added_text"), "reason": ev.get("reason") or
                    ("hoàn" if p.parent_id else ""), "rollback_of": p.parent_id if p.rule_id in TEXT_ROLLBACK_RULES
                    else None, "state": a.state.value, "class": a.classification.action_class.value,
                    "executed_at": a.executed_at, "review_date": p.review_date,
                    "verdict": (last or {}).get("verdict"), "rolled_back_by": a.rolled_back_by})
    return out


LOOP_COLUMNS = ("unit_id", "source", "action_id", "campaign_id", "ad_id", "field_type", "language", "text",
                "replaced_text", "reason", "verdict", "share", "old_share", "label", "executed_at", "evaluated_at")


def loop_rows(ledger: T.LedgerState) -> list[dict[str, Any]]:
    """Kết quả các lệnh thay chữ ĐÃ có phán quyết cuối — đầu vào learning loop content (chữ thắng/thua)."""
    out = []
    for a in text_actions(ledger):
        if a.proposal.rule_id not in TEXT_RULES:
            continue
        fin = [w for w in a.watch or [] if ((w or {}).get("numbers") or {}).get("final")
               or str((w or {}).get("verdict")) == "REVERT"]
        if not fin and a.state is not A.ROLLED_BACK:
            continue
        w = fin[-1] if fin else {}
        nums = (w or {}).get("numbers") or {}
        ev = a.proposal.evidence or {}
        out.append({"unit_id": f"uac_autopilot:{a.action_id}", "source": "uac_autopilot", "action_id": a.action_id,
                    "campaign_id": a.proposal.campaign_id, "ad_id": ev.get("ad_id"),
                    "field_type": ev.get("field_type"), "language": ev.get("language"), "text": ev.get("added_text"),
                    "replaced_text": ev.get("removed_text"), "reason": ev.get("reason"),
                    "verdict": (w or {}).get("verdict") or ("REVERT" if a.state is A.ROLLED_BACK else ""),
                    "share": nums.get("share"), "old_share": nums.get("old_share", ev.get("old_share")),
                    "label": nums.get("label"), "executed_at": a.executed_at, "evaluated_at": (w or {}).get("ts")})
    return out
