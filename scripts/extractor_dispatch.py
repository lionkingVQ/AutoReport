#!/usr/bin/env python3
"""Dựng KẾ HOẠCH FAN-OUT cho skill extractor: kéo ≥2 nguồn (hoặc ≥2 sản phẩm) = mỗi nguồn MỘT agent chạy ĐỒNG THỜI.

VÌ SAO CÓ FILE NÀY. Skill extractor đã ghi "≥2 nguồn → fan-out song song", nhưng trong 13 phiên đã quét
(transcript 26/10–08/11/2026) KHÔNG có lần nào main loop gọi fan-out: nó chạy thẳng từng script, nối lệnh bằng
`;`, hoặc vòng `for` — kéo lần lượt. Đo 06/11/2026: ba sản phẩm mất 70 phút. Cái cản không phải thiếu luật mà là
THIẾU ĐƯỜNG TẮT: workflow cũ bắt main loop tự đoán danh sách ô thị trường × nền tảng (ném lỗi nếu thiếu), tự viết
prompt cho từng agent, và Workflow là công cụ phải được user cho phép tường minh. Script này làm hết phần đó bằng
MỘT lệnh, nên fan-out rẻ hơn việc tự chạy tuần tự.

LÀM GÌ (chỉ DỰNG KẾ HOẠCH, không kéo gì, không gọi nền tảng nào):
  1. Giải tên nguồn theo `config/extractor_sources.json`: không phân biệt hoa/thường, gạch ngang / gạch dưới / khoảng
     trắng; nhận cả TÊN NHÓM ('paid ads' = 4 kênh, 'aso' = iOS + Android) và 'all' (= nguồn định kỳ, không gồm nguồn
     cần target, nguồn bị cấm endpoint). Tên lạ = DỪNG kèm gợi ý — không bao giờ lặng lẽ bỏ nguồn user đã yêu cầu.
  2. Mỗi sản phẩm: đọc THẺ TRUY CẬP (`data_access.py`) → nguồn nào sản phẩm chưa nối / không áp dụng / máy này thiếu
     chìa thì LOẠI khỏi kế hoạch kèm lý do (không phóng agent vô ích); đọc cổng ô năng lực CHỈ để biết thị trường
     (sản phẩm chưa khai thị trường vẫn kéo được — cổng ô là cổng của việc ĐỌC SỐ, không phải của việc KÉO).
  3. Sinh MỖI NGUỒN MỘT prompt hoàn chỉnh cho agent `source-extractor` (dòng đầu chứa chữ "source-extractor" —
     các cổng hook nhận ra phiên con nhờ chuỗi đó, mất nó là agent bị nhắc/chặn như phiên chính).
  4. Nhiều sản phẩm (`--products`): MỘT kế hoạch phẳng — nguồn global (tỷ giá, xu hướng…) chỉ một agent, Meta kéo MỘT
     lượt cho cả danh mục, agent nặng xếp trước để đường găng không bị đẩy xuống cuối hàng đợi.
  5. Khai các bước phải chạy ĐÚNG MỘT LẦN sau khi mọi agent xong (gộp paid ads từng sản phẩm, duyệt BigQuery, quét
     lại Data Registry, soi độ phủ).

CÁCH DÙNG (người gọi = main loop của skill extractor):
    python scripts/extractor_dispatch.py --product <MÃ> --sources meta_ads,tiktok_ads,aso_ios [--period 2026-10]
    python scripts/extractor_dispatch.py --products <MÃ1>,<MÃ2>,<MÃ3> --sources "paid ads, aso"
    python scripts/extractor_dispatch.py --products active --sources all --format text
    python scripts/extractor_dispatch.py --product <MÃ> --sources drive,meta_organic --target "drive=folder:abc" --target "meta_organic=#tag"
  → in JSON. Nếu `mode` = "fanout": trong MỘT message gửi N tool call Agent (subagent_type=source-extractor), mỗi
    call dùng `description` + `prompt` của agents[i] NGUYÊN VĂN, rồi đợi đủ `expect` kết quả. Nếu "direct": chỉ
    1 agent áp dụng → chạy thẳng ở main loop theo source-registry.md.
  --preflight-only: agent chỉ soi thẻ truy cập + `--help` (không kéo thật) — dùng để thử cơ chế.
  --list: liệt kê danh mục nguồn + nhóm.  --selftest: tự kiểm (không cần mạng).

Zero-setup: chỉ cần Python; đọc danh mục + thẻ truy cập + cổng năng lực từ repo lúc chạy. Không có tên sản phẩm nào viết cứng.
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import subprocess
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
CATALOG_PATH = ROOT / "config" / "extractor_sources.json"
AGENT_TYPE = "source-extractor"

#: Dòng đầu của MỌI prompt agent. policy_guard (R4/R6) và pull_redundancy_guard nhận ra "đang ở trong
#: source-extractor" bằng regex `source-extractor` trên prompt đầu của phiên con — ĐỔI chuỗi này là phá hai cổng đó.
PROMPT_HEAD = "Kéo dữ liệu cho ĐÚNG 1 nguồn (source-extractor, fan-out của skill extractor)."

#: Khuôn JSON đầy đủ + quy tắc chạy song song / lệnh dài / đọc registry nằm MỘT chỗ ở `.claude/agents/source-extractor.md`
#: (đó là system prompt của agent). Prompt từng nguồn chỉ mang DỮ LIỆU của nguồn đó (scope + gợi ý riêng) nên ngắn: main loop phải
#: chép N prompt NGUYÊN VĂN, mà đo thật chép tay prompt 2 KB đã gõ sai chữ — ngắn thì ít chỗ để sai.
RETURN_LINE = (
    "Tin nhắn CUỐI CÙNG = MỘT khối JSON duy nhất theo khuôn của source-extractor, không văn xuôi. "
    "Lệch/thiếu độ phủ → 'partial' + caveat, KHÔNG báo 'ok'."
)

PREFLIGHT_TASK = (
    "CHẾ ĐỘ KIỂM THỬ (preflight-only) — KHÔNG kéo dữ liệu thật, KHÔNG ghi gì vào Raw Data/:\n"
    "1. Chạy `python -c \"import time; print(time.time())\"` → ghi lại số đó là start_ts.\n"
    "2. {access}.\n"
    "3. Tra công cụ pull chính của nguồn '{sid}' trong mục {registry} của source-registry.md rồi chạy `--help` của nó "
    "(chỉ `--help`/`--dry-run`) để xác nhận công cụ tồn tại.\n"
    "4. Chạy lại lệnh ở bước 1 → end_ts.\n"
    "Trả JSON theo khuôn của source-extractor với status 'dry_run', coverage.note = \"start_ts=<số> end_ts=<số>\"."
)

#: Trạng thái thẻ truy cập (`data_access.py`) cho phép KÉO. Còn lại → loại nguồn khỏi kế hoạch kèm lý do.
ACCESS_OK = {"NỐI", "SẴN SÀNG"}
ACCESS_WHY = {
    "CHƯA NỐI": "sản phẩm CHƯA NỐI nguồn này (thẻ truy cập: thiếu khai báo trong config/projects.json) — không có gì để kéo; "
                "đừng thử chìa của sản phẩm khác",
    "KHÔNG ÁP DỤNG": "nguồn này KHÔNG ÁP DỤNG cho sản phẩm (thẻ truy cập) — báo 'không áp dụng', đừng viết 'bằng 0'",
    "THIẾU CHÌA": "MÁY NÀY THIẾU CHÌA của nguồn (thẻ truy cập: THIẾU CHÌA) — chỉ chạy được trên máy có chìa; báo user bằng tác động",
    "LỆCH KHAI BÁO": "khai báo của sản phẩm cho nguồn này đang LỆCH (thẻ truy cập: LỆCH KHAI BÁO) — sửa config/projects.json "
                     "rồi `python scripts/data_access.py --check` trước khi kéo",
}

#: Quá ngưỡng này kế hoạch kèm lời khuyên dùng đường script (`for_each_product --jobs` + `refresh_data.py`) thay vì ngần ấy agent.
BIG_PLAN_AGENTS = 16

_PERIOD_FORMATS = "YYYY-MM · YYYY-Qn · YYYY · YYYY-MM-DD:YYYY-MM-DD"
_PLATFORM_NAMES = {"ios": "iOS", "android": "Android", "adr": "Android", "web": "Web", "both": "", "all": ""}

_SPLIT = re.compile(r"\s*(?:,|;|\+|&|/|\bvà\b|\band\b)\s*", re.IGNORECASE)
_ALL_WORDS = {"all", "*", "tat_ca", "tat_ca_nguon", "moi_nguon", "everything"}


class DispatchError(Exception):
    """Lỗi phải DỪNG kèm lời giải thích (không đoán, không đi tiếp)."""


# ───────────────────────────────────────── danh mục + giải tên ─────────────────────────────────────────

def norm(tok) -> str:
    """Chuẩn hoá tên nguồn để so khớp: hoa/thường, dấu tiếng Việt, gạch ngang / gạch dưới / khoảng trắng / dấu chấm."""
    s = unicodedata.normalize("NFD", str(tok).strip().lower().replace("đ", "d"))
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return re.sub(r"[\s\-_.]+", "_", s).strip("_")


def load_catalog(path: Path = CATALOG_PATH) -> dict:
    try:
        cat = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        raise DispatchError(f"không đọc được danh mục nguồn {path}: {exc}") from exc
    if not isinstance(cat.get("sources"), dict) or not cat["sources"]:
        raise DispatchError(f"{path} không có khối 'sources'")
    return cat


def alias_map(cat: dict) -> dict:
    """tên đã chuẩn hoá → ('source', id) | ('group', id). Trùng tên giữa hai đích = lỗi danh mục (tự kiểm bắt)."""
    out: dict = {}
    for sid, meta in cat["sources"].items():
        out[norm(sid)] = ("source", sid)
        for a in meta.get("aliases") or []:
            out.setdefault(norm(a), ("source", sid))
    for gid, g in (cat.get("groups") or {}).items():
        out.setdefault(norm(gid), ("group", gid))
        for a in g.get("aliases") or []:
            out.setdefault(norm(a), ("group", gid))
    return out


def normalize_period(raw: str) -> str:
    """Kiểm định dạng `--period` (chuỗi rác đi nguyên vào prompt là agent tự đoán kỳ). '' = để mặc định theo nguồn."""
    period = (raw or "").strip()
    if not period:
        return ""
    bad = DispatchError(f"--period '{period}' sai định dạng — chỉ nhận {_PERIOD_FORMATS} (vd 2026-10, 2026-Q3, 2026-10-01:2026-10-31)")
    m = re.fullmatch(r"(\d{4})(?:-(\d{2})|-[Qq]([1-4]))?", period)
    if m:
        if m.group(2) and not 1 <= int(m.group(2)) <= 12:
            raise bad
        return period.upper() if m.group(3) else period
    m = re.fullmatch(r"(\d{4}-\d{2}-\d{2}):(\d{4}-\d{2}-\d{2})", period)
    if m:
        try:
            a, b = date.fromisoformat(m.group(1)), date.fromisoformat(m.group(2))
        except ValueError:
            raise bad
        if a > b:
            raise DispatchError(f"--period '{period}': ngày bắt đầu sau ngày kết thúc")
        return period
    raise bad


def normalize_platform(raw: str) -> str:
    """'ios'/'IOS' → 'iOS', 'adr' → 'Android', 'both'/'all'/'' → '' (không lọc). Tên lạ = DỪNG."""
    key = (raw or "").strip().lower()
    if key == "":
        return ""
    if key not in _PLATFORM_NAMES:
        raise DispatchError(f"--platform '{raw}' không hợp lệ — iOS | Android | Web | both")
    return _PLATFORM_NAMES[key]


def parse_tokens(raw) -> list:
    if raw is None:
        return []
    if isinstance(raw, (list, tuple, set)):
        items = [str(x) for x in raw]
    else:
        items = _SPLIT.split(str(raw))
    return [t.strip() for t in items if t and t.strip()]


def _suggest(tok: str, amap: dict) -> str:
    near = difflib.get_close_matches(norm(tok), list(amap), n=3, cutoff=0.6)
    return f" Có phải: {', '.join(near)}?" if near else ""


def resolve_targets(values, cat: dict) -> tuple:
    """`--target` lặp được: `nguồn=giá trị` (theo nguồn) hoặc giá trị trần. → ({id nguồn: target}, [giá trị trần])."""
    amap = alias_map(cat)
    per_source: dict = {}
    bare: list = []
    for v in values or []:
        v = str(v).strip()
        if not v:
            continue
        left, eq, right = v.partition("=")
        hit = amap.get(norm(left)) if eq else None
        if hit and hit[0] == "source" and right.strip():
            per_source[hit[1]] = right.strip()
        else:
            bare.append(v)
    return per_source, bare


def resolve_sources(raw, cat: dict, allow_restricted=(), targets=None, bare_targets=()) -> tuple:
    """→ (ids theo thứ tự yêu cầu, nguồn bị loại kèm lý do, {id: target}).

    Tên không nhận diện = DispatchError (kèm gợi ý). Trước đây chỉ là cảnh báo trong JSON nên kế hoạch tụt về mode
    'direct' mà người gọi không hay biết nguồn user yêu cầu đã rơi mất."""
    amap = alias_map(cat)
    srcs = cat["sources"]
    tokens = parse_tokens(raw)
    if not tokens:
        raise DispatchError("thiếu --sources (danh sách nguồn, tên nhóm như 'paid ads' / 'aso', hoặc 'all')")
    if len(tokens) == 1 and norm(tokens[0]) in _ALL_WORDS:
        entries = [("source", sid) for sid, m in srcs.items() if m.get("in_all", True) and not m.get("restricted")]
    else:
        entries, unknown = [], []
        for tok in tokens:
            hit = amap.get(norm(tok))
            if hit:
                entries.append(hit)
                continue
            pieces = tok.split()                     # "meta tiktok" (không dấu phẩy) → hai nguồn
            sub = [amap.get(norm(p)) for p in pieces] if len(pieces) > 1 else []
            if sub and all(sub):
                entries += sub
            else:
                unknown.append(tok)
        if unknown:
            hints = "".join(f" '{u}'→{_suggest(u, amap) or ' (không có gợi ý)'}" for u in unknown)
            raise DispatchError(f"không nhận diện nguồn: {', '.join(unknown)}.{hints} Hợp lệ: {', '.join(srcs)} "
                                f"(+ alias, nhóm: {', '.join((cat.get('groups') or {}))}, hoặc 'all'). "
                                "KHÔNG bỏ qua nguồn user đã yêu cầu — sửa tên hoặc hỏi lại user.")
    ordered: list = []
    for kind, ident in entries:
        members = (cat.get("groups") or {}).get(ident, {}).get("sources", []) if kind == "group" else [ident]
        for sid in members:
            if sid not in ordered:
                ordered.append(sid)

    allowed = set()
    for a in allow_restricted:
        hit = amap.get(norm(a))
        allowed.add(hit[1] if hit and hit[0] == "source" else norm(a))
    targets = dict(targets or {})
    need_target = [sid for sid in ordered if srcs[sid].get("needs_target") and sid not in targets]
    bare = [b for b in (bare_targets or []) if b]
    if bare:
        if len(need_target) == 1 and len(bare) == 1:
            targets[need_target[0]] = bare[0]
        elif len(need_target) > 1:
            raise DispatchError(f"--target trần mơ hồ vì {len(need_target)} nguồn cần target ({', '.join(need_target)}) — "
                                "ghi dạng `nguồn=giá trị`, vd --target \"drive=folder:abc\" --target \"meta_organic=#tag\"")
        elif not need_target:
            raise DispatchError(f"--target '{bare[0]}' không thuộc nguồn nào được yêu cầu (không nguồn nào cần target) — "
                                "bỏ --target, hoặc thêm nguồn cần target, hoặc ghi dạng `nguồn=giá trị`")
        else:
            raise DispatchError(f"có {len(bare)} --target trần cho một nguồn — ghi dạng `nguồn=giá trị`")

    ids: list = []
    excluded: list = []
    for sid in ordered:
        meta = srcs[sid]
        if meta.get("restricted") and sid not in allowed:
            excluded.append({"source": sid, "product": "", "kind": "restricted", "why": (
                "BỊ CẤM endpoint theo CLAUDE.md (§Dữ liệu & chất lượng đầu ra): chỉ dùng khi user ĐÍCH DANH yêu cầu "
                f"nguồn này trong lượt hiện tại — khi đó chạy lại kèm --allow-restricted {sid}. Thiếu số thì báo thiếu.")})
            continue
        if meta.get("needs_target") and sid not in targets:
            excluded.append({"source": sid, "product": "", "kind": "needs_target", "why": (
                "nguồn này cần TARGET cụ thể (folder/file ID, danh sách app, hashtag/kênh, thread) — "
                f"chạy lại kèm --target \"{sid}=<...>\"")})
            continue
        ids.append(sid)
    return ids, excluded, targets


# ───────────────────────────────────────── đọc năng lực sản phẩm ─────────────────────────────────────────

def _run_json(cmd: list, product: str) -> tuple:
    env = dict(os.environ, PROJECT_CODE=product, PYTHONIOENCODING="utf-8")
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          env=env, stdin=subprocess.DEVNULL)
    out = proc.stdout or ""
    try:
        first = min(i for i in (out.find("{"), out.find("[")) if i >= 0)
        last = max(out.rfind("}"), out.rfind("]"))
        return json.loads(out[first: last + 1]), proc
    except ValueError:
        tail = (proc.stderr or out).strip().splitlines()
        raise DispatchError(f"{Path(cmd[1]).name} lỗi cho sản phẩm '{product}': {tail[-1] if tail else 'không có đầu ra'} "
                            f"(chạy tay: {' '.join(cmd[1:])})")


def inspect_product(code: str, markets_req: str = "", platforms_req: str = "", check_access: bool = True) -> dict:
    """Thông tin một sản phẩm để dựng kế hoạch: thị trường (cổng ô năng lực), trạng thái từng nguồn (thẻ truy cập).

    Cổng ô năng lực ở đây CHỈ cho biết thị trường/ô để ghi vào prompt và caveats — KHÔNG phải điều kiện để kéo: nó là cổng
    của việc ĐỌC SỐ ('phân tích sẽ đọc rỗng và trông như giảm về 0'), còn kéo chính là việc làm cho số xuất hiện. Dùng nó
    làm cổng cho việc kéo là kết luận sai với 10/15 sản phẩm đang hoạt động (chưa khai thị trường) và với mọi sản phẩm
    mới chưa có file nào (đo 08/11/2026)."""
    info: dict = {"code": code, "markets_declared": False, "cells": [], "dropped": [], "access": None, "notes": []}
    cmd = [sys.executable, str(ROOT / "scripts" / "product_readiness.py"), "--product", code, "--cells", "--json"]
    if markets_req:
        cmd += ["--markets", ",".join(parse_tokens(markets_req))]
    if platforms_req:
        cmd += ["--platforms", ",".join("Android" if p.strip().lower() == "adr" else p.strip() for p in parse_tokens(platforms_req))]
    gate, _proc = _run_json(cmd, code)
    info["cells"], info["dropped"] = gate.get("cells") or [], gate.get("dropped") or []
    try:
        import product_readiness as pr
        info["markets_declared"] = bool(pr.markets_for(code))
    except Exception:                                  # không import được → suy từ kết quả cổng
        info["markets_declared"] = bool(info["cells"]) or any("chưa khai" not in str(d.get("why", "")) for d in info["dropped"])
    if check_access:
        try:
            card, _p = _run_json([sys.executable, str(ROOT / "scripts" / "data_access.py"), "--product", code, "--json"], code)
            card = card[0] if isinstance(card, list) and card else card
            info["access"] = {c["key"]: c.get("state", "") for c in (card.get("cells") or []) if c.get("key")}
        except DispatchError as exc:
            info["notes"].append(f"không đọc được thẻ truy cập ({exc}) → không loại nguồn nào theo thẻ; agent sẽ tự đọc thẻ lúc chạy")
    return info


def inspect_products(codes: list, markets_req: str, platforms_req: str, check_access: bool = True) -> dict:
    if len(codes) == 1:
        return {codes[0]: inspect_product(codes[0], markets_req, platforms_req, check_access)}
    with ThreadPoolExecutor(max_workers=min(8, len(codes))) as pool:
        return dict(zip(codes, pool.map(lambda c: inspect_product(c, markets_req, platforms_req, check_access), codes)))


def applicability(meta: dict, info: dict, platform: str = "") -> tuple:
    """(áp dụng được?, lý do nếu không): nền tảng người gọi yêu cầu có thuộc nguồn không, rồi thẻ truy cập của sản phẩm."""
    plats = meta.get("platforms") or []
    if platform and plats and platform not in plats:
        return False, f"nguồn này chỉ phục vụ {'/'.join(plats)}, người gọi yêu cầu --platform {platform} — không có gì để kéo"
    key = meta.get("access_key") or ""
    access = info.get("access")
    if not key or access is None:
        return True, ""
    state = access.get(key)
    if state is None or state in ACCESS_OK:
        return True, ""
    return False, ACCESS_WHY.get(state, f"thẻ truy cập báo '{state}' cho khoá '{key}'")


def markets_of(info: dict, markets_req: str) -> tuple:
    """(danh sách thị trường cho prompt, ghi chú). Thị trường user yêu cầu mà sản phẩm không vận hành = loại + ghi chú."""
    req = [m.strip().upper() for m in parse_tokens(markets_req)]
    if info.get("markets_declared"):
        markets = sorted({str(c["market"]).upper() for c in info.get("cells") or []})
        if req and not markets:
            why = "; ".join(f"{d.get('market') or '—'}×{d.get('platform') or '—'}: {d.get('why', '')}" for d in info.get("dropped") or [])
            raise DispatchError(f"sản phẩm {info['code']}: mọi thị trường user yêu cầu ({', '.join(req)}) đều bị cổng loại — "
                                f"báo 'không áp dụng', KHÔNG viết 'bằng 0'. Lý do: {why}")
        return markets, ""
    if req:
        return req, (f"{info['code']} chưa khai thị trường trong config/projects.json (markets) → không kiểm được "
                     f"{', '.join(req)}; kéo đúng thị trường user yêu cầu")
    return [], ""


# ───────────────────────────────────────── prompt ─────────────────────────────────────────

def _cells_dropped_line(dropped: list) -> str:
    if not dropped:
        return ""
    shown = [f"{d.get('market') or '—'}×{d.get('platform') or '—'} ({d.get('why', '')})" for d in dropped[:8]]
    more = f" … +{len(dropped) - 8} ô nữa" if len(dropped) > 8 else ""
    return "Ô bị cổng năng lực loại — KHÔNG kéo riêng cho các ô này, ghi vào caveats: " + "; ".join(shown) + more


def _access_clause(meta: dict, product: str) -> str:
    """Câu dặn đọc thẻ truy cập. Khoá của thẻ KHÔNG trùng tên nguồn (aso_ios → asc, aso_android → play) — prompt cũ để
    `<khoá>` trống nên agent gọi `--source aso_ios` và thẻ báo 'chưa khai' (agent thử thật 08/11/2026 phải tự mò khoá đúng)."""
    key = meta.get("access_key", "")
    if key:
        return f"chìa/ID: `python scripts/data_access.py --product {product} --source {key}`"
    return "nguồn này không cần chìa theo thẻ truy cập (keyless), bỏ qua `data_access.py`"


def _sub(text: str, ctx: dict) -> str:
    return (text.replace("{product}", ctx["product"]).replace("{products}", ",".join(ctx.get("catalog_products") or [ctx["product"]]))
            .replace("{today}", ctx["today"]))


def _period_line(meta: dict, ctx: dict) -> str:
    if ctx["period"]:
        return ctx["period"]
    kind = meta.get("period_default", "to_today")
    if kind == "closed_month":
        return "[không cấp → tháng đã đóng gần nhất]"
    if kind == "snapshot":
        return f"[không cấp → ảnh chụp hôm nay {ctx['today']}]"
    return (f"[không cấp → bù PHẦN THIẾU: từ ngày sau mốc phủ gần nhất (đọc sổ độ phủ / Data Registry) tới hôm nay {ctx['today']}; "
            "KHÔNG tự cắt ở cuối tháng đã đóng — nguồn này cập nhật theo ngày]")


def build_prompt(cat: dict, sid: str, ctx: dict) -> str:
    meta = cat["sources"][sid]
    markets = ", ".join(ctx["markets"]) if ctx["markets"] else "[mặc định theo registry của nguồn]"
    product = ctx["product"]
    multi = ctx.get("catalog_products")
    scope = [
        "=== SCOPE (do điều phối cấp — KHÔNG hỏi lại user) ===",
        (f"Sản phẩm: {', '.join(multi)} — một lượt kéo cho cả danh mục theo đường `--all-products`." if multi
         else f"Sản phẩm: {product} — mọi đường dẫn `Raw Data/`… là của sản phẩm này (products/{product}/…); KHÔNG mượn dữ liệu sản phẩm khác."),
        f"MỌI lệnh kéo phải mang `--product {product}` (hoặc `PROJECT_CODE={product}` đứng trước lệnh) — strict_product_scope đang bật.",
        f"NGUỒN CẦN KÉO (đúng 1 nguồn này): {sid} — {meta['label']}",
        f"Period: {_period_line(meta, ctx)}",
        f"Market(s): {markets}",
        f"Platform: {ctx['platform'] or '[mặc định theo nguồn]'}",
    ]
    if ctx.get("target"):
        scope.append(f"Target: {ctx['target']}")
    dropped = _cells_dropped_line(ctx.get("cells_dropped") or [])
    if dropped:
        scope.append(dropped)
    if ctx.get("market_note"):
        scope.append("Lưu ý thị trường: " + ctx["market_note"])
    scope += [
        f"Handoff gợi ý: {meta.get('handoff', '')} · Yêu cầu bởi: {ctx['requested_by']}",
        "=================================================",
    ]
    registry = meta.get("registry", "mục của nguồn")
    if ctx.get("preflight_only"):
        task = PREFLIGHT_TASK.format(product=product, sid=sid, registry=registry, access=_access_clause(meta, product))
    else:
        lines = [
            f"NHIỆM VỤ — kéo + land + verify nguồn này theo quy tắc của source-extractor. Đọc `Quy ước chung` + {registry} của "
            f".claude/skills/extractor/references/source-registry.md; {_access_clause(meta, product)}; luôn `--help` xác nhận flag.",
        ]
        if meta.get("merge_group"):
            lines.append(
                "- KHÔNG chạy bước gộp `clean_paid_ads.py` (vòng điều phối gộp MỘT lần sau khi cả nhóm xong). Kéo xong đọc mục kênh "
                "của bạn trong `Raw Data/UA/Paid Ads/_pull_coverage.json`: `gap_pct` > 1% hoặc `KHÔNG ĐỐI CHIẾU ĐƯỢC` → 'partial' + caveat.")
        if multi and meta.get("catalog_hint"):
            lines.append("- " + _sub(meta["catalog_hint"], ctx))
        if meta.get("hint"):
            lines.append("- " + _sub(meta["hint"], ctx))
        lines.append("Lệnh dự kiến > 90 giây: đặt `timeout: 600000` (mặc định chỉ 120 giây, quá hạn là đứt giữa chừng); > 8 phút: chạy nền hoặc bỏ bước + ghi caveat (quy tắc 11 của source-extractor).")
        lines.append("Bạn chạy ĐỒNG THỜI với agent nguồn khác — chỉ đụng nguồn của mình. KHÔNG AskUserQuestion, KHÔNG phân tích.")
        task = "\n".join(lines)
    return "\n".join([PROMPT_HEAD, "\n".join(scope), "", task, RETURN_LINE])


def build_merge_prompt(product: str, label: str, run: str, ids: list) -> str:
    return "\n".join([
        f"Bước GỘP của fan-out extractor (source-extractor): {label}.",
        f"Sản phẩm: {product} — mọi đường dẫn hiểu là của sản phẩm này; KHÔNG mượn dữ liệu sản phẩm khác.",
        f"Các kênh vừa được kéo xong (song song): {', '.join(ids)}.",
        f"Việc DUY NHẤT: chạy `{run}` ĐÚNG MỘT LẦN, rồi `{run} --check` để xác nhận file gộp phủ tới ngày mới nhất của "
        "từng kênh. Kênh nào blocked/failed/partial (xem trạng thái đính kèm bên dưới) thì ghi caveat "
        "'file gộp thiếu <kênh>' — vẫn chạy gộp, KHÔNG bỏ bước.",
        "KHÔNG kéo dữ liệu mới, KHÔNG AskUserQuestion, KHÔNG phân tích.",
        RETURN_LINE,
    ])


# ───────────────────────────────────────── kế hoạch ─────────────────────────────────────────

def build_plan(*, products, sources, cat: dict, infos: dict, period: str = "", markets_req: str = "",
               platform: str = "", targets=None, bare_targets=(), requested_by: str = "extractor",
               allow_restricted=(), preflight_only: bool = False, today: str = "") -> dict:
    products = [products] if isinstance(products, str) else list(products)
    if not products:
        raise DispatchError("thiếu sản phẩm (--product <MÃ> hoặc --products <MÃ,MÃ|active|all>)")
    today = today or date.today().isoformat()
    period = normalize_period(period)
    platform = normalize_platform(platform)
    ids, excluded, target_of = resolve_sources(sources, cat, allow_restricted, targets, bare_targets)
    srcs = cat["sources"]
    multi = len(products) > 1

    def aid(product: str, sid: str, shared: bool) -> str:
        if not multi:
            return sid
        return f"ALL:{sid}" if shared else f"{product}:{sid}"

    market_info: dict = {}
    notes: list = []
    for p in products:
        info = infos[p]
        market_info[p] = markets_of(info, markets_req)
        if market_info[p][1]:
            notes.append(market_info[p][1])
        notes += [f"{p}: {n}" for n in info.get("notes") or []]

    def ctx_for(p: str, sid: str, catalog_products=None) -> dict:
        markets, market_note = market_info[p]
        return {"product": p, "period": period, "markets": markets, "market_note": market_note, "platform": platform,
                "target": target_of.get(sid, ""), "requested_by": requested_by, "preflight_only": preflight_only,
                "cells_dropped": infos[p].get("dropped") or [], "catalog_products": catalog_products, "today": today}

    agents: list = []

    def add_agent(p: str, sid: str, shared: bool = False, catalog_products=None) -> None:
        meta = srcs[sid]
        agents.append({
            "id": aid(p, sid, shared), "source": sid, "product": p, "label": meta["label"],
            "handoff": meta.get("handoff", ""), "merge_group": meta.get("merge_group", ""),
            "weight": int(meta.get("weight", 20)), "expects_dry_run": bool(meta.get("expects_dry_run")) or preflight_only,
            "description": f"Kéo {sid} ({', '.join(catalog_products) if catalog_products else p})",
            "subagent_type": AGENT_TYPE,
            "prompt": build_prompt(cat, sid, ctx_for(p, sid, catalog_products)),
        })

    for sid in ids:
        meta = srcs[sid]
        scope = meta.get("scope", "product")
        ok_products = []
        for p in products:
            ok, why = applicability(meta, infos[p], platform)
            if ok:
                ok_products.append(p)
            else:
                excluded.append({"source": sid, "product": p, "kind": "not_applicable", "why": why})
        if not ok_products:
            continue
        if scope == "global":
            add_agent(ok_products[0], sid, shared=True)
        elif scope == "catalog" and len(ok_products) >= 2:
            add_agent(ok_products[0], sid, shared=True, catalog_products=ok_products)
        else:
            for p in ok_products:
                add_agent(p, sid)

    if not agents:
        why = "; ".join(f"{(e['product'] + ':') if e['product'] else ''}{e['source']}: {e['why']}" for e in excluded)
        raise DispatchError("không có nguồn nào kéo được — báo 'không áp dụng / chưa nối', KHÔNG viết 'bằng 0'. " + why)

    order = {p: i for i, p in enumerate(products)}
    agents.sort(key=lambda a: (-a["weight"], order.get(a["product"], 0), a["source"]))

    merge: list = []
    for gid, g in (cat.get("merge_groups") or {}).items():
        if preflight_only:
            break
        for p in products:
            members = [a["id"] for a in agents if a["merge_group"] == gid and
                       (a["product"] == p or a["id"].startswith("ALL:") and a["source"] in srcs
                        and p in _catalog_products_of(a, products, infos, srcs, platform))]
            if members:
                run = g["run"].replace("{product}", p)
                merge.append({"id": g["id"] if not multi else f"{p}:{g['id']}", "product": p, "label": f"{g['label']} ({p})" if multi else g["label"],
                              "after": members, "run": run, "why": g["why"],
                              "prompt": build_merge_prompt(p, g["label"], run, members)})

    after_all: list = []
    if not preflight_only:
        for p in products:
            if any(a["source"] == "ga4" and a["product"] == p for a in agents):
                after_all.append({
                    "id": "ga4_real" if not multi else f"{p}:ga4_real", "product": p, "ask_user": True, "blocking": True,
                    "run": f"python scripts/bq_extract.py --product {p} --period <kỳ>",
                    "note": "Agent ga4 CHỈ dry-run (ước lượng $0). Muốn kéo thật: AskUserQuestion duyệt chi phí rồi chạy lệnh này ở "
                            "main loop — hook bq_query_guard sẽ hỏi lại nếu vượt ngưỡng; đừng bỏ bước hỏi vì 'đã có hook'."})
        pulled = [p for p in products if any(a["product"] == p for a in agents)]
        after_all.append({
            "id": "data_registry_scan", "product": ",".join(pulled), "ask_user": False, "blocking": False,
            "run": f"python scripts/for_each_product.py --products {','.join(pulled)} -- python scripts/data_registry_scan.py",
            "note": "Nhận dữ liệu thô mới → quét lại sổ Data Registry (CLAUDE.md §Git). Chạy sau khi mọi agent + bước gộp xong."})
        for p in pulled:
            after_all.append({
                "id": "coverage_check" if not multi else f"{p}:coverage_check", "product": p, "ask_user": False, "blocking": False,
                "run": f"python scripts/refresh_data.py --product {p} --check",
                "note": "Bảng độ phủ quét CẢ sản phẩm (mọi nhóm định kỳ), nên exit≠0 KHÔNG có nghĩa lượt kéo này hỏng — nguồn ngoài yêu cầu "
                        "có thể đang tụt từ trước. Chỉ ĐỌC dòng của các nguồn vừa kéo: nguồn đó tụt/CỤT thì xử hoặc nêu trong caveat; "
                        "dòng của nguồn khác chỉ cần 1 câu nếu liên quan. Paid ads: mở thêm Raw Data/UA/Paid Ads/_pull_coverage.json "
                        "(gap_pct > 1% → nêu trong giới hạn)."})

    n = len(agents)
    expect = [a["id"] for a in agents]
    if n > BIG_PLAN_AGENTS:
        notes.append(
            f"Kế hoạch có {n} agent — công cụ chỉ chạy đồng thời một số agent (phần dư xếp hàng) và mỗi agent tốn token. Nhóm định kỳ "
            "(paid ads · ASO · review · FX · Power BI) cho nhiều sản phẩm: dùng `python scripts/for_each_product.py --products <…> "
            "--jobs 4 -- python scripts/refresh_data.py` (script song song, không tốn agent; mã sản phẩm do for_each_product truyền); chỉ fan-out agent cho nguồn "
            "ngoài nhóm hoặc khi cần cửa sổ ngày / thị trường cụ thể.")
    if n >= 2:
        mode = "fanout"
        launch = (f"FAN-OUT {n} agent: trong MỘT message duy nhất gửi {n} tool call Agent (subagent_type={AGENT_TYPE}), mỗi call dùng "
                  f"`description` + `prompt` của agents[i] NGUYÊN VĂN, theo ĐÚNG thứ tự mảng (agent nặng đứng trước — công cụ chỉ chạy "
                  "đồng thời một số agent, phần dư xếp hàng nên nguồn nặng phải vào trước). CẤM: gọi lần lượt từng agent, đợi agent này "
                  "xong mới phóng agent kia, tự chạy lệnh pull của các nguồn này, chèn tool call khác vào giữa, nối lệnh pull bằng ; hoặc &&. "
                  f"Sau khi phóng: ĐỢI ĐỦ {n} kết quả (`expect`) — agent có thể chạy nền và báo qua thông báo, mỗi agent có thể báo nhiều lần "
                  "nên đếm theo id, không theo số thông báo; không đoán, không polling, không đọc tệp đầu ra của agent. Rồi: "
                  + ("chạy `merge` đúng 1 lần mỗi sản phẩm → " if merge else "") + "chạy `after_all` theo thứ tự → duyệt status + caveats + "
                  "needs_user từng agent (đừng chỉ tin status tổng; agent không trả JSON hợp lệ = nguồn đó CHƯA kéo) → báo bảng kết quả, "
                  "kể cả mục `excluded` (nguồn bị loại kèm lý do) → mời bàn giao skill phân tích.")
    else:
        mode = "direct"
        launch = ("Chỉ 1 agent áp dụng → chạy TRỰC TIẾP ở main loop theo source-registry.md (khỏi fan-out). "
                  "agents[0].prompt chỉ để dùng khi muốn giao cho một agent. Đọc `excluded`: nguồn bị loại phải vào báo cáo kết quả.")
    shown_markets = sorted({m for p in products for m in market_info[p][0]})
    return {
        "ok": True,
        "mode": mode,
        "product": products[0] if not multi else ",".join(products),
        "products": products,
        "scope_echo": {"products": products, "requested": ids, "period": period or None, "markets": shown_markets,
                       "markets_requested": parse_tokens(markets_req) or None, "platform": platform or None,
                       "targets": target_of or None, "requested_by": requested_by, "preflight_only": preflight_only,
                       "today": today},
        "launch": launch,
        "expect": expect,
        "agents": agents,
        "merge": merge,
        "after_all": after_all,
        "cells_dropped": [dict(d, product=p) for p in products for d in (infos[p].get("dropped") or [])],
        "unknown_sources": [],
        "excluded": excluded,
        "notes": notes,
    }


def _catalog_products_of(agent: dict, products: list, infos: dict, srcs: dict, platform: str = "") -> list:
    """Sản phẩm mà một agent 'catalog' (id ALL:<nguồn>) phủ: mọi sản phẩm áp dụng được nguồn đó."""
    meta = srcs[agent["source"]]
    if meta.get("scope") != "catalog":
        return []
    return [p for p in products if applicability(meta, infos[p], platform)[0]]


def render_text(plan: dict) -> str:
    n = len(plan["agents"])
    out = [f"MODE {plan['mode'].upper()} · sản phẩm {', '.join(plan['products'])} · {n} agent",
           f"thị trường: {', '.join(plan['scope_echo']['markets']) or '[mặc định theo từng nguồn]'}",
           "", plan["launch"], ""]
    for note in plan["notes"]:
        out.append(f"LƯU Ý: {note}")
    if plan["cells_dropped"]:
        out.append("Ô bị loại: " + _cells_dropped_line(plan["cells_dropped"]).split(": ", 1)[-1])
    for e in plan["excluded"]:
        out.append(f"LOẠI {(e['product'] + ':') if e['product'] else ''}{e['source']}: {e['why']}")
    for i, a in enumerate(plan["agents"], 1):
        out += ["", f"═══ AGENT {i}/{n}: {a['id']} ═══", f"description: {a['description']}",
                f"subagent_type: {a['subagent_type']}", "prompt:", a["prompt"]]
    for m in plan["merge"]:
        out += ["", f"═══ SAU KHI {', '.join(m['after'])} XONG ═══", f"{m['label']}: {m['run']}", m["why"]]
    for s in plan["after_all"]:
        flag = "   (HỎI user trước)" if s["ask_user"] else ("" if s.get("blocking", True) else "   (tham khảo, không chặn)")
        out += ["", f"═══ AFTER_ALL {s['id']} ═══", s["run"] + flag, s["note"]]
    return "\n".join(out)


# ───────────────────────────────────────── tự kiểm ─────────────────────────────────────────

def selftest() -> int:
    ok = total = 0

    def check(label: str, cond: bool, detail: str = "") -> None:
        nonlocal ok, total
        total += 1
        if cond:
            ok += 1
        else:
            print(f"  ✗ {label} {detail}")

    def raises(fn) -> str:
        try:
            fn()
        except DispatchError as exc:
            return str(exc)
        return ""

    cat = load_catalog()
    ALL_OK = {k: "NỐI" for k in ("powerbi", "asc", "play", "google_ads", "asa", "meta_ads", "tiktok_ads", "ga4")}

    def info(code, markets=("M1", "M2"), declared=True, access=None, dropped=()):
        cells = [{"market": m, "platform": p} for m in markets for p in ("iOS", "Android")] if declared else []
        return {"code": code, "markets_declared": declared, "cells": cells, "dropped": list(dropped),
                "access": dict(ALL_OK) if access is None else access, "notes": []}

    def plan(sources, products=("XX",), infos=None, **kw):
        products = list(products)
        infos = infos or {p: info(p) for p in products}
        base = dict(products=products, sources=sources, cat=cat, infos=infos, today="2026-11-08")
        base.update(kw)
        return build_plan(**base)

    # 1. giải tên: hoa/thường, gạch ngang/dưới/khoảng trắng, alias, dấu tiếng Việt
    ids, exc, _t = resolve_sources("Meta Ads, tiktok-ads, ASC, tt_ads, fb", cat)
    check("tên viết khác kiểu vẫn nhận (hoa/thường, gạch, khoảng trắng), bỏ trùng", ids == ["meta_ads", "tiktok_ads", "aso_ios"], f"({ids})")
    ids, _e, _t = resolve_sources("meta tiktok", cat)
    check("hai nguồn cách nhau khoảng trắng (không dấu phẩy)", ids == ["meta_ads", "tiktok_ads"], f"({ids})")
    ids, _e, _t = resolve_sources("paid ads, aso", cat)
    check("tên nhóm: 'paid ads' = 4 kênh, 'aso' = iOS + Android", ids == ["google_ads", "asa", "meta_ads", "tiktok_ads", "aso_ios", "aso_android"], f"({ids})")
    msg = raises(lambda: resolve_sources("meta_ads,bogus_src", cat))
    check("tên lạ → DỪNG kèm lời giải thích (không lặng lẽ bỏ nguồn)", "bogus_src" in msg and "KHÔNG bỏ qua" in msg)
    msg = raises(lambda: resolve_sources("tiktock", cat))
    check("tên gõ sai → gợi ý nguồn gần nhất", "tiktok" in msg, f"({msg[:120]})")
    check("thiếu --sources → DỪNG", bool(raises(lambda: resolve_sources("", cat))))
    # 2. 'all'
    a1, _e, _t = resolve_sources("all", cat)
    a2, _e, _t = resolve_sources("Tất cả", cat)
    check("'all' = 'Tất cả'", a1 == a2 and a1)
    check("'all' không có nguồn bị cấm / cần target / chạy riêng",
          not {"sensortower", "apptweak", "drive", "meta_organic", "research_voice", "asa_portfolio", "applovin", "singular"} & set(a1))
    check("'all' có đủ nguồn định kỳ", {"powerbi", "aso_ios", "aso_android", "google_ads", "asa", "meta_ads", "tiktok_ads", "ga4", "reviews", "fx", "market_trends"} <= set(a1))
    # 3. nguồn bị cấm / cần target
    ids, exc, _t = resolve_sources("sensortower,fx", cat)
    check("nguồn bị cấm bị LOẠI kèm lý do", ids == ["fx"] and exc and exc[0]["source"] == "sensortower")
    ids, exc, _t = resolve_sources("sensortower,fx", cat, allow_restricted=["sensor-tower"])
    check("được cho phép tường minh thì vào (nhận cả alias)", ids == ["sensortower", "fx"] and not exc)
    ids, exc, _t = resolve_sources("drive,fx", cat)
    check("nguồn cần target thiếu target thì bị loại", ids == ["fx"] and exc[0]["source"] == "drive")
    ids, exc, t = resolve_sources("drive,fx", cat, bare_targets=["folder:abc"])
    check("một target trần + đúng một nguồn cần target → gán đúng nguồn đó", ids == ["drive", "fx"] and t == {"drive": "folder:abc"})
    check("target trần mơ hồ khi ≥2 nguồn cần target → DỪNG", bool(raises(lambda: resolve_sources("drive,meta_organic", cat, bare_targets=["x"]))))
    check("target trần mà không nguồn nào cần → DỪNG (không chép bừa vào mọi agent)", bool(raises(lambda: resolve_sources("fx,meta_ads", cat, bare_targets=["x"]))))
    per, bare = resolve_targets(["drive=folder:abc", "meta-organic=#tag", "lẻ"], cat)
    check("--target theo nguồn (nhận alias) + giá trị trần tách riêng", per == {"drive": "folder:abc", "meta_organic": "#tag"} and bare == ["lẻ"])
    p = plan("drive,meta_organic,fx", targets=per)
    tg = {a["source"]: a["prompt"] for a in p["agents"]}
    check("target chỉ vào ĐÚNG agent cần nó", "Target: folder:abc" in tg["drive"] and "Target: #tag" in tg["meta_organic"] and "Target:" not in tg["fx"])

    # 4. fanout vs direct, thứ tự theo độ nặng
    p = plan("fx,meta_ads,tiktok_ads,aso_ios")
    check("≥2 agent → fanout, MỖI NGUỒN MỘT agent, nặng xếp trước",
          p["mode"] == "fanout" and [a["id"] for a in p["agents"]] == ["meta_ads", "tiktok_ads", "aso_ios", "fx"], f"({[a['id'] for a in p['agents']]})")
    check("expect liệt kê đủ id agent phải đợi", p["expect"] == [a["id"] for a in p["agents"]])
    check("1 nguồn → mode direct", plan("fx")["mode"] == "direct")
    # 5. prompt
    check("dòng đầu mỗi prompt có 'source-extractor' (cổng hook nhận phiên con)", all(a["prompt"].splitlines()[0] == PROMPT_HEAD for a in p["agents"]))
    check("prompt mang mã sản phẩm + dặn mọi lệnh kèm --product", all("Sản phẩm: XX" in a["prompt"] and "`--product XX`" in a["prompt"] for a in p["agents"]))
    check("mỗi prompt đúng MỘT nguồn", all(a["prompt"].count("NGUỒN CẦN KÉO") == 1 and f"nguồn này): {a['source']} " in a["prompt"] for a in p["agents"]))
    check("prompt dặn tin nhắn cuối là một khối JSON", all("MỘT khối JSON duy nhất" in a["prompt"] for a in p["agents"]))
    check("prompt ngắn (< 2000 ký tự — main loop phải chép nguyên văn N bản)", all(len(a["prompt"]) < 2000 for a in p["agents"]), f"({[len(a['prompt']) for a in p['agents']]})")
    check("không còn câu 'đã validated' sai sự thật", all("đã validated" not in a["prompt"] for a in p["agents"]))
    check("period mặc định paid ads = TỚI HÔM NAY (không cắt ở cuối tháng đã đóng)", "tới hôm nay 2026-11-08" in [a for a in p["agents"] if a["id"] == "meta_ads"][0]["prompt"])
    check("period mặc định ga4 = tháng đã đóng, market_trends = ảnh chụp hôm nay",
          "tháng đã đóng" in [a for a in plan("ga4,fx")["agents"] if a["id"] == "ga4"][0]["prompt"]
          and "ảnh chụp hôm nay 2026-11-08" in [a for a in plan("market_trends,fx")["agents"] if a["id"] == "market_trends"][0]["prompt"])
    check("period user cấp được giữ nguyên văn", "Period: 2026-10" in plan("fx,asa", period="2026-10")["agents"][0]["prompt"])
    # 6. thị trường: sản phẩm chưa khai thị trường vẫn kéo được (cổng ô không chặn việc kéo)
    p = plan("meta_ads,tiktok_ads", infos={"XX": info("XX", declared=False)})
    check("sản phẩm CHƯA khai thị trường vẫn dựng được kế hoạch", p["mode"] == "fanout" and "mặc định theo registry" in p["agents"][0]["prompt"])
    p = plan("meta_ads,aso_ios", infos={"XX": info("XX", declared=True, dropped=[{"market": "M3", "platform": "iOS", "why": "x"}])})
    check("ô bị cổng loại đi vào prompt + cells_dropped (không chặn)", all("M3×iOS" in a["prompt"] for a in p["agents"]) and p["cells_dropped"])
    p = plan("meta_ads,fx", markets_req="ZZ,yy", infos={"XX": info("XX", declared=False)})
    check("thị trường yêu cầu mà sản phẩm chưa khai → kéo đúng thị trường đó + ghi chú", "ZZ, YY" in p["agents"][0]["prompt"] and p["notes"])
    bad = info("XX", declared=True, dropped=[{"market": "ZZ", "platform": "iOS", "why": "không vận hành"}])
    bad["cells"] = []
    check("sản phẩm đã khai thị trường mà MỌI thị trường yêu cầu bị loại → DỪNG", bool(raises(lambda: plan("meta_ads,fx", markets_req="ZZ", infos={"XX": bad}))))
    # 7. thẻ truy cập: nguồn chưa nối bị loại, không phóng agent vô ích
    acc = dict(ALL_OK, play="CHƯA NỐI", google_ads="THIẾU CHÌA", asa="KHÔNG ÁP DỤNG", ga4="LỆCH KHAI BÁO", meta_ads="SẴN SÀNG")
    p = plan("aso_android,reviews,google_ads,asa,ga4,meta_ads,tiktok_ads", infos={"XX": info("XX", access=acc)})
    check("nguồn CHƯA NỐI / THIẾU CHÌA / KHÔNG ÁP DỤNG / LỆCH bị loại, SẴN SÀNG vẫn chạy",
          sorted(a["id"] for a in p["agents"]) == ["meta_ads", "tiktok_ads"] and {e["source"] for e in p["excluded"]} == {"aso_android", "reviews", "google_ads", "asa", "ga4"},
          f"({[a['id'] for a in p['agents']]})")
    check("lý do loại nêu đúng trạng thái thẻ", any("THIẾU CHÌA" in e["why"] for e in p["excluded"]) and any("CHƯA NỐI" in e["why"] for e in p["excluded"]))
    check("mọi nguồn bị loại → DỪNG kèm lý do", bool(raises(lambda: plan("aso_android,reviews", infos={"XX": info("XX", access=acc)}))))
    p = plan("fx,market_trends", infos={"XX": info("XX", access=acc)})
    check("nguồn keyless (tỷ giá, xu hướng) không phụ thuộc thẻ truy cập", len(p["agents"]) == 2)
    p = plan("meta_ads,tiktok_ads", infos={"XX": dict(info("XX"), access=None)})
    check("không đọc được thẻ → không loại nguồn nào (agent tự đọc thẻ)", len(p["agents"]) == 2)
    # 8. gộp paid ads + after_all
    p2 = plan("meta_ads,tiktok_ads,asa,google_ads,fx")
    check("đúng MỘT bước gộp paid ads, đợi bốn kênh", len(p2["merge"]) == 1 and set(p2["merge"][0]["after"]) == {"meta_ads", "tiktok_ads", "asa", "google_ads"})
    check("lệnh gộp mang mã sản phẩm", "--product XX" in p2["merge"][0]["run"])
    paid_prompts = [a["prompt"] for a in p2["agents"] if a["merge_group"]]
    check("agent kênh paid ads được dặn KHÔNG tự gộp", all("KHÔNG chạy bước gộp" in t for t in paid_prompts) and len(paid_prompts) == 4)
    check("nguồn ngoài nhóm không bị dặn chuyện gộp", all("KHÔNG chạy bước gộp" not in a["prompt"] for a in p2["agents"] if not a["merge_group"]))
    check("không có kênh paid thì không có bước gộp", plan("fx,aso_ios")["merge"] == [])
    check("AppLovin không kích hoạt bước gộp", plan("applovin,fx")["merge"] == [])
    p3 = plan("ga4,fx")
    ga = [s for s in p3["after_all"] if s["id"] == "ga4_real"]
    check("ga4 có bước hỏi duyệt, lệnh kéo thật mang --product", ga and ga[0]["ask_user"] and "--product XX" in ga[0]["run"])
    gp = [a for a in p3["agents"] if a["id"] == "ga4"][0]["prompt"]
    check("prompt ga4 cấm bỏ --dry-run và dặn --product", "KHÔNG bao giờ bỏ --dry-run" in gp and "bq_extract.py --product XX" in gp)
    cg = [s for s in p3["after_all"] if s["id"] == "coverage_check"]
    check("soi độ phủ là THAM KHẢO (không chặn) + có quét lại Data Registry",
          cg and cg[0]["blocking"] is False and any(s["id"] == "data_registry_scan" for s in p3["after_all"]))
    ac = [a for a in plan("aso_android,fx")["agents"] if a["id"] == "aso_android"][0]["prompt"]
    check("hint ASO Android đi đường GCS, cấm đường giao diện đã hỏng", "play_gcs_pull.py --product XX" in ac and "KHÔNG dùng play_console_export.py" in ac)
    check("hint Meta: placement/engagement chỉ khi được đòi", "24 phút" in [a for a in p["agents"] if a["id"] == "meta_ads"][0]["prompt"])
    # 9. preflight-only
    p4 = plan("meta_ads,tiktok_ads", preflight_only=True)
    check("preflight-only: chỉ soi, không gộp / ga4 / quét sổ", p4["merge"] == [] and p4["after_all"] == []
          and all("preflight-only" in a["prompt"] and "KHÔNG kéo dữ liệu thật" in a["prompt"] and a["expects_dry_run"] for a in p4["agents"]))
    # 10. nhiều sản phẩm
    infos3 = {c: info(c) for c in ("P1", "P2", "P3")}
    infos3["P3"] = info("P3", declared=False)
    pm = plan("paid ads,aso,fx,market_trends", products=["P1", "P2", "P3"], infos=infos3)
    idsm = [a["id"] for a in pm["agents"]]
    check("nhiều sản phẩm: id có tiền tố sản phẩm, trùng id = 0", len(idsm) == len(set(idsm)) and "P1:tiktok_ads" in idsm and "P3:aso_ios" in idsm, f"({idsm})")
    check("nguồn global (tỷ giá, xu hướng) chỉ MỘT agent cho cả kế hoạch", idsm.count("ALL:fx") == 1 and idsm.count("ALL:market_trends") == 1 and not [i for i in idsm if i.endswith(":fx") and i != "ALL:fx"])
    check("Meta kéo MỘT lượt cho cả danh mục (một agent, prompt có --all-products + đủ mã)",
          idsm.count("ALL:meta_ads") == 1 and not [i for i in idsm if i.endswith(":meta_ads") and i != "ALL:meta_ads"]
          and "--all-products --products P1,P2,P3" in [a for a in pm["agents"] if a["id"] == "ALL:meta_ads"][0]["prompt"])
    check("agent nặng nhất (Meta) đứng đầu hàng đợi", pm["agents"][0]["id"] == "ALL:meta_ads")
    check("mỗi sản phẩm có bước gộp riêng, đợi đúng kênh của nó + agent Meta dùng chung",
          len(pm["merge"]) == 3 and all("ALL:meta_ads" in m["after"] and f"{m['product']}:asa" in m["after"] for m in pm["merge"])
          and all(f"--product {m['product']}" in m["run"] for m in pm["merge"]))
    check("mỗi sản phẩm có bước soi độ phủ riêng + MỘT lần quét Data Registry cho cả danh sách",
          len([s for s in pm["after_all"] if s["id"].endswith("coverage_check")]) == 3
          and len([s for s in pm["after_all"] if s["id"] == "data_registry_scan"]) == 1
          and "--products P1,P2,P3" in [s for s in pm["after_all"] if s["id"] == "data_registry_scan"][0]["run"])
    prod_aso = [a for a in pm["agents"] if a["source"] == "aso_ios"]
    check("nguồn theo sản phẩm có một agent mỗi sản phẩm", sorted(a["product"] for a in prod_aso) == ["P1", "P2", "P3"])
    one_meta = plan("meta_ads,tiktok_ads", products=["P1", "P2"], infos={"P1": info("P1"), "P2": info("P2", access=dict(ALL_OK, meta_ads="CHƯA NỐI"))})
    check("Meta chỉ áp dụng cho MỘT sản phẩm → agent riêng của sản phẩm đó (không dùng --all-products)",
          "P1:meta_ads" in one_meta["expect"] and not any("--all-products" in a["prompt"] for a in one_meta["agents"]))
    check("sản phẩm bị loại nguồn vẫn ghi trong excluded kèm mã sản phẩm", any(e["product"] == "P2" and e["source"] == "meta_ads" for e in one_meta["excluded"]))
    big = plan("paid ads,aso,fx", products=[f"Q{i}" for i in range(1, 8)], infos={f"Q{i}": info(f"Q{i}") for i in range(1, 8)})
    check("kế hoạch quá lớn kèm lời khuyên đường script (for_each_product --jobs)", len(big["agents"]) > BIG_PLAN_AGENTS and any("for_each_product.py" in n and "--jobs" in n for n in big["notes"]))
    check("kế hoạch nhỏ không kèm lời khuyên đó", not plan("meta_ads,tiktok_ads")["notes"])
    # 11. JSON hoá + text
    check("kế hoạch JSON hoá được + bản text dựng được", bool(json.dumps(pm, ensure_ascii=False)) and "AGENT 1/" in render_text(pm) and "LOẠI" in render_text(one_meta))
    # 11b. kiểm định --period / --platform
    for good in ("2026-10", "2026-Q3", "2026-q3", "2026", "2026-10-01:2026-10-31", ""):
        check(f"period '{good}' hợp lệ", normalize_period(good) in (good, good.upper()))
    for badp in ("tháng 10", "2026-13", "2026-Q5", "2026-10-31:2026-10-01", "2026-02-30:2026-03-01", "10/2026"):
        check(f"period '{badp}' → DỪNG", bool(raises(lambda b=badp: normalize_period(b))))
    check("platform ios/ADR/both chuẩn hoá", normalize_platform("ios") == "iOS" and normalize_platform("ADR") == "Android" and normalize_platform("both") == "" and normalize_platform("") == "")
    check("platform lạ → DỪNG", bool(raises(lambda: normalize_platform("symbian"))))
    pp = plan("aso_ios,aso_android,meta_ads,fx", platform="android")
    check("--platform Android loại nguồn chỉ phục vụ iOS (kèm lý do), giữ nguồn không gắn nền tảng",
          sorted(a["id"] for a in pp["agents"]) == ["aso_android", "fx", "meta_ads"] and any(e["source"] == "aso_ios" and "iOS" in e["why"] for e in pp["excluded"]))
    check("--platform lọc xong không còn nguồn nào → DỪNG", bool(raises(lambda: plan("aso_ios,asa", platform="Android"))))
    check("kế hoạch dựng với period sai → DỪNG", bool(raises(lambda: plan("fx,asa", period="tháng 10"))))
    check("prompt nhắc timeout cho lệnh dài", all("timeout: 600000" in a["prompt"] for a in plan("meta_ads,tiktok_ads")["agents"]))
    # 12. danh mục: đủ trường, alias không đụng nhau, khoá thẻ truy cập có thật, họ nguồn pull_tools có chỗ
    amap_seen: dict = {}
    bad = []
    for sid, m in cat["sources"].items():
        if not (m.get("label") and m.get("handoff") and m.get("registry")):
            bad.append(f"{sid} thiếu trường")
        if m.get("scope", "product") not in ("product", "global", "catalog"):
            bad.append(f"{sid} scope lạ")
        if m.get("scope") == "catalog" and not m.get("catalog_hint"):
            bad.append(f"{sid} scope catalog mà thiếu catalog_hint")
        for a in [sid] + list(m.get("aliases") or []):
            k = norm(a)
            if k in amap_seen and amap_seen[k] != sid:
                bad.append(f"alias {k} trùng {amap_seen[k]}/{sid}")
            amap_seen[k] = sid
    for gid, g in (cat.get("groups") or {}).items():
        for a in [gid] + list(g.get("aliases") or []):
            k = norm(a)
            if k in amap_seen and amap_seen[k] != f"group:{gid}":
                bad.append(f"alias nhóm {k} trùng {amap_seen[k]}")
            amap_seen[k] = f"group:{gid}"
        for sid in g.get("sources") or []:
            if sid not in cat["sources"]:
                bad.append(f"nhóm {gid} trỏ nguồn lạ {sid}")
    check("danh mục đủ trường + alias không trùng", not bad, f"({bad})")
    try:
        da = json.loads((ROOT / "config" / "data_access.json").read_text(encoding="utf-8-sig")).get("sources") or {}
        keys = {m.get("access_key") for m in cat["sources"].values() if m.get("access_key")}
        check("mọi access_key của danh mục có trong config/data_access.json", keys <= set(da), f"(thiếu: {sorted(keys - set(da))})")
    except (OSError, ValueError) as exc:
        check("đọc được config/data_access.json", False, f"({exc})")
    try:
        pt = json.loads((ROOT / "config" / "pull_tools.json").read_text(encoding="utf-8-sig"))
        exempt = {norm(k) for k in (cat.get("pull_tools_exempt") or {}) if not k.startswith("_")}
        missing = sorted({norm(p["source"]) for p in pt.get("pullers") or []} - set(amap_seen) - exempt)
        check("mọi họ nguồn của config/pull_tools.json có chỗ trong danh mục (hoặc nằm ở pull_tools_exempt)", not missing, f"(lệch: {missing})")
    except (OSError, ValueError) as exc:
        check("đọc được config/pull_tools.json", False, f"({exc})")

    print(f"extractor_dispatch selftest: {ok}/{total} ca đạt")
    return 0 if ok == total else 1


# ───────────────────────────────────────── CLI ─────────────────────────────────────────

def main() -> int:
    ap = argparse.ArgumentParser(description="Dựng kế hoạch fan-out kéo nhiều nguồn / nhiều sản phẩm song song (không kéo gì).")
    ap.add_argument("--product", "-P", help="mã sản phẩm (strict_product_scope đang bật: bắt buộc --product hoặc --products)")
    ap.add_argument("--products", help="nhiều sản phẩm: MÃ,MÃ | active | all — một kế hoạch phẳng cho cả danh sách")
    ap.add_argument("--sources", help="danh sách nguồn cách nhau dấu phẩy (alias, tên nhóm 'paid ads'/'aso' được), hoặc 'all'")
    ap.add_argument("--period", default="", help="YYYY-MM | YYYY-Qn | YYYY-MM-DD:YYYY-MM-DD (bỏ trống = bù phần thiếu tới hôm nay; ga4 = tháng đóng gần nhất)")
    ap.add_argument("--markets", default="", help="thị trường cách nhau dấu phẩy (bỏ trống = mọi thị trường sản phẩm khai, hoặc mặc định nguồn)")
    ap.add_argument("--platform", default="", help="iOS | Android | Web | both (bỏ trống = mặc định theo nguồn)")
    ap.add_argument("--target", action="append", default=[],
                    help="cho nguồn cần target (folder/file ID, danh sách app, hashtag/kênh, thread): `nguồn=giá trị`, lặp được")
    ap.add_argument("--requested-by", default="extractor", help="ghi vào trường 'Yêu cầu bởi' (vd 'Leader MKT - <Tên>')")
    ap.add_argument("--allow-restricted", default="", metavar="NGUỒN",
                    help="CHỈ khi user ĐÍCH DANH yêu cầu: cho phép nguồn bị cấm endpoint — truyền ĐÚNG tên nguồn (sensortower | apptweak), vd --allow-restricted sensortower")
    ap.add_argument("--preflight-only", action="store_true", help="agent chỉ soi thẻ truy cập + --help, KHÔNG kéo thật")
    ap.add_argument("--no-access-check", action="store_true", help="không đọc thẻ truy cập (không loại nguồn nào theo thẻ)")
    ap.add_argument("--format", choices=("json", "text"), default="json")
    ap.add_argument("--list", action="store_true", help="liệt kê danh mục nguồn + nhóm")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        return selftest()
    try:
        cat = load_catalog()
        if args.list:
            for gid, g in (cat.get("groups") or {}).items():
                print(f"[nhóm] {gid:12s} = {', '.join(g.get('sources') or [])}  [alias: {', '.join(g.get('aliases') or [])}]")
            for sid, m in cat["sources"].items():
                flags = [f for f, on in (("không vào 'all'", m.get("in_all") is False), ("BỊ CẤM endpoint", m.get("restricted")),
                                         ("cần --target", m.get("needs_target")), (f"gộp:{m.get('merge_group')}", m.get("merge_group")),
                                         (f"scope:{m.get('scope')}", m.get("scope"))) if on]
                print(f"{sid:15s} {m['label']}  [alias: {', '.join(m.get('aliases') or [])}]" + (f"  ({'; '.join(flags)})" if flags else ""))
            return 0
        if not args.sources or not (args.product or args.products):
            ap.error("cần --product <MÃ> (hoặc --products <MÃ,MÃ|active|all>) và --sources <danh sách|nhóm|all> (hoặc --list / --selftest)")
        if args.product and args.products:
            ap.error("chọn MỘT trong --product / --products")
        from product import codes as resolve_codes
        try:
            products = resolve_codes(args.products if args.products else args.product)
        except Exception as exc:  # ProductError / ProductNotDeclared
            raise DispatchError(str(exc)) from exc
        per_source, bare = resolve_targets(args.target, cat)
        infos = inspect_products(products, args.markets, args.platform, check_access=not args.no_access_check)
        plan = build_plan(products=products, sources=args.sources, cat=cat, infos=infos, period=args.period,
                          markets_req=args.markets, platform=args.platform, targets=per_source, bare_targets=bare,
                          requested_by=args.requested_by, allow_restricted=parse_tokens(args.allow_restricted),
                          preflight_only=args.preflight_only)
    except DispatchError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False, indent=2))
        return 1
    print(render_text(plan) if args.format == "text" else json.dumps(plan, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
