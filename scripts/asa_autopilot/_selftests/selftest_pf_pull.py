"""selftest_pf_pull — asa_portfolio_pull.py (search term + SOV hằng ngày của máy) chọn ĐÚNG chìa Apple Ads (gọi từ nhóm data).

Sự cố 11/11/2026: script mặc định chìa CHUNG, lệnh kéo của máy (run.pull_commands) không truyền --config → sản phẩm có
tài khoản Apple Ads riêng (org riêng, chìa riêng khai `asa_credentials`) bị v1 báo "không thấy ad account" → rơi v5 →
HTTP 403, search term/SOV mất mỗi ngày. Nay script tự chọn chìa theo registry của các app trong --apps, kiểm chìa↔org
trước khi kéo, và làm mới danh sách campaign cũ. Toàn bộ offline: client giả (không token, không mạng), gốc repo giả."""
from __future__ import annotations

import contextlib
import io
import json
import os
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from asa_autopilot import fakes
from asa_autopilot._selftests import Harness

CODE, SIB, ORG = fakes.FAKE_CODE, fakes.FAKE_SIBLING, fakes.FAKE_ORG
NOW = datetime(2026, 6, 22, 10, 0, tzinfo=timezone.utc)
KEY_ZZ = "config/asa-api-credentials-ZZ.json"
KEY_YY = "config/asa-api-credentials-YY.json"
SHARED = "config/asa-api-credentials.json"


def _set_registry(fr: Any, **per_code: dict) -> None:
    """Ghi lại projects.json của gốc giả: per_code = {mã: {trường: giá trị | None (xoá)}}; mã mới → thêm sản phẩm."""
    p = fr.root / "config" / "projects.json"
    cfg = json.loads(p.read_text(encoding="utf-8"))
    for code, fields in per_code.items():
        ent = cfg["projects"].setdefault(code, {"name": f"Synthetic {code}", "active": True, "tier": "test"})
        for k, v in fields.items():
            if v is None:
                ent.pop(k, None)
            else:
                ent[k] = v
    p.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
    fakes._clear_caches()


class _Api:
    """Apple Ads GIẢ cho asa_portfolio_pull: trả /v1/acls, GET /campaigns, báo cáo search term. Ghi lại mọi lệnh gọi."""

    def __init__(self, *, acls_orgs: list[str] | None = None, acls_error: int | None = None,
                 campaigns: list[dict] | None = None, campaigns_error: int | None = None):
        self.acls_orgs = [ORG] if acls_orgs is None else acls_orgs
        self.acls_error = acls_error
        self.campaigns = campaigns or []
        self.campaigns_error = campaigns_error
        self.calls: list[tuple[str, str]] = []

    def __call__(self, method: str, path: str, *, step: str, org_id: str | None = None, params: Any = None,
                 json_body: Any = None, retry_unauthorized: bool = True, retries: int = 6, context: Any = None) -> Any:
        import asa_pull as AP
        self.calls.append((method, path))
        if path.endswith("/acls"):
            if self.acls_error:
                raise AP.AsaApiError(step, method, path, self.acls_error, "giả")
            return {"result": {"acls": [{"adAccount": {"id": 70 + i, "orgId": o}}
                                        for i, o in enumerate(self.acls_orgs)]}}
        if method == "GET" and path == "/campaigns":
            if self.campaigns_error:
                raise AP.AsaApiError(step, method, path, self.campaigns_error, "giả")
            return {"data": list(self.campaigns), "pagination": {"totalResults": len(self.campaigns)}}
        if method == "POST" and path.startswith("/reports/campaigns/") and path.endswith("/searchterms"):
            cid = path.split("/")[3]
            row = {"metadata": {"campaignId": int(cid), "adGroupId": 11, "keywordId": 7, "keyword": "xx dictionary",
                                "matchType": "EXACT", "searchTermText": f"xx dictionary {cid}"},
                   "granularity": [{"date": "2026-06-20", "impressions": 10, "taps": 2, "totalInstalls": 1,
                                    "localSpend": {"amount": "1.5", "currency": "USD"}}]}
            return {"data": {"reportingDataResponse": {"row": [row]}}, "pagination": {"totalResults": 1}}
        raise AP.AsaApiError(step, method, path, 404, "đường giả chưa khai")

    def n(self, method: str, path: str) -> int:
        return sum(1 for m, p in self.calls if m == method and (p == path or p.endswith(path)))


def _v1_client(api: _Api, org: str = ORG) -> Any:
    import asa_pull as AP
    cli = AP.AppleAdsV1Client(AP.AsaConfig("a", "b", "c", org, Path("k"), Path("c")), api="auto",
                              today=date(2026, 11, 9))
    cli.obtain_token = lambda: None          # không token thật
    cli.request_json = api                   # không mạng: mọi lệnh gọi (kể cả /v1/acls của ad_account_for) vào _Api
    return cli


def _camp(cid: int, adam: str, market: str = "M1") -> dict:
    return {"id": cid, "name": f"{market}_camp_{cid}", "adamId": int(adam), "status": "ENABLED",
            "countriesOrRegions": [market], "dailyBudgetAmount": {"amount": "9", "currency": "USD"}}


def _unit(h: Harness, tmp: Path) -> None:
    with fakes.fake_root(tmp / "pf_unit", project_env=CODE) as fr:
        import asa_pull as AP
        import asa_portfolio_pull as PF
        from asa_autopilot import run as RUN

        # PF1 — hợp đồng máy → script: lệnh kéo không truyền --config, script tự lấy chìa khai cho các app
        _set_registry(fr, **{CODE: {"asa_credentials": KEY_ZZ}, SIB: {"asa_credentials": KEY_ZZ}})
        cmd = RUN.pull_commands(CODE, now=NOW)[-1]
        apps = cmd[cmd.index("--apps") + 1].split(",")
        got = PF.resolve_credentials(apps, None)
        h.check("pf: lệnh kéo search term/SOV của máy KHÔNG truyền --config, script tự chọn chìa khai cho các app "
                "(asa_credentials) — không rơi về chìa chung",
                "--config" not in cmd and sorted(apps) == sorted([CODE, SIB]) and got == AP.ROOT / KEY_ZZ,
                f"{cmd} → {got}")
        h.check("pf: chìa giải cho nhóm = chìa asa_pull giải cho từng sản phẩm (một nguồn sự thật)",
                got == AP._default_config_for(CODE) == AP._default_config_for(SIB))

        # PF2 — --config tường minh thắng
        h.check("pf: --config tường minh thắng registry",
                PF.resolve_credentials(apps, str(tmp / "x.json")) == tmp / "x.json")

        # PF3 — cùng org nhưng hai chìa khác nhau → dừng, nêu rõ chìa ← mã
        _set_registry(fr, **{SIB: {"asa_credentials": KEY_YY}})
        try:
            PF.resolve_credentials(apps, None)
            msg = ""
        except SystemExit as e:
            msg = str(e)
        h.check("pf: các app trỏ chìa khác nhau → SystemExit nêu cả hai chìa và mã (không lấy chìa của mã đầu)",
                KEY_ZZ in msg and KEY_YY in msg and f"← {CODE}" in msg and f"← {SIB}" in msg, msg)

        # PF4 — không khai chìa riêng → chìa chung (giữ hành vi của org dùng chìa chung)
        _set_registry(fr, **{CODE: {"asa_credentials": None}, SIB: {"asa_credentials": None}})
        h.check("pf: không app nào khai asa_credentials → chìa chung như cũ",
                PF.resolve_credentials(apps, None) == AP.ROOT / SHARED)

        # PF5 — orgId trong file chìa ≠ org của --apps → dừng trước khi gọi Apple
        h.raises("pf: orgId của file chìa lệch org --apps → SystemExit", SystemExit,
                 PF.check_credentials_org, "999", ORG, Path("k.json"))
        try:
            PF.check_credentials_org("999", ORG, Path("k.json"))
            msg = ""
        except SystemExit as e:
            msg = str(e)
        h.check("pf: thông điệp lệch nêu cả hai org + tên file chìa", "999" in msg and ORG in msg and "k.json" in msg, msg)
        ok = True
        for cfg_org in ("", None, ORG, f" {ORG} "):
            try:
                PF.check_credentials_org(cfg_org, ORG, Path("k.json"))
            except SystemExit:
                ok = False
        h.check("pf: file chìa không ghi orgId hoặc orgId khớp → không chặn", ok)

        # PF6 — sổ đọc qua registry.repo_root() (gốc giả), --apps trải nhiều org → dừng trước khi nạp chìa
        h.check("pf: adamId/org đọc từ sổ của gốc repo đang xét (CLAUDE_PROJECT_DIR), không từ gốc mã",
                PF.resolve_org_id([CODE, SIB], None) == ORG
                and set(PF.load_app_registry([CODE, SIB])) == {fakes.FAKE_ADAM, fakes.FAKE_SIBLING_ADAM})
        _set_registry(fr, XX={"asa_adam_id": "900000003", "asa_org_id": "900002", "markets": ["M1"]})
        h.raises("pf: --apps trải hai org → SystemExit", SystemExit, PF.resolve_org_id, [CODE, "XX"], None)

        # PF7 — phân tích GET /v1/acls (thuần)
        acl = lambda *orgs: {"result": {"acls": [{"adAccount": {"id": 1 + i, "orgId": o}} for i, o in enumerate(orgs)]}}
        mm = PF.v1_org_mismatch(acl("173", "8832"), ORG)
        h.check("pf: /v1/acls liệt kê tài khoản org KHÁC, không có org --apps → thông điệp lệch chìa↔org",
                bool(mm) and "173" in mm and "8832" in mm and ORG in mm, str(mm))
        h.check("pf: /v1/acls có org --apps → không lệch", PF.v1_org_mismatch(acl("173", ORG), ORG) is None)
        h.check("pf: /v1/acls rỗng / hình dạng lạ / tài khoản thiếu orgId → không kết luận (None, giữ đường cũ)",
                PF.v1_org_mismatch(acl(), ORG) is None and PF.v1_org_mismatch({"x": 1}, ORG) is None
                and PF.v1_org_mismatch(None, ORG) is None
                and PF.v1_org_mismatch({"result": {"acls": [{"adAccount": {"id": 1}}]}}, ORG) is None
                and PF.v1_org_mismatch({"result": {"acls": ["lạ"]}}, ORG) is None)

        # PF8 — preflight trên client v1 giả
        api = _Api(acls_orgs=["173", ORG])
        cli = _v1_client(api)
        PF.preflight_v1_org(cli, ORG, Path("k.json"))
        cli.ad_account_for(ORG)
        h.check("pf: preflight thấy org → đi tiếp; adAccountId được nhớ (lượt kéo không gọi /acls lần nữa)",
                api.n("GET", "/acls") == 1, str(api.calls))
        api = _Api(acls_orgs=["173"])
        try:
            PF.preflight_v1_org(_v1_client(api), ORG, Path("asa-api-credentials.json"))
            msg = ""
        except SystemExit as e:
            msg = str(e)
        h.check("pf: chìa chỉ thấy org khác → dừng với lỗi lệch chìa↔org (không lặng lẽ rơi v5 ăn 403)",
                "173" in msg and ORG in msg and "asa-api-credentials.json" in msg and "--config" in msg, msg)
        quiet = True
        for a in (_Api(acls_orgs=[]), _Api(acls_error=403)):
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    PF.preflight_v1_org(_v1_client(a), ORG, Path("k.json"))
            except SystemExit:
                quiet = False
        h.check("pf: /v1/acls rỗng hoặc lỗi HTTP → preflight không chặn (giữ đường cũ cho caller khác)", quiet)
        a5 = _Api(acls_orgs=["173"])
        v5 = AP.AppleAdsClient(AP.AsaConfig("a", "b", "c", ORG, Path("k"), Path("c")))
        v5.request_json = a5
        PF.preflight_v1_org(v5, ORG, Path("k.json"))
        h.check("pf: --api v5 (client v5) → preflight không gọi gì", a5.calls == [])

        # PF9 — danh sách campaign cũ: chỉ dùng lại khi ghi trong hôm nay
        p = tmp / "camps.csv"
        p.write_text("campaignId\n1\n", encoding="utf-8")
        old = time.time() - 2 * 86400
        os.utime(p, (old, old))
        h.check("pf: danh sách campaign ghi trước hôm nay → không dùng lại; ghi hôm nay → dùng lại; thiếu file → không",
                not PF.campaign_list_fresh(p, date.today()) and PF.campaign_list_fresh(p, date.today() - timedelta(days=2))
                and not PF.campaign_list_fresh(tmp / "khong-co.csv", date.today()))


def _main(h: Harness, tmp: Path) -> None:
    """main() trọn lượt với client giả: đúng lệnh máy gửi (không --config) → chìa của app, preflight, làm mới danh sách."""
    with fakes.fake_root(tmp / "pf_main", project_env=CODE) as fr:
        import asa_pull as AP
        import asa_portfolio_pull as PF
        _set_registry(fr, **{CODE: {"asa_credentials": KEY_ZZ}, SIB: {"asa_credentials": KEY_ZZ}})
        out = tmp / "pf_out"
        start, end = "2026-06-14", "2026-06-20"
        argv = ["--product", CODE, "--apps", f"{CODE},{SIB}", "--start", start, "--end", end,
                "--stages", "searchterms", "--granularity", "DAILY", "--out-dir", str(out)]
        camps_path = out / f"asa_pf_campaigns_{CODE}_{SIB}.csv"
        st_path = out / f"asa_pf_searchterms_{CODE}_{SIB}_{start}_{end}.csv"
        orig = (PF.load_config, PF.make_client)
        seen: dict[str, Any] = {}

        def run(fake: _Api, cfg_org: str = ORG) -> tuple[int | str, str]:
            def load_config(path: Path) -> Any:
                seen["cfg"] = Path(path)
                return AP.AsaConfig("a", "b", "c", cfg_org, Path("k"), Path(path))

            def make_client(config: Any, **_k: Any) -> Any:
                seen["made"] = True
                return _v1_client(fake, org=config.org_id)

            seen.clear()
            PF.load_config, PF.make_client = load_config, make_client
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf):
                    rc: int | str = PF.main(argv)
            except SystemExit as e:
                rc = f"exit:{e}"
            finally:
                PF.load_config, PF.make_client = orig
            return rc, buf.getvalue()

        def st_campaigns() -> set[str]:
            import csv
            with st_path.open(encoding="utf-8-sig") as f:
                return {r["campaignId"] for r in csv.DictReader(f)}

        try:
            # bản danh sách cũ (2 ngày trước) chỉ có camp 1; tài khoản nay có thêm camp 2 (YY, tạo sau) + camp app lạ
            out.mkdir(parents=True, exist_ok=True)
            camps_path.write_text("campaignId,campaignName,adamId,app_code,app_name,markets,status\n"
                                  f"1,M1_camp_1,{fakes.FAKE_ADAM},{CODE},Synthetic ZZ,M1,ENABLED\n", encoding="utf-8-sig")
            old = time.time() - 2 * 86400
            os.utime(camps_path, (old, old))
            api = _Api(campaigns=[_camp(1, fakes.FAKE_ADAM), _camp(2, fakes.FAKE_SIBLING_ADAM, "M2"),
                                  _camp(3, "123456789")])
            rc, log = run(api)
            h.check("pf main: lệnh của máy (không --config) nạp chìa khai cho app, in tên file chìa (không in bí mật)",
                    rc == 0 and seen.get("cfg") == AP.ROOT / KEY_ZZ and "Chìa Apple Ads: asa-api-credentials-ZZ.json" in log,
                    f"rc={rc} cfg={seen.get('cfg')}")
            h.check("pf main: danh sách campaign cũ → kéo lại; camp tạo sau có search term, camp app lạ bị lọc",
                    api.n("GET", "/campaigns") == 1 and st_campaigns() == {"1", "2"}
                    and "2" in camps_path.read_text(encoding="utf-8-sig") and "123456789" not in camps_path.read_text(
                        encoding="utf-8-sig"), f"{api.calls} {st_campaigns() if st_path.exists() else '-'}")

            api2 = _Api(campaigns=[_camp(1, fakes.FAKE_ADAM)])
            rc, _log = run(api2)
            h.check("pf main: danh sách đã kéo HÔM NAY → dùng lại, không gọi GET /campaigns",
                    rc == 0 and api2.n("GET", "/campaigns") == 0 and st_campaigns() == {"1", "2"}, str(api2.calls))

            os.utime(camps_path, (old, old))
            api3 = _Api(campaigns_error=500)
            rc, log = run(api3)
            h.check("pf main: làm mới danh sách lỗi HTTP mà có bản cũ → dùng bản cũ + cảnh báo (search term vẫn kéo)",
                    rc == 0 and st_campaigns() == {"1", "2"} and "không làm mới được danh sách campaign" in log,
                    f"rc={rc}")

            st_path.unlink()
            api4 = _Api(campaigns=[_camp(1, fakes.FAKE_ADAM)])
            rc, _log = run(api4, cfg_org="173")
            h.check("pf main: orgId của file chìa lệch org --apps → dừng TRƯỚC khi dựng client (0 lệnh gọi Apple)",
                    str(rc).startswith("exit:") and "173" in str(rc) and not seen.get("made") and api4.calls == []
                    and not st_path.exists(), str(rc))

            api5 = _Api(acls_orgs=["173"], campaigns=[_camp(1, fakes.FAKE_ADAM)])
            os.utime(camps_path, (old, old))
            rc, _log = run(api5)
            h.check("pf main: /v1/acls chỉ thấy org khác → dừng với lỗi lệch chìa↔org, không kéo chặng nào",
                    str(rc).startswith("exit:") and ORG in str(rc) and api5.n("GET", "/campaigns") == 0
                    and not st_path.exists(), f"{rc} {api5.calls}")

            _set_registry(fr, **{SIB: {"asa_credentials": KEY_YY}})
            api6 = _Api()
            rc, _log = run(api6)
            h.check("pf main: hai app cùng org khai hai chìa khác nhau → dừng trước khi nạp chìa",
                    str(rc).startswith("exit:") and "cfg" not in seen and api6.calls == [], str(rc))
        finally:
            PF.load_config, PF.make_client = orig


def checks(h: Harness, tmp: Path) -> None:
    _unit(h, tmp)
    _main(h, tmp)
