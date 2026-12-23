import pathlib, re
p = pathlib.Path(__file__).resolve().parent / "build_promise_table.py"
s = p.read_text(encoding="utf-8")

# 1. FRESH: drop 'adds?' (users spell 'ads' as 'adds')
s = s.replace(r"(updat\w+|adds?|added|releas\w+) (new )?(pages|pictures|pics|images|designs|drawings|books|content)? ?(daily|weekly|often|regularly|every|monthly|all the time)",
              r"(updat\w+|added|releas\w+) (new )?(pages|pictures|pics|images|designs|drawings|books|content)? ?(daily|weekly|often|regularly|every|monthly|all the time)")

# 2. BILLING confirm: tighter, with negation guards
old_bill = s[s.index('F["BILLING"] = ('): s.index('F["ARTISTS"]')]
new_bill = '''F["BILLING"] = (
    R(r"(easy|simple|smooth|painless|no problem|no hassle|quick) (to )?(cancel|refund)|cancel(l?ed)? (easily|without (any )?(problem|issue|hassle)|no problem)|"
      r"(?<!non )(?<!not )(?<!un)\\b(great|excellent|helpful|responsive|fast|friendly) (customer )?(service|support)|(free )?trial.{0,40}(cancel(l?ed)? (before|in time|easily)|no charge|wasn'?t charged|not charged)"),
    R(r"charg(ed|es|ing)|\\bbill(ed|ing)\\b|refund|cancel(l?ed|l?ing)? (but|and|my|it|the|still)|(couldn'?t|can'?t|cannot|unable to) cancel|hard to cancel|auto[- ]?renew|(surprise|unexpected|hidden) (charge|fee)|"
      r"free trial.{0,60}(charged|billed|took|cost)|(took|taking|stole) .{0,20}money|without (my )?(consent|permission|knowing)|dispute|unsubscri"), False)
'''
s = s.replace(old_bill, new_bill)

# 3. quote window centred on the match
old_win = s[s.index("def window15"): s.index("def evaluate")]
new_win = '''def window15(t, m):
    toks = t.split()
    n_pre = len(t[:m.start()].split())
    mw = max(1, len(t[m.start():m.end()].split()))
    start = max(0, n_pre - 4)
    if start + 15 < n_pre + mw:
        start = max(0, n_pre + mw - 15)
    return " ".join(toks[start:start + 15])

'''
s = s.replace(old_win, new_win)

# 4. AI polarity helper + special handling inside evaluate()
helper = '''
NEG_PRE = re.compile(r"(\\bno|\\bnot|without|zero|anti|against|never|n't use|don't use|doesn't use|does not use|avoid\\w*|free of|non)[ -]*(real |any |the |more |much |generated |generative )?$", re.I)
AI_RX = re.compile(r"\\bai\\b|\\ba\\.i\\.|artificial intelligence|\\bai[- ]generated", re.I)
AI_NEGWORDS = re.compile(r"slop|trash|suck|stupid|hate|disgust|cringe|garbage|destroy|dying|not art|ruin|steal|stolen|wish you didn'?t|stop|don'?t like|dislike|awful|terrible|ridiculous|lazy|fake|fooled|bs\\b|why (does|is|did)|disappoint\\w*|ugh|annoying|environment|polar bear|gross|creepy|soulless|cheap|worse|uninstall\\w*|delete\\w*", re.I)
AI_POSWORDS = re.compile(r"love|like|enjoy|amazing|awesome|cool|fun|great|best|neat|impressed|helpful|useful|perfect|creative", re.I)
HUMAN_POS = re.compile(r"(real|human|actual) (artists?|people|illustrators?)|hand[- ]?drawn|made by (real )?(artists|humans|people)|\\bno ai\\b|ai[- ]free|not ai", re.I)

def ai_polarity(t, s):
    """returns (neg, pos) booleans about AI-generated art / AI feature in one review"""
    neg = pos = False
    for m in AI_RX.finditer(t):
        pre = t[max(0, m.start() - 22):m.start()]
        if NEG_PRE.search(pre):
            pos = True
        else:
            if s <= 2 or AI_NEGWORDS.search(t):
                neg = True
            elif s >= 4 and AI_POSWORDS.search(t[max(0, m.start() - 40): m.end() + 60]):
                pos = True
    if re.search(r"\\bslop\\b|stolen art|steal(s|ing)? (art|from artists)", t, re.I): neg = True
    if HUMAN_POS.search(t): pos = True
    return neg, pos
'''
s = s.replace("def text_of(r):", helper + "\ndef text_of(r):")

special = '''        elif fam in ("ARTISTS", "AI_FEATURE"):
            neg, pos = ai_polarity(t, s)
            art_pos = F["ARTISTS"][0].search(t) if fam == "ARTISTS" else None
            is_ref = neg
            is_conf = ((pos and not neg) or (bool(art_pos) and s >= 4 and not neg)) if fam == "ARTISTS" else (pos and not neg and s >= 3)
            m_r = (AI_RX.search(t) or re.search(r"slop|stolen art", t, re.I)) if is_ref else None
            m_c = (HUMAN_POS.search(t) or art_pos or AI_RX.search(t)) if is_conf else None
        elif fam == "NOADS_CLAIM":
            m_r = NOADS_CLAIM_RX.search(t); m_c = None
            is_ref, is_conf = bool(m_r), False
'''
s = s.replace("        elif fam == \"PRICE\":", special + "        elif fam == \"PRICE\":", 1)

# 5. NOADS_CLAIM family + rows
s = s.replace('F["PRICE"] = (None, None, True)', 'NOADS_CLAIM_RX = R(r"(advertis\\w+|says|said|claims?|promis\\w+|supposed(ly)?|labell?ed|listed|marketed|stated|states)\\b.{0,30}(no ads|ad[- ]?free|without ads|no adds|free of ads|no commercials)")\nF["NOADS_CLAIM"] = (None, None, False)\nF["PRICE"] = (None, None, True)', 1)
rows_add = '''
for _a in ("HappyColor", "ZenColor", "PaintByNumber", "ColorPop", "Colorfy"):
    add(_a, "ADCLAIM", "NOADS_CLAIM", "Người dùng kể quảng cáo/trang app hứa 'không có ads' rồi vẫn thấy ads (lời kể T3, chưa kiểm ở nguồn quảng cáo)", "reviews (user-reported claim)", "(không có trích nguồn trực tiếp; xem Ad Library)")
'''
s = s.replace("# ---- load reviews + coded flags", rows_add + "\n# ---- load reviews + coded flags", 1)
# promise_tier for ADCLAIM = T3
s = s.replace('"promise_read_date": "2026-10-17", "promise_tier": "T1",', '"promise_read_date": "2026-10-17", "promise_tier": ("T3" if fam == "NOADS_CLAIM" else "T1"),')
p.write_text(s, encoding="utf-8")
print("patched OK")
