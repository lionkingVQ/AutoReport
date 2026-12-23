"""Thư viện dùng chung cho các script TikTok Commercial Content Library (library.tiktok.com).

Gọi điểm cuối công khai của chính trang (không đăng nhập) từ BÊN TRONG trang bằng fetch để dùng đúng cookie/ngữ cảnh:
  POST /api/v1/search?region=<MÃ>&type=1&start_time=<epoch s>&end_time=<epoch s>
       {"query": "...", "query_type": "1", "adv_biz_ids": "", "order": "create_time,desc", "offset": 0,
        "search_id": "", "limit": 12, "ad_type": 0, "ad_status": 0|1|2, "ages": ["all"], "ad_reach": ["all"],
        "gender": "ALL"}
  ad_status: 0 = All statuses, 1 = Active (mặc định của giao diện), 2 = Inactive  (đã kiểm bằng bấm giao diện)
  POST /api/v1/suggestion {"query": "...", "limit": 20, "suggest_type": "1"}  -> gợi ý tên nhà quảng cáo + id
  GET  /api/v1/support-regions -> 33 vùng được hỗ trợ (EEA + GB + CH + TR ...)
Thỉnh thoảng /search trả HTTP 500 rồi thành công ở lần thử lại → có cơ chế thử lại.
"""
import datetime as dt
import json
import time

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

JS_POST = """
async ([path, body]) => {
  const r = await fetch(path, {method: 'POST', headers: {'content-type': 'application/json'},
                               body: JSON.stringify(body), credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""
JS_GET = """
async (path) => {
  const r = await fetch(path, {method: 'GET', credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def epoch(y, m, d, hh=0, mm=0, ss=0):
    return int(dt.datetime(y, m, d, hh, mm, ss, tzinfo=dt.timezone.utc).timestamp())


def utc(sec):
    return dt.datetime.fromtimestamp(int(sec), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def open_page(pw):
    br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
    pg = ctx.new_page()
    try:
        pg.goto("https://library.tiktok.com/ads", wait_until="domcontentloaded", timeout=90000)
    except Exception as e:  # noqa: BLE001
        print("goto lỗi:", str(e)[:300])
    pg.wait_for_timeout(5000)
    return br, pg


def api_post(pg, path, body, retries=4, pause=1.5):
    last = None
    for i in range(retries):
        try:
            res = pg.evaluate(JS_POST, [path, body])
        except Exception as e:  # noqa: BLE001
            res = {"status": -1, "text": f"<<evaluate lỗi: {e}>>"}
        last = res
        if res["status"] == 200:
            return res
        time.sleep(pause * (i + 1))
    return last


def search(pg, region, query, start, end, query_type="1", ad_status=0, adv_biz_ids="", max_pages=30, limit=12):
    """Trả về (danh sách bản ghi, total, các lỗi). Phân trang bằng search_id (con trỏ)."""
    recs, errs, total, search_id, offset = [], [], None, "", 0
    for _ in range(max_pages):
        path = f"/api/v1/search?region={region}&type=1&start_time={start}&end_time={end}"
        body = {"query": query, "query_type": query_type, "adv_biz_ids": adv_biz_ids,
                "order": "create_time,desc", "offset": offset, "search_id": search_id, "limit": limit,
                "ad_type": 0, "ad_status": ad_status, "ages": ["all"], "ad_reach": ["all"], "gender": "ALL"}
        res = api_post(pg, path, body)
        if res["status"] != 200:
            errs.append(f"HTTP {res['status']}: {res['text'][:160]}")
            break
        try:
            j = json.loads(res["text"])
        except Exception as e:  # noqa: BLE001
            errs.append(f"json: {e}: {res['text'][:160]}")
            break
        if j.get("code") not in (0, None):
            errs.append(f"code={j.get('code')}: {res['text'][:200]}")
            break
        total = j.get("total", total)
        got = j.get("data") or j.get("ads") or []
        recs.extend(got)
        if not j.get("has_more") or not got:
            break
        search_id = j.get("search_id", "")
        offset += limit
        time.sleep(0.8)
    return recs, total, errs
