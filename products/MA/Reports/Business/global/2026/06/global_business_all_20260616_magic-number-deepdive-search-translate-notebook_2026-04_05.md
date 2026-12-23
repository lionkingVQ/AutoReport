# Business — Deep-dive Magic Number: Tra cứu / Dịch / Sổ tay (GA4 BigQuery, cấp user)

> **Report Date:** 16/06/2026
> **Period:** Cohort cài đặt 17/04–10/05/2026 (app iOS+Android), n = 69.854 user. Retention W4 = active ngày 28–34.
> **Nguồn dữ liệu:** GA4 → BigQuery `handy-platform-656.analytics_151427231.events_*` (truy vấn trực tiếp).
> **Phân tích bởi:** Performance / Growth · **Yêu cầu bởi:** Growth/Performance - SanDK
> **Phương pháp:** Đo trên cohort lúc cài đặt (tránh survivorship). **Khử confounder bằng phân tầng theo số ngày active tuần đầu** — vì số ngày active là biến chi phối (xem report magic-number-findings cùng ngày). Chiều sâu sub-behavior đo trong nhóm active 2–3 ngày (baseline W4 ~24,8%) để giữ tần suất gần như cố định.

---

## 0. Tóm tắt 4 dòng

1. **Tra cứu** là hành vi tính năng có đòn bẩy retention **độc lập mạnh nhất** — đúng ở mọi mức tần suất. Tra ≥5 lượt tuần đầu nâng W4 thêm +6 đến +27 điểm % so với người tra ít, *trong cùng nhóm số ngày active*.
2. Trong tra cứu, **cách NHẬP quyết định**: viết tay (+18,9đ%), camera (+15,0đ%), giọng nói (+7,2đ%), rồi kanji/bộ thủ. Ngữ pháp gần như vô tác dụng.
3. **Dịch**: chủ yếu ăn theo tần suất, đòn bẩy độc lập **yếu và không nhất quán**.
4. **Sổ tay**: lưu từ chỉ có tín hiệu dương **nhỏ/nhiễu**; mở màn ôn sổ tay & flashcard **tương quan ÂM** sau khi cố định tần suất. Vòng "học sổ tay" hiện KHÔNG phải đòn bẩy retention như kỳ vọng.

---

## 1. Tra cứu (Dictionary) — đòn bẩy độc lập mạnh nhất

**1.1. Tác động độc lập (phân tầng theo số ngày active), retention W4, tra ≥5 lượt tuần đầu vs <5:**

| Số ngày active tuần đầu | Tra ≥5 lượt | Tra <5 lượt | Lift độc lập |
|---|---|---|---|
| 1 ngày | 13,5% | 7,6% | **+5,9đ%** |
| 2 ngày | 27,8% | 18,1% | **+9,7đ%** |
| 3 ngày | 40,2% | 28,5% | **+11,7đ%** |
| ≥4 ngày | 64,3% | 37,5% | **+26,8đ%** |

→ Khác hẳn login/quiz (mất tác dụng khi khử confounder), **tra cứu sâu giữ tín hiệu dương ở mọi nhóm**, và càng active càng cộng hưởng mạnh. Đây là hành vi lõi tạo giá trị thật. *(🟢 Verified.)*

**1.2. Chiều sâu — loại/cách tra cứu nào gắn với giữ chân? (nhóm active 2–3 ngày, baseline W4 ~24,8%):**

| Cách/loại tra cứu | Số user (trong nhóm) | W4 có dùng | W4 không dùng | Lift |
|---|---|---|---|---|
| **Viết tay (handwriting)** | 1.862 | 41,2% | 22,3% | **+18,9đ%** |
| **Camera (chụp dịch/tra)** | 316 | 38,9% | 23,9% | **+15,0đ%** |
| **Giọng nói (voice)** | 500 | 31,2% | 24,0% | +7,2đ% |
| Kanji (xem chi tiết hán tự) | 4.710 | 29,1% | 22,6% | +6,6đ% |
| Bộ thủ (radical) | 1.486 | 28,2% | 23,8% | +4,4đ% |
| Ví dụ (example) | 2.057 | 26,8% | 23,8% | +3,0đ% |
| Ngữ pháp (grammar) | 1.446 | 24,3% | 24,1% | +0,2đ% (≈0) |
| Nhật–Nhật (JaJa) | 1.383 | 19,7% | 24,5% | −4,8đ% |
| Audio (nghe phát âm) | 1.973 | 19,8% | 24,7% | −4,9đ% |

**Diễn giải (hành vi học, không bias):** ba cách nhập "gặp tiếng Nhật ngoài đời rồi tra" — **viết tay, chụp camera, nói** — gắn với retention cao nhất. Đây là tín hiệu người học **có nhu cầu thực tế** (thấy chữ kanji lạ → viết tay tra; thấy biển/văn bản → chụp), khác với gõ text thông thường. Kanji/bộ thủ (học mặt chữ sâu) cũng dương. Ngữ pháp trung tính; JaJa và nghe-audio thiên về nhóm retain thấp hơn trong cùng tần suất.

---

## 2. Dịch (Translate) — chủ yếu ăn theo tần suất

Tác động độc lập của dịch ≥5 lần tuần đầu (W4), phân tầng số ngày active:

| Số ngày active | Dịch ≥5 | Dịch <5 | Lift độc lập |
|---|---|---|---|
| 1 ngày | 11,0% | 7,9% | +3,1đ% |
| 2 ngày | 21,2% | 20,1% | +1,1đ% (≈0) |
| 3 ngày | 38,3% | 32,6% | +5,7đ% |
| ≥4 ngày | 54,6% | 55,3% | −0,7đ% (≈0) |

→ Không nhất quán, phần lớn ≈0. Tương quan dương ở số liệu thô (W4 32,6% vs 17,0%) **gần như biến mất** khi cố định số ngày active. **Dịch không phải đòn bẩy retention độc lập** — nó là tiện ích tra-nhanh, dùng xong rời đi. *(🟢 Verified — sửa lại suy đoán "dịch còn tín hiệu" ở report trước.)*

---

## 3. Sổ tay (Notebook) — lưu yếu/nhiễu, ôn & flashcard âm

**3.1. Lưu từ (save ≥2) — tác động độc lập theo nhóm active (W4):**

| Số ngày active | Lưu ≥2 | Lưu <2 | Lift |
|---|---|---|---|
| 1 ngày | 11,6% | 8,0% | +3,6đ% |
| 2 ngày | 22,3% | 20,1% | +2,2đ% |
| 3 ngày | 26,1% | 33,2% | −7,1đ% (n nhỏ, nhiễu) |
| ≥4 ngày | 61,9% | 54,8% | +7,1đ% |

**3.2. Mở màn ôn sổ tay (NotebookDetailScr) — ÂM ở mọi nhóm:**

| Số ngày active | Có ôn | Không ôn | Lift |
|---|---|---|---|
| 1 ngày | 7,2% | 8,0% | −0,8đ% |
| 2 ngày | 13,6% | 20,6% | **−7,0đ%** |
| 3 ngày | 21,3% | 34,1% | **−12,8đ%** |
| ≥4 ngày | 48,7% | 55,9% | −7,2đ% |

**3.3. Flashcard (nhóm active 2–3 ngày):** W4 18,0% vs 24,7% → **−6,7đ%**.

**Diễn giải:** kỳ vọng "lưu từ → ôn tập → quay lại" **không thấy trong data**. Lưu từ chỉ cho tín hiệu dương nhỏ và nhiễu (subgroup 180–443 user). Việc mở màn ôn sổ tay và flashcard thậm chí gắn với retention *thấp hơn* trong cùng tần suất — có thể vì: (a) event mở màn ≠ ôn tập hiệu quả; (b) nhóm "học chăm sớm" dễ burn-out; (c) UX vòng ôn chưa tạo được thói quen. **Cần điều tra UX vòng ôn sổ tay trước khi đầu tư đẩy mạnh.** *(🟡 Likely — hiệu ứng âm nhất quán nhưng là quan sát, subgroup vừa.)*

---

## 4. Tổng hợp xếp hạng đòn bẩy (sau khử confounder)

| Hành vi | Đòn bẩy retention độc lập | Độ tin |
|---|---|---|
| Tra cứu sâu (≥5 lượt) | **Mạnh, nhất quán mọi nhóm** | 🟢 |
| Nhập viết tay / camera khi tra | **Mạnh nhất** (+15…+19đ%) | 🟢 |
| Tra kanji / bộ thủ | Dương vừa | 🟢 |
| Dịch | Yếu/≈0 | 🟢 |
| Lưu sổ tay | Dương nhỏ, nhiễu | 🟡 |
| Ôn sổ tay / flashcard | **Âm** | 🟡 |
| Ngữ pháp / audio / JaJa | ≈0 hoặc âm | 🟡 |

---

## 5. The Evil — phản biện

1. **Vẫn là tương quan, không phải nhân quả.** Viết tay/camera có thể chỉ *đánh dấu* người học nghiêm túc sẵn, không *tạo* retention. Ép user viết tay chưa chắc nâng giữ chân. Cần A/B: nhóm được onboarding giới thiệu viết tay/camera vs không.
2. **Phân tầng chưa hoàn hảo:** "active 2–3 ngày" vẫn còn dải; tra cứu sâu một phần trùng với "session dài". Bước chắc chắn: hồi quy logistic full per-user (script `analyze_magic_number.py` đã sẵn) ra odds ratio + p cho từng sub-behavior.
3. **Subgroup nhỏ cho hành vi hiếm:** camera n=316, voice n=500 → khoảng tin cậy rộng; lift lớn nhưng cần lặp cohort khác để xác nhận.
4. **Kết quả "ôn sổ tay âm" dễ bị hiểu sai:** event `NotebookDetailScr_Show` là *mở màn*, không đo chất lượng ôn. Đừng kết luận "ôn tập có hại"; chỉ kết luận "mở màn ôn hiện không gắn với giữ chân".
5. **Chỉ 1 cohort, 1 mùa (4–5/2026), app-only.** Lặp khi tích thêm lịch sử BigQuery (data daily chỉ từ 17/04/2026).

---

## 6. Action đề xuất

1. **Đưa viết tay / camera / giọng nói lên sớm trong onboarding tra cứu** — đây là tín hiệu "người học thật" mạnh nhất. A/B test: nhắc/gợi ý 3 cách nhập này trong vài lần tra đầu → đo lift số-ngày-active và W4.
2. **Giữ tra cứu là lõi**: tối ưu để user tra được ≥5 lượt có giá trị trong tuần đầu (gợi ý từ liên quan, kết quả nhanh, không chặn paywall sớm ở tra cứu).
3. **Tạm hạ ưu tiên** đẩy mạnh dịch và vòng ôn sổ tay/flashcard như đòn bẩy retention — data chưa ủng hộ. Trước khi đầu tư sổ tay, **điều tra UX vòng ôn** (vì sao mở ôn lại gắn retention thấp).
4. **Bước phân tích chốt nhân quả:** export full per-user (`magic_number_bigquery.sql`) → logistic regression ra odds ratio + p cho handwriting/camera/kanji/dict-depth, khẳng định ngưỡng.

---

## 7. Ghi nhận Knowledge Base (đề xuất)

- **insights/global:** Tra cứu sâu (≥5 lượt tuần đầu) là đòn bẩy retention độc lập mạnh nhất (giữ tín hiệu sau khử confounder, +6…+27đ% W4). *(🟢 Verified.)*
- **insights/global:** Cách nhập viết tay (+18,9đ%), camera (+15,0đ%), giọng nói (+7,2đ%) gắn retention cao nhất trong tra cứu — tín hiệu "người học có nhu cầu thực tế". *(🟢 Verified, subgroup nhỏ cho camera/voice.)*
- **insights/global:** Dịch ≈ proxy tần suất (đòn bẩy độc lập yếu). Lưu sổ tay dương nhỏ/nhiễu; mở ôn sổ tay & flashcard tương quan âm sau khử confounder. *(🟢/🟡.)*
- Liên kết: report `...magic-number-findings_2026-04_05.md` (magic number chính = số ngày active tuần đầu).
