"""So sánh review giữa các app học tiếng Hàn (Android all-time) — lọc tiếng Việt.

Đọc korean_apps_reviews_all.csv (Android) + tùy chọn iOS. Per app: rating dist,
lọc VN, theme freq (love/pain) + dump negative VN sample. Số + mẫu số, không cảm tính.
"""
from __future__ import annotations
import csv, re, sys
from collections import Counter, defaultdict
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
COMMENTS_DIR = product.raw_dir("Social Data", "research_comments")  # products/<MÃ>/Raw Data/Social Data/research_comments
CSV_AND = COMMENTS_DIR / "korean_apps_reviews_all.csv"
CSV_IOS = COMMENTS_DIR / "korean_apps_ios_all.csv"  # nếu có

# Vietnamese-specific chars (đủ để phân biệt VN với EN/KR)
VN_CHARS = set("ăâđêôơưĂÂĐÊÔƠƯáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ")
def is_vn(t):
    return any(c in VN_CHARS for c in t)

THEMES = {
    "Muốn FREE / chê tính phí": r"(miễn phí|mien phi|free|đóng (tiền|phí)|tính phí|trả phí|học phí|mất tiền|tốn tiền|đắt|mắc|có phí|ph[íi]|premium.*(mua|tiền)|mua gói|bắt.*(mua|trả|đóng))",
    "Lỗi/crash/lag/không vào": r"(\blỗi\b|\bloi\b|lag|giật|văng|crash|đơ|treo|không (vào|mở|load|dùng)|ko (vào|mở|dùng)|error|đứng|hư|hỏng|out|thoát ra)",
    "Đăng nhập/tài khoản": r"(đăng nhập|dang nhap|đăng xuất|tài khoản|tai khoan|log ?in|mật khẩu|mất tk|khôi phục|đổi (máy|điện thoại))",
    "Trả tiền không mở khóa/lừa": r"(lừa|lua|nuốt tiền|nạp.*(không|ko).*mở|thanh toán.*(không|ko|vẫn)|mua.*(không|ko).*(mở|vào)|trừ tiền|gia hạn.*(tự|ko))",
    "Quảng cáo": r"(quảng cáo|quang cao|\bads?\b|\bqc\b)",
    "Dễ hiểu/dễ học (love)": r"(dễ hiểu|de hieu|dễ học|de hoc|dễ nhớ|de nho|rõ ràng|bài bản|chi tiết|lộ trình|hiệu quả)",
    "Vui/cute/thú vị (love)": r"(cute|dễ thương|de thuong|vui|thú vị|hay lắm|tuyệt|xinh|đáng yêu|thích|iu|yêu)",
    "Động lực/nhắc/streak": r"(động lực|dong luc|nhắc|mỗi ngày|hằng ngày|streak|duy trì|chăm|thói quen|kiên trì)",
    "Nội dung/bài học/từ vựng": r"(bài học|từ vựng|tu vung|ngữ pháp|ngu phap|nội dung|khoá học|bài giảng|kiến thức)",
    "Phát âm/luyện nói/nghe": r"(phát âm|phat am|luyện nói|luyen noi|luyện nghe|nghe|nói|giao tiếp|phản xạ)",
    "Người mới/mất gốc": r"(người mới|nguoi moi|mất gốc|mat goc|bắt đầu|cơ bản|newbie|từ đầu|số 0|con số 0)",
    "Chấm sai/báo sai dù đúng": r"(báo sai|chấm sai|đúng.*(mà|lại|nhưng).*(sai|kêu sai)|sai hoài|kêu sai|chấm.*100|nhận (diện|dạng|giọng).*sai|đọc đúng.*sai|viết.*chấm sai)",
}

def load(path):
    if not path.exists(): return []
    with path.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def tier(r):
    try: n=int(float(r));
    except: return "?"
    return "neg" if n<=2 else ("mid" if n==3 else "pos")

WINDOW = "2025-08-18"  # cắt cùng cửa sổ 12 tháng cho MỌI app (chống lệch kỷ nguyên)

def overview(vn_rows, label):
    print(f"\n{'App':11s} {'N_VN':>6s} {'avg':>5s} {'neg%':>5s} {'5★%':>5s}   [{label}]")
    print("-"*44)
    for app in ["HeyKorea","LingoDeer","Memrise","Duolingo","Eggbun"]:
        ar=[r for r in vn_rows if r["app"]==app]
        if not ar: continue
        rt=[int(float(r["rating"])) for r in ar if r.get("rating")]
        avg=sum(rt)/len(rt) if rt else 0
        tc=Counter(tier(r["rating"]) for r in ar if r.get("rating")); tot=sum(tc.values()) or 1
        print(f"{app:11s} {len(ar):>6d} {avg:>5.2f} {tc['neg']*100//tot:>4d}% {tc['pos']*100//tot:>4d}%")

def date_era(vn_rows):
    print("\n=== PHÂN BỐ KỶ NGUYÊN (Android có ngày) — chứng minh lệch thời gian ===")
    for app in ["HeyKorea","LingoDeer","Memrise","Duolingo"]:
        ds=sorted(r["date"][:7] for r in vn_rows if r["app"]==app and r.get("date"))
        if not ds: continue
        n=len(ds); import collections; yr=collections.Counter(d[:4] for d in ds)
        print(f"  {app:11s} n={n:5d} | {ds[0]}..{ds[-1]} | theo năm: {dict(sorted(yr.items()))}")

def main():
    rows = load(CSV_AND) + load(CSV_IOS)
    apps = ["HeyKorea","LingoDeer","Memrise","Duolingo","Eggbun"]
    all_vn = [r for r in rows if is_vn(r.get("content","") or "")]
    print(f"Tổng review nạp: {len(rows)} | tiếng Việt: {len(all_vn)}")

    date_era(all_vn)
    overview(all_vn, "ALL-TIME (lệch kỷ nguyên — KHÔNG so trực tiếp)")
    win_vn = [r for r in all_vn if r.get("date") and r["date"][:10] >= WINDOW]
    overview(win_vn, f"CÙNG CỬA SỔ >= {WINDOW} (era-controlled)")

    # theme dùng cửa sổ chung nếu đủ mẫu, else all-time (ghi rõ)
    per = {a: [r for r in all_vn if r["app"]==a] for a in apps}
    per_win = {a: [r for r in win_vn if r["app"]==a] for a in apps}

    # theme freq trên review VN từng app
    print("\n=== THEME theo app (trên review TIẾNG VIỆT, % của N_VN) ===")
    hdr = "Theme".ljust(30)+"".join(f"{a[:8]:>9s}" for a in apps if a in per)
    print(hdr)
    for name,pat in THEMES.items():
        rx=re.compile(pat,re.I)
        line=name[:30].ljust(30)
        for a in apps:
            if a not in per: continue
            vn=per[a]; hits=sum(1 for r in vn if rx.search((r.get("content","") or "").lower()))
            pct = hits*100//max(len(vn),1)
            line+=f"{str(hits)+'/'+str(pct)+'%':>9s}"
        print(line)

    # negative VN sample mỗi app
    print("\n=== NEGATIVE (1-2★) TIẾNG VIỆT — sample mỗi app ===")
    for a in apps:
        if a not in per: continue
        negs=[r for r in per[a] if tier(r.get("rating"))=="neg"]
        print(f"\n--- {a}: {len(negs)} negative VN ---")
        for r in negs[:8]:
            d=f"[{r.get('date','')[:10]}]" if r.get("date") else ""
            print(f"  ({r.get('rating')}★{d}) {(r.get('content','') or '')[:120]}")

if __name__=="__main__":
    main()
