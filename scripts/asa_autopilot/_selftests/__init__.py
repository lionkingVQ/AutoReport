"""Khung selftest dùng chung: Harness + đăng ký nhóm. Mỗi nhóm: _selftests/selftest_<area>.py có
`run(tmp: Path) -> tuple[int, int, list[str]]` (passed, total, failures). Offline, client ASA giả, sản phẩm giả ZZ."""
from __future__ import annotations

import importlib
import sys
import traceback
from pathlib import Path
from typing import Any, Callable

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
# E2E-REAL-4: giờ task trong selftest KHÔNG phụ thuộc múi giờ máy chạy thử (taskreg đổi giờ sổ lịch sang giờ máy lúc
# cài) — các phép so giờ lịch bằng chữ dùng giờ đúng như sổ lịch (như selftest_two_machines).
try:
    from autopilot_core import taskreg as _TASKREG  # noqa: E402
    _TASKREG.TZ_DELTA_OVERRIDE = 0
except Exception:  # noqa: BLE001 — lõi không nạp được: nhóm phép nào cần sẽ tự báo lỗi
    pass

AREAS = ("core", "data", "decide", "guards", "writer", "learn", "hook", "e2e", "shared", "stress", "kpi_unreachable",
         "feasible", "product_core", "value", "nl",
         # SPEC v3 (khung gói A2): template → gói A3 (khuôn 5 nhóm, S10–S12); budget_v3, testing → gói A4
         "template", "budget_v3", "testing",
         # nhiều máy (14/11/2026): bàn giao sổ khi đổi máy giữ khoá (D4), khoá kích hoạt hẹp (D5), trần org chia theo số
         # máy (D7), G05 đường ghi, đối soát bot máy cũ — handover.py / config.py / account_state.py / reconcile.py
         "handover",
         # nhiều máy (14/11/2026, asa-2): khoá sản phẩm trong run/executor/writer, install/uninstall thật (Task Scheduler
         # giả), năng lực ghi + chìa ghi theo org, báo cáo ngày mọi chế độ, ENGINE_UPDATE/POLICY_UPDATE
         "multimachine",
         # vòng phản biện 2 (15/11/2026, fix:asa): danh bạ hợp nhất cho mọi việc (MUST-1), đẩy bản sao sau mọi lượt
         # ghi (MUST-3), cổng bàn giao mọi slot + install dừng khi nhập lỗi (SAFETY-1), phiếu test/KPI khi bàn giao,
         # SELFCHECK sau IMPORT, dòng DUNG không lộ email / không chỉ sai hộp (MAIL-ACTIVATION-3/4/6/7)
         "multimachine2",
         # tự kích hoạt bởi máy giữ khoá, không qua thư cấp mã KICHHOAT (16/11/2026 — LuongTD)
         "auto_activation",
         # hộp thư bot trên máy chủ thư nội bộ (IMAP/SMTP) thay Gmail (16/11/2026)
         "imap_mailbox")


class Harness:
    def __init__(self, area: str, verbose: bool = False):
        self.area, self.verbose = area, verbose
        self.passed = self.total = 0
        self.failures: list[str] = []

    def check(self, label: str, cond: Any, detail: str = "") -> bool:
        self.total += 1
        if cond:
            self.passed += 1
            if self.verbose:
                print(f"  ok   [{self.area}] {label}")
            return True
        self.failures.append(f"{label}{' — ' + detail if detail else ''}")
        print(f"  FAIL [{self.area}] {label}{' — ' + detail if detail else ''}")
        return False

    def raises(self, label: str, exc: type, fn: Callable, *a: Any, **kw: Any) -> bool:
        try:
            fn(*a, **kw)
        except exc:
            return self.check(label, True)
        except Exception as e:  # noqa: BLE001
            return self.check(label, False, f"ném {type(e).__name__}: {e}")
        return self.check(label, False, "không ném lỗi")

    def result(self) -> tuple[int, int, list[str]]:
        return self.passed, self.total, self.failures


def empty_inbox(code: str, **_kw: Any) -> list:
    """Hộp thư bot GIẢ đọc được và RỖNG — thay run.fetch_mail trong selftest (runner giả không bao giờ gọi Gmail thật).
    Từ 11/11/2026 hộp thư KHÔNG đọc được = lượt chỉ phanh/giảm (run.apply_mailbox_gate), nên runner giả của các nhóm
    phải có hộp thư đọc được; phép thử hộp thư hỏng tự thay hàm này trong phạm vi của nó."""
    return []


class FakeClaims:
    """Sổ khoá chung GIẢ (D2, 14/11/2026) — thay autopilot_core.claims trong selftest: KHÔNG git, KHÔNG mạng. Khoá
    gắn với GỐC REPO (gốc giả mỗi phép thử khác nhau) để một phép thử nhận khoá không rò sang phép thử sau:
    `grant(root, code)` ⇒ máy này giữ (ASA|GG, code) khi gốc hiện hành là `root`. `others` = {(net, code): claim dict}
    khoá của máy KHÁC (claim bị từ chối, holds trả claim đó). `offline` ⇒ mọi lệnh ghi trả offline. Ghi lại mọi lời
    gọi ở `calls`; tham số ghi (force, imported_from) ở `write_kw`.
    `mirrors` (15/11/2026, SAFETY-1 / MUST-3 — chỉ bật khi phép thử đặt khoá (net, code)): bản kê bản sao sổ trên nhánh
    {"holder": {"machine_id"}, "at", "files": {rel: {sha256}}} — gắn vào file khoá (claim["mirror"]); heartbeat/release
    kèm mirror_files mà bản trên nhánh do máy KHÁC đẩy và imported_from ≠ máy đó → TỪ CHỐI như lõi (không đè bản sao
    của máy khác); đẩy được → bản kê thành của máy này (machine_id của gốc, sha256 từng file)."""

    def __init__(self) -> None:
        self.held: set = set()
        self.others: dict = {}
        self.offline = False
        self.calls: list = []
        self.mirror_sent: list = []
        self.write_kw: list = []
        self.mirrors: dict = {}
        self.stops: dict = {}          # {(net, code): [yêu cầu dừng {id, at, by, via, reason, source}]} — như stops/

    # ---- tiện ích
    @staticmethod
    def _root(root: Any = None) -> str:
        if root is None:
            import registry
            root = registry.repo_root()
        return str(Path(root).resolve()).lower()

    def grant(self, root: Any, code: str, network: str = "ASA") -> None:
        self.held.add((self._root(root), str(network).upper(), str(code).upper()))

    def revoke(self, root: Any, code: str, network: str = "ASA") -> None:
        self.held.discard((self._root(root), str(network).upper(), str(code).upper()))

    def reset(self) -> None:
        self.held.clear()
        self.others.clear()
        self.offline = False
        self.calls.clear()
        self.mirror_sent.clear()
        self.write_kw.clear()
        self.mirrors.clear()
        self.stops.clear()

    @staticmethod
    def my_id(root: Any = None) -> str:
        try:
            from autopilot_core import machine as MC
            import registry
            return MC.machine_id(Path(root) if root is not None else registry.repo_root()) or "selftest-me"
        except Exception:  # noqa: BLE001
            return "selftest-me"

    def _push_mirror(self, net: str, code: str, files: Any, imported_from: Any, root: Any) -> Any:
        """None = đẩy được (hoặc không theo dõi bản kê); chuỗi = lý do TỪ CHỐI (bản sao của máy khác chưa nhập)."""
        key = (net, code)
        if key not in self.mirrors or not files:
            return None
        import hashlib
        cur = self.mirrors.get(key) or {}
        src = str(((cur.get("holder") or {}) if isinstance(cur, dict) else {}).get("machine_id") or "")
        me = self.my_id(root)
        imp = imported_from.get("machine_id") if isinstance(imported_from, dict) else imported_from
        if src and src != me and imp != src:
            return f"bản sao trên nhánh do máy {src} đẩy — thiếu imported_from={src} (không đè)"
        rootp = Path(root) if root is not None else None
        if rootp is None:
            import registry
            rootp = registry.repo_root()
        man: dict = {}
        for f in files:
            pth = Path(f)
            try:
                rel = pth.resolve().relative_to(Path(rootp).resolve()).as_posix()
                man[rel] = {"sha256": hashlib.sha256(pth.read_bytes()).hexdigest()}
            except (OSError, ValueError):
                continue
        self.mirrors[key] = {"holder": {"machine_id": me}, "at": "selftest", "files": man}
        return None

    def claim_doc(self, net: str, code: str, mine: bool = True) -> dict:
        doc = {"schema": 1, "network": net, "product": code, "status": "ACTIVE",
               "holder": {"host": "SELFTEST" if mine else "MAY-KHAC", "user": "selftest" if mine else "nguoikhac",
                          "machine_id": "selftest-me" if mine else "selftest-other", "handle": "ZzOwner"},
               "mailbox": {"label": "bot-zz", "address": ""}, "lease_until": "2099-01-01T00:00:00Z"}
        m = self.mirrors.get((net, code)) if isinstance(getattr(self, "mirrors", None), dict) else None
        if m:
            doc["mirror"] = dict(m)
        return doc

    @staticmethod
    def _res(ok: bool, action: str, message: str, claim: Any = None, **kw: Any) -> Any:
        from autopilot_core import claims as CL
        return CL.ClaimResult(ok, action, message, claim=claim, **kw)

    # ---- API như autopilot_core.claims
    def holds(self, network: str, product: str, *, fetch: bool = True, root: Any = None, now: Any = None) -> Any:
        from autopilot_core import claims as CL
        net, code = str(network).upper(), str(product).upper()
        self.calls.append(("holds", net, code, fetch))
        if (self._root(root), net, code) in self.held:
            return CL.HoldResult(True, f"selftest: máy này giữ khoá {net} {code}", claim=self.claim_doc(net, code),
                                 offline=self.offline)
        other = self.others.get((net, code))
        if other:
            return CL.HoldResult(False, f"khoá {net} {code} đang ở máy khác", claim=other, offline=self.offline)
        return CL.HoldResult(False, f"chưa máy nào giữ khoá {net} {code}", offline=self.offline)

    def claim(self, network: str, product: str, *, takeover: bool = False, reason: Any = None,
              mirror_files: Any = None, root: Any = None, now: Any = None) -> Any:
        net, code = str(network).upper(), str(product).upper()
        self.calls.append(("claim", net, code, takeover, reason))
        if self.offline:
            return self._res(False, "offline", "không tới được remote — không nhận khoá mới khi offline",
                             offline=True, retry_cmd=f"python scripts/autopilot_core/claims.py claim --network {net} "
                                                     f"--product {code} --yes")
        other = self.others.get((net, code))
        if other and not (takeover and reason):
            return self._res(False, "denied", f"TỪ CHỐI nhận khoá {net} {code}: đang do máy khác giữ.", claim=other)
        self.others.pop((net, code), None)
        self.grant(root, code, net)
        return self._res(True, "takeover" if takeover else "acquired", f"ĐÃ NHẬN khoá {net} {code}.",
                         claim=self.claim_doc(net, code), written=True)

    def heartbeat(self, network: str, product: str, *, force: bool = False, mirror_files: Any = None,
                  root: Any = None, now: Any = None, imported_from: Any = None) -> Any:
        net, code = str(network).upper(), str(product).upper()
        self.calls.append(("heartbeat", net, code))
        self.write_kw.append(("heartbeat", net, code, {"force": force, "imported_from": imported_from,
                                                        "files": len(mirror_files or [])}))
        if (self._root(root), net, code) not in self.held:
            return self._res(False, "lost", f"{net} {code}: máy này không giữ khoá.")
        if self.offline:
            return self._res(False, "offline", "offline", offline=True)
        refused = self._push_mirror(net, code, mirror_files, imported_from, root)
        if refused:
            # như lõi (MUST-2): vẫn gia hạn khoá nhưng GIỮ bản sao của máy khác
            return self._res(True, "heartbeat", f"Đã gia hạn khoá {net} {code} (giữ bản sao cũ).",
                             claim=self.claim_doc(net, code), written=True, mirror_refused=refused)
        self.mirror_sent.append((net, code, [str(x) for x in (mirror_files or [])]))
        return self._res(True, "heartbeat", f"Đã gia hạn khoá {net} {code}.", claim=self.claim_doc(net, code),
                         written=True)

    def release(self, network: str, product: str, *, reason: str, mirror_files: Any = None, root: Any = None,
                now: Any = None, imported_from: Any = None) -> Any:
        net, code = str(network).upper(), str(product).upper()
        self.calls.append(("release", net, code, reason))
        self.write_kw.append(("release", net, code, {"imported_from": imported_from,
                                                      "files": len(mirror_files or [])}))
        refused = None if self.offline else self._push_mirror(net, code, mirror_files, imported_from, root)
        if refused:
            return self._res(False, "denied", f"{net} {code}: CHƯA nhả — {refused}", mirror_refused=refused)
        self.mirror_sent.append((net, code, [str(x) for x in (mirror_files or [])]))
        if self.offline:
            return self._res(False, "offline", "push lỗi mạng — chưa ghi sổ khoá", offline=True,
                             retry_cmd=f'python scripts/autopilot_core/claims.py release --network {net} --product '
                                       f'{code} --reason "{reason}" --yes')
        if (self._root(root), net, code) not in self.held:
            return self._res(False, "lost", f"{net} {code}: máy này không giữ khoá.")
        self.revoke(root, code, net)
        return self._res(True, "released", f"ĐÃ NHẢ khoá {net} {code}.", written=True)

    def status(self, network: Any = None, product: Any = None, fetch: bool = True, *, root: Any = None,
               now: Any = None) -> Any:
        from autopilot_core import claims as CL
        out = []
        for (r, net, code) in sorted(self.held):
            if r == self._root(root) and (not network or net == str(network).upper()) and \
                    (not product or code == str(product).upper()):
                out.append({**self.claim_doc(net, code), "_mine": True, "_expired": False})
        for (net, code), c in sorted(self.others.items()):
            if (not network or net == str(network).upper()) and (not product or code == str(product).upper()):
                out.append({**c, "_mine": False, "_expired": bool(c.get("_expired"))})
        return CL.StatusResult(True, self.offline, True, "selftest", out)

    def active_holders(self, network: str, products: Any, *, fetch: bool = False, root: Any = None,
                       now: Any = None) -> set:
        want = {str(p).upper() for p in products}
        hs = {"selftest-me" for (r, net, code) in self.held if net == str(network).upper() and code in want
              and r == self._root(root)}
        hs |= {str((c.get("holder") or {}).get("machine_id")) for (net, code), c in self.others.items()
               if net == str(network).upper() and code in want}
        return hs

    def request_stop(self, network: str, product: str, *, reason: str, by: str = "", via: str = "cli",
                     root: Any = None, now: Any = None) -> Any:
        net, code = str(network).upper(), str(product).upper()
        self.calls.append(("request_stop", net, code, by, via, reason))
        if self.offline:
            return self._res(False, "offline", "không tới được remote — CHƯA ghi yêu cầu dừng", offline=True)
        n = len(self.stops.get((net, code)) or []) + 1
        self.stops.setdefault((net, code), []).append(
            {"id": f"stop{n:03d}", "at": "2026-11-15T03:00:00.000+00:00", "by": by, "via": via, "reason": reason,
             "source": {"host": "MAY-CU", "machine_id": "selftest-other"}})
        return self._res(True, "stop_requested", f"ĐÃ GHI yêu cầu DỪNG {net} {code} lên sổ khoá.", written=True)

    def stop_requests(self, network: str, product: str, *, since: Any = None, fetch: bool = False,
                      root: Any = None) -> list:
        net, code = str(network).upper(), str(product).upper()
        self.calls.append(("stop_requests", net, code, fetch))
        return [dict(x) for x in self.stops.get((net, code)) or []]

    @staticmethod
    def retry_command(op: str, network: str, product: str, reason: Any = None) -> str:
        from autopilot_core import claims as CL
        return CL.retry_command(op, network, product, reason)

    def download_mirror(self, network: str, product: str, dest_dir: Any, *, fetch: bool = True,
                        root: Any = None) -> Any:
        from autopilot_core import claims as CL
        self.calls.append(("download_mirror", str(network).upper(), str(product).upper()))
        return CL.MirrorResult(True, "selftest: không có bản sao sổ")

    @staticmethod
    def describe_holder(claim: Any) -> str:
        from autopilot_core import claims as CL
        return CL.describe_holder(claim)


CLAIMS = FakeClaims()      # sổ khoá giả dùng chung của mọi nhóm (run_area đặt vào run.CLAIMS_MOD + asa_update)


def grant(root: Any, code: str) -> None:
    """Máy (selftest) nhận khoá (ASA, code) trên gốc repo `root` — thay "runner = máy hiện tại" trước 14/11/2026."""
    CLAIMS.grant(root, code)


def run_area(area: str, tmp: Path) -> tuple[int, int, list[str]]:
    try:
        mod = importlib.import_module(f"asa_autopilot._selftests.selftest_{area}")
    except ModuleNotFoundError as e:
        return 0, 1, [f"chưa có nhóm {area}: {e}"]
    from asa_autopilot import run as RUN
    import asa_update as W
    saved = RUN.fetch_mail
    saved_cl = (RUN.CLAIMS_MOD, W.CLAIMS_MOD)
    RUN.fetch_mail = empty_inbox
    CLAIMS.reset()
    RUN.CLAIMS_MOD = W.CLAIMS_MOD = CLAIMS
    try:
        return mod.run(tmp)
    except Exception:  # noqa: BLE001
        return 0, 1, [f"nhóm {area} ném lỗi:\n{traceback.format_exc()}"]
    finally:
        RUN.fetch_mail = saved
        RUN.CLAIMS_MOD, W.CLAIMS_MOD = saved_cl
        CLAIMS.reset()
