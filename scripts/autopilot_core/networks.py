"""networks — sổ các network Autopilot + ngữ pháp DỪNG theo network + định tuyến lệnh thư (network-agnostic).

Không import engine nào. Engine chỉ khai MÃ NETWORK của mình ("GG" | "ASA") khi gọi.

NGỮ PHÁP DỪNG (đầu thư trả lời, không dấu, không phân biệt hoa thường):
    DUNG <MÃ>            dừng MỌI network của sản phẩm (giữ nguyên hành vi cũ — an toàn nhất)
    DUNG <MÃ> GG         chỉ dừng Google Ads (UAC Autopilot) của sản phẩm
    DUNG <MÃ> ASA        chỉ dừng Apple Search Ads (ASA Autopilot) của sản phẩm
    DUNG ALL             dừng mọi network của mọi sản phẩm
    DUNG ALL GG|ASA      dừng một network của mọi sản phẩm
    DUNG GG|ASA          (không có mã sản phẩm) = DUNG ALL GG|ASA
    DUNG HOAN <MÃ> [GG|ASA]   dừng + hoàn các lần tăng 7 ngày (một sản phẩm; network tuỳ chọn)
Một hoặc hai từ sau DUNG: từ thứ hai là tên network. Chữ thừa sau một MÃ CÓ TRONG SỔ (hoặc ALL) vẫn là lệnh DUNG
("DUNG ZZ vì CPI cao", "Dừng ZZ nhé" → dừng ZZ mọi network; "DUNG ZZ ASA vì…" → chỉ ASA) — vá sau stress test
10/11/2026: bỏ qua thì người tưởng đã dừng mà máy chạy tiếp. Đích không phải mã trong sổ ("Dừng lại giúp mình nhé")
và DUNG HOAN có chữ thừa → KHÔNG phải lệnh (cảnh báo sai cú pháp). Bí danh: GOOGLE/UAC → GG, APPLE → ASA. "DUNG <MÃ>" không network vẫn dừng MỌI network.

ĐỊNH TUYẾN (mỗi engine tự đọc hộp thư HIỆU LỰC của nó, tự ghi "đã đọc" vào sổ RIÊNG). Hộp hiệu lực =
`effective_mailbox(MÃ, NET)`: nhãn hộp của MÁY (.autopilot-runtime/machine.json → mailbox, D6 · R5) → lùi về
config/projects.json (`uac_autopilot_mailbox` / `asa_autopilot_mailbox`, ASA lùi về trường UAC). Một máy chạy cả GG lẫn
ASA của sản phẩm thì hai engine tự cùng một hộp. Hai network do HAI máy giữ (hai hộp khác nhau) → `mailbox_conflict`
chỉ là CẢNH BÁO THÔNG TIN (KHÔNG hạ SHADOW): DUNG gửi vào hộp nào thì dừng engine đọc hộp đó — thư ngày ghi rõ hộp để
trả lời DUNG (`stop_hint`).
- DUNG / DUNG HOAN: mọi engine đều xét, BẤT KỂ tiêu đề thư; engine chỉ ghi KILL khi lệnh trỏ tới nó
  (`stop_applies`). Không engine nào "nuốt" lệnh của engine kia → không mất DUNG.
- Lệnh có mã hành động (DUYET/TUCHOI/VETO/HOAN <id>): tiền tố id quyết định engine (GA- → GG, AS- → ASA);
  engine khác bỏ qua IM LẶNG (không cảnh báo sai cú pháp).
- TIEPTUC / KICHHOAT <MÃ> <mã>: mã một lần do một engine phát; thư trả lời trên luồng [UAC-…] chỉ UAC xét,
  luồng [ASA-…] chỉ ASA xét (`thread_network`). Thư mới (không tag) thì cả hai thử — mã sai ở engine kia bị
  từ chối như mọi mã sai.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

# Mã network → khai báo. Thêm network mới (Meta, TikTok…) = thêm một dòng ở đây + engine của nó.
NETWORKS: dict[str, dict[str, str]] = {
    "GG": {"engine": "uac_autopilot", "label": "Google Ads (UAC Autopilot)", "action_prefix": "GA",
           "subject_tag": "UAC", "loop_context": "autopilot--google-ads--all", "project_flag": "google_uac_autopilot",
           "mailbox_field": "uac_autopilot_mailbox", "daily_subject": "{name} UAC Autopilot [{ddmm}]"},
    "ASA": {"engine": "asa_autopilot", "label": "Apple Search Ads (ASA Autopilot)", "action_prefix": "AS",
            "subject_tag": "ASA", "loop_context": "autopilot--asa--all", "project_flag": "asa_autopilot",
            "mailbox_field": "asa_autopilot_mailbox", "daily_subject": "{name} ASA Autopilot [{ddmm}]"},
}
NETWORK_ALIASES: dict[str, str] = {"GG": "GG", "GOOGLE": "GG", "UAC": "GG", "ASA": "ASA", "APPLE": "ASA"}
ALL = "ALL"
STOP_VERBS = ("DUNG", "DUNG HOAN", "DUNG_HOAN")
_CODE_RE = re.compile(r"^[A-Z0-9]{1,8}$")
_ID_PREFIX_RE = re.compile(r"^([A-Z]{1,6})-")
_TAG_RE = re.compile(r"\[\s*([A-Z]{2,6})[\W_]", re.IGNORECASE)


def normalize_network(tok: Optional[str]) -> Optional[str]:
    """'gg' / 'Google' / 'UAC' → 'GG'; 'asa' / 'apple' → 'ASA'; khác → None."""
    if not tok:
        return None
    return NETWORK_ALIASES.get(str(tok).strip().strip(".,;:!?()").upper())


def check_network(net: str) -> str:
    n = normalize_network(net)
    if n is None or n not in NETWORKS:
        raise ValueError(f"network không hợp lệ: {net!r} (có: {', '.join(NETWORKS)})")
    return n


def parse_stop_args(args: Iterable[str], *, known_codes: Optional[Iterable[str]] = None,
                    allow_all: bool = True) -> Optional[tuple[str, Optional[str]]]:
    """Đối số sau DUNG / DUNG HOAN → (đích: <MÃ>|ALL, network|None). None = không đọc được đích.

    `known_codes`: mã sản phẩm trong sổ; tên network trùng một mã thật thì là MÃ (không đổi nghĩa lệnh cũ)."""
    toks = [str(t).strip().strip(".,;:!?()").upper() for t in args if str(t).strip().strip(".,;:!?()")]
    if not toks:
        return None
    codes = {str(c).upper() for c in (known_codes or [])}
    first = toks[0]
    net_first = normalize_network(first)
    if net_first and first not in codes:
        if len(toks) > 1:
            return None
        return (ALL, net_first) if allow_all else None          # "DUNG GG" = mọi sản phẩm, chỉ Google Ads
    if first != ALL and not _CODE_RE.match(first):
        return None
    if first == ALL and not allow_all:
        return None
    if len(toks) == 1:
        return first, None                                      # không network → MỌI network
    net = normalize_network(toks[1])
    if len(toks) == 2 and net is not None:
        return first, net
    # Chữ thừa sau đích ("DUNG ZZ vì CPI cao", "Dừng ZZ nhé"). DUNG (allow_all) nhắm một mã CÓ trong sổ hoặc ALL →
    # vẫn DỪNG: người gõ thế là muốn dừng, bỏ qua thì máy chạy tiếp mà người tưởng đã dừng (stress test 10/11/2026).
    # Phạm vi network chỉ hẹp lại khi từ thứ hai là network và chữ thừa không nhắc network nào khác; còn lại dừng
    # MỌI network (phía an toàn). DUNG HOAN (ghi lên network) và lời gọi không có sổ mã vẫn chặt như cũ.
    if allow_all and codes and (first in codes or first == ALL):
        others = [t for t in toks[2:] if normalize_network(t)]
        return first, (net if net is not None and not others else None)
    return None                                                 # chữ thừa / từ thứ hai không phải network


def stop_applies(network: str, product: str, target: str, cmd_network: Optional[str]) -> bool:
    """Lệnh DUNG (đích, network) có trỏ tới (network, sản phẩm) này không."""
    if str(target).upper() not in (ALL, str(product).upper()):
        return False
    return cmd_network is None or normalize_network(cmd_network) == check_network(network)


def action_network(action_id: Optional[str]) -> Optional[str]:
    """Network sở hữu mã hành động theo tiền tố (GA- → GG, AS- → ASA); tiền tố lạ → None."""
    m = _ID_PREFIX_RE.match(str(action_id or "").upper())
    if not m:
        return None
    for code, spec in NETWORKS.items():
        if spec["action_prefix"] == m.group(1):
            return code
    return None


def thread_network(subject: Optional[str]) -> Optional[str]:
    """Network của luồng thư theo tag tiêu đề ([UAC-…] → GG, [ASA-…] → ASA); không tag / tag lạ → None."""
    for m in _TAG_RE.finditer(str(subject or "")):
        for code, spec in NETWORKS.items():
            if spec["subject_tag"] == m.group(1).upper():
                return code
    return None


def command_for(network: str, verb: str, *, target: Optional[str] = None, subject: Optional[str] = None) -> bool:
    """Engine `network` có phải XÉT lệnh này không (định tuyến; DUNG luôn xét — đích/network kiểm ở stop_applies)."""
    me = check_network(network)
    v = str(verb or "").upper().replace("_", " ")
    if v in ("DUNG", "DUNG HOAN"):
        return True
    owner = action_network(target)
    if owner is not None:
        return owner == me
    tn = thread_network(subject)
    return tn is None or tn == me


def enabled_networks(project: dict) -> list[str]:
    """Network bật cho một sản phẩm (cờ trong config/projects.json)."""
    return [code for code, spec in NETWORKS.items() if isinstance(project, dict)
            and project.get(spec["project_flag"]) is True]


# ============================================================================================ hộp thư hiệu lực (D6 · R5)
MACHINE_FILE_REL = (".autopilot-runtime", "machine.json")      # gitignore — tạo bằng `install --yes [--mailbox NHÃN]`
MACHINE_FILE_DISPLAY = ".autopilot-runtime/machine.json"
# = send_email.RESERVED_MAILBOX_LABELS (selftest soát lệch): token cá nhân KHÔNG BAO GIỜ là hộp gửi/đọc của máy
RESERVED_MAILBOX_LABELS = frozenset({"personal"})
# Nhãn token config/gmail-<nhãn>-credentials.json — CÙNG dạng gmail_oauth.py --account và machine.MAILBOX_RE
MAILBOX_LABEL_RE = re.compile(r"^[a-z0-9_-]{1,40}\Z")
_REPO = Path(__file__).resolve().parents[2]


def machine_config(root: Optional[Path] = None) -> dict:
    """Cấu hình MÁY {machine_id, handle, mailbox, mailbox_address, …} qua autopilot_core.machine.machine_config(root)
    (lõi khoá, import lười — đã kiểm dạng; hỏng/sai dạng → coi như chưa cài). Chưa có module đó → đọc thẳng
    <gốc>/.autopilot-runtime/machine.json. Không có / đọc lỗi → {} (máy chưa chọn hộp → lùi về config/projects.json)."""
    try:
        from autopilot_core import machine as _MC  # noqa: WPS433 — module của lõi khoá (claims)
    except ImportError:
        _MC = None
    if _MC is not None and callable(getattr(_MC, "machine_config", None)):
        try:
            cfg = _MC.machine_config(root)
        except Exception:  # noqa: BLE001 — machine.json hỏng: như chưa chọn hộp (preflight của lõi khoá báo)
            return {}
        return dict(cfg) if isinstance(cfg, Mapping) else {}
    p = Path(root or _REPO).joinpath(*MACHINE_FILE_REL)
    try:
        raw = json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception:  # noqa: BLE001
        return {}
    return dict(raw) if isinstance(raw, Mapping) else {}


def mailbox_label_problem(label: Any) -> Optional[str]:
    """None = nhãn dùng được làm hộp gửi/đọc của máy; ngược lại lý do (tiếng Việt)."""
    s = str(label or "").strip()
    if not s:
        return "chưa chọn hộp thư"
    if s.lower() in RESERVED_MAILBOX_LABELS:
        return f"nhãn `{s}` là token CÁ NHÂN — không bao giờ làm hộp thư của máy (chọn hộp riêng cho bot)"
    if not MAILBOX_LABEL_RE.match(s):
        return f"nhãn hộp thư `{s[:40]}` sai dạng (chỉ a-z, 0-9, _ và -; tối đa 40 ký tự)"
    return None


def machine_mailbox(machine: Optional[Mapping] = None, *, root: Optional[Path] = None) -> tuple[str, str]:
    """(nhãn hộp của máy, vấn đề). Hợp lệ → (nhãn, ""); chưa chọn → ("", ""); sai/cấm → ("", lý do).
    `mailbox` là chuỗi nhãn (machine.json) — nhận cả {"label": …, "address": …}."""
    m = machine if machine is not None else machine_config(root)
    mb = m.get("mailbox") if isinstance(m, Mapping) else None
    if isinstance(mb, Mapping):
        mb = mb.get("label")
    s = str(mb or "").strip()
    if not s:
        return "", ""
    why = mailbox_label_problem(s)
    return ("", why) if why else (s, "")


def project_mailbox(project: Optional[Mapping], network: str) -> str:
    """Nhãn khai trong config/projects.json cho network (ASA lùi về trường UAC — như asa_autopilot.run.bot_mailbox).
    Chưa khai → ''."""
    p = project if isinstance(project, Mapping) else {}
    net = check_network(network)
    own = str(p.get(NETWORKS[net]["mailbox_field"]) or "").strip()
    if not own and net != "GG":
        own = str(p.get(NETWORKS["GG"]["mailbox_field"]) or "").strip()
    return own


def _project(code: str, project: Optional[Mapping]) -> Mapping:
    if project is not None:
        return project
    try:
        import registry  # noqa: WPS433 — scripts/registry.py (đọc config/projects.json)
        return registry.project(str(code).upper())
    except Exception:  # noqa: BLE001
        return {}


def effective_mailbox_info(product: str, network: str, *, project: Optional[Mapping] = None,
                           machine: Optional[Mapping] = None, root: Optional[Path] = None) -> dict[str, str]:
    """Hộp thư HIỆU LỰC mà engine `network` dùng cho `product` trên MÁY NÀY — cả GỬI lẫn ĐỌC lệnh (D6):
    nhãn của máy (.autopilot-runtime/machine.json → mailbox) → lùi về config/projects.json.

    Trả {label, source ("machine" | "projects" | ""), machine_label, project_label, address, warning}. `address` =
    địa chỉ hộp của máy nếu bên cài đã ghi (machine.json → mailbox_address; chỉ khi nguồn là máy) — '' thì engine đọc
    qua send_email.mailbox_address(label). Nhãn máy sai dạng hoặc `personal` → bỏ + `warning` (lùi về projects.json).
    Không kiểm máy có giữ khoá không: engine chỉ gửi/đọc khi giữ khoá, còn send_email tự kiểm khoá trước khi nhận nhãn
    máy làm hộp bot (machine_bot_label)."""
    net = check_network(network)
    plabel = project_mailbox(_project(product, project), net)
    m = machine if machine is not None else machine_config(root)
    mlabel, mwhy = machine_mailbox(m)
    if mlabel:
        mb = m.get("mailbox") if isinstance(m, Mapping) else None
        addr = str((mb.get("address") if isinstance(mb, Mapping) else m.get("mailbox_address")) or "").strip().lower()
        return {"label": mlabel, "source": "machine", "machine_label": mlabel, "project_label": plabel,
                "address": addr, "warning": ""}
    warn = (f"hộp thư của máy ({MACHINE_FILE_DISPLAY}) bị bỏ: {mwhy} — dùng hộp khai trong config/projects.json"
            if mwhy else "")
    return {"label": plabel, "source": "projects" if plabel else "", "machine_label": "", "project_label": plabel,
            "address": "", "warning": warn}


def effective_mailbox(product: str, network: str, *, project: Optional[Mapping] = None,
                      machine: Optional[Mapping] = None, root: Optional[Path] = None) -> str:
    """Nhãn hộp thư hiệu lực (xem effective_mailbox_info). '' = chưa có hộp nào (engine báo thiếu hộp thư)."""
    return effective_mailbox_info(product, network, project=project, machine=machine, root=root)["label"]


HoldsFn = Callable[..., Any]


def held_networks(product: str, *, holds: Optional[HoldsFn] = None, fetch: bool = False) -> list[str]:
    """Các network mà MÁY NÀY đang GIỮ KHOÁ (net, product) — autopilot_core.claims.holds (mặc định fetch=False: đọc ref
    đã fetch, nhanh — engine đã fetch lúc mở lượt). Chưa có module claims / lỗi → [] (fail-closed: không giữ gì)."""
    fn = holds
    if fn is None:
        try:
            from autopilot_core import claims as _CL  # noqa: WPS433 — import lười: module của lõi khoá
            fn = _CL.holds
        except Exception:  # noqa: BLE001
            return []
    out: list[str] = []
    for net in NETWORKS:
        try:
            r = fn(net, str(product).upper(), fetch=fetch)
        except Exception:  # noqa: BLE001
            continue
        if (r is True) or (r is not None and r is not False and bool(getattr(r, "ok", False))):
            out.append(net)
    return out


def machine_bot_label(product: str, *, machine: Optional[Mapping] = None, root: Optional[Path] = None,
                      holds: Optional[HoldsFn] = None) -> Optional[str]:
    """Nhãn hộp của MÁY mà send_email CHẤP NHẬN làm hộp bot cho `product` (D6): nhãn hợp lệ, không phải `personal`,
    VÀ máy đang giữ khoá (GG hoặc ASA, product). Ngược lại None. Đọc nhãn trước (rẻ) — chưa có nhãn thì không gọi git."""
    label, _ = machine_mailbox(machine, root=root)
    if not label:
        return None
    return label if held_networks(product, holds=holds) else None


def _claim_box(claim: Any) -> str:
    if not isinstance(claim, Mapping) or str(claim.get("status") or "").upper() != "ACTIVE":
        return ""
    mb = claim.get("mailbox")
    if isinstance(mb, Mapping):
        return str(mb.get("address") or mb.get("label") or "").strip()
    return str(mb or "").strip()


def effective_mailboxes(project: dict, *, machine_label: Optional[str] = None,
                        claims: Optional[Mapping[str, Any]] = None) -> dict[str, str]:
    """{network: hộp (chữ thường)} các engine bật của sản phẩm đọc. Thứ tự mỗi network: hộp ghi trong khoá ACTIVE của
    network đó (`claims` = {net: file khoá} — địa chỉ, không có thì nhãn) → `machine_label` (máy này) → projects.json."""
    p = project if isinstance(project, dict) else {}
    out: dict[str, str] = {}
    for net in enabled_networks(p):
        box = _claim_box((claims or {}).get(net)) or str(machine_label or "").strip() or project_mailbox(p, net)
        out[net] = box.lower()
    return out


def mailbox_conflict(project: dict, *, machine_label: Optional[str] = None,
                     claims: Optional[Mapping[str, Any]] = None) -> Optional[str]:
    """CẢNH BÁO THÔNG TIN (D6): các engine bật của MỘT sản phẩm đọc HAI hộp thư khác nhau (thường vì GG và ASA do hai
    máy giữ). KHÔNG hạ SHADOW, KHÔNG chặn — engine chỉ in vào preflight/báo cáo. None = một hộp chung / một engine."""
    boxes = effective_mailboxes(project, machine_label=machine_label, claims=claims)
    if len(boxes) < 2 or len(set(boxes.values())) < 2:     # một hộp chung (kể cả cả hai cùng chưa khai)
        return None
    detail = ", ".join(f"{NETWORKS[n]['label']}: {b or '(chưa khai)'}" for n, b in sorted(boxes.items()))
    return ("Thông tin: các network Autopilot của sản phẩm đọc HAI hộp thư khác nhau (" + detail + "). Thư DUNG gửi "
            "vào hộp nào chỉ dừng engine đọc hộp đó — muốn dừng mọi network, gửi DUNG <MÃ> vào CẢ HAI hộp (hoặc bật "
            "công tắc dừng chung trong config/autopilot_core.json). Không ảnh hưởng chế độ chạy.")


def stop_hint(code: str, address: Optional[str], network: Optional[str] = None) -> str:
    """Một dòng cho thư ngày (D6): trả lời DUNG vào ĐÚNG hộp máy đang đọc."""
    c = str(code).upper()
    box = str(address or "").strip() or "(chưa đọc được địa chỉ hộp — xem preflight)"
    only = ""
    if network:
        net = check_network(network)
        only = f" — chỉ dừng {NETWORKS[net]['label']}: DUNG {c} {net}"
    return f"Muốn dừng: trả lời DUNG {c} vào hộp {box}{only}. Thư gửi hộp khác không tới máy đang chạy."


# ============================================================================================ selftest
def selftest() -> int:
    import tempfile
    from types import SimpleNamespace

    ok, bad = 0, []

    def chk(label: str, cond: Any, detail: str = "") -> None:
        nonlocal ok
        if cond:
            ok += 1
        else:
            bad.append(label)
            print(f"  FAIL {label}" + (f" — {detail}" if detail else ""))

    proj = {"google_uac_autopilot": True, "asa_autopilot": True, "uac_autopilot_mailbox": "marketing"}
    chk("project_mailbox: GG đọc trường UAC; ASA lùi về trường UAC khi trường riêng trống",
        project_mailbox(proj, "GG") == "marketing" and project_mailbox(proj, "ASA") == "marketing"
        and project_mailbox({**proj, "asa_autopilot_mailbox": "bot-asa"}, "ASA") == "bot-asa"
        and project_mailbox({}, "GG") == "")
    mid = "0f8fad5b-d9cb-469f-a165-70867728950e"
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        chk("machine_config: chưa có machine.json → {}", machine_config(root) == {})
        (root / ".autopilot-runtime").mkdir()
        mf = root.joinpath(*MACHINE_FILE_REL)
        try:                                     # dấu máy của gốc tạm (machine.json gắn máy/tài khoản/thư mục — SAFETY-3)
            from autopilot_core import machine as _MCB  # noqa: WPS433
            bind = _MCB.binding(root)
        except Exception:  # noqa: BLE001
            bind = {}
        mf.write_text(json.dumps({"schema": 1, "machine_id": mid, "handle": "ZzOp", "mailbox": "bot-may",
                                  "mailbox_address": "bot.may@example.test", "bind": bind}), encoding="utf-8")
        chk("machine_config: đọc machine.json của gốc chỉ định", machine_config(root).get("mailbox") == "bot-may")
        info = effective_mailbox_info("ZZ", "ASA", project=proj, root=root)
        chk("effective_mailbox: machine.json TRƯỚC projects.json (cả GG lẫn ASA) + địa chỉ hộp của máy",
            info["label"] == "bot-may" and info["source"] == "machine" and info["project_label"] == "marketing"
            and info["address"] == "bot.may@example.test"
            and effective_mailbox("ZZ", "GG", project=proj, root=root) == "bot-may", str(info))
        mf.write_text(json.dumps({"schema": 1, "machine_id": mid, "mailbox": "", "bind": bind}), encoding="utf-8")
        info = effective_mailbox_info("ZZ", "GG", project=proj, root=root)
        chk("máy chưa chọn hộp (mailbox rỗng) → lùi về projects.json, không cảnh báo",
            info["label"] == "marketing" and info["source"] == "projects" and info["warning"] == "" and
            info["address"] == "", str(info))
        for evil in ("personal", "../x", "a b", "Bot.May", "x" * 41):
            mf.write_text(json.dumps({"schema": 1, "machine_id": mid, "mailbox": evil, "bind": bind}), encoding="utf-8")
            chk(f"machine.json nhãn cấm/sai dạng `{evil[:12]}` → KHÔNG dùng, lùi về projects.json",
                effective_mailbox("ZZ", "GG", project=proj, root=root) == "marketing")
        mf.write_text("{hỏng", encoding="utf-8")
        chk("machine.json hỏng → như chưa chọn (projects.json)",
            effective_mailbox_info("ZZ", "GG", project=proj, root=root)["label"] == "marketing")
        chk("chưa khai hộp nào → label '' + source ''",
            effective_mailbox_info("ZZ", "GG", project={}, root=root)["source"] == ""
            and effective_mailbox("ZZ", "GG", project={}, root=root) == "")
    info = effective_mailbox_info("ZZ", "GG", project=proj, machine={"mailbox": "personal"})
    chk("nhãn máy `personal` (cấu hình truyền vào) → bỏ + CẢNH BÁO, lùi về projects.json",
        info["label"] == "marketing" and info["source"] == "projects" and "CÁ NHÂN" in info["warning"], str(info))
    for evil in ("../x", "a b", "a/b", "x" * 41, "Bot"):
        chk(f"nhãn máy sai dạng `{evil[:12]}` (truyền vào) → bỏ + cảnh báo",
            effective_mailbox_info("ZZ", "GG", project=proj, machine={"mailbox": evil})["warning"] != "")
    chk("cấu hình dạng {label, address} cũng nhận",
        effective_mailbox_info("ZZ", "GG", project=proj, machine={"mailbox": {"label": "bot-x", "address": "X@e.test"}})
        ["address"] == "x@e.test")

    held = {("GG", "ZZ")}
    calls: list[tuple] = []

    def fake_holds(net, product, fetch=True):
        calls.append((net, product, fetch))
        return SimpleNamespace(ok=(net, product) in held, reason="", claim=None, offline=False)
    m_ok = {"mailbox": "bot-may"}
    chk("held_networks: đúng network máy giữ, gọi fetch=False", held_networks("zz", holds=fake_holds) == ["GG"]
        and calls and all(c[2] is False for c in calls))
    chk("machine_bot_label: máy giữ khoá (GG, ZZ) → nhãn máy", machine_bot_label("ZZ", machine=m_ok, holds=fake_holds)
        == "bot-may")
    chk("machine_bot_label: không giữ khoá sản phẩm → None", machine_bot_label("YY", machine=m_ok, holds=fake_holds)
        is None)
    calls.clear()
    chk("machine_bot_label: chưa có nhãn → None, KHÔNG gọi claims", machine_bot_label("ZZ", machine={}, holds=fake_holds)
        is None and calls == [])
    chk("machine_bot_label: nhãn personal → None dù giữ khoá",
        machine_bot_label("ZZ", machine={"mailbox": "personal"}, holds=fake_holds) is None)

    def boom(net, product, fetch=True):
        raise RuntimeError("git lỗi")
    chk("held_networks: claims lỗi → [] (fail-closed)", held_networks("ZZ", holds=boom) == [])
    chk("held_networks: holds trả bool cũng nhận", held_networks("ZZ", holds=lambda n, p, fetch=True: n == "ASA")
        == ["ASA"])

    both = {"google_uac_autopilot": True, "asa_autopilot": True}
    chk("mailbox_conflict: một máy (nhãn máy chung) → None dù projects.json khác nhau",
        mailbox_conflict({**both, "uac_autopilot_mailbox": "a", "asa_autopilot_mailbox": "b"}, machine_label="bot-may")
        is None)
    msg = mailbox_conflict({**both, "uac_autopilot_mailbox": "bot-uac", "asa_autopilot_mailbox": "bot-asa"})
    chk("mailbox_conflict: hai hộp khác nhau → CẢNH BÁO THÔNG TIN (không nói SHADOW, nói không ảnh hưởng chế độ)",
        bool(msg) and "Thông tin" in msg and "SHADOW" not in msg and "Không ảnh hưởng chế độ chạy" in msg, str(msg))
    cl = {"GG": {"status": "ACTIVE", "mailbox": {"label": "x", "address": "a@example.test"}},
          "ASA": {"status": "ACTIVE", "mailbox": {"label": "y", "address": "b@example.test"}}}
    msg2 = mailbox_conflict(both, claims=cl)
    chk("mailbox_conflict(claims): GG và ASA do hai máy giữ, hai địa chỉ → thông tin nêu cả hai địa chỉ",
        bool(msg2) and "a@example.test" in msg2 and "b@example.test" in msg2, str(msg2))
    cl2 = {"GG": cl["GG"], "ASA": {**cl["ASA"], "mailbox": {"label": "z", "address": "A@example.test"}}}
    chk("mailbox_conflict(claims): cùng địa chỉ (khác nhãn, khác hoa/thường) → None", mailbox_conflict(both, claims=cl2)
        is None)
    chk("mailbox_conflict: khoá RELEASED không tính (lùi về nhãn máy)",
        mailbox_conflict(both, claims={"GG": {**cl["GG"], "status": "RELEASED"}}, machine_label="bot-may") is None)
    chk("mailbox_conflict: một engine → None", mailbox_conflict({"asa_autopilot": True, "uac_autopilot_mailbox": "a",
                                                                "asa_autopilot_mailbox": "b"}) is None)
    h = stop_hint("zz", "bot@example.test")
    chk("stop_hint: nêu DUNG <MÃ> + địa chỉ hộp", "DUNG ZZ" in h and "bot@example.test" in h)
    chk("stop_hint: theo network + chưa có địa chỉ", "DUNG ZZ ASA" in stop_hint("ZZ", "", "asa")
        and "chưa đọc được địa chỉ" in stop_hint("ZZ", None))
    try:
        se_src = (_REPO / "scripts" / "send_email.py").read_text(encoding="utf-8")
        chk("RESERVED_MAILBOX_LABELS trùng send_email.py", 'RESERVED_MAILBOX_LABELS = frozenset({"personal"})' in se_src)
        go_src = (_REPO / "scripts" / "gmail_oauth.py").read_text(encoding="utf-8")
        chk("MAILBOX_LABEL_RE cùng dạng nhãn gmail_oauth.py --account", 'r"[a-z0-9_-]+"' in go_src)
    except OSError as e:
        chk("đọc được send_email.py / gmail_oauth.py", False, str(e))
    try:
        from autopilot_core import machine as _MC
        chk("MAILBOX_LABEL_RE trùng machine.MAILBOX_RE (lõi khoá)", _MC.MAILBOX_RE.pattern == MAILBOX_LABEL_RE.pattern
            and set(_MC.RESERVED_MAILBOX_LABELS) == set(RESERVED_MAILBOX_LABELS), _MC.MAILBOX_RE.pattern)
    except ImportError:
        pass
    total = ok + len(bad)
    print(f"[autopilot_core.networks] selftest: {ok}/{total} " + ("ĐẠT" if not bad else "— ĐỎ"))
    return 0 if not bad else 1


if __name__ == "__main__":
    import sys
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    _scripts = str(Path(__file__).resolve().parents[1])
    if _scripts not in sys.path:
        sys.path.insert(0, _scripts)
    if sys.argv[1:2] == ["--selftest"]:
        sys.exit(selftest())
    print("Dùng: python scripts/autopilot_core/networks.py --selftest")
    sys.exit(2)
