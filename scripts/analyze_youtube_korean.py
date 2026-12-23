"""Mã hóa comment YouTube tệp học tiếng Hàn: động cơ + pain + câu hỏi + hành vi."""
from __future__ import annotations
import csv, re, sys
from collections import Counter, defaultdict
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
COMMENTS_DIR = product.raw_dir("Social Data", "research_comments")  # products/<MÃ>/Raw Data/Social Data/research_comments
CSV = COMMENTS_DIR / "youtube_korean_comments_raw.csv"

THEMES = {
    "Hỏi bắt đầu từ đâu / lộ trình / mất gốc": r"(bắt đầu (từ|như thế nào|ntn|kiểu gì|ở đâu)|mất gốc|mất căn bản|học từ đâu|lộ trình|nên học (gì|cái nào)|newbie|người mới)",
    "Nản / khó duy trì / bỏ cuộc / khó nhớ": r"(nản|chán|bỏ cuộc|bỏ giữa chừng|không kiên trì|mau quên|hay quên|khó nhớ|học trước quên sau|mất động lực|lười)",
    "Phát âm khó": r"(phát âm|phat am|phiên âm|patchim|batchim|đọc không được|khó đọc|nói ngọng)",
    "Ngữ pháp / trợ từ / chia đuôi khó": r"(ngữ pháp|ngu phap|trợ từ|chia đuôi|đuôi câu|cấu trúc câu|kính ngữ)",
    "Xin tài liệu / nguồn / sách / file": r"(xin tài liệu|cho xin|xin file|xin sách|tài liệu ở đâu|nguồn học|link|giáo trình|pdf)",
    "Cảm ơn / động lực từ creator (behavior)": r"(cảm ơn|cám ơn|biết ơn|hay quá|dễ hiểu|nhờ (cô|chị|thầy|em|kênh)|theo dõi|đăng ký kênh|hóng)",
    "ĐC: XKLĐ / EPS / đi lao động": r"(xkld|xuất khẩu lao động|eps|đi làm|lao động|công ty hàn|đơn hàng|kcn|nhà máy|làm việc bên hàn)",
    "ĐC: Du học": r"(du học|đi du học|visa|d-?4|d-?2|trường hàn|học bổng|sang hàn học)",
    "ĐC: Công việc / phiên dịch / định cư": r"(đi làm|công việc|phiên dịch|biên dịch|xin việc|định cư|thẻ cư trú|f-?6)",
    "ĐC: Idol / K-culture / kết hôn": r"(idol|thần tượng|kpop|k-pop|oppa|bts|blackpink|bias|chồng hàn|vợ hàn|người yêu hàn|lấy chồng|kết hôn|phim hàn|drama)",
    "Hoàn cảnh: lớn tuổi / đi làm / bận / con nhỏ": r"(lớn tuổi|nhiều tuổi|già rồi|đi làm rồi|bận|không có thời gian|con nhỏ|mẹ bỉm|U30|U40|ngoài 30|ngoài 40|30 tuổi|40 tuổi)",
    "Tự học vs trung tâm": r"(tự học|trung tâm|đi học ở đâu|có nên học trung tâm|học online|khóa học|học phí)",
}

def load():
    with CSV.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def main():
    rows = load()
    print(f"Tổng comment: {len(rows)} | video: {len(set(r['video_id'] for r in rows))}")
    seg = Counter(r["segment"] for r in rows)
    print("Theo segment tìm kiếm:", dict(seg))

    denom = len(rows)
    print(f"\n=== THEME COUNT (denom={denom}) ===")
    hits_map = {}
    for name, pat in THEMES.items():
        rx = re.compile(pat, re.I)
        hits = [r for r in rows if rx.search(r["text"].lower())]
        hits_map[name] = hits
        print(f"{name:44s} {len(hits):4d}/{denom} ({len(hits)*100//denom:2d}%)")

    # Câu hỏi (comment có dấu ?)
    qs = [r for r in rows if "?" in r["text"] and len(r["text"]) > 12]
    print(f"\n=== CÂU HỎI (có dấu ?): {len(qs)} — trích 25 câu like cao ===")
    for r in sorted(qs, key=lambda x: int(x['likes'] or 0), reverse=True)[:25]:
        print(f"- ({r['segment']}|♥{r['likes']}) {r['text'][:160]}")

    # Comment động cơ XKLĐ/du học/công việc (tệp lý trí review app bỏ sót)
    print("\n=== ĐỘNG CƠ LÝ TRÍ (XKLĐ/du học/công việc) — trích ===")
    rx = re.compile(THEMES["ĐC: XKLĐ / EPS / đi lao động"] + "|" + THEMES["ĐC: Du học"] + "|" + THEMES["ĐC: Công việc / phiên dịch / định cư"], re.I)
    rational = [r for r in rows if rx.search(r["text"].lower())]
    for r in sorted(rational, key=lambda x: int(x['likes'] or 0), reverse=True)[:18]:
        print(f"- ({r['segment']}|♥{r['likes']}) {r['text'][:170]}")

    # Nản/duy trì
    print("\n=== NẢN / KHÓ DUY TRÌ — trích ===")
    for r in sorted(hits_map["Nản / khó duy trì / bỏ cuộc / khó nhớ"], key=lambda x: int(x['likes'] or 0), reverse=True)[:12]:
        print(f"- ({r['segment']}|♥{r['likes']}) {r['text'][:170]}")

if __name__ == "__main__":
    main()
