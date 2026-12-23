# Community Content Templates — Hỗ trợ user post

> **Loại:** Reference
> **Cập nhật:** 29/04/2026 | **Nguồn:** Leader MKT - LuongTD
> Folder chứa template content giúp user thật của Mazii post lên Community. Phục vụ Q2/2026 program: cân đối content Community từ 90% Life-in-Japan (cohort Việt Kiều Nhật 27-35) sang mix learning-focused với cohort 18-26 (sinh viên + early career VN-resident chuẩn bị du học/đã du học).

---

## ⚡ Cách brief copywriter để generate content

> **Brief template** (copy + paste, replace `[user-slug]` + `[cohort-slug]` + số concepts):
>
> ```
> @copywriter, co-write content cho [user-slug] ([cohort-slug]).
> Profile: references/community-content/users/[cohort-slug]/[user-slug]/profile.md
> Voice refs (BẮT BUỘC đọc TẤT CẢ trước khi draft):
>   references/community-content/users/[cohort-slug]/_voice-refs/
> Làm [3-5] concepts theo:
> - Section 11 README copywriter
> - 8 anti-patterns Section 6.4 references/peer-voice-vn-mazii-community-examples.md
> Save concepts vào folder cùng cấp profile.md (file naming NN-concept-slug.md).
> ```

**Ví dụ brief cụ thể:**

```
@copywriter, co-write content cho minh-anh (du-hoc-nhat).
Profile: references/community-content/users/du-hoc-nhat/minh-anh/profile.md
Voice refs (BẮT BUỘC đọc TẤT CẢ trước khi draft):
  references/community-content/users/du-hoc-nhat/_voice-refs/
Làm 5 concepts theo:
- Section 11 README copywriter
- 8 anti-patterns Section 6.4 references/peer-voice-vn-mazii-community-examples.md
Save concepts vào folder cùng cấp profile.md.
```

```
@copywriter, co-write content cho thi-huong (sang-nhat-lam-viec).
Profile: references/community-content/users/sang-nhat-lam-viec/thi-huong/profile.md
Voice refs (BẮT BUỘC đọc TẤT CẢ trước khi draft):
  references/community-content/users/sang-nhat-lam-viec/_voice-refs/
Làm 3 concepts theo:
- Section 11 README copywriter
- 8 anti-patterns Section 6.4 references/peer-voice-vn-mazii-community-examples.md
Save concepts vào folder cùng cấp profile.md.
```

**Tip nâng cao** — anh có thể specify thêm:
- Hook mode bias: vulnerability / utility / story / tag-mechanic / data-share
- KPI primary: comment / save / both
- Sequence position trong launch wave (vd "Wave 1 user, post mở đầu")
- Constraints đặc biệt (vd "voice lurker → ngắn ≤450 chars" hoặc "audience pull cohort 18-26")

---

## 1. Mục đích

Mazii đang chạy chương trình thúc đẩy user trẻ (18-26, JP-learner ở VN, sắp/đang du học) đăng nội dung học tập lên Community. Voice cohort hiện tại Community = Việt Kiều Nhật 27-35 (Life-in-Japan dominant). Goal Q2 = diversify content + audience.

Folder này chứa:
- **Profile từng user** đang được team Mazii hỗ trợ co-write content
- **Template content** đã refine voice peer authentic (run-on style, không format markdown, anglicism budget ~3-4 normalized words, no jargon-with-explain, no emoji-in-paren, no CTA-y closing)
- **Distribution suggestion** + **engagement tracking**

## 2. Cấu trúc folder

```
community-content/
├── README.md                          # File này
└── users/
    ├── du-hoc-nhat/                   # Cohort 1: Du học sinh
    │   ├── _voice-refs/               #   Voice references cohort-level (đọc trước khi co-write)
    │   │   └── NN-[ref-slug].md
    │   └── [user-slug]/
    │       ├── profile.md
    │       └── NN-[concept-slug].md
    ├── sang-nhat-lam-viec/            # Cohort 2: Sang Nhật làm việc (TTS, dev, EPA, Tokutei)
    │   ├── _voice-refs/
    │   └── [user-slug]/...
    ├── cong-viec-tai-vn/              # Cohort 3: Office worker tại VN
    │   ├── _voice-refs/
    │   └── [user-slug]/...
    ├── chuyen-nghiep-n1/              # Cohort 4: N1 chuyên nghiệp (giáo viên, dịch, PM)
    │   ├── _voice-refs/
    │   └── [user-slug]/...
    ├── hobby-passion/                 # Cohort 5: Hobby/passion Gen Z (anime, idol, streamer)
    │   ├── _voice-refs/
    │   └── [user-slug]/...
    └── doan-tu-doi-song/              # Cohort 6: Đoàn tụ/đời sống (theo gia đình sang Nhật)
        ├── _voice-refs/
        └── [user-slug]/...
```

**Quy ước `_voice-refs/`:**
- Lưu **cohort-level** (không per-user) — voice patterns thường shared trong cùng cohort
- Mỗi file = 1 bài tham khảo voice/style từ user thật (LuongTD cung cấp hoặc scrape from competitor)
- File chứa: cohort match analysis + voice signals (register, pronoun, emoji, format) + anti-pattern observed + original content
- Prefix `_` để pin top folder cohort khi sort alphabetically
- Naming: `NN-[ref-slug].md` (vd `01-jlpt-n1-2-tuan-cuoi.md`)

**Quy tắc đặt tên:**
- Cohort slug: 6 fixed slugs (xem trên), kebab-case
- User slug: kebab-case lowercase, không dấu (vd `minh-anh`, `nguyen-van-a`)
- Concept file: số thứ tự 2-digit + concept slug (vd `01-research-plan-ask.md`)
- Numbering theo **recommended launch sequence** (xem profile.md mỗi user)

## 3. Cách add user mới (auto-generate Behavior Model từ cohort blueprint)

Khi team Mazii nhận thêm user vào program:

1. **Xác định cohort** trong 6 cohort fixed (du-hoc-nhat / sang-nhat-lam-viec / cong-viec-tai-vn / chuyen-nghiep-n1 / hobby-passion / doan-tu-doi-song). Theo trường "Archetype" trong profile.
2. **Tạo folder** `users/[cohort-slug]/[user-slug]/`
3. **Tạo `profile.md`** với 7 sections (xem template Section 3.1):
   - 17-field profile table
   - Voice notes (anglicism budget, code-switch level, emoji style, format constraints)
   - **Behavior Model (NEW)** — adapted từ `_behavior-templates/[cohort-slug].md`, customized theo user-specific timeline + life events
   - Distribution suggestion
   - Status
4. **Pull cohort blueprint** từ `_behavior-templates/[cohort-slug].md`:
   - Section A. Life rhythm common
   - Section B. Life events template
   - Section C. Posting trigger events
   - Section D. Style theo phase
   - Section E. Cadence default
   - Section F. Cross-user interaction triggers
   - Section G. Voice consistency theo phase
5. **Adapt blueprint** với user-specific data:
   - Replace placeholder period với date thực (vd "Mid-term cycle" → "T5/2026, T11/2026")
   - Adjust intensity theo level current + life stage + commitment
   - Map specific cross-user pairs từ Section F
6. **Update Index user table** trong README này (Section "Index user hiện có")
7. **Brief copywriter** (xem template ⚡ ở đầu file) → copywriter draft 3-5 concepts theo life event phases (KHÔNG arbitrary order)
8. **Audit theo 8 anti-patterns** Section 6.4-6.5 file `references/peer-voice-vn-mazii-community-examples.md`
9. **Concept save** vào folder cùng cấp profile.md, naming `NN-concept-slug.md`
10. **Update profile.md** với content plan + tracking table

### 3.1 Profile template với Behavior Model section

Tham khảo Minh Anh làm template chuẩn ([users/du-hoc-nhat/minh-anh/profile.md](users/du-hoc-nhat/minh-anh/profile.md)):
- Profile table 17 fields
- Content Templates table
- Engagement Tracking table
- Voice notes
- **Behavior Model 7-part (A-G)** ← NEW section
- Distribution suggestion
- Status

### 3.2 6 Cohort Behavior Blueprints (input cho Step 4-5)

| Cohort | Blueprint file | Apply users |
|--------|---------------|-------------|
| Du học Nhật | [`_behavior-templates/du-hoc-nhat.md`](_behavior-templates/du-hoc-nhat.md) | Minh Anh, Bảo Trân, Hoài Linh |
| Sang Nhật làm việc | [`_behavior-templates/sang-nhat-lam-viec.md`](_behavior-templates/sang-nhat-lam-viec.md) | Tuấn Kiên, Thị Hương, Lan Phương, Quốc Hùng, Văn Toàn, Thành Đạt |
| Công việc tại VN | [`_behavior-templates/cong-viec-tai-vn.md`](_behavior-templates/cong-viec-tai-vn.md) | Đức Thắng, Anh Dũng, Bích Ngọc, Thanh Huyền |
| Chuyên nghiệp N1 | [`_behavior-templates/chuyen-nghiep-n1.md`](_behavior-templates/chuyen-nghiep-n1.md) | Cô Mai, Minh Tú, Hoàng Nam |
| Hobby/passion | [`_behavior-templates/hobby-passion.md`](_behavior-templates/hobby-passion.md) | Ngọc Anh, Mỹ Linh, Hữu Phúc |
| Đoàn tụ/đời sống | [`_behavior-templates/doan-tu-doi-song.md`](_behavior-templates/doan-tu-doi-song.md) | Thu Hằng |

### 3.3 Triết lý Behavior Model (anti-detect)

Diversity = **byproduct của 19 user thật được mô phỏng tốt**, KHÔNG phải product của orchestrator coordinator mix sheet.

- ✅ Mỗi user có life rhythm + calendar event riêng → posting tự nhiên emerge từ life
- ✅ Burst khi có chuyện, silent khi bận, reply khi đọc thấy quan tâm
- ✅ 19 user 19 life pattern → diversity emerges automatically

Anti-pattern (orchestrator-level):
- ❌ Master schedule sheet weekly cohort mix
- ❌ Fixed cadence "1 post/tuần" cho tất cả
- ❌ Cross-user voice fingerprint check force diversity

## 4. Voice rules — BẮT BUỘC tham chiếu

Trước khi finalize bất kỳ concept nào:
- [`references/peer-voice-vn-mazii-community-examples.md`](../peer-voice-vn-mazii-community-examples.md) — voice signature, slang dictionary, **Section 6 anti-patterns đầy đủ** + Section 6.5 audit checklist 8-item
- **`users/[cohort-slug]/_voice-refs/`** — voice patterns observed cho cohort cụ thể (real samples). Đọc TẤT CẢ files trong cohort đang co-write trước khi draft, để absorb register/pronoun/emoji/format đặc trưng cohort đó. Mỗi ref có note "anti-pattern observed" — chú ý ref nào bị flag (vd `04-bay-jlpt-doushitemo-FLAG.md` ở `chuyen-nghiep-n1/`) thì KHÔNG dùng làm template, chỉ tham khảo substance

Tóm tắt nhanh 8 anti-pattern KHÔNG được vi phạm:
1. ❌ Bullet point list `- X`
2. ❌ Numbered formatted list `1. **Bold**`
3. ❌ Header markdown `### Section`
4. ❌ Bold/italic
5. ❌ Jargon kèm dấu ngoặc giải thích — *"leech (cái thẻ cứ quên đi quên lại)"*
6. ❌ Anglicism stack ≥ 5-6 borrowed English words không cần thiết
7. ❌ Emoji trong dấu ngoặc đơn — *"(huhu :v)"*
8. ❌ CTA-y closing rationalize-frame — *"để biết em đang đi đúng hướng"*

## 5. Channel application

Template trong folder này KHÔNG dùng để Mazii brand post (= sẽ vi phạm authenticity).

**Use case ethical:**
- ✅ **A. Co-write support** — team Mazii admin DM user, share template, user review + edit + post từ account của họ
- ✅ **B. Sample library cho onboarding** — push noti / email "tham khảo cách post của các bạn cùng giai đoạn" + link sample
- ✅ **C. Brand-narrated re-share** — Mazii official account post: *"Cộng đồng có 1 bạn 22 tuổi sắp nộp MEXT chia sẻ... [paraphrase]. Ace từng đi qua giai đoạn này comment giúp bạn ấy nhé!"* (Mazii là narrator, không impersonate)

**❌ CẤM:**
- D. Mazii tạo fake account user-name post lên Community
- E. Mazii post template y nguyên dưới danh nghĩa user mà chưa được user authorize

## 6. Engagement tracking + program review

Mỗi user folder có bảng tracking trong `profile.md`. Sau 4-6 tuần program, review:
- Concept nào high-engagement → expand similar pattern
- Concept nào fail → audit voice/anglicism/closing → fix
- User nào high-conversion (post → comment ≥10 trong 7 ngày) → feature, scale incentive
- Cohort 18-26 active poster count tăng bao nhiêu (KPI Q2 target: từ ~5% lên 20% volume)

---

## Index user hiện có (20 users — onboarded 29/04/2026, sync với Personas tab Sheet)

Group theo cohort. Priority đánh giá theo Q2 goal cân đối content (high = nhanh chóng generate concepts).

### Du học Nhật (`du-hoc-nhat/`) — 3 users

| User | Tuổi | Location | Mục tiêu | Role | Status | Priority |
|------|------|----------|----------|------|--------|----------|
| [minh-anh](users/du-hoc-nhat/minh-anh/profile.md) | 22 | Hà Nội | MEXT Business — Waseda/Osaka | Sharer — MEXT journey | 5 concepts ready | High |
| [bao-tran](users/du-hoc-nhat/bao-tran/profile.md) | 17 | Hà Nội | EJU + N2 — Keio/Waseda/Tohoku | Sharer — EJU journey | Profile only | High |
| [hoai-linh](users/du-hoc-nhat/hoai-linh/profile.md) | 16 | Hà Nội | N5 newbie (mẹ gợi ý) | Asker — newbie | Profile only | Medium |

### Sang Nhật làm việc (`sang-nhat-lam-viec/`) — 6 users

| User | Tuổi | Location | Mục tiêu | Role | Status | Priority |
|------|------|----------|----------|------|--------|----------|
| [tuan-kien](users/sang-nhat-lam-viec/tuan-kien/profile.md) | 27 | TP.HCM | Senior Engineer Rakuten/Mercari/CyberAgent | Lurker — IT | Profile only | Medium |
| [thi-huong](users/sang-nhat-lam-viec/thi-huong/profile.md) | 24 | Nghệ An→HN | TTS nông nghiệp 3 năm | Asker | Profile only | High |
| [lan-phuong](users/sang-nhat-lam-viec/lan-phuong/profile.md) | 26 | Hà Nội | EPA điều dưỡng — Kango-shi | Sharer — EPA | Profile only | Medium-High |
| [quoc-hung](users/sang-nhat-lam-viec/quoc-hung/profile.md) | 34 | Hải Dương | Tokutei Ginou cơ khí (cựu TTS) | Sharer — peer voice cựu TTS | Profile only | High |
| [van-toan](users/sang-nhat-lam-viec/van-toan/profile.md) | 27 | Hải Phòng | Tokutei Ginou 外食業 (đầu bếp zero) | Asker — zero base | Profile only | Medium |
| [thanh-dat](users/sang-nhat-lam-viec/thanh-dat/profile.md) | 26 | Bắc Ninh | N2 (trượt 12/2025, thi lại) → apply Tokyo | Sharer + Asker (trượt-thi lại) | Profile only | High |

### Công việc tại VN (`cong-viec-tai-vn/`) — 4 users

| User | Tuổi | Location | Mục tiêu | Role | Status | Priority |
|------|------|----------|----------|------|--------|----------|
| [duc-thang](users/cong-viec-tai-vn/duc-thang/profile.md) | 29 | TP.HCM | N2 → Team Lead Panasonic VN | Lurker — business keigo | Profile only | Medium |
| [anh-dung](users/cong-viec-tai-vn/anh-dung/profile.md) | 32 | Hà Nội | Giữ N2 + sâu du lịch (HDV) | Creator — văn hóa JP | Profile only | Medium |
| [bich-ngoc](users/cong-viec-tai-vn/bich-ngoc/profile.md) | 30 | Hà Nội | N2 + 日商簿記 — apply cty Nhật VN | Asker — kế toán | Profile only | Medium |
| [thanh-huyen](users/cong-viec-tai-vn/thanh-huyen/profile.md) | 32 | Đà Nẵng | N3 — return to work after maternity | Sharer — mẹ bỉm story | Profile only | Medium |

### Chuyên nghiệp N1 (`chuyen-nghiep-n1/`) — 3 users

| User | Tuổi | Location | Mục tiêu | Role | Status | Priority |
|------|------|----------|----------|------|--------|----------|
| [co-mai](users/chuyen-nghiep-n1/co-mai/profile.md) | 35 | TP.HCM | Duy trì N1 + soạn giáo án | Helper + Creator (Buddy Mazii) | Profile only | High |
| [minh-tu](users/chuyen-nghiep-n1/minh-tu/profile.md) | 31 | Hà Nội | Y khoa N1 chuyên ngành sâu | Helper niche y tế | Profile only | Low-Medium |
| [hoang-nam](users/chuyen-nghiep-n1/hoang-nam/profile.md) | 33 | Hà Nội | Duy trì N1 sau về VN | Lurker → Sharer business | Profile only | High |

### Hobby/passion (`hobby-passion/`) — 3 users (sub-cohort Gen Z, voice clash với 27-35 main, cần pilot sub-thread)

| User | Tuổi | Location | Mục tiêu | Role | Status | Priority |
|------|------|----------|----------|------|--------|----------|
| [ngoc-anh](users/hobby-passion/ngoc-anh/profile.md) | 19 | TP.HCM | Anime/manga + ngành Nhật học | Creator — anime slang | Profile only | Medium (pilot) |
| [my-linh](users/hobby-passion/my-linh/profile.md) | 21 | Hà Nội | Idol J-pop (Nogizaka46) | Lurker + Off-topic creator | Profile only | Low-Medium (pilot) |
| [huu-phuc](users/hobby-passion/huu-phuc/profile.md) | 23 | Đà Nẵng | Stream game + collab VTuber | Creator — UGC video | Profile only | Low-Medium (pilot) |

### Đoàn tụ/đời sống (`doan-tu-doi-song/`) — 1 user

| User | Tuổi | Location | Mục tiêu | Role | Status | Priority |
|------|------|----------|----------|------|--------|----------|
| [thu-hang](users/doan-tu-doi-song/thu-hang/profile.md) | 28 | TP.HCM→Osaka | Zero→N3 (theo chồng đoàn tụ) | Asker + Sharer — đoàn tụ | Profile only | Medium-High |

---

## Phase 1 launch sequence — đề xuất (theo priority)

**Wave 1 (Tuần 1-2 — ramp up):**
- Minh Anh (5 concepts ready) → launch sequence 2→1→4→5→3
- Cô Mai (Helper + Creator high-priority value-share)
- Hoàng Nam (business insight, Lurker→Sharer transition)

**Wave 2 (Tuần 3-4 — diversify):**
- Bảo Trân (du học HS chuyên Nhật)
- Quốc Hùng (cựu TTS Tokutei peer voice)
- Thành Đạt (trượt-thi lại story)
- Thị Hương (TTS pre-departure vulnerability)

**Wave 3 (Tuần 5-6 — niche + lifecycle):**
- Lan Phương (EPA niche)
- Thu Hằng (đoàn tụ Osaka)
- Thanh Huyền (mẹ bỉm story)

**Wave 4 (Tuần 7-8 — pilot sub-thread):**
- Ngọc Anh + Mỹ Linh + Hữu Phúc (Hobby/passion sub-thread test reception)

**Wave 5 (Tuần 9-12 — mature/niche):**
- Tuấn Kiên (IT lurker)
- Đức Thắng (business lurker)
- Anh Dũng (HDV creator)
- Bích Ngọc (kế toán pivot)
- Hoài Linh (HS newbie)
- Minh Tú (y tế dịch — optional spotlight feature)
