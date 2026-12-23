#!/usr/bin/env python3
"""Dựng các bảng bằng chứng gọn (CSV UTF-8 có BOM) từ dữ liệu thô đã kéo ở scratchpad (không gọi mạng).

Đầu vào (đường dẫn tương đối gốc repo): products/AA/scratchpad/colora-comms-20261103/media/tt_yt/{list,profiles_app*,search,tt_search,tag}
Đầu ra: products/AA/Audited/research/colora_comms_20261013_20261031/tt_yt/
  - tiktok_didiplums_videos_20261103.csv   (toàn bộ 198 video TikTok @didiplums: ngày UTC, chỉ số đọc 03/11, mô tả)
  - youtube_didiplums_shorts_20261103.csv  (68 Short của @DidiPlums + trạng thái đọc chi tiết)
  - handle_probe_20261103.csv              (handle ứng viên của app trên TikTok/YouTube + handle giả/đối chứng thật)
  - search_queries_20261103.csv            (mọi truy vấn đã chạy: nền tảng, kiểu, số mục trả về, số mục trong cửa sổ)
  - tiktok_search_relevant_20261103.csv    (chỉ video TikTok tìm thấy có nhắc Colora/Didi Plums; bỏ video không liên quan)
Quy ước: cửa sổ = 2026-10-13T00:00:00Z .. 2026-10-31T23:59:59Z.
Không ghi bình luận, ảnh, tên người dùng thường; handle chỉ giữ cho tác giả video công khai có nhắc Colora/Didi Plums.
"""
from __future__ import annotations

import csv
import datetime as dt
import glob
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[7]
RAW = REPO / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "tt_yt"
OUT = REPO / "products" / "AA" / "Audited" / "research" / "colora_comms_20261013_20261031" / "tt_yt"
W0 = "2026-10-13"
W1 = "2026-10-31"

# Ghi chú đối chiếu danh tính cho các handle TỒN TẠI (đã mở trang xem; so với icon/domain/ngành của app Colora của Ume Labs)
HANDLE_NOTES = {
    ("TikTok", "colora"): "tạo 29/01/2016, bio trống, 7 follower, 0 video: có trước khi app ra mắt (03/2026) nên không khớp",
    ("TikTok", "colora.app"): "bio 'www.getcolora.app' (tên miền không phân giải: NXDOMAIN tại 8.8.8.8), avatar khác icon app (chữ C trên nền màu nước), 2 follower/2 video, tạo 02/05/2025: chưa xác nhận là của Colora (Ume Labs)",
    ("TikTok", "getcolora.app"): "tên hiển thị 'Colora', bio 'www.getcolora.app' (NXDOMAIN), avatar khác icon app, 0 follower/0 video, tạo 17/02/2026: chưa xác nhận là của Colora (Ume Labs)",
    ("TikTok", "coloraapp"): "bio tiếng Tây Ban Nha về trò chơi tìm từ ẩn sau màu sắc: sản phẩm khác",
    ("TikTok", "colora.community"): "cộng đồng ảnh của một trường THPT ở Indonesia: khác",
    ("TikTok", "colora_official"): "thương hiệu quần áo của sinh viên Nhật: khác",
    ("TikTok", "coloraofficial"): "'Colora ID - Digital Studio' (Indonesia, bán sản phẩm): khác",
    ("TikTok", "didiplums"): "handle ĐỐI CHỨNG THẬT (tồn tại, bio nhắc Colora)",
    ("TikTok", "zq7xkv_nonexist_93817"): "handle GIẢ đối chứng",
    ("TikTok", "qpw83jd_fakehandle_5521"): "handle GIẢ đối chứng",
    ("YouTube", "DidiPlums"): "handle ĐỐI CHỨNG THẬT (kênh 'Didi Plums Coloring')",
    ("YouTube", "zq7xkv_nonexist_93817"): "handle GIẢ đối chứng",
    ("YouTube", "qpw83jd_fakehandle_5521"): "handle GIẢ đối chứng",
    ("YouTube", "colorapage"): "tìm thấy qua tìm kiếm cụm chính xác 'Colora': kênh 'Colora ' 52 người đăng ký, đăng video/Short hoạt hình tô màu đồ ăn (kem, burger...), mô tả và video đã đọc không nhắc app/getcolora.com/Ume Labs/Didi: không có bằng chứng liên quan tới Colora (Ume Labs)",
}

COLORA_RE = re.compile(r"(?<![a-z])colora(?![a-z])|getcolora|didi\s?plums|didiplum", re.I)


def iso(ts):
    try:
        return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except Exception:  # noqa: BLE001
        return ""


def in_window(date_utc: str) -> str:
    return "true" if date_utc and W0 <= date_utc[:10] <= W1 else "false"


def write_csv(path: Path, header: list[str], rows: list[list]):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)
    print("wrote", path.relative_to(REPO), len(rows))


def tiktok_didi():
    d = json.load(open(RAW / "list" / "tt_didi_flat.json", encoding="utf-8"))
    rows = []
    for e in sorted(d["entries"], key=lambda x: x.get("timestamp") or 0, reverse=True):
        date = iso(e.get("timestamp"))
        desc = (e.get("description") or "").replace("\r", " ").replace("\n", " ")
        rows.append([
            e["id"], date, in_window(date), f"https://www.tiktok.com/@didiplums/video/{e['id']}",
            e.get("duration"), e.get("view_count"), e.get("like_count"), e.get("comment_count"),
            e.get("repost_count"), e.get("save_count"), e.get("track"),
            "true" if COLORA_RE.search(desc) and re.search(r"(?<![a-z])colora(?![a-z])|coloraapp", desc, re.I) else "false",
            desc[:400],
        ])
    write_csv(
        OUT / "tiktok_didiplums_videos_20261103.csv",
        ["video_id", "date_utc", "in_window", "url", "duration_s", "view_count", "like_count", "comment_count",
         "repost_count", "save_count", "music", "mentions_colora_in_caption", "caption_first_400"],
        rows,
    )


def youtube_didi():
    flat = json.load(open(RAW / "list" / "yt_didi_shorts.json", encoding="utf-8"))["entries"]
    full = {}
    for line in open(RAW / "list" / "yt_didi_shorts_full.jsonl", encoding="utf-8"):
        if line.strip():
            r = json.loads(line)
            full[r["id"]] = r
    rows = []
    for i, e in enumerate(flat):
        r = full.get(e["id"])
        date = iso(r.get("timestamp")) if r else ""
        rows.append([
            i + 1, e["id"], date, in_window(date), f"https://www.youtube.com/shorts/{e['id']}",
            "ok" if r else "This video is not available",
            (r or {}).get("view_count", e.get("view_count")), (r or {}).get("like_count"), (r or {}).get("comment_count"),
            (r or {}).get("duration"), (e.get("title") or "")[:200],
        ])
    write_csv(
        OUT / "youtube_didiplums_shorts_20261103.csv",
        ["pos_in_list_newest_first", "video_id", "date_utc", "in_window", "url", "detail_status", "view_count",
         "like_count", "comment_count", "duration_s", "title"],
        rows,
    )


def handle_probe():
    rows = []
    seen = set()
    for f in sorted(glob.glob(str(RAW / "profiles_app*" / "tt_profile_playwright_summary.json"))):
        for x in json.load(open(f, encoding="utf-8")):
            h = x["handle"]
            u = x.get("user") or {}
            st = x.get("stats") or {}
            key = (h, x.get("statusCode"), x.get("json_found"))
            if key in seen:
                continue
            seen.add(key)
            created = iso(u.get("createTime")) if u.get("createTime") else ""
            if x.get("json_found") is False:
                verdict = "chưa kết luận (WAF chưa giải xong trong thời gian chờ)"
            elif x.get("statusCode") == 10221:
                verdict = "không tồn tại (statusCode 10221, giống handle giả)"
            elif x.get("statusCode") == 0:
                verdict = "tồn tại"
            else:
                verdict = ""
            rows.append(["TikTok", h, x.get("statusCode"), x.get("json_found"), verdict, u.get("nickname") or "",
                         (u.get("signature") or "").replace("\n", " / ")[:120], created[:10], st.get("followerCount"),
                         st.get("videoCount"), x.get("screenshot", "")])
    for f in sorted(glob.glob(str(RAW / "profiles_app_yt" / "yt_handle_probe_summary.json"))):
        for x in json.load(open(f, encoding="utf-8")):
            verdict = "tồn tại" if x.get("http_status") == 200 else "không tồn tại (HTTP 404, giống handle giả)"
            rows.append(["YouTube", x["handle"], x.get("http_status"), "", verdict, x.get("og_title") or "", "", "", "", "", "",
                         HANDLE_NOTES.get(("YouTube", x["handle"]), "")])
    rows.append(["YouTube", "colorapage", 200, "", "tồn tại (kênh khác tên Colora)", "Colora ", "", "", 52, "", "",
                 HANDLE_NOTES[("YouTube", "colorapage")]])
    write_csv(
        OUT / "handle_probe_20261103.csv",
        ["platform", "handle", "status", "json_found", "ket_luan", "display_name", "bio_first_120", "created_utc_date",
         "followers", "videos", "screenshot", "ghi_chu_doi_chieu_danh_tinh"],
        rows,
    )


def search_tables():
    qrows = []
    rel = {}
    # TikTok
    for f in sorted(glob.glob(str(RAW / "tt_search" / "tt_search_general_g*_*.json"))):
        for r in json.load(open(f, encoding="utf-8")):
            vids = [i for i in r["items"] if i.get("type") == "video"]
            inwin = [i for i in vids if in_window((i.get("date_utc") or ""))== "true"]
            qrows.append(["TikTok", "search?q= (anonymous, Playwright)", r["query"], len(vids), len(inwin), Path(f).name])
            for i in vids:
                blob = " ".join([(i.get("desc") or ""), " ".join(i.get("hashtags") or []), str(i.get("author_uniqueId"))])
                if re.search(r"(?<![a-z])colora(?![a-z])|coloraapp|getcolora|didi\s?plum", blob, re.I):
                    rel[i["id"]] = i
    # YouTube (date-sorted)
    for n in sorted(glob.glob(str(RAW / "search" / "yt_search_slim_q*.json"))):
        rows = json.load(open(n, encoding="utf-8"))
        by_q: dict[str, list] = {}
        for r in rows:
            by_q.setdefault(r["source_file"], []).append(r)
        for sf, lst in by_q.items():
            inwin = [r for r in lst if in_window((r.get("date_utc") or ""))== "true"]
            qrows.append(["YouTube", "results?sp=CAISBAgEEAE (this month, video, by date)", sf.replace("yt_search_", "").replace(".jsonl", ""), len(lst), len(inwin), sf])
    for f in sorted(glob.glob(str(RAW / "search" / "yt_rel_*.json"))):
        try:
            d = json.load(open(f, encoding="utf-8"))
            qrows.append(["YouTube", "results?sp=EgQIBRAB (this year, video, relevance)", Path(f).stem, len(d.get("entries", [])), "", Path(f).name])
        except Exception:  # noqa: BLE001
            qrows.append(["YouTube", "results?sp=EgQIBRAB (this year, video, relevance)", Path(f).stem, 0, "", Path(f).name])
    for f in sorted(glob.glob(str(RAW / "search" / "yt_shortsfilter_*.json"))):
        try:
            d = json.load(open(f, encoding="utf-8"))
            qrows.append(["YouTube", "results?sp=EgIQCQ (Shorts filter)", Path(f).stem, len(d.get("entries", [])), "", Path(f).name])
        except Exception:  # noqa: BLE001
            qrows.append(["YouTube", "results?sp=EgIQCQ (Shorts filter)", Path(f).stem, 0, "", Path(f).name])
    write_csv(OUT / "search_queries_20261103.csv",
              ["platform", "route", "query", "n_results", "n_dated_in_window", "source_file"], qrows)
    rrows = []
    for i in sorted(rel.values(), key=lambda x: x.get("date_utc") or "", reverse=True):
        rrows.append([
            i["id"], i.get("date_utc"), in_window(i.get("date_utc") or ""),
            f"https://www.tiktok.com/@{i.get('author_uniqueId')}/video/{i['id']}", i.get("author_uniqueId"),
            i.get("playCount"), i.get("diggCount"), i.get("commentCount"), i.get("shareCount"),
            (i.get("desc") or "").replace("\n", " ")[:300],
        ])
    write_csv(OUT / "tiktok_search_relevant_20261103.csv",
              ["video_id", "date_utc", "in_window", "url", "author_handle", "play_count", "digg_count", "comment_count",
               "share_count", "caption_first_300"], rrows)


if __name__ == "__main__":
    tiktok_didi()
    youtube_didi()
    handle_probe()
    search_tables()
