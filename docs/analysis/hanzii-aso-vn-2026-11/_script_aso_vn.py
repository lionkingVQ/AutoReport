import os, re, json, requests, pandas as pd, numpy as np, unicodedata
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-aso-vn-2026-11"
os.makedirs(OUTD, exist_ok=True)
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "aso_vn.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 300); pd.set_option("display.max_colwidth", 60)
meta = json.load(open(os.path.join(R, "UA/ASO/App Store Connect/Metadata/HA_ios_metadata_2026-11-23.json"), encoding="utf-8"))
vi_ai = meta["appInfo"][0]["locs"]["vi"]; vi_v = meta["versions"][0]["locs"]["vi"]
title, sub, kwf = vi_ai["name"], vi_ai["subtitle"], vi_v["keywords"]
P("title", repr(title), len(title), "| subtitle", repr(sub), len(sub), "| kw", len(kwf))
def toks(s): return [t for t in re.split(r"[\s,\-:&]+", s.lower()) if t]
tset, sset = set(toks(title)), set(toks(sub))
kw_items = kwf.split(",")
dup = []
for k in kw_items:
    w = toks(k); d = [x for x in w if x in tset or x in sset]
    if d: dup.append((k, d))
P("kw items", kw_items); P("kw items overlapping title/subtitle words:", dup)
wasted = sum(len(k) + 1 for k, d in dup if len(d) == len(toks(k)))
P("chars fully wasted (all words already in title/subtitle):", wasted)
P("events states:", pd.Series([e["state"] for e in meta["appEvents"]]).value_counts().to_dict(), "n", len(meta["appEvents"]))
# Sensor Tower VN keywords
k = pd.read_csv(os.path.join(R, "UA/ASO/SensorTower/st_keyword_volume_VN_iOS.csv.csv"), encoding="utf-16", sep="\t")
k2 = pd.read_csv(os.path.join(R, "UA/ASO/SensorTower/st_HA_keyword_rank_VN_iOS_2026-10-01_2026-11-21.csv.csv"), encoding="utf-16", sep="\t")
kk = pd.concat([k, k2]).drop_duplicates("Keyword")
indexed = tset | sset | set(toks(kwf))
def covered(kw):
    w = toks(kw); return all(x in indexed for x in w)
kk["covered_by_metadata"] = kk.Keyword.apply(covered)
kk["where"] = kk.Keyword.apply(lambda q: ",".join(sorted({("T" if x in tset else "") + ("S" if x in sset else "") + ("K" if x in set(toks(kwf)) else "") for x in toks(q)} - {""})))
kk["rank_band"] = pd.cut(kk["Rank (for App)"], [0, 3, 10, 50, 100, 1e9], labels=["1-3", "4-10", "11-50", "51-100", ">100"])
P("== rank bands (all keywords in ST files)\n", kk.rank_band.value_counts(dropna=False).to_string())
rel = kk[kk["Traffic Score"] >= 3].sort_values("Traffic Score", ascending=False)
P("== keywords traffic>=3\n", rel[["Keyword", "Traffic Score", "Difficulty Score", "Rank (for App)", "Rank (7-Day Change)", "KW Downloads (Absolute)", "KW Downloads (PoP % Growth)", "Keyword Type", "Paid Search State", "covered_by_metadata", "where"]].to_string())
kk.to_csv(os.path.join(OUTD, "01_keywords_vn_ios.csv"), index=False, encoding="utf-8-sig")
# relevant gaps: chinese-related, traffic>=3, rank>3
chin = rel[rel.Keyword.str.contains("trung|chinese|hán|han |hsk|pinyin|từ điển|dịch|flashcard|từ vựng|viết|tiếng|học", case=False)]
P("== Chinese-related gaps rank>3\n", chin[chin["Rank (for App)"].fillna(999) > 3][["Keyword", "Traffic Score", "Rank (for App)", "covered_by_metadata", "where"]].to_string())
# reviews
rv = pd.read_csv(os.path.join(R, "Reviews/asc_reviews_HA_2025-09-01_2026-11-22.csv")); rv["ngay"] = pd.to_datetime(rv.ngay, utc=True).dt.tz_convert(None)
v = rv[rv.territory == "VNM"].copy(); v["text"] = (v.tieu_de.fillna("") + " " + v.noi_dung.fillna("")).str.lower()
rec = v[v.ngay >= "2026-08-23"]
P("recent 3m VN reviews:", len(rec), "avg", rec.rating.mean().round(2), "dist", rec.rating.value_counts().sort_index().to_dict())
themes = {"Quảng cáo": r"quảng cáo|qc\b|ads", "Popup chuỗi / thông báo": r"chuỗi|streak|thông báo|popup|pop-up", "Thanh toán / VIP": r"vip|premium|mua|thanh toán|nạp|hoàn tiền|trả phí|tiền",
          "Lỗi / đơ / crash": r"lỗi|đơ|crash|văng|không vào|không mở|bug|treo", "Tra từ / từ điển sai": r"sai|thiếu từ|không có từ|nghĩa", "Viết tay / nhận diện": r"viết tay|vẽ|nhận diện|nhận dạng",
          "Dịch": r"dịch", "HSK / luyện thi": r"hsk|thi|đề", "Phát âm / audio": r"phát âm|âm thanh|audio|loa|đọc", "Giao diện": r"giao diện|ui|màu|bố cục"}
neg = rec[rec.rating <= 2]; pos = rec[rec.rating >= 4]
rows = []
for th, pat in themes.items():
    rows.append({"chủ đề": th, "1–2★ (n)": int(neg.text.str.contains(pat, regex=True).sum()), "4–5★ (n)": int(pos.text.str.contains(pat, regex=True).sum())})
tt = pd.DataFrame(rows); tt["% 1–2★"] = (tt["1–2★ (n)"] / len(neg) * 100).round(0); tt["% 4–5★"] = (tt["4–5★ (n)"] / len(pos) * 100).round(0)
P("neg n", len(neg), "pos n", len(pos)); P("== review themes (last 3 months)\n", tt.to_string())
pthemes = {"Từ điển / tra từ tốt": r"tra|từ điển", "Hữu ích cho học": r"hữu ích|bổ ích|học tốt|giúp", "Đầy đủ / chi tiết": r"đầy đủ|chi tiết|nhiều", "Dễ dùng": r"dễ dùng|dễ sử dụng|tiện"}
for th, pat in pthemes.items(): P("pos theme", th, int(pos.text.str.contains(pat, regex=True).sum()))
mon = v.set_index("ngay").resample("MS").rating.agg(["count", "mean"]); P("== monthly VN review rating\n", mon.round(2).to_string())
tt.to_csv(os.path.join(OUTD, "02_review_themes_vn.csv"), index=False, encoding="utf-8-sig")
# competitor listings VN via iTunes search
comp = []
for term in ["học tiếng trung", "từ điển tiếng trung", "hsk", "dịch tiếng trung"]:
    try:
        r = requests.get("https://itunes.apple.com/search", params={"term": term, "country": "vn", "entity": "software", "limit": 10, "lang": "vi_vn"}, timeout=30).json()["results"]
    except Exception as e:
        P("search err", term, e); continue
    for i, a in enumerate(r, 1):
        comp.append({"term": term, "pos": i, "id": a["trackId"], "name": a["trackName"], "dev": a.get("sellerName"), "rating": a.get("averageUserRating"), "count": a.get("userRatingCount"),
                     "updated": a.get("currentVersionReleaseDate", "")[:10], "shots": len(a.get("screenshotUrls", [])), "ipad_shots": len(a.get("ipadScreenshotUrls", []))})
cp = pd.DataFrame(comp)
P("== iTunes search VN (approximation of store search order)\n", cp.to_string())
cp.to_csv(os.path.join(OUTD, "03_itunes_search_vn.csv"), index=False, encoding="utf-8-sig")
LOG.close()
