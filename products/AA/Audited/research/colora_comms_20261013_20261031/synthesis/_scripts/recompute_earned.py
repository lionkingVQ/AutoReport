#!/usr/bin/env python3
"""Kênh earned (báo chí + cộng đồng + bên thứ ba) — TÍNH LẠI mọi số phái sinh từ dữ liệu thô trên đĩa.

Chạy:  PROJECT_CODE=AA python -I -X utf8 synthesis/_scripts/recompute_earned.py   (PYTHONIOENCODING=utf-8)
Đọc:   earned/*.csv|json (agent thu thập), earned/verify/* (agent kiểm chứng), scratchpad media earned_verify (info.json, sitemap, atom),
       gtm_us_coloring_20261017/store (nền 17/10), earned/verify/fb_reels_*.csv ...
Ghi:   synthesis/_scripts/recompute_earned_output.json  (build_digest_earned.py đọc file này; không số nào trong digest/section gõ tay nếu có ở đây).
Không gọi mạng, không đọc thư mục sản phẩm khác (chỉ products/AA)."""
from __future__ import annotations

import collections
import csv
import datetime as dt
import json
import re
import statistics
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
SYN = HERE.parent
RES = SYN.parent                       # products/AA/Audited/research/colora_comms_20261013_20261031
AA = RES.parents[2]                    # products/AA
E = RES / "earned"
V = E / "verify"
SCR = AA / "scratchpad" / "colora-comms-20261103" / "media"
BASE_STORE = AA / "Audited" / "research" / "gtm_us_coloring_20261017" / "store"

UTC = dt.timezone.utc
WIN_START = dt.datetime(2026, 10, 13, 0, 0, 0, tzinfo=UTC)
WIN_END = dt.datetime(2026, 10, 31, 23, 59, 59, tzinfo=UTC)


def P(s: str) -> dt.datetime:
    s = s.strip()
    if len(s) == 10:
        s += "T00:00:00Z"
    s = s.replace("Z", "+00:00")
    d = dt.datetime.fromisoformat(s)
    return d if d.tzinfo else d.replace(tzinfo=UTC)


def hms(delta: dt.timedelta) -> str:
    sec = int(delta.total_seconds())
    d, r = divmod(sec, 86400)
    h, r = divmod(r, 3600)
    m, s = divmod(r, 60)
    return f"{d}d{h:02d}h{m:02d}m{s:02d}s"


def rd(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def pct(a: float, b: float, nd: int = 1) -> float:
    return round(100.0 * a / b, nd)


out: dict = {}

# ───────────────────────────── 1. Mục của agent thu thập + kết quả kiểm chứng
items = rd(E / "items.csv")
out["collector"] = {
    "n_items": len(items),
    "n_in_window": sum(1 for r in items if r["in_window"].lower() == "true"),
    "n_anchor": sum(1 for r in items if r["in_window"].lower() != "true"),
    "mentions_colora_in_window": dict(collections.Counter(r["mentions_colora"] for r in items if r["in_window"].lower() == "true")),
    "tiers_in_window": dict(collections.Counter(r["tier"] for r in items if r["in_window"].lower() == "true")),
}
vs = json.loads((V / "verify_summary_0411.json").read_text(encoding="utf-8"))
verd = collections.Counter(v.split(" ")[0] for v in vs["item_verdicts"].values())
out["verification"] = {
    "n_items_checked": len(vs["item_verdicts"]),
    "confirmed": verd.get("confirmed", 0),
    "corrected": verd.get("corrected", 0),
    "refuted": verd.get("refuted", 0),
    "unverifiable": verd.get("unverifiable", 0),
    "corrected_ids": [k for k, v in vs["item_verdicts"].items() if v.startswith("corrected")],
    "tier_upgraded_to_T1_ids": [k for k, v in vs["item_verdicts"].items() if re.search(r"T2->T1", v)],
    "missed_in_window": len(vs["missed_items_in_window"]),
    "missed_in_window_ids": [m["id"] for m in vs["missed_items_in_window"]],
}

# ───────────────────────────── 2. Reddit — liệt kê KHÔNG dùng từ khoá (Arctic Shift, lọc chữ phía client)
fs = rd(V / "arctic_fullscan_0411.csv")
agg: dict = collections.OrderedDict()
for r in fs:
    key = f"r/{r['subreddit']}|{r['kind']}"
    a = agg.setdefault(key, {"days_listed": 0, "days_ok": 0, "days_partial": 0, "items": 0, "first_day": r["day"], "last_day": r["day"], "partial_days": []})
    a["days_listed"] += 1
    a["items"] += int(r["items_listed"])
    a["last_day"] = r["day"]
    if r["status"] == "ok":
        a["days_ok"] += 1
    else:
        a["days_partial"] += 1
        a["partial_days"].append({"day": r["day"], "items_before_error": int(r["items_listed"]), "status": r["status"]})
for k, a in agg.items():
    a["avg_items_per_day"] = round(a["items"] / a["days_listed"], 1)
out["reddit_listing"] = agg
fs_hits = rd(V / "arctic_fullscan_hits_0411.csv")
out["reddit_listing_hits"] = {
    "n_hits": len(fs_hits),
    "n_app_word": sum(1 for r in fs_hits if r["app_word"] == "True"),
    "app_word_hit": [{"id": r["id"], "date_utc": r["date_utc"], "kind": r["kind"], "sub": r["subreddit"]} for r in fs_hits if r["app_word"] == "True"],
    "didi_only_hits": [{"id": r["id"], "date_utc": r["date_utc"], "kind": r["kind"], "sub": r["subreddit"]} for r in fs_hits if r["app_word"] != "True"],
}
gaps = rd(V / "arctic_gaps_nolist_0411.csv")
out["reddit_gap_fill_listing"] = [
    {"sub": r["subreddit"], "after": r["after"], "before": r["before"], "status": r["status"], "posts_listed": int(r["posts_listed"]), "word_hits": int(r["word_hits"])}
    for r in gaps
]
sw1 = rd(V / "arctic_sweep_status.csv")
sw2 = rd(V / "arctic_sweep2_status.csv")
col_arctic = rd(E / "reddit_arctic_status.csv")
out["reddit_keyword_sweeps"] = {
    "collector_arctic_cmds": len(col_arctic),
    "collector_arctic_returned": sum(1 for r in col_arctic if r["returned"] != ""),
    "collector_arctic_timeout": sum(1 for r in col_arctic if r["returned"] == ""),
    "verifier_sweep1_cmds": len(sw1),
    "verifier_sweep1_ok": sum(1 for r in sw1 if r["status"] == "ok"),
    "verifier_sweep1_timeout": sum(1 for r in sw1 if r["status"].startswith("HTTP 422")),
    "verifier_sweep2_cmds": len(sw2),
    "verifier_sweep2_ok": sum(1 for r in sw2 if r["status"] == "ok"),
    "verifier_sweep2_timeout": sum(1 for r in sw2 if r["status"].startswith("HTTP 422")),
    "sweep1_subreddits": sorted({r["subreddit"] for r in sw1}),
}

# ───────────────────────────── 3. Reddit — bình luận nêu tên Colora (tìm thấy) + mẫu nhắc Didi Plums
am = rd(E / "reddit_colora_app_mentions.csv")
pre = [r for r in am if r["in_window"] != "True"]
inw = [r for r in am if r["in_window"] == "True"]
pre_dates = sorted(P(r["date_utc"]) for r in pre)
span_days = (P("2026-10-12T23:59:59Z") - P("2026-04-22T00:00:00Z")).total_seconds() / 86400
out["reddit_app_mentions"] = {
    "n_total": len(am),
    "n_pre_window": len(pre),
    "n_in_window": len(inw),
    "pre_dates": [d.strftime("%Y-%m-%d") for d in pre_dates],
    "in_window_dates": [r["date_utc"] for r in inw],
    "pre_span_days_22Apr_to_12Oct": round(span_days, 1),
    "pre_rate_per_30d": round(len(pre) * 30 / span_days, 2),
    "in_window_rate_per_30d": round(len(inw) * 30 / 19, 2),
    "gaps_days_between_pre_mentions": [round((b - a).total_seconds() / 86400, 1) for a, b in zip(pre_dates, pre_dates[1:])],
    "gap_days_last_pre_to_in_window": round((P(inw[0]["date_utc"]) - pre_dates[-1]).total_seconds() / 86400, 1),
}
dm = rd(E / "reddit_didi_mentions.csv")
launch = P("2026-03-18T00:00:00Z")
after = [r for r in dm if P(r["date_utc"]) >= launch]
out["reddit_didi_sample"] = {
    "n_total": len(dm),
    "n_comments": sum(1 for r in dm if r["kind"] == "comment"),
    "n_posts": sum(1 for r in dm if r["kind"] == "post"),
    "date_min": min(r["date_utc"] for r in dm),
    "date_max": max(r["date_utc"] for r in dm),
    "n_flag_palette_generator": sum(1 for r in dm if r["mentions_palette_generator"] == "True"),
    "n_text_has_palette_word": sum(1 for r in dm if "palette" in r["text"].lower()),
    "n_link_colors_didiplums": sum(1 for r in dm if "colors.didiplums" in (r["text"] + r["link"]).lower()),
    "n_name_colora": sum(1 for r in dm if re.search(r"\bcolora\b", r["text"], flags=re.I)),
    "n_in_window_in_sample": sum(1 for r in dm if r["in_window"] == "True"),
    "n_after_ios_launch_2026_03_18": len(after),
    "n_after_launch_name_colora": sum(1 for r in after if re.search(r"\bcolora\b", r["text"], flags=re.I)),
    "n_after_launch_flag_palette": sum(1 for r in after if r["mentions_palette_generator"] == "True"),
    "n_after_launch_link_colors": sum(1 for r in after if "colors.didiplums" in (r["text"] + r["link"]).lower()),
    "n_after_launch_link_appstore": sum(1 for r in after if "apps.apple.com" in (r["text"] + r["link"]).lower()),
    "n_after_launch_palette_tool_union": len({r["link"] for r in after if r["mentions_palette_generator"] == "True"} | {r["link"] for r in after if "colors.didiplums" in (r["text"] + r["link"]).lower()}),
    "n_flag_palette_are_comments": all(r["kind"] == "comment" for r in dm if r["mentions_palette_generator"] == "True"),
    "latest_after_launch": max(r["date_utc"] for r in after),
}

# ───────────────────────────── 4. Facebook — Didi Plums (tab Reels công khai) + Colora Page
fb = rd(V / "fb_reels_didiplums.csv")
fbt = sorted(P(r["creation_time_utc"]) for r in fb)
in_w = [d for d in fbt if WIN_START <= d <= WIN_END]
colora_cap = sorted(r["creation_time_utc"] for r in fb if r["caption_has_colora_word"] == "True")
bym = collections.Counter(d.strftime("%Y-%m") for d in fbt)
win_counts = []
for k in range(1, 13):
    a = WIN_START - dt.timedelta(days=19 * k)
    b = WIN_START - dt.timedelta(days=19 * (k - 1))
    win_counts.append(sum(1 for d in fbt if a <= d < b))
out["fb_didi_reels"] = {
    "n_listed": len(fb),
    "oldest": fbt[0].strftime("%Y-%m-%dT%H:%M:%SZ"),
    "newest": fbt[-1].strftime("%Y-%m-%dT%H:%M:%SZ"),
    "n_in_window": len(in_w),
    "in_window": [d.strftime("%Y-%m-%dT%H:%M:%SZ") for d in in_w],
    "n_caption_names_colora": len(colora_cap),
    "caption_names_colora_dates": colora_cap,
    "n_caption_names_colora_in_window": sum(1 for r in fb if r["caption_has_colora_word"] == "True" and WIN_START <= P(r["creation_time_utc"]) <= WIN_END),
    "reels_after_last_colora_caption": sum(1 for d in fbt if d > P(colora_cap[-1])),
    "by_month_2026": {k: bym[k] for k in sorted(bym) if k.startswith("2026")},
    "reels_2026_jan_oct": sum(v for k, v in bym.items() if k.startswith("2026")),
    "prev_12_windows_19d_counts": win_counts,   # k=1 là cửa sổ liền trước
    "prev_12_windows_median": statistics.median(win_counts),
    "prev_12_windows_min": min(win_counts),
    "prev_12_windows_max": max(win_counts),
}
fbc = rd(V / "fb_reels_colora.csv")
fbc_t = sorted(P(r["creation_time_utc"]) for r in fbc)
out["fb_colora_reels"] = {
    "n": len(fbc),
    "dates": [d.strftime("%Y-%m-%dT%H:%M:%SZ") for d in fbc_t],
    "gap_1": hms(fbc_t[1] - fbc_t[0]),
    "gap_2": hms(fbc_t[2] - fbc_t[1]),
    "gap_1_days": round((fbc_t[1] - fbc_t[0]).total_seconds() / 86400, 2),
    "gap_2_days": round((fbc_t[2] - fbc_t[1]).total_seconds() / 86400, 2),
    "n_in_window": sum(1 for d in fbc_t if WIN_START <= d <= WIN_END),
    "all_caption_names_colora": all(r["caption_has_colora_word"] == "True" for r in fbc),
    # đọc bằng mắt từ ảnh chụp tab Reels ngày 04/11 (pw2/fb_colora_0_5073.png): thẻ theo thứ tự mới → cũ
    "views_seen_in_screenshot_0411": {"2026-10-21": 364, "2026-09-29": 272, "2026-09-24": 246},
}
fbcap = json.loads((V / "fb_didi_window_captions.json").read_text(encoding="utf-8"))
out["fb_didi_window_captions"] = {
    k: {"creation_time_utc": v["creation_time_utc"], "duration_s": round(int(v["duration_ms"]) / 1000, 1), "caption_has_colora": bool(re.search(r"colora", v["caption_full"], flags=re.I)), "has_code_DIDIPLUMS10": "DIDIPLUMS10" in v["caption_full"], "gifted": "Gifted by" in v["caption_full"]}
    for k, v in fbcap["reels"].items()
}

# ───────────────────────────── 5. TikTok (earned-v01 + đối chiếu earned-v02/v03)
info = json.loads((SCR / "earned_verify" / "tt_creator" / "tt_7696614039245344018.info.json").read_text(encoding="utf-8"))
ts = dt.datetime.fromtimestamp(info["timestamp"], UTC)
read_t = dt.datetime(2026, 11, 4, 2, 37, 0, tzinfo=UTC)   # mtime của info.json = 2026-11-04 09:37 +07
v, l, c, s, sv = info["view_count"], info["like_count"], info["comment_count"], info["repost_count"], info["save_count"]
out["tiktok_v01"] = {
    "timestamp_utc": ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
    "id_decoded_utc": dt.datetime.fromtimestamp(int(info["id"]) >> 32, UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "duration_s": info["duration"],
    "views": v, "likes": l, "comments": c, "shares": s, "saves": sv,
    "like_per_view_pct": pct(l, v, 2), "comment_per_view_pct": pct(c, v, 2), "share_per_view_pct": pct(s, v, 2), "save_per_view_pct": pct(sv, v, 2),
    "age_days_at_read_0411": round((read_t - ts).total_seconds() / 86400, 1),
    "mean_views_per_day_over_age": round(v / ((read_t - ts).total_seconds() / 86400)),
    "caption_has_no_ad_tag": not re.search(r"#ad\b|#sponsored|#paidpartnership", info["description"], flags=re.I),
    "views_0311_from_tt_yt_digest": 8493,
    "delta_views_0311_to_0411": v - 8493,
    "delta_views_pct": pct(v - 8493, 8493, 2),
}
cards = rd(V / "tiktok_discover_cards_0411.csv")
out["tiktok_discover"] = {
    "n_card_rows_on_disk": len(cards),
    "n_unique_urls": len({r["url"] for r in cards}),
    "n_in_window_cards": sum(1 for r in cards if r["in_window"] == "True"),
    "in_window_unique_urls": sorted({r["url"].split("/")[-1] for r in cards if r["in_window"] == "True"}),
    "slugs_with_data": dict(collections.Counter(r["slug"] for r in cards)),
    "n_unique_urls_with_colora_word": len({r["url"] for r in cards if r["caption_has_colora_word"] == "True"}),
    "prompt_claim_cards": 236,
}

# ───────────────────────────── 6. Bản tin Didi, Ohuhu Atom, Product Hunt Atom (đọc 04/11)
sm = (SCR / "earned_verify" / "static0411" / "beehiiv_sitemap.page").read_text(encoding="utf-8", errors="replace")
locs = re.findall(r"<url>\s*<loc>([^<]+)</loc>\s*(?:<lastmod>([^<]+)</lastmod>)?", sm)
posts = [(u, l) for u, l in locs if "/p/" in u]
bm = collections.Counter((l or "")[:7] for u, l in posts)
last_post = max(posts, key=lambda x: x[1] or "")
out["newsletter"] = {
    "n_urls": len(locs), "n_posts": len(posts),
    "posts_2026_08": bm["2026-08"], "posts_2026_09": bm["2026-09"], "posts_2026_10": bm["2026-10"],
    "last_post_lastmod": last_post[1],
    "posts_in_window": sum(1 for u, l in posts if l and "2026-10-13" <= l[:10] <= "2026-10-31"),
    "sept_dates": sorted(l for u, l in posts if (l or "").startswith("2026-09")),
    "last_post_published_utc": "2026-10-01T21:02:04Z",   # JSON-LD datePublished (earned-14)
    "days_last_post_to_window_start": round((WIN_START - P("2026-10-01T21:02:04Z")).total_seconds() / 86400, 1),
    "days_last_post_to_window_end": round((WIN_END - P("2026-10-01T21:02:04Z")).total_seconds() / 86400, 1),
    "days_last_post_to_read_0411": round((read_t - P("2026-10-01T21:02:04Z")).total_seconds() / 86400, 1),
}
atom = (SCR / "earned_verify" / "static0411" / "ohuhu_atom.page").read_text(encoding="utf-8", errors="replace")
ent = re.findall(r"<entry>.*?<published>([^<]+)</published>.*?<title[^>]*>([^<]+)</title>", atom, flags=re.S)
ent_dt = sorted(P(p) for p, t in ent)
out["ohuhu_atom"] = {
    "n_entries": len(ent),
    "newest_utc": ent_dt[-1].astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "n_in_window": sum(1 for d in ent_dt if WIN_START <= d <= WIN_END),
    "n_mention_colora_or_didi_in_feed_text": len(re.findall(r"colora|didi", atom, flags=re.I)),
    "hours_newest_before_window": round((WIN_START - ent_dt[-1]).total_seconds() / 3600, 1),
    "oldest_utc": ent_dt[0].astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
}
au = json.loads((SCR / "earned" / "reddit_didiplums_author.json").read_text(encoding="utf-8"))
out["reddit_founder_account"] = {
    "n_posts": len(au["posts"]), "n_comments": len(au["comments"]),
    "newest_post_utc": dt.datetime.fromtimestamp(max(x["created_utc"] for x in au["posts"]), UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "newest_comment_utc": dt.datetime.fromtimestamp(max(x["created_utc"] for x in au["comments"]), UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "oldest_item_utc": dt.datetime.fromtimestamp(min(x["created_utc"] for x in au["posts"] + au["comments"]), UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "n_in_window": sum(1 for x in au["posts"] + au["comments"] if WIN_START <= dt.datetime.fromtimestamp(x["created_utc"], UTC) <= WIN_END),
    "n_text_colora": sum(1 for x in au["posts"] + au["comments"] if re.search(r"\bcolora\b", json.dumps(x, ensure_ascii=False), flags=re.I)),
    "days_newest_activity_to_window_start": round((WIN_START - dt.datetime.fromtimestamp(max(x["created_utc"] for x in au["posts"] + au["comments"]), UTC)).total_seconds() / 86400, 1),
}
ph = (SCR / "earned_verify" / "static0411" / "producthunt_feed.page").read_text(encoding="utf-8", errors="replace")
ph_ent = re.findall(r"<published>([^<]+)</published>", ph)
out["producthunt_atom"] = {"n_entries": len(ph_ent), "n_word_colora": len(re.findall(r"colora(?!do)", ph, flags=re.I)),
                           "oldest": min(P(x) for x in ph_ent).strftime("%Y-%m-%d"), "newest": max(P(x) for x in ph_ent).strftime("%Y-%m-%d")}

# ───────────────────────────── 7. Máy tìm / tin tức / danh sách best apps / HN
er = rd(V / "engine_results.csv")
by = collections.OrderedDict()
for r in er:
    e = by.setdefault(r["engine"], {"rows": 0, "queries": set(), "colora_word_rows": 0})
    e["rows"] += 1
    e["queries"].add(r["query"])
    e["colora_word_rows"] += r["has_colora_word"] == "True"
doms = ["getcolora", "apps.apple.com", "didiplums", "beehiiv", "ohuhu", "vergemagazine", "facebook.com/didiplums"]
import html as _html


def _has(r, pat):
    s = _html.unescape(r["title"] + " " + r["url"] + " " + r["snippet"])
    return re.search(pat, s, flags=re.I) is not None


for k, e in by.items():
    sub = [r for r in er if r["engine"] == k]
    e["positive_control_domain_hits"] = {d: sum(1 for r in sub if d in (r["url"] + " " + r["title"]).lower()) for d in doms}
    e["rows_with_word_in_title_url_snippet"] = {
        "colora": sum(1 for r in sub if _has(r, r"(?<![a-z])colora(?![a-z])")),
        "didi_plums": sum(1 for r in sub if _has(r, r"didi\s*plum|didiplum")),
        "getcolora": sum(1 for r in sub if _has(r, r"getcolora")),
        "ohuhu": sum(1 for r in sub if _has(r, r"ohuhu")),
    }
    e["n_queries"] = len(e.pop("queries"))
out["engines"] = {"total_rows": len(er), "distinct_queries": len({r["query"] for r in er}), "by_engine": by,
                  "saashub_colora_snippet": [r["snippet"][:200] for r in er if "saashub.com/colora-alternatives" in r["url"]][:1]}
nr = rd(E / "news_rss_hits.csv")
nr_in = [r for r in nr if "2026-10-13" <= r["date_utc"][:10] <= "2026-10-31"]
gl = rd(V / "gnews_locales.csv")
out["news"] = {
    "collector_rows": len(nr), "collector_in_window_rows": len(nr_in),
    "collector_rows_naming_app_colora": sum(1 for r in nr if re.search(r"\bcolora\b", r["title"] + " " + r["desc"], flags=re.I) and r["date_utc"][:4] >= "2026"),
    "collector_queries_by_label": dict(collections.Counter(r["label"] for r in nr)),
    "verifier_gnews_locale_rows": len(gl), "verifier_gnews_locale_rows_off_topic": len(gl),
}
li = rd(E / "listicle_probe.csv")
li_in = [r for r in li if re.search(r"2026-10-(1[3-9]|2\d|3[01])", r["dates"] or "")]
out["listicles"] = {
    "n_pages": len(li), "status": dict(collections.Counter(r["status"] for r in li)),
    "n_pages_dated_in_window": len(li_in),
    "n_pages_word_hit": sum(1 for r in li if r["word_hits"] not in ("", "0")),
    "word_hit_urls": [r["url"] for r in li if r["word_hits"] not in ("", "0")],
}
ws = rd(E / "web_search_hits.csv")
out["web_search"] = {"n_urls": len({r["url"] for r in ws}), "n_rows": len(ws), "n_distinct_q": len({r["q"] for r in ws})}
hn_c = json.loads((E / "hn_window_full.json").read_text(encoding="utf-8"))["summary"]
hn_v = json.loads((V / "hn_recheck.json").read_text(encoding="utf-8"))
out["hacker_news"] = {
    "collector": {f"{q}|{t}": n for q, t, n, _, _ in hn_c},
    "collector_total_fuzzy_hits": sum(n for _, _, n, _, _ in hn_c),
    "collector_exact_word_hits": sum(x for _, _, _, _, x in hn_c),
    "verifier": {k: v["nbHits_seen"] for k, v in hn_v.items()},
    "verifier_total_fuzzy_hits": sum(v["nbHits_seen"] for v in hn_v.values()),
    "verifier_exact_word_hits": sum(len(v["exact_word_hits"]) for v in hn_v.values()),
}

# ───────────────────────────── 8. Số tại hai ngày đọc (03/11 ↔ 04/11) và đối chiếu chéo
live = json.loads((V / "live_0411.json").read_text(encoding="utf-8"))
rc = json.loads((V / "recheck_20261104.json").read_text(encoding="utf-8"))
res = json.loads((E / "result.json").read_text(encoding="utf-8"))
it = {i["id"]: i for i in res["items"]}
m8 = re.search(r"(\d[\d.,]*) lượt thích, (\d[\d.,]*) bình luận", it["earned-08"]["metrics"])
likes_0311, com_0311 = int(m8.group(1).replace(".", "")), int(m8.group(2).replace(".", ""))
likes_0411, com_0411 = int(live["pages"]["ig_ohuhuart_embed"]["likes"][0]), int(live["pages"]["ig_ohuhuart_embed"]["comments"][0])
mwm_0311 = int(re.search(r"Total Ratings (\d+)", it["earned-02"]["metrics"]).group(1))
mwm_0411 = int(rc["static"]["mwm"]["total_ratings_text"])
base_rows = rd(BASE_STORE / "app_page_signals_us_20261017.csv")
colora_row = [r for r in base_rows if r["track_id"] == "6755427681"][0]
hist = [int(x) for x in colora_row["rating_hist_5to1"].split("/")]
as_0411 = int(rc["static"]["appstore_us"]["ratingCount"])
out["two_read_dates"] = {
    "ig_ohuhuart_likes_0311": likes_0311, "ig_ohuhuart_likes_0411": likes_0411, "likes_delta": likes_0411 - likes_0311, "likes_delta_pct": pct(likes_0411 - likes_0311, likes_0311, 2),
    "ig_ohuhuart_comments_0311": com_0311, "ig_ohuhuart_comments_0411": com_0411, "comments_delta": com_0411 - com_0311,
    "mwm_total_ratings_0311": mwm_0311, "mwm_total_ratings_0411": mwm_0411, "mwm_delta": mwm_0411 - mwm_0311, "mwm_delta_pct": pct(mwm_0411 - mwm_0311, mwm_0311, 2),
    "appstore_us_ratingCount_0411": as_0411, "appstore_us_ratingCount_0311": 259,
    "appstore_us_baseline_1710_hist_sum": sum(hist), "appstore_us_baseline_hist": hist,
    "appstore_us_delta_vs_baseline": as_0411 - sum(hist), "appstore_us_delta_pct": pct(as_0411 - sum(hist), sum(hist), 1),
    "appstore_us_ratingValue_0411": rc["static"]["appstore_us"]["ratingValue"],
    "global_userRatingCount_0311_ios_channel": 509, "global_userRatingCount_25_storefronts_ios_channel": 495,
}
fe = rc["feeds"]
out["feeds_0411"] = {
    "medium_tag_items": {k: fe[k]["n_items"] for k in fe if k.startswith("medium[")},
    "medium_adult_coloring_newest": fe["medium[adult-coloring]"]["newest"],
    "substack_colora_n": fe["substack[colora]"]["n"], "substack_colora_app_coloring_n": fe["substack[colora app coloring]"]["n"],
    "substack_didi_plums": fe["substack[didi plums]"]["sample"],
    "verge_wp_didi_plums_n": fe["verge_wp_search[didi plums]"]["n"], "verge_wp_colora_n": fe["verge_wp_search[colora]"]["n"], "verge_wp_coloring_app_n": fe["verge_wp_search[coloring app]"]["n"],
    "producthunt_feed_entries": fe["producthunt_feed"]["n_entries"], "producthunt_feed_word_hits": len(fe["producthunt_feed"]["word_hits"]),
    "mastodon_social_in_window": {k: fe[k]["in_window"] for k in fe if k.startswith("mastodon[mastodon.social")},
    "mastodon_social_n": {k: fe[k]["n"] for k in fe if k.startswith("mastodon[mastodon.social")},
    "bluesky_http": sorted({fe[k]["http"] for k in fe if k.startswith("bluesky[")}),
    "mastodon_art_http": sorted({fe[k]["http"] for k in fe if k.startswith("mastodon[mastodon.art")}),
    "wayback_http": sorted({fe[k]["http"] for k in fe if k.startswith("wayback[")}),
    "tiktok_oembed_video_http": fe["tiktok_oembed"]["http"],
}
out["reddit_threads_0411"] = {
    k: {"score": int(v["score"]), "comments": int(v["comment_count"]), "thread_created": v["created"][:19] + "Z"} for k, v in live["reddit"].items()
}

# ───────────────────────────── 9. Khoảng cách thời gian
def d(a: str, b: str) -> dict:
    x = P(b) - P(a)
    return {"from": a, "to": b, "hms": hms(x), "hours": round(x.total_seconds() / 3600, 2), "days": round(x.total_seconds() / 86400, 2)}

out["deltas"] = {
    "didi_fb_unboxing_to_ohuhu_ig": d("2026-10-14T21:13:37Z", "2026-10-29T08:48:43Z"),
    "didi_fb_unboxing_to_verge": d("2026-10-14T21:13:37Z", "2026-10-29T15:03:33Z"),
    "ohuhu_ig_to_verge": d("2026-10-29T08:48:43Z", "2026-10-29T15:03:33Z"),
    "earned10_to_window_end": d("2026-10-31T14:58:32Z", "2026-10-31T23:59:59Z"),
    "earned11_to_window_end": d("2026-10-31T18:42:43Z", "2026-10-31T23:59:59Z"),
    "ohuhu_blog_last_to_window_start": d("2026-10-12T10:27:46Z", "2026-10-13T00:00:00Z"),
    "reddit_thread_to_comment_earned04": d("2026-10-18T17:57:09Z", "2026-10-18T18:11:18Z"),
    "reddit_thread_to_comment_earned03": d("2026-10-17T10:10:36Z", "2026-10-17T18:50:58Z"),
    "earned21_post_to_first_capture": d("2026-08-22T23:04:55Z", "2026-08-22T23:05:19Z"),
    "earned21_first_capture_to_second_capture": d("2026-08-22T23:05:19Z", "2026-08-24T11:05:09Z"),
    "colora_fb_last_reel_before_to_window_reel": d("2026-09-29T17:20:42Z", "2026-10-21T16:25:00Z"),
    "colora_ig_vs_fb_reel_21_10": d("2026-10-21T16:24:53Z", "2026-10-21T16:25:00Z"),
    "tiktok_v01_to_window_end": d("2026-10-14T19:53:28Z", "2026-10-31T23:59:59Z"),
}

# ───────────────────────────── 10. Kiểm tra tay các phép nhỏ khác dùng trong văn bản
out["misc"] = {
    "in_window_days_total": 19,
    "wl_window_start": WIN_START.strftime("%Y-%m-%dT%H:%M:%SZ"),
    "wl_window_end": WIN_END.strftime("%Y-%m-%dT%H:%M:%SZ"),
    "reddit_threads_listed_posts_all_subs": sum(a["items"] for k, a in agg.items() if k.endswith("|posts")),
    "reddit_listed_comments_all_subs": sum(a["items"] for k, a in agg.items() if k.endswith("|comments")),
    "reddit_listed_items_all": sum(a["items"] for a in agg.values()),
}

(HERE / "recompute_earned_output.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
