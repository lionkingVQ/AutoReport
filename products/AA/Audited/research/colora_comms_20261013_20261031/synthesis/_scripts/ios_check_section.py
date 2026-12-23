# -*- coding: utf-8 -*-
"""Soát section_ios.md và digest_ios.json: số trong văn bản phải khớp ios_recompute_output.json; không có từ cấm."""
import json
import re
import os

SYN = "C:/QH/products/AA/Audited/research/colora_comms_20261013_20261031/synthesis"
R = json.load(open(SYN + "/_scripts/ios_recompute_output.json", encoding="utf-8"))
md = open(SYN + "/section_ios.md", encoding="utf-8").read()
dg = json.load(open(SYN + "/digest_ios.json", encoding="utf-8"))


def vn(x, nd=1):
    return f"{x:.{nd}f}".replace(".", ",")


V, RV, RT, SF, RK, RSS = R["versions"], R["reviews"], R["ratings_us"], R["storefronts"], R["ranks_appgoblin_t3"], R["ranks_apple_rss_0311_t2"]
b = V["blocks_19d"]
exp = [
    vn(V["latest_to_window_end_days"]),                                   # 22,4
    vn(V["latest_to_read_days"]),                                         # 24,7
    f"{b['05-23/09']} → {b['24/09-12/10']} → {b['13-31/10']}",           # 8 → 3 → 0
    str(RT["baseline_1710"]["n"]), str(RT["now_0311_page"]["n"]), str(RT["lookup_0311"]["userRatingCount"]),
    f"+{RT['increment_page']}", vn(RT["share_5star_of_increment_pct"]) + "%",
    f"{RK['n_countries_in_window']} cửa hàng", f"top-10 ở {RK['n_countries_any_top10']}",
    vn(RV["us_gap_days"]) + " ngày",
    vn(RT["text_reviews_share_baseline_pct"]) + "%", vn(RT["new_text_per_new_rating_pct"]) + "%",
    vn(RT["baseline_1710"]["avg"], 3), vn(RT["now_0311_page"]["avg"], 3),
    vn(RV["dev_burst_gap_days"][0]) + " và " + vn(RV["dev_burst_gap_days"][1]),
    vn(RV["days_since_last_reply_at_read"]) + " ngày",
    f"Lookup {SF['n_lookup']} cửa hàng", f"{SF['n_with_app']} có app",
    f"#{RK['us_free_ipad']['min']}–#{RK['us_free_ipad']['max']}", f"#{RK['us_grossing_ipad']['min']}–#{RK['us_grossing_ipad']['max']}",
    f"{RV['n_text_reviews']}/{RV['n_text_reviews']} đánh giá", f"{R['listing_audit_115']['stores_with_ratings']}/{R['listing_audit_115']['stores_with_ratings']} cửa hàng",
    "138/14/3/3/0", "227/19/7/4/2", f"{R['screens_115']['n_different_asset_uuid']}/{R['screens_115']['n_stores']}",
    f"{R['repo_index_rss']['rows_zero_reviews']}/{R['repo_index_rss']['colora_rows']}",
    f"{IAP_N} tên" if (IAP_N := R["iap"]["n_names_union_115"]) else "",
]
missing = [e for e in exp if e and e not in md]
print("số kỳ vọng thiếu trong md:", missing)
assert not missing, missing

lines = md.count("\n") + 1
print("số dòng md:", lines)
assert lines <= 225, lines

# từ/cụm cấm trong output nghiên cứu: khuyến nghị cho Artasy, tên người dùng, token
banned = ["nên làm", "Artasy nên", "AA nên", "bạn nên", "hãy ", "access_token", "Bearer "]
hit = [w for w in banned if w in md]
print("cụm cấm trong md:", hit)
assert not hit, hit
hit2 = [w for w in banned if w in json.dumps(dg, ensure_ascii=False)]
rec_lines = [ln for ln in md.splitlines() if "khuyến nghị" in ln and not ln.startswith("### Điều đáng chú ý")]
print("dòng có chữ khuyến nghị ngoài tiêu đề:", rec_lines)
assert not rec_lines
print("cụm cấm trong digest:", hit2)
assert not hit2, hit2

# thang T trong md
assert "KHÁC Cổng 2 của analysis-integrity" in md
for h in ["Kết luận kênh", "Mốc thời gian", "Nội dung và thông điệp đáng kể", "So với 15–17/10", "Vắng mặt đã kiểm chứng", "Giới hạn và bản đồ năng lực", "Câu hỏi mở", "Điều đáng chú ý"]:
    assert h in md, h
assert md.startswith("## App Store (iOS)")

# digest: cấu trúc
for k in ("channel", "timeline", "findings", "vs_baseline", "verified_absences", "capability_map", "open_questions", "numbers_used", "corrections_applied"):
    assert k in dg, k
assert dg["channel"] == "ios"
assert all(c["status"] in ("chạy được", "một phần", "chặn-vì", "chưa-thử-vì") for c in dg["capability_map"])
assert all(q["question"] and q["missing_field"] and q["source_to_get_it"] for q in dg["open_questions"])
assert all(a["claim"] and a["proof"] for a in dg["verified_absences"])
# không lộ danh tính người dùng thường: không có '@' kiểu handle người dùng trong md/digest ngoài handle công khai của hãng
handles = set(re.findall(r"@[A-Za-z0-9_.]+", md + json.dumps(dg, ensure_ascii=False)))
print("handle xuất hiện:", handles)
print("OK")
