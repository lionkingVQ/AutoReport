"""Mã hóa audience signals "người Việt học tiếng Hàn" từ corpus đa nguồn.

Nguồn: review store đa-app + comment YouTube + comment fanpage FB (+ Threads/TikTok nếu có).
Ba trục: Vấn đề (Pain) / Câu hỏi (Questions) / Hành vi (Behaviors) + Động cơ (Motivations).
In tần suất theo bucket (có denominator) + trích dẫn ví dụ, tách cửa sổ 3 tháng vs all-time.

Chạy: python scripts/analyze_korean_audience.py [--window-start 2026-05-15 --window-end 2026-08-18]
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
COMMENTS_DIR = product.raw_dir("Social Data", "research_comments")  # products/<MÃ>/Raw Data/Social Data/research_comments
CM = COMMENTS_DIR

REVIEWS = CM / "audience_reviews_20260818.csv"
YOUTUBE = CM / "audience_youtube_20260818.csv"
FB = CM / "fb_post_comments_20260818.csv"
THREADS = CM / "threads_korean_20260818.csv"
TIKTOK = CM / "tiktok_korean_20260818.csv"

KOREAN_DEDICATED = {"HeyKorea", "LingoDeer", "Eggbun"}  # app tập trung/mạnh tiếng Hàn
GENERAL_APPS = {"Duolingo", "Memrise"}                    # đa ngôn ngữ -> cần nhắc tiếng Hàn

VIET_DIACRITIC = re.compile(
    "[ăâđêôơưáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]", re.I)
VIET_WORDS = re.compile(r"\b(không|được|mình|với|này|cho|rất|app|và|là|có|của|"
                        r"nhưng|mà|thì|đi|học|tiếng|hàn)\b", re.I)
KOREAN_REL = re.compile(r"(tiếng hàn|hàn quốc|topik|한국|hangul|bảng chữ cái hàn|"
                        r"eps|korean|k-?pop|idol hàn)", re.I)

# ---- Taxonomy 3 trục (Vietnamese regex) ----
PAIN = {
    "Lỗi/crash/lag/không mở được bài": r"(crash|bị đơ|treo|lag|giật|hỏng|không (mở|vào|load|tải)(?! được các)|"
                                       r"văng ra|không dùng được|báo lỗi|error|\bbug\b|bị lỗi|lỗi ứng dụng)",
    "Thanh toán/không mở khóa/nghi lừa": r"(mất tiền|đóng tiền.*(không|vẫn|bị)|trả (tiền|phí).*(không|vẫn)|"
                                         r"lừa đảo|bị lừa|scam|nạp tiền|mua rồi.*không|không (nâng cấp|mở khóa)|"
                                         r"đòi.*hoàn tiền|mua gói.*không)",
    "Tài khoản/đăng nhập/đổi máy": r"(đăng nhập.*(không|lỗi|được)|không (vào được )?tài khoản|"
                                   r"mất (tài khoản|tk)|đổi (điện thoại|máy).*(không|mất)|quên mật khẩu|"
                                   r"không (đăng xuất|có nút))",
    "Quảng cáo": r"(quảng cáo|\bqc\b|nhiều ad|quá nhiều quảng)",
    "Paywall/phí/chặn free": r"(trả phí|tính phí|mất phí|thu phí|học phí|chi phí (rất |quá )?(cao|đắt)|"
                             r"\bđắt\b|premium|\bvip\b|khóa (bài|học)|chỉ (miễn phí|free|đến bài)|"
                             r"phải (mua|trả|đóng tiền)|bản trả phí|gói (vip|premium|trọn đời)|đóng tiền|nâng cấp gói)",
    "Chấm/nhận diện phát âm sai": r"(chấm sai|báo sai|nhận diện.*(sai|kém)|đọc đúng.*(báo )?sai|"
                                  r"nói đúng.*sai|phát âm.*(báo )?sai|viết.*chấm sai)",
    "Mic/ghi âm không dùng được": r"(không (thu|ghi) âm|mic.*(không|lỗi)|thu âm.*không|không (bấm|record)|"
                                  r"ghi âm.*không|không.*ghi âm)",
    "Nội dung/bài nghèo/lỗi dịch": r"(thiếu (bài|nội dung|từ)|ít (bài|nội dung)|sơ sài|lặp lại nhiều|"
                                   r"nhàm chán|lỗi dịch|dịch (sai|nghĩa sai)|nội dung.{0,12}(ít|thiếu|sai)|"
                                   r"bài.{0,8}(lặp|ít|thiếu)|nâng cao.*(không|thiếu|ít))",
    "Đồng bộ/mất tiến trình": r"(không đồng bộ|mất dữ liệu|mất tiến trình|reset.*tiến|không khôi phục)",
}
QUESTION_CUE = re.compile(r"(\?|làm (sao|thế nào|cách nào)|thế nào|như thế nào|ở đâu|"
                          r"bao (nhiêu|lâu)|khi nào|có (nên|cần|ai|thể).*(không|ko|k)\b|"
                          r"sao (lại|mà|không)|ai (biết|chỉ)|cho (mình|hỏi|em) hỏi|"
                          r"có ai|xin (hỏi|tư vấn)|nên (học|chọn|mua))", re.I)
QUESTION_TOPIC = {
    "Hỏi lộ trình/bắt đầu học": r"(bắt đầu|mới học|mất gốc|học từ đâu|lộ trình|nên học (gì|thế nào)|tự học)",
    "Hỏi TOPIK/thi cử": r"(topik|thi|ôn thi|đề thi|cấp\s?\d|luyện thi)",
    "Hỏi XKLĐ/EPS": r"(eps|xkld|xuất khẩu lao động|đi (hàn|xkld)|đơn hàng|visa e9)",
    "Hỏi du học": r"(du học|trường|học phí|học bổng|visa d)",
    "Hỏi tài liệu/giáo trình": r"(tài liệu|giáo trình|sách|file|tải ở đâu|xin.*(tài liệu|file))",
    "Hỏi phát âm/ngữ pháp cụ thể": r"(phát âm|ngữ pháp|trợ từ|đuôi câu|kính ngữ|patchim|batchim)",
    "Hỏi hỗ trợ/CSKH/tài khoản": r"(liên hệ|hỗ trợ|hoàn tiền|lấy lại|khôi phục|admin|cskh)",
    "Hỏi chọn app/trung tâm": r"(app nào|ứng dụng nào|trung tâm nào|nên (dùng|học) (app|ở))",
}
BEHAVIOR = {
    "Cầu cứu CSKH qua review/comment": r"(admin (ơi|cho)|cho (mình|em) hỏi|liên hệ|hỗ trợ|hoàn tiền|"
                                       r"không (biết )?liên hệ|nhắn (page|fanpage))",
    "So sánh với app khác": r"(duolingo|lingodeer|naver|papago|migii|eggbun|memrise|so với|"
                            r"hơn app|app khác|chuyển sang)",
    "Xin tài liệu/lộ trình": r"(cho xin|xin (tài liệu|file|lộ trình|giáo trình)|share (tài liệu|file))",
    "Học duy trì/nhắc nhở/streak": r"(mỗi ngày|hằng ngày|duy trì|streak|chuỗi|nhắc (nhở|học)|thói quen)",
    "Cảm ơn/theo dõi creator-app": r"(cảm ơn|biết ơn|hay quá|tuyệt vời|theo dõi|hóng|ủng hộ|follow)",
    "Khoe tiến bộ/kết quả": r"(đã (đỗ|đạt|thi đỗ)|lên (trình|cấp)|tiến bộ|giỏi hơn|nhớ được)",
}
MOTIV = {
    "Idol/K-pop/K-culture": r"(idol|kpop|k-?pop|bts|blackpink|thần tượng|xem phim hàn|"
                            r"drama|đam mê hàn|thích hàn|oppa)",
    "Du học": r"(du học|đi học bên hàn|trường (đại học )?hàn)",
    "XKLĐ/EPS/lao động": r"(xkld|eps|xuất khẩu lao động|đi (hàn )?làm|lao động|đơn hàng)",
    "Công việc/sự nghiệp": r"(công việc|đi làm|xin việc|phỏng vấn|lương|sự nghiệp|định cư)",
    "Thi TOPIK/chứng chỉ": r"(topik|chứng chỉ|bằng)",
    "Sở thích/giao tiếp": r"(sở thích|thích học|giao tiếp|du lịch hàn)",
}


def is_viet(text: str) -> bool:
    t = text or ""
    return bool(VIET_DIACRITIC.search(t) or VIET_WORDS.search(t))


def load_reviews(win_s: dt.date, win_e: dt.date):
    """Trả (windowed, alltime) list dict {app,text,rating,date}."""
    windowed, alltime = [], []
    if not REVIEWS.exists():
        return windowed, alltime
    for r in csv.DictReader(open(REVIEWS, encoding="utf-8-sig")):
        text = (r.get("title", "") + " " + r.get("content", "")).strip()
        if not is_viet(text):
            continue
        app = r.get("app", "")
        if app in GENERAL_APPS and not KOREAN_REL.search(text):
            continue  # loại review không nhắc tiếng Hàn của app đa ngôn ngữ
        rec = {"app": app, "text": text, "rating": r.get("rating", ""),
               "date": (r.get("date", "") or "")[:10], "source": "review:" + app}
        alltime.append(rec)
        d = rec["date"]
        if d:
            try:
                if win_s <= dt.date.fromisoformat(d) <= win_e:
                    windowed.append(rec)
            except ValueError:
                pass
    return windowed, alltime


def load_youtube():
    recs = []
    if not YOUTUBE.exists():
        return recs
    for r in csv.DictReader(open(YOUTUBE, encoding="utf-8-sig")):
        title = (r.get("video_title", "") or "").lower()
        if "tiếng anh" in title or "english" in title:  # loại video lệch chủ đề
            continue
        text = r.get("text", "")
        if not is_viet(text):
            continue
        recs.append({"app": "youtube:" + r.get("segment", ""), "text": text,
                     "rating": "", "date": "", "source": "youtube"})
    return recs


def load_generic(path: Path, source: str):
    recs = []
    if not path.exists():
        return recs
    for r in csv.DictReader(open(path, encoding="utf-8-sig")):
        text = r.get("comment_text") or r.get("text") or ""
        if not is_viet(text):
            continue
        recs.append({"app": source, "text": text, "rating": "",
                     "date": (r.get("comment_date") or r.get("post_date") or "")[:10],
                     "source": source})
    return recs


def code(records, taxonomy, cue=None):
    counts = Counter()
    examples = defaultdict(list)
    for rec in records:
        t = rec["text"]
        if cue is not None and not cue.search(t):
            continue
        for label, pat in taxonomy.items():
            if re.search(pat, t, re.I):
                counts[label] += 1
                if len(examples[label]) < 6 and 8 <= len(t) <= 320:
                    examples[label].append({"text": t, "src": rec["source"], "date": rec["date"]})
    return counts, examples


def block(name, records, taxonomy, denom, cue=None):
    counts, examples = code(records, taxonomy, cue)
    return {"axis": name, "denominator": denom,
            "counts": dict(counts.most_common()),
            "examples": {k: examples[k] for k in counts}}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--window-start", type=dt.date.fromisoformat, default=dt.date(2026, 5, 15))
    ap.add_argument("--window-end", type=dt.date.fromisoformat, default=dt.date(2026, 8, 18))
    ap.add_argument("--out", type=Path, default=CM / "audience_coding_20260818.json")
    args = ap.parse_args()

    win_rev, all_rev = load_reviews(args.window_start, args.window_end)
    yt = load_youtube()
    fb = load_generic(FB, "facebook")
    threads = load_generic(THREADS, "threads")
    tiktok = load_generic(TIKTOK, "tiktok")

    community = yt + fb + threads + tiktok           # thảo luận cộng đồng
    corpus_all = all_rev + community

    def neg(recs):  # chỉ review than phiền (<=3 sao) cho trục Pain
        out = []
        for r in recs:
            try:
                if int(r["rating"]) <= 3:
                    out.append(r)
            except (ValueError, TypeError):
                pass
        return out
    win_rev_neg, all_rev_neg = neg(win_rev), neg(all_rev)

    summary = {
        "counts": {
            "reviews_windowed": len(win_rev), "reviews_alltime": len(all_rev),
            "reviews_windowed_neg(<=3*)": len(win_rev_neg),
            "reviews_alltime_neg(<=3*)": len(all_rev_neg),
            "youtube": len(yt), "facebook": len(fb),
            "threads": len(threads), "tiktok": len(tiktok),
            "community_total": len(community), "corpus_all": len(corpus_all),
        },
        "by_source_app_windowed": dict(Counter(r["app"] for r in win_rev)),
        # Pain: CHỈ tính trên review <=3 sao (than phiền thật), tránh nhiễu khen
        "pain_review_windowed": block("Pain", win_rev_neg, PAIN, len(win_rev_neg)),
        "pain_review_alltime": block("Pain", all_rev_neg, PAIN, len(all_rev_neg)),
        "pain_community": block("Pain", community, PAIN, len(community)),
        "questions_community": block("Questions", community, QUESTION_TOPIC, len(community), QUESTION_CUE),
        "questions_review_windowed": block("Questions", win_rev, QUESTION_TOPIC, len(win_rev), QUESTION_CUE),
        "behavior_all": block("Behaviors", corpus_all, BEHAVIOR, len(corpus_all)),
        "motivation_community": block("Motivations", community, MOTIV, len(community)),
        "motivation_review": block("Motivations", all_rev, MOTIV, len(all_rev)),
    }
    args.out.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=== ĐỘ PHỦ CORPUS ===")
    for k, v in summary["counts"].items():
        print(f"  {k}: {v}")
    print("  windowed by app:", summary["by_source_app_windowed"])
    for key in ["pain_review_windowed", "pain_community", "questions_community",
                "behavior_all", "motivation_community"]:
        b = summary[key]
        print(f"\n=== {key} (denom {b['denominator']}) ===")
        for label, n in list(b["counts"].items())[:10]:
            pct = 100 * n / b["denominator"] if b["denominator"] else 0
            print(f"  {n:4d} ({pct:4.1f}%)  {label}")
    print(f"\nJSON: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
