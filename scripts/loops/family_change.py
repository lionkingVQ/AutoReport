#!/usr/bin/env python3
"""Loop Framework — FAMILY 'change' (unit = MỘT thay đổi cấu hình quảng cáo trên MỘT campaign). PRODUCT-AGNOSTIC.

Trả lời câu hỏi "đổi X thì kết quả sau đó ra sao?" từ lịch sử thay đổi thật, theo từng sản phẩm:
  field_type = <loại>_<hướng>: budget_up/down · tcpa_up/down · creative_add/remove/swap/new_ad · geo_add/remove · lang_add/remove
Family lo: schema ledger, dựng unit, gom nhóm để nén (distill), phiếu gợi ý (apply), và AUDIT verifier (nhiễu nền bằng
ngày giả). KHÔNG chứa tiêu chí chấm (verifier riêng) và KHÔNG ghi gì lên Google Ads — việc đổi là của người
(đường ghi duy nhất của repo: scripts/google_ads_update.py, theo duyệt Leader MKT).
"""
import json
import statistics
from collections import defaultdict

UNIT_COLS = [
    "unit_id", "source", "account", "campaign_id", "campaign", "market", "platform", "language",
    "field_type", "change_type", "direction", "ts", "date", "date_end", "n_steps", "user", "old_value", "new_value", "ratio", "text",
    "status", "confounders", "minor_noise", "pre_days", "post_days", "pre_cost", "post_cost", "pre_conv", "post_conv",
    "cpa_pre", "cpa_post", "cpa_delta", "conv_pd_delta", "spend_pd_delta",
    "ctrl_n", "ctrl_scope", "noise_cpa", "noise_vol", "ctrl_cpa_delta", "ctrl_conv_pd_delta", "net_cpa_delta", "net_conv_pd_delta", "has_control",
    "composite", "tier", "clickbait", "theme", "features", "period", "cycle", "distilled",
]
LEDGER_COLS = UNIT_COLS

_LABEL = {"budget": "ngân sách ngày", "tcpa": "CPA mục tiêu", "creative": "creative", "geo": "quốc gia", "lang": "ngôn ngữ",
          "bid": "bid từ khoá", "defbid": "bid mặc định nhóm", "cpagoal": "CPA goal nhóm",
          "kwadd": "thêm từ khoá", "negadd": "thêm từ khoá phủ định"}


def _fmt(v):
    return f"{int(v):,}".replace(",", ".") if v not in (None, "") else "?"


def _usd(v):
    try:
        return f"${float(v):.2f}"
    except (TypeError, ValueError):
        return "?"


def _describe(u):
    t, d = u["change_type"], u["direction"]
    if t in ("bid", "defbid", "cpagoal") or (t == "budget" and str(u.get("source", "")).startswith("asa")):   # nguồn ASA tính bằng USD
        arrow = "tăng" if d == "up" else "giảm"
        extra = f" · {u['n_steps']} từ khoá" if t == "bid" and u.get("n_steps") else ""
        return f"{_LABEL[t]} {arrow} {_usd(u['old_value'])}→{_usd(u['new_value'])} (x{u['ratio']}){extra}"
    if t in ("kwadd", "negadd"):
        return f"{_LABEL[t]}: {u['new_value']} (một đợt)"
    if t in ("budget", "tcpa"):
        arrow = "tăng" if d == "up" else "giảm"
        return f"{_LABEL[t]} {arrow} {_fmt(u['old_value'])}→{_fmt(u['new_value'])} ₫ (x{u['ratio']})"
    if t == "creative":
        a = u.get("assets") or {}
        add = ",".join(f"{k}×{v}" for k, v in (a.get("add") or {}).items())
        dele = ",".join(f"{k}×{v}" for k, v in (a.get("del") or {}).items())
        return f"creative {d}: +[{add}] -[{dele}]"
    return f"{_LABEL.get(t, t)} {d} ({u['new_value']})"


def build_units(raw):
    out = []
    for r in raw:
        u = dict(r)
        u["field_type"] = f"{u['change_type']}_{u['direction']}"
        u["language"] = ""
        u["text"] = _describe(u)
        # id ổn định giữa các lần chạy: cùng tài khoản + campaign + thời điểm + loại → cùng unit (giữ cờ distilled)
        u["unit_id"] = f"{u['source']}:{u['account']}:{u['campaign_id'] or u['campaign']}:{u['ts']}:{u['field_type']}"
        feat = {"old": u.get("old_value"), "new": u.get("new_value"), "ratio": u.get("ratio"),
                "src": u.get("src"), "assets": u.get("assets")}
        u["features"] = {k: v for k, v in feat.items() if v not in (None, "", {})}
        u["theme"] = ""
        out.append(u)
    return out


def is_evidence(row):
    """Chỉ unit đã chấm bậc (WIN/MID/CUT) mới là BẰNG CHỨNG tính vào ngưỡng nén."""
    return row.get("tier") in ("WIN", "MID", "CUT")


def analysis_segments(rows):
    seg = defaultdict(list)
    for r in rows:
        if r.get("tier") in ("WIN", "MID", "CUT"):
            seg[f"{r['market']}|{r['field_type']}"].append({
                "date": r["date"], "campaign": r["campaign"], "text": r["text"], "tier": r["tier"],
                "net_cpa_delta": r["net_cpa_delta"], "net_conv_pd_delta": r["net_conv_pd_delta"],
                "cpa_pre": r["cpa_pre"], "cpa_post": r["cpa_post"], "ctrl_n": r["ctrl_n"]})
    return seg


def _f(x):
    try:
        return None if x in ("", None) else float(x)
    except Exception:
        return None


def _stat(rows):
    sc = [r for r in rows if r["tier"] in ("WIN", "MID", "CUT")]
    n = len(sc)
    w = sum(1 for r in sc if r["tier"] == "WIN")
    c = sum(1 for r in sc if r["tier"] == "CUT")
    med = lambda k: (statistics.median([_f(r[k]) for r in sc if _f(r[k]) is not None])
                     if any(_f(r[k]) is not None for r in sc) else None)
    return n, w, c, med("net_cpa_delta"), med("net_conv_pd_delta")


def apply_worksheet(rows, context_id, playbook_rel, market=None, language=None, top=15):
    """Phiếu gợi ý theo loại thay đổi — KHÔNG phải lệnh đổi. Người quyết rồi tự áp trên nền tảng."""
    L = [f"# Phiếu gợi ý — {context_id}", "",
         "> Từ lịch sử thay đổi THẬT của sản phẩm này (đã bóc đối chứng). **Tương quan có hướng, không phải nhân quả** — "
         "người chỉnh thường chỉnh SAU khi CPA xấu đi nên hồi quy về trung bình có thể giả làm 'thắng'. "
         "Chỉ đọc dòng có đủ mẫu; mẫu mỏng = chưa kết luận. Loop không ghi gì lên nền tảng.", ""]
    scoped = [r for r in rows if (not market or r["market"] == market)]
    by_type = defaultdict(list)
    for r in scoped:
        by_type[r["field_type"]].append(r)
    L += ["| Loại thay đổi | n chấm | WIN | CUT | CPA ròng (trung vị) | Lượng ròng (trung vị) | Đọc |", "|---|---:|---:|---:|---:|---:|---|"]
    ngrp = 0
    for ft, rs in sorted(by_type.items(), key=lambda x: -len([r for r in x[1] if r["tier"] in ("WIN", "MID", "CUT")])):
        n, w, c, mc, mv = _stat(rs)
        if n == 0:
            continue
        ngrp += 1
        read = "mẫu mỏng (<8), chưa kết luận" if n < 8 else (
            "nghiêng WIN" if w / n >= 0.5 and (mc or 0) < 0 else ("nghiêng CUT" if c / n >= 0.5 else "lẫn lộn"))
        L.append(f"| {ft} | {n} | {w} | {c} | {('%+.1f%%' % (mc*100)) if mc is not None else 'n/a'} | "
                 f"{('%+.1f%%' % (mv*100)) if mv is not None else 'n/a'} | {read} |")
    ncut = sum(1 for r in scoped if r["tier"] == "CUT")
    L += ["", f"## {top} thay đổi CUT gần nhất (đã chấm, không bị nhiễu chồng)", "",
          "| Ngày | Campaign | Thay đổi | CPA trước→sau | CPA ròng | Lượng ròng |", "|---|---|---|---:|---:|---:|"]
    for r in sorted([r for r in scoped if r["tier"] == "CUT"], key=lambda x: x["date"], reverse=True)[:top]:
        L.append(f"| {r['date']} | {r['campaign']} | {r['text']} | {r['cpa_pre']}→{r['cpa_post']} | "
                 f"{('%+.0f%%' % (_f(r['net_cpa_delta'])*100))} | {('%+.0f%%' % (_f(r['net_conv_pd_delta'])*100))} |")
    L += ["", f"Quy tắc rút ra → ghi vào playbook `{playbook_rel}` (qua distill), mỗi quy tắc kèm n, loại, hướng, mẫu số và ngày đo."]
    return "\n".join(L), ncut, ngrp


def _pct(part, whole):
    return round(100 * part / whole, 1) if whole else None


def audit(context_id, rows, ver, ad, paths, project):
    """Audit VERIFIER (không soi từng unit): độ phủ · nhiễu nền (placebo) · nhiễu chồng · gold set · chỗ chưa đóng được."""
    out = [f"# Verifier Health — {context_id} (verifier {ver.VERSION}, {ver.APPROVED_BY})", ""]
    tiers = defaultdict(int)
    for r in rows:
        tiers[r["tier"]] += 1
    scored = [r for r in rows if r["tier"] in ("WIN", "MID", "CUT")]
    out.append("## 1. Độ phủ — bao nhiêu thay đổi chấm được")
    out.append(f"- Tổng unit: {len(rows)} · " + " · ".join(f"{k} {v}" for k, v in sorted(tiers.items(), key=lambda x: -x[1])))
    by_status = defaultdict(int)
    for r in rows:
        by_status[r["status"]] += 1
    out.append("- Trạng thái đo: " + " · ".join(f"{k} {v}" for k, v in sorted(by_status.items(), key=lambda x: -x[1])))
    ok = [r for r in rows if r["status"] == "OK"]
    out.append(f"- Đủ mẫu & không chồng: {len(ok)} → có đối chứng {len(scored)} ({_pct(len(scored), len(ok))}%) — "
               "phần còn lại là `NO_CONTROL` (có số thô, không xếp bậc).")
    conf = [r for r in rows if r["tier"] == "CONFOUNDED"]
    out.append(f"- Bị thay đổi khác CHỒNG khung (loại khỏi chấm): {len(conf)} ({_pct(len(conf), len(rows))}% unit) — "
               "đây là phần dễ bị quy oan nhất, cố ý không chấm.")

    out.append("\n## 2. Nhiễu nền — ngày GIẢ (không có thay đổi nào quanh đó), CÙNG phương pháp")
    try:
        ph = ad.placebo_units(project)
        for u in ph:                               # ngày giả chấm bằng ĐÚNG ngưỡng đang dùng cho thay đổi thật
            u["noise_cpa"] = rows[0].get("noise_cpa") if rows else None
            u["noise_vol"] = rows[0].get("noise_vol") if rows else None
        ph = ver.score(ph)
    except Exception as e:  # noqa: BLE001
        ph = []
        out.append(f"- Không dựng được ngày giả: {e}")
    phs = [r for r in ph if r["tier"] in ("WIN", "MID", "CUT")]
    if phs:
        pw, pc = sum(1 for r in phs if r["tier"] == "WIN"), sum(1 for r in phs if r["tier"] == "CUT")
        rw, rc = sum(1 for r in scored if r["tier"] == "WIN"), sum(1 for r in scored if r["tier"] == "CUT")
        out.append(f"- Ngày giả chấm được: {len(phs)} · WIN {_pct(pw, len(phs))}% · CUT {_pct(pc, len(phs))}% "
                   f"(đây là mức 'thắng/thua' do NHIỄU thuần).")
        out.append(f"- Thay đổi thật chấm được: {len(scored)} · WIN {_pct(rw, len(scored))}% · CUT {_pct(rc, len(scored))}%.")
        MIN_REAL, MIN_PLACEBO = 20, 30
        if len(phs) < MIN_PLACEBO:
            out.append(f"- ⚠️ Ngày giả mới {len(phs)} (< {MIN_PLACEBO}) → nhiễu nền CHƯA đo được; ngưỡng đang là sàn cứng, "
                       "không phải ngưỡng theo độ ồn của sản phẩm.")
        if len(scored) < MIN_REAL:
            out.append(f"- ⚠️ Thay đổi thật chấm được mới {len(scored)} (< {MIN_REAL}) → chưa đủ để so với nhiễu. "
                       "Mọi bậc chỉ để xem, KHÔNG rút quy tắc/playbook.")
        else:
            lift_w = (rw / len(scored) - pw / len(phs)) * 100
            lift_c = (rc / len(scored) - pc / len(phs)) * 100
            out.append(f"- Vượt nhiễu: WIN {lift_w:+.1f} điểm % · CUT {lift_c:+.1f} điểm %. "
                       + ("⚠️ Ngưỡng hiện chưa tách được tín hiệu khỏi nhiễu (chênh < 5 điểm) — đừng rút quy tắc từ bậc."
                          if max(abs(lift_w), abs(lift_c)) < 5 else
                          "Có chênh ≥ 5 điểm ở ít nhất một đầu — vẫn cần đủ mẫu TỪNG loại thay đổi trước khi thành quy tắc."))
        out.append("\n| Loại | n thật | WIN thật % | CUT thật % |")
        out.append("|---|---:|---:|---:|")
        bt = defaultdict(list)
        for r in scored:
            bt[r["field_type"]].append(r)
        for ft, rs in sorted(bt.items(), key=lambda x: -len(x[1])):
            out.append(f"| {ft} | {len(rs)} | {_pct(sum(1 for r in rs if r['tier']=='WIN'), len(rs))} | "
                       f"{_pct(sum(1 for r in rs if r['tier']=='CUT'), len(rs))} |")
    else:
        out.append("- Chưa đủ ngày giả đạt gate → chưa đo được nhiễu nền (dữ liệu quá mỏng).")

    out.append("\n## 3. Thiên lệch chọn thời điểm (KHÔNG đo được bằng ngày giả)")
    out.append("- Người chỉnh ngân sách/CPA mục tiêu thường SAU khi thấy CPA xấu đi → CPA sau chỉnh tự tốt lên (hồi quy về trung bình). "
               "Đối chứng cùng thị trường bóc được cú sốc CHUNG, không bóc được lựa chọn riêng campaign. "
               "→ mọi 'WIN' của budget/tcpa là giả thuyết, không phải bằng chứng nhân quả.")

    out.append("\n## 4. Gold set (người chấm tay)")
    if paths["gold"].exists():
        gold = json.loads(paths["gold"].read_text(encoding="utf-8"))
        idx = {r["unit_id"]: r["tier"] for r in rows}
        ok = miss = 0
        for g in gold:
            got = idx.get(g["unit_id"])
            if got is None:
                out.append(f"- (không thấy) {g['unit_id']}")
                continue
            hit = got == g["expect"]
            ok += hit
            miss += (not hit)
            out.append(f"- {'✅' if hit else '⚠️'} kỳ vọng {g['expect']} / verifier {got} | {g['unit_id']}")
        out.append(f"→ Khớp {ok}/{ok + miss}.")
    else:
        out.append("- Chưa có gold_set.json — nên có người chấm tay ≥ 20 thay đổi (định dạng: [{\"unit_id\":..., \"expect\":\"WIN|MID|CUT\"}]).")

    out.append("\n## 5. Calibration thật — đóng bằng `measure` sau khi người ÁP một gợi ý của playbook "
               "(so thay đổi đã áp với kết quả playbook dự đoán). Chưa có lượt áp nào → chưa đóng được.")
    return "\n".join(out)
