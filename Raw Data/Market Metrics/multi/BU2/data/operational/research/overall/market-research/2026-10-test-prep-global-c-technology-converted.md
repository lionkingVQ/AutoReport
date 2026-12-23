# Chủ đề C — CÔNG NGHỆ trong luyện thi & khảo thí toàn cầu (10/2023 → 10/2026)

- **Phạm vi:** GenAI tutor/coach, AI trong khảo thí (chấm tự động, sinh câu hỏi, CAT/MST, thi tại nhà, AI proctoring), gian lận bằng AI & chống gian lận, adaptive learning/knowledge tracing/AI hardware, chi phí LLM & on-device AI, dự báo 2027–2029.
- **Ngày crawl:** 2026-10-09
- **Công cụ:** Exa web search (agent-reach/mcporter) + Jina Reader đọc bài gốc.
- **Số truy vấn:** 73 truy vấn Exa (q01–q73) + ~40 lượt đọc bài gốc qua Jina (paper PNAS/World Bank/EdWorkingPaper/arXiv, blog OpenAI/Google/Anthropic/ETS/Pearson/Duolingo/Khan, báo cáo OECD/HolonIQ/Epoch AI, shareholder letter Duolingo, báo cáo tài chính Youdao...).
- **Quy ước độ tin cậy:** **Cao** = paper peer-reviewed / working paper tổ chức uy tín / thông cáo chính thức / Reuters–Bloomberg–Guardian–NYT; **TB** = báo công nghệ/ngành, blog chính thức có lợi ích thương mại, tổng hợp thứ cấp; **Thấp** = blog cá nhân, site tổng hợp, nguồn chưa đối chiếu.
- Chỉ ghi URL đã thực sự thấy trong kết quả tìm kiếm hoặc đã đọc.

---

## 1. Bản đồ công nghệ

| Công nghệ | Mức độ trưởng thành 2026 | Ai đang dẫn | Bằng chứng hiệu quả | Tác động tới test-prep | URL |
|---|---|---|---|---|---|
| GenAI tutor "Socratic" (study/learning mode) | Phổ cập miễn phí trong chatbot lớn (từ 04–08/2025) | OpenAI (Study mode), Google (Guided Learning/LearnLM), Anthropic (Learning mode), Khan (Khanmigo) | Hỗn hợp: Harvard RCT learning gain >2x; Nigeria +0.31 SD; nhưng Khanmigo RCT 2 năm chỉ +0.06–0.08 SD/năm, engagement thấp | Lớp "giải thích + hỏi gợi mở" bị hàng hoá hoá → app luyện thi không thể bán riêng tính năng "AI giải thích" | openai.com/index/chatgpt-study-mode/ ; edworkingpapers.com/sites/default/files/ai26-1551.pdf |
| Chatbot không guardrail (dùng để làm bài) | Đại trà | ChatGPT, Gemini, Doubao/Gauth | Bastani (PNAS 2025): +48% khi luyện, **−17% khi thi không AI**; MIT EEG: "cognitive debt" | Rủi ro học "giả": điểm luyện tăng, điểm thi thật không tăng → cần thiết kế "productive struggle" | pnas.org/doi/10.1073/pnas.2422633122 |
| AI speaking partner / voice realtime | Tăng trưởng nhanh, thương mại hoá được | Duolingo (Video Call/Lily), Speak, Praktika, ELSA; hạ tầng: OpenAI gpt-realtime | Nghiên cứu nhỏ (EFL) tích cực về anxiety/fluency; chưa có RCT lớn | Speaking là kỹ năng khó luyện nhất → AI voice là đòn bẩy giá trị cao nhất; Duolingo đưa Video Call xuống gói Super (2026) | openai.com/index/introducing-gpt-realtime/ ; investors.duolingo.com (Q4/FY2025 letter) |
| Chấm tự động Speaking/Writing (AES/ASR) | Trưởng thành, dùng trong thi high-stakes | Pearson PTE, ETS (e-rater, SpeechRater), Duolingo English Test | Tương quan cao với chấm người; nhưng bị "game" bằng template → PTE thêm chấm người cho 7/22 dạng câu (08/2025) | Học viên có thể luyện với chấm AI gần giống thật; template-gaming đang bị phát hiện & trừ điểm | pearsonpte.com/articles/pte-changes-2025-everything-you-need-to-know/ |
| Automatic Item Generation (AIG) bằng LLM | Đã vận hành ở DET; TOPIK lên kế hoạch 2029 | Duolingo English Test (Item Factory), ETS, Bộ GD Hàn Quốc | DET: 77.5%→86.7% đoạn văn sinh ra qua review (có sửa) | Ngân hàng đề tăng vô hạn → "học tủ đề cũ" mất giá trị; app có thể tự sinh đề luyện tương đương | aclanthology.org/2026.aimecon-sessions.12.pdf ; kcampus.kr (TOPIK 2029) |
| Computerized/Multistage Adaptive Testing (CAT/MST) + thi rút gọn | Chuẩn mới của ngành | College Board (Digital SAT 03/2024), ETS (GRE 09/2023, TOEFL 01/2026), GMAC (GMAT Focus), ACT (2025), DET | Rút ngắn 30–50% thời gian, kết quả nhanh hơn | Đề luyện phải mô phỏng thuật toán adaptive (module 2 khó/dễ) → mock test tĩnh lỗi thời | satsuite.collegeboard.org ; ets.org/newsroom/toefl-transformation-announcement.html |
| Thi tại nhà + AI proctoring | Phổ biến ở tiếng Anh; đang lan sang TOPIK (2029), HOELT (UK, "fully remote") | DET, TOEFL Home Edition, Pearson OnVUE, ETS-Wheebox | DET: detector LLM-cheating 1.7x tốt hơn, FPR 0.1% | Mở rộng thị trường thí sinh, tăng tần suất thi → luyện thi theo "chu kỳ ngắn" | blog.englishtest.duolingo.com/can-ai-detect-ai-... ; find-tender.service.gov.uk/Notice/081068-2025 |
| Gian lận bằng AI (smart glasses, overlay app, proxy) | Leo thang 2025–2026 | Rokid/Quark glasses (CN), Cluely; đường dây proxy TOEIC/TOPIK | Nhật: 803 điểm TOEIC bị huỷ; HKUST: kính+GPT top 5/100+ | Tổ chức thi siết an ninh, chuyển digital, chấm người bổ sung; tranh luận thi tại trung tâm vs tại nhà | japantimes.co.jp/news/2025/07/08/... ; restofworld.org/2026/china-ai-glasses-... |
| Adaptive learning / knowledge tracing / score prediction | Trưởng thành (pre-LLM), đang kết hợp LLM | Riiid (Santa), Squirrel AI, Khan (mastery) | ITS meta-analysis K-12 Mỹ: g=0.271 | Lõi khác biệt bền vững: dữ liệu tương tác + dự đoán điểm; LLM chỉ là lớp giao tiếp | arxiv.org/abs/2511.04997 |
| Spaced repetition (FSRS) | Mã nguồn mở, mặc định trong Anki 23.10+ | open-spaced-repetition | Tối ưu số lần ôn theo retention mong muốn | Thuật toán ôn tập tốt nay là "commodity" | github.com/open-spaced-repetition/fsrs4anki |
| AI learning hardware (learning tablet) | Thị trường TQ lớn nhưng chậm lại | iFlytek, Zuoyebang, Youdao, BBK | IDC Q2/2025 +44.6%; cả năm 2025 chỉ +6.7% (RUNTO); Youdao thiết bị −18.2% | Ít liên quan trực tiếp app di động, nhưng cho thấy "AI tutor đóng gói phần cứng" bão hoà nhanh | display.ofweek.com/2026-02/ART-230001-8120-30681702.html |
| Chi phí LLM & on-device AI | Giá giảm ~13x/năm; on-device API mở (iOS 26) | OpenAI/Google/DeepSeek/open-weight; Apple Foundation Models; Microsoft Phi | Epoch: −47%/quý; Stanford AI Index: GPT-3.5-level giảm 280x (11/2022–10/2024) | Unit economics của tính năng AI (chấm speaking, giải thích, hội thoại) cải thiện mạnh; rào cản gia nhập giảm | epoch.ai/publications/the-plunging-price-of-thought |

---

## 2. Danh sách tin (55 tin)

### A. GenAI tutor & bằng chứng hiệu quả

### [2025-06] RCT Harvard: AI tutor vượt lớp active learning
- **Nguồn:** Scientific Reports (Nature Portfolio) — Kestin, Miller et al.
- **URL:** https://www.nature.com/articles/s41598-025-97652-6 (bản PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/)
- **Ngày:** 2025-06-03
- **Dữ kiện chính:** RCT trong khoá vật lý đại cương Harvard (N = 194). Median post-score nhóm AI = 4.5 (N = 142) vs lớp active learning = 3.5 (N = 174), baseline 2.75; learning gain nhóm AI "hơn gấp đôi"; Mann–Whitney z = −5.6, p < 10⁻⁸; học ít thời gian hơn, engagement & motivation cao hơn. AI tutor được prompt-engineer theo nguyên lý sư phạm.
- **Ý nghĩa:** Bằng chứng mạnh nhất cho AI tutor *được thiết kế sư phạm* — nhưng mẫu nhỏ, 2 bài học, sinh viên Harvard.
- **Độ tin cậy:** Cao

### [2025-05] World Bank Nigeria: Copilot (GPT-4) dạy tiếng Anh 6 tuần +0.31 SD
- **Nguồn:** World Bank Policy Research Working Paper 11125 (De Simone et al.)
- **URL:** https://documents1.worldbank.org/curated/en/099548105192529324/pdf/IDU-c09f40d8-9ff8-42dc-b315-591157499be7.pdf ; blog: https://blogs.worldbank.org/en/developmenttalk/addressing-the-learning-crisis-with-generative-ai--lessons-from-
- **Ngày:** 05/2025 (can thiệp 06–07/2024)
- **Dữ kiện chính:** RCT học sinh lớp 10 (~15 tuổi) Benin City, 2 buổi/tuần sau giờ học. ITT: tổng điểm +0.31 SD (SE 0.068), IRT-scaled +0.263 SD; tiếng Anh +0.238 SD (≈1.5 năm học "business-as-usual"); kỳ thi cuối kỳ (ngoài nội dung can thiệp) +0.206 SD. Hiệu quả lớn nhất ở nữ và HS khá. Ước tính 3.2 EYOS/100 USD.
- **Ý nghĩa:** AI tutor có hướng dẫn giáo viên + lộ trình chương trình cho hiệu quả chi phí rất cao — mô hình "AI + cấu trúc" chứ không phải chatbot thả nổi.
- **Độ tin cậy:** Cao

### [2025-06] PNAS (Wharton/Bastani): "Generative AI without guardrails can harm learning"
- **Nguồn:** PNAS vol.122 issue 26 — Bastani, Bastani, Sungu, Ge, Kabakcı, Mariman
- **URL:** https://www.pnas.org/doi/10.1073/pnas.2422633122 ; PDF: https://hamsabastani.github.io/education_llm.pdf
- **Ngày:** 2025-06-25 (preprint SSRN 07/2024)
- **Dữ kiện chính:** Field experiment ~1.000 HS toán THPT ở Thổ Nhĩ Kỳ. Khi luyện có AI: GPT Base +48%, GPT Tutor +127% so với đối chứng. Khi thi không có AI: GPT Base **−17%**; GPT Tutor (prompt có guardrail) xoá được tác động âm nhưng không tạo hiệu ứng dương.
- **Ý nghĩa:** Cảnh báo cốt lõi cho app luyện thi: tính năng "giải hộ" làm tăng điểm luyện tập nhưng giảm năng lực thi thật.
- **Độ tin cậy:** Cao

### [2025-06] MIT Media Lab "Your Brain on ChatGPT": cognitive debt
- **Nguồn:** arXiv 2506.08872 — Kosmyna, Maes et al. (MIT Media Lab)
- **URL:** https://arxiv.org/abs/2506.08872 ; https://www.media.mit.edu/publications/your-brain-on-chatgpt/
- **Ngày:** 2025-06-10
- **Dữ kiện chính:** 54 người (18 tham gia phiên 4), 3 nhóm LLM / Search / Brain-only viết essay; EEG cho thấy nhóm LLM có kết nối não yếu nhất; LLM users khó trích dẫn chính bài mình viết; "Over four months, LLM users consistently underperformed at neural, linguistic, and behavioral levels".
- **Ý nghĩa:** Củng cố lập luận chống "outsourcing" — nhưng là preprint, mẫu nhỏ.
- **Độ tin cậy:** TB (preprint, chưa peer-review; được trích rộng)

### [2026-08] RCT 2 năm Khanmigo (Tennessee): hiệu quả nhỏ, nút thắt là engagement
- **Nguồn:** EdWorkingPaper 26-1551, Annenberg Institute (Brown) — Oreopoulos (U Toronto) & Low
- **URL:** https://edworkingpapers.com/sites/default/files/ai26-1551.pdf
- **Ngày:** 08/2026
- **Dữ kiện chính:** Cluster RCT 18 trường THCS. Tăng 1.3 national percentile rank/học kỳ ≈ 0.06–0.08 SD/năm; tham gia tích cực cả năm ≈ 0.14 SD — tương đương luyện Khan Academy không AI. 96% HS thử Khanmigo, nhưng median chỉ nhắn trên 1/3 số ngày luyện và chỉ 17% phiên có lỗi sai; tin nhắn chủ yếu là đáp án trơn/click gợi ý.
- **Ý nghĩa:** "Có AI tutor" ≠ "học sinh dùng AI tutor". Thiết kế chủ động can thiệp (proactive) quan trọng hơn mô hình.
- **Độ tin cậy:** Cao

### [2026-04] Khan Academy thừa nhận chỉ ~15% HS có quyền truy cập dùng Khanmigo
- **Nguồn:** Khan Academy Blog
- **URL:** https://blog.khanacademy.org/learning-in-the-open-what-ai-is-and-isnt-changing/
- **Ngày:** 2026-04-21
- **Dữ kiện chính:** Trung bình 269.000 tương tác/ngày trong tuần năm học này; >108 triệu tương tác từ 2023; "only around 15% of students who have access to Khanmigo engage with it". Đang thí điểm: AI chủ động hiện ra khi HS bí, phân biệt hỗ trợ trước/sau khi làm, dùng dữ liệu mastery & kỹ năng tiên quyết; rollout hè 2026. Trước đó (AEI, 07/2025): từ ~68.000 lên >700.000 user tại học khu đối tác (45 → >380 học khu).
- **Ý nghĩa:** Xu hướng dịch chuyển từ "chat chờ hỏi" sang "AI chủ động trong luồng bài tập" + knowledge state.
- **Độ tin cậy:** Cao (nguồn chính chủ, tự công bố số liệu bất lợi)

### [2024-10] Stanford Tutor CoPilot: AI hỗ trợ gia sư người, +4 điểm % mastery, $20/gia sư/năm
- **Nguồn:** arXiv 2410.03017 / Stanford SCALE & NSSA
- **URL:** https://arxiv.org/abs/2410.03017 ; https://edunlp.stanford.edu/projects/tutor-copilot
- **Ngày:** 10/2024
- **Dữ kiện chính:** RCT 900 gia sư, 1.800 HS K-12 vùng khó khăn. HS của gia sư có CoPilot +4 p.p. khả năng mastery (p<0.01); gia sư điểm thấp hưởng lợi nhất (+9 p.p.). Chi phí ~$20/gia sư/năm. Phân tích 550.000+ tin nhắn: dùng câu hỏi gợi mở nhiều hơn, ít "cho đáp án" hơn.
- **Ý nghĩa:** Mô hình human-in-the-loop (AI trợ lý giáo viên) có bằng chứng tốt và chi phí cực thấp — phù hợp mô hình lớp/gia sư luyện thi.
- **Độ tin cậy:** Cao

### [2025-11] Meta-analysis ITS K-12 Mỹ: g = 0.271
- **Nguồn:** arXiv 2511.04997 (Leite et al.)
- **URL:** https://arxiv.org/abs/2511.04997
- **Ngày:** 2025-11-07
- **Dữ kiện chính:** 18 nghiên cứu, 77 effect sizes, 11 hệ ITS; g = 0.271 (SE 0.011); thấp hơn ở trường nông thôn; biến điều tiết quan trọng: worked examples, thời lượng can thiệp, đo ngay sau can thiệp.
- **Ý nghĩa:** Adaptive/ITS "cổ điển" có hiệu quả ổn định ~0.27 SD — mốc so sánh cho các AI tutor mới.
- **Độ tin cậy:** TB–Cao (preprint của nhóm học thuật)

### [2026-01] OECD Digital Education Outlook 2026: "Làm được việc với GenAI ≠ học được"
- **Nguồn:** OECD
- **URL:** https://www.oecd.org/en/publications/oecd-digital-education-outlook-2026_062a7394-en.html
- **Ngày:** 2026-01-19
- **Dữ kiện chính:** 37% giáo viên THCS dùng AI cho công việc năm 2024 (TALIS 2024); 57% đồng ý AI giúp soạn giáo án; 72% tin AI có thể hại liêm chính học thuật. Kết luận: chatbot đa dụng nâng performance nhưng lợi thế "biến mất – có khi đảo chiều – khi thi không có AI"; công cụ GenAI giáo dục có chủ đích sư phạm cho cải thiện bền vững; GenAI hỗ trợ thiết kế câu hỏi thi chuẩn hoá.
- **Ý nghĩa:** Khung chính sách quốc tế xác nhận ranh giới "general-purpose vs educational AI".
- **Độ tin cậy:** Cao

### [2026-03] Hội nghị OECD DEO 2026: "metacognitive laziness"; hiệu quả thấp hơn ở ngôn ngữ ngoài Anh/Trung
- **Nguồn:** Bài tường thuật của Reda Sadki (The Geneva Learning Foundation)
- **URL:** https://doi.org/10.59350/1bqm0-1d126
- **Ngày:** 2026-03-24
- **Dữ kiện chính:** Schleicher dẫn nghiên cứu Mỹ: HS dùng LLM viết essay tốt hơn nhưng 80% không nhớ mình đã viết gì; Gašević: meta-analysis cho thấy khi tách riêng learning outcome, hiệu ứng nhỏ, có khi âm, "especially in languages other than English and Chinese". Hệ GPTA (Ryan Baker) dùng RAG theo rubric: chỉ ~20% lỗi lặp lại ở bài sau.
- **Ý nghĩa:** Với người học tiếng Nhật/Hàn/Việt, chất lượng AI có thể kém hơn → cần kiểm định nội dung theo ngôn ngữ.
- **Độ tin cậy:** TB (tường thuật thứ cấp của hội nghị OECD)

### [2026-01] Brookings Global Task Force: rủi ro của GenAI với HS "đang lấn át lợi ích"
- **Nguồn:** Brookings Center for Universal Education
- **URL:** https://www.brookings.edu/articles/a-new-direction-for-students-in-an-ai-world-prosper-prepare-protect/
- **Ngày:** 2026-01-14
- **Dữ kiện chính:** Nghiên cứu 1 năm kết luận "the potential risks to students overshadow the benefits" theo quỹ đạo hiện tại; khuyến nghị khung Prosper–Prepare–Protect.
- **Bổ sung:** WEF "Shaping the Future of Learning: Education Readiness for the Age of AI" (06/2026, https://www.weforum.org/publications/shaping-the-future-of-learning-education-readiness-for-the-age-of-ai/) liệt kê "Cognitive atrophy" là rủi ro đầu tiên của "unstructured AI adoption" (chỉ đọc mục lục/tóm tắt).
- **Ý nghĩa:** Áp lực chính sách/phụ huynh với AI "làm hộ" tăng → sản phẩm cần chứng minh learning outcome.
- **Độ tin cậy:** Cao

### [2025-05 → 2026-05] Meta-analysis ChatGPT (Humanities & Social Sciences Communications) bị RÚT BÀI
- **Nguồn:** Nature — Humanities and Social Sciences Communications (Wang & Fan)
- **URL:** https://www.nature.com/articles/s41599-025-04787-y
- **Ngày:** đăng 2025-05-06; ghi chú biên tập 2026-05-06 (theo edtechinnovationhub)
- **Dữ kiện chính:** Meta-analysis 51 nghiên cứu từng được trích nhiều với kết luận ChatGPT cải thiện learning performance — nay mang nhãn "RETRACTED ARTICLE".
- **Ý nghĩa:** Không nên dùng con số "ChatGPT tăng điểm X" từ bài này trong tài liệu marketing/chiến lược.
- **Độ tin cậy:** Cao (trạng thái rút bài hiển thị trên trang Nature)

### [2025-07] OpenAI ra Study Mode cho ChatGPT
- **Nguồn:** OpenAI; TechCrunch; CNBC
- **URL:** https://openai.com/index/chatgpt-study-mode/ ; https://techcrunch.com/2025/07/29/openai-launches-study-mode-in-chatgpt/
- **Ngày:** 2025-07-29
- **Dữ kiện chính:** Có cho Free/Plus/Pro/Team; Edu sau vài tuần. Câu hỏi gợi mở, kiểm tra hiểu, cá nhân hoá theo trình độ & nhớ phiên trước, quiz. Xây cùng chuyên gia sư phạm >40 trường. Ars Technica: bản chất là "custom system instructions", không phải model mới; user có thể tắt để lấy đáp án.
- **Ý nghĩa:** Tính năng "AI tutor gợi mở" trở thành miễn phí trong ChatGPT — áp lực trực tiếp lên app luyện thi bán AI tutor.
- **Độ tin cậy:** Cao

### [2025-08] Google: Guided Learning (Gemini, LearnLM) + Google AI Pro miễn phí cho sinh viên + $1 tỷ
- **Nguồn:** Google Blog (Sundar Pichai; Maureen Heymans)
- **URL:** https://blog.google/products-and-platforms/products/education/guided-learning/ ; https://blog.google/products-and-platforms/products/gemini/google-ai-pro-students-learning/
- **Ngày:** 2025-08-06 (LearnLM giới thiệu 2024-05-14; nhúng vào Gemini 2.5 ngày 2025-05-20)
- **Dữ kiện chính:** Guided Learning dùng câu hỏi, chia bước, hình/video/quiz; Google cam kết $1 tỷ cho giáo dục AI & đào tạo tại Mỹ; Google AI Pro miễn phí cho sinh viên (mở rộng sang UK 09/2025, EMEA 10/2025). Gói 12 tháng hết hạn 2025-10-06 ở một số khu vực.
- **Bổ sung:** 09/2025 NotebookLM thêm flashcards, quiz có giải thích, reports từ tài liệu người dùng (https://blog.google/innovation-and-ai/models-and-research/google-labs/notebooklm-student-features/) — "biến giáo trình thành bộ đề" đã miễn phí.
- **Ý nghĩa:** Big Tech trợ giá AI học tập cho người học → kỳ vọng "AI tutor miễn phí" của người dùng tăng.
- **Độ tin cậy:** Cao

### [2025-04 / 2025-08] Anthropic: Claude for Education + Learning mode (mở cho mọi user 08/2025)
- **Nguồn:** Anthropic; Engadget; VentureBeat
- **URL:** https://www.anthropic.com/news/introducing-claude-for-education ; https://www.engadget.com/ai/anthropic-brings-claudes-learning-mode-to-regular-users-and-devs-170018471.html
- **Ngày:** 2025-04-02; 2025-08-14
- **Dữ kiện chính:** Learning mode hướng dẫn kiểu Socratic; ban đầu chỉ cho Claude for Education (Northeastern, LSE…), 08/2025 mở cho người dùng thường & Claude Code. Engadget dẫn khảo sát Digital Education Council: 86% sinh viên dùng AI cho học tập.
- **Education Report (2025-04-08, https://www.anthropic.com/news/anthropic-education-report-how-university-students-use-claude):** phân tích ~1 triệu hội thoại (lọc còn 574.740); 4 kiểu tương tác mỗi kiểu 23–29%; ~47% là "Direct" (lấy đáp án/nội dung với tương tác tối thiểu); 39.3% tạo/cải thiện nội dung học (đề luyện, sửa essay, tóm tắt), 33.5% giải thích/giải bài kỹ thuật.
- **Ý nghĩa:** Cả 3 lab lớn đều có "learning mode" trong 2025 → chuẩn tối thiểu của ngành; nhưng gần nửa hành vi thực tế vẫn là "lấy đáp án", khớp cảnh báo của Bastani.
- **Độ tin cậy:** Cao

### [2025-02] OpenAI: >1/3 người 18–24 tuổi ở Mỹ dùng ChatGPT, ~1/4 tin nhắn liên quan học tập
- **Nguồn:** OpenAI Global Affairs
- **URL:** https://openai.com/global-affairs/college-students-and-chatgpt/ ; https://cdn.openai.com/global-affairs/openai-edu-ai-ready-workforce.pdf
- **Ngày:** 2025-02-20
- **Dữ kiện chính:** Hơn một phần ba thanh niên 18–24 ở Mỹ dùng ChatGPT; khoảng 1/4 tin nhắn là học tập, tutoring, bài vở. Pew (01/2025): ~1/4 teen Mỹ dùng ChatGPT cho bài tập, gấp đôi 2023.
- **Ý nghĩa:** Chatbot đa dụng đã là "kênh học" lớn nhất của Gen Z — đối thủ gián tiếp lớn nhất của app luyện thi.
- **Độ tin cậy:** Cao (số liệu tự công bố của OpenAI; Pew độc lập)

### [2025-02] CSU triển khai ChatGPT Edu cho >460.000 SV — triển khai lớn nhất thế giới
- **Nguồn:** OpenAI; Reuters; Inside Higher Ed
- **URL:** https://openai.com/index/openai-and-the-csu-system/ ; https://www.reuters.com/technology/openai-targets-higher-education-us-with-chatgpt-rollout-california-state-2025-02-04/
- **Ngày:** 2025-02-04
- **Dữ kiện chính:** >460.000 SV và >63.000 cán bộ tại 23 campus; Inside Higher Ed: CSU trả OpenAI $17 triệu.
- **Ý nghĩa:** Mô hình B2B "AI cho toàn trường" → người học có sẵn AI tutor do trường cấp.
- **Độ tin cậy:** Cao

### B. AI speaking partner & ứng dụng ngôn ngữ

### [2026-02] Duolingo Q4/FY2025: đưa Video Call (Max) xuống gói Super, chấp nhận giảm biên lợi nhuận
- **Nguồn:** Duolingo Shareholder Letter Q4/FY2025; SEC
- **URL:** https://investors.duolingo.com/news-releases/news-release-details/duolingo-reports-fourth-quarter-and-full-year-2025-results ; https://investors.duolingo.com/static-files/961ce633-3cee-49d0-bd7a-2c63731d45fb
- **Ngày:** 2026-02-26
- **Dữ kiện chính:** FY2025 revenue $1,037.6M (+39%), bookings $1,158.4M (+33%), >50M DAU. Duolingo gọi Max/Video Call với Lily là "one of the most commercially successful consumer AI products" ngoài các lab frontier; sẽ chuyển Video Call vào gói Super → tiếp cận "khoảng mười lần" số người học; thêm speaking cho mọi user. Dự kiến DAU 2026 tăng ~20% (từ ≥40%/quý giai đoạn Q2/2022–Q2/2025); gross margin ~71% Q1 và ~69% phần còn lại 2026 "driven primarily by expanding access to AI-powered features".
- **Ý nghĩa:** Leader ngành xác nhận AI speaking là giá trị cốt lõi nhưng chi phí AI ăn vào biên lợi nhuận → chiến lược "AI làm tính năng đại trà, không phải premium".
- **Độ tin cậy:** Cao

### [2025-04] Duolingo ra 148 khoá học mới nhờ GenAI, công bố "AI-first"
- **Nguồn:** Duolingo IR; The Verge; TechCrunch
- **URL:** http://investors.duolingo.com/news-releases/news-release-details/duolingo-launches-148-new-language-courses ; https://www.theverge.com/news/658968/duolingo-language-courses-ai
- **Ngày:** 2025-04-30
- **Dữ kiện chính:** 148 khoá mới, "hơn gấp đôi" danh mục, làm trong "less than a year" nhờ GenAI; đi kèm thông điệp AI-first và kế hoạch thay contractor bằng AI (TechCrunch).
- **Ý nghĩa:** Chi phí sản xuất nội dung giảm mạnh → content volume không còn là moat.
- **Độ tin cậy:** Cao

### [2024-12] Speak gọi $78M Series C, định giá $1 tỷ (OpenAI Startup Fund tham gia)
- **Nguồn:** TechCrunch; Bloomberg Law; Speak blog
- **URL:** https://techcrunch.com/2024/12/10/openai-backed-speak-raises-78m-at-1b-valuation-to-help-users-learn-languages-by-talking-out-loud/ ; https://www.speak.com/blog/series-c
- **Ngày:** 2024-12-10
- **Dữ kiện chính:** Accel dẫn vòng; định giá gấp đôi sau 6 tháng ($500M ở Series B-3, 06/2024, $20M). >10 triệu lượt tải; dùng trung bình 10–20 phút/ngày; giá $20/tháng hoặc $99/năm; mở rộng từ tiếng Anh sang Tây Ban Nha, Pháp.
- **Bổ sung cùng làn sóng:** Praktika (London) gọi $35.5M Series A do Blossom Capital dẫn cho AI avatar tutor (TechCrunch, 2024-05-22, https://techcrunch.com/2024/05/22/praktika-raises-35-5m-to-use-ai-avatars-to-make-learning-languages-feel-more-natural/).
- **Ý nghĩa:** Mô hình "AI-native speaking" được định giá unicorn; giá $99/năm làm chuẩn so sánh cho gói AI speaking.
- **Độ tin cậy:** Cao

### [2023-09] ELSA gọi $23M Series C, ra ELSA AI Tutor (GenAI voice)
- **Nguồn:** Business Wire
- **URL:** https://www.businesswire.com/news/home/20230912548387/en/Leading-Language-App-ELSA-Raises-%2423M-C-Round-Launches-ELSA-AI-Tutor-to-Revolutionize-Learning-English-Using-Generative-AI
- **Ngày:** 2023-09-12
- **Dữ kiện chính:** Vòng do UOB Venture Management dẫn; ra mắt AI Tutor hội thoại bằng Generative Voice AI.
- **Ý nghĩa:** Startup gốc Việt đi đầu speech AI cho tiếng Anh — mốc mở đầu cửa sổ 3 năm.
- **Độ tin cậy:** Cao

### [2025-08] OpenAI phát hành gpt-realtime (GA Realtime API) cho voice agent
- **Nguồn:** OpenAI
- **URL:** https://openai.com/index/introducing-gpt-realtime/ ; https://developers.openai.com/api/docs/models/gpt-realtime
- **Ngày:** 2025-08-28
- **Dữ kiện chính:** Model speech-to-speech GA; hỗ trợ MCP, image input, SIP; snapshot `gpt-realtime-2025-08-28`, context 32.000; tài liệu 2026 nhắc tới `gpt-realtime-2.1` và `gpt-realtime-translate`.
- **Ý nghĩa:** Hạ tầng voice tutor realtime đã là API phổ thông → app nhỏ cũng làm được "AI speaking partner".
- **Độ tin cậy:** Cao

### C. AI trong khảo thí: chấm tự động, AIG, adaptive, thi tại nhà

### [2025-05] ETS công bố TOEFL iBT "transformation": adaptive từ 21/01/2026, thang CEFR 1–6
- **Nguồn:** ETS Newsroom; PR Newswire
- **URL:** https://www.ets.org/newsroom/toefl-transformation-announcement.html ; https://www.prnewswire.com/news-releases/toefl-ibt-transforms-for-todays-global-learners-302467604.html
- **Ngày:** 2025-05-29
- **Dữ kiện chính:** Từ 30/05/2025: Home Edition có proctor in-house do ETS đào tạo + xác minh danh tính bằng AI (ENTRUST). Từ 01/2026 (launch 21/01/2026): multistage adaptive cho Reading & Listening; thang 1–6 theo CEFR song song 0–120 (2 năm); kết quả ≤72 giờ; >2.300 trung tâm tại 120+ nước; >13.000 tổ chức chấp nhận.
- **Ý nghĩa:** Chuẩn "ngắn – adaptive – CEFR" lan sang mọi bài thi ngôn ngữ; tài liệu luyện TOEFL cũ lỗi thời.
- **Độ tin cậy:** Cao

### [2025-07] Pearson PTE thêm chấm NGƯỜI song song AI cho 7/22 dạng câu từ 07/08/2025
- **Nguồn:** Pearson PTE
- **URL:** https://www.pearsonpte.com/articles/pte-changes-2025-everything-you-need-to-know/ ; https://www.pearsonpte.com/pte-updates-2025/
- **Ngày:** 2025-07-10 (áp dụng sau 2025-08-07)
- **Dữ kiện chính:** Thêm 2 dạng Speaking mới (Respond to a Situation, Summarize Group Discussion); "double marking – human and AI scoring for content" cho 7/22 dạng; vẫn trả điểm ~2 ngày.
- **Ý nghĩa:** Ngay cả bài thi "AI-scored" tiêu biểu cũng lùi về hybrid human+AI vì gaming → luyện thi theo template bị phạt.
- **Độ tin cậy:** Cao

### [2024-11] Pearson: hệ thống tự động phát hiện "memorized pre-scripted response" (template gaming)
- **Nguồn:** Pearson PTE white paper "Test integrity: Ensuring trust by integrating human judgment and AI systems" (Hughes & Clesham)
- **URL:** https://www.pearsonpte.com/content/dam/ELL/pte/pearsonpte/general/test-integrity-ensuring-trust-by-integrating-human-judgement-and-ai-systems-november-2024.pdf
- **Ngày:** 11/2024
- **Dữ kiện chính:** Template học thuộc là chiến lược gaming phổ biến nhất (Write Essay, Describe Image, Retell Lecture). Kiểm định với người chấm: Speaking 1.000 mẫu, đồng thuận 82.3%, 0 false positive; Writing 2.000 mẫu, đồng thuận 76.5%, 16 FP (1.04%) → 0 sau review định tính.
- **Ý nghĩa:** Trung tâm luyện thi dạy "template" đang trực tiếp làm hại điểm thí sinh — cơ hội cho phương pháp luyện "thật".
- **Độ tin cậy:** Cao (nguồn chính chủ)

### [2026] Duolingo English Test: "Item Factory" — AIG + review chuyên gia theo tầng; AQUA-TT giám sát phiên thi
- **Nguồn:** AIME-Con 2026 (ACL Anthology)
- **URL:** https://aclanthology.org/2026.aimecon-sessions.12.pdf
- **Ngày:** 2026
- **Dữ kiện chính:** AIG tạo passage & distractor; Batch 1: 77.5% (62/80) passage đạt (có sửa), Batch 2: 86.7% (117/135); edit distance giảm 6.9% (academic) và 11.8% (narrative). AQUA-TT dùng anomaly detection (GMM) giám sát từng phiên thi hằng ngày. DET là "digital-first, computer adaptive, high-stakes".
- **Ý nghĩa:** AIG đã ở giai đoạn sản xuất trong thi high-stakes — năng suất sinh đề gần như không giới hạn.
- **Độ tin cậy:** Cao

### [2024-12] DET: detector gian lận bằng LLM tốt hơn 1.7x, FPR 0.1%; tỷ lệ gian lận LLM tăng theo thời gian
- **Nguồn:** Duolingo English Test Blog (dựa trên paper EMNLP 2024 Industry)
- **URL:** https://blog.englishtest.duolingo.com/can-ai-detect-ai-tackling-the-challenge-of-llm-assisted-cheating/
- **Ngày:** 2024-12-18
- **Dữ kiện chính:** Mô phỏng copy-typing từ GPT-4; contrastive learning + self-training; cải thiện 1.7x so với classifier transformer truyền thống; vận hành ở FPR 0.1%; "consistent upward trend" về tỷ lệ nội dung LLM trong các phiên nghi vi phạm.
- **Ý nghĩa:** Gian lận bằng LLM trong bài viết đang tăng và bị phát hiện ở quy mô lớn.
- **Độ tin cậy:** TB–Cao (blog chính chủ, có paper hội nghị)

### [2024-03] Digital SAT ra mắt toàn Mỹ — multistage adaptive 2 module
- **Nguồn:** College Board Newsroom; SAT Suite
- **URL:** https://newsroom.collegeboard.org/digital-sat-launches-across-country-completing-transition-digital-and-providing-simpler-testing ; https://satsuite.collegeboard.org/scores/what-scores-mean/how-scores-calculated
- **Ngày:** 2024-03-12
- **Dữ kiện chính:** Mỗi phần (R&W, Math) gồm 2 module; mỗi module 20–25 câu tính điểm + 2 pretest; module 2 tuỳ kết quả module 1.
- **Ý nghĩa:** MST trở thành chuẩn; mock test phải mô phỏng routing.
- **Độ tin cậy:** Cao

### [2026-01] NYT: SAT số hoá vẫn có thể bị gian lận
- **Nguồn:** The New York Times
- **URL:** https://www.nytimes.com/2026/01/28/us/politics/sat-college-board-cheating.html
- **Ngày:** 2026-01-28
- **Dữ kiện chính:** (Chỉ đọc được đoạn mở) College Board từng nói thi online giảm gian lận vì câu hỏi khác nhau giữa thí sinh; bài viết điều tra lỗ hổng của SAT số. Không đọc được toàn văn (paywall).
- **Ý nghĩa:** Adaptive/digital không miễn nhiễm rò đề — ngân hàng câu hỏi tái sử dụng là điểm yếu.
- **Độ tin cậy:** TB (nguồn uy tín nhưng chỉ xem được trích đoạn)

### [2025-07] AP 2025 chuyển sang thi số: "không một đề digital nào bị lộ trước ngày thi"
- **Nguồn:** College Board — All Access (Trevor Packer)
- **URL:** https://allaccess.collegeboard.org/2025-ap-exams-scoring-standards-and-security-new-digital-era
- **Ngày:** 2025-07-01
- **Dữ kiện chính:** 6.25 triệu bài AP; >3 triệu HS, gần 6 triệu bài thi digital/hybrid qua Bluebook; trộm/lộ booklet giấy từng là rủi ro an ninh số 1; năm 2025 không đề digital nào bị lộ; vẫn bắt HS dùng điện thoại tra/chụp đề. Phần tự luận vẫn do >31.000 giáo viên chấm.
- **Ý nghĩa:** Số hoá giải bài toán rò đề vật lý; rủi ro chuyển sang thiết bị cá nhân trong phòng thi.
- **Độ tin cậy:** Cao

### [2023-09 → 2025] Làn sóng rút gọn bài thi tuyển sinh: GRE, GMAT Focus, ACT
- **Nguồn:** ETS; GMAC; ACT; Inside Higher Ed
- **URL:** https://www.ets.org/news/press-releases/shortened-gre-test-coming-september-2023.html ; https://www.gmac.com/why-gmac/gmac-news/gmac-press-releases/gmat-focus-edition-stand-alone ; https://www.act.org/content/act/en/products-and-services/the-act-postsecondary-professionals/resources/enhancements-higher-ed.html ; https://www.insidehighered.com/news/admissions/traditional-age/2024/07/22/act-announces-shorter-cheaper-science-optional-exam
- **Ngày:** GRE hiệu lực 2023-09-22; GMAT Focus thi từ 2023-11-07, duy nhất từ 2024-02-01; ACT công bố 07/2024, online từ 04/2025, giấy từ 09/2025
- **Dữ kiện chính:** GRE từ gần 4 giờ còn ~1 giờ 58 phút, bỏ "Analyze an Argument" & phần unscored, điểm trả 8–10 ngày (trước 10–15). GMAT Focus: 3 phần × 45 phút, bỏ essay, có Question Review & Edit, thi online. ACT: bớt 44 câu, 195 → 125 phút, Science tuỳ chọn, Composite chỉ gồm English/Math/Reading.
- **Ý nghĩa:** Mọi bài thi lớn đều rút ngắn + số hoá trong 2023–2026 → người học kỳ vọng luyện ngắn, nhanh có kết quả.
- **Độ tin cậy:** Cao

### [2025-11] UK Home Office mời thầu HOELT — dịch vụ thi tiếng Anh "fully remote"
- **Nguồn:** UK Find a Tender
- **URL:** https://www.find-tender.service.gov.uk/Notice/081068-2025 ; https://www.find-tender.service.gov.uk/procurement/ocds-h6vhtk-0500b5
- **Ngày:** 2025-11-28 (các RFI 04–09/2025)
- **Dữ kiện chính:** HOELT "underpinned by automation and efficiency"; "This procurement seeks a fully remote language testing service".
- **Ý nghĩa:** Chính phủ (thị thực) chấp nhận thi từ xa cho mục đích high-stakes → tín hiệu mạnh về remote testing.
- **Độ tin cậy:** Cao

### [2026-09] Hàn Quốc: TOPIK chuyển sang AI & số hoá từ 2029 — AI sinh đề, AI chấm sơ bộ, thi tại nhà
- **Nguồn:** Bộ Giáo dục Hàn Quốc (english.moe.go.kr) & K-campus/JoongAng
- **URL:** https://english.moe.go.kr/boardCnts/viewRenewal.do?boardID=265&boardSeq=107361&lev=0&m=0201&opType=N&page=1&s=english&searchType=null&statusYN=W ; https://kcampus.kr/news/korea-to-bring-ai-question-writing-grading-and-home-testing-to-topik-in-2029-10719
- **Ngày:** 2026-09-29
- **Dữ kiện chính:** Thí sinh TOPIK: 421.812 (2023) → 493.287 (2024) → 566.665 (2025) → 564.606 tính đến 09/2026 (+10% cùng kỳ); dự kiến >1 triệu vào 2030; thi tại 94 nước; IBT từ 2023 ở 12 nước. Kế hoạch: ISP năm 2027 → nền tảng tích hợp → 2029 LLM sinh đề theo cấp độ, kiểm trùng đề cũ, dự đoán độ khó; Writing/Speaking: AI chấm sơ bộ, người chấm cuối; thi tại nhà với AI proctoring (nhận diện khuôn mặt, eye-tracking), ban đầu chỉ cấp thấp không dùng cho tuyển sinh/visa; ủy ban cải cách xây khung mới trước 06/2027, cân nhắc gộp trung–cao cấp, mở rộng Writing/Speaking, TOPIK cho trẻ em; giữ 15 kỳ/năm. Lý do: khung 2014 ít đổi → tích tụ đề cũ & "chiến lược luyện chuẩn hoá".
- **Ý nghĩa:** **Tác động trực tiếp tới Migii TOPIK**: ngân hàng đề cũ mất giá trị dần, Speaking/Writing quan trọng hơn, cần luyện adaptive & thi tại nhà.
- **Độ tin cậy:** Cao

### [2026-10] Nhật Bản: Kỳ thi Năng lực giảng dạy tiếng Nhật chuyển 100% CBT từ 01/12/2026; JLPT cân nhắc tăng số kỳ từ FY2027
- **Nguồn:** Prometric Japan; JEES; Coto Academy
- **URL:** https://www.prometric-jp.com/en/news/archives/268 ; https://cotoacademy.com/japan-change-jlpt-system-2027/
- **Ngày:** 2026-10-05; 2026-07-03
- **Dữ kiện chính:** 日本語教育能力検定試験 chuyển CBT, thi quanh năm tại 47 tỉnh. JLPT 2026 vẫn giấy, 2 kỳ (05/07 & 06/12); 2025 kỳ 2 tổ chức tại 81 nước/vùng, 247 thành phố (jlpt.jp). Coto Academy: chính phủ đang cân nhắc tăng số kỳ JLPT từ FY2027.
- **Ý nghĩa:** Hệ sinh thái thi tiếng Nhật đang dịch dần sang CBT; JLPT còn chậm — cửa sổ chuẩn bị cho Migii JLPT.
- **Độ tin cậy:** Cao (Prometric/JEES); TB (Coto Academy về JLPT 2027)

### [2025-12 → 2026-12] HSK 3.0: thí điểm 31/01/2026, thi thử 20/09/2026, giấy & máy
- **Nguồn:** HSKMOCK (đơn vị liên quan CTI); HSKStory
- **URL:** https://hskmock.cn/en/blog/303.html ; https://www.hskmock.cn/en/blog/335.html ; https://hskstory.com/guides/prepare-hsk-30-exam
- **Ngày:** 2025-12-19; 2026
- **Dữ kiện chính:** HSK 3.0 cấp 1–6 thí điểm từ 31/01/2026, dạng giấy và computer/internet-based; thi thử toàn cầu lần 2 ngày 20/09/2026; HSKStory (kiểm 02/10/2026) dẫn thông báo CTI rằng HSK 3.0 mở toàn cầu ngày 13/12/2026.
- **Ý nghĩa:** Migii HSK cần cập nhật khung 3 giai đoạn 9 cấp, ưu tiên định dạng máy.
- **Độ tin cậy:** TB (chưa đối chiếu được trực tiếp trên chinesetest.cn)

### [2023-09] UNESCO ban hành Guidance toàn cầu đầu tiên về GenAI trong giáo dục
- **Nguồn:** UNESCO (Miao & Holmes)
- **URL:** https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research
- **Ngày:** 2023-09-07
- **Dữ kiện chính:** Khung 8 tranh cãi, 6 bước điều chỉnh GenAI; khuyến nghị bảo vệ dữ liệu, tầm nhìn lấy con người làm trung tâm.
- **Ý nghĩa:** Mốc chính sách mở đầu kỳ; nền cho quy định về AI tutor cho trẻ vị thành niên.
- **Độ tin cậy:** Cao

### D. Gian lận bằng AI & phản ứng

### [2025-06] Gaokao: Alibaba, Tencent, ByteDance, Moonshot tạm khoá nhận diện ảnh/giải đề
- **Nguồn:** Bloomberg; The Guardian
- **URL:** https://www.bloomberg.com/news/articles/2025-06-09/alibaba-tencent-freeze-ai-tools-during-high-stakes-china-exam ; https://www.theguardian.com/world/2025/jun/09/chinese-tech-firms-freeze-ai-tools-exam-cheats-universities-gaokao
- **Ngày:** 2025-06-09
- **Dữ kiện chính:** >13.3 triệu thí sinh; Qwen, Yuanbao, Kimi tắt picture recognition trong giờ thi; Doubao trả lời "dịch vụ trả lời câu hỏi tạm dừng"; một số địa phương dùng AI giám sát "hành vi bất thường" trong phòng thi.
- **Ý nghĩa:** Lần đầu nhà cung cấp AI phối hợp "tắt tính năng" cấp quốc gia để bảo vệ kỳ thi.
- **Độ tin cậy:** Cao

### [2025-05 → 07] Nhật Bản: đường dây thi hộ TOEIC — 803 kết quả bị huỷ
- **Nguồn:** The Japan Times; Asahi; IIBC
- **URL:** https://www.japantimes.co.jp/news/2025/07/08/japan/crime-legal/toeic-cheating/ ; https://www.asahi.com/ajw/articles/15777914 ; https://www.iibc-global.org/iibc/press/2025/p285.html
- **Ngày:** 2025-05-20 (bắt giữ) → 2025-07-07 (IIBC công bố)
- **Dữ kiện chính:** Wang Likun (27 tuổi, nghiên cứu sinh ĐH Kyoto) bị bắt vì thi hộ; ít nhất 803 người liên quan trong 2 năm bị vô hiệu điểm; Asia Business Daily: dùng kính thông minh & micro mini; tái bắt 08/2025 với thiết bị repeater dạng mặt dây chuyền.
- **Ý nghĩa:** Gian lận có tổ chức + thiết bị đeo nhắm vào bài thi ngôn ngữ phục vụ việc làm/visa.
- **Độ tin cậy:** Cao

### [2025-07 / 2025-09] TOPIK: thi hộ bằng thẻ ngoại kiều giả, tai nghe siêu nhỏ, kính thông minh
- **Nguồn:** The Korea Times; Edaily; K-campus
- **URL:** https://www.koreatimes.co.kr/southkorea/law-crime/20250730/forged-ids-used-in-korean-exam-cheating-scheme ; https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=04014726642303728
- **Ngày:** 2025-07-30; 2025-09-25
- **Dữ kiện chính:** Người Trung Quốc dùng ARC giả thi hộ tại ĐH Soongsil (bắt 13/07/2025); Edaily: số thí sinh TOPIK tăng gấp đôi trong 5 năm, gian lận tăng; K-campus: >10 người bị bắt 07/2026 vì thi hộ/đọc đáp án qua tai nghe; năm trước bắt 1 người dùng kính thông minh.
- **Ý nghĩa:** Nhu cầu TOPIK tăng nóng kéo theo gian lận → động lực trực tiếp cho cải cách AI proctoring 2029.
- **Độ tin cậy:** Cao

### [2026-03 / 2026-06] Kính AI thành công cụ gian lận phổ biến ở châu Á
- **Nguồn:** Rest of World; CNN
- **URL:** https://restofworld.org/2026/china-ai-glasses-cheating-privacy-boom/ ; https://www.cnn.com/2026/06/26/asia/ai-glasses-cheating-exams-intl-hnk
- **Ngày:** 2026-03-27; 2026-06-26
- **Dữ kiện chính:** RoW: kính AI giá $270 → >$1.000; IDC: 2.5 triệu kính thông minh xuất vào TQ năm 2025 (16.7% của 14.8 triệu toàn cầu); cho thuê trên Xianyu 40–80 NDT/ngày, 1 chủ cho >1.000 người thuê trong 4 tháng; HKUST nối kính Rokid với "ChatGPT 5.2" → người đeo đứng top 5 trong lớp >100 SV; gaokao & thi công chức cấm kính thông minh. CNN (chỉ xem tiêu đề/mở bài): "Test-obsessed Asia is ground zero".
- **Ý nghĩa:** Rủi ro an ninh thi tại trung tâm cũng tăng — không chỉ thi tại nhà.
- **Độ tin cậy:** Cao (RoW); TB (CNN – chỉ đọc được trích đoạn)

### [2025-04 / 2025-06] Cluely "cheat on everything" gọi $5.3M rồi $15M từ a16z
- **Nguồn:** TechCrunch; The Verge; Wikipedia
- **URL:** https://techcrunch.com/2025/06/20/cluely-a-startup-that-helps-cheat-on-everything-raises-15m-from-a16z/ ; https://techcrunch.com/2025/04/21/columbia-student-suspended-over-interview-cheating-tool-raises-5-3m-to-cheat-on-everything/ ; https://www.theverge.com/ai-artificial-intelligence/654223/cheat-on-everything-ai
- **Ngày:** 2025-04-21; 2025-06-20
- **Dữ kiện chính:** Overlay AI ẩn trong cửa sổ trình duyệt hỗ trợ realtime khi phỏng vấn/thi/gọi bán hàng; founder bị Columbia đình chỉ 03/2025; Series A $15M do a16z dẫn. The Verge thử và cho rằng công cụ "didn't help me cheat on anything". Sau đó Cluely chuyển định vị thành AI meeting assistant (Wikipedia).
- **Ý nghĩa:** Vốn mạo hiểm sẵn sàng tài trợ công cụ "cheat" → tổ chức thi buộc khoá thiết bị/OS chặt hơn.
- **Độ tin cậy:** Cao

### [2025-03 → 2025-11] TOEFL Home Edition: huỷ điểm vì phần mềm trái phép; thị trường "thi hộ" công khai
- **Nguồn:** ETS (TOEFL Test Security); TOEFL Resources; Reddit
- **URL:** https://www.ets.org/toefl/institutions/ibt/about/test-security.html ; https://www.toeflresources.com/blog/toefl-score-cancelled-due-to-unauthorized-software-new-version/
- **Ngày:** 2025-03-22
- **Dữ kiện chính:** ETS: sinh trắc giọng nói, nhận diện khuôn mặt, wanding tại trung tâm; Home Edition dùng proctor người + AI, camera phụ bắt buộc. Có mẫu thư huỷ điểm vì "unauthorized software"; nhiều dịch vụ quảng cáo "thi hộ Home Edition" trên mạng.
- **Bổ sung:** ETS chi >$50 triệu/năm cho an ninh (https://www.ets.org/gre/score-users/about/test-security.html); ETS-Wheebox (Ấn Độ) xử lý gần 3 triệu bài thi online/năm trên AWS (AWS blog 2025-10-07, https://aws.amazon.com/blogs/media/ets-wheebox-enhances-online-exam-security-with-amazon-ivs-real-time-streaming/).
- **Ý nghĩa:** Cuộc đua vũ trang AI-cheat vs AI-proctor tiếp diễn ở thi tại nhà.
- **Độ tin cậy:** Cao (ETS); Thấp (các site quảng cáo thi hộ — chỉ dùng làm tín hiệu)

### [2025-06 → 11] Đại học Mỹ quay lại thi tại chỗ, blue book, vấn đáp
- **Nguồn:** The Tech (MIT); The Daily Cardinal (UW–Madison)
- **URL:** https://thetech.com/2025/06/26/2025-ase-changes ; https://www.dailycardinal.com/article/2025/11/blue-books-are-back-the-revival-of-pen-and-paper-exams
- **Ngày:** 2025-06-26; 2025-11-06
- **Dữ kiện chính:** MIT khoa Vật lý & Hoá khôi phục Advanced Standing Exams trực tiếp vì lo ngại LLM; UW–Madison và nhiều trường hồi sinh thi giấy blue book.
- **Ý nghĩa:** Đánh giá "trong lớp" quay về offline, trong khi thi chuẩn hoá quốc tế đi tiếp lên digital/remote — hai xu hướng song song.
- **Độ tin cậy:** TB (báo sinh viên, phản ánh đúng xu hướng được nhiều nguồn ghi nhận)

### E. Adaptive learning, AI hardware, sản phẩm luyện thi AI

### [2025-10] Squirrel AI vào TIME Best Inventions 2025 với "large adaptive model"
- **Nguồn:** TIME; Forbes; Business Next
- **URL:** https://time.com/collections/best-inventions-2025/7318298/squirrel-ai-intelligent-adaptive-learning-system/ ; https://www.forbes.com/sites/forbeschina/2025/02/18/derek-li-and-squirrel-ai-aim-to-lead-the-future-of-ai-driven-education/
- **Ngày:** 2025-10-09
- **Dữ kiện chính:** "Large adaptive model" kết hợp hệ AI chuyên giáo dục, do giáo viên/HS Pre-K–12 huấn luyện & đánh giá; >3.000 địa điểm; Business Next (TW): doanh thu năm ~$1.5 tỷ, cân nhắc IPO 2027 (Nasdaq/HK).
- **Ý nghĩa:** Adaptive learning + trung tâm vật lý vẫn là mô hình kinh doanh lớn ở TQ.
- **Độ tin cậy:** TB (TIME/Forbes cao; số doanh thu $1.5 tỷ chưa kiểm chứng)

### [2025-09 → 2026-02] AI learning tablet TQ: iFlytek bứt phá nhưng thị trường chậm lại
- **Nguồn:** IDC (qua Sina/QbitAI); CIW
- **URL:** https://finance.sina.com.cn/roll/2025-09-05/doc-infpmkhh5959849.shtml ; https://www.ciw.news/p/iflyteks-ai-tutor-doubled-revenue
- **Ngày:** 2025-09-04/05
- **Dữ kiện chính:** IDC: Q2/2025 TQ xuất 1.54 triệu learning tablet (+44.6% YoY); iFlytek số 1 về doanh số lần đầu từ 2019; doanh thu learning machine +104% H1/2025, lợi nhuận gộp +116%; ~2.000 điểm bán trải nghiệm.
- **Bổ sung:** RUNTO (OFweek, 2026-02-27, https://display.ofweek.com/2026-02/ART-230001-8120-30681702.html): cả năm 2025 chỉ 6.321 triệu máy (+6.7%), 19.91 tỷ NDT (+4.5%) do nền cao vì trợ giá 2024, trợ giá rút dần, chiến tranh giá, và tablet đa dụng có AI "chia khách".
- **Ý nghĩa:** "AI tutor trong thiết bị" thắng ở TQ nhờ thương hiệu AI + kênh bán lẻ, nhưng thiết bị chuyên dụng đang bị AI đa dụng ăn mòn.
- **Độ tin cậy:** TB–Cao

### [2026-02] Youdao FY2025: thiết bị −18.2%, AI subscription ~RMB400M (+>50%)
- **Nguồn:** Youdao (SEC/PR Newswire); Motley Fool transcript
- **URL:** https://www.prnewswire.com/news-releases/youdao-reports-fourth-quarter-and-fiscal-year-2025-unaudited-financial-results-302684699.html ; https://www.fool.com/earnings/call-transcripts/2026/05/21/youdao-dao-q4-2025-earnings-transcript/
- **Ngày:** 2026-02-11
- **Dữ kiện chính:** Tổng doanh thu 2025 RMB5.9 tỷ; smart devices RMB739.6M (−18.2%); learning services RMB2.6 tỷ (−4.2%); Q4 learning services RMB727.2M (+17.7%) nhờ "AI-driven subscription services"; doanh số AI subscription Q4 >RMB100M (+>80%), cả năm gần RMB400M (+>50%).
- **Ý nghĩa:** Doanh thu dịch từ phần cứng sang subscription AI phần mềm.
- **Độ tin cậy:** Cao

### [2025-07] PhysicsWallah ra Aryabhata 1.0 — SLM 7B chuyên toán JEE
- **Nguồn:** Business Standard; arXiv 2508.08665; Hugging Face
- **URL:** https://www.business-standard.com/companies/start-ups/physicswallah-launches-ai-model-aryabhata-1-0-125072201347_1.html ; https://arxiv.org/html/2508.08665v1
- **Ngày:** 2025-07-22
- **Dữ kiện chính:** Model 7B tối ưu cho JEE Mains, chi phí suy luận thấp; Aryabhata 2 post-train từ GPT-OSS-20B bằng RL cho JEE/NEET; PW AI Guru giải đáp bằng text/giọng/ảnh (Hindi/English/Hinglish).
- **Ý nghĩa:** Công ty luyện thi lớn tự xây "exam-specific small model" để giảm chi phí & tăng độ đúng — hướng đi khả thi với dữ liệu đề thi riêng.
- **Độ tin cậy:** TB–Cao

### [2025-09] ChinaTalk: Gauth (ByteDance) >2 triệu DAU đỉnh 2024 — "cheating app" xuất khẩu
- **Nguồn:** ChinaTalk
- **URL:** https://www.chinatalk.media/p/cheating-apps-chinas-latest-tech
- **Ngày:** 2025-09-08
- **Dữ kiện chính:** Gauth >2 triệu DAU đỉnh 2024; bản nội địa 豆包爱学 (Doubao Aixue) đỉnh ~800.000 DAU.
- **Ý nghĩa:** App "chụp ảnh – giải bài" AI phát triển mạnh ngoài TQ, cạnh tranh trực tiếp phân khúc homework/test-prep.
- **Độ tin cậy:** TB

### [2025-08] Hàn Quốc hạ cấp sách giáo khoa số AI (AIDT) sau 4 tháng
- **Nguồn:** Korea Herald; Straits Times; Rest of World
- **URL:** https://www.koreaherald.com/article/10546695 ; https://restofworld.org/2025/south-korea-ai-textbook/
- **Ngày:** 2025-08-04; 2025-10-15
- **Dữ kiện chính:** Quốc hội thông qua luật hạ AIDT từ "sách giáo khoa" xuống "tài liệu giáo dục"; chương trình bị rút sau 4 tháng vì phản ứng của giáo viên, HS, phụ huynh; kiểm toán (12/2025) chỉ ra lỗi thủ tục.
- **Ý nghĩa:** Triển khai AI giáo dục vội vàng, top-down có thể thất bại chính trị — cùng quốc gia lại đặt cược AI cho TOPIK 2029.
- **Độ tin cậy:** Cao

### [2025-10] Chegg cắt 45% nhân sự vì AI & mất traffic Google
- **Nguồn:** Reuters; CNBC
- **URL:** https://www.reuters.com/sustainability/boards-policy-regulation/hit-by-ai-edtech-firm-chegg-slashes-jobs-names-new-ceo-major-overhaul-2025-10-27/ ; https://www.cnbc.com/2025/10/27/chegg-slashes-45percent-of-workforce-blames-new-realities-of-ai.html
- **Ngày:** 2025-10-27 (trước đó cắt 22% ngày 2025-05-12)
- **Dữ kiện chính:** Cắt 388 vị trí (~45%); Dan Rosensweig trở lại làm CEO; doanh thu Q3/2025 giảm >40% YoY (Nasdaq/Zacks); cổ phiếu giảm ~99% từ đỉnh (Forbes).
- **Ý nghĩa:** Mô hình "kho lời giải/hỏi đáp" bị GenAI xoá sổ — cảnh báo cho app luyện thi dựa vào ngân hàng đáp án + SEO.
- **Độ tin cậy:** Cao

### F. Chi phí công nghệ & on-device

### [2026-09] Epoch AI: giá cho một mức năng lực AI giảm ~47%/quý (≈13x/năm)
- **Nguồn:** Epoch AI (Emberson & Roodman)
- **URL:** https://epoch.ai/publications/the-plunging-price-of-thought ; https://epochai.substack.com/p/how-fast-is-ai-getting-cheaper
- **Ngày:** 2026-09-22
- **Dữ kiện chính:** Từ 2023 giảm ~47%/quý (13×/năm) — nhanh gấp 4 lần giải trình tự DNA, 6 lần compute, 18 lần pin lithium; toán 50–52%/quý (16–19×/năm), puzzle 39–43%/quý; mức năng lực vừa đạt SOTA giảm 66%/quý (75×/năm), 2 năm sau còn 32%/quý (4.7×/năm). Trước đó (03/2025): giảm 9–900×/năm tuỳ benchmark; a16z (11/2024): ~10×/năm.
- **Bổ sung (nguồn Thấp–TB):** Gravity (https://gravity.fast/data/llm-api-price-history/, cập nhật 2026-10-09) đo token mức GPT-4 từ $37.50/triệu (gpt-4-0314, 10/2023) xuống $0.0575 (gpt-oss-20b trên DeepInfra) ≈ rẻ 652 lần; mức Gemini 2.5 Pro giảm 94% trong 12 tháng; median model mới của 11 lab: $0.75 input / $2.55 output mỗi triệu token.
- **Ý nghĩa:** Chi phí AI cho mỗi người học sẽ tiếp tục giảm mạnh tới 2029 → tính năng AI cao cấp hôm nay sẽ thành mặc định.
- **Độ tin cậy:** Cao

### [2025-04] Stanford AI Index 2025: chi phí mức GPT-3.5 giảm >280 lần trong ~18 tháng
- **Nguồn:** Stanford HAI
- **URL:** https://hai.stanford.edu/news/ai-index-2025-state-of-ai-in-10-charts
- **Ngày:** 2025-04-07
- **Dữ kiện chính:** $20/triệu token (11/2022) → $0.07/triệu token (10/2024, Gemini-1.5-Flash-8B); chi phí phần cứng giảm 30%/năm, hiệu suất năng lượng +40%/năm; open-weight thu hẹp khoảng cách với closed.
- **Ý nghĩa:** Xác nhận độc lập xu hướng giảm giá — unit economics app học cải thiện.
- **Độ tin cậy:** Cao

### [2025-09] On-device AI: Apple mở Foundation Models framework (iOS 26); Microsoft Phi-4 SLM
- **Nguồn:** Apple Newsroom; Apple Developer
- **URL:** https://www.apple.com/newsroom/2025/09/apples-foundation-models-framework-unlocks-new-intelligent-app-experiences/ ; https://developer.apple.com/documentation/foundationmodels
- **Ngày:** 2025-09-29 (giới thiệu WWDC25 06/2025)
- **Dữ kiện chính:** Dev truy cập model on-device của Apple Intelligence (guided generation, tool calling, streaming); có Private Cloud Compute khi cần năng lực lớn hơn; đã có app giáo dục offline thử nghiệm (GitHub).
- **Bổ sung:** Microsoft Phi-4-mini-reasoning (2025-04-30) tối ưu suy luận toán từng bước cho môi trường hạn chế; Phi Silica chạy trên NPU Windows (https://azure.microsoft.com/en-us/blog/one-year-of-phi-small-language-models-making-big-leaps-in-ai/).
- **Ý nghĩa:** Tính năng AI "miễn phí chi phí inference" (giải thích ngắn, sinh quiz, tóm tắt) chạy trên máy → giảm COGS, tăng privacy.
- **Độ tin cậy:** Cao

### G. Dự báo & đầu tư

### [2025-12 / 2026-07] HolonIQ: VC edtech 2025 ≈ $2.4–2.6 tỷ; H1/2026 $1 tỷ (−26%)
- **Nguồn:** HolonIQ
- **URL:** https://www.holoniq.com/notes/2026-global-education-outlook ; https://www.holoniq.com/notes/edtech-hits-2-6b-in-investment-as-the-market-stabilizes-bigger-bets-in-ai-and-workforce-training ; https://www.holoniq.com/notes/1b-in-edtech-venture-capital-to-date-funding-falls-short-of-last-years-midpoint-asia-mena-buck-the-trend
- **Ngày:** 2025-12-19; 2026-02-06; 2026-07-14
- **Dữ kiện chính:** Outlook 2026: VC 2025 $2.4B, ~360 thương vụ M&A, 8 IPO giáo dục, châu Âu chiếm gần nửa giá trị VC; 4 chủ đề 2026: "AI with accountability", "engagement as a performance signal"… Note 02/2026: $2.6B cho 2025. H1/2026: $1B (−26% YoY), Đông Á +37% số deal. Q1/2025: $410M (−35% YoY).
- **Ý nghĩa:** Vốn khan hiếm, chỉ chảy vào AI có outcome đo được — chuẩn đánh giá khắt khe hơn cho sản phẩm AI học tập.
- **Độ tin cậy:** Cao (lưu ý chênh lệch $2.4B vs $2.6B)

### [2025-08] Gartner Hype Cycle AI 2025: GenAI hướng về "trough of disillusionment"; AI agents tăng nhanh nhất
- **Nguồn:** Gartner (press release & tài liệu)
- **URL:** https://www.gartner.com/en/newsroom/press-releases/2025-08-05-gartner-hype-cycle-identifies-top-ai-innovations-in-2025 ; https://www.gartner.com/en/documents/6579402
- **Ngày:** 2025-06-11 (Hype Cycle AI); 2025-08-05 (press)
- **Dữ kiện chính:** "AI agents and AI-ready data are the two fastest advancing technologies"; trọng tâm chuyển từ hype GenAI sang AI-ready data, agents, AI engineering, ModelOps. Gartner Higher Ed 2026 (01–02/2026): "few institutions have yet seen tangible institutional returns at scale".
- **Ý nghĩa:** Giai đoạn 2026–2027 là "chứng minh ROI" — sản phẩm AI phải có số liệu outcome.
- **Độ tin cậy:** Cao (chỉ đọc được abstract/press, báo cáo đầy đủ trả phí)


---

## 3. Insight công nghệ

1. **"AI tutor" đã thành hàng phổ thông ngay trong 2025.** Claude Learning Mode (04→08/2025), ChatGPT Study Mode (07/2025), Gemini Guided Learning + Google AI Pro miễn phí cho sinh viên (08/2025), NotebookLM tạo flashcard/quiz (09/2025): tất cả đều miễn phí hoặc gần như miễn phí. App luyện thi không thể bán giá premium cho riêng tính năng "AI giải thích". Giá trị phải đến từ **chuẩn đề thi, dữ liệu dự đoán điểm và lộ trình học**.
2. **Hiệu quả của AI phân cực theo cách thiết kế, không theo model.** AI có guardrail sư phạm và cấu trúc cho kết quả tốt: Harvard (learning gain >2x), Nigeria (+0.31 SD), Tutor CoPilot (+4 đến +9 điểm %). Chatbot thả nổi cho kết quả xấu: Bastani (−17% khi thi không có AI), MIT ("cognitive debt"). RCT 2 năm của Khanmigo chỉ được +0.06–0.08 SD/năm vì học sinh ít dùng. → KPI cần đo là **điểm khi không có AI** (mock test độc lập), không phải điểm khi luyện có AI.
3. **Nút thắt là mức độ học sinh thực sự dùng, không phải năng lực model.** Chỉ ~15% học sinh có quyền truy cập Khanmigo thực sự dùng nó. Học sinh ở mức trung vị chỉ hỏi AI trong 17% số phiên có lỗi sai. Hướng đúng: AI **chủ động** xuất hiện đúng lúc (ngay sau lỗi sai), gắn với trạng thái kiến thức (knowledge state) của người học, kết hợp với các vòng lặp thói quen đã được chứng minh (Duolingo).
4. **Kỹ năng Nói là mảng có giá trị cao nhất.** Duolingo gọi Video Call là một trong những sản phẩm AI tiêu dùng thành công nhất và đưa nó xuống gói Super từ 2026. Speak được định giá 1 tỷ USD. gpt-realtime đã mở rộng rãi (GA). Bản thân các bài thi cũng tăng trọng số Nói/Viết: PTE thêm 2 dạng câu Nói, TOPIK 2029 cân nhắc mở rộng phần Viết/Nói. → Luyện Nói/Viết được AI chấm sát tiêu chí thật là tính năng nên ưu tiên.
5. **Các kỳ thi đang hội tụ về một mô hình:** thi trên máy, độ khó thích ứng (MST/CAT), thời gian ngắn hơn, quy về thang CEFR, chấm kết hợp AI và người. Lộ trình: GRE (2023), GMAT Focus (2023–24), Digital SAT (2024), ACT (2025), TOEFL (01/2026), HSK 3.0 (2026), TOPIK (2029). Mock test cố định và học tủ đề cũ mất giá; cần engine mô phỏng cơ chế chia module theo kết quả và thang CEFR.
6. **AI sinh đề (AIG) làm mất giá trị "kho đề cũ".** Duolingo English Test đã vận hành Item Factory. TOPIK 2029 sẽ dùng LLM để sinh đề, kiểm tra trùng với đề cũ và dự đoán độ khó, với lý do nêu rõ là "đề cũ tích tụ và thí sinh luyện theo khuôn mẫu". Lợi thế chuyển sang **khả năng sinh đề tương đương và hiệu chỉnh độ khó bằng dữ liệu người dùng (IRT)**.
7. **Lách điểm chấm AI đang bị phạt.** Pearson tự động phát hiện bài mẫu học thuộc (template) và thêm chấm người cho 7/22 dạng câu. Cách dạy "template" của trung tâm luyện thi trở thành rủi ro cho chính thí sinh. Đây là cơ hội định vị "luyện thật, không mẹo".
8. **An ninh thi là cuộc chạy đua AI gian lận vs AI phát hiện.**
   - Phía gian lận: kính AI (TQ nhập 2,5 triệu chiếc năm 2025, cho thuê 6–12 USD/ngày); Cluely gọi 15 triệu USD từ a16z; đường dây thi hộ (Nhật huỷ 803 kết quả TOEIC; TOPIK có nhiều vụ).
   - Phía phản ứng: tắt tính năng AI trên toàn quốc trong gaokao; chuyển đề sang máy (AP 2025 không lộ đề nào trước ngày thi); AI giám sát (detector của DET tốt hơn 1,7 lần, tỷ lệ báo nhầm 0,1%); thêm chấm người; nhiều đại học quay lại thi giấy.
   - Dù vậy thi tại nhà vẫn mở rộng: TOEFL Home Edition, HOELT của Anh ("fully remote"), TOPIK cấp thấp từ 2029.
9. **Chi phí AI trên mỗi người học giảm khoảng 13 lần/năm.** Epoch: −47%/quý. Stanford: rẻ đi 280 lần trong 18 tháng. AI chạy trên thiết bị (Apple Foundation Models, Phi) xoá chi phí inference cho tác vụ nhỏ. Nhưng Duolingo vẫn dự kiến biên lợi nhuận gộp giảm còn ~69% khi phổ cập AI → chi phí giảm không có nghĩa là miễn phí khi mở cho cả người dùng free. Nên phân luồng model: AI trên thiết bị/model nhỏ cho tác vụ đơn giản, model frontier cho chấm Nói/Viết.
10. **Lợi thế cạnh tranh (moat) chuyển sang dữ liệu và model nhỏ chuyên cho từng kỳ thi.** PhysicsWallah tự xây Aryabhata (7B, cho JEE). Squirrel AI có "large adaptive model". Riiid dùng dữ liệu tương tác để dự đoán điểm. Bên nào có dữ liệu bài làm theo đúng đề thi có thể fine-tune model nhỏ rẻ và chính xác hơn chatbot đa dụng. Điều này càng đúng với các ngôn ngữ ngoài Anh/Trung, nơi AI cho hiệu quả thấp hơn (OECD, Gašević).
11. **Bài học từ Chegg và máy học AI.** Sản phẩm "kho đáp án/hỏi đáp" và thiết bị chuyên dụng đang bị AI đa dụng ăn mòn: Chegg cắt 45% nhân sự, cổ phiếu −99%; máy học (learning tablet) TQ 2025 chỉ +6,7%; mảng thiết bị của Youdao −18,2%. Trong khi đó **gói thuê bao AI dạng phần mềm** lại tăng (Youdao gần 400 triệu NDT, +>50%).
12. **Chính sách và dòng vốn chuyển sang đòi "chứng minh kết quả học".** OECD DEO 2026; Brookings (rủi ro lấn át lợi ích); WEF 2026 (teo nhận thức); Gartner (GenAI đi vào vùng vỡ mộng, ít nơi thấy ROI ở quy mô lớn); HolonIQ (vốn VC 2025 2,4–2,6 tỷ USD, H1/2026 −26%, chủ đề "AI with accountability"). Hàn Quốc rút sách giáo khoa AI sau 4 tháng cho thấy triển khai AI vội vàng có thể gặp phản ứng chính trị.
13. **Dự báo 2027–2029 (suy luận từ các nguồn trên, mức tin cậy TB):**
    - **2027:** phần lớn kỳ thi ngôn ngữ lớn có bản thi máy/adaptive. TOPIK chốt khung mới (06/2027) và kế hoạch hệ thống (ISP). JLPT có thể tăng số kỳ thi (đang cân nhắc cho FY2027). AI tutor "chủ động trong luồng bài tập" thay dần chat tự do (theo hướng Khan đang thí điểm).
    - **2028:** chấm Nói/Viết bằng AI, người kiểm tra lần cuối, trở thành chuẩn chung. Chi phí AI ở mức "GPT-4o" rẻ thêm 1–2 bậc độ lớn nếu tốc độ 13 lần/năm của Epoch được duy trì → gia sư giọng nói realtime thành tính năng mặc định, kể cả ở gói free.
    - **2029:** TOPIK áp dụng AI sinh đề, AI chấm sơ bộ, thi tại nhà cho cấp thấp. Số thí sinh TOPIK hướng tới >1 triệu vào 2030 (dự báo của Bộ Giáo dục Hàn). Thi tại nhà có AI giám sát (nhận diện khuôn mặt, theo dõi ánh mắt) phổ biến cho các bài thi không dùng xét visa. Cuộc đua kính AI vs phát hiện thiết bị tiếp diễn ở trung tâm thi.
14. **Hàm ý cho test-prep (Migii JLPT/HSK/TOPIK):**
    - (a) Ưu tiên mock test adaptive và cập nhật theo thang CEFR/khung mới (HSK 3.0, TOPIK 2029).
    - (b) Làm AI chấm Nói/Viết theo rubric chính thức, chống học template.
    - (c) Đo kết quả khi "không có AI" để chứng minh hiệu quả thật.
    - (d) Tận dụng giá AI giảm và AI trên thiết bị để đưa AI vào cả gói free.
    - (e) Chuẩn bị nội dung cho thi tại nhà/thi trên máy.

---

## 4. Dữ kiện chưa xác minh / mâu thuẫn

- **Vốn VC edtech 2025 theo HolonIQ:** Outlook 2026 (12/2025) ghi **2,4 tỷ USD**, ghi chú 02/2026 ghi **2,6 tỷ USD**. Chênh do thời điểm chốt số; nên dùng 2,6 tỷ USD (bản sau) kèm chú thích.
- **"Khanmigo đạt 10 triệu học sinh" (03/2025):** chỉ thấy trên Aitopianism (nguồn thứ cấp, Thấp). Số chính thức của Khan Academy (04/2026) chỉ có 108 triệu lượt tương tác và ~15% học sinh thực sự dùng. Không nên dùng con số 10 triệu.
- **Meta-analysis về ChatGPT (Wang & Fan, Humanities & Social Sciences Communications, 2025) đã bị rút bài.** Mọi trích dẫn kiểu "ChatGPT cải thiện kết quả học tập" từ bài này không còn giá trị.
- **"Your Brain on ChatGPT" (MIT):** là preprint arXiv, mẫu 54 người (18 người ở phiên 4), chưa qua bình duyệt. Con số "80% không nhớ bài mình viết" do Schleicher trích tại hội nghị OECD, tôi chỉ thấy qua bài tường thuật thứ cấp và chưa đối chiếu với bảng số liệu gốc.
- **"Japan halts JLPT exams after cheating scandal" (Dimsum Daily, 02/2025):** chỉ thấy trên một trang tin Hồng Kông độ tin cậy thấp, không có xác nhận từ Japan Foundation/JEES → **chưa xác minh**.
- **HSK 3.0 mở thi toàn cầu ngày 13/12/2026:** chỉ thấy qua HSKStory (dẫn lại CTI); chưa đọc được thông báo gốc trên chinesetest.cn.
- **JLPT tăng số kỳ thi từ FY2027:** nguồn là Coto Academy (trường tiếng Nhật), mô tả ở mức "đang cân nhắc"; chưa có thông báo chính thức của JEES/Japan Foundation.
- **Squirrel AI doanh thu ~1,5 tỷ USD/năm và kỷ lục Guinness:** lấy từ Business Next và EIN Presswire (thông cáo trả phí), độ tin cậy Thấp/TB.
- **Giá API theo Gravity.fast:** nguồn đơn lẻ, tự đo; con số "rẻ 652 lần" phụ thuộc vào việc chọn model open-weight trên DeepInfra. Ba nguồn Gravity, Epoch (13 lần/năm) và Stanford (280 lần trong 18 tháng) cùng chiều giảm nhưng dùng thước đo khác nhau, không so trực tiếp được.
- **NYT (01/2026) về lỗ hổng Digital SAT và CNN (06/2026) về kính AI ở châu Á:** chỉ đọc được trích đoạn (bị paywall/chặn truy cập), nội dung chi tiết chưa xác minh.
- **Cluely:** sau vòng gọi vốn a16z đã chuyển định vị thành "AI meeting assistant" (theo Wikipedia). Chưa có số liệu về mức độ dùng thực tế để gian lận thi; The Verge dùng thử và thấy công cụ không hiệu quả.
- **Praktika Series A:** TechCrunch ghi 35,5 triệu USD; FinSMEs ghi 32,5 triệu Series A cộng 2,5 triệu seed. Chênh do cách tính.
- **Anthropic Education Report:** cùng một báo cáo ghi tỷ lệ hội thoại ngành Khoa học máy tính là 36,8% ở phần tóm tắt và 38,6% ở thân bài.
- **Nghiên cứu về AI luyện Nói (2025):** phần lớn quy mô nhỏ, bán thực nghiệm (quasi-experimental), tạp chí chất lượng không đều. Chưa có RCT lớn tương đương Harvard/World Bank cho kỹ năng Nói.
- **Gartner:** chỉ đọc được thông cáo báo chí/tóm tắt; các nhận định chi tiết về giáo dục trong Hype Cycle for Higher Education 2025/2026 nằm sau paywall.

---

## Related Documents
- [[reports/yearly/2026-bo-test-prep-toan-cau-cong-nghe-du-bao-2027-2029.md]] — báo cáo tổng hợp sử dụng dữ liệu này
