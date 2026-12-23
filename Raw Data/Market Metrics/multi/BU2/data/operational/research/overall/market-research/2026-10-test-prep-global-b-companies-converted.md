# Chủ đề B — Kết quả kinh doanh & mô hình của các doanh nghiệp test-prep / language-learning lớn toàn cầu (10/2023 → 10/2026): ai thắng, ai thua, vì sao (tác động của AI)

- **Phạm vi:** Doanh nghiệp luyện thi & học ngoại ngữ toàn cầu (Mỹ/Anh/Úc, Ấn Độ, Trung Quốc, Hàn/Nhật, AI tutor startups, Big AI labs vào giáo dục). Mốc thời gian 10/2023 → 10/2026.
- **Ngày crawl:** 2026-10-09
- **Công cụ & số truy vấn:** Exa (agent-reach) chạy được 1 truy vấn rồi bị **rate-limit HTTP 429** (22 truy vấn song song thất bại) → chuyển sang WebSearch: **42 truy vấn** khác nhau; đọc bài gốc qua Jina Reader: **7 tài liệu** (Duolingo Q4/FY2025 shareholder letter trên SEC, Duolingo Q2 2026 shareholder letter trên SEC (qua Exa), Duolingo IR press release, IDP FY26 results, NAO report về British Council, Poets&Quants/WSJ về ETS, TechCrunch về Unacademy).
- **Quy ước độ tin cậy:** **Cao** = IR/SEC/ASX/RNS/báo cáo chính phủ hoặc Reuters/Bloomberg/TechCrunch/CNBC đọc trực tiếp hoặc qua snippet khớp nhiều nguồn; **TB** = báo uy tín nhưng chỉ thấy qua snippet/tóm tắt, hoặc báo chuyên ngành; **Thấp** = aggregator, tracker, blog, nguồn đơn lẻ.
- Số liệu giữ nguyên theo nguồn (USD/GBP/AUD/INR/RMB/KRW), không làm tròn lại.

---

## 1. Scorecard doanh nghiệp

| Công ty | Chỉ số chính 2023 → 2025/2026 | Xu hướng | Nguyên nhân chính | URL |
|---|---|---|---|---|
| **Duolingo** | Revenue FY2024 $748.0M → FY2025 $1,037.6M (+39%); DAU Q4/24 40.5M → Q4/25 52.7M → Q2/26 58.7M (+23%); paid subs 9.5M → 12.2M → 12.7M; Q2/26 revenue $298.5M (+18%) nhưng bookings chỉ +8%; FY2026 guide bookings +10–12%, adj. EBITDA margin ~26.5%; cổ phiếu mất ~70–80% từ đỉnh 05/2025 | Doanh thu ↑, user ↑, **định giá ↓↓** | Gamification + freemium + AI giảm chi phí nội dung (148 khoá học AI); nhưng backlash "AI-first", lo ngại LLM thay thế app học ngôn ngữ (demo GPT-5), chuyển chiến lược "user growth > monetization", chi phí AI kéo gross margin xuống ~69% | https://www.sec.gov/Archives/edgar/data/1562088/000162828026012246/q4fy25duolingo12-31x25shar.htm |
| **Chegg** | Revenue FY2025 $376.9M (−39%); Q2/26 $51.8M (−51%); subs Q1/25 3.2M (−31%), Q2/25 2.6M (−40%); cắt 22% (05/2025) + 45% (10/2025) nhân sự; cổ phiếu −99% từ đỉnh | ↓↓↓ | ChatGPT (từ 03/2023) + Google AI Overviews lấy traffic; mô hình "homework answers" bị LLM miễn phí thay thế hoàn toàn | https://www.businesswire.com/news/home/20260209620934/en/Chegg-Reports-2025-Fourth-Quarter-and-Full-Year-Financial-Results/ |
| **Pearson** | FY2025 sales +4%, adj. op profit £614M (+6%); PTE revenue flat năm 2025 (thị trường −~15%); H1/2026 ELL −3% do PTE | Group ↑ nhẹ; **PTE ↓** | Tập đoàn đa dạng (assessment, enterprise, AI tools) bù cho test tiếng Anh bị visa caps | https://plc.pearson.com/sites/pearson-corp/files/annual-reports/pearson-2025-full-year-results-27-february-2026.pdf |
| **IDP Education (IELTS)** | Revenue FY25 A$882.2M (−14%) → FY26 A$795.4M (−9%); Language Testing volume FY25 −18% (India −50%), FY26 −8% (India −22%); cắt ~1,250 nhân sự (20%), venues IELTS ~1,500 → <600 | ↓↓ | Visa caps Úc/Canada/UK/US; dòng sinh viên Ấn Độ sụt; bù bằng tăng giá (yield +7%) | https://careers.idp.com/news/fy26research |
| **British Council** | Net loss 2024-25 £40.1M; lỗ luỹ kế −£184M từ 2020-21; free reserves −£111M; cắt 2,110 FTE (04/2021–01/2026); NAO: "high risk of insolvency" | ↓↓ | Thu nhập exams/teaching (gồm 1/3 IELTS) chịu áp lực, nợ vay FCDO £197M | https://www.nao.org.uk/wp-content/uploads/2026/06/investigation-into-the-financial-sustainability-of-the-british-council-summary.pdf |
| **ETS (TOEFL/GRE)** | Revenue 2018 $2.1B → 2024 $1.1B; net income 2024 $22.3M; GRE takers >350k (2020-21) → <200k (2024-25); >700 người bị layoff cuối 2025; cân nhắc bán GRE+TOEFL ~$500M; mua ACT (06/2026) | ↓ (tái cấu trúc) | Test-optional, DET cạnh tranh rẻ/nhanh, sinh viên quốc tế giảm | https://poetsandquants.com/2026/02/04/ets-mulls-selling-its-crown-jewels-gre-and-toefl-could-be-worth-500m/ |
| **Kaplan (Graham Holdings)** | Kaplan International 2025 tăng nhẹ; Q4/2025 −3% (−7% cc) do US Pathways | → / ↓ mảng quốc tế | Chính sách visa Mỹ với sinh viên quốc tế | https://www.sec.gov/Archives/edgar/data/104889/000162828026011405/ghc-20251231.htm |
| **Coursera + Udemy** | Sáp nhập all-stock ~$2.5B (12/2025), đóng 11/05/2026; pro forma revenue >$1.5B, synergy $115M | Hợp nhất phòng thủ | Áp lực AI lên khoá học nội dung tĩnh, cần quy mô | https://www.reworked.co/learning-development/coursera-closes-25b-udemy-merger/ |
| **Khan Academy (Khanmigo)** | 2.0M users SY24-25; Khanmigo for Teachers miễn phí, 180+ quốc gia (12/2025) nhờ Microsoft | ↑ (nonprofit) | AI tutor miễn phí được Big Tech tài trợ hạ tầng | https://www.annualreport.khanacademy.org/ |
| **Byju's** | Peak $22B (2022) → Prosus ghi giảm về 0 (06/2024); insolvency từ 2024; founder bị toà Mỹ buộc trả >$1.07B; lenders đàm phán 30% Aakash (06/2026) | ↓↓↓ (sụp đổ) | Tăng trưởng bằng sales/M&A vay nợ, quản trị yếu, hậu COVID học sinh quay lại offline | https://techcrunch.com/2024/06/24/prosus-zeroes-out-9-6-byjus-stake |
| **PhysicsWallah** | IPO 18/11/2025 (giá ₹109, mở ₹143.10–146); Q2 FY26 PAT ₹69.7 Cr (+~70%); Q1 FY27 revenue ₹1,053.95 Cr (+24.4%), lỗ ₹88.3 Cr; guide FY27 revenue +30% | ↑↑ | Giá rẻ + giáo viên "creator" + hybrid offline + AI doubt-solving (AI Guru…) giảm chi phí | https://yourstory.com/2026/08/physicswallah-q1-fy27-revenue-jumps-24-1054-crore-amid-88-crore-net-loss |
| **Unacademy** | Peak $3.5B (2021) → "<$500M" (12/2025) → upGrad mua all-stock (~$206M theo TechCrunch, 2026) | ↓↓ | Mất thị phần vì đối thủ giá rẻ, "complacent", học sinh về offline | https://techcrunch.com/2025/12/10/unacademys-founder-says-startup-is-now-worth-less-than-500m-confirms-ma-talks |
| **Allen Career Institute** | Tuyển sinh Kota 2024 giảm >30%; cắt lương 20–40% | ↓ | Kota mất sức hút, mở rộng quá nhanh, cạnh tranh online | https://the-ken.com/story/allen-career-institute-sours-on-kota-the-city-that-made-it-a-test-prep-behemoth/ |
| **Adda247 / Testbook** | Adda247 FY25 op. revenue ₹217.10 Cr (≈flat), lỗ ₹103.6 Cr; Testbook FY24 revenue ₹136.7 Cr, lỗ ₹84.9 Cr | → / lỗ | Test-prep thi công chức giá rẻ, cạnh tranh gắt | https://inc42.com/?p=532454 |
| **New Oriental** | FY2026 (kết thúc 05/2026) revenue $5,661.3M (+15.5%), op income +50.2%; overseas test prep Q1 FY26 chỉ +~1%, Q4 FY26 (gộp consulting) +~3.6% | Group ↑; **overseas test prep ↓ tốc độ** | Hồi phục sau Double Reduction nhờ K-12 enrichment & domestic test prep; du học Mỹ bị siết | https://www.sec.gov/Archives/edgar/data/0001372920/000119312526322173/d148153dex991.htm |
| **TAL** | FY2026 (kết thúc 02/2026) revenue $3,008.9M (+33.7%); Q1 FY27 $758.4M (+31.9%) | ↑↑ | Peiyou offline enrichment + learning devices (Xueda) | https://www.barchart.com/story/news/1468976/tal-education-group-announces-unaudited-financial-results-for-the-fourth-fiscal-quarter-and-the-fiscal-year-2026 |
| **Youdao** | 2025 revenue RMB5.9B (+5%), op profit RMB221.3M (+48.7%), AI subscription ~RMB400M (+>50%); Q2/26 learning services +20.9%, smart devices −31.5% | ↑ lợi nhuận; devices ↓ | Chuyển sang AI subscription + LLM riêng (Confucius); phần cứng học tập bị cạnh tranh | https://technode.global/prnasia/youdao-reports-second-quarter-2026-unaudited-financial-results/ |
| **Zuoyebang** | Dẫn đầu máy học AI TQ 2025, thị phần 28.8%; thị trường 2024 5.92M máy (+25.5%), 2025 >6.3M | ↑ | Thiết bị học AI là "kênh hợp pháp" sau Double Reduction | https://eu.36kr.com/en/p/3458913811355013 |
| **Megastudy (KR)** | 2025 op profit ~₩121B (−2.1%); Q1/26 revenue ₩236.5B (≈flat) | → / ↓ nhẹ | Dân số học sinh giảm (tỷ lệ sinh thấp) | https://en.fnnews.com/news/202507141336093027 |
| **Benesse (JP)** | Tư nhân hoá bởi EQT + gia đình sáng lập (TOB hoàn tất 04/03/2024, huỷ niêm yết 17/05/2024, 2,600 yên/cp) | ↓ (rút khỏi sàn) | Khoá học hàm thụ giảm học viên, dân số giảm | https://eqtgroup.com/news/2023/bpea-eqt-to-commence-tender-offer-to-privatize-benesse-holdings-inc-in-partnership-with-its-founding-family/ |
| **Riiid (Santa TOEIC, KR)** | Không có số doanh thu công khai; tracker ghi layoff 100 người (03/2026); được cho là đổi tên Socra AI | ↓ (Thấp) | AI tutor chuyên biệt bị LLM tổng quát làm mờ lợi thế | https://www.teamblind.com/layoffs/company/riiid |
| **Globee / abceed (JP)** | Niêm yết TSE Growth 07/2023; 3,164,000 users, 65,000 paid (02/2023); App Store: >5M cumulative | → | AI TOEIC app + nội dung sách bản quyền | https://finboard.jp/companies/JP:5575 |
| **Speak** | $20M @ $500M (06/2024) → $78M @ $1B (12/2024); được cho là >$100M annual revenue (11/2025, chưa xác minh) | ↑↑ | AI speaking tutor dựa trên OpenAI, giá $20/tháng | https://bnnbloomberg.ca/business/technology/2024/12/10/openai-backed-language-tutor-startup-doubles-value-to-1-billion |
| **Praktika** | Series A $35.5M (05/2024); ~$20M revenue 12 tháng, 1.2M MAU | ↑ | AI avatar tutor | https://techcrunch.com/2024/05/22/praktika-raises-35-5m-to-use-ai-avatars-to-make-learning-languages-feel-more-natural |
| **OpenAI / Google / Anthropic** | Study Mode (07/2025), Gemini Guided Learning (08/2025), free SAT tests (01/2026), free JEE Main tests (01/2026), Claude Learning mode (04/2025), ChatGPT Go free 12 tháng ở Ấn Độ (11/2025) | ↑↑ (người phá vỡ) | Phân phối miễn phí, hợp tác nội dung với chính các công ty test-prep (Princeton Review, PW, Careers360) | https://techcrunch.com/2026/01/28/google-turns-gemini-toward-indias-most-competitive-entrance-exam |

---

## 2. Danh sách tin (theo thời gian)

### [2023-05] Chegg mất ~48% vốn hoá trong 1 phiên vì ChatGPT
- **Nguồn:** CNBC; Fortune — https://www.cnbc.com/2023/05/02/chegg-drops-more-than-40percent-after-saying-chatgpt-is-killing-its-business.html ; https://www.cnbc.com/2023/05/02/chegg-ceo-chatgpt-stock-plunge-was-extraordinarily-overblown.html
- **Ngày:** 2023-05-02
- **Dữ kiện chính:** Cổ phiếu đóng cửa −48% ở $9.08 (AP). CEO Dan Rosensweig: từ tháng 3 có "significant spike" sinh viên dùng ChatGPT, ảnh hưởng tốc độ tăng khách hàng mới. Guidance quý kế $175–178M, thấp hơn consensus $193.6M. CEO gọi cú sập là "extraordinarily overblown".
- **Ý nghĩa:** Mốc đầu tiên thị trường định giá rủi ro "GenAI thay thế test-prep/homework help". Lời bào chữa của CEO sau đó tỏ ra sai.
- **Độ tin cậy:** Cao

### [2023-05] Pearson giảm 14–15% do lây lan từ Chegg, buộc phải công bố kế hoạch AI
- **Nguồn:** Bloomberg; interactive investor — https://www.bloomberg.com/news/articles/2023-05-09/pearson-outlines-ai-plans-after-chatgpt-share-price-jitters ; https://ii.co.uk/analysis-commentary/investors-pile-pearson-after-ai-causes-crash-ii527774
- **Ngày:** 2023-05-02 / 2023-05-09
- **Dữ kiện chính:** Pearson −14% xuống 762.60p. Pearson phản bác: "Chegg is a fundamentally different company", 4/5 lợi nhuận đến từ ngoài higher-ed. Một tuần sau công bố dùng AI tạo quiz/tóm tắt trong Pearson+.
- **Ý nghĩa:** Doanh nghiệp đa dạng (assessment/credential) được thị trường phân biệt với mô hình bán "đáp án".
- **Độ tin cậy:** Cao (Bloomberg tiêu đề) / TB (chi tiết từ snippet)

### [2023-11] EQT + gia đình sáng lập tư nhân hoá Benesse
- **Nguồn:** EQT; Business Wire — https://eqtgroup.com/news/2023/bpea-eqt-to-commence-tender-offer-to-privatize-benesse-holdings-inc-in-partnership-with-its-founding-family/ ; https://www.businesswire.com/news/home/20240304212177/en
- **Ngày:** 2023-11-10 (công bố); TOB hoàn tất 2024-03-04; huỷ niêm yết 2024-05-17
- **Dữ kiện chính:** Giá dự kiến 2,600 yên/cp, offeror Bloom 1 K.K. Lý do: tránh áp lực kết quả theo quý. Legal Business (dẫn Nikkei): khoá học hàm thụ gặp khó vì số học viên giảm.
- **Ý nghĩa:** Ông lớn giáo dục Nhật rút khỏi sàn để tái cấu trúc — tín hiệu mô hình print/hàm thụ hết thời.
- **Độ tin cậy:** Cao

### [2024-05] Praktika gọi Series A $35.5M cho AI avatar tutor
- **Nguồn:** TechCrunch — https://techcrunch.com/2024/05/22/praktika-raises-35-5m-to-use-ai-avatars-to-make-learning-languages-feel-more-natural
- **Ngày:** 2024-05-22
- **Dữ kiện chính:** Dẫn đầu bởi Blossom Capital, sau seed $2.5M. 1.2M MAU tại 100 quốc gia; revenue gần $20M trong 12 tháng.
- **Ý nghĩa:** AI-native conversation tutor đạt doanh thu 8 chữ số rất nhanh.
- **Độ tin cậy:** Cao

### [2024-06] Speak gọi $20M, định giá gấp đôi lên $500M
- **Nguồn:** TechCrunch — https://techcrunch.com/2024/06/20/language-learning-app-speak-nets-20m-doubles-valuation
- **Ngày:** 2024-06-20
- **Dữ kiện chính:** Series B extension do Buckley Ventures dẫn, có OpenAI Startup Fund, Khosla.
- **Ý nghĩa:** Vốn VC dồn vào AI speaking tutor.
- **Độ tin cậy:** Cao

### [2024-06] Prosus ghi giảm cổ phần Byju's về 0
- **Nguồn:** TechCrunch; Business Standard — https://techcrunch.com/2024/06/24/prosus-zeroes-out-9-6-byjus-stake ; https://www.business-standard.com/amp/companies/news/prosus-writes-off-9-6-stake-in-byju-s-marking-493-million-in-loss-124062400430_1.html
- **Ngày:** 2024-06-24
- **Dữ kiện chính:** 9.6% cổ phần từ $493M về 0; Byju's từng đạt đỉnh $22B (đầu 2022). Lý do: không đủ thông tin về "financial health, liabilities".
- **Ý nghĩa:** Biểu tượng sụp đổ của mô hình edtech tăng trưởng bằng sales/vay nợ.
- **Độ tin cậy:** Cao

### [2024] Allen (Kota) tuyển sinh giảm >30%, cắt lương 20–40%
- **Nguồn:** The Ken; Outlook Business — https://the-ken.com/story/allen-career-institute-sours-on-kota-the-city-that-made-it-a-test-prep-behemoth/ ; https://www.outlookbusiness.com/news/allen-career-institute-reduces-staff-salary-by-20-40-says-report
- **Ngày:** 2024 (giữa năm)
- **Dữ kiện chính:** Tuyển sinh Kota giảm >30% (ghi chú nội bộ: <80,000 so với 115,000). Hơn 4,000 giáo viên/nhân viên bị cắt lương 20–40%. Allen >200 campus, ~1/3 mới và nhiều điểm lỗ.
- **Ý nghĩa:** Mô hình coaching offline giá cao cũng không an toàn; cạnh tranh từ PW/online giá rẻ.
- **Độ tin cậy:** TB

### [2024-12] Speak đạt định giá $1B với vòng $78M
- **Nguồn:** BNN Bloomberg — https://bnnbloomberg.ca/business/technology/2024/12/10/openai-backed-language-tutor-startup-doubles-value-to-1-billion
- **Ngày:** 2024-12-10
- **Dữ kiện chính:** Accel dẫn, OpenAI Startup Fund, Khosla, YC tham gia; tổng huy động $162M; revenue "eight-figure"; giá $20/tháng hoặc $99/năm.
- **Ý nghĩa:** Unicorn AI tutor đầu tiên trong mảng ngôn ngữ, gắn chặt với OpenAI.
- **Độ tin cậy:** Cao

### [2025-02] Duolingo kết thúc 2024: DAU >40M (+51%), Max ~5% subscribers
- **Nguồn:** Duolingo IR — https://investors.duolingo.com/news-releases/news-release-details/duolingo-finishes-2024-51-daus-growth-more-40-million-daus-and
- **Ngày:** 2025-02-27
- **Dữ kiện chính:** DAU Q4/24 40.5M; bookings Q4 +42%; adj. EBITDA margin 2024 25.7%; Duolingo Max (gồm Video Call GenAI) ~5% subscribers; Family Plan 23%. Guide 2025 bookings +25%.
- **Ý nghĩa:** Đỉnh "AI tailwind" — AI vừa tăng engagement vừa tạo tier giá cao.
- **Độ tin cậy:** Cao

### [2025-02] Chegg kiện Google vì AI Overviews, mở strategic review
- **Nguồn:** Reuters (bản đăng lại); eWeek — https://www-web.itiger.com/news/2514016706 ; https://www.eweek.com/news/chegg-google-lawsuit/
- **Ngày:** 2025-02-24
- **Dữ kiện chính:** Kiện antitrust tại toà liên bang DC — vụ đầu tiên một công ty đơn lẻ kiện AI Overviews. Cùng ngày: Q4/2024 revenue −24%, thuê Goldman Sachs xem xét bán/tư nhân hoá. Google: AI Overviews gửi traffic tới "greater diversity of sites".
- **Ý nghĩa:** Không chỉ chatbot — **AI trong search** cắt đứt kênh SEO, nguồn acquisition chính của test-prep content.
- **Độ tin cậy:** Cao

### [2025-04] Anthropic ra mắt Claude for Education với Learning mode
- **Nguồn:** Anthropic; Engadget — https://www.anthropic.com/news/introducing-claude-for-education? ; https://engadget.com/ai/claudes-new-learning-mode-will-prompt-students-to-answer-questions-on-their-own-172057828.html
- **Ngày:** 2025-04-02
- **Dữ kiện chính:** Learning mode hỏi kiểu Socratic thay vì đưa đáp án; đối tác đầu: Northeastern, LSE, Champlain College; tích hợp Canvas (Instructure), Internet2.
- **Ý nghĩa:** Big AI labs định vị "AI dạy học" chứ không chỉ "AI trả lời" — xâm nhập trực tiếp vùng giá trị của tutoring.
- **Độ tin cậy:** Cao

### [2025-04] Duolingo "AI-first": thay contractor bằng AI, ra 148 khoá học do GenAI tạo
- **Nguồn:** FOX (syndicated) — https://www.fox29.com/news/duolingo-148-courses-ai
- **Ngày:** 2025-04 (bài không ghi ngày)
- **Dữ kiện chính:** Luis von Ahn: 100 khoá đầu mất ~12 năm, nay ~150 khoá mới trong ~1 năm; "gradually stop using contractors to do work that AI can handle".
- **Ý nghĩa:** AI giảm chi phí nội dung gần như về 0 — nhưng đồng thời tạo backlash thương hiệu (xem tin 06/2025).
- **Độ tin cậy:** TB

### [2025-05] Chegg cắt 22% nhân sự; subscribers Q1/25 −31% còn 3.2M
- **Nguồn:** Chegg 10-Q (SEC); CO/AI — https://www.sec.gov/Archives/edgar/data/1364954/000136495425000052/chgg-20250331.htm ; https://getcoai.com/news/edtech-takes-the-f-as-chegg-cuts-22-of-workforce-due-to-ai
- **Ngày:** 2025-05
- **Dữ kiện chính:** 248 người (22%); đóng văn phòng Mỹ/Canada; chi phí tái cấu trúc $34–38M; revenue Q1 giảm 30% còn $121M.
- **Ý nghĩa:** Traffic giảm kéo dài, không có dấu hiệu đảo chiều.
- **Độ tin cậy:** TB (layoff qua nguồn thứ cấp) / Cao (10-Q)

### [2025-06] Duolingo DAU tăng chậm lại; cổ phiếu giảm liên tiếp vì backlash "AI-first"
- **Nguồn:** Slashdot (dẫn Motley Fool, Jefferies) — https://tech.slashdot.org/story/25/06/28/2036249/
- **Ngày:** 2025-06-28
- **Dữ kiện chính:** Tăng trưởng DAU (dữ liệu bên thứ ba): 56% (02) → 53% (03) → 41% (04) → 40% (05) → 37% (06). Jefferies gắn với thông báo AI-first cuối 04/2025.
- **Ý nghĩa:** Người dùng consumer phản ứng tiêu cực với "AI thay người" — rủi ro thương hiệu thật.
- **Độ tin cậy:** Thấp–TB (aggregator, số liệu bên thứ ba)

### [2025-07] OpenAI ra Study Mode trong ChatGPT
- **Nguồn:** Michigan Public; DataNorth — https://www.michiganpublic.org/2025-08-06/so-long-study-guides-the-ai-industry-is-going-after-students ; https://datanorth.ai/news/openai-launches-study-mode
- **Ngày:** 2025-07-29
- **Dữ kiện chính:** Có cho Free/Plus/Pro/Team; hỏi gợi mở, gợi ý từng bước, đánh giá trình độ; OpenAI: ~1/4 tin nhắn của người dùng tuổi đại học liên quan việc học.
- **Ý nghĩa:** Tutoring cơ bản trở thành tính năng miễn phí của chatbot phổ thông → áp lực trực tiếp lên Chegg/Quizlet và app luyện thi.
- **Độ tin cậy:** TB

### [2025-08] Google ra Gemini Guided Learning + tặng 1 năm AI Pro cho sinh viên
- **Nguồn:** TechCrunch; Google blog — https://techcrunch.com/2025/08/06/google-takes-on-chatgpts-study-mode-with-new-guided-learning-tool-in-gemini/ ; https://blog.google/products-and-platforms/products/gemini/bringing-the-best-ai-to-university-students-in-europe-the-middle-east-and-africa-at-no-cost/
- **Ngày:** 2025-08-06 (sau mở rộng EMEA 10/2025)
- **Dữ kiện chính:** Xây trên LearnLM; AI Pro miễn phí 1 năm cho sinh viên Mỹ, **Nhật, Indonesia, Hàn**, Brazil; sau đó Ai Cập, Ả Rập Xê Út, châu Âu/Trung Đông/châu Phi.
- **Ý nghĩa:** Big Tech dùng trợ giá để chiếm người học trẻ — đúng tệp khách hàng của app luyện thi châu Á.
- **Độ tin cậy:** Cao

### [2025-08] Duolingo tăng >30% sau Q2/2025 rồi mất phần lớn vì demo GPT-5
- **Nguồn:** Yahoo Finance — https://finance.yahoo.com/news/duolingo-stock-soars-after-earnings-forfeits-roughly-half-its-gains-after-openai-gpt-5-demo-190748745.html
- **Ngày:** 2025-08-07
- **Dữ kiện chính:** Q2/25 revenue $252.3M (+41%); cổ phiếu +>30%, rồi demo GPT-5 tạo web app dạy tiếng Pháp trong ~3 phút xoá nửa mức tăng.
- **Ý nghĩa:** Thị trường coi LLM tổng quát là mối đe doạ hiện hữu với app học ngôn ngữ.
- **Độ tin cậy:** TB

### [2025-08] IDP FY25: revenue −14%, IELTS volume −18%, India −50%
- **Nguồn:** ASX announcement — https://announcements.asx.com.au/asxpdf/20250828/pdf/06ng8jm7xt8tv8.pdf ; Times Higher Education — https://www.timeshighereducation.com/node/735237
- **Ngày:** 2025-08-28
- **Dữ kiện chính:** Revenue A$882.2M (−14%); adj. EBIT −48% còn $119M; Student Placement −29%; India IELTS −50%, ngoài India +2%; visa Canada cấp −65%; FY26 dự kiến thị trường −20–30%.
- **Ý nghĩa:** Test-prep/test-provider cho du học bị **chính sách visa** đánh mạnh hơn cả AI.
- **Độ tin cậy:** Cao

### [2025-08] Doanh thu Duolingo English Test giảm (Q2/2025 −~8%)
- **Nguồn:** Michael Goodine blog (từ báo cáo Duolingo) — https://michaelgoodine.substack.com/p/news-roundup-august-7-to-23
- **Ngày:** 2025-08
- **Dữ kiện chính:** DET Q2/25 $10,088,000 vs $10,968,000 Q2/24; ước volume −~12%. Năm 2024 DET +10.7% lên $45,640,000. Cùng kỳ PTE H1 volume −~10%.
- **Ý nghĩa:** Ngay cả test "AI-native, rẻ" cũng không thoát suy giảm thị trường du học. (Q2/2026 DET $10,109K, ≈flat — SEC.)
- **Độ tin cậy:** TB

### [2025-10] Chegg cắt 45% nhân sự, Dan Rosensweig trở lại làm CEO, kết thúc strategic review
- **Nguồn:** Reuters (qua TradingView); Fortune; Chegg PR — https://my.tradingview.com/news/reuters.com%2C2025%3Anewsml_L4N3W81JU%3A0-hit-by-ai-edtech-firm-chegg-slashes-jobs-and-names-new-ceo-in-major-overhaul ; https://www.fortune.com/2025/10/28/chegg-layoffs-ceo-dan-rosensweig-poster-child-ai-slashing-staff-shares ; https://seekingalpha.com/pr/20280949-chegg-to-remain-a-standalone-public-company-to-maximize-shareholder-value
- **Ngày:** 2025-10-27
- **Dữ kiện chính:** 388 vị trí (~45%); nguyên nhân "new realities of AI and reduced traffic from Google"; chi phí $15–19M; giảm non-GAAP expenses 2026 $100–110M; không tìm được người mua → ở lại standalone.
- **Ý nghĩa:** Không ai muốn mua một tài sản test-prep/homework-help bị AI vô hiệu hoá.
- **Độ tin cậy:** Cao

### [2025-10] New Oriental Q1 FY26: overseas test prep chỉ +~1%, guidance giảm
- **Nguồn:** New Oriental 6-K (SEC); Motley Fool transcript — https://www.sec.gov/Archives/edgar/data/1372920/000119312525252528/d71238dex991.htm ; https://www.fool.com/earnings/call-transcripts/2025/10/28/new-oriental-edu-q1-2026-earnings-transcript
- **Ngày:** 2025-10-28
- **Dữ kiện chính:** Total revenue $1.523B (+6.1%); overseas test prep +~1%, overseas consulting +~2%; guidance quý sau có thể giảm low single-digit ở overseas; cổ phiếu −6–7% pre-market; mua lại $300M.
- **Ý nghĩa:** Luyện thi IELTS/TOEFL/GRE cho du học tại TQ chững lại do Mỹ siết sinh viên quốc tế.
- **Độ tin cậy:** Cao (6-K) / TB (guidance qua bên thứ ba)

### [2025-11] Duolingo Q3/2025: kết quả tốt nhưng cổ phiếu −~20–29% vì guidance và DAU hụt
- **Nguồn:** Duolingo 8-K; Sherwood — https://www.sec.gov/Archives/edgar/data/1562088/000162828025049514/q3fy25duolingo9-30x25share.htm ; https://www.sherwood.news/markets/duolingo-q3-2025-earnings-user-growth-miss-guidance
- **Ngày:** 2025-11-05/06
- **Dữ kiện chính:** Revenue +41%, bookings +33%, DAU +36% nhưng 50.5M vs kỳ vọng 51.1M; guide bookings Q4 $329.5–335.5M < $343.6M; JPM hạ target $465→$300.
- **Ý nghĩa:** Bắt đầu pivot "user growth & teaching quality > monetization ngắn hạn".
- **Độ tin cậy:** Cao (8-K) / TB (biến động giá)

### [2025-11] PhysicsWallah IPO, chào sàn +~34%
- **Nguồn:** 5paisa; TechCrunch (link) — https://www.5paisa.com/gujarati/news/physicswallah-ipo-listing ; https://techcrunch.com/2025/11/18/physics-wallah-enjoys-a-rosy-ipo-day-bucking-the-broader-slowdown-in-indian-edtech/
- **Ngày:** 2025-11-18
- **Dữ kiện chính:** Giá phát hành ₹109; mở ₹143.10, lên ₹146; IPO ₹3,480 Cr (fresh ₹3,100 Cr + OFS ₹380 Cr); subscribed 1.81x; FY25 lỗ ₹243.26 Cr (FY24 ₹1,131.13 Cr), EBITDA ₹193.20 Cr.
- **Ý nghĩa:** Mô hình giá rẻ + hybrid thắng trong khi Byju's/Unacademy sụp.
- **Độ tin cậy:** TB (giá niêm yết khớp nhiều nguồn)

### [2025-11] OpenAI tặng ChatGPT Go 12 tháng tại Ấn Độ; 5 lakh license cho trường học
- **Nguồn:** Storyboard18; Digit — https://www.storyboard18.com/amp/digital/chatgpt-go-goes-free-in-india-heres-why-and-how-to-get-it-83666.htm ; https://www.digit.in/news/general/openai-to-give-5-lakh-free-chatgpt-plus-accounts-to-students-and-teachers-in-india.html/amp/
- **Ngày:** 2025-11-04 (Go free); Learning Accelerator cùng giai đoạn
- **Dữ kiện chính:** Go thường ₹399/tháng; 500,000 license miễn phí phối hợp Bộ Giáo dục, AICTE; grant $500,000 cho IIT-Madras; bổ nhiệm Raghav Gupta (ex-Coursera) làm Head of Education India & APAC.
- **Ý nghĩa:** Thị trường test-prep lớn nhất thế giới (Ấn Độ) bị AI lab trợ giá trực tiếp.
- **Độ tin cậy:** TB

### [2025-11] Toà phá sản Mỹ buộc nhà sáng lập Byju's trả >$1.07B
- **Nguồn:** TechCrunch (link trong bài 12/2025) — https://techcrunch.com/2025/11/22/byjus-founder-to-appeal-u-s-court-order-to-pay-over-1b-in-bankruptcy-case/
- **Ngày:** 2025-11-22
- **Dữ kiện chính:** Liên quan khoản $533M bị chuyển khỏi đơn vị Mỹ; Raveendran kháng cáo.
- **Ý nghĩa:** Hệ quả pháp lý kéo dài của mô hình tăng trưởng bằng nợ.
- **Độ tin cậy:** TB (chỉ thấy tiêu đề/đoạn trích trong bài TechCrunch khác)

### [2025-12] PhysicsWallah Q2 FY26: PAT ₹69.7 Cr (+~70%), AI xử lý >100M câu hỏi
- **Nguồn:** Business Standard; Storyboard18 — https://www.business-standard.com/markets/news/physicswallah-share-price-nse-bse-q2-results-profit-revenue-buy-sell-hold-125120900176_1.html ; https://www.storyboard18.com/how-it-works/physicswallah-leans-into-ai-as-it-posts-70-rise-in-q2-profit-scales-offline-operations-85565.htm
- **Ngày:** 2025-12-09
- **Dữ kiện chính:** Revenue ₹1,051.2 Cr (+26%); AI Guru, AI Sahayak, NCERT Pitara… giải >100M câu hỏi; online >90% lượt ghi danh.
- **Ý nghĩa:** AI dùng để **giảm chi phí doubt-solving** thay vì thay thế giáo viên — cải thiện biên.
- **Độ tin cậy:** TB

### [2025-12] Unacademy: định giá "<$500M" (−85% từ đỉnh $3.5B), xác nhận M&A
- **Nguồn:** TechCrunch (đọc bài gốc) — https://techcrunch.com/2025/12/10/unacademys-founder-says-startup-is-now-worth-less-than-500m-confirms-ma-talks
- **Ngày:** 2025-12-10
- **Dữ kiện chính:** Munjal: "We got complacent", mất thị phần trong "game that we literally invented"; burn giảm từ ₹14B (2022) xuống <₹1.75B.
- **Ý nghĩa:** Edtech Ấn Độ thời COVID bị định giá lại mạnh; giá rẻ & hybrid thắng.
- **Độ tin cậy:** Cao

### [2025-12] Coursera mua Udemy (all-stock ~$2.5B)
- **Nguồn:** Yahoo Finance; Wamda — https://finance.yahoo.com/news/coursera-udemy-announce-2-5bn-081206433.html ; https://www.wamda.com/2025/12/coursera-udemy-agree-2-5-billion-stock-merger
- **Ngày:** 2025-12-17
- **Dữ kiện chính:** 0.8 cp Coursera/cp Udemy; 59/41; pro forma revenue >$1.5B; synergy $115M trong 24 tháng.
- **Ý nghĩa:** Nền tảng khoá học nội dung hợp nhất để sống sót trong "AI era".
- **Độ tin cậy:** Cao

### [2025-12] Khanmigo for Teachers có mặt 180+ quốc gia; 2.0M người dùng SY24-25
- **Nguồn:** Khan Academy blog & annual report — https://blog.khanacademy.org/?p=16634 ; https://www.annualreport.khanacademy.org/
- **Ngày:** 2025-12-04
- **Dữ kiện chính:** Miễn phí nhờ Microsoft tài trợ Azure; trước đây $4/tháng; ~nửa người dùng là giáo viên tự phát ở 70+ nước.
- **Ý nghĩa:** AI tutor phi lợi nhuận, miễn phí → đẩy giá trị thị trường tutoring cơ bản về 0.
- **Độ tin cậy:** TB (tự công bố)

### [2025-12/2026-02] ETS: >700 người bị layoff cuối 2025; doanh thu giảm một nửa so 2018
- **Nguồn:** Poets&Quants (dẫn WSJ; đọc bài gốc) — https://poetsandquants.com/2026/02/04/ets-mulls-selling-its-crown-jewels-gre-and-toefl-could-be-worth-500m/ ; Whiteboard Advisors — https://whiteboardadvisors.com/ets-downsizes-again-recent-acquisitions-signal-strategic-shift
- **Ngày:** cuối 2025 (layoff) / 2026-02-04 (bài)
- **Dữ kiện chính:** ETS 2024 revenue $1.1B, net income $22.3M (2018: $2.1B, $798.1M); GRE takers >350,000 (2020-21) → <200,000 (2024-25); TOEFL bị DET cạnh tranh "cheaper, faster, more flexible".
- **Ý nghĩa:** Test cũ, đắt, chậm mất thị phần vào test online/AI-proctored.
- **Độ tin cậy:** TB–Cao

### [2026-01] TOEFL iBT redesign có hiệu lực (adaptive, thang 1–6 CEFR)
- **Nguồn:** Magoosh — https://magoosh.com/toefl/toefl-test-dates ; ML IESL — https://mliesl.edu/contents/de/der-neue-toefl-ibt-2026alle-anderungen-die-sie-kennen-mussen/
- **Ngày:** 2026-01-21
- **Dữ kiện chính:** Reading/Listening multistage adaptive; thang 1–6 (bước 0.5) gắn CEFR, kèm điểm 0–120 trong giai đoạn chuyển tiếp.
- **Ý nghĩa:** ETS rút ngắn, số hoá test để cạnh tranh với DET/PTE.
- **Độ tin cậy:** TB (nguồn bên thứ ba)

### [2026-01] Gemini cung cấp SAT practice test full-length miễn phí (nội dung The Princeton Review)
- **Nguồn:** TechRadar — https://www.techradar.com/ai-platforms-assistants/gemini/gemini-now-offers-full-length-sat-practice-tests-for-free
- **Ngày:** 2026-01
- **Dữ kiện chính:** Gõ "I want to take a practice SAT test"; chấm & phân tích ngay, tạo study plan; Google hợp tác The Princeton Review; sẽ thêm các bài thi khác.
- **Ý nghĩa:** Mock test — sản phẩm lõi của test-prep — trở thành tính năng miễn phí của trợ lý AI; công ty test-prep lớn chọn làm **nhà cung cấp nội dung** cho Big Tech.
- **Độ tin cậy:** TB–Cao

### [2026-01] Gemini mở JEE Main mock test miễn phí (nội dung PhysicsWallah, Careers360)
- **Nguồn:** TechCrunch — https://techcrunch.com/2026/01/28/google-turns-gemini-toward-indias-most-competitive-entrance-exam
- **Ngày:** 2026-01-28
- **Dữ kiện chính:** Full-length JEE Main; nội dung vetted từ Physics Wallah & Careers360; mở rộng sang AI Mode in Search, Canvas.
- **Ý nghĩa:** Mô hình "Big Tech phân phối + test-prep cung cấp nội dung có kiểm định" đang hình thành.
- **Độ tin cậy:** Cao

### [2026-02] Chegg FY2025: revenue $376.9M (−39%), Skilling chiếm 18%
- **Nguồn:** Business Wire — https://www.businesswire.com/news/home/20260209620934/en/Chegg-Reports-2025-Fourth-Quarter-and-Full-Year-Financial-Results/
- **Ngày:** 2026-02-09
- **Dữ kiện chính:** Q4/25 revenue $72.7M (−49%); Skilling (Busuu + Chegg Skills) FY $68.7M (−7%); net loss $103.4M; subscription revenue giảm $223.8M do "reduced traffic which led to fewer subscribers"; nhận thông báo NYSE compliance.
- **Ý nghĩa:** Pivot sang "skilling" là phao cứu sinh; mảng học thuật gần như tan rã.
- **Độ tin cậy:** Cao

### [2026-02] Duolingo FY2025 >$1B revenue nhưng guidance 2026 yếu → cổ phiếu −~14–15%; Video Call chuyển xuống Super
- **Nguồn:** Duolingo Q4/FY2025 shareholder letter (SEC, đọc bài gốc); IR release; Yahoo Finance — https://www.sec.gov/Archives/edgar/data/1562088/000162828026012246/q4fy25duolingo12-31x25shar.htm ; https://investors.duolingo.com/news-releases/news-release-details/duolingo-reports-fourth-quarter-and-full-year-2025-results ; https://finance.yahoo.com/news/duolingo-shares-drop-sharply-guidance-160900927.html
- **Ngày:** 2026-02-26
- **Dữ kiện chính:** FY2025 revenue $1,037.6M (+39%); Q4 DAU 52.7M (+30%), paid subs 12.2M (+28%); FY2026 guide revenue $1,197–1,221M (+15–18%), bookings +10–12%, adj. EBITDA margin ~25%; gross margin ~69% "driven primarily by expanding access to AI-powered features for all users"; đưa Video Call vào Super (tiếp cận ~10x learners); mục tiêu 100M DAU trung hạn; buyback $400M. CEO: "advances in AI are fundamentally reshaping how people learn".
- **Ý nghĩa:** Leader thừa nhận AI conversation phải là **tính năng phổ thông**, không còn là tier premium — chấp nhận hy sinh biên lợi nhuận để giữ user trước LLM miễn phí.
- **Độ tin cậy:** Cao

### [2026-02] Pearson FY2025: sales +4%, PTE flat trong thị trường −15%
- **Nguồn:** Pearson 2025 Full Year Results — https://plc.pearson.com/sites/pearson-corp/files/annual-reports/pearson-2025-full-year-results-27-february-2026.pdf
- **Ngày:** 2026-02-27
- **Dữ kiện chính:** Adj. op profit £614M (+6%), margin 17.2%; Pearson VUE đổi tên Pearson Professional Assessments; PTE revenue flat vs volume toàn cầu −~15%; đối tác chiến lược Salesforce; guide 2026 mid-single-digit, adj. op profit £640–685M.
- **Ý nghĩa:** Doanh nghiệp assessment + enterprise skilling chống chịu tốt hơn test-prep thuần.
- **Độ tin cậy:** Cao

### [2026-02] WSJ: ETS cân nhắc bán GRE & TOEFL (~$500M)
- **Nguồn:** Poets&Quants (dẫn WSJ) — https://poetsandquants.com/2026/02/04/ets-mulls-selling-its-crown-jewels-gre-and-toefl-could-be-worth-500m/
- **Ngày:** 2026-02-04
- **Dữ kiện chính:** Người mua tiềm năng: Hillhouse, Nexus Capital, Veritas Capital, Martin Basiri (ApplyBoard). GMAC lỗ $6.8M năm 2024; GMAT volume toàn cầu −19% (2025).
- **Ý nghĩa:** Các "gatekeeper test" truyền thống bị định giá như tài sản suy thoái.
- **Độ tin cậy:** TB (nguồn ẩn danh qua WSJ)

### [2026-02] Youdao 2025: lợi nhuận hoạt động +48.7%, AI subscription ~RMB400M
- **Nguồn:** Yahoo Finance (call highlights); Barchart — https://finance.yahoo.com/news/youdao-q4-earnings-call-highlights-123542395.html ; https://www.barchart.com/story/news/149225/youdao-reports-fourth-quarter-and-fiscal-year-2025-unaudited-financial-results
- **Ngày:** 2026-02
- **Dữ kiện chính:** Revenue RMB5.9B (+5%); op profit RMB221.3M; lần đầu op cash flow dương cả năm (RMB55.2M); AI subscription gần RMB400M (+>50%); smart devices RMB739.6M, Q4 −26.6%.
- **Ý nghĩa:** "AI subscription" là động lực mới; phần cứng học tập không còn là lợi thế.
- **Độ tin cậy:** TB–Cao

### [2026-02] Thị trường máy học AI Trung Quốc 2025 >6.3M máy; Zuoyebang dẫn đầu 28.8%
- **Nguồn:** 36Kr; Rutab — https://eu.36kr.com/en/p/3458913811355013 ; https://rutab.net/b/hardware/2026/02/26/prodazhi-obuchayuschih-planshetov-v-kitae-prevysili-63-mln-shtuk-v-2025-godu.html
- **Ngày:** 2026-02-26
- **Dữ kiện chính:** 2024: 5.92M máy (+25.5%), ~19.06 tỷ NDT; Q1/2025 1.27M (+29.4%); 2025: Zuoyebang 28.8%, Xueda (TAL) 17.9%.
- **Ý nghĩa:** Sau Double Reduction, "AI learning device" trở thành mô hình chính của edtech TQ.
- **Độ tin cậy:** TB (36Kr) / Thấp (số 2025 một nguồn)

### [2026-03] upGrad ký term sheet mua 100% Unacademy (share swap)
- **Nguồn:** Medianama; Inc42 — https://www.medianama.com/2026/03/223-upgrad-term-sheet-unacademy-share-swap-deal/ ; https://inc42.com/buzz/upgrad-acquires-unacademy
- **Ngày:** 2026-03 (đóng ~6 tháng sau)
- **Dữ kiện chính:** Munjal ở lại CEO; có break fee; TechCrunch sau đó báo định giá ~₹19.55B (~$206M), −94% so đỉnh.
- **Ý nghĩa:** Hợp nhất giá thấp — kết cục điển hình của edtech COVID không có lợi thế chi phí.
- **Độ tin cậy:** TB

### [2026-03] Riiid (Santa TOEIC) — tracker ghi layoff 100 người, đổi tên Socra AI
- **Nguồn:** Blind layoffs tracker; VentureSquare — https://www.teamblind.com/layoffs/company/riiid ; https://www.venturesquare.net/zh/1082340/
- **Ngày:** 2026-03-18 (tracker)
- **Dữ kiện chính:** 100 người tại Hàn Quốc; VentureSquare: đổi tên Socra AI, mở rộng speaking/writing, xem xét lại IPO.
- **Ý nghĩa:** AI tutor chuyên biệt thế hệ đầu (adaptive ML) chịu áp lực khi LLM thương mại hoá.
- **Độ tin cậy:** Thấp (chưa có báo Hàn xác nhận)

### [2026-04] TAL FY2026: revenue $3,008.9M (+33.7%), op income $276.0M
- **Nguồn:** Barchart / TAL PR; SEC 6-K — https://www.barchart.com/story/news/1468976/tal-education-group-announces-unaudited-financial-results-for-the-fourth-fiscal-quarter-and-the-fiscal-year-2026 ; https://www.sec.gov/Archives/edgar/data/0001499620/000110465926047673/tm2612561d1_ex99-1.htm
- **Ngày:** 2026-04
- **Dữ kiện chính:** FY2025 $2,250.2M → FY2026 $3,008.9M; từ lỗ op −$3.2M sang lãi $276.0M; learning devices đóng góp tăng trưởng.
- **Ý nghĩa:** TQ hậu Double Reduction: enrichment offline + device AI hồi phục mạnh.
- **Độ tin cậy:** Cao

### [2026-05] Duolingo Q1/2026: DAU 56.5M (+21%), revenue $292.0M (+27%) nhưng cổ phiếu giảm
- **Nguồn:** Duolingo 8-K — https://www.sec.gov/Archives/edgar/data/0001562088/000162828026029790/q1fy26duolingo3-31x26share.htm
- **Ngày:** 2026-05-05
- **Dữ kiện chính:** Bookings $308.5M (+14%, +9% cc); adj. EBITDA $83.4M (28.6%); guide Q2 bookings ~+6%; Morgan Stanley target $100→$95, Evercore $114→$97.
- **Ý nghĩa:** Tăng trưởng user phục hồi nhưng monetization chậm do chủ động hạ paywall.
- **Độ tin cậy:** Cao (8-K) / TB (biến động giá)

### [2026-05] Chegg Q1/2026: revenue $63.3M (−48%), lần đầu lãi ròng sau 2 năm
- **Nguồn:** Chegg 8-K — https://www.sec.gov/Archives/edgar/data/0001364954/000136495426000045/a9901-financialresultsq120.htm
- **Ngày:** 2026-05
- **Dữ kiện chính:** Skilling $17.6M (+9%); Academic Services $45.7M.
- **Ý nghĩa:** Thu nhỏ triệt để để có lãi — "shrink to profitability".
- **Độ tin cậy:** Cao

### [2026-05] Coursera hoàn tất sáp nhập Udemy
- **Nguồn:** Reworked; Coursera 10-Q — https://www.reworked.co/learning-development/coursera-closes-25b-udemy-merger/ ; https://www.sec.gov/Archives/edgar/data/0001651562/000165156226000063/cour-20260630.htm
- **Ngày:** 2026-05-11 (cổ đông duyệt 2026-04-09)
- **Dữ kiện chính:** Udemy thành công ty con; tổng merger consideration kế toán $673.6M (khác con số $2.5B implied equity value).
- **Ý nghĩa:** Hợp nhất xong — quy mô là chiến lược phòng thủ trước AI.
- **Độ tin cậy:** Cao

### [2026-06] NAO: British Council "high risk of insolvency"
- **Nguồn:** National Audit Office (đọc bản gốc) — https://www.nao.org.uk/wp-content/uploads/2026/06/investigation-into-the-financial-sustainability-of-the-british-council-summary.pdf
- **Ngày:** 2026-06-17
- **Dữ kiện chính:** Lỗ luỹ kế −£184M từ 2020-21; khoản vay FCDO £197M; cắt 2,110 FTE; thu £129M từ bán mảng exams Ấn Độ; kế hoạch turnaround £306M lợi ích ròng tới 2029-30, đóng cửa 11 quốc gia; 85% thu nhập từ thương mại (dạy tiếng Anh & thi).
- **Ý nghĩa:** Một trong ba chủ sở hữu IELTS đang khủng hoảng tài chính.
- **Độ tin cậy:** Cao

### [2026-06] ETS mua ACT
- **Nguồn:** ETS newsroom; The PIE News; K-12 Dive — https://www.ets.org/newsroom/ets-acquires-act.html ; https://thepienews.com/ets-acquires-act-in-major-us-education-assessment-deal/ ; https://www.k12dive.com/news/ets-acquires-act-consolidating-two-testing-giants/824164/
- **Ngày:** 2026-06-30
- **Dữ kiện chính:** Mua từ Nexus Capital (Nexus mua ACT năm 2024); không công bố giá; Encoura không nằm trong deal; tiếp cận 35M người/năm; SAT 47% vs ACT 36% học sinh tốt nghiệp 2025 (WaPo qua THE).
- **Ý nghĩa:** Ngành testing hợp nhất để mở rộng sang workforce assessment.
- **Độ tin cậy:** Cao

### [2026-06/07] Byju's: lenders đàm phán lấy ~30% Aakash đổi lấy rút kiện
- **Nguồn:** DealStreetAsia; Inc42 — https://www.dealstreetasia.com/stories/byjus-lenders-aakash-settlement-486978/ ; https://inc42.com/buzz/byjus-inches-closer-to-resolving-aakash-dispute-after-creditors-nod/
- **Ngày:** 2026-06 (CoC chấp thuận; NCLT hoãn tới 18/08/2026)
- **Dữ kiện chính:** Aakash định giá ~$2B; >300 trung tâm, >5,000 giáo viên, revenue ~ $254M/năm; Manipal là cổ đông lớn nhất.
- **Ý nghĩa:** Tài sản còn giá trị duy nhất của Byju's là **chuỗi coaching offline** (Aakash).
- **Độ tin cậy:** TB

### [2026-07] Pearson H1/2026: English Language Learning −3% do PTE
- **Nguồn:** Pearson 2026 interim results — https://plc.pearson.com/sites/pearson-corp/files/2026-07/pearson-2026-interim-results-press-release-31-July-2026.pdf
- **Ngày:** 2026-07-31
- **Dữ kiện chính:** Group underlying +4%, adj. op profit £276M (+14%); PTE "market conditions have become more difficult"; headwind dự kiến kéo dài ngắn hạn; giữ guidance năm.
- **Ý nghĩa:** Thị trường test tiếng Anh du học vẫn suy giảm năm thứ 3.
- **Độ tin cậy:** Cao

### [2026-07] New Oriental FY2026: revenue $5,661.3M (+15.5%), overseas Q4 chỉ +~3.6%
- **Nguồn:** New Oriental 6-K — https://www.sec.gov/Archives/edgar/data/0001372920/000119312526322173/d148153dex991.htm
- **Ngày:** 2026-07-29
- **Dữ kiện chính:** Op income $643.3M (+50.2%); net profit $475M (+27.8%); domestic test prep (adult/đại học) +~29.1%; overseas (gộp test prep + consulting) Q4 +~3.6%, margin ~15%; East Buy cải thiện biên.
- **Ý nghĩa:** Luyện thi nội địa tăng mạnh, luyện thi du học yếu — dịch chuyển cơ cấu.
- **Độ tin cậy:** Cao (số group) / TB (chi tiết segment từ call summary)

### [2026-07] TAL Q1 FY27: revenue $758.4M (+31.9%)
- **Nguồn:** Barchart / TAL PR — https://www.barchart.com/story/news/3545369/tal-education-group-announces-unaudited-financial-results-for-the-first-fiscal-quarter-ended-may-31-2026
- **Ngày:** 2026-07-30
- **Dữ kiện chính:** Gross margin 57.8%; op income $137.2M; Peiyou offline & learning devices tăng hai chữ số; cổ phiếu +~12% pre-market.
- **Ý nghĩa:** TAL là "người thắng" rõ nhất trong nhóm TQ.
- **Độ tin cậy:** Cao

### [2026-08] Duolingo Q2/2026: DAU 58.7M (+23%), revenue $298.5M (+18%), bookings chỉ +8%
- **Nguồn:** Duolingo Q2/2026 shareholder letter (SEC, đọc qua Exa) — https://www.sec.gov/Archives/edgar/data/1562088/000162828026053299/q2fy26duolingo6-30x26share.htm
- **Ngày:** 2026-08-05
- **Dữ kiện chính:** Paid subs 12.7M (+17%); net income $33.2M (−26%); adj. EBITDA margin 25.9% (−530 bps); DET revenue $10,109K (flat); In-App Purchases −23%; FY2026 guide bookings $1,285M (+10.9%), revenue $1,207M (+16.3%), adj. EBITDA margin nâng lên ~26.5%.
- **Ý nghĩa:** Chiến lược "user growth trước" đang cho DAU tăng tốc lại, nhưng biên và bookings bị nén — chi phí của việc phổ cập AI features.
- **Độ tin cậy:** Cao

### [2026-08] Chegg Q2/2026: revenue $51.8M (−51%), guide Q3 $43.5M
- **Nguồn:** Barchart; Chegg 8-K — https://www.barchart.com/story/news/3692956/chegg-nysechgg-surprises-with-q2-cy2026-sales-but-stock-drops ; https://www.sec.gov/Archives/edgar/data/0001364954/000136495426000085/a9901-financialresultsq220.htm
- **Ngày:** 2026-08
- **Dữ kiện chính:** Skilling $17.5M (+2%), chiếm 34% revenue (từ 16%); Academic Services −61%; net loss $3.0M; guide Q3 thấp hơn kỳ vọng 9.9%.
- **Ý nghĩa:** Mảng học thuật tiếp tục sụp, skilling tăng chậm lại.
- **Độ tin cậy:** Cao

### [2026-08] IDP FY26: revenue A$795.4M (−9%), cắt 20% nhân sự, IELTS venues <600
- **Nguồn:** IDP (đọc bản gốc); ASX; Motley Fool AU — https://careers.idp.com/news/fy26research ; https://announcements.asx.com.au/asxpdf/20260820/pdf/072yxx53wv5608.pdf ; https://www.fool.com.au/2026/08/20/idp-education-posts-steep-fy26-profit-drop-but-stays-on-transformation-track/
- **Ngày:** 2026-08-20
- **Dữ kiện chính:** Language Testing volume −8% (India −22% vs thị trường −28%; ngoài India −3%); yield +7%; adj. EBIT A$122.9M (−7%); statutory profit A$13.3M (FY25 A$50.7M); 13 trung tâm IELTS mới ở TQ; FY27 dự kiến thị trường −20–30%; buyback $50M.
- **Ý nghĩa:** Thu hẹp mạng lưới, tăng giá, chuyển sang third-party model — kịch bản "harvest" của test du học.
- **Độ tin cậy:** Cao

### [2026-08] PhysicsWallah Q1 FY27: revenue ₹1,053.95 Cr (+24.4%), lỗ ₹88.3 Cr
- **Nguồn:** YourStory; Inc42 — https://yourstory.com/2026/08/physicswallah-q1-fy27-revenue-jumps-24-1054-crore-amid-88-crore-net-loss ; https://inc42.com/buzz/physicswallah-q1-revenue-crosses-%e2%82%b91000-cr-mark-loss-down-31-yoy/
- **Ngày:** 2026-08
- **Dữ kiện chính:** EBITDA ₹52 Cr (4.9%); offline ₹490 Cr (+14.5%); online K-12 ₹105 Cr (+88%); guide FY27 revenue +30%, EBITDA +100%; kỳ vọng PAT dương Q3 FY27; FY26 AI giải 90% doubts.
- **Ý nghĩa:** Người thắng ở Ấn Độ tiếp tục scale, dùng AI để giảm chi phí vận hành.
- **Độ tin cậy:** TB–Cao

### [2026-08] Youdao Q2/2026: learning services +20.9%, smart devices −31.5%, ra LLM Confucius 4
- **Nguồn:** TechNode / PR Newswire; MarketBeat — https://technode.global/prnasia/youdao-reports-second-quarter-2026-unaudited-financial-results/ ; https://www.marketbeat.com/instant-alerts/youdao-q2-earnings-call-highlights-2026-08-20/
- **Ngày:** 2026-08-20
- **Dữ kiện chính:** Revenue ~RMB1.5B (+3.5%); op profit kỷ lục RMB111.5M (quý lãi thứ 8 liên tiếp); AI subscription ~RMB100M/quý (+>20%, chậm hơn mức +40% của Q3/25).
- **Ý nghĩa:** AI subscription tăng nhưng đang chậm lại; thiết bị học tập suy giảm.
- **Độ tin cậy:** Cao (PR) / TB (số AI subs từ call summary)

### [Bổ sung] Kaplan International Q4/2025 −3% do US Pathways (visa Mỹ)
- **Nguồn:** Graham Holdings 10-K — https://www.sec.gov/Archives/edgar/data/104889/000162828026011405/ghc-20251231.htm
- **Ngày:** 2026-02 (10-K FY2025)
- **Dữ kiện chính:** KI cả năm 2025 tăng nhờ UK Professional & Singapore; giảm ở Pathways, Languages; Q4 −3% (−7% cc).
- **Ý nghĩa:** Mảng gắn với dòng du học Mỹ bị chính sách visa ảnh hưởng.
- **Độ tin cậy:** Cao

### [Bổ sung] Megastudy 2025 op profit ~₩121B (−2.1%); ngành chịu áp lực dân số
- **Nguồn:** FnNews; Quartr — https://en.fnnews.com/news/202507141336093027 ; https://quartr.com/events/megastudyedu-co-ltd-215200-q1-2026_FR2UCYa7
- **Ngày:** 2025-07 / 2026-02
- **Dữ kiện chính:** Q2/25 dự báo sales −3.5% còn ₩207B; Q1/26 revenue ₩236.5B (≈flat); nguyên nhân: dân số học sinh giảm, bất định chính sách AI digital textbook.
- **Ý nghĩa:** Test-prep Hàn Quốc chững vì nhân khẩu học hơn là vì AI.
- **Độ tin cậy:** TB

---

## 3. Pattern người thắng / người thua trong kỷ nguyên GenAI

1. **Thua nặng nhất: mô hình bán "đáp án/nội dung tĩnh" qua SEO** (Chegg, Course Hero): ChatGPT (2023) + Google AI Overviews (2025) cắt đồng thời cả *giá trị* (đáp án miễn phí) lẫn *kênh acquisition* (traffic search). Chegg: revenue −39% (2025), −51% (Q2/26), cổ phiếu −99%, không ai mua.
2. **Mock test / luyện đề cơ bản đang bị "hàng hoá hoá"**: Gemini cho SAT & JEE Main full-length miễn phí (01/2026); Study Mode, Guided Learning, Claude Learning mode biến tutoring Socratic thành tính năng miễn phí. Giá trị còn lại nằm ở **nội dung có kiểm định + dữ liệu đề chuẩn** — chính Princeton Review, PhysicsWallah, Careers360 trở thành nhà cung cấp nội dung cho Google.
3. **Thắng: nền tảng có thói quen hằng ngày + thương hiệu + quy mô user** (Duolingo DAU 40.5M → 58.7M). Nhưng ngay cả người thắng cũng phải **đưa AI conversation xuống tier rẻ hơn** (Video Call từ Max → Super), chấp nhận gross margin ~69% và bookings chỉ +8–11% — AI premium tier không giữ được giá lâu khi LLM miễn phí làm được tương tự.
4. **"AI-first" công khai có rủi ro thương hiệu**: memo thay contractor bằng AI của Duolingo trùng với DAU giảm tốc và cổ phiếu mất ~70–80% từ đỉnh. Bài học: dùng AI để tăng chất lượng/giảm chi phí *nội bộ*, truyền thông về *lợi ích người học*, không về cắt người.
5. **Thắng: mô hình giá rẻ + creator-teacher + hybrid offline, dùng AI để giảm chi phí vận hành** (PhysicsWallah: AI giải 90% doubts, >100M câu hỏi; revenue +24–30%, IPO thành công). Thua: edtech COVID tăng trưởng bằng sales/vay nợ/M&A, giá cao (Byju's về 0, Unacademy −94%).
6. **Ở TQ, sau Double Reduction, "AI learning device" + enrichment offline là người thắng** (TAL +33.7%, Zuoyebang 28.8% thị phần máy học, thị trường >6.3M máy/năm) — phần cứng là kênh hợp pháp, khó bị chatbot thay thế. Nhưng thiết bị không có AI khác biệt sẽ thua (Youdao devices −31.5%).
7. **AI subscription là dòng doanh thu mới nhưng tăng chậm dần** (Youdao AI subs +>50% năm 2025 → +>20% Q2/26). Monetize AI riêng lẻ khó bền khi giá AI tổng quát giảm.
8. **Test du học (IELTS/TOEFL/PTE/DET) bị chính sách visa đánh mạnh hơn AI**: IDP revenue −14% rồi −9%, India IELTS −50% rồi −22%; PTE flat/−3%; British Council nguy cơ vỡ nợ; ETS doanh thu giảm một nửa so 2018 và tính bán GRE/TOEFL. Kẻ sống sót: test **rẻ, nhanh, online, adaptive** (DET, TOEFL 2026 redesign) và nhà cung cấp tăng giá + cắt mạng lưới (IDP yield +7%, venues 1,500 → <600).
9. **Doanh nghiệp đa dạng hoá (assessment + enterprise/skilling) chống chịu tốt**: Pearson tăng +4% dù PTE yếu; Chegg phải pivot sang Skilling (34% revenue). Test-prep thuần đơn sản phẩm dễ tổn thương nhất.
10. **Hợp nhất/tư nhân hoá là phản ứng phòng thủ phổ biến**: Coursera+Udemy, ETS+PSI+ACT, upGrad+Unacademy, Benesse rời sàn, Byju's chỉ còn Aakash (offline) có giá trị.
11. **AI-native tutor startup gọi vốn tốt và có doanh thu thật** (Speak $1B, >$100M ARR theo báo cáo; Praktika ~$20M revenue) — nhưng phụ thuộc mô hình nền (OpenAI), và AI tutor thế hệ đầu (Riiid/Santa) có dấu hiệu tái cấu trúc khi lợi thế adaptive-ML bị LLM san phẳng.
12. **Nhân khẩu học là "headwind" độc lập với AI ở Hàn/Nhật** (Megastudy op profit −2.1%, Benesse hàm thụ giảm) — thị trường nội địa co lại buộc tìm tăng trưởng ở nước ngoài hoặc người lớn.

---

## 4. Dữ kiện chưa xác minh / mâu thuẫn

- **Exa bị rate-limit (HTTP 429)** sau truy vấn đầu → phần lớn dữ kiện lấy qua WebSearch (snippet + tóm tắt), chỉ 7 tài liệu được đọc bản gốc. Các mục ghi "TB" nên kiểm tra lại bản gốc trước khi trích dẫn chính thức.
- **Duolingo — biên độ giảm giá cổ phiếu**: 11/2025 các nguồn ghi −19% after-hours / −22% pre-market / −29% (Stock Track) / "nearly 30%"; 02/2026 ~−14–15%; Barron's (qua Slashdot) "−81% từ backlash 05/2025", Sherwood "−77% trong 1 năm", TIKR "−70% trong 1 năm". Chuỗi DAU growth 56%→37% (02–06/2025) là dữ liệu bên thứ ba, không phải số công bố.
- **Duolingo FY2026 guidance**: 02/2026 adj. EBITDA margin ~25% (shareholder letter) — Yahoo Finance ghi adj. EBITDA $302M; 05/2026 ~25.7%; 08/2026 nâng lên ~26.5% ($320M).
- **DET**: tỷ lệ giảm volume Q2/2025 (−12%) là ước tính của blogger, giả định giá cố định.
- **Chegg subscribers**: không tìm thấy số subscriber Q4/2025 trở đi (công ty đổi cách báo cáo). Ngày Rosensweig rời ghế CEO lần trước: 04/2024 vs 06/2024.
- **IDP**: FY25 revenue −14% (ASX) vs −15% (Capital Brief); FY26 revenue −9% (công ty) vs −11% (Motley Fool, base restated A$891.4M); adj. EBIT FY26 −7% (công ty) vs −3% (Motley Fool).
- **ETS**: năm ETS mua PSI chưa xác minh trực tiếp (snippet chỉ ghi "closed on January 25"). Một tóm tắt nói "Nexus also owns ETS" — mâu thuẫn với việc ETS là nonprofit; nhiều khả năng nhầm (Nexus sở hữu ACT từ 2024). Thông tin bán GRE/TOEFL ~$500M từ nguồn ẩn danh (WSJ), ETS chưa xác nhận. Chi tiết TOEFL 2026 lấy từ trang bên thứ ba.
- **PhysicsWallah FY25 revenue**: ₹2,886.64 Cr vs ₹3,039.09 Cr (khác định nghĩa?). Q1 FY26: "lỗ ₹127 Cr" (Inc42) vs "lãi ₹127 Cr" (Outlook Business) — nhiều khả năng là lỗ.
- **Unacademy**: định giá $300–400M (11/2025) vs "<$500M" (founder) vs ~$206M (deal cuối, TechCrunch); Airlearn có nằm trong deal hay không — các nguồn mâu thuẫn; ngày đóng deal chưa rõ.
- **Byju's**: kết quả phiên NCLT 18/08/2026 về thoả thuận Aakash chưa tìm thấy; án 6 tháng tù vì contempt tại Singapore chỉ thấy qua bản tóm tắt, cần đối chiếu hồ sơ toà; khoản vay $1B vs $1.2B.
- **Allen**: số tuyển sinh 131,000 → 81,000 vs 115,000 → <80,000. Không tìm thấy bằng chứng layoff 2025 (chỉ có cắt lương 2024).
- **Adda247 FY25**: op. revenue ₹217.10 Cr, lỗ ₹103.6 Cr (Inc42/MCA) vs ~₹240 Cr, lỗ ~₹70 Cr (CEO qua Startupfeed). Testbook chưa có số FY25.
- **Youdao**: không phải "first full-year profit" mà là lần đầu op cash flow dương cả năm; op profit RMB221.3M vs RMB220M; Q2/26 tăng trưởng revenue 3.5% (công ty) vs 9.25% (aggregator); số AI subscription Q2/26 (~RMB100M) chỉ từ call summary.
- **Zuoyebang**: thị phần 28.8% (cả năm 2025, Rutab) vs ~35% (đầu 2025, blog). Số thị trường 2025 >6.3M máy chỉ một nguồn thứ cấp.
- **New Oriental**: guidance FY27 "14–18%" chỉ từ headline bên thứ ba, chưa xác nhận trong PR; tin "EDU −9% vì cap sinh viên quốc tế (10/2024)" thực chất là EDU Holdings (Úc), **không phải** New Oriental.
- **Speak**: revenue $50M (12/2024, Multiples.vc) vs ">$100M annual revenue" (Forbes 11/2025, qua nguồn thứ cấp) vs "eight-figure" (Bloomberg 12/2024); tổng vốn $152M vs $162M. Không tìm thấy vòng gọi vốn 2025–2026.
- **ELSA**: Series C $23M (ngày 12/09, năm chưa xác minh — nhiều khả năng 2024); con số "ARR $84M 2025" từ trang template SWOT — **không đáng tin**. Praktika: $35.5M vs $32.5M vs €29.9M.
- **Riiid**: layoff 100 người (03/2026) chỉ từ tracker; việc đổi tên "Socra AI" từ một bài VentureSquare không rõ ngày; không có số doanh thu công khai.
- **Globee/abceed**: số user khác nhau theo nguồn (2M / 3.164M / >5M cumulative); không tìm thấy số tài chính 2024–2026 trong phiên crawl này.
- **Magoosh / Princeton Review**: không tìm thấy thương vụ M&A 2024–2025; doanh thu Magoosh $3.9M (GetLatka) vs $10M (Berkeley Haas). Không tìm được số liệu tài chính Princeton Review.
- **Quizlet**: tin "layoff 50%" chỉ từ review ẩn danh Glassdoor — không đáng tin.
- **Chưa cover được do giới hạn công cụ**: Squirrel AI (không có số 2025), ELSA/Praktika 2025–2026, Benesse kết quả sau tư nhân hoá, abceed tài chính, Duolingo Max adoption sau 2025, số liệu IELTS toàn cầu (Cambridge).

---

## Related Documents
- [[reports/yearly/2026-bo-test-prep-toan-cau-cong-nghe-du-bao-2027-2029.md]] — báo cáo tổng hợp sử dụng dữ liệu này
