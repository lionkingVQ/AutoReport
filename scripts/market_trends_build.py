#!/usr/bin/env python3
"""Gộp mọi nguồn xu hướng → BẢNG XU HƯỚNG THỊ TRƯỜNG + báo cáo "thị trường này đang bận chuyện gì".

Vì sao có script này:
Sáu công cụ kéo dữ liệu (tin báo · bách khoa mở · video thịnh hành · cộng đồng · báo chí toàn cầu ·
bảng nền tảng) mỗi cái trả một hình dạng khác nhau. Script này là chỗ chúng gặp nhau: chuẩn hoá về một
lược đồ, gán NHÃN CHỦ ĐỀ PHỔ QUÁT, rồi trả lời đúng một câu hỏi — **thị trường này trong kỳ này đang
quan tâm cái gì**.

NGUYÊN TẮC BẤT BIẾN:
  * Báo cáo đúng như thị trường đang là. Thị trường đang sốt World Cup thì bảng đứng đầu là thể thao.
    Đang nóng chuyện chiến sự thì đứng đầu là xung đột. **Không có bước nào lọc bỏ chủ đề vì "không liên
    quan tới sản phẩm"** — bộ công cụ này không biết sản phẩm nào tồn tại.
  * **Không gộp hai bảng khác nhau thành một tỷ lệ.** Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu
    riêng; tỷ trọng chủ đề luôn tính RIÊNG theo từng nguồn và trình song song. Chỉ hợp nhất ở tầng
    KẾT LUẬN (chủ đề nào xuất hiện ở nhiều nguồn), không hợp nhất ở tầng SỐ.
  * **Mọi tỷ lệ in kèm mẫu số tuyệt đối.** Ô có dưới 30 mục thì chỉ ghi số tuyệt đối, không ghi phần trăm.
  * Hội tụ đa nguồn xét ở **tầng chủ đề**, không ở tầng tên mục — tên xu hướng giữa hai nền tảng gần như
    không bao giờ trùng chữ (một bên là truy vấn tìm kiếm, một bên là hashtag hội thoại).
  * Nguồn nào cắt theo NGÔN NGỮ chứ không theo NƯỚC (bách khoa mở, đánh giá ứng dụng) đều bị đánh dấu
    trong báo cáo — không để người đọc tưởng đó là số của một quốc gia.

Dùng:
    python scripts/market_trends_build.py                          # mọi thị trường, dữ liệu 7 ngày gần nhất
    python scripts/market_trends_build.py --markets VN,JP --days 3
    python scripts/market_trends_build.py --date 2026-08-21        # đúng một ngày
    python scripts/market_trends_build.py --no-report              # chỉ dựng bảng, không viết báo cáo
    python scripts/market_trends_build.py --top 15

Đầu ra:
    Audited/market-trends/signals_classified_<kỳ>.csv    bảng tín hiệu đã gán nhãn chủ đề
    Audited/market-trends/topic_share_<kỳ>.csv           tỷ trọng chủ đề × thị trường × nguồn (kèm mẫu số)
    Reports/Research/<market>/<YYYY>/<MM>/...            báo cáo đọc được cho từng thị trường
    Reports/Research/global/<YYYY>/<MM>/...              bản tổng hợp nhiều thị trường
"""
from __future__ import annotations

import argparse
import collections
import csv
import functools
import glob
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import registry  # noqa: E402
import trendkit as tk  # noqa: E402

from product import raw_dir, shared_audited_dir, shared_reports_dir  # noqa: E402

REPO = tk.REPO
#: Kết quả của họ dữ liệu scope=global → gốc repo, KHÔNG vào cây sản phẩm nào (xem
#: config/data_scopes.json → global_output_dirs). Ép vào products/<MÃ>/ là sai ngữ nghĩa:
#: bảng xu hướng không có cột sản phẩm nào, và sản phẩm thứ hai sẽ phải đọc thư mục của
#: sản phẩm thứ nhất — vi phạm luật KHÔNG MƯỢN.
AUDITED = shared_audited_dir("market-trends")
REPORTS = shared_reports_dir("Research")

#: Nguồn cắt theo NGÔN NGỮ, không theo nước — phải cảnh báo trong báo cáo.
LANG_SCOPED = {"wikipedia"}

#: Hậu tố của ô nguồn dành cho dòng do TRUY VẤN TỪ KHOÁ sinh ra (xem trendkit.is_probe).
PROBE_SUFFIX = "__search"

#: Nguồn chỉ cho một cái TÊN TRƠ (không có câu ngữ cảnh) — CHỈ những nguồn này được lan nhãn.
#: Trước đây mọi dòng `OTHER` đều được lan, kể cả tiêu đề tin: một bản tin mà bộ luật không nhận
#: ra thì KHÔNG nên mượn nhãn của bản tin khác chỉ vì trùng một từ — nó đã có ngữ cảnh riêng rồi.
NAME_ONLY_SOURCES = {"wikipedia", "youtube", "tiktok", "x_trends", "google_trends"}

#: Số tín hiệu tối thiểu để DỰNG một báo cáo thị trường. Dưới ngưỡng này thì thị trường vẫn có
#: mặt trong bảng tổng hợp (kèm số tuyệt đối) nhưng KHÔNG có báo cáo riêng: một trang báo cáo dựng
#: trên vài dòng trông y như một trang dựng trên vài nghìn dòng, và đó là cách sai nguy hiểm nhất.
#: Ngưỡng 30 lấy đúng theo luật "mẫu số dưới 30 thì không ghi phần trăm" của chính bộ này.
MIN_ROWS_FOR_REPORT = 30

#: Lan nhãn chỉ được nhận khi nhãn thắng có ĐỦ PHIẾU và thắng ĐỦ CÁCH BIỆT.
#: Đo trên dữ liệu thật 21/08/2026: 48,5% dòng lan nhãn dựa trên ĐÚNG MỘT phiếu, và những ca sai
#: điển hình đều thuộc nhóm một-phiếu (một tên video ngẫu nhiên nhận nhãn xe cộ vì một tiêu đề tin
#: tình cờ chứa tên đó). Hai ngưỡng dưới đây loại nhóm đó mà không cần danh sách đen dài.
INHERIT_MIN_VOTES = 2
INHERIT_MIN_SHARE = 0.60

#: Nhãn tiếng Việt của từng nhóm chủ đề, đọc từ bộ luật để không phải khai hai lần.
def topic_labels() -> dict:
    tax = tk._load_taxonomy()  # noqa: SLF001 — dùng lại bộ luật đã nạp, tránh đọc file hai lần
    lab = {t["code"]: t.get("label_vi", t["code"]) for t in tax["topics"]}
    lab["OTHER"] = "Khác / chưa phân loại"
    return lab


# ------------------------------------------------------------------ nạp dữ liệu


def _date_in_name(name: str) -> str:
    """Ngày nằm trong TÊN FILE (news_20260821.csv → 2026-08-21), rỗng nếu tên không mang ngày."""
    m = re.search(r"(20\d{6})", name)
    return f"{m.group(1)[:4]}-{m.group(1)[4:6]}-{m.group(1)[6:]}" if m else ""


def _read_window(path: Path, since: str, until: str) -> list[dict]:
    """Đọc một CSV tín hiệu và CHỈ giữ dòng trong cửa sổ — lọc ngay lúc đọc, không dựng cả kho."""
    if not path.exists():
        return []
    out: list[dict] = []
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            if in_window(r.get("date_utc", ""), since, until):
                out.append(r)
    return out


def load_market_trends(since: str, until: str) -> list[dict]:
    """Nạp CSV của bộ market-trends, chỉ giữ dòng TRONG cửa sổ.

    Bản trước nạp TOÀN BỘ lịch sử vào bộ nhớ rồi mới lọc, nên `--days 2` cũng phải trả giá của cả
    kho: đo 1.918 byte/dòng ⇒ 20 thị trường × 1 năm ≈ 13,7 GB chỉ để nạp (hết RAM trên máy làm
    việc bình thường). Nay lọc theo dòng, và bỏ luôn file mà TÊN đã nói là cũ hơn cửa sổ — file
    `news_20260415.csv` chỉ chứa tín hiệu ngày ≤ 15/04 nên không thể có dòng trong cửa sổ sau đó.
    Ngược lại file MỚI hơn `until` vẫn phải đọc: một lượt kéo hôm nay có thể mang tin của tuần trước.
    """
    rows: list[dict] = []
    for f in sorted(glob.glob(str(tk.OUT_ROOT / "**" / "*.csv"), recursive=True)):
        p = Path(f)
        d = _date_in_name(p.name)
        if d and d < since:
            continue
        rows.extend(_read_window(p, since, until))
    return rows


def load_legacy_google_trends() -> list[dict]:
    """Chuyển bảng 'Trending now' của Google (đã có sẵn trong repo) sang lược đồ chung."""
    p = raw_dir("Social Data", "google_trends") / "gt_trending_now.csv"
    out: list[dict] = []
    for r in tk.read_signals(p):
        out.append(tk.signal(
            r.get("market", ""), "google_trends", source_detail="trending_now",
            date_utc=r.get("date_utc", ""), rank=r.get("rank", ""),
            item_raw=r.get("trend_name", ""),
            context_text=r.get("top_news_title", ""),
            volume_value=r.get("approx_traffic", ""), volume_type="bucket",
            url=r.get("search_url", ""), observed_at=r.get("snapshot_utc", ""),
            extra={"news_source": r.get("top_news_source", "")},
        ))
    return out


def load_legacy_x_trends() -> list[dict]:
    """Chuyển bảng trend của X (đã có sẵn) sang lược đồ chung.

    Lưu ý bắt buộc: X KHÔNG cho số lượt nhắc — chỉ có hạng và số giờ trụ bảng.
    """
    p = raw_dir("Social Data", "x_trends") / "x_trends_daily.csv"
    out: list[dict] = []
    for r in tk.read_signals(p):
        out.append(tk.signal(
            r.get("market", ""), "x_trends", source_detail="daily",
            date_utc=r.get("date_utc", ""), rank=r.get("best_rank", ""),
            item_raw=r.get("trend_name", ""), context_text="",
            volume_value=r.get("hours_on_board", ""), volume_type="hours_on_board",
            extra={"first_seen": r.get("first_seen_utc", ""), "last_seen": r.get("last_seen_utc", "")},
        ))
    return out


# ------------------------------------------------------------------ xử lý


def in_window(date_utc: str, since: str, until: str) -> bool:
    if not date_utc:
        return False
    return since <= date_utc[:10] <= until


def annotate_provenance(rows: list[dict], *, include_probe: bool) -> tuple[list[dict], int]:
    """Gắn hai cột dẫn xuất `probe` + `source_view`, và LOẠI dòng truy vấn từ khoá theo mặc định.

    VÌ SAO LOẠI THEO MẶC ĐỊNH: dòng `search:*` là mẫu do người chạy tự chọn (một truy vấn tự gõ),
    còn bảng tin đầu trang là mẫu do thị trường tạo ra. Gộp hai thứ vào cùng ô nguồn `google_news`
    thổi tỷ trọng của đúng chủ đề mình vừa hỏi. Đo trên dữ liệu 21/08/2026: 973/5.249 dòng thô
    (18,5%) là dòng truy vấn, và chúng làm một ô nhảy từ 5,7% lên 66,0%; 442 trong số đó là truy vấn
    mang từ khoá của một sản phẩm/ngành cụ thể — tức bảng "thị trường quan tâm gì" đang đọc chính
    câu hỏi của người chạy. Dòng probe VẪN nằm trong `Raw Data/` và hiện lại được bằng cờ
    --include-probe, khi đó nó thành ô nguồn RIÊNG (`google_news__search`), không bao giờ cộng chung.
    """
    kept: list[dict] = []
    n_probe = 0
    for r in rows:
        p = 1 if tk.is_probe(r) else 0
        n_probe += p
        if p and not include_probe:
            continue
        r = dict(r)
        r["probe"] = p
        r["source_view"] = f"{r.get('source', '')}{PROBE_SUFFIX}" if p else r.get("source", "")
        kept.append(r)
    return kept, n_probe


def source_view(row: dict) -> str:
    """Ô nguồn dùng cho MỌI bảng tổng hợp (tách bảng mặc định khỏi bảng truy vấn từ khoá)."""
    return row.get("source_view") or row.get("source", "")


def topic_from_metadata(row: dict) -> str:
    """Nhãn chủ đề đọc từ CHÍNH SIÊU DỮ LIỆU mà nguồn tự khai, không phải từ từ điển.

    Vì sao cần: bảng thịnh hành của YouTube trong bộ này là bảng NHẠC — mỗi dòng nguồn tự khai
    `artists` và `chart_type` (`VIDEOS` / `SHORTS_TRACKS_BY_USAGE` / `TRENDING_VIDEOS` của YouTube
    Music). Tên bài hát thì không chứa từ nào của bất kỳ từ điển chủ đề nào (`blue`, `AH HA`,
    `FDO`), nên bắt chúng bằng từ khoá là dùng sai công cụ: đo ngày 06–07/09/2026 có 1.474/1.477
    dòng YouTube tự khai `artists` mà 1.003 dòng vẫn rơi vào OTHER. Siêu dữ liệu đã nói thẳng đó
    là bản nhạc, nên nhãn lấy từ đó — và đánh dấu `topic_source = "metadata"` để người đọc biết
    con số này đến từ khai báo của nguồn, không phải từ phép khớp chữ.

    Chỉ chạy khi phép khớp từ điển đã trả OTHER, nên không bao giờ đè lên nhãn đo trực tiếp.
    """
    if row.get("source") != "youtube":
        return ""
    try:
        extra = json.loads(row.get("extra_json") or "{}")
    except (ValueError, TypeError):
        return ""
    if extra.get("artists") or "TRACK" in (extra.get("chart_type") or ""):
        return "ENTERTAINMENT"
    return ""


def classify_rows(rows: list[dict]) -> list[dict]:
    """Gán nhãn chủ đề cho mọi dòng. Dòng bị đánh nhiễu vẫn giữ lại để làm mẫu số."""
    out = []
    for r in rows:
        c = tk.classify(r.get("item_raw", ""), r.get("context_text", ""))
        if c["topic_primary"] == "OTHER":
            meta = topic_from_metadata(r)
            if meta:
                c = {**c, "topic_primary": meta}
                out.append({**r, **c, "topic_source": "metadata"})
                continue
        out.append({**r, **c})
    return out


#: Dải chữ KHÔNG dùng khoảng trắng để tách từ — với chúng, "khớp chuỗi con" là cách đọc đúng.
_NO_WORD_BREAK = (
    (0x2E80, 0x9FFF),    # bộ thủ + Hán/Nhật/Trung
    (0x3040, 0x30FF),    # hiragana + katakana
    (0xAC00, 0xD7AF),    # Hangul
    (0x1100, 0x11FF),    # Hangul Jamo
    (0x0E00, 0x0E7F),    # Thái
    (0xF900, 0xFAFF),    # Hán tương thích
)


def _needs_word_boundary(name: str) -> bool:
    """True khi tên viết bằng chữ có tách từ bằng khoảng trắng (Latin, gồm tiếng Việt có dấu)."""
    for ch in name:
        o = ord(ch)
        if any(lo <= o <= hi for lo, hi in _NO_WORD_BREAK):
            return False
    return True


def name_matcher(name: str):
    """Trả hàm kiểm tra "tên này có xuất hiện trong câu kia không", hoặc None nếu tên không đáng lan.

    Vì sao không dùng `name in blob`: xem phần giải thích trong `enrich_topics` — khớp chuỗi con
    gán sai nhãn cho mọi tên ngắn là chuỗi con của một từ dài hơn.
    """
    if len(name) < 3:
        return None
    # tên chỉ gồm số / ngày tháng: khớp vào mọi bản tin có cùng con số đó
    if not re.search(r"[^\W\d_]", name, re.U):
        return None
    if re.fullmatch(r"[\d\s./년月日年-]+", name):
        return None
    if _needs_word_boundary(name):
        pat = re.compile(rf"(?<!\w){re.escape(name)}(?!\w)", re.U)
        return lambda blob: bool(pat.search(blob))
    return lambda blob: name in blob


_TOKEN_RE = re.compile(r"[^\W_]{3,}", re.U)


def _latin_tokens(text: str) -> set[str]:
    """Các từ dài từ 3 ký tự của một câu — dùng làm chìa khoá chỉ mục cho tên viết bằng chữ Latin."""
    return {m.group(0).lower() for m in _TOKEN_RE.finditer(text or "")}


def _grams(text: str) -> set[str]:
    """Cặp ký tự liền nhau (đã bỏ khoảng trắng) — chìa khoá chỉ mục cho chữ không tách từ (CJK/Thái)."""
    t = re.sub(r"\s+", "", text or "")
    return {t[i:i + 2] for i in range(len(t) - 1)}


def _inherit_stoplist() -> set[str]:
    """Tên KHÔNG được lan nhãn — đọc từ `config/market_sources.json` (defaults.label_inherit).

    Cố ý để trong khai báo chứ không gõ cứng trong engine: đây là danh sách các cái tên quá chung
    (tên nền tảng, tên hãng công nghệ lớn) mà nguồn tên-trơ trả về rất nhiều, và mỗi sản phẩm/ngành
    có thể muốn danh sách khác. Đo trên dữ liệu thật: tên một nền tảng lớn nhận ba nhãn khác nhau ở
    ba thị trường (thiên tai ở một nơi, giải trí ở nơi khác) — đó là tiếng ồn, không phải tín hiệu.
    """
    conf = (tk.defaults().get("label_inherit") or {})
    return {str(x).strip().lower() for x in (conf.get("stoplist") or []) if str(x).strip()}


@functools.lru_cache(maxsize=64)
def _market_own_names(market: str) -> frozenset:
    """Tên của CHÍNH thị trường đó (mã, tên Việt, tên Anh, biệt danh) — không lan nhãn theo chúng.

    `Việt Nam` xuất hiện trong 57/102 tiêu đề tin của thị trường VN nên nó khớp gần như mọi thứ:
    lan nhãn theo tên nước chỉ chép lại chủ đề đông nhất của thị trường, không nói gì thêm.
    """
    try:
        rec = registry.market(market)
    except Exception:  # noqa: BLE001
        return frozenset({market.lower()})
    names = {market.lower()}
    for key in ("name_vi", "name_en", "name"):
        if rec.get(key):
            names.add(str(rec[key]).strip().lower())
    for a in rec.get("aliases") or []:
        names.add(str(a).strip().lower())
    return frozenset(names)


def _worth_inheriting(name: str, market: str, stop: set) -> bool:
    """Tên này có đáng đi tìm nhãn không (trước khi tốn công so khớp)."""
    if not name or name_matcher(name) is None:
        return False
    if name.startswith("@"):            # handle mạng xã hội, không phải chủ đề
        return False
    if name in stop or name in _market_own_names(market):
        return False
    return True


def enrich_topics(rows: list[dict]) -> list[dict]:
    """Lan truyền nhãn chủ đề từ nguồn CÓ ngữ cảnh sang nguồn KHÔNG có.

    Vì sao cần: bảng bách khoa mở và bảng video thịnh hành chỉ cho một cái TÊN (tên bài, tên video),
    không kèm câu ngữ cảnh, nên bộ luật từ điển gần như không bắt được gì — tỷ lệ `Khác` lên tới
    80-90%. Nhưng cùng cái tên đó thường xuất hiện BÊN TRONG tiêu đề tin của cùng thị trường, nơi
    đã có nhãn. Bước này ghép hai bên lại.

    Bốn luật, cố ý chặt để không lan nhãn bừa:
      * chỉ lan trong CÙNG thị trường;
      * chỉ lan khi tên dài từ 3 ký tự trở lên (tên quá ngắn khớp bừa vào mọi câu);
      * tên viết bằng CHỮ LATIN (kể cả tiếng Việt có dấu) phải khớp ĐÚNG RANH GIỚI TỪ, không phải
        khớp chuỗi con. Đo trên dữ liệu thật 21/08/2026: khớp chuỗi con làm `LASK` nhận nhãn chính
        trị vì nó nằm trong `aLASKa`, `Citi` nhận nhãn giải trí vì nằm trong `cities`, và `Dana`
        (tên một loại ví ở ID) nhận nhãn tội phạm 5 lượt vì nằm trong `piDANA` (= hình sự). Với
        chữ Nhật/Trung/Hàn/Thái thì KHÔNG có ranh giới từ nên vẫn khớp chuỗi con — đó là cách
        những hệ chữ đó hoạt động, không phải nới luật;
      * tên chỉ gồm số hoặc là một cái ngày (`2026`, `8月19日`) thì BỎ, vì nó khớp vào mọi bản tin
        có cùng con số đó (đo được: `2026` nhận nhãn thể thao, `8月20日` nhận nhãn khoa học).
    Dòng được lan nhãn có `topic_source = "inherited"` để phân biệt với nhãn trực tiếp, và
    `topic_inherit_evidence` ghi số phiếu đã đếm (ví dụ `4/7` = nhãn thắng có 4 phiếu trong 7 câu
    khớp) — người đọc luôn biết con số nào là đo trực tiếp, con số nào là suy ra, và suy ra mỏng
    tới mức nào.
    """
    # 1) kho ngữ cảnh đã có nhãn, theo từng thị trường
    ctx_by_market: dict[str, list[tuple[str, str]]] = collections.defaultdict(list)
    for r in rows:
        if r.get("topic_primary") not in ("OTHER", "", None):
            blob = f"{r.get('item_raw','')} {r.get('context_text','')}".lower()
            if blob.strip():
                ctx_by_market[r["market"]].append((blob, r["topic_primary"]))

    # 2) ứng viên: chỉ nguồn TÊN TRƠ, chưa có nhãn, và tên đáng lan
    stop = _inherit_stoplist()
    cand: dict[str, set] = collections.defaultdict(set)
    for r in rows:
        if r.get("topic_primary") == "OTHER" and r.get("source") in NAME_ONLY_SOURCES:
            nm = (r.get("item_raw") or "").strip().lower()
            if _worth_inheriting(nm, r.get("market", ""), stop):
                cand[r["market"]].add(nm)

    # 3) CHỈ MỤC NGHỊCH ĐẢO thay cho quét bình phương.
    # Bản trước so từng tên với TỪNG câu ngữ cảnh của thị trường: đo được 4.759 dòng → 3,1s;
    # 19.036 → 47,3s; 38.072 → 190,4s (gấp đôi dòng = gấp bốn thời gian), ngoại suy 20 thị trường ×
    # 30 ngày ≈ 15 giờ chỉ cho bước này. Chỉ mục dưới đây chỉ chứa đúng những chìa khoá mà ứng viên
    # cần (từ ≥3 ký tự cho chữ Latin, cặp ký tự cho chữ CJK/Thái) nên vẫn cho KẾT QUẢ Y NGUYÊN —
    # một câu chứa cả cái tên thì chắc chắn chứa mọi chìa khoá của tên đó — mà chỉ quét một lượt.
    votes_cache: dict[tuple, collections.Counter] = {}
    for market, names in cand.items():
        blobs = ctx_by_market.get(market) or []
        keys_of: dict[str, tuple] = {}
        want_tok: set = set()
        want_gram: set = set()
        for nm in names:
            if _needs_word_boundary(nm):
                ks = _latin_tokens(nm)
                keys_of[nm] = ("tok", ks)
                want_tok |= ks
            else:
                ks = _grams(nm)
                keys_of[nm] = ("gram", ks)
                want_gram |= ks
        idx_tok: dict[str, list] = collections.defaultdict(list)
        idx_gram: dict[str, list] = collections.defaultdict(list)
        for i, (blob, _t) in enumerate(blobs):
            if want_tok:
                for k in _latin_tokens(blob) & want_tok:
                    idx_tok[k].append(i)
            if want_gram:
                for k in _grams(blob) & want_gram:
                    idx_gram[k].append(i)
        for nm in names:
            kind, ks = keys_of[nm]
            matcher = name_matcher(nm)
            if matcher is None:
                continue
            if ks:
                idx = idx_tok if kind == "tok" else idx_gram
                pool = min((idx.get(k, []) for k in ks), key=len)
            else:                       # tên không có chìa khoá nào (toàn từ 1-2 ký tự) → quét hết
                pool = range(len(blobs))
            v = collections.Counter(blobs[i][1] for i in pool if matcher(blobs[i][0]))
            if v:
                votes_cache[(market, nm)] = v

    # 4) gắn nhãn — đòi đủ phiếu VÀ đủ cách biệt
    out = []
    for r in rows:
        r = dict(r)
        r.setdefault("topic_source", "direct" if r.get("topic_primary") != "OTHER" else "")
        if r.get("topic_primary") == "OTHER":
            nm = (r.get("item_raw") or "").strip().lower()
            v = votes_cache.get((r.get("market"), nm))
            if v:
                top, n = v.most_common(1)[0]
                total = sum(v.values())
                if n >= INHERIT_MIN_VOTES and n / total >= INHERIT_MIN_SHARE:
                    r["topic_primary"] = top
                    r["topic_source"] = "inherited"
                    r["topic_inherit_evidence"] = f"{n}/{total}"
        out.append(r)
    return out


def dedupe(rows: list[dict]) -> list[dict]:
    """Khử trùng lặp theo (thị trường, nguồn, ngày, tên chuẩn hoá).

    Quan trọng: KHÔNG khử trùng lặp xuyên nguồn — cùng một chủ đề xuất hiện ở hai nguồn là
    hai quan sát độc lập, đó chính là tín hiệu hội tụ cần đo.
    """
    seen: dict[tuple, dict] = {}
    for r in rows:
        # Tính lại tên chuẩn hoá thay vì tin cột đã ghi trong file: file cũ có thể được ghi bằng
        # luật chuẩn hoá cũ, lấy nguyên cột đó thì hai bản của CÙNG một mục không gặp nhau.
        name = tk.norm_item(r.get("item_raw", "")) or (r.get("item_norm") or "")
        # Khoá gồm `source_view`, nên bảng mặc định và bảng truy vấn từ khoá KHÔNG gộp vào nhau —
        # chúng là hai lát khác nhau của cùng một nguồn, gộp là mất một lát.
        k = (r.get("market"), source_view(r), r.get("date_utc", "")[:10], name)
        old = seen.get(k)
        if old is None or _prefer(r, old):
            seen[k] = r
    return list(seen.values())


def _prefer(new: dict, old: dict) -> bool:
    """Trong hai dòng trùng khoá, dòng nào được giữ — LUẬT RÕ, không phải "dòng đọc sau cùng".

    Thứ tự: (1) dòng KHÔNG phải truy vấn từ khoá thắng; (2) dòng CÓ số đo thắng dòng không có số
    đo; (3) hạng nhỏ hơn thắng. Bản trước lấy dòng đọc sau cùng, nên `rank` và nguồn gốc của dòng
    sống sót phụ thuộc thứ tự đọc file — cùng một kỳ dựng lại hai lần có thể ra hai bảng khác nhau.
    """
    def score(r):
        try:
            vol = float(str(r.get("volume_value", "")).replace(",", "").strip())
        except ValueError:
            vol = -1.0
        try:
            rank = float(str(r.get("rank", "")).strip() or 9e9)
        except ValueError:
            rank = 9e9
        return (0 if str(r.get("probe")) == "1" else 1, 1 if vol >= 0 else 0, -rank)
    return score(new) > score(old)


def topic_share(rows: list[dict]) -> dict:
    """Tỷ trọng chủ đề theo (thị trường, nguồn). Trả dict[(market, source)] -> Counter."""
    agg: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
    for r in rows:
        if str(r.get("is_noise")) == "1":
            continue
        agg[(r["market"], source_view(r))][r["topic_primary"]] += 1
    return agg


def top_items(rows: list[dict], market: str, source: str, topic: str | None, n: int) -> list[dict]:
    """Các mục nổi nhất: ưu tiên số đo nếu nguồn có, không thì theo hạng."""
    sel = [r for r in rows
           if r["market"] == market and source_view(r) == source
           and str(r.get("is_noise")) != "1"
           and (topic is None or r["topic_primary"] == topic)]

    def key(r):
        v = str(r.get("volume_value", "")).replace(",", "").strip()
        try:
            vol = float(v)
        except ValueError:
            vol = -1.0
        try:
            rank = float(str(r.get("rank", "")).strip() or 9e9)
        except ValueError:
            rank = 9e9
        return (-vol, rank)

    sel.sort(key=key)
    return sel[:n]


def convergence(rows: list[dict], market: str, *, min_rows: int = 3,
                min_share: float = 0.01) -> list[tuple[str, int, list[str], int]]:
    """Chủ đề nào được nhiều nguồn ĐỘC LẬP cùng đẩy lên — xét ở tầng CHỦ ĐỀ, không ở tầng tên mục.

    BA LUẬT chặt hơn bản trước, vì dòng này là dòng KẾT LUẬN của báo cáo:
      * một nguồn chỉ được tính là "ủng hộ" khi có ĐỦ SỐ DÒNG (mặc định ≥3, hoặc ≥1% số mục của
        chính nguồn đó). Bản trước tính cả nguồn có ĐÚNG MỘT dòng, nên "4 nguồn độc lập cùng đẩy"
        có thể chỉ là 2+2+2+1 = 7 dòng, trong đó một dòng là một bài hỏi đáp hằng tuần;
      * dòng LAN NHÃN (`inherited`) không được bỏ phiếu — nó là nhãn suy ra từ nguồn khác, tính vào
        đây là cộng cùng một bằng chứng hai lần;
      * dòng TRUY VẤN TỪ KHOÁ (probe) không được bỏ phiếu — mẫu do người chạy chọn.
    Trả thêm tổng số dòng ủng hộ để báo cáo in ra cạnh số nguồn.
    """
    per: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    src_total: collections.Counter = collections.Counter()
    for r in rows:
        if r["market"] != market or str(r.get("is_noise")) == "1":
            continue
        if str(r.get("probe")) == "1":
            continue
        sv = source_view(r)
        src_total[sv] += 1
        if r["topic_primary"] == "OTHER" or r.get("topic_source") == "inherited":
            continue
        per[r["topic_primary"]][sv] += 1
    out = []
    for t, c in per.items():
        keep = [(sv, n) for sv, n in sorted(c.items())
                if n >= min_rows or n >= min_share * max(src_total[sv], 1)]
        if keep:
            out.append((t, len(keep), [f"{sv} ({n} dòng)" for sv, n in keep],
                        sum(n for _, n in keep)))
    out.sort(key=lambda x: (-x[1], -x[3]))
    return out


# ------------------------------------------------------------------ báo cáo


def pct(n: int, d: int) -> str:
    """Tỷ lệ luôn kèm mẫu số. Mẫu số nhỏ hơn 30 thì KHÔNG ghi phần trăm."""
    if d <= 0:
        return "—"
    if d < 30:
        return f"{n}/{d}"
    return f"{n}/{d} ({n / d * 100:.1f}%)"


def other_share(rows: list[dict]) -> tuple[int, int]:
    """(số dòng chưa phân loại, số dòng hợp lệ) — tính TẠI CHỖ, không chép số đo cũ.

    Trước đây tỷ lệ `OTHER` được viết cứng vào chuỗi cảnh báo trong mã nguồn và trong tài liệu
    ("32% ở thị trường X"). Số đó đo trên dữ liệu còn lẫn dòng truy vấn từ khoá nên lệch tới 17
    điểm phần trăm. Số duy nhất đáng tin là số của chính lượt chạy này.
    """
    valid = [r for r in rows if str(r.get("is_noise")) != "1"]
    return sum(1 for r in valid if r.get("topic_primary") == "OTHER"), len(valid)


def market_report(market: str, rows: list[dict], since: str, until: str, top: int,
                  labels: dict, meta: dict | None = None) -> str:
    mrows = [r for r in rows if r["market"] == market]
    if not mrows:
        return ""
    shares = topic_share(mrows)
    sources = sorted({s for (m, s) in shares if m == market})
    conv = convergence(mrows, market)
    pause = [r for r in mrows if str(r.get("pause_signal")) == "1"]
    noise_n = sum(1 for r in mrows if str(r.get("is_noise")) == "1")

    # chủ đề dẫn đầu tính theo số nguồn ủng hộ, rồi theo tổng số mục
    tot = collections.Counter()
    for (m, s), c in shares.items():
        if m == market:
            for t, n in c.items():
                tot[t] += n
    lead = [t for t, _ in tot.most_common() if t != "OTHER"][:3]

    L = []
    L.append(f"# Xu hướng thị trường {market} — {since} → {until}")
    L.append("")
    meta = meta or {}
    n_other, n_valid = other_share(mrows)
    # Tên trường theo đúng từ vựng mà cổng `scripts/report_lint.py` của repo nhận (Ngày báo cáo /
    # Phân tích bởi / Yêu cầu bởi) — báo cáo do script sinh cũng phải qua được cổng đó.
    # Repo quản lý một danh mục sản phẩm: mọi báo cáo phải tự nói nó thuộc sản phẩm nào,
    # vì file bị copy ra khỏi thư mục là mất thông tin vị trí. Bảng xu hướng đo XÃ HỘI của
    # thị trường nên câu trả lời đúng là "không thuộc sản phẩm nào" — phải nói ra, không bỏ trống.
    L.append("**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  ")
    L.append(f"**Ngày báo cáo:** {tk.today_utc()}  ")
    L.append(f"**Kỳ dữ liệu:** {since} → {until}  ")
    L.append(f"**Nguồn:** {', '.join(sources)}  ")
    L.append(f"**Số tín hiệu quan sát được:** {len(mrows)} (trong đó {noise_n} dòng bị đánh nhiễu, "
             f"giữ lại làm mẫu số)  ")
    L.append(f"**Chưa phân loại được (nhóm Khác):** {n_other}/{n_valid}"
             f"{f' ({n_other / n_valid * 100:.1f}%)' if n_valid else ''} — số của chính lượt chạy "
             f"này, không phải số đo cũ  ")
    L.append(f"**Bộ luật chủ đề:** phiên bản {tk.taxonomy_version()}  ")
    L.append("**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn "
             "tay người)  ")
    L.append(f"**Yêu cầu bởi:** {meta.get('requested_by') or '(lịch chạy tự động)'}  ")
    if meta.get("include_probe"):
        L.append(f"**⚠ Bảng này CÓ dòng truy vấn từ khoá** ({meta.get('probe_rows', 0)} dòng, bật "
                 f"bằng --include-probe): chúng nằm ở ô nguồn riêng có hậu tố `{PROBE_SUFFIX}` — "
                 f"mẫu do người chạy tự chọn, KHÔNG đọc chung với bảng mặc định  ")
    elif meta.get("probe_rows"):
        L.append(f"**Đã loại {meta['probe_rows']} dòng truy vấn từ khoá** khỏi mọi bảng (mẫu do "
                 f"người chạy tự gõ, không phải bảng do thị trường tạo ra); muốn xem thì chạy lại "
                 f"với --include-probe  ")
    for w in (meta.get("decl_warnings") or {}).get(market) or []:
        L.append(f"**⚠ Cảnh báo khai báo:** {w}  ")
    L.append("**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## Chốt")
    L.append("")
    if lead:
        L.append(f"- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: "
                 + " · ".join(f"**{labels.get(t, t)}**" for t in lead))
    if conv and conv[0][1] >= 2:
        L.append(f"- Hội tụ đa nguồn cao nhất: **{labels.get(conv[0][0], conv[0][0])}** "
                 f"— {conv[0][1]} nguồn độc lập, tổng {conv[0][3]} dòng ({', '.join(conv[0][2])})")
    if pause:
        L.append(f"- ⚠ **{len(pause)} tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** "
                 f"(tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng")
    else:
        L.append("- Không thấy tín hiệu nào thuộc nhóm nên hoãn lịch truyền thông trong kỳ")
    # Cảnh báo ĐỘ PHỦ của bộ luật: dòng "ba nhóm dẫn đầu" ở trên đã BỎ nhóm OTHER, nên nếu OTHER
    # đang chiếm phần lớn thì ba nhóm đó không phải là "thị trường đang bận chuyện gì" — chúng chỉ
    # là phần mà bộ luật hiện tại tình cờ nhận ra. Đo được: kéo 487 bài về một ngành chưa có nhóm
    # trong bộ luật (thanh toán/ví điện tử, 21/08/2026) thì 80% rơi vào OTHER và không nhóm nào
    # trong ba nhóm dẫn đầu nhắc tới ngành đó. Phải nói thẳng con số này ra, không để người đọc
    # tưởng bảng đã phủ hết.
    n_valid = sum(1 for r in mrows if str(r.get("is_noise")) != "1")
    n_other = sum(1 for r in mrows
                  if str(r.get("is_noise")) != "1" and r.get("topic_primary") == "OTHER")
    if n_valid and n_other / n_valid >= 0.40:
        L.append(f"- ⚠ **{n_other}/{n_valid} tín hiệu ({n_other / n_valid * 100:.0f}%) chưa phân "
                 f"loại được** — dòng \"ba nhóm dẫn đầu\" ở trên đã bỏ nhóm này, nên nó chỉ nói "
                 f"phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành "
                 f"mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào "
                 f"`config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ "
                 f"(bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.")
    L.append("")

    L.append("## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn")
    L.append("")
    L.append("> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. "
             "Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.")
    L.append("")
    hdr = "| Nhóm chủ đề | " + " | ".join(sources) + " |"
    L.append(hdr)
    L.append("|---" * (len(sources) + 1) + "|")
    order = [t for t, _ in tot.most_common()]
    for t in order:
        cells = []
        for s in sources:
            c = shares.get((market, s), collections.Counter())
            cells.append(pct(c.get(t, 0), sum(c.values())))
        L.append(f"| {labels.get(t, t)} | " + " | ".join(cells) + " |")
    L.append("| **Tổng mục quan sát** | "
             + " | ".join(str(sum(shares.get((market, s), collections.Counter()).values()))
                          for s in sources) + " |")
    L.append("")
    if LANG_SCOPED & set(sources):
        L.append("> ⚠ Nguồn `wikipedia` cắt theo **NGÔN NGỮ, không theo NƯỚC** — số của nó là số của "
                 "một cộng đồng ngôn ngữ, có thể trải nhiều quốc gia. Đừng đọc như số của thị trường này.")
        L.append("")

    L.append("## 2. Mục nổi nhất theo từng nguồn")
    L.append("")
    for s in sources:
        items = top_items(mrows, market, s, None, top)
        if not items:
            continue
        L.append(f"### {s}")
        L.append("")
        L.append("| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |")
        L.append("|---|---|---|---|---|")
        for i, r in enumerate(items, 1):
            vol = f"{r.get('volume_value','')} {r.get('volume_type','')}".strip()
            ctx = (r.get("context_text") or "").replace("|", "/")[:90]
            item = (r.get("item_raw") or "").replace("|", "/")[:60]
            L.append(f"| {i} | {item} | {labels.get(r['topic_primary'], r['topic_primary'])} "
                     f"| {vol if vol.strip() not in ('none','') else '—'} | {ctx} |")
        L.append("")

    L.append("## 3. Hội tụ đa nguồn (tầng chủ đề)")
    L.append("")
    L.append("> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao "
             "giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.")
    L.append("")
    L.append("> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục "
             "của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — "
             "nếu không thì \"bốn nguồn cùng đẩy\" có thể chỉ là bảy dòng, trong đó một dòng là "
             "một bài hỏi đáp hằng tuần của cộng đồng.")
    L.append("")
    L.append("| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |")
    L.append("|---|---|---|---|")
    for t, n, srcs, nrows in conv[:12]:
        L.append(f"| {labels.get(t, t)} | {n} | {nrows} | {', '.join(srcs)} |")
    L.append("")

    if pause:
        L.append("## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông")
        L.append("")
        L.append("> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị "
                 "tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.")
        L.append("")
        L.append("| Nguồn | Mục | Ngữ cảnh |")
        L.append("|---|---|---|")
        for r in pause[:15]:
            L.append(f"| {r['source']} | {(r.get('item_raw') or '')[:50].replace('|','/')} "
                     f"| {(r.get('context_text') or '')[:100].replace('|','/')} |")
        L.append("")

    L.append("## 5. Ghi chú phương pháp")
    L.append("")
    L.append("- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); "
             "**không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.")
    L.append("- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** "
             "(tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.")
    L.append("- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) "
             "được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; "
             "cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).")
    L.append("- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; "
             "hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.")
    L.append("- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không "
             "kết luận tác động tới bất kỳ chỉ số kinh doanh nào.")
    L.append("")
    return "\n".join(L)


def global_report(rows: list[dict], markets: list[str], since: str, until: str, labels: dict,
                  meta: dict | None = None) -> str:
    meta = meta or {}
    L = [f"# Xu hướng thị trường — tổng hợp {len(markets)} thị trường ({since} → {until})", ""]
    # Mỗi trường một dòng: cổng `scripts/report_lint.py` tìm trường theo đầu dòng, gộp hai trường
    # vào một dòng bằng dấu · thì nó không thấy trường thứ hai.
    # Repo quản lý một danh mục sản phẩm: mọi báo cáo phải tự nói nó thuộc sản phẩm nào,
    # vì file bị copy ra khỏi thư mục là mất thông tin vị trí. Bảng xu hướng đo XÃ HỘI của
    # thị trường nên câu trả lời đúng là "không thuộc sản phẩm nào" — phải nói ra, không bỏ trống.
    L.append("**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  ")
    L.append(f"**Ngày báo cáo:** {tk.today_utc()}  ")
    L.append(f"**Kỳ dữ liệu:** {since} → {until}  ")
    L.append(f"**Nguồn:** {', '.join(sorted({source_view(r) for r in rows}))}  ")
    L.append(f"**Bộ luật chủ đề:** phiên bản {tk.taxonomy_version()}  ")
    L.append("**Phân tích bởi:** scripts/market_trends_build.py (tự động)  ")
    L.append(f"**Yêu cầu bởi:** {meta.get('requested_by') or '(lịch chạy tự động)'}  ")
    L.append("**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào")
    if meta.get("probe_rows"):
        L.append("")
        L.append(f"> {'HIỆN' if meta.get('include_probe') else 'ĐÃ LOẠI'} {meta['probe_rows']} dòng "
                 f"truy vấn từ khoá — mẫu do người chạy tự gõ, không phải bảng do thị trường tạo ra"
                 f"{'; chúng nằm ở ô nguồn riêng có hậu tố `' + PROBE_SUFFIX + '`' if meta.get('include_probe') else ''}.")
    L.append("")
    L.append("> Đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào. Tỷ trọng tính riêng theo "
             "từng nguồn rồi lấy tổng số mục theo chủ đề để xếp hạng — con số dưới đây là **số mục quan "
             "sát được**, không phải số người.")
    L.append("")
    L.append("## Nhóm chủ đề dẫn đầu theo thị trường")
    L.append("")
    L.append("| Thị trường | Tổng tín hiệu | Chưa phân loại | Top 1 | Top 2 | Top 3 | Cờ hoãn lịch |")
    L.append("|---|---|---|---|---|---|---|")
    for m in markets:
        mrows = [r for r in rows if r["market"] == m and str(r.get("is_noise")) != "1"]
        if not mrows:
            continue
        c = collections.Counter(r["topic_primary"] for r in mrows if r["topic_primary"] != "OTHER")
        t3 = c.most_common(3)
        pause = sum(1 for r in mrows if str(r.get("pause_signal")) == "1")
        n_other, n_valid = other_share(mrows)
        oth = f"{n_other}/{n_valid} ({n_other / n_valid * 100:.0f}%)" if n_valid else "—"
        cells = [f"{labels.get(t, t)} ({n})" for t, n in t3] + ["—"] * (3 - len(t3))
        L.append(f"| {m} | {len(mrows)} | {oth} | " + " | ".join(cells) + f" | {pause or '—'} |")
    L.append("")
    L.append("## Độ phủ nguồn theo thị trường")
    L.append("")
    srcs = sorted({source_view(r) for r in rows})
    L.append("| Thị trường | " + " | ".join(srcs) + " |")
    L.append("|---" * (len(srcs) + 1) + "|")
    for m in markets:
        cells = []
        for s in srcs:
            n = sum(1 for r in rows if r["market"] == m and source_view(r) == s)
            cells.append(str(n) if n else "—")
        L.append(f"| {m} | " + " | ".join(cells) + " |")
    L.append("")
    L.append("> Ô trống nghĩa là **nguồn đó không phát hành cho thị trường này** hoặc **lần kéo gần nhất "
             "chưa phủ tới** — hai thứ khác nhau, xem manifest của từng nguồn trong "
             "`Raw Data/Market Trends/<nguồn>/` để biết là cái nào.")
    L.append("")
    return "\n".join(L)


# ------------------------------------------------------------------ main


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Gộp mọi nguồn xu hướng thành bảng + báo cáo xu hướng thị trường.")
    ap.add_argument("--markets", help="Danh sách mã thị trường (mặc định: mọi thị trường có dữ liệu)")
    ap.add_argument("--days", type=int, default=7, help="Cửa sổ lùi tính từ hôm nay (mặc định 7)")
    ap.add_argument("--date", help="Chỉ lấy đúng một ngày YYYY-MM-DD")
    ap.add_argument("--since", help="Ngày đầu cửa sổ (YYYY-MM-DD) — để dựng lại ĐÚNG một kỳ cũ")
    ap.add_argument("--until", help="Ngày cuối cửa sổ (YYYY-MM-DD), đi cùng --since")
    ap.add_argument("--top", type=int, default=10, help="Số mục nổi nhất in cho mỗi nguồn")
    ap.add_argument("--include-probe", action="store_true",
                    help="Hiện cả dòng do TRUY VẤN TỪ KHOÁ sinh ra, thành ô nguồn RIÊNG (hậu tố "
                         f"{PROBE_SUFFIX}). Mặc định: loại — đó là mẫu do người chạy tự gõ nên nó "
                         "thổi tỷ trọng của đúng chủ đề mình vừa hỏi.")
    ap.add_argument("--requested-by", default=os.environ.get("MARKET_TRENDS_REQUESTED_BY", ""),
                    help="Điền trường 'Yêu cầu bởi' của báo cáo, dạng [Vị trí] - [Tên]. Lịch chạy "
                         "tự động đặt biến môi trường MARKET_TRENDS_REQUESTED_BY.")
    ap.add_argument("--no-report", action="store_true", help="Chỉ dựng bảng, không viết báo cáo .md")
    args = ap.parse_args()

    if args.date:
        since = until = args.date
    elif args.since or args.until:
        if not (args.since and args.until):
            print("⚠ --since và --until phải đi cùng nhau.")
            return 2
        since, until = args.since, args.until
        if since > until:
            print(f"⚠ --since ({since}) sau --until ({until}).")
            return 2
    else:
        until = tk.today_utc()
        since = (datetime.now(timezone.utc) - timedelta(days=args.days - 1)).strftime("%Y-%m-%d")

    raw = (load_market_trends(since, until)
           + [r for r in load_legacy_google_trends()
              if in_window(r.get("date_utc", ""), since, until)]
           + [r for r in load_legacy_x_trends()
              if in_window(r.get("date_utc", ""), since, until)])
    print(f"Nạp {len(raw)} dòng trong cửa sổ {since} → {until} (lọc ngay lúc đọc, không nạp cả kho)")

    rows, n_probe = annotate_provenance(raw, include_probe=args.include_probe)
    if n_probe:
        print(f"{'Giữ' if args.include_probe else 'Loại'} {n_probe} dòng do TRUY VẤN TỪ KHOÁ sinh ra"
              f"{' → ô nguồn riêng ' + PROBE_SUFFIX if args.include_probe else ' — thêm --include-probe nếu muốn xem'}")
    if not rows:
        print("⚠ Không có dòng nào trong cửa sổ — coi là LỖI. Kiểm lại lịch chạy các puller.")
        return 1

    rows = dedupe(rows)
    rows = classify_rows(rows)
    rows = enrich_topics(rows)

    have = sorted({r["market"] for r in rows if r["market"] and r["market"] != "WORLD"})
    if args.markets:
        asked = [m.strip().upper() for m in args.markets.split(",") if m.strip()]
        markets = [m for m in asked if m in have]
        # Mã được yêu cầu mà không có dữ liệu: PHẢI nói ra, và tách 2 ca khác nhau hẳn —
        # "mã không tồn tại trong registry" (gõ sai / chưa khai) vs "mã có thật nhưng kỳ này
        # chưa kéo được gì". Bỏ qua im lặng là trái nguyên tắc "0 dòng là LỖI" của bộ công cụ.
        missing = [m for m in asked if m not in have]
        if missing:
            unknown, no_data = [], []
            for m in missing:
                try:
                    tk.registry.market(m)
                    no_data.append(m)
                except Exception:  # noqa: BLE001
                    unknown.append(m)
            if unknown:
                print(f"  ⚠ Mã thị trường KHÔNG có trong config/markets.json: {', '.join(unknown)} "
                      f"— gõ sai, hoặc chưa khai thị trường đó.")
            if no_data:
                print(f"  ⚠ Thị trường có khai nhưng KHÔNG có dữ liệu trong cửa sổ này: "
                      f"{', '.join(no_data)} — chạy các puller cho thị trường đó trước.")
        # Thiếu thị trường được yêu cầu = LƯỢT CHẠY LỖI, kể cả khi các thị trường khác vẫn ra bảng:
        # lịch chạy tự động chỉ đọc mã thoát, nên trả 0 ở đây là mất im lặng cả một thị trường.
        fail_missing = bool(missing)
        if not markets:
            print("  ⚠ Không còn thị trường nào để dựng bảng. Coi đây là LỖI, không phải "
                  "'thị trường không có tin'.")
            return 1
    else:
        markets = have
        fail_missing = False
    labels = topic_labels()
    # Cảnh báo khai báo phải đi THEO BÁO CÁO, không chỉ hiện trên màn hình của người kéo dữ liệu:
    # người đọc báo cáo ba tháng sau mới là người dễ tin sai nhất. Một thị trường nói ngôn ngữ mà
    # bộ luật chưa phủ sẽ có `OTHER` rất cao — đó là THIẾU TỪ KHOÁ, không phải "thị trường không
    # quan tâm gì", và câu đó phải nằm ngay cạnh cái bảng.
    decl = {m: tk.declaration_warnings([m]) for m in markets}
    for m, ws in decl.items():
        for w in ws:
            print(f"  ⚠ [{m}] {w}")
    meta = {"requested_by": (args.requested_by or "").strip(),
            "probe_rows": n_probe, "include_probe": bool(args.include_probe),
            "decl_warnings": decl}

    AUDITED.mkdir(parents=True, exist_ok=True)
    tag = args.date.replace("-", "") if args.date else f"{since.replace('-','')}_{until.replace('-','')}"
    # Lượt chạy có --markets chỉ chứa MỘT PHẦN thị trường → ghi ra file riêng. Bản trước ghi đè bảng
    # toàn cảnh bằng dữ liệu của phạm vi hẹp, nên hai người chạy hai phạm vi là đè lên nhau.
    if args.markets:
        tag = f"{tag}__{'-'.join(markets)}"
        rows = [r for r in rows if r["market"] in set(markets)]

    p_sig = AUDITED / f"signals_classified_{tag}.csv"
    with p_sig.open("w", encoding="utf-8-sig", newline="") as fh:
        # `probe` + `source_view` là hai cột DẪN XUẤT: đọc bảng ba tháng sau vẫn tách được
        # dòng do truy vấn từ khoá sinh ra khỏi bảng mặc định của nguồn.
        w = csv.DictWriter(fh, fieldnames=tk.CLASSIFIED_COLS + ["topic_source",
                           "topic_inherit_evidence", "probe", "source_view"],
                           extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"→ {p_sig}  ({len(rows)} dòng đã gán nhãn)")

    shares = topic_share(rows)
    p_share = AUDITED / f"topic_share_{tag}.csv"
    with p_share.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["market", "source", "topic", "topic_label_vi", "n_items",
                    "n_source_total", "share_pct"])
        for (m, s), c in sorted(shares.items()):
            tot = sum(c.values())
            for t, n in c.most_common():
                w.writerow([m, s, t, labels.get(t, t), n, tot,
                            f"{n / tot * 100:.2f}" if tot else ""])
    print(f"→ {p_share}")

    # phân bố chủ đề in ra màn hình để soi nhanh
    print("\nNhóm chủ đề dẫn đầu theo thị trường:")
    for m in markets:
        c = collections.Counter(r["topic_primary"] for r in rows
                                if r["market"] == m and str(r.get("is_noise")) != "1"
                                and r["topic_primary"] != "OTHER")
        top3 = " · ".join(f"{labels.get(t, t)}={n}" for t, n in c.most_common(3))
        print(f"  {m:<5} {top3}")

    if args.no_report:
        return 1 if fail_missing else 0

    now = datetime.now(timezone.utc)
    yy, mm = now.strftime("%Y"), now.strftime("%m")
    written = []
    thin = []
    for m in markets:
        n_valid = sum(1 for r in rows if r["market"] == m and str(r.get("is_noise")) != "1")
        if n_valid < MIN_ROWS_FOR_REPORT:
            thin.append(f"{m} ({n_valid} dòng)")
            continue
        body = market_report(m, rows, since, until, args.top, labels, meta)
        if not body:
            continue
        d = REPORTS / m.lower() / yy / mm
        d.mkdir(parents=True, exist_ok=True)
        p = d / f"{m.lower()}_research_all_{now.strftime('%Y%m%d')}_market-trends_{tag}.md"
        p.write_text(body, encoding="utf-8")
        written.append(p)

    if thin:
        print(f"  ⓘ KHÔNG dựng báo cáo riêng cho {', '.join(thin)} — dưới ngưỡng "
              f"{MIN_ROWS_FOR_REPORT} tín hiệu thì một trang báo cáo trông y như trang dựng trên "
              f"vài nghìn dòng. Các thị trường này vẫn có mặt trong bản tổng hợp (kèm số tuyệt đối).")

    d = REPORTS / "global" / yy / mm
    d.mkdir(parents=True, exist_ok=True)
    p = d / f"global_research_all_{now.strftime('%Y%m%d')}_market-trends_{tag}.md"
    p.write_text(global_report(rows, markets, since, until, labels, meta), encoding="utf-8")
    written.append(p)

    print(f"\n→ {len(written)} báo cáo (kỳ {since} → {until}, bộ luật {tk.taxonomy_version()}):")
    for p in written:
        # in đường dẫn gọn khi nằm trong repo, nhưng KHÔNG được chết khi thư mục ra ngoài
        # repo — chạy thử trên bản sao dữ liệu ở nơi khác là cách kiểm bộ luật mà không
        # đụng dữ liệu thật.
        try:
            shown = p.relative_to(REPO)
        except ValueError:
            shown = p
        print(f"   {shown}")
    return 1 if fail_missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
