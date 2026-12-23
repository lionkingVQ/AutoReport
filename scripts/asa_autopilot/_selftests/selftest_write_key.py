"""selftest_write_key — chìa GHI theo org Apple Ads (gọi từ nhóm writer, 11/11/2026).

Chìa ghi riêng org `asa-write-credentials-<orgId>.json` thắng file mặc định; writer kiểm chìa THẤY org (GET /acls) trước
mọi lệnh đọc/ghi thực thể và từ chối KEY_ORG_UNSEEN; preflight nói rõ file nào được dùng và (chỉ trên runner) chìa có
thấy org không. Offline tuyệt đối: gốc repo giả ZZ/YY (fake root đang bật), client giả / lớp mạng giả, không đọc
nội dung chìa nào (file chìa giả chỉ để kiểm TỒN TẠI)."""
from __future__ import annotations

import inspect
import shutil
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

from asa_autopilot import fakes
from asa_autopilot import model as M
from asa_autopilot._selftests import Harness
from asa_autopilot.model import EntityKind, EntityRef, Field, Op, WriteRequest, WriteStatus

NOW = datetime(2026, 11, 7, 3, 0, tzinfo=timezone.utc)
PK = fakes.FAKE_SECRET_KEYS["permit"]
ORG = fakes.FAKE_ORG
OTHER_ORG = "900777"
K1 = EntityRef(EntityKind.KEYWORD, "100", "200", "301", "alpha", "EXACT")


def _req(**kw) -> WriteRequest:
    base = dict(product=fakes.FAKE_CODE, entity=K1, field=Field.BID, op=Op.SET, value=0.9, expect_before=1.0,
                kpi_cpi=2.0, month_budget=3000.0, month_projection_after=3000.0, reason="selftest")
    base.update(kw)
    return WriteRequest(**base)


def _fake_client(verify_exc: Exception | None = None):
    """FakeAsaClient (selftest writer) + verify_org_access giả: None = thấy org; Exception = ném đúng lỗi đó."""
    from asa_autopilot._selftests import selftest_writer as SW
    c = SW._client()
    calls: list[int] = []

    def verify():
        calls.append(1)
        if verify_exc is not None:
            raise verify_exc
    c.verify_org_access = verify
    c.verify_calls = calls
    return c


class _Factory:
    """client_factory giả cho write_key_status: ghi (creds, org), trả client có verify_org_access giả."""

    def __init__(self, exc: Exception | None = None):
        self.calls: list[tuple[Path, str]] = []
        self.exc = exc

    def __call__(self, creds, org):
        self.calls.append((Path(creds), str(org)))
        exc = self.exc

        class _C:
            profile = "v5"

            def verify_org_access(self):
                if exc is not None:
                    raise exc
        return _C()


def _stub_http(W, tmp: Path, profile: str, acls_payload):
    """HttpAsaClient thật với lớp mạng giả: chỉ /acls trả `acls_payload`; GET khác trả thực thể rỗng; ghi lại lệnh."""
    c = W.HttpAsaClient(tmp / "none.json", ORG, profile=profile)
    sent: list[tuple[str, str, bool]] = []

    def fake_request(method, path, body=None, *, retry_401=True, context=True):
        sent.append((method, path, context))
        if path == "/acls":
            if isinstance(acls_payload, Exception):
                raise acls_payload
            return acls_payload, f"rid-{len(sent)}"
        return None, f"rid-{len(sent)}"
    c._request = fake_request
    c.sent = sent
    return c


def _resolver(h: Harness, tmp: Path, W) -> None:
    sd = tmp / "wk_resolver"
    shutil.rmtree(sd, ignore_errors=True)
    sd.mkdir(parents=True)
    h.check("WK1 chưa có file nào → đường dẫn file mặc định (preflight/writer tự báo thiếu)",
            W.write_credentials_path(sd, ORG) == sd / M.WRITE_CREDENTIALS_FILE)
    (sd / M.WRITE_CREDENTIALS_FILE).write_text("{}", encoding="utf-8")
    h.check("WK1 chỉ có file mặc định → dùng file mặc định",
            W.write_credentials_path(sd, ORG) == sd / M.WRITE_CREDENTIALS_FILE)
    per_org = sd / M.WRITE_CREDENTIALS_ORG_FILE.format(org=ORG)
    per_org.write_text("{}", encoding="utf-8")
    h.check("WK1 có file riêng org → file riêng org THẮNG file mặc định",
            W.write_credentials_path(sd, ORG) == per_org and per_org.name == f"asa-write-credentials-{ORG}.json")
    h.check("WK1 file riêng của org KHÁC không được dùng cho org này → về file mặc định",
            W.write_credentials_path(sd, OTHER_ORG) == sd / M.WRITE_CREDENTIALS_FILE)
    (sd / M.WRITE_CREDENTIALS_ORG_FILE.format(org="x")).write_text("{}", encoding="utf-8")
    h.check("WK1 orgId không phải dãy số / rỗng → chỉ xét file mặc định (không ghép chuỗi lạ vào tên file)",
            W.write_credentials_path(sd, "x") == sd / M.WRITE_CREDENTIALS_FILE
            and W.write_credentials_path(sd, "../" + ORG) == sd / M.WRITE_CREDENTIALS_FILE
            and W.write_credentials_path(sd, "") == sd / M.WRITE_CREDENTIALS_FILE
            and W.write_credentials_path(sd, int(ORG)) == per_org)
    shutil.rmtree(sd, ignore_errors=True)


def _engine_and_cli(h: Harness, fr, W) -> None:
    from asa_autopilot import run as RUN
    sd = fr.secrets_dir()
    sd.mkdir(parents=True, exist_ok=True)
    # engine dựng đường dẫn từ gốc repo ĐÃ resolve (registry.repo_root); thư mục tạm của Windows có thể ở dạng tên ngắn
    # 8.3 (LUONGT~1) → so trên đường dẫn đã resolve, không thì cùng một file mà khác chuỗi (đỏ giả theo máy)
    sd = sd.resolve()
    default = sd / M.WRITE_CREDENTIALS_FILE
    per_org = sd / M.WRITE_CREDENTIALS_ORG_FILE.format(org=ORG)
    try:
        run = SimpleNamespace(bundle=SimpleNamespace(org_id=ORG))
        default.write_text("{}", encoding="utf-8")
        cl = RUN._client_for(run, fake=False)
        h.check("WK2 executor (_client_for) chỉ có file mặc định → client dùng file mặc định, org của bundle",
                isinstance(cl, W.HttpAsaClient) and cl.creds_path == default and cl.org_id == ORG,
                str(getattr(cl, "creds_path", None)))
        per_org.write_text("{}", encoding="utf-8")
        cl = RUN._client_for(run, fake=False)
        h.check("WK2 executor: có file riêng org → client dùng file riêng org",
                cl.creds_path == per_org and cl.org_id == ORG, str(cl.creds_path))
        h.check("WK2 client tiêm vào (selftest/mô phỏng) vẫn thắng — không đụng chìa",
                RUN._client_for(run, fake=False, client="X") == "X")
        spec = W.product_spec(fakes.FAKE_CODE)
        a = SimpleNamespace(apply=True, profile=None)
        h.check("WK3 CLI --apply: chọn chìa ghi như executor (riêng org > mặc định)",
                W._cli_client(a, spec).creds_path == per_org)
        per_org.unlink()
        h.check("WK3 CLI --apply: không có file riêng org → file mặc định", W._cli_client(a, spec).creds_path == default)
        default.unlink()
        try:
            W._cli_client(a, spec)
            why = ""
        except W.Refused as e:
            why = f"{e.code}: {e}"
        h.check("WK3 CLI --apply thiếu cả hai file → NO_CREDENTIALS nêu tên file riêng org + file mặc định",
                why.startswith("NO_CREDENTIALS") and per_org.name in why and M.WRITE_CREDENTIALS_FILE in why, why)
    finally:
        for p in (default, per_org):
            if p.exists():
                p.unlink()


def _preflight(h: Harness, fr, W) -> None:
    from asa_autopilot import run as RUN
    sd = fr.secrets_dir()
    sd.mkdir(parents=True, exist_ok=True)
    sd = sd.resolve()       # như _engine_and_cli: so trên đường dẫn đã resolve (tên ngắn 8.3 của thư mục tạm Windows)
    default = sd / M.WRITE_CREDENTIALS_FILE
    per_org = sd / M.WRITE_CREDENTIALS_ORG_FILE.format(org=ORG)
    try:
        f0 = _Factory()
        ok, miss = RUN.write_key_status(fakes.FAKE_CODE, runner=True, client_factory=f0)
        h.check("WK4 preflight: không có chìa ghi nào → THIẾU, nêu file riêng org + file mặc định, không hỏi Apple",
                not ok and len(miss) == 1 and per_org.name in miss[0] and M.WRITE_CREDENTIALS_FILE in miss[0]
                and f0.calls == [], str(miss))
        default.write_text("{}", encoding="utf-8")
        f1 = _Factory()
        ok, miss = RUN.write_key_status(fakes.FAKE_CODE, runner=False, client_factory=f1)
        h.check("WK4 preflight trên máy KHÔNG giữ khoá: nói file nào sẽ dùng (mặc định), KHÔNG hỏi Apple",
                not miss and len(ok) == 1 and M.WRITE_CREDENTIALS_FILE in ok[0] and "mặc định" in ok[0]
                and "chỉ kiểm trên máy giữ khoá" in ok[0] and f1.calls == [], str(ok))
        per_org.write_text("{}", encoding="utf-8")
        f2 = _Factory()
        ok, miss = RUN.write_key_status(fakes.FAKE_CODE, runner=True, client_factory=f2)
        h.check("WK4 preflight trên runner: file riêng org được chọn + hỏi Apple bằng ĐÚNG file đó, org của sản phẩm",
                not miss and len(ok) == 1 and per_org.name in ok[0] and "riêng org" in ok[0] and "thấy org" in ok[0]
                and f2.calls == [(per_org, ORG)], f"{ok} {f2.calls}")
        f3 = _Factory(W.KeyOrgUnseen(f"GET /acls (v5): chìa {per_org.name} không thấy org {ORG}"))
        ok, miss = RUN.write_key_status(fakes.FAKE_CODE, runner=True, client_factory=f3)
        h.check("WK4 preflight: chìa KHÔNG thấy org → THIẾU, nói rõ file + org + KEY_ORG_UNSEEN + tên file cần cấp",
                not ok and len(miss) == 1 and "KHÔNG thấy org" in miss[0] and "KEY_ORG_UNSEEN" in miss[0]
                and per_org.name in miss[0], str(miss))
        f4 = _Factory(W.ApiError(503, "tạm lỗi"))
        ok, miss = RUN.write_key_status(fakes.FAKE_CODE, runner=True, client_factory=f4)
        h.check("WK4 preflight: hỏi Apple lỗi → THIẾU 'không kiểm được' (không coi là thấy org)",
                not ok and len(miss) == 1 and "Không kiểm được" in miss[0], str(miss))
        ok, miss = RUN.write_key_status("QQ", runner=True, client_factory=_Factory())
        h.check("WK4 preflight: sản phẩm chưa khai org Apple Ads → THIẾU, không lùi về chìa của sản phẩm khác",
                not ok and len(miss) == 1 and "Không chọn được chìa ghi" in miss[0], str(miss))
        src = inspect.getsource(RUN.cmd_preflight)
        h.check("WK4 cmd_preflight gọi write_key_status theo máy GIỮ khoá (D3 — claim_hold) + năng lực ghi (D7), không "
                "còn chỉ kiểm file mặc định tồn tại", "write_key_status(code, runner=is_r)" in src
                and "claim_hold(code" in src and "write_capability(" in src and "M.WRITE_CREDENTIALS_FILE" not in src)
    finally:
        for p in (default, per_org):
            if p.exists():
                p.unlink()


def _verify_http(h: Harness, tmp: Path, W) -> None:
    c = _stub_http(W, tmp, "v5", {"data": [{"orgId": 5551}, {"orgId": int(ORG)}]})
    c.verify_org_access()
    c.verify_org_access()
    h.check("WK5 v5 verify: GET /acls KHÔNG kèm ngữ cảnh, org có trong data[] → qua; lần 2 không hỏi lại",
            c.sent == [("GET", "/acls", False)], str(c.sent))
    c = _stub_http(W, tmp, "v5", {"data": [{"orgId": 5551}]})
    h.raises("WK5 v5 verify: chìa không thấy org → KeyOrgUnseen", W.KeyOrgUnseen, c.verify_org_access)
    h.raises("WK5 v5 verify: lần 2 vẫn KeyOrgUnseen (nhớ, không hỏi lại)", W.KeyOrgUnseen, c.verify_org_access)
    h.check("WK5 v5 verify: chỉ 1 lượt GET /acls cho 2 lần kiểm", len(c.sent) == 1, str(c.sent))
    h.check("WK5 KeyOrgUnseen là ApiError (caller cũ bắt ApiError vẫn từ chối)", issubclass(W.KeyOrgUnseen, W.ApiError))
    c = _stub_http(W, tmp, "v5", None)
    try:
        c.verify_org_access()
        kind = "không ném"
    except W.KeyOrgUnseen:
        kind = "KeyOrgUnseen"
    except W.ApiError:
        kind = "ApiError"
    h.check("WK5 v5 /acls không có danh sách (404/rỗng) → ApiError thường (không kết luận 'không thấy'), không nhớ",
            kind == "ApiError" and not c._org_seen and c._org_unseen is None, kind)
    c = _stub_http(W, tmp, "v5", W.ApiError(500, "tạm lỗi"))
    h.raises("WK5 v5 /acls lỗi 5xx → ném ApiError", W.ApiError, c.verify_org_access)
    h.check("WK5 lỗi tạm KHÔNG bị nhớ (lượt sau hỏi lại)", not c._org_seen and c._org_unseen is None)
    c = _stub_http(W, tmp, "v1", {"result": {"acls": [{"adAccount": {"id": 8001, "orgId": int(ORG)}}]}})
    c.verify_org_access()
    h.check("WK5 v1 verify = ad_account_id() (đường đọc sẵn có): thấy org → adAccountId nhớ, GET /acls không ngữ cảnh",
            c._ad_account == "8001" and c.sent == [("GET", "/acls", False)], str(c.sent))
    c = _stub_http(W, tmp, "v1", {"result": {"acls": ["rác", {"adAccount": {"id": 8001, "orgId": 5551}}]}})
    h.raises("WK5 v1 verify: không có ad account thuộc org (bỏ qua phần tử rác) → KeyOrgUnseen", W.KeyOrgUnseen,
             c.verify_org_access)
    c = _stub_http(W, tmp, "v1", None)
    try:
        c.verify_org_access()
        kind = "không ném"
    except W.KeyOrgUnseen:
        kind = "KeyOrgUnseen"
    except W.ApiError:
        kind = "ApiError"
    h.check("WK5 v1 /acls không có danh sách → ApiError thường (không kết luận 'không thấy'), không nhớ",
            kind == "ApiError" and c._org_unseen is None and c._ad_account is None, kind)


def _writer(h: Harness, tmp: Path, W) -> None:
    logd = tmp / "wk_wlog"
    sl: list = []

    def wr(r, c):
        return W.write(r, c, now=NOW, log_dir=logd, permit_key=PK, sleep=sl.append)

    def apply_req(aid: str) -> WriteRequest:
        from asa_autopilot.core import ledger
        r = _req()
        r.apply, r.action_id = True, aid
        r.permit = ledger.issue_permit(PK, aid, *W.permit_subject(r))
        return r

    unseen = W.KeyOrgUnseen(f"GET /acls (v5): chìa asa-write-credentials.json không thấy org {ORG}")
    c = _fake_client(unseen)
    res = wr(_req(), c)
    h.check("WK6 writer chạy thử: chìa không thấy org → REFUSED KEY_ORG_UNSEEN, 0 lệnh gửi, nêu file chìa cần cấp",
            res.status == WriteStatus.REFUSED and res.refused_reason == "KEY_ORG_UNSEEN" and c.sends == 0
            and M.WRITE_CREDENTIALS_ORG_FILE.format(org=ORG) in res.detail, f"{res.refused_reason} {res.detail}")
    c = _fake_client(unseen)
    res = wr(apply_req("AS-ZZ-20261107-81"), c)
    h.check("WK6 writer ghi thật (lệnh giảm, giấy phép hợp lệ): chìa không thấy org → KEY_ORG_UNSEEN, 0 lệnh gửi",
            res.refused_reason == "KEY_ORG_UNSEEN" and c.sends == 0 and c.verify_calls == [1],
            f"{res.refused_reason} {res.detail}")
    for exc, code in ((W.ApiError(503, "tạm lỗi"), "READ_FAILED"), (W.RateLimited(5), "READ_RATE_LIMITED"),
                      (W.TransportTimeout("mất mạng"), "READ_FAILED"), (FileNotFoundError("k.json"), "NO_CREDENTIALS")):
        c = _fake_client(exc)
        res = wr(apply_req("AS-ZZ-20261107-82"), c)
        h.check(f"WK6 không kiểm được chìa thấy org ({type(exc).__name__}) → REFUSED {code}, 0 lệnh gửi",
                res.status == WriteStatus.REFUSED and res.refused_reason == code and c.sends == 0,
                f"{res.status} {res.refused_reason}")
    c = _fake_client(None)
    res = wr(_req(), c)
    h.check("WK6 chìa thấy org → writer đi tiếp như cũ (DRY_RUN), verify gọi đúng 1 lần",
            res.status == WriteStatus.DRY_RUN and c.verify_calls == [1], f"{res.status} {res.refused_reason}")
    c = _fake_client(None)
    c.org_id = OTHER_ORG
    res = wr(_req(), c)
    h.check("WK6 client trỏ org khác → ORG_MISMATCH vẫn chặn TRƯỚC (không hỏi /acls)",
            res.refused_reason == "ORG_MISMATCH" and c.verify_calls == [], res.refused_reason)
    hc = _stub_http(W, tmp, "v5", {"data": [{"orgId": 5551}]})
    res = wr(apply_req("AS-ZZ-20261107-83"), hc)
    h.check("WK6 HttpAsaClient v5 (mạng giả) chìa không thấy org → KEY_ORG_UNSEEN; chỉ GET /acls, không GET/PUT thực thể",
            res.refused_reason == "KEY_ORG_UNSEEN" and hc.sent == [("GET", "/acls", False)],
            f"{res.refused_reason} {hc.sent}")
    # ASA-8: client KHÔNG có verify_org_access mà không khai là client giả → ghi thật bị từ chối (không coi là thấy org)
    c = _fake_client(None)
    del c.verify_org_access
    c.is_fake = False
    res = wr(apply_req("AS-ZZ-20261107-84"), c)
    h.check("WK6 ghi thật qua client không có phép kiểm chìa thấy org (không phải client giả) → REFUSED "
            "KEY_ORG_UNVERIFIED, 0 lệnh gửi", res.status == WriteStatus.REFUSED
            and res.refused_reason == "KEY_ORG_UNVERIFIED" and c.sends == 0, f"{res.status} {res.refused_reason}")
    res = wr(_req(), c)
    h.check("WK6 chạy thử (không ghi) qua client đó → không bị chặn bởi phép kiểm (DRY_RUN)",
            res.status == WriteStatus.DRY_RUN, f"{res.status} {res.refused_reason}")
    c = _fake_client(None)
    del c.verify_org_access
    res = wr(apply_req("AS-ZZ-20261107-85"), c)
    h.check("WK6 client giả khai is_fake=True không có phép kiểm → ghi giả đi tiếp như cũ (APPLIED)",
            res.status == WriteStatus.APPLIED and c.sends == 1, f"{res.status} {res.refused_reason} {res.detail}")
    h.check("WK6 trần cứng của writer không đổi",
            (W.HARD_BID_STEP, W.HARD_CPA_STEP, W.HARD_BUDGET_STEP, W.HARD_BID_MAX_X_KPI, W.HARD_CPA_MAX_X_KPI,
             W.HARD_MONTH_CEILING, W.HARD_MAGNITUDE, W.HARD_CURRENCY) == (0.25, 0.20, 0.50, 1.0, 1.2, 1.5,
                                                                         (0.02, 50.0), "USD"))


def _brake_alert(h: Harness) -> None:
    from asa_autopilot import run as RUN
    kw = EntityRef(EntityKind.KEYWORD, "100", "200", "301", "alpha", "EXACT")

    def act(i, direction):
        return M.Action(action_id=f"AS-ZZ-20261107-{i:02d}", product=fakes.FAKE_CODE, rule_id=M.RuleId.R1_BRAKE,
                        entity=kw, field=M.Field.BID, op=M.Op.SET, before=1.0, after=0.8, direction=direction,
                        cell="M1|GENERIC")

    def res(i):
        return M.ExecResult(f"AS-ZZ-20261107-{i:02d}", M.ActionState.REFUSED,
                            write=M.WriteResult(status=M.WriteStatus.REFUSED, refused_reason="KEY_ORG_UNSEEN"))
    a = RUN.brake_unavailable_alert([act(1, M.Direction.DOWN)], [res(1)])
    h.check("WK7 lệnh phanh bị KEY_ORG_UNSEEN → cảnh báo khẩn MAT_PHANH (ô mất phanh tự động tới khi cấp chìa đúng org)",
            bool(a) and a["kind"] == "MAT_PHANH" and a["urgent"] and "KEY_ORG_UNSEEN" in a["text"], str(a))
    h.check("WK7 lệnh TĂNG bị KEY_ORG_UNSEEN → không báo mất phanh",
            RUN.brake_unavailable_alert([act(2, M.Direction.UP)], [res(2)]) is None)


def _executor_gate(h: Harness, tmp: Path, fr, W) -> None:
    """ASA-1: executor kiểm chìa thấy org MỘT lần TRƯỚC vòng lệnh (trước cả GET live) — chìa không thấy org / không kiểm
    được thì không lệnh nào chạm Apple; lệnh phanh/giảm kết cục REFUSED kèm mã → run.brake_unavailable_alert ra
    MAT_PHANH (trước đây GET live ném 403/None → ABORTED im lặng)."""
    from asa_autopilot import executor as X
    from asa_autopilot import run as RUN
    from asa_autopilot.core import ledger
    from asa_autopilot._selftests import selftest_writer as SW
    keys = dict(fakes.FAKE_SECRET_KEYS)
    orig = X._guards
    g = SW._Guards()
    X._guards = lambda: g
    n = [0]

    def ldir(*, killed: bool = False) -> Path:
        n[0] += 1
        d = tmp / f"wk_ex{n[0]}" / "ledger"
        shutil.rmtree(d.parent, ignore_errors=True)
        ents = [ledger.entry("SELFCHECK", product=fakes.FAKE_CODE, ok=True, engine_hash="h-engine")]
        if killed:
            ents.append(ledger.entry("KILL", product=fakes.FAKE_CODE, source="email", reason="DUNG giả lập"))
        ledger.append(d, ents, key=keys["ledger"], now=NOW)
        return d

    def acts():
        return [SW._act(1, SW.K1, after=0.8), SW._act(2, SW.K2, after=1.1, direction=M.Direction.UP)]

    def go(client, d=None):
        a = acts()
        d = d or ldir()
        res = X.execute(a, bundle=SW._bundle(fr), ctx=SW._ctx(), gctx=SW._gctx(), client=client, ledger_dir=d,
                        keys=keys, now=NOW, sleep=lambda _s: None)
        return a, res, d

    def gets(c) -> int:
        return sum(1 for x in c.calls if x[0] == "GET")

    try:
        unseen = W.KeyOrgUnseen(f"GET /acls (v5): chìa asa-write-credentials.json không thấy org {ORG}")
        c = _fake_client(unseen)
        a, res, d = go(c)
        al = RUN.brake_unavailable_alert(a, res)
        h.check("WK8 executor: chìa không thấy org → MỌI lệnh REFUSED KEY_ORG_UNSEEN, 0 GET live, 0 lệnh gửi, kiểm "
                "chìa đúng 1 lần", [r.state for r in res] == [M.ActionState.REFUSED] * 2
                and all(r.write is not None and r.write.refused_reason == "KEY_ORG_UNSEEN" for r in res)
                and gets(c) == 0 and c.sends == 0 and c.verify_calls == [1],
                str([(r.state, r.write and r.write.refused_reason, r.detail[:60]) for r in res]))
        h.check("WK8 executor → run.brake_unavailable_alert: lệnh phanh bị KEY_ORG_UNSEEN ⇒ MAT_PHANH khẩn (chỉ đếm "
                "lệnh giảm, không đếm lệnh tăng)", bool(al) and al["kind"] == "MAT_PHANH" and al["urgent"]
                and "KEY_ORG_UNSEEN" in al["text"] and al["text"].startswith("1 lệnh"), str(al))
        ev = [(e.get("event"), e.get("action_id")) for e in ledger.read(d)]
        h.check("WK8 executor: sổ ghi REFUSED cho từng lệnh (không INTENT — không lệnh nào gửi đi), chuỗi băm hợp lệ",
                ("REFUSED", "AS-ZZ-20261107-01") in ev and ("REFUSED", "AS-ZZ-20261107-02") in ev
                and not any(e[0] == "INTENT" for e in ev) and ledger.verify(ledger.read(d), keys["ledger"])[0], str(ev))
        for exc, code in ((FileNotFoundError("asa-write-credentials.json"), "NO_CREDENTIALS"),
                          (W.ApiError(403, "forbidden"), "KEY_ORG_UNVERIFIED"),
                          (W.ApiError(None, "chìa thiếu trường: keyId"), "KEY_ORG_UNVERIFIED")):
            c = _fake_client(exc)
            a, res, _d = go(c)
            al = RUN.brake_unavailable_alert(a, res)
            h.check(f"WK8 executor: kiểm chìa {type(exc).__name__}({getattr(exc, 'status', '')}) → REFUSED {code}, "
                    "0 lệnh gửi, MAT_PHANH", all(r.state == M.ActionState.REFUSED and r.write.refused_reason == code
                                                for r in res) and c.sends == 0 and gets(c) == 0
                    and bool(al) and code in al["text"], str([(r.state, r.write and r.write.refused_reason) for r in res]))
        c = _fake_client(None)
        del c.verify_org_access
        c.is_fake = False
        a, res, _d = go(c)
        al = RUN.brake_unavailable_alert(a, res)
        h.check("WK8 executor: client thật/lớp bọc KHÔNG có verify_org_access → REFUSED KEY_ORG_UNVERIFIED (không bao giờ "
                "coi là thấy org), 0 GET, MAT_PHANH", all(r.state == M.ActionState.REFUSED
                                                          and r.write.refused_reason == "KEY_ORG_UNVERIFIED" for r in res)
                and gets(c) == 0 and c.sends == 0 and bool(al), str([(r.state, r.detail[:60]) for r in res]))
        for exc in (W.ApiError(503, "tạm lỗi"), W.RateLimited(5), W.TransportTimeout("mất mạng")):
            c = _fake_client(exc)
            a, res, _d = go(c)
            h.check(f"WK8 executor: lỗi tạm khi kiểm chìa ({type(exc).__name__}) → ABORTED cả lượt, 0 lệnh gửi, không "
                    "báo mất phanh", [r.state for r in res] == [M.ActionState.ABORTED] * 2 and c.sends == 0
                    and gets(c) == 0 and RUN.brake_unavailable_alert(a, res) is None,
                    str([(r.state, r.detail[:60]) for r in res]))
        c = _fake_client(None)
        a, res, _d = go(c)
        h.check("WK8 executor: chìa thấy org → chạy như cũ (2 lệnh EXECUTED)",
                [r.state for r in res] == [M.ActionState.EXECUTED] * 2 and c.sends == 2 and c.verify_calls[:1] == [1],
                str([(r.state, r.detail[:80]) for r in res]))
        c = SW._client()
        a, res, _d = go(c)
        h.check("WK8 executor: client giả (is_fake) không khai phép kiểm → chạy như cũ (khô)",
                [r.state for r in res] == [M.ActionState.EXECUTED] * 2, str([(r.state, r.detail[:80]) for r in res]))
        c = _fake_client(unseen)
        a, res, _d = go(c, ldir(killed=True))
        h.check("WK8 executor: sản phẩm đang DỪNG → không kiểm chìa, mọi lệnh ABORTED theo KILL (không MAT_PHANH)",
                c.verify_calls == [] and [r.state for r in res] == [M.ActionState.ABORTED] * 2
                and RUN.brake_unavailable_alert(a, res) is None, str([(r.state, r.detail[:60]) for r in res]))
    finally:
        X._guards = orig


def checks(h: Harness, tmp: Path, fr) -> None:
    """Gọi trong fake root đang bật (selftest_writer.run)."""
    import asa_update as W
    _resolver(h, tmp, W)
    _engine_and_cli(h, fr, W)
    _preflight(h, fr, W)
    _verify_http(h, tmp, W)
    _writer(h, tmp, W)
    _brake_alert(h)
    _executor_gate(h, tmp, fr, W)
