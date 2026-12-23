# Migii HSK — Event Tracking (App)

**Nguồn**: eUp Docs Space MH (Migii HSK)
**Cập nhật**: 2026-04-07
**Pages**:
- [Event tracking tổng](https://baocao.eup.ai/dashboard/docs/spaces/migii-hsk) (page cũ: 99812783)
- [Event tracking App](https://baocao.eup.ai/dashboard/docs/spaces/migii-hsk) (page cũ: 99812785)

> **Lưu ý**: HSK hiện chỉ có event tracking cho App, chưa có page Web riêng.
> Cột Deploy: Debug = đang test | IOS = đã deploy iOS | Flutter = đã deploy Flutter

---

# APP EVENTS

## 1. Splash & LFO (Language First Open)

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| splash_scr_view | view | Màn đầu tiên khi user open app | — | — | ✅ |
| lfo_scr_view | view | View màn Language khi open app lần đầu | — | — | Flutter |
| lfo_continue_click | click | Bấm Continue chọn ngôn ngữ | language | en, vi, ko, ja, fr, ru | ✅ |

## 2. Onboarding

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| obd_scr_view | view | View màn đầu tiên onboarding | — | — | ✅ |
| obd_scr_get_started_click | click | Bấm Get Started | — | — | ✅ |
| noti_permission | view | Pop-up noti permission | status | allow, not_allow | ✅ |
| noti_reminder_scr_view | view | View màn daily reminder noti | — | — | ✅ |
| noti_reminder_time_click | click | Chọn thời gian noti nhắc nhở | time | 1-24 (giờ tách lẻ) | ✅ |
| noti_reminder_continue_click | click | Click tiếp tục hoàn thành cài đặt giờ học | — | — | ✅ |
| obd_signup_scr_view | view | View màn login trong onboarding | — | — | ✅ |
| obd_signup_signin_click | click | Click register/sign in trong onboarding | — | — | ✅ |
| obd_signup_skip_click | click | Click skip trong màn đăng nhập onboarding | — | — | Flutter |
| obd_google_click | click | Đăng nhập Google trong onboarding | — | — | ✅ |
| obd_apple_click | click | Đăng nhập Apple trong onboarding | — | — | ✅ |
| obd_signup_click | click | Click sign up ở màn signin onboarding | — | — | ✅ |
| obd_signin_click | click | Click sign in ở màn signin onboarding | — | — | ✅ |
| obd_signin_skip_click | click | Click skip ở màn đăng nhập onboarding | — | — | ✅ |

## 3. Signup & Signin

### Signup

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| signup_scr_view | view | View màn Create account | source | obd, setting, exam, practice, premium, roadmap | ✅ |
| signup_signup_click | click | Click đăng ký tạo tài khoản | name | (tên user) | ✅ |
| signup_signin_click | click | Click đăng nhập trong màn đăng ký | — | — | ✅ |
| signup_signin_google_click | click | Đăng nhập Google tại màn đăng ký | — | — | ✅ |
| signup_signin_apple_click | click | Đăng ký Apple tại màn đăng ký | — | — | ✅ |

### Signin

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| signin_scr_view | view | View màn đăng nhập | source | obd, setting, exam, practice, premium, roadmap, document | ✅ |
| signin_signin_click | click | Click đăng nhập | name | (tên user) | ✅ |
| signin_signup_click | click | Click vào đăng ký | — | — | ✅ |
| signin_signin_google_click | click | Đăng nhập bằng Google | — | — | ✅ |
| signin_signin_apple_click | click | Đăng nhập bằng Apple | — | — | ✅ |
| signin_skip_click | click | Click bỏ qua | — | — | ✅ |
| signed_out_click | click | Đăng xuất tại màn setting | — | — | ✅ |

## 4. Choose Level

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| choose_level_scr_view | view | View màn chọn level | source | onboarding, home | ✅ |
| choose_level_beginner_click | click | Chọn level mới bắt đầu | source | onboarding, home | ❌ |
| choose_level_HSK1_click | click | Chọn HSK1 | source | onboarding, home | ✅ |
| choose_level_HSK2_click | click | Chọn HSK2 | source | onboarding, home | ✅ |
| choose_level_HSK3_click | click | Chọn HSK3 | source | onboarding, home | ✅ |
| choose_level_HSK4_click | click | Chọn HSK4 | source | onboarding, home | ✅ |
| choose_level_HSK5_click | click | Chọn HSK5 | source | onboarding, home | ✅ |
| choose_level_HSK6_click | click | Chọn HSK6 | source | onboarding, home | ✅ |
| choose_level_HSK789_click | click | Chọn HSK7-8-9 | source | onboarding, home | ✅ |
| choose_level_continue_click | click | Click "tiếp tục" ở màn choose level | source | onboarding, home | ✅ |

## 5. Home (HSK1-6)

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| home_scr_view | view | View màn home | level | Beginner, HSK1-6, HSK789 | ✅ |
| home_listening_click | click | Click Listening | — | — | ✅ |
| home_reading_click | click | Click Reading | — | — | ✅ |
| home_writing_click | click | Click Writing | — | — | ✅ |
| home_online_trial_exam_click | click | Click thi thử online | — | — | ✅ |
| home_trial_exam_click | click | Click thi thử | — | — | ✅ |
| home_roadmap_click | click | Click roadmap | — | — | ✅ |
| home_theory_click | click | Click theory | — | — | ✅ |
| home_hskk_click | click | Click HSKK | — | — | ✅ |
| home_scanQR_click | click | Click scan exam QR code | — | — | ✅ |
| home_document_click | click | Click document | — | — | ✅ |
| home_recommended_click | click | Click mục đề xuất luyện tập | — | — | ✅ |
| home_history_practice_click | click | Click bài trong lịch sử luyện tập | — | — | ✅ |
| home_history_practice_start_click | click | Click "Start Now" history practice (user chưa từng luyện) | — | — | ✅ |
| home_history_trialexam_click | click | Click đề thi đã làm | — | — | ✅ |
| home_history_trialexam_start_click | click | Click "Start Now" history trial exam (user chưa từng thi) | — | — | ✅ |
| home_saved_vocabulary_click | click | Click từ vựng đã lưu | — | — | ✅ |
| home_saved_grammar_click | click | Click ngữ pháp đã lưu | — | — | ✅ |
| home_saved_question_click | click | Click câu hỏi đã lưu | — | — | ✅ |
| home_tab_exam_click | click | Click tab Đề thi (nav bar) | — | — | ✅ |
| home_tab_roadmap_click | click | Click tab Lộ trình (nav bar) | — | — | ✅ |
| home_tab_premium_click | click | Click tab Premium (nav bar) | — | — | ✅ |
| home_tab_setting_click | click | Click tab Setting (nav bar) | — | — | ✅ |

### Scan QR / Search Exam

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| home_scr_search_exam | view | View màn quét QR/ID | level | HSK1-6, HSK789 | ✅ |
| search_question_exam_QR | action | Quét mã QR thành công | level | HSK1-6, HSK789 | ✅ |
| search_question_exam_ID_click | click | Quét mã ID thành công | level | HSK1-6, HSK789 | ✅ |

### Home (Beginner) — Chưa deploy

| Event Name | Type | Description | Deploy |
|------------|------|-------------|--------|
| beginner_scr_view | view | View màn chính Beginner | ❌ |
| beginner_HSK_introduction_click | click | Click giới thiệu HSK | ❌ |
| beginner_exam_structure_click | click | Click cấu trúc đề thi | ❌ |
| beginner_exam_registration_click | click | Click đăng ký thi | ❌ |
| beginner_migii_features_click | click | Click tính năng Migii | ❌ |
| beginner_HSK1_theory_click | click | Click lý thuyết HSK1 | ❌ |
| beginner_start_conquering_HSK1_click | click | Click bắt đầu chinh phục HSK1 | ❌ |

### Home (HSK7-8-9)

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| hsk789_scr_view | view | View màn chính HSK789 | level | HSK789 | ✅ |
| hsk789_scr_vocab_click | click | Click từ vựng tại home HSK789 | level | HSK789 | ✅ |
| hsk789_scr_sample_exam_click | click | Click đề thi thử tại home HSK789 | level | HSK789 | Flutter |

## 6. Listening Practice

> Level: HSK1-6. Mỗi level có các dạng bài (kind) khác nhau.

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| listen_scr_view | view | View màn listen | level | HSK1-6 | ✅ |
| listen_kind_click | click | Click vào 1 dạng bài | level + kind | HSK1-6 + true_or_false, choose_the_right_picture, match_picture_with_audio, short_conversation, medium_conversation, intermediate_conversation, right_or_wrong, advanced_listening, short_comprehension, inter_long_comprehension, conversation, interview, long_conver_paragraph | ✅ |
| listen_intro_scr_view | view | Màn giới thiệu dạng + cài đặt câu hỏi | level + kind | (như trên) | ✅ |
| listen_kind_start_click | click | Click Start | level + kind | (như trên) | ✅ |
| listen_kind_doing_scr_view | view | Màn đang làm bài | level + kind | (như trên) | ✅ |
| listen_kind_submit_click | click | Nộp bài | level + kind | (như trên) | ✅ |
| listen_kind_history_pra_scr_view | view | Màn lịch sử luyện tập nghe | level + kind | (như trên) | ✅ |
| listen_kind_history_pra_cont_click | click | Click tiếp tục trong lịch sử | level + kind | (như trên) | ✅ |
| listen_kind_history_pra_another_click | click | Click làm bài khác | level + kind | (như trên) | ✅ |

## 7. Reading Practice

> Level: HSK1-6

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| read_scr_view | view | View màn reading | level | HSK1-6 | ✅ |
| read_kind_click | click | Click vào 1 dạng bài | level + kind | HSK1-6 + true_or_false, match_picture_w_sentence, question_n_answer, fill_in_the_blank, short_passage, arrange_sentence, long_passage, choose_wrong_sentence | ✅ |
| read_intro_scr_view | view | Màn giới thiệu dạng | level + kind | (như trên) | ✅ |
| read_kind_start_click | click | Click Start | level + kind | (như trên) | ✅ |
| read_kind_doing_scr_view | view | Màn đang làm bài | level + kind | (như trên) | ✅ |
| read_kind_submit_click | click | Nộp bài | level + kind | (như trên) | ✅ |
| read_kind_history_pra_scr_view | view | Màn lịch sử luyện tập đọc | level + kind | (như trên) | ✅ |
| read_kind_history_pra_cont_click | click | Click tiếp tục | level + kind | (như trên) | ✅ |
| read_kind_history_pra_another_click | click | Click làm bài khác | level + kind | (như trên) | ✅ |

## 8. Writing Practice

> Level: HSK3-6

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| write_scr_view | view | View màn writing | level | HSK3-6 | ✅ |
| write_kind_click | click | Click vào 1 dạng bài | level + kind | HSK3-6 + form_sentence, fill_in_the_blank, construct_sentence, write_para_use_vocab, write_para_base_picture, summarize | ✅ |
| write_intro_scr_view | view | Màn giới thiệu dạng | level + kind | (như trên) | ✅ |
| write_kind_start_click | click | Click Start | level + kind | (như trên) | ✅ |
| write_kind_doing_scr_view | view | Màn đang làm bài | level + kind | (như trên) | ✅ |
| write_kind_submit_click | click | Nộp bài | level + kind | (như trên) | ✅ |
| write_kind_history_pra_scr_view | view | Màn lịch sử luyện tập viết | level + kind | (như trên) | ✅ |
| write_kind_history_pra_cont_click | click | Click tiếp tục | level + kind | (như trên) | ✅ |
| write_kind_history_pra_another_click | click | Click làm bài khác | level + kind | (như trên) | ✅ |

### AI Writing Features (HSK4-6)

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| write_kind_pra_AI_review_click | click | Click AI review khi làm bài viết | level + kind | HSK4-6 + (writing kinds) | ✅ |
| write_kind_pra_hint_click | click | Click gợi ý khi làm bài viết | level + kind | HSK4-6 + (writing kinds) | ✅ |
| write_kind_pra_cmt_click | click | Click comment khi làm bài viết | level + kind | HSK4-6 + (writing kinds) | ✅ |
| write_kind_pra_share_click | click | Click chia sẻ khi làm bài viết | level + kind | HSK4-6 + construct_sentence, write_para_use_vocab, write_para_base_picture, summarize | ✅ |

## 9. Theory (Lý thuyết)

### Vocab

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| theory_download_data_scr_view | view | Màn tải dữ liệu | — | — | ✅ |
| theory_download_data_click | click | Ấn tải dữ liệu | — | — | ✅ |
| theory_vocab_scr_view | view | View màn vocab | — | — | ✅ |
| theory_vocab_search_click | click | Click tìm kiếm trong từ vựng | — | — | ✅ |
| theory_vocab_unit_click | click | Chọn unit | unit | HSK1: 1-26, HSK2: 1-43, HSK3: 1-60, HSK4: 1-73, HSK5: 1-108, HSK6: 1-170, HSK789: 1-234 | ✅ |
| theory_vocab_unit_scr_view | view | View danh sách từ | unit | (như trên) | ✅ |
| theory_vocab_kind_click | click | Chọn chức năng học | kind | flashcard, definition, speak_practice, choose_word | ✅ |
| theory_vocab_test_click | click | Bấm test | unit | (theo level) | Flutter |
| theory_vocab_test_doing_scr_view | view | Màn đang test | unit | (theo level) | ✅ |
| theory_vocab_test_result_scr_view | view | Màn kết quả test | unit | (theo level) | Flutter |
| theory_vocab_flc_click | click | Click flashcards | unit | (theo level) | ✅ |
| theory_vocab_flc_doing_scr_view | view | Màn flashcards | unit | (theo level) | ✅ |
| theory_vocab_flc_results_scr_view | view | Kết quả flashcard | unit | (theo level) | Flutter |
| theory_vocab_flc_results_cont_click | click | Click tiếp tục tại kết quả flashcard | unit | (theo level) | Flutter |
| theory_vocab_flc_results_rfs_click | click | Click refresh tại kết quả flashcard | unit | (theo level) | Flutter |

### Grammar

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| theory_gram_scr_view | view | View màn grammar | — | — | Flutter |
| theory_gram_search_click | click | Click tìm kiếm ngữ pháp | — | — | Flutter |
| theory_gram_unit_click | click | Chọn unit grammar | unit | HSK1: 1-2, HSK2: 1-5, HSK3: 1-7, HSK4: 1-8, HSK5: 1-2, HSK6: 0 | Flutter |
| theory_gram_unit_scr_view | view | View danh sách ngữ pháp | unit | (như trên) | Flutter |

### Chinese Character (Chữ Hán) — HSK1-2

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| theory_character_scr_view | view | View màn chữ Hán | — | — | Flutter |
| theory_character_search_click | click | Click tìm kiếm chữ Hán | — | — | Flutter |
| theory_character_unit_click | click | Chọn unit chữ Hán | unit | HSK1: 1-44, HSK2: 1-57 | Flutter |
| theory_character_unit_scr_view | view | View danh sách Hán tự | unit | (như trên) | Flutter |
| theory_character_kind_click | click | Chọn chức năng | kind | flashcard, writing, type_word, fill_word, choose_word | Flutter |
| theory_character_test_click | click | Bấm test | unit | (theo level) | Flutter |
| theory_character_test_doing_scr_view | view | Màn đang test | unit | (theo level) | Flutter |
| theory_character_test_result_scr_view | view | Kết quả test | unit | (theo level) | Flutter |
| theory_character_flc_click | click | Click flashcards | unit | (theo level) | Flutter |
| theory_character_flc_doing_scr_view | view | Màn flashcards | unit | (theo level) | Flutter |
| theory_character_flc_results_scr_view | view | Kết quả flashcard | unit | (theo level) | Flutter |
| theory_character_flc_results_cont_click | click | Click tiếp tục | unit | (theo level) | Flutter |
| theory_character_flc_results_rfs_click | click | Click refresh | unit | (theo level) | Flutter |
| theory_character_writing_click | click | Click luyện viết | unit | (theo level) | Flutter |
| theory_character_choose_word_click | click | Click chọn từ | unit | (theo level) | Flutter |
| theory_character_type_word_click | click | Click gõ từ | unit | (theo level) | Flutter |
| theory_character_fill_word_click | click | Click điền từ | unit | (theo level) | Flutter |

## 10. Roadmap (Lộ trình)

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| roadmap_scr_view | view | View màn lộ trình lần đầu | source | roadmap_home, roadmap_tab | ✅ |
| roadmap_start_scr_view | view | Màn giới thiệu trước test đầu vào | — | — | ✅ |
| roadmap_get_started_click | click | Bấm bắt đầu test đầu vào | — | — | ✅ |
| roadmap_doing_scr_view | view | Đang làm test đầu vào | — | — | ✅ |
| roadmap_get_submit_click | click | Nộp bài test đầu vào | — | — | ✅ |
| roadmap_result_scr_view | view | Kết quả test đầu vào | — | — | ✅ |
| roadmap_result_cont_click | click | Click tiếp tục tại kết quả | — | — | ✅ |
| roadmap_accomplishment_goals_view | view | Màn đặt mục tiêu hoàn thành | — | — | ✅ |
| roadmap_accomplishment_goals_click | click | Chọn số ngày hoàn thành | day | 30, 60, 90, 120 | ✅ |
| roadmap_day_scr_view | view | Màn các bài học theo ngày | — | — | ✅ |
| roadmap_practice_q_scr_view | view | Câu hỏi luyện tập trong lộ trình | level | HSK1-6, HSK789 | ✅ |
| roadmap_practice_r_scr_view | view | Kết quả luyện tập trong lộ trình | level | HSK1-6, HSK789 | ✅ |
| roadmap_assessment_q_scr_view | view | Câu hỏi đánh giá trong lộ trình | level | HSK1-6, HSK789 | ✅ |
| roadmap_assessment_r_scr_view | view | Kết quả đánh giá trong lộ trình | level | HSK1-6, HSK789 | ✅ |
| roadmap_exam_q_scr_view | view | Câu hỏi đề thi trong lộ trình | level | HSK1-6, HSK789 | ✅ |
| roadmap_exam_r_scr_view | view | Kết quả đề thi trong lộ trình | level | HSK1-6, HSK789 | ✅ |

## 11. Online Trial Exam (Thi thử online)

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| online_trial_exam_scr_view | view | View màn thi thử online | — | — | ✅ |
| online_trial_exam_noti_click | click | Click nhận thông báo nhắc khi thi bắt đầu | — | — | Flutter |
| online_trial_exam_start_click | click | Bắt đầu thi thử online | — | — | Flutter |
| online_trial_exam_doing_scr_view | view | Đang làm bài thi | — | — | Flutter |
| online_trial_exam_finish_click | click | Kết thúc bài thi | — | — | Flutter |
| online_trial_exam_result | view | Màn kết quả lời khuyên | — | — | Flutter |

## 12. Trial Exam (Đề thi thử)

### Chung

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| trial_exam_scr_view | view | View màn đề thi thử | source | trial_exam_home, trial_exam_tab, trial_exam_history_start | ✅ |
| trial_exam_level_click | click | Chọn cấp độ đề | level | HSK1-6, HSK789 | ✅ |

### Skill Test (Đề kỹ năng)

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| trial_exam_skill_click | click | Click đề thi kỹ năng | level + test_No | HSK1-6, HSK789 + 1-100 | ✅ |
| trial_exam_skill_start_click | click | Bắt đầu kỹ năng test | level + test_No | (như trên) | Flutter |
| trial_exam_skill_do_again_click | click | Làm lại kỹ năng test | level + test_No | (như trên) | Flutter |
| trial_exam_skill_PDF_click | click | Click PDF trên đề thi | level + test_No | (như trên) | Flutter |
| trial_exam_skill_PDF_view_click | click | Xem bản in PDF | level + test_No | (như trên) | Flutter |
| trial_exam_skill_PDF_intro_click | click | Click giới thiệu PDF | level + test_No | (như trên) | Flutter |
| trial_exam_skill_doing_scr_view | view | Đang làm bài kỹ năng | level + test_No | (như trên) | ✅ |
| trial_exam_skill_submit_click | click | Nộp bài kỹ năng | level + test_No | (như trên) | ✅ |
| trial_exam_skill_result_scr_view | view | Kết quả kỹ năng (có certificate) | level + test_No | (như trên) | ✅ |
| trial_exam_skill_result_ans_click | click | Click đáp án + giải thích | level + test_No | (như trên) | Flutter |
| ttrial_exam_skill_result_do_another_click | click | Làm bài khác | level + test_No | (như trên) | ✅ |
| trial_exam_skill_result_share_click | click | Chia sẻ kết quả | level + test_No | (như trên) | ✅ |
| trial_exam_skill_result_ans_detail_click | click | Xem chi tiết đáp án | level + test_No | (như trên) | ✅ |

### Full Test (Đề đầy đủ)

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| trial_exam_full_click | click | Click đề full test | level + test_No | HSK1-6, HSK789 + 1-100 | ✅ |
| trial_exam_full_start_click | click | Bắt đầu full test | level + test_No | (như trên) | Flutter |
| trial_exam_full_do_again_click | click | Làm lại full test | level + test_No | (như trên) | Flutter |
| trial_exam_full_PDF_click | click | Click PDF | level + test_No | (như trên) | Flutter |
| trial_exam_full_PDF_view_click | click | Xem bản in PDF | level + test_No | (như trên) | Flutter |
| trial_exam_full_PDF_intro_click | click | Click giới thiệu PDF | level + test_No | (như trên) | Flutter |
| trial_exam_full_doing_scr_view | view | Đang làm full test | level + test_No | (như trên) | ✅ |
| trial_exam_full_submit_click | click | Nộp bài full test | level + test_No | (như trên) | ✅ |
| trial_exam_full_result_scr_view | view | Kết quả (có certificate) | level + test_No | (như trên) | ✅ |
| trial_exam_full_result_ans_click | click | Click đáp án | level + test_No | (như trên) | Flutter |
| ttrial_exam_full_result_do_another_click | click | Làm bài khác | level + test_No | (như trên) | ✅ |
| trial_exam_full_result_share_click | click | Chia sẻ kết quả | level + test_No | (như trên) | ✅ |
| trial_exam_full_result_ans_detail_click | click | Xem chi tiết đáp án | level + test_No | (như trên) | Flutter |

### Advance Test (Đề nâng cao) — HSK3-6, HSK789

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| trial_exam_adv_click | click | Click đề advance | level + test_No | HSK3-6, HSK789 + 1-3 | Flutter |
| trial_exam_adv_start_click | click | Bắt đầu | level + test_No | (như trên) | Flutter |
| trial_exam_adv_do_again_click | click | Làm lại | level + test_No | (như trên) | Flutter |
| trial_exam_adv_PDF_click | click | Click PDF | level + test_No | (như trên) | Flutter |
| trial_exam_adv_PDF_view_click | click | Xem bản in | level + test_No | (như trên) | Flutter |
| trial_exam_adv_PDF_intro_click | click | Giới thiệu PDF | level + test_No | (như trên) | Flutter |
| trial_exam_adv_doing_scr_view | view | Đang làm | level + test_No | (như trên) | Flutter |
| trial_exam_adv_submit_click | click | Nộp bài | level + test_No | (như trên) | Flutter |
| trial_exam_adv_result_scr_view | view | Kết quả | level + test_No | (như trên) | Flutter |
| trial_exam_adv_result_ans_click | click | Click đáp án | level + test_No | (như trên) | Flutter |
| ttrial_exam_adv_result_do_another_click | click | Làm bài khác | level + test_No | (như trên) | Flutter |
| trial_exam_adv_result_share_click | click | Chia sẻ | level + test_No | (như trên) | Flutter |
| trial_exam_adv_result_ans_detail_click | click | Chi tiết đáp án | level + test_No | (như trên) | Flutter |

### Test cũ (HSK1-2 — format cũ)

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| trial_exam_test_click | click | Click đề thi (format cũ) | level + test_No | HSK1-2 + 1-100 | Flutter |
| trial_exam_test_start_click | click | Bắt đầu | level + test_No | (như trên) | Flutter |
| trial_exam_test_do_again_click | click | Làm lại | level + test_No | (như trên) | Flutter |
| trial_exam_test_PDF_click | click | Click PDF | level + test_No | (như trên) | Flutter |
| trial_exam_test_PDF_view_click | click | Xem bản in | level + test_No | (như trên) | Flutter |
| trial_exam_test_PDF_intro_click | click | Giới thiệu PDF | level + test_No | (như trên) | Flutter |
| trial_exam_test_doing_scr_view | view | Đang làm | level + test_No | (như trên) | Flutter |
| trial_exam_test_submit_click | click | Nộp bài | level + test_No | (như trên) | Flutter |
| trial_exam_result_scr_view | view | Kết quả | level + test_No | (như trên) | Flutter |
| trial_exam_result_answers_click | click | Click đáp án | level + test_No | (như trên) | Flutter |
| trial_exam_result_do_another_click | click | Làm bài khác | level + test_No | (như trên) | Flutter |
| trial_exam_result_share_click | click | Chia sẻ | level + test_No | (như trên) | Flutter |
| trial_exam_result_answer_detail_click | click | Chi tiết đáp án | level + test_No | (như trên) | Flutter |

## 13. Document (Tài liệu)

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| document_scr_view | view | View màn tài liệu | — | — | ✅ |

## 14. HSKK (Luyện nói HSK)

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| hskk_scr_view | view | View màn HSKK | — | — | ✅ |
| hskk_practice_kind_click | click | Click dạng luyện tập HSKK | kind | listen_and_repeat, listen_and_answer, describe_the_painting, speak_the_paragraph | ✅ |
| hskk_practice_ans_click | click | Click đáp án luyện tập HSKK | — | — | ✅ |
| hskk_trial_exam_click | click | Click đề thi HSKK | unit | HSK3-6: 1-8 | ✅ |
| hskk_trial_exam_start_click | click | Click bắt đầu luyện đề | — | — | ✅ |
| hskk_trial_exam_cont_click | click | Click tiếp tục tại giới thiệu | — | — | ✅ |
| hskk_trial_exam_setting_click | click | Click cài đặt trong luyện đề | — | — | ✅ |
| hskk_trial_exam_mic_click | click | Click micro trong bài thi | — | — | ✅ |
| hskk_trial_exam_skip_click | click | Click bỏ qua | — | — | ✅ |
| hskk_trial_exam_quit_click | click | Click thoát làm đề | — | — | ✅ |
| hskk_trial_exam_result_scr_view | view | Kết quả luyện đề HSKK | — | — | ✅ |

## 15. Premium & Payment

### Premium Screen

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| premium_scr_view | view | View màn premium | source | practice_listen, practice_read, practice_write, theory_chinese_character, theory_vocab, theory_grammar, HSKK_practice_ans, HSKK_trial_exam, document, roadmap, full_test, adv_test, skill_test, tab, banner_top1, banner_top2, popup, pay_wall | ✅ |
| premium_package_click | click | Chọn gói | package | lifetime, 1_year, 3_months | ✅ |
| premium_video_KOC_click | click | Click video KOC | KOC | 1-4 | ✅ |
| premium_restore_click | click | Khôi phục thanh toán | — | — | ✅ |
| premium_buynow_click | click | Click nâng cấp | — | — | ✅ |
| premium_scr_scroll | scroll | Cuộn trang premium | — | — | ✅ |

### Payment

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| premium_payment_scr_view | view | View màn thanh toán | — | — | ✅ |
| premium_payment_package_click | click | Đổi gói trong thanh toán | package | lifetime, 1_year, 3_months | ✅ |
| premium_payment_code_click | click | Áp dụng mã giảm giá | code | (mã giảm giá) | Flutter |
| premium_payment_transfer_click | click | Thanh toán chuyển khoản | — | — | Flutter |
| premium_payment_store_click | click | Thanh toán qua store | — | — | Flutter |
| premium_payment_click | click | Click thanh toán | — | — | Flutter |
| payment_popup_bank_inf_click | click | Copy thông tin CK | kind | account_name, bank_name, account_number, content, download_QR | Flutter |
| payment_popup_support_click | click | Click hỗ trợ | kind | fanpage, email, hotline | Flutter |

### Subscription Events

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| subscription__completed | action | Thanh toán sub thành công | subscription_id + plan_name + percent + sale | migii_sub_1year_sale50/60/70, migii_sub_3month_sale10; plan: sub_1year, sub_3month; percent: 0-70; sale: none, daily, event, auto1, auto2 | Flutter |
| subscription_renewed | action | Gia hạn sub thành công | subscription_id + plan_name | (như trên) | Flutter |
| subscription_cancelled | action | Hủy đăng ký | subscription_id + plan_name + cancel_reason | (như trên) + user_request | Flutter |
| subscription_failed | action | Mua hàng thất bại | product_id | (như trên) | Flutter |

### In-App Purchase Events

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| purchase_initiated | action | Bắt đầu thanh toán | product_id + product_name + percent + sale | migii_pre_lifetime_sale50/60/70; pre_lifetime; 0-70; none/daily/event/auto1/auto2 | ✅ |
| purchase_completed | action | Thanh toán hoàn tất | product_id + product_name + percent + sale | (như trên) | Flutter |
| purchase_failed | action | Mua hàng thất bại | product_id + product_name + error_code + error_message | (như trên) | ✅ |

## 16. Banner & Popup

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| banner_top1_click | click | Click banner top 1 tại home | — | — | Flutter |
| banner_top2_click | click | Click banner top 2 tại home | — | — | Flutter |
| home_popup_daily_click | click | Click popup daily ở home | — | — | Flutter |
| home_popup_premium_click | click | Click popup sale MKT tại home | — | — | ✅ |

## 17. Dialog (Unlock Premium)

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| unlock_scr_view | view | Dialog Premium (tính năng khóa) | source + level | practice_listen/read/write, theory_chinese_character/vocab/grammar, HSKK_practice_ans/trial_exam, document, roadmap, full_test, adv_test, skill_test + Beginners/HSK1-6/HSK789 | Flutter |
| unlock_upgrade_click | click | Click tìm hiểu thêm trên dialog | source + level | (như trên) | Flutter |
| dialog_popup_auto_sale_scr_view | view | View popup sale tự động | — | — | Flutter |
| dialog_popup_auto_sale_click | click | Click sale tự động | — | — | Flutter |
| dialog_payment_transfer_src_view | view | View dialog thanh toán CK | — | — | Flutter |

## 18. Setting

| Event Name | Type | Description | Params | Param Values | Deploy |
|------------|------|-------------|--------|--------------|--------|
| setting_scr_view | view | View màn cài đặt | — | — | ❌ |
| setting_language_click | click | Chọn ngôn ngữ | language | en, vi, ko, ja, fr, ru | ❌ |
| setting_dark_mode_click | click | Chế độ tối | — | — | ❌ |
| setting_study_reminder_click | click | Nhắc nhở học tập | time | 08:00-12:00, 13:00-16:00, 17:00-21:00, 22:00-02:00, 03:00-07:00, off | ❌ |
| setting_download_manager_click | click | Quản lý tải xuống | — | — | ❌ |
| setting_feedback_click | click | Phản hồi và hỗ trợ | — | — | ❌ |
| setting_rate_click | click | Đánh giá ứng dụng | — | — | ❌ |
| setting_term_click | click | Điều khoản/chính sách | — | — | ❌ |
| setting_log_out_click | click | Đăng xuất | — | — | ❌ |

---

# TỔNG KẾT

| Platform | Số screens/features | Số events (ước tính) | Ghi chú |
|----------|-------------------|---------------------|---------|
| **App** | 18 khu vực | ~260+ events | Splash → Setting. Bao gồm HSKK, Chinese Character, AI Writing, Subscription + IAP events |
| **Web** | — | Chưa có | Chưa có page event tracking web riêng |
| **Tổng** | — | **~260+ events** | Bao phủ: Onboarding → Learn → Practice → Exam → Premium → Payment |

### So sánh HSK vs TOPIK

| Tiêu chí | HSK | TOPIK |
|----------|-----|-------|
| Levels | Beginner, HSK1-6, HSK789 | TOPIK I, TOPIK II, EPS |
| Practice skills | Listen, Read, Write | Listen, Read, Write, Speak |
| Đặc biệt | HSKK (luyện nói riêng), Chinese Character, AI Writing (HSK4-6) | Speaking practice tích hợp, Video lessons, Pronunciation |
| Exam types | Skill Test, Full Test, Advance Test | Full, Mini, Hard |
| Web events | ❌ Chưa có | ✅ ~180+ events |
| Deploy status | Nhiều event chưa deploy (Flutter only) | Đa phần đã deploy |

### Các nhóm event chính theo mục đích tracking

| Nhóm | Mục đích | Ví dụ events |
|------|----------|-------------|
| **Acquisition** | Đo nguồn user, onboarding flow | lfo_*, obd_*, choose_level_* |
| **Activation** | User bắt đầu sử dụng core features | home_*_click, roadmap_get_started_click |
| **Engagement** | Đo mức độ tương tác với tính năng | listen/read/write_kind_doing_scr_view, theory_*, hskk_* |
| **Retention** | Đo quay lại, hoàn thành | roadmap_day_scr_view, *_history_pra_*, home_history_* |
| **Revenue** | Đo chuyển đổi và thanh toán | premium_*, subscription_*, purchase_*, unlock_* |

---

## Related Documents

- [[2026-Q1-HSK-lions-converted]] — LIONS Report HSK Q1/2026
- [[migii-topik-event-tracking]] — Event Tracking Migii TOPIK (để so sánh cross-product)
- [[2026-Q1-LIONS-overview-converted]] — LIONS Overview Q1/2026
