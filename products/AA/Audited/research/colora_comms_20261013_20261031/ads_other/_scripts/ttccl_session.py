"""Phiên làm việc với TikTok Commercial Content Library: mở trang một lần để bắt tiêu đề x-ccl-str do chính trang gửi,
rồi gọi /api/v1/search bằng fetch từ trong trang (tái dùng tiêu đề) để đổi truy vấn / vùng / khoảng ngày / trang.
Nếu máy chủ từ chối (421/500/...), mở lại trang để lấy tiêu đề mới rồi thử lại.

Quy ước (đã kiểm bằng giao diện):
  ad_status: 0 = tất cả, 1 = đang chạy, 2 = đã dừng; region: 'all' hoặc 'DE,FR,...'; thời gian ở API tính bằng GIÂY.
  'Last shown date' = ngày hiển thị CUỐI CÙNG của quảng cáo nằm trong [start,end] (kiểm bằng nhà QC đối chứng Duolingo).
  Mỗi trang tối đa 12 bản ghi (tham số limit bị chặn ở 12); phân trang bằng offset + search_id.
"""
import datetime as dt
import json
import time
import urllib.parse

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

JS = """
async ([url, headers, body]) => {
  const r = await fetch(url, {method: 'POST', headers: headers, body: JSON.stringify(body), credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def epoch(y, m, d, hh=0, mm=0, ss=0):
    return int(dt.datetime(y, m, d, hh, mm, ss, tzinfo=dt.timezone.utc).timestamp())


def day(msec):
    return dt.datetime.fromtimestamp(int(msec) / 1000, dt.timezone.utc).strftime("%Y-%m-%d")


def utc(sec):
    return dt.datetime.fromtimestamp(int(sec), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Session:
    def __init__(self, pw, seed_query="Colora"):
        self.pw = pw
        self.seed_query = seed_query
        self.br = None
        self.pg = None
        self.headers = None
        self.n_calls = 0
        self._open()

    def _open(self):
        if self.br:
            try:
                self.br.close()
            except Exception:  # noqa: BLE001
                pass
        self.br = self.pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = self.br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        self.pg = ctx.new_page()
        cap = {}

        def on_req(r):
            if "/api/v1/search" in r.url:
                cap["headers"] = {k: v for k, v in r.headers.items() if k.lower() in ("x-ccl-str", "content-type", "accept")}

        self.pg.on("request", on_req)
        start = int(dt.datetime(2026, 10, 13, tzinfo=dt.timezone.utc).timestamp() * 1000)
        end = int(dt.datetime(2026, 11, 3, 23, 59, 59, tzinfo=dt.timezone.utc).timestamp() * 1000)
        url = (f"https://library.tiktok.com/ads?region=all&start_time={start}&end_time={end}"
               f"&adv_name={urllib.parse.quote(self.seed_query)}&adv_biz_ids=&query_type=1"
               f"&sort_type=create_time,desc&ad_type=0&ad_status=0&ages=all&ad_reach=all&gender=ALL")
        try:
            self.pg.goto(url, wait_until="domcontentloaded", timeout=90000)
        except Exception as e:  # noqa: BLE001
            print("goto lỗi:", str(e)[:200])
        for _ in range(60):
            self.pg.wait_for_timeout(500)
            if cap.get("headers"):
                break
        self.pg.wait_for_timeout(1500)
        self.headers = cap.get("headers")

    def close(self):
        try:
            self.br.close()
        except Exception:  # noqa: BLE001
            pass

    def raw(self, region, query, start_s, end_s, ad_status=0, query_type="1", adv_biz_ids="", offset=0, search_id="",
            tries=4):
        url = f"https://library.tiktok.com/api/v1/search?region={region}&type=1&start_time={start_s}&end_time={end_s}"
        body = {"query": query, "query_type": str(query_type), "adv_biz_ids": adv_biz_ids, "order": "create_time,desc",
                "offset": offset, "search_id": search_id, "limit": 12, "ad_type": 0, "ad_status": ad_status,
                "ages": ["all"], "ad_reach": ["all"], "gender": "ALL"}
        last = None
        for i in range(tries):
            if not self.headers:
                self._open()
            try:
                res = self.pg.evaluate(JS, [url, self.headers, body])
            except Exception as e:  # noqa: BLE001
                res = {"status": -1, "text": f"<<evaluate lỗi: {e}>>"}
            self.n_calls += 1
            last = res
            if res["status"] == 200:
                return res
            if res["status"] in (425,):  # invalid search — không thử lại
                return res
            # tiêu đề có thể hết hạn / tải máy chủ: mở lại phiên rồi thử lại
            time.sleep(1.5 * (i + 1))
            if i >= 1:
                self._open()
        return last

    def search_all(self, region, query, start_s, end_s, ad_status=0, query_type="1", adv_biz_ids="", max_pages=40):
        recs, errs, total, sid, off = [], [], None, "", 0
        for _ in range(max_pages):
            res = self.raw(region, query, start_s, end_s, ad_status, query_type, adv_biz_ids, off, sid)
            if res["status"] != 200:
                errs.append(f"HTTP {res['status']}: {res['text'][:150]}")
                break
            try:
                j = json.loads(res["text"])
            except Exception as e:  # noqa: BLE001
                errs.append(f"json: {e}")
                break
            total = j.get("total", total)
            data = j.get("data") or []
            recs.extend(data)
            if not j.get("has_more") or not data:
                break
            sid = j.get("search_id", "")
            off += 12
            time.sleep(0.6)
        return recs, total, errs
