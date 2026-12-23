# Meta Ads — Phân tích Creative: Hiện trạng & Roadmap

> **Cập nhật:** 23/06/2026 | **Nguồn:** session Claude (build + verify trực tiếp trên `act_275799364`)
> Gói lại để tiếp tục trên máy khác. Mục tiêu: từ "đã có chỉ số" → "hiểu creative **nói về cái gì**" (visual + chữ trên màn hình + lời thoại), và dán lên retention curve để biết **rớt người ở cảnh nào**.

---

## 0. Lấy file này về máy khác (zero-setup)

Mọi credential + bundle đã commit. Trên máy mới chỉ cần:
1. Cài **Node.js LTS** (prerequisite duy nhất ngoài Python).
2. `git pull` branch `luongtd`.
3. `python setup.py` (tự cài deps Python + verify bundle/creds).
4. **Restart Claude Code** để nạp MCP `meta-ads`.
> Token Meta (`config/meta-credentials.json`) là **System User read-only (`ads_read`), không hết hạn**, đã commit → không phải lấy lại.

---

## 1. ĐÃ XONG (chạy được ngay sau restart)

### Môi trường pipeline (setup 23/06/2026 — zero-setup)

**`python setup.py` tự cài/kiểm tra toàn bộ** — không cần thao tác thủ công.

| Tool | Version | Cách có |
|------|---------|---------|
| ffmpeg | 8.1.1 | `setup.py` tự cài (winget/brew/apt) |
| Tesseract | 5.4.0 | `setup.py` tự cài (winget/brew/apt) |
| tessdata langs (jpn/vie/chi_sim/chi_tra/eng) | — | **Commit vào repo** `tools/tesseract-langs/tessdata/` — `git pull` là có |
| faster-whisper | 1.2.1 | pip (khai trong `requirements.txt`) |
| pytesseract | — | pip (khai trong `requirements.txt`) |
| opencv | 4.13.0 | pip — có sẵn |
| yt-dlp | 2026.03.17 | CLI — có sẵn |

**Config cần set trong script:**
```python
import pytesseract, os
from pathlib import Path
REPO = Path(__file__).resolve().parent.parent.parent  # adjust to repo root
pytesseract.pytesseract.tesseract_cmd = (
    r'C:\Program Files\Tesseract-OCR\tesseract.exe'  # Win
    # 'tesseract'  # Mac/Linux
)
os.environ['TESSDATA_PREFIX'] = str(REPO / 'tools/tesseract-langs/tessdata')
```



**MCP `meta-ads`** (`tools/meta-ads-mcp/`) — read-only, đọc `config/meta-credentials.json`. Graph API **v23.0**. Cờ `META_READONLY=true`.

| Tool | Làm gì | Tham số chính |
|------|--------|---------------|
| `meta_list_accounts` | Liệt kê ad account (từ config) | `live` (gọi /me/adaccounts) |
| `meta_creative_performance` | Bảng xếp hạng per-creative: spend, CTR, thruplay, completion, hook/hold/6s | `campaign_filter` (vd `"_MA_"`), `compact` (mặc định true), `date_preset`/`time_range`, `include_curve`, `curve_top_n`, `include_creative`, `level` |
| `meta_ad_retention_curve` | Retention từng giây của 1 ad video + hook/6s/drop-off | `ad_id` (bắt buộc), `date_preset`/`time_range` |
| `meta_get_insights` | Insights thô (escape hatch) | `level`, `fields`, `breakdowns`, `time_increment` |

**Kiến trúc:** shared core TS (`src/meta-client.ts` API + `src/metrics.ts` công thức) + `src/index.ts` (MCP mỏng). Web/creative-lab tương lai import chung lõi.

---

## 2. FACTS API đã verify (đừng dò lại)

- **`video_3_sec_views` ĐÃ BỊ KHAI TỬ ở v23** → hook tính từ `video_play_curve_actions`.
- **`video_play_curve_actions`** = `[{action_type:"video_view", value:[mảng % theo giây]}]`; `value[0]=100` (lúc bắt đầu), `value[i]` = % người **còn xem** ở giây i. Base = `video_play_actions` (số plays).
  - `hook_rate = curve[3]/100 × plays / impressions`
  - `six_second_view = curve[6]/100 × plays`
  - `hold_rate = thruplay / (curve[3]/100 × plays)`
- **`video_continuous_2_sec_watched_actions`** có thể rỗng tuỳ account → không dựa vào.
- **Field `business`** trên ad account cần `business_management` (lỗi #100) → tránh.
- **`meta_creative_performance` mặc định `compact`** (bỏ `raw.actions` đồ sộ). Không compact + không filter = ~353K ký tự, **tràn context** → luôn dùng `campaign_filter` + `compact`.
- **Phân trang** đã tự follow `paging.next` (cap 25 trang / 30s) → không mất ad; có cờ `truncated:paging_more_available` khi vượt.
- **Latency:** 1 call ~25-30s với account nhiều ad (đã chặn < 60s timeout MCP). `include_curve` thêm ~1.5s/ad.

---

## 3. PRODUCT-AGNOSTIC (bắt buộc)

Account `act_275799364` là tài khoản **CHUNG của eUp** (nhiều sản phẩm). **KHÔNG hardcode Mazii/`_MA_`.**
→ Trước mỗi lần pull: **AskUserQuestion** hỏi **sản phẩm + thị trường + chỉ số + kỳ**, rồi mới chạy.
- Mazii nhận diện qua campaign tên `<country>_MA_...` → dùng `campaign_filter:"_MA_"` (hoặc `"JP_MA_"` cho 1 thị trường). Đây chỉ là **input**, không phải mặc định.
- Sẽ wire chính thức vào skill **`ua-paid-ads-specialist`** (chưa làm).

---

## 4. CREATIVE "NÓI GÌ" — 5 lớp

| Lớp | Cho biết | Trạng thái | Cần gì |
|-----|----------|-----------|--------|
| 1. Chỉ số | hook/hold/6s/CTR/retention | ✅ MCP | — |
| 2. Copy | caption/headline/CTA viết | ✅ MCP (`include_creative`) | — |
| 3. Frame bìa | concept mở đầu (1 ảnh) | ✅ Claude vision (tải `thumbnail_url`/`image_url` rồi đọc) | — |
| 4. Frame từng giây + OCR | cảnh nào + chữ trên màn hình; rớt người ở đâu | ❌ cần pipeline | Codex extract + ffmpeg |
| 5. Audio transcript | lời thoại/voiceover, hook nói ra, tone | ❌ cần pipeline | Codex extract + **Whisper local** |

**Worked example (đã verify session này):**
- **ky1** (VN, JP_MA_iOS): copy = hook pain-point *"Học 2 năm mà vẫn quên từ, run khi nói..."*; bìa = mặt người UGC. → retention giây 3 = **68%**, hook 66%, 6s 57%. Giữ người tốt nhưng spend chỉ 130K.
- **TW2** (TW_MA_install): copy = feature-dump giọng peer + mascot rái cá; bìa = quay màn hình app. → retention giây 3 = **21%**, rớt nhanh. Spend 3,24tr (cao nhất).
- → Chỉ từ copy+bìa đã thấy: **hook bằng mặt người + câu hỏi pain giữ chân hơn hẳn demo UI**. Lớp 4-5 sẽ xác nhận chính xác theo từng giây.

---

## 5. ROADMAP: pipeline video creative (việc build tiếp)

**Mục tiêu:** `video_id`/link IG → frame từng giây + OCR + audio transcript → Claude ghép visual + chữ + lời thoại → **dán lên retention curve** → *"giây 3 rớt 79% vì voiceover ngừng + cảnh chuyển sang UI app"*.

**Tái dùng pattern có sẵn:** skill **`tiktok-post-analysis`** (Codex, đã làm keyframe + OCR cho video social). Mở rộng cho video quảng cáo Meta.

### Chuỗi xử lý + trạng thái (ĐÃ BUILD XONG 23/06 — `scripts/meta_ads_creative_extract.py`)

| Bước | Trạng thái | Ghi chú |
|------|-----------|---------|
| 1. Lấy file video | ✅ **GIẢI XONG** | Đường video-node CHẾT hẳn (`/{video_id}` trả 400 #10 kể cả field `id,title` — không chỉ `source`; `/{video_id}/thumbnails` cũng 400). **Đường chạy = yt-dlp trên `instagram_permalink_url`** (post công khai, 19/22 ad có; FB permalink fallback). Verify: tải thật 2.7MB mp4 OK. `/act_X/advideos?fields=source` cũng trả 200 (đường dự phòng cho ad không có permalink, phải phân trang match video_id). |
| 2. Tách frame + audio | ✅ | ffmpeg (tools/bin) — frames `fps=1 -q:v 3`, audio `-ac 1 -ar 16000` wav |
| 3a. OCR chữ trên màn hình | ✅ | pytesseract + Tesseract **portable repo-local** (tools/bin/tesseract) + tessdata committed. TESSDATA_PREFIX env (KHÔNG dùng --tessdata-dir qua config → lỗi quote) |
| 3b. STT giọng nói → chữ | ✅ | faster-whisper model `small` cache repo (tools/whisper-models). Verify TW2: nhận đúng `zh` conf 1.00, transcript chuẩn |
| 4. Phân tích + align curve | ✅ Claude | Manifest (frame t_sec + ocr + transcript segments) + `meta_ad_retention_curve` MCP → Claude align từng giây |

### Cách chạy
```bash
python scripts/meta_ads_creative_extract.py --permalink "<ig/fb permalink>" --market TW --ad-id <id> --out tmp/creative-extract/<id>
# market: VN/JP/TW/ID/US/AUTO → tự chọn OCR langs + whisper language hint
# output: <out>/manifest.json (transcript + frames[].ocr_text + t_sec) + frames/ + audio.wav
```
Lấy `--permalink` từ `meta_creative_performance(include_creative=true)` field `instagram_permalink_url`; lấy curve từ `meta_ad_retention_curve(ad_id)`. Claude ghép manifest + curve → profile.

### Phân vai đã chốt (chạy thực tế 23/06)
- **Codex** (CLI `danger-full-access`, gpt-5.5) viết `meta_ads_creative_extract.py` = *facts/extraction*. gpt-bridge MCP (read-only, cap 5 phút) chỉ hợp code-gen ngắn/second-opinion; build dài dùng CLI.
- **Claude** chạy script + align curve + diễn giải = *meaning*. Mọi tool repo-local (tools/bin + tools/tesseract-langs + tools/whisper-models), zero-setup qua `setup.py`.

### Output lý tưởng (đích đến) — ĐÃ ĐẠT mẫu đầu (TW 2)
Mỗi creative video → "creative content profile": OCR theo mốc giây · transcript lời thoại · **bảng align: giây → cảnh/chữ/lời → % retention** · nhận định Claude. Mẫu TW 2: mở đầu quay-màn-hình-app (UI dày, không mặt người) → rớt −35 (giây 1) −34 (giây 2), còn 21% ở giây 3 → xác nhận định lượng "hook UI demo < hook mặt người".

---

## 6. Wiring (CHỐT 23/06 — agent files làm chuẩn mới)

Mô hình: **agent files** (`.claude/agents/`) thay inline-fanout, vì `creative-analyzer` là tài sản tái dùng chéo nền tảng. Đã build:
- **`.claude/agents/creative-analyzer.md`** — platform-agnostic (Meta hôm nay, TikTok/Social sau dùng chung). Lo *meaning*.
- **`.claude/agents/meta-ads-creative-extractor.md`** — Meta Ads-specific (tên ghi rõ "ads" — KHÁC `social_extract.py` scan KOL/đối thủ; mỗi platform/nguồn trích khác nhau). Lo *facts*. Sau thêm `tiktok-ads-creative-extractor`… đổ về cùng analyzer.
- **`.claude/workflows/meta-ads-creative-review.js`** — pipeline song song extract→analyze (gối đầu, không chờ cả mẻ).
- **SKILL `ua-paid-ads-specialist` §2b** — pre-flight count gate (product+period → scan campaign có spend → đếm → user confirm) + dispatch workflow + ghi Reports/UA/.

⚠️ **Agent files nạp lúc khởi động → phải RESTART Claude Code** mới gọi được (giống MCP). Workflow đã nhận ngay (không cần restart), nhưng nó gọi agent qua `agentType` nên chỉ chạy thật sau restart.

### Việc còn lại
- [ ] Ad KHÔNG có ig_permalink (3/22): wiring đường advideos fallback (phân trang + match video_id) vào script.
- [ ] Chạy thật end-to-end qua workflow (sau restart) trên 1 mẻ creative thật → verify pipeline 2-agent.
- [ ] Tinh chỉnh concurrency nếu whisper nhiều creative cùng lúc làm nặng CPU.
- [x] Acquisition, frame/audio, OCR, STT, align curve, script — DONE.
- [x] Codex connect (gpt-bridge MCP + CLI), zero-setup tools repo-local — DONE.
- [x] Wiring agent-files + workflow + skill — DONE (chờ restart để chạy thật).

---

## 7. Phase 3 Creative Ops Write Layer (23/06/2026)

MCP `meta-ads` da co them lop write creative-ops nhung `.mcp.json` van giu `META_READONLY=true`. Moi write tool deu bi chan truoc khi goi Meta neu read-only dang bat, va khi bat write van bat buoc `confirm:true`.

### Tool moi

READ:
- `meta_list_campaigns` - list campaign theo account, co `effective_status_filter`.
- `meta_list_adsets` - list adset theo `campaign_id` hoac `account`.

WRITE:
- `meta_update_status` - doi status campaign/adset/ad: `PAUSED|ACTIVE|ARCHIVED`.
- `meta_update_budget` - doi dung 1 trong `daily_budget`/`lifetime_budget`.
- `meta_create_campaign` - tao campaign, status bi ep `PAUSED`.
- `meta_create_adset` - tao adset, status bi ep `PAUSED`.
- `meta_upload_image` - upload image tu `image_url` hoac `image_path`, tra `image_hash`.
- `meta_upload_video` - upload video tu `video_url`/`file_url` hoac `video_path`, tra `video_id`.
- `meta_create_creative` - tao creative bang `object_story_spec` link/video data hoac `object_story_id`.
- `meta_create_ad` - tao ad tu creative, status bi ep `PAUSED`.

### Safety va currency

- Tao moi campaign/adset/ad luon ep `status=PAUSED`; khong co duong tao ACTIVE. Muon bat ACTIVE phai dung rieng `meta_update_status`.
- Budget input cua tool la don vi tien chinh nguoi dung nhap. Tool doc `act_X?fields=currency,currency_offset` tu Meta va nhan theo `currency_offset` truoc khi POST. Khong hardcode VND; Meta co the tra offset khac ky vong cua tien te.
- `currency_offset` duoc cache theo account trong runtime de tranh goi lai lien tuc.

### Video upload limit

`meta_upload_video` v1 ho tro `file_url` de Meta tu fetch hoac multipart local file nho. Video lon nen tach them resumable upload flow rieng truoc khi dung production hang loat.

### Cach bat write sau khi co token ads_management

1. Thay token co scope `ads_management` trong `config/meta-credentials.json` hoac set `META_ACCESS_TOKEN` qua env.
2. Doi `META_READONLY=false` trong `.mcp.json`.
3. Restart MCP host/Claude Code de nap lai env.
4. Test voi write nho co `confirm:true`; verify object ID tra ve va doc lai bang tool READ.

---

## 8. Partnership Ads / Branded Content Ads (24/06/2026)

`meta_create_creative` được mở rộng thay vì thêm tool riêng để giữ tương thích với các flow creative hiện có. Tất cả field dưới đây là field top-level của request `POST /act_<ACCOUNT_ID>/adcreatives`, trừ `object_story_spec.instagram_user_id` trong flow inline.

### Ground truth v23

Nguồn schema chính là `facebook-python-business-sdk` tag `23.0.3`, commit `ddbf2b4f5128b00a70aee67beddd3afb00dac558`:

- `AdCreative`: có `object_story_id`, `source_instagram_media_id`, `source_facebook_post_id`, `branded_content`, `facebook_branded_content`, `instagram_branded_content`, `instagram_user_id` và `object_story_spec` ở top-level.
- `AdCreativeObjectStorySpec`: có `instagram_user_id` bên trong object story spec cho creative inline.
- `AdCreativeBrandedContentAds`: `creator_ad_permission_type` và `partners` nằm cùng cấp trong `branded_content`; permission type không nằm trong từng partner. Object này cũng có `instagram_boost_post_access_token` và `facebook_boost_post_access_token`.
- `AdCreativeBrandedContentAdsPartners`: partner identity dùng `fb_page_id` và/hoặc `ig_user_id`.
- `AdCreativeFacebookBrandedContent`: `{ "sponsor_page_id": "..." }`.
- `AdCreativeInstagramBrandedContent`: `{ "sponsor_id": "..." }`.

Live GET Graph v23 trên 100 creative đầu tiên ghi nhận 3 creative dùng `source_instagram_media_id`; 2 creative Partnership Ads có đồng thời `facebook_branded_content.sponsor_page_id`, `instagram_branded_content.sponsor_id`, `instagram_user_id` top-level và `branded_content.ad_format`. Một creative có `instagram_boost_post_access_token`, xác nhận Partnership Ad Code có field trực tiếp trong API; giá trị token đã được redacted và MCP không trả lại input.

### Flow và field shape được hỗ trợ

1. Boost branded-content post đã publish:

```json
{
  "object_story_id": "<POST_OWNER_ID>_<POST_ID>",
  "facebook_branded_content": { "sponsor_page_id": "<SPONSOR_PAGE_ID>" }
}
```

Hoặc IG/cross-platform thêm:

```json
{
  "instagram_branded_content": { "sponsor_id": "<SPONSOR_IG_USER_ID>" }
}
```

2. Creative từ creator Instagram media:

```json
{
  "source_instagram_media_id": "<IG_MEDIA_ID>",
  "instagram_user_id": "<IG_USER_ID>",
  "branded_content": {
    "creator_ad_permission_type": "IG_ADS_PERMISSION",
    "partners": [{ "ig_user_id": "<PARTNER_IG_USER_ID>" }]
  }
}
```

3. Creative từ creator Facebook post (`source_facebook_post_id` là numeric post ID, không phải chuỗi `<PAGE_ID>_<POST_ID>`):

```json
{
  "source_facebook_post_id": "<POST_ID>",
  "branded_content": {
    "creator_ad_permission_type": "FB_ADS_PERMISSION",
    "partners": [{ "fb_page_id": "<PARTNER_PAGE_ID>" }]
  }
}
```

4. Partnership Ad Code mang first identity và media associated; không truyền thêm `source_facebook_post_id`. Facebook code phải đi cùng sponsor Page chính xác dùng làm second identity:

```json
{
  "branded_content": {
    "facebook_boost_post_access_token": "<PARTNERSHIP_AD_CODE>"
  },
  "facebook_branded_content": {
    "sponsor_page_id": "<ADVERTISER_PAGE_ID>"
  },
  "validate_only": true,
  "confirm": true
}
```

Hai token field được khai báo `writeOnly` trong tool schema; không log, không đưa vào response và không lưu trong repo. Public v23 SDK đưa boost-post token trực tiếp vào `AdCreativeBrandedContentAds` và không có public resolve method riêng. Tuy nhiên live tests dưới đây cho thấy raw UI `fbadcode` không được redeem thành boost-post access token trong app/`validate_only` context hiện tại.

Live test 24/06/2026 với System User token có `ads_management=granted` xác nhận:

- `@mazii.vietnam` resolve qua account promote pages thành Page `585729787962529` (`mazii.vietnam`).
- T1 code3 + matched Reel `1346211550805413` + sponsor và T4 code3 + wrong Reel đều trả cùng `subcode=4452001`, blame `facebook_boost_post_access_token`. Cả ba correct code→Reel pairs do user cung cấp cũng trả cùng lỗi; public endpoint không phân biệt correct/wrong pair trong context này.
- T2 code-only + sponsor trả `subcode=2446391` (`Quảng cáo chưa hoàn tất`). T3 post-only + sponsor trả `subcode=3867036`: `mazii.vietnam` chưa phải account-level partner của creator.
- `content_search_input` với raw code hoặc matched Reel URL không resolve media; khi thêm Page/IG identity/link, Graph dừng ở `subcode=2446289` (content deleted/unavailable or no permission).
- Inline `video_data` dùng Reel video ID đã đi qua link/identity/thumbnail validation nhưng dừng ở `subcode=1885183`: validate-only inline post là development/unpublished, không thể thay thế public creator post.
- Partnership code không phải OAuth token và không thể introspect qua `/debug_token` hoặc `/me`. Hai khả năng còn lại cần Meta/app-side evidence: raw UI code phải được exchange bởi một first-party/internal resolver trước khi thành `facebook_boost_post_access_token`, hoặc `validate_only` không hỗ trợ redeem Partnership Ad Code. Không được thử real create vì task cấm tạo object.

Graph v23 trả trực tiếp allow-list chính xác cho `creator_ad_permission_type`:

```text
AUTOMATION_BRIEFS_PERMISSION
FB_ADS_PERMISSION
FB_AFFILIATE_ADS_PERMISSION
FB_ORGANIC_PERMISSION
FB_POST_PERMISSION
FB_PRODUCT_TAG_PERMISSION
IG_ADS_PERMISSION
IG_ADS_PERMISSION_DIRECTION_AGNOSTIC
IG_ORGANIC_PERMISSION
IG_POST_PERMISSION
SAME_BUSINESS_PERMISSION
UGC_CREATOR_PAYMENTS_PERMISSION
```

Partnership creative thông thường nên dùng `FB_ADS_PERMISSION` hoặc `IG_ADS_PERMISSION` theo platform. Hai lead `ADS_WITH_PROMOTED_POST` và `ADS_WITHOUT_PROMOTED_POST` không hợp lệ ở v23; live API trả lỗi #100 và allow-list trên.

### `validate_only` và safety gate

`meta_create_creative` và `meta_create_ad` nhận:

```json
{
  "validate_only": true,
  "confirm": true
}
```

Client map `validate_only:true` thành `execution_options=["validate_only"]` trên POST. Đây vẫn là POST nên luôn chạy `assertWriteAllowed()` trước; `META_READONLY=true` chặn request trước khi gọi Graph. Token read-only cũ dừng tại application-capability gate. Token test mới có `ads_management=granted`, truy cập được account và đã đi qua gate này; validation hiện dừng ở việc thiếu hoặc không khớp creator post/sponsor Page như trên. Không có creative/ad thật nào được tạo.
