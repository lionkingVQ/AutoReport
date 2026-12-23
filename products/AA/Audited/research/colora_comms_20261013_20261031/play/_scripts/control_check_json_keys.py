"""Đối chứng cho các kết luận "vắng": kiểm xem các khoá JSON nhúng (điểm [51], IAP [19], video [100]) CÓ mặt ở app khác cùng lúc,
để chắc việc Colora thiếu các khoá đó là thật, không phải do Google đổi cấu trúc trang.
Đối chứng: Colorfy (com.fungamesforfree.colorfy) và Recolor (com.sumoing.recolor) - trang Play công khai, chỉ để kiểm cấu trúc (không dùng số của họ trong báo cáo).
Ghi: <play>/control_check_json_keys_20261103.json (không lưu trang thô của app đối chứng)
usage: python -I -X utf8 control_check_json_keys.py
"""
import json
import pathlib
import re
import time
from datetime import datetime, timezone

import requests

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
AA_ROOT = HERE.parents[4]
RAW = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "raw"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


def probe(pkg):
    url = f"https://play.google.com/store/apps/details?id={pkg}&hl=en&gl=us"
    r = requests.get(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}, timeout=45)
    # KHÔNG lưu trang thô của app đối chứng: trang chứa tên người viết đánh giá của app khác (luật dữ liệu cá nhân)
    d = None
    for m in re.finditer(r"AF_initDataCallback\(\{key: '(ds:\d+)', hash: '(\d+)', data:(.*?), sideChannel: \{\}\}\);</script>", r.text, re.S):
        try:
            b = json.loads(m.group(3))
            if b[1][2][77][0] == pkg:
                d = b[1][2]
                break
        except Exception:  # noqa: BLE001
            continue
    out = {"package": pkg, "url": url, "http": r.status_code, "read_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    if d is None:
        out["error"] = "không tìm thấy khối dữ liệu app"
        return out

    def has(i):
        return len(d) > i and d[i] is not None

    out.update({"title": d[0][0], "idx19_iap_present": has(19), "idx51_rating_present": has(51),
                "rating_value": (d[51][0][1] if has(51) else None), "idx100_video_present": has(100),
                "installs_text": d[13][0] if has(13) else None})
    if pkg == "app.getcolora.android":
        # đọc lại các trường then chốt ở lần chạy cuối để kiểm độ ổn định trong phiên (Updated on, phiên bản, realInstalls)
        try:
            ex = d[112]
            ts = ex["146"][0][1][0]
            out.update({"updated_text": ex["146"][0][0], "updated_iso": datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                        "version": ex["141"][0][0][0], "real_installs_embedded": d[13][2], "whats_new": ex["145"][1][1]})
        except Exception as e:  # noqa: BLE001
            out["stability_read_error"] = f"{type(e).__name__}: {e}"
    return out


results = []
for pkg in ["app.getcolora.android", "com.fungamesforfree.colorfy", "com.sumoing.recolor"]:
    results.append(probe(pkg))
    print(results[-1])
    time.sleep(2)
(PLAY_DIR / "control_check_json_keys_20261103.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
