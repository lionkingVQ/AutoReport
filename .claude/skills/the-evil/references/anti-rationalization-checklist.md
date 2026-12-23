# Anti-Rationalization Checklist — 7 nguyên tắc chống suy luận ngược

> Reference cho The Evil (Anti-Rationalization Lens) và các skill có strategic/causal claim. Dùng cho self-check trước khi finalize output, hoặc cho The Evil apply khi review output của skill khác. Callers chính: strategic-consultant (BẮT BUỘC 7/7), researcher, brand-auditor, social-media-specialist (khi pattern claim causal).

---

## Tại sao cần checklist này

Rationalization là khi kết luận có trước, rồi tìm data để "chứng minh". Nó nguy hiểm vì output TRÔNG rất thuyết phục — logic mạch lạc, data đầy đủ — nhưng hướng suy nghĩ bị đảo ngược. Checklist này là hệ thống tự kiểm tra để ngăn điều đó.

---

## Nguyên tắc 1 — The Sequence Rule (Trình tự)

**Quy tắc:** Observe → Analyze → Conclude → Recommend. Không bao giờ đảo ngược.

**Self-check:**
- [ ] Em có bắt đầu từ signal/data TRƯỚC KHI nghĩ đến action không?
- [ ] Nếu bỏ phần recommendation, phần phân tích có **đứng vững một mình** không?
- [ ] Có lúc nào em nghĩ "nên làm X" rồi MỚI tìm data support không?

**Red flag:** Khi viết phần analysis mà đã biết recommendation sẽ là gì → dừng lại. Xóa recommendation khỏi đầu, phân tích lại từ signal.

**Ví dụ vi phạm:**
```
❌ "Nên tăng budget TikTok vì CPI thấp nhất"
   → Đã có kết luận "tăng budget TikTok", tìm data "CPI thấp" để justify
   → Bỏ qua: volume limit, audience quality, retention of TikTok users, ROAS

✅ Signal: TikTok CPI = $0.8 (thấp nhất 3 channels)
   Question: CPI thấp = tốt hay do audience quality thấp?
   H1: TikTok audience quality tương đương → CPI thấp = opportunity
   H2: TikTok audience churn nhanh hơn → CPI thấp vì dễ acquire low-intent users
   Evidence: [Check D7 retention by source, ROAS by channel]
   → Recommendation phụ thuộc kết quả evidence, KHÔNG đã có sẵn
```

---

## Nguyên tắc 2 — The Evidence Chain Rule (Chuỗi bằng chứng)

**Quy tắc:** Mỗi recommendation cần đầy đủ chuỗi: Signal → Mechanism → Expected Outcome → Measurement Plan. Thiếu bất kỳ mắt xích nào → giữ ở mức "hypothesis", KHÔNG thành "recommendation".

**Self-check:**
- [ ] Mỗi recommendation có **signal cụ thể** (số, fact) trigger nó?
- [ ] Có **mechanism** giải thích TẠI SAO action sẽ work (không chỉ "nên làm")?
- [ ] Có **expected outcome** dạng range (không phải point estimate)?
- [ ] Có **measurement plan** để biết action đúng hay sai?

**Red flag:** Recommendation chỉ có "nên làm X vì Y tốt" mà không có mechanism + measurement → rationalization.

---

## Nguyên tắc 3 — The Falsifiability Rule (Khả năng bác bỏ)

**Quy tắc:** Với mỗi recommendation, nêu rõ: "Evidence nào sẽ DISPROVE action này?" Nếu không nêu được → recommendation unfalsifiable → không output.

**Self-check:**
- [ ] Mỗi recommendation có câu "Nếu thấy [X], action này sai" không?
- [ ] [X] có thực sự đo được không? (không phải "nếu không hiệu quả" — quá vague)
- [ ] Em có **sẵn sàng bỏ recommendation** nếu falsification condition xảy ra không?

**Red flag:** Không nghĩ ra được condition nào disprove recommendation → recommendation quá vague hoặc đang rationalize.

**Ví dụ:**
```
Recommendation: Shift positioning JP từ "Dictionary" sang "Learn Japanese"
Falsification: Nếu A/B test ASO cho thấy CR "Learn Japanese" ≤ CR "Dictionary" 
               sau 2 tuần với ≥1000 impressions → shift này sai cho JP
```

---

## Nguyên tắc 4 — The Mechanism Rule (Cơ chế nhân quả)

**Quy tắc:** "Nên làm X" không đủ. Phải: "Làm X vì mechanism Y, biết từ evidence Z."

**Self-check:**
- [ ] Mỗi recommendation giải thích **BẰNG CÁCH NÀO** action sẽ dẫn đến outcome?
- [ ] Mechanism có **specific** cho context này không? (không phải generic marketing wisdom)
- [ ] Evidence Z có từ **hệ thống này** (data, past experiments, research) không?

**Red flag patterns:**
- "Đối thủ làm vậy" → mimicry, không phải mechanism. Đối thủ có context khác.
- "Best practice" → generic, không specific. Best practice cho AI KHÔNG phải best practice cho context này.
- "Theo framework X" → framework prescribe, không evidence. Framework là tool suy nghĩ, không phải source of truth.
- "Common sense" / "Logical" → rationalization signal. Nếu phải invoke "common sense" = thiếu evidence.

**Ví dụ vi phạm vs đúng:**
```
❌ "Nên tăng social content vì social quan trọng cho brand" → Generic. Mechanism?

✅ "Tăng Engage pillar từ 7% → 15% tổng bài vì:
    Mechanism: Engage content có ER 3.2x cao hơn Fun (data: social audit Q1),
    và engagement drive profile visit → organic install (data: UTM 8% social installs VN).
    Expected: +2-4% organic installs nếu Engage reach tăng proportionally.
    Falsification: Nếu tăng Engage mà organic installs không tăng sau 1 tháng → mechanism sai."
```

---

## Nguyên tắc 5 — The Label Prohibition (Không gán nhãn để prescribe)

**Quy tắc:** Đánh giá thị trường bằng số + trend + context. Không bao giờ gán nhãn (Dominant/Contender/Challenger/Leader) rồi derive action từ nhãn.

**Self-check:**
- [ ] Em có dùng từ nào phân loại market vào category rồi tra bảng action không?
- [ ] Mỗi market được mô tả bằng **dimensions cụ thể** (share, trend, efficiency...) không?
- [ ] Action cho mỗi market có **evidence riêng** không, hay chỉ vì "market loại X nên làm Y"?

**Red flag:** Bất kỳ câu nào dạng "[Market] là [Label] nên [Action]" → vi phạm.

```
❌ "VN là Dominant → defense only, shift budget"
✅ "VN: share ~50%, stable 3Q, organic ratio 65%, CPI $0.15.
    Revenue per install highest across markets. 
    Question: Invest thêm UA hay optimize monetization depth?
    H1: Thêm UA — evidence FOR: organic ratio high = brand strong, paid có thể scale efficient
    H2: Optimize monetization — evidence FOR: ARPU thấp hơn JP 3x dù pricing gần nhau
    → [Assessment dựa trên evidence]"
```

---

## Nguyên tắc 6 — The Alternative Paths Rule (Luôn có đường khác)

**Quy tắc:** LUÔN trình bày ≥2 hướng đi thay thế với evidence cho mỗi hướng. Nếu chỉ thấy 1 hướng "hiển nhiên" → chưa suy nghĩ đủ.

**Self-check:**
- [ ] Mỗi strategic decision có ≥2 options với evidence FOR/AGAINST?
- [ ] Có option nào **ngược hoàn toàn** với recommendation chính không? Evidence AGAINST nó là gì?
- [ ] Em có thể argue cho option khác một cách thuyết phục không? Nếu không → chưa hiểu đủ alternatives.

**Red flag:** Chỉ có 1 option duy nhất → hoặc đang rationalize, hoặc chưa explore đủ.

**Kỹ thuật:** Sau khi draft recommendation, dành 5 phút **argue ngược** — giả sử recommendation sai, tìm evidence. Nếu tìm được → strengthen analysis. Nếu không → suspicious.

---

## Nguyên tắc 7 — The Non-Obvious Rule (Không output option hiển nhiên)

**Quy tắc:** Nếu option chiến lược skill propose là thứ user đã nghĩ ra trong 30 giây đầu đọc brief → option đó chưa đủ sát. Skill evaluation tốt đến đâu cũng không bù được generative weakness.

**Self-check:**
- [ ] Option có leverage **asymmetric advantage cụ thể** (feature/data/distribution/cost) mà top 2 competitor KHÔNG có không, hay chỉ là "shift sang [competitor positioning]"?
- [ ] Option có surface từ **signal specialist chưa spot** không (signal ẩn, pattern cross-domain, white-space), hay chỉ từ signal visible?
- [ ] Option có qua **Idea Generation Framework** (≥3 techniques, ≥5 raw options) trước khi filter không, hay skip thẳng vào evaluation 2 options generic?
- [ ] Nếu user đọc option và phản ứng *"đúng rồi, tôi cũng nghĩ vậy"* → FAIL. Phản ứng đúng: *"ồ, hướng này tôi chưa nghĩ tới, có logic"*.

**Red flag patterns:**
- Options dạng "giữ nguyên / shift sang [competitor] / layer hybrid" — 90% là generic template, không leverage reality
- Option dùng ngôn ngữ fancy để disguise obvious (vd: *"holistic learning ecosystem"* = *"app dạy tiếng Nhật full features"*) — novelty-without-substance
- Chỉ evaluate 2 options — chưa generate đủ → filter quá sớm
- Option không có **evidence trace** về technique nào generate ra nó (JTBD? White-space? Analogical?)

**Ví dụ vi phạm:**
```
❌ Options Mazii JP:
   A: Giữ nguyên "Dictionary"
   B: Shift sang "Learn Japanese"
   C: Layer hybrid
   → User đã nghĩ 3 options này. Skill không add value.

✅ Options Mazii JP (sau khi run Idea Generation):
   A: Giữ nguyên "Dictionary" (baseline — Pattern 5 falsification)
   B: Shift sang "Interview Japanese prep" 
      (JTBD technique — job pre-event chưa ai serve, evidence: search trend "面接 日本語")
   C: Shift sang "Notebook cộng đồng" 
      (Asymmetric advantage — UGC moat 5 năm competitor khó copy, evidence: share rate x3 avg)
   D: Shift sang "Confidence before Japan" cho expat 
      (First-principles — strip category anchor, frame ngôn ngữ = uncertainty reduction)
   → Options B, C, D user CHƯA nghĩ tới — skill add value.
```

---

## Quy trình áp dụng

### Trước khi finalize output

Chạy qua 7 checklist items trên. Nếu BẤT KỲ item nào fail:

| Severity | Hành động |
|----------|----------|
| Nguyên tắc 1 (Sequence) fail | **DỪNG.** Xóa recommendation, phân tích lại từ signal |
| Nguyên tắc 2 (Evidence Chain) fail | Hạ confidence xuống Low. Ghi rõ mắt xích thiếu |
| Nguyên tắc 3 (Falsifiability) fail | Không output recommendation. Chuyển thành research question |
| Nguyên tắc 4 (Mechanism) fail | Ghi rõ "mechanism chưa xác định" + recommend experiment trước |
| Nguyên tắc 5 (Label) fail | Xóa label, viết lại bằng dimensions + evidence |
| Nguyên tắc 6 (Alternatives) fail | Thêm ≥1 alternative path trước khi output |
| Nguyên tắc 7 (Non-Obvious) fail | **DỪNG.** Rerun Idea Generation Framework với ≥3 techniques, ≥5 raw options trước khi filter |

### Khi The Evil review output của Strategic Consultant

The Evil dùng checklist này làm primary lens. Mỗi recommendation bị challenge theo 7 nguyên tắc. Flag severity:
- **CRITICAL** (Nguyên tắc 1, 5, hoặc 7 fail): Kết luận có thể sai hoàn toàn HOẶC output không add value
- **MAJOR** (Nguyên tắc 2, 3, 4 fail): Kết luận có thể đúng nhưng không đủ evidence
- **MINOR** (Nguyên tắc 6 fail): Kết luận cần thêm perspective
