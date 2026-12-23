# Reddit — bộ crawl tiếng nói người VN/ID/PH/MY/MM sang Nhật

> **Loại:** Handoff
> **Cập nhật:** 17/09/2026 | **Yêu cầu bởi:** Product Marketing - Trang
> Kéo bài Reddit thật (không phải tin tuyển dụng) của người **chuẩn bị sang / mới sang Nhật** từ năm nhóm ngôn ngữ, để nghiên cứu pain point visa · chi phí-nợ trước khi đi · khó khăn nơi làm việc · thích nghi xã hội.

---

## 1. Trạng thái: đã xong

| Chặng | Trạng thái |
|---|---|
| Dựng bộ công cụ (crawl + lọc + trợ lý chốt liên quan) | **Xong**, đã commit |
| Kéo dữ liệu vòng 1 + vòng 2 (446 cặp subreddit × truy vấn) | **Xong, không còn cặp lỗi** — 24.585 dòng thô |
| Lọc máy (≥5 bình luận · khử trùng · bỏ rao vặt · sàng chủ đề) | **Xong** — 5.782 bài qua sàng |
| Đọc tiêu đề + nội dung để chốt bài thật sự liên quan | **Xong** — 39 mẻ, đọc đủ 5.782 bài |
| Giao CSV + manifest cho Trang | **Sẵn sàng giao** |

Đường đi của tập dữ liệu: 24.585 dòng thô → 13.853 chủ đề riêng → 13.312 sau khử trùng (bỏ 11.273 bản trùng, tính cả trùng giữa các truy vấn) → 8.569 bài có ≥5 bình luận → bỏ 319 bài rao vặt → 5.782 bài qua sàng máy → **1.935 bài người đọc xác nhận đúng chủ đề**.

| Nhóm ngôn ngữ | Bài thô | ≥5 bình luận | Qua sàng máy | **Bài cuối** |
|---|---:|---:|---:|---:|
| English | 3.599 | 2.307 | 2.119 | **1.596** |
| Vietnamese | 14.883 | 3.903 | 2.989 | **212** |
| Filipino/Tagalog | 1.075 | 430 | 294 | **66** |
| Indonesian | 3.506 | 1.209 | 176 | **28** |
| Malay | 1.159 | 589 | 166 | **19** |
| Myanmar | 363 | 131 | 38 | **14** |
| **Tổng** | **24.585** | **8.569** | **5.782** | **1.935** |

**Chỉ nhóm tiếng Anh đạt mức "vài trăm bài" Trang đặt ra.** Năm nhóm còn lại không đạt — và đây là **kết quả thật của dữ liệu**, không phải crawl thiếu:

- **Vietnamese**: kéo được nhiều bài thô nhất (14.883) nhưng chỉ còn 212 bài. Người Việt bàn chuyện đi Nhật chủ yếu trên Facebook/TikTok/Zalo và các diễn đàn XKLĐ riêng; phần trên Reddit nằm lẫn trong bốn sub tổng hợp (r/TroChuyenLinhTinh, r/VietNamNation, r/vozforums, r/VietNam) mà nội dung áp đảo là chính trị – lịch sử – tâm sự tình cảm trong nước. Từ khoá "xuất khẩu lao động / du học Nhật" trúng rất nhiều bài chỉ **nhắc tên** Nhật trong một câu chửi hoặc một bài phân tích chính trị.
- **Indonesian / Malay**: hai nước này gần như không đi đường thực tập sinh – kỹ năng đặc định sang Nhật ở quy mô lớn; r/indonesia và các sub Malaysia nói về Nhật chủ yếu là **du lịch, mua sắm, anime**.
- **Filipino/Tagalog**: r/OFWs có dòng người đi Nhật thật (TITP, SSW, caregiver, English teacher) nhưng sub nhỏ; r/Philippines_Expats thì hầu hết là **người nước ngoài sống ở Philippines**, ngược chiều với đề tài.
- **Myanmar**: r/myanmar nhỏ, và phần lớn bài là tình hình trong nước sau đảo chính.

Đã theo đúng yêu cầu **"không hạ tiêu chuẩn relevance để đủ số"**: thà giao 14 bài Myanmar thật còn hơn 200 bài chỉ trúng từ khoá.

---

## 2. Bộ này gồm những gì

| Thành phần | Vị trí | Là gì |
|---|---|---|
| Kế hoạch crawl | [`config/reddit_voice_plans/japan_migration.json`](../config/reddit_voice_plans/japan_migration.json) | Danh sách nhóm ngôn ngữ → subreddit → truy vấn, **và** từ điển lọc (rao vặt + tín hiệu chủ đề). Thêm truy vấn = thêm một dòng ở đây, không sửa code |
| Kéo | [`scripts/reddit_voice_crawl.py`](../scripts/reddit_voice_crawl.py) | Chạy cả ma trận trong plan, giữ nguồn gốc từng dòng (ngôn ngữ / subreddit / truy vấn), ghi CSV thô + bảng thống kê từng cặp |
| Lọc | [`scripts/reddit_voice_filter.py`](../scripts/reddit_voice_filter.py) | Bốn chặng: ngưỡng bình luận → khử trùng lặp → bỏ rao vặt → sàng chủ đề. Mỗi bài rớt đều ghi rõ **rớt ở chặng nào, vì lý do gì** |
| Chốt liên quan | [`scripts/reddit_voice_review.py`](../scripts/reddit_voice_review.py) | `batches` cắt bài chờ đọc thành mẻ 150 bài (`review/batch_NN.md`, mỗi bài có tiêu đề + trích nội dung); `apply` gom `review/rejects_NN.txt` thành `relevance_verdicts.csv`. Chia mẻ **theo mã bài**, nên kéo thêm dữ liệu chỉ sinh mẻ mới, không làm hỏng phán quyết đã chốt |
| Kết quả | `Raw Data/Social Data/research_voice/ja/japan_migration_2026-09/` | Xem §4 |

Plan nằm trong `config/reddit_voice_plans/` (đã khai vào `exclude_globs` của `config/agnostic_tokens.json`): một kế hoạch nghiên cứu **buộc phải** gọi tên thị trường và chủ đề, nên nó không chịu luật "tầng dùng chung không mang token riêng".

---

## 3. Vì sao không lấy thẳng từ Reddit

Từ mạng chạy script, `www.reddit.com/*.json` và `old.reddit.com` đều trả **403 "blocked by network security"**. Đã thử hết bốn đường trước khi đổi nguồn:

1. `requests` thẳng, đủ loại User-Agent → 403;
2. Trình duyệt thật (Playwright Chromium, có giao diện, có phiên) → trang subreddit mở được 200, nhưng **đường `.json` vẫn 403**, và sau vài lượt thì trang tìm kiếm cũng bị chặn theo;
3. `fetch` **trong chính trang Reddit đã mở** (cùng nguồn, có cookie) → 403;
4. `old.reddit.com/r/.../search` → bị đá sang trang đăng nhập.

Nguồn đang dùng: **Arctic Shift** (`arctic-shift.photon-reddit.com`) — kho lưu trữ Reddit công khai dành cho nghiên cứu, có tìm toàn văn **cả tiêu đề lẫn nội dung** bài. Repo đã dùng nguồn này ở nhánh xu hướng thị trường (xem ghi chú PullPush đã chết trong `.claude/rules/commands-cookbook.md`).

**Hai điều phải nhớ khi đọc số:**

- `num_comments` là con số **tại lúc kho lưu trữ chụp bài** (cột `retrieved_utc` cho biết lúc nào), không phải số bình luận hiện tại → bài rất mới có thể bị đếm thiếu, và ngưỡng "≥5 bình luận" vì thế hơi chặt với bài mới.
- Bộ đo nhịp của kho trả lỗi `422 "Timeout. Maybe slow down a bit"` **ngay sau 0,3 giây** — đó là chặn nhịp, không phải truy vấn chạy lâu. Lùi ngắn thì lần thử nào cũng dội lại; script chờ trọn 8 giây (`THROTTLE_COOLDOWN`) nên tỉ lệ hỏng tụt từ 28/47 cặp xuống 6/50. **Đừng tăng `--workers` quá 2**: 8 luồng làm hỏng 29/31 cặp.

---

## 4. File kết quả

Trong `Raw Data/Social Data/research_voice/ja/japan_migration_2026-09/`:

| File | Nội dung | Dung lượng |
|---|---|---:|
| `crawl_manifest.json` | Nguồn, thời gian chạy, số cặp, số dòng, cặp còn lỗi | — |
| `crawl_stats_by_query.csv` | Mỗi cặp subreddit × truy vấn: số bài thô, số lỗi | — |
| `filter_stats_by_query.csv` | Bảng Trang yêu cầu: language · subreddit · query · raw_posts · ge5_comments · relevant_posts · spam_removed · duplicates_removed · final_posts | — |
| `filter_summary.json` | Tổng từng chặng lọc | — |
| `reddit_raw_posts_<mã>.csv` | Bài thô, **cắt theo ngôn ngữ**: `en` `id` `ms` `my` `tl` và `vi_01..03` | 0,6–58,6 MB/file |
| `reddit_filtered_posts.csv` | **File giao cho Trang** — 1.935 bài đã qua cả lọc máy lẫn người đọc | 4,9 MB |
| `reddit_dropped_posts.csv` | Bài bị loại + **lý do từng bài** (rớt chặng nào, hoặc `verdict=not_relevant`) | 63,3 MB |
| `candidates_for_review.csv` | 5.782 bài qua sàng máy, tức đầu vào của bước người đọc | 29,3 MB |
| `relevance_verdicts.csv` | Phán quyết từng bài: `thread_id,verdict,note` | 0,2 MB |
| `review/batch_NN.md` + `review/rejects_NN.txt` | Bản ghi của bước đọc tay: 39 mẻ đã đọc và danh sách bài bị loại từng mẻ | — |

**Toàn bộ đều nằm trong git**, kể cả file nặng.

Vì sao bài thô bị cắt theo ngôn ngữ: một lượt kéo đủ rộng cho ra file thô **173 MB**, mà GitHub từ chối mọi file trên 100 MB. Để nguyên một mảnh thì hoặc không đẩy lên được, hoặc phải kéo theo Git LFS — nghĩa là người `git pull` về phải cài thêm công cụ, phá luật zero-setup của repo. Cắt theo ngôn ngữ (thêm số thứ tự khi một ngôn ngữ vượt 45 MB) giữ được cả hai: git thường vẫn đẩy, và ai chỉ cần tiếng Việt thì mở đúng file đó. Bộ kéo lẫn bộ lọc đều đọc/ghi qua cùng một hàm nên quy ước tên không lệch.

---

## 5. Chạy tiếp

```bash
# Chạy lại lọc (sau khi kéo thêm, hoặc sau khi sửa từ điển lọc trong plan)
python scripts/reddit_voice_filter.py \
    --plan config/reddit_voice_plans/japan_migration.json --product MA \
    --dataset-dir "Raw Data/Social Data/research_voice/ja/japan_migration_2026-09"

# Kéo lại từ đầu (nếu mất file thô)
python scripts/reddit_voice_crawl.py \
    --plan config/reddit_voice_plans/japan_migration.json --product MA \
    --out-slug japan_migration_2026-09 --workers 2 --sleep 1.2 --limit-pages 6

# Chạy tiếp phần dở + làm lại đúng những cặp bị bỏ trang vì lỗi
python scripts/reddit_voice_crawl.py ... --resume --retry-failed --workers 2

# Cắt mẻ để đọc chốt liên quan, rồi gom phán quyết sau khi đã ghi rejects_NN.txt
python scripts/reddit_voice_review.py batches \
    --dataset-dir "Raw Data/Social Data/research_voice/ja/japan_migration_2026-09" --product MA
python scripts/reddit_voice_review.py apply \
    --dataset-dir "Raw Data/Social Data/research_voice/ja/japan_migration_2026-09" --product MA

# Lọc lần cuối, chỉ giữ bài người đọc đã xác nhận
python scripts/reddit_voice_filter.py \
    --plan config/reddit_voice_plans/japan_migration.json --product MA \
    --dataset-dir "Raw Data/Social Data/research_voice/ja/japan_migration_2026-09" \
    --verdicts relevance_verdicts.csv
```

`--product MA` chỉ dùng để giải phạm vi **dọc ngành** (mọi sản phẩm tiếng Nhật đều ra cùng một đường `research_voice/ja/`) — đây không phải dữ liệu riêng của sản phẩm nào.

Lặp `--resume --retry-failed` cho tới khi `crawl_manifest.json` báo `http_error_pairs: 0`. Cặp còn lỗi = **thiếu dữ liệu**, không phải "đã xong".

---

## 6. Bước đọc tay đã chốt theo luật nào

Trang yêu cầu rõ: **khớp từ khoá là chưa đủ, phải đọc tiêu đề + nội dung**. 5.782 bài qua sàng máy được cắt thành 39 mẻ, đọc hết từng bài. Bộ luật giữ/loại dưới đây áp dụng thống nhất cả 39 mẻ:

**GIỮ** — người chuẩn bị sang / mới sang Nhật, hoặc người trả lời cho họ, nói về:

- visa · COE · SSW/tokutei ginou · TITP/thực tập sinh · kỹ sư · du học → cơ chế, điều kiện, hồ sơ;
- phí môi giới · tiền đặt cọc · nợ trước khi đi · lương và chi phí sống thực tế ở Nhật · tiền gửi về nhà;
- thủ tục lúc mới sang: thẻ cư trú, jyuminhyou, ngân hàng, điện thoại, bảo hiểm y tế, nenkin;
- nhà ở, bị từ chối cho thuê, ký túc xá của nghiệp đoàn;
- nơi làm việc: bị ép tăng ca, hợp đồng khác mô tả, quỵt lương, bắt nạt, tai nạn lao động, nghiệp đoàn không hỗ trợ;
- thích nghi: cô đơn, rào cản tiếng, bị kỳ thị, quan hệ trong chính cộng đồng đồng hương ở Nhật.

**LOẠI** — kể cả khi bài có chữ "Nhật":

- du lịch, anime/wibu, mua sắm – hàng xách tay, học tiếng thuần tuý;
- chính trị – lịch sử – kinh tế nước sở tại (đây là nhóm bị loại lớn nhất ở tiếng Việt);
- tin hình sự thuần tuý về người Việt/người nước ngoài phạm tội ở Nhật (**giữ lại** bài bàn về kỳ thị và hệ quả visa mà cộng đồng phải chịu, vì đó là pain point thích nghi thật);
- người nước ngoài sống ở nước sở tại (r/Philippines_Expats), tức ngược chiều di cư;
- chuyện đi nước khác (Hàn, Đài, Đức, Úc, Mỹ) khi không có cơ chế đi Nhật cụ thể;
- bất động sản – đầu tư – thuế của người đã định cư lâu năm, PR/nhập tịch của người ở rất lâu;
- tâm sự tình cảm – hướng nghiệp trong nước, dù tác giả có đang ở Nhật.

**Loại theo brand safety (`knowledge-base/brand/brand-safety.md`):** bài lấy **tôn giáo**, **LGBTQ+** hoặc **hôn nhân** làm khung chính đều bị loại, kể cả khi có bối cảnh Nhật. Hệ quả Trang cần biết: tập này **không** chứa tiếng nói về hôn nhân quốc tế Việt–Nhật, cô dâu Việt ở Nhật, hay người LGBTQ+ đi Nhật — đó là **vùng bị chặn có chủ đích**, không phải vùng dữ liệu trống.

Trùng lặp còn được loại thêm ở bước này: bài cross-post sang sub khác (cùng nội dung, khác `thread_id`) chỉ giữ một bản.

**Giao cho Trang:** `reddit_filtered_posts.csv` + `filter_stats_by_query.csv` + `crawl_manifest.json` + `filter_summary.json`. Trang nói rõ **không cần tóm tắt hộ** — giao file là đủ.

**Nếu sau này muốn kéo thêm:** thêm truy vấn vào plan → `--resume` (cặp cũ giữ nguyên) → chạy lại lọc **không kèm** `--verdicts` → `reddit_voice_review.py batches` (chỉ sinh mẻ cho bài mới) → đọc → `apply` → chạy lọc lại **có** `--verdicts`. Đúng thứ tự này thì 39 mẻ đã chốt không phải làm lại.

---

## 7. Cảnh báo khi đọc số này

Reddit là cộng đồng **tự chọn**: người lên Reddit viết tiếng Anh/Việt/Indo về chuyện đi Nhật không đại diện cho toàn bộ người đi XKLĐ/du học/làm việc tại Nhật. Dùng làm **tín hiệu định tính bổ sung** cạnh số liệu chính thức — **không** dùng để tính "bao nhiêu % người gặp vấn đề X".

Thêm bốn giới hạn của chính tập này:

- Tỉ trọng giữa các nhóm ngôn ngữ phản ánh **độ lớn của subreddit**, không phản ánh quy mô dòng người di cư. Tiếng Anh chiếm 1.596/1.935 bài vì r/movingtojapan và r/japanlife là sân chung của người nước ngoài ở Nhật — **không** phải vì người nói tiếng Anh gặp nhiều vấn đề hơn. Ở chiều ngược lại, Việt Nam đưa số người sang Nhật vào hàng lớn nhất nhưng chỉ còn 212 bài, vì tiếng nói đó nằm ở Facebook/TikTok/Zalo chứ không ở Reddit.
- Nhóm tiếng Anh **trộn quốc tịch**: người Phil, Indo, Việt, Miến vẫn hay viết tiếng Anh ở r/movingtojapan. Muốn cắt theo quốc tịch thì phải đọc nội dung từng bài, cột `language` chỉ nói **bài viết bằng tiếng gì**.
- Ngưỡng ≥5 bình luận ưu ái bài **gây tranh luận**; bài kể trải nghiệm lặng lẽ mà không ai trả lời đã bị loại từ đầu.
- Ba chủ đề bị chặn theo brand safety (tôn giáo, LGBTQ+, hôn nhân) — xem §6. Đọc tập này mà kết luận "không ai nói về X" thì phải kiểm tra X có nằm trong ba nhóm đó không.
