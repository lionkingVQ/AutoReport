"""Mã hóa + đo tần suất theme trên corpus review học tiếng Hàn (đã scrape).

Chuẩn hóa "lặp lại" theo mẫu số từng nguồn, tách theo rating tier (pain vs love),
lọc Google Play theo cửa sổ 3 tháng. In count + denominator để tránh cảm tính.
"""
from __future__ import annotations
import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
COMMENTS_DIR = product.raw_dir("Social Data", "research_comments")  # products/<MÃ>/Raw Data/Social Data/research_comments
CSV = COMMENTS_DIR / "korean_reviews_raw.csv"
WINDOW_START = "2026-05-15"

# Codebook: theme -> regex (tiếng Việt không dấu-tolerant qua lower + patterns)
THEMES = {
    "Paywall/tính phí sớm": r"(đóng (tiền|phí)|tính phí|trả phí|mất phí|phải mua|ph đóng|tốn tiền|thu phí|mấy bài đầu|bài đầu.*phí|free.*bài|miễn phí.*bài|khoá.*phí|premium.*mua|nâng cấp.*tiền|599|500k|trọn đời.*tiền|bài.*(thứ )?10.*kho|bắt.*(nạp|đóng))",
    "Trả tiền không mở khóa / nghi lừa đảo": r"(lừa đảo|lua dao|nuốt.*tiền|nạp tiền.*(không|ko).*(mở|nâng)|chuyển khoản.*(không|ko|xong)|thanh toán.*(vẫn|không|ko|rồi)|(mua|nạp|đã mua|trả tiền).*(không|ko|vẫn).*(mở khoá|mở khóa|confirm|nâng cấp)|hotline.*giả|nhận tiền.*(không|ko).*phản hồi)",
    "Chấm sai / báo sai dù đúng": r"(đúng.*báo sai|báo sai|chấm sai|đúng.*(mà|lại).*(sai|kêu sai)|sai hoài|kêu sai|thành đáp án sai|đọc đúng.*sai|nói.*đúng.*sai|chấm.*100)",
    "Đăng nhập/mất tài khoản": r"(đăng nhập|đăng xuất|dang nhap|tài khoản|tai khoan|mất tk|mất tài khoản|lấy lại|khôi phục|đổi (máy|điện thoại)|\bid\b|mật khẩu|log ?in|không vào được|ko vào được)",
    "Gói trọn đời/premium lỗi": r"(trọn đời|vĩnh viễn|premium|prenium|gói ai|gói.*mua|mua gói|đặc quyền|mở khoá|mo khoa)",
    "Lỗi/crash/lag/không mở bài": r"(\blỗi\b|\bloi\b|\blag\b|giật|văng|crash|đơ|treo|không mở được|ko mở được|không load|đứng máy|\bbug\b|error|404|không chuyển|đứng bài)",
    "Cập nhật hỏng": r"(cập nhật.*(lỗi|hỏng|không|ko|lag)|(lỗi|hỏng|lag).*cập nhật|update.*(lỗi|error)|phiên bản mới.*(lỗi|không|ko|lag))",
    "Ghi âm/mic không dùng được": r"(không.*(ghi âm|record|voice|thu âm|thu tiếng)|ko.*(ghi âm|record|voice|thu)|mic.*(không|ko)|record.*(không|ko)|không bấm record)",
    "Phát âm/luyện nói (được khen)": r"(phát âm|phat am|luyện nói|luyen noi|luyện phát âm)",
    "Quảng cáo": r"(quảng cáo|quang cao|\bads?\b|\bqc\b)",
    "Học/lộ trình dễ hiểu (love)": r"(dễ hiểu|de hieu|dễ học|de hoc|lộ trình|lo trinh|bài bản|chi tiết|dễ nhớ|de nho|rõ ràng)",
    "Giao diện cute/thân thiện (love)": r"(cute|dễ thương|de thuong|xinh|giao diện|thân thiện|than thien|\bđẹp\b|\bgame\b|thú vị)",
    "Nhắc học/duy trì (behavior)": r"(nhắc.*(học|ngày)|reminder|mỗi ngày|hằng ngày|duy trì|động lực|dong luc|chăm chỉ|streak|đua top|thói quen)",
    "TOPIK/thi cử": r"(topik|thi thử|thi thật|chứng chỉ|luyện thi|thi cử)",
    "So sánh app khác": r"(duolingo|doulingo|lingodeer|memrise|naver|papago)",
    "Động cơ K-culture/idol": r"(idol|thần tượng|kpop|k-pop|oppa|martin|juhoon|kim ju|\bbts\b|\bbp\b|đi hàn|du học|xuất khẩu|xkld)",
}

def load():
    rows = []
    with CSV.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows

def in_window(r):
    if r["source"] == "googleplay" and r["date"]:
        return r["date"][:10] >= WINDOW_START
    return True  # appstore không có ngày -> giữ (proxy: 10 trang gần nhất)

def tier(rating):
    try:
        n = int(float(rating))
    except (ValueError, TypeError):
        return "?"
    if n <= 2:
        return "neg"
    if n == 3:
        return "mid"
    return "pos"

def rating_dist(rows):
    d = Counter(r["rating"] for r in rows if r["rating"])
    tot = sum(d.values()) or 1
    return ", ".join(f"{k}★:{v}({v*100//tot}%)" for k, v in sorted(d.items(), reverse=True))

def theme_table(rows, label):
    denom = len(rows) or 1
    print(f"\n=== THEME COUNT — {label} (denominator={denom}) ===")
    for name, pat in THEMES.items():
        rx = re.compile(pat, re.I)
        hits = [r for r in rows if rx.search((r["title"] + " " + r["content"]).lower())]
        bt = Counter(tier(h["rating"]) for h in hits)
        print(f"{name:40s} {len(hits):4d}/{denom} ({len(hits)*100//denom:2d}%)  "
              f"[neg:{bt['neg']} mid:{bt['mid']} pos:{bt['pos']}]")

def main():
    allrows = load()
    ios_all = [r for r in allrows if r["source"] == "appstore"]
    gp_all = [r for r in allrows if r["source"] == "googleplay"]
    gp_win = [r for r in gp_all if r["date"] and r["date"][:10] >= WINDOW_START]

    print("=== BUCKET SIZES ===")
    print(f"iOS all-time (không có ngày, version 1.0.0..2.6.3): {len(ios_all)}")
    print(f"Android all-time (có ngày): {len(gp_all)}  range={min(r['date'][:10] for r in gp_all if r['date'])}..{max(r['date'][:10] for r in gp_all if r['date'])}")
    print(f"Android TRONG CỬA SỔ (>= {WINDOW_START}): {len(gp_win)}")

    print("\n=== RATING DIST ===")
    print(f"iOS all-time : {rating_dist(ios_all)}  | tier {dict(Counter(tier(r['rating']) for r in ios_all))}")
    print(f"Android window: {rating_dist(gp_win)}  | tier {dict(Counter(tier(r['rating']) for r in gp_win))}")

    theme_table(gp_win, "ANDROID TRONG CỬA SỔ (3 tháng)")
    theme_table(ios_all, "iOS ALL-TIME (mọi phiên bản)")

    print("\n=== REVIEW 1-3★ TRONG CỬA SỔ (Android, pain có ngày) ===")
    for r in sorted([x for x in gp_win if tier(x["rating"]) in ("neg", "mid")], key=lambda x: x["date"]):
        print(f"- [{r['date'][:10]}] {r['rating']}★ :: {r['content']}")

    print("\n=== REVIEW 1-2★ iOS ALL-TIME (pain types, không gắn ngày) ===")
    for r in [x for x in ios_all if tier(x["rating"]) == "neg"]:
        print(f"- (v{r['version']}) {r['title']} :: {r['content']}")

if __name__ == "__main__":
    main()
