# Migii TOPIK — Event Tracking (App + Web)

**Nguồn**: eUp Docs Space MTOPIK
**Cập nhật**: 2026-04-07
**Pages**:
- [Event tracking tổng](https://baocao.eup.ai/dashboard/docs/spaces/migii-topik) (page cũ: 99812776)
- [Event tracking App](https://baocao.eup.ai/dashboard/docs/spaces/migii-topik) (page cũ: 99812778)
- [Event tracking Web](https://baocao.eup.ai/dashboard/docs/spaces/migii-topik) (page cũ: 99812781)

---

# PHẦN 1: APP EVENTS

## 1. Splash & LFO (Language First Open)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| splash_scr_view | view | Màn đầu tiên khi user open app | — | — |
| lfo_scr_view | view | View màn Language khi open app lần đầu | — | — |
| lfo_continue_click | click | Bấm Continue hoàn thành chọn ngôn ngữ | language | en, vi, ja, fr, id, cn, tw, de, es, it, hi, pt, ru, th, tr, ne, km, si, bn, my |

## 2. Onboarding

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| obd_scr_view | view | View màn đầu tiên onboarding | — | — |
| obd_scr_get_started_click | click | Bấm Get Started | — | — |
| daily_reminder_scr_view | view | View màn daily reminder đầu tiên | — | — |
| daily_reminder_click | click | Lựa chọn nhận noti nhắc nhở | status | yes, no |
| noti_permission | view | Pop-up noti permission | status | allow, not_allow |
| daily_reminder_2_scr_view | view | View màn daily reminder thứ hai (chọn giờ) | — | — |
| daily_reminder_2_save_click | click | Click save chọn giờ remind | time | 07:01-12:00, 12:01-16:00, 16:01-21:00, 21:01-02:00, 02:01-07:00 |
| daily_reminder_2_skip_click | click | Click bỏ qua tại màn nhắc nhở | — | — |
| obd_signup_scr_view | view | View màn login trong onboarding | — | — |
| obd_signup_signin_click | click | Click register/sign in trong onboarding | — | — |
| obd_signup_skip_click | click | Click skip trong màn đăng nhập onboarding | — | — |

## 3. Signup & Signin

### Signup

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| signup_scr_view | view | View màn Create account | source | obd, setting, exam, practice, premium, roadmap, invoice_grammar, invoice_mia, test_level_roadmap, read_newspaper, pronunciation |
| signup_signup_click | click | Click đăng ký thành công | value | name, email |
| signup_signin_google_click | click | Đăng nhập bằng Google thành công | — | — |
| signup_signin_apple_click | click | Đăng nhập bằng Apple thành công (iOS) | — | — |
| signup_signin_click | click | Click đăng nhập | — | — |
| signup_skip_click | click | Bỏ qua đăng nhập | — | — |

### Signin

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| signin_src_view | view | View màn đăng nhập | source | obd, setting, exam, practice, premium, roadmap |
| signin_signin_click | click | Click đăng nhập | email | (email user) |
| signin_signin_google_click | click | Đăng nhập bằng Google | — | — |
| signin_signin_apple_click | click | Đăng nhập bằng Apple (iOS) | — | — |
| signin_signup_click | click | Click vào đăng ký | — | — |
| signin_forgot_password_click | click | Click quên mật khẩu | — | — |
| signed_out_click | click | Đăng xuất tại màn setting | — | — |

## 4. Survey

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| survey_scr_view | view | View màn khảo sát | — | — |
| survey_search_click | click | Hoàn thành lựa chọn Search | — | — |
| survey_w_of_m_click | click | Word of mouth | — | — |
| survey_facebook_instagram_click | click | Facebook/Instagram | — | — |
| survey_tiktok_click | click | TikTok | — | — |
| survey_youtube_click | click | YouTube | — | — |
| survey_app_store_chPlay_click | click | App Store/CH Play | — | — |
| survey_celebrities_influencer_click | click | Celebrities/Influencer | — | — |
| survey_shared_contents_click | click | Shared contents | — | — |
| survey_other_click | click | Other | — | — |
| survey_next_click | click | Bấm Next | — | — |

## 5. Choose Level

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| choose_level_scr_view | view | View màn chọn level | source | onboarding, home |
| choose_level_topik_I_click | click | Chọn TOPIK I | — | — |
| choose_level_topik_II_click | click | Chọn TOPIK II | — | — |
| choose_level_topik_EPS_click | click | Chọn EPS-TOPIK | — | — |

## 6. Home

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| home_scr_view | view | View màn home | level | topikI, topikII, eps |
| banner_top1_click | click | Click banner top 1 | level | topikI, topikII, eps |
| banner_top2_click | click | Click banner top 2 | level | topikI, topikII, eps |
| home_pra_listening_click | click | Click Listening trong luyện tập | level | topikI, topikII, eps |
| home_pra_reading_click | click | Click Reading trong luyện tập | level | topikI, topikII, eps |
| home_pra_writing_click | click | Click Writing trong luyện tập | — | — |
| home_pra_speaking_click | click | Click Speaking trong luyện tập | — | — |
| home_document_click | click | Click tài liệu | level | topikI, topikII, eps |
| home_theory_click | click | Click lý thuyết | level | topikI, topikII, eps |
| home_tips_click | click | Click tips | level | topikI, topikII, eps |
| home_exp_click | click | Click kinh nghiệm thi | level | topikI, topikII, eps |
| home_roadmap_click | click | Click lộ trình theo ngày | level | topikI, topikII, eps |
| home_search_verb_click | click | Click tra động từ | level | topikI, topikII, eps |
| home_pronunciation_click | click | Click phát âm | level | topikI, topikII, eps |
| home_redo_wrong_click | click | Click làm lại câu sai | level | topikI, topikII, eps |
| home_search_exam_click | click | Click tìm đề thi | level | topikI, topikII, eps |
| home_video_click | click | Click video | level | topikI, topikII, eps |
| home_rcm_practice_click | click | Click icon luyện tập đề xuất | level | topikI, topikII, eps |
| home_history_click | click | Click lịch sử | level | topikI, topikII, eps |
| home_saved_click | click | Click đã lưu | level | topikI, topikII, eps |
| home_exam_schedule_click | click | Click lịch thi | level | topikI, topikII, eps |
| home_gram_analys_try_using_click | click | Click "Dùng thử" phân tích ngữ pháp | level | topikI, topikII, eps |
| home_gram_analys_analyze_click | click | Click "Analyze" phân tích ngữ pháp | level | topikI, topikII, eps |
| home_gram_analys_upgrade_click | click | Click nâng cấp phân tích ngữ pháp | level | topikI, topikII, eps |
| home_tab_exam_click | click | Click tab Đề thi (navigation bar) | level | topikI, topikII, eps |
| home_tab_roadmap_click | click | Click tab Lộ trình (navigation bar) | level | topikI, topikII, eps |
| home_tab_premium_click | click | Click tab Premium (navigation bar) | level | topikI, topikII, eps |
| home_tab_person_click | click | Click tab Cá nhân (navigation bar) | level | topikI, topikII, eps |
| home_dictionary_click | click | Click từ điển | — | — |
| home_dictionary_scr_view | view | View màn từ điển | — | — |

## 7. Saved & History

### Saved

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| home_saved_vocabulary_click | click | Click từ vựng đã lưu | level | topikI, topikII, eps |
| home_saved_grammar_click | click | Click ngữ pháp đã lưu | level | topikI, topikII, eps |
| home_saved_question_click | click | Click câu hỏi đã lưu | level | topikI, topikII, eps |

### History

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| history_training_click | click | Click bài trong lịch sử luyện tập | level | topikI, topikII, eps |
| history_exam_click | click | Click đề thi đã làm | level | topikI, topikII, eps |
| history_minitest_click | click | Click mini test đã làm | level | topikI, topikII, eps |

## 8. Listening (Luyện nghe)

> Pattern chung cho 3 level: **topikI**, **topikII**, **eps**
> Prefix: `listen_[level]_`

| Event Name Pattern | Type | Description | Params | Param Values |
|-------------------|------|-------------|--------|--------------|
| listen_[level]_scr_view | view | View màn danh sách dạng nghe | — | — |
| listen_[level]_part_click | click | Click chọn dạng bài | part_No | 1-8 (topikI), 1-7 (topikII, eps) |
| listen_[level]_part_inst_scr_view | view | View màn giới thiệu | part_No | (như trên) |
| listen_[level]_part_test_mode_click | click | Click chọn chế độ kiểm tra | part_No | (như trên) |
| listen_[level]_part_start_click | click | Click Start | part_No | (như trên) |
| listen_[level]_doing_scr_view | view | Màn đang làm bài | part_No | (như trên) |
| listen_[level]_part_submit_click | click | Click nộp bài | part_No | (như trên) |
| listen_[level]_part_result_scr_view | view | View màn kết quả | part_No | (như trên) |
| listen_[level]_result_show_scr_view | view | Màn "Show answers" | part_No | (như trên) |

## 9. Reading (Luyện đọc)

> Pattern chung cho 3 level: **topikI** (part 1-7), **topikII** (part 1-8), **eps** (part 1-8)
> Prefix: `read_[level]_`

| Event Name Pattern | Type | Description | Params | Param Values |
|-------------------|------|-------------|--------|--------------|
| read_[level]_scr_view | view | View màn danh sách dạng đọc | — | — |
| read_[level]_part_click | click | Click chọn dạng bài | part_No | (theo level) |
| read_[level]_part_inst_scr_view | view | View màn giới thiệu | part_No | (theo level) |
| read_[level]_part_test_mode_click | click | Click chọn chế độ kiểm tra | part_No | (theo level) |
| read_[level]_part_start_click | click | Click Start | part_No | (theo level) |
| read_[level]_start_doing_scr_view | view | Màn đang làm bài | part_No | (theo level) |
| read_[level]_part_submit_click | click | Click nộp bài | part_No | (theo level) |
| read_[level]_part_result_scr_view | view | View màn kết quả | part_No | (theo level) |
| read_[level]_result_show_scr_view | view | Màn "Show answers" | part_No | (theo level) |

## 10. Writing (Luyện viết — TOPIK II only)

### Hướng dẫn tự luận

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| write_topikII_scr_view | view | View màn luyện viết | — | — |
| write_topikII_instruct_click | click | Click HD tự luận viết | — | — |
| write_topikII_instruct_scr_view | view | View màn các dạng HD | — | — |
| write_topikII_kind_instruct_click | click | Bấm vào 1 trong 3 dạng | kind | fill_in_the_paragraph, write_about_chart, express_personal_opinion |
| write_topikII_kind_inst_scr_view | view | View màn giới thiệu (Start Now) | kind | (như trên) |
| write_topikII_instruct_start_click | click | Bấm Start | kind | (như trên) |
| write_topikII_inst_start_scr_view | view | Màn đang đọc instruct | kind | (như trên) |
| write_topikII_inst_congrat_scr_view | view | Chúc mừng hoàn thành HD | kind | (như trên) |

### Luyện viết

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| write_topikII_part_click | click | Chọn dạng 1 hoặc 2 | — | — |
| write_topikII_part_scr_view | view | View màn giới thiệu | part_No | 1, 2 |
| write_topikII_part_test_mode_click | click | Nút test mode | part_No | 1, 2 |
| write_topikII_part_start_click | click | Click Start Now | part_No | 1, 2 |
| write_topikII_start_doing_scr_view | view | Đang làm bài | part_No | 1, 2 |
| write_topikII_part_submit_click | click | Nộp bài | part_No | 1, 2 |
| write_topikII_part_result_scr_view | view | View kết quả | part_No | 1, 2 |
| write_topikII_result_show_scr_view | view | View chi tiết đáp án | — | — |

### AI chấm viết

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| write_AI_click | click | Chọn dạng chấm viết AI | — | — |
| write_AI_scr_view | view | View màn giới thiệu AI | — | — |
| write_topikII_AI_test_mode_click | click | Nút test mode | — | — |
| write_topikII_AI_start_click | click | Click bắt đầu | — | — |
| write_AI_grade_click | click | Click chấm điểm | — | — |
| write_AI_result_scr_view | view | View kết quả AI | — | — |
| write_topikII_AI_multiple_click | click | Click làm trắc nghiệm | — | — |
| write_AI_multiple_scr_view | view | View màn trắc nghiệm | — | — |
| write_AI_multiple_result_scr_view | view | View kết quả trắc nghiệm | — | — |
| write_AI_multiple_answers_scr_view | view | View đáp án trắc nghiệm | — | — |

## 11. Speaking (Luyện nói — TOPIK II only)

### Hướng dẫn

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| speak_topikII_scr_view | view | View màn luyện nói | — | — |
| speak_topikII_instruct_click | click | Click HD nói | — | — |
| speak_topikII_instruct_scr_view | view | Màn HD tự luận nói | kind | answer_the_question, next_sentence, where_is_it, main_idea, choose_picture, conversation_content |
| speak_topikII_kind_instruct_click | click | Bấm vào 1 trong 6 dạng | kind | (như trên) |
| speak_topikII_kind_inst_scr_view | view | View màn giới thiệu | kind | (như trên) |
| speak_topikII_instruct_start_click | click | Bấm Start | kind | (như trên) |
| speak_topikII_inst_start_scr_view | view | Màn đang đọc instruct | kind | (như trên) |
| speak_topikII_inst_congrat_scr_view | view | Chúc mừng hoàn thành | kind | (như trên) |

### Luyện tập

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| speak_topikII_part_scr_view | view | View màn giới thiệu | part_No | 1-6 |
| speak_topikII_part_test_mode_click | click | Nút test mode | part_No | 1-6 |
| speak_topikII_part_start_click | click | Click Start Now | part_No | 1-6 |
| speak_topikII_start_doing_scr_view | view | Đang làm bài | part_No | 1-6 |
| speak_topikII_part_submit_click | click | Nộp bài | part_No | 1-6 |
| speak_topikII_part_result_scr_view | view | View kết quả | part_No | 1-6 |
| speak_topikII_result_show_scr_view | view | View đáp án | part_No | 1-6 |

## 12. Document (Tài liệu ôn thi)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| document_scr_view | view | View tất cả tài liệu | level | topikI, topikII, eps |
| document_reading_scr_view | view | Đang đọc 1 tài liệu | kind | eps, kyunghee, yonsei, sejong, topik_master, general_korean, KIIP, sogang, seoul, vocab, pronunciation, tips |
| document_reading_audio_click | click | Click nghe audio trong tài liệu | kind | (như trên) |
| document_download_click | click | Click tải xuống | kind | (như trên) |
| document_vocab_click | click | Click tag Từ vựng | level | topikI, topikII, eps |
| document_tips_click | click | Click tag Tips | level | topikI, topikII, eps |
| document_pronunciation_click | click | Click tag Phát âm | level | topikI, topikII, eps |
| document_eps_click | click | Click giáo trình EPS | level | topikI, topikII, eps |
| document_kyunghee_click | click | Click Kyunghee | level | topikI, topikII, eps |
| document_yonsei_click | click | Click Yonsei | level | topikI, topikII, eps |
| document_sejong_click | click | Click Sejong | level | topikI, topikII, eps |
| document_KIIP_click | click | Click KIIP | level | topikI, topikII, eps |
| document_topik_master_click | click | Click TOPIK Master | level | topikI, topikII, eps |
| document_general_click | click | Click General Korean | level | topikI, topikII, eps |
| document_sogang_click | click | Click Sogang | level | topikI, topikII, eps |
| document_seoul_click | click | Click Seoul | level | topikI, topikII, eps |

## 13. Theory — Vocabulary (Lý thuyết từ vựng)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| theory_download_data_scr_view | view | Màn tải dữ liệu đầu tiên | level | topikI, topikII, eps |
| theory_download_data_click | click | Click tải dữ liệu | level | topikI, topikII, eps |
| theory_vocab_scr_view | view | View màn từ vựng | level | topikI, topikII, eps |
| theory_vocab_choose_level_click | click | Chọn xong level | level | 1, 2, 3, 4, 5, 6, eps |
| theory_vocab_test_click | click | Click Test bên cạnh level | level | 1-6, eps |
| theory_vocab_test_start_click | click | Click Start Now của test | — | — |
| theory_vocab_level_[1-6]_lesson_click | click | Click bài học trong level | lesson | 1-17 (lv1), 1-16 (lv2), 1-15 (lv3-6) |
| theory_vocab_level_eps_lesson_click | click | Click bài học EPS | lesson | 2-60 |
| theory_vocab_lesson_click | click | Click vào trong bài học | level | 1-6, eps |
| theory_vocab_word_scr_view | view | View màn từ vựng | level + lesson | 1-6/eps + 1-15 |
| theory_vocab_exam_scr_view | view | View màn kiểm tra | level + lesson | 1-6/eps + 1-15 |
| theory_vocab_kind_click | click | Click lựa chọn mode | kind | definition, multiple_choices, speaking, writing_game, listen_and_write, flashcard, test |
| theory_vocab_definition_scr_view | view | View màn định nghĩa | level | 1-6, eps |
| theory_vocab_multiple_scr_view | view | View màn chọn từ | level | 1-6, eps |
| theory_vocab_speaking_scr_view | view | View màn luyện nói | level | 1-6, eps |
| theory_vocab_writing_game_scr_view | view | View màn game viết | level | 1-6, eps |
| theory_vocab_listen_write_scr_view | view | View màn nghe viết | level | 1-6, eps |
| theory_vocab_flashcard_scr_view | view | View màn flashcard | level | 1-6, eps |
| theory_vocab_test_scr_view | view | View màn Test | level | 1-6, eps |
| theory_vocab_download_pdf_click | click | Click tải PDF từ vựng | — | — |

## 14. Theory — Grammar (Lý thuyết ngữ pháp)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| theory_gram_scr_view | view | View màn ngữ pháp | — | — |
| theory_gram_choose_level_click | click | Chọn dạng ngữ pháp | level | category, 1-6 |
| theory_gram_exercise_click | click | Click bài tập | level | 1-6 |
| theory_gram_expression_part_click | click | Click part trong biểu hiện từ | part | 1-30 |
| theory_gram_expression_scr_view | view | View danh sách ngữ pháp biểu hiện từ | part | 1-30 |
| theory_gram_expression_gram_click | click | Click từng ngữ pháp biểu hiện từ | part | 1-30 |
| theory_gram_level_[1-6]_part_click | click | Click part trong level | part | 1-3 |
| theory_gram_part_doing_scr_view | view | View danh sách ngữ pháp | level + part | 1-6 + 1-3 |
| theory_gram_part_gram_click | click | Click từng ngữ pháp trong level | level + part | 1-6 + 1-3 |

## 15. Theory — Advanced (Lý thuyết nâng cao)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| theory_advance_scr_view | view | View màn nâng cao | — | — |
| theory_advance_kind_scr_view | view | View danh sách bài của 1 cuốn sách | kind | sejong, communication, thematic, specialized, kyunghee, sino-korean |
| theory_advance_vocab_scr_view | view | View danh sách từ vựng 1 bài | kind | (như trên) |
| theory_advance_kind_click | click | Click mode trong bài học | kind | definition, multiple_choices, speaking, writing_game, listen_and_write, flashcard, test |
| theory_advance_definition_scr_view | view | View màn định nghĩa | level | 1-6, eps |
| theory_advance_multiple_scr_view | view | View màn chọn từ | level | 1-6, eps |
| theory_advance_speaking_scr_view | view | View màn luyện nói | level | 1-6, eps |
| theory_advance_writinggame_scr_view | view | View màn game viết | level | 1-6, eps |
| theory_advance_listenwrite_scr_view | view | View màn nghe viết | level | 1-6, eps |
| theory_advance_flashcard_scr_view | view | View màn flashcard | level | 1-6, eps |
| theory_advance_test_scr_view | view | View màn Test | level | 1-6, eps |

## 16. Newspaper (Đọc báo)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| newspaper_scr_view | view | View màn đọc báo | — | — |
| newspaper_audio_click | click | Click nghe audio | — | — |
| newspaper_translation_click | click | Click dịch | — | — |
| newspaper_vocab_click | click | Click từ vựng | — | — |

## 17. Video (Học qua video)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| video_scr_view | view | View màn video | — | — |
| video_lesson_click | click | Click chọn bài | lesson | topikI_listen_1-2, topikI_read_1-2, topikII_listen_1-10, topikII_read_1-10 |
| video_lesson_scr_view | view | View bài học video | lesson | (như trên) |

## 18. Pronunciation (Phát âm)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| pron_lesson_scr_view | view | View màn phát âm | — | — |
| pron_lesson_kind_click | click | Click vào dạng | kind | 1-13 |
| pron_lesson_theory_scr_view | view | View màn lý thuyết | kind | 1-13 |
| pron_lesson_practice_scr_view | view | View màn đang làm bài nghe | kind | 1-13 |
| pron_lesson_result_scr_view | view | View kết quả | kind | 1-13 |

## 19. Redo Wrong Practice (Làm lại câu sai)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| redo_wrong_scr_view | view | View màn Redo Wrong | — | — |
| redo_wrong_topikI_kind_click | click | TOPIK I - click dạng bài | kind | listening, reading |
| redo_wrong_topikII_kind_click | click | TOPIK II - click dạng bài | kind | listening, reading, writing |
| redo_wrong_topikeps_kind_click | click | EPS - click dạng bài | kind | listening, reading |

## 20. Search Word & Exam Experience

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| search_verb_scr_view | view | View màn tra động từ | — | — |
| search_verb_search_click | click | Tìm kiếm thành công | — | — |
| exam_experience_scr_view | view | View kinh nghiệm thi | — | — |

## 21. Roadmap (Lộ trình)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| roadmap_1_scr_view | view | View màn lộ trình lần đầu | source | roadmap_home, roadmap_tab |
| roadmap_2_scr_view | view | Slide thứ 2 | — | — |
| roadmap_3_scr_view | view | Slide số 3 | — | — |
| roadmap_4_scr_view | view | Slide số 4 (Start Now) | — | — |
| roadmap_continue_click | click | Bấm tiếp tục | — | — |
| roadmap_started_click | click | Bấm bắt đầu test lộ trình | — | — |
| roadmap_doing_scr_view | view | Đang làm test lộ trình | — | — |
| roadmap_submit_click | click | Hoàn thành test lộ trình | — | — |
| roadmap_result_scr_view | view | Kết quả test lộ trình | — | — |
| roadmap_choose_level_click | click | Chọn level | level | 1, 2, 3, 4, 5, 6, eps |
| roadmap_accomplishment_goals_click | click | Chọn số ngày hoàn thành | day + level | 30/60/90/180 + topikI/topikII/eps |
| roadmap_day_scr_view | view | Màn bài học theo ngày | level | topikI, topikII, eps |
| roadmap_practice_q_scr_view | view | Câu hỏi luyện tập trong lộ trình | level | topikI, topikII, eps |
| roadmap_practice_r_scr_view | view | Kết quả luyện tập | level | topikI, topikII, eps |
| roadmap_assessment_q_scr_view | view | Câu hỏi đánh giá | level | topikI, topikII, eps |
| roadmap_assessment_r_scr_view | view | Kết quả đánh giá | level | topikI, topikII, eps |
| roadmap_exam_q_scr_view | view | Câu hỏi đề thi trong lộ trình | level | topikI, topikII, eps |
| roadmap_exam_r_scr_view | view | Kết quả đề thi | level | topikI, topikII, eps |

## 22. Exam / Mock Test (Đề thi thử)

> Pattern chung cho 3 level × 3 type: `exam_[level]_[type]_`
> Level: **topikI**, **topikII**, **eps**
> Type: **full**, **mini**, **hard**

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| exam_scr_view | view | Vào màn đề thi | source | trial_exam_home, trial_exam_tab |
| exam_level_click | click | Chọn cấp độ đề | level | information, topikI, topikII, eps |
| exam_all_infor_click | click | Lựa chọn đầu mục thông tin | information | topik_test, level_description, tips, topik_speaking, eps_topik |

Mỗi tổ hợp `[level]_[type]` có các event:

| Event Pattern | Type | Description | Params |
|--------------|------|-------------|--------|
| exam_[level]_[type]_scr_view | view | View danh sách đề | — |
| exam_[level]_[type]_pdf_click | click | Tải đề PDF | test_No |
| exam_[level]_[type]_click | click | Click chọn đề | test_No |
| exam_[level]_[type]_start_click | click | Bắt đầu làm đề | test_No |
| exam_[level]_[type]_doing_scr_view | view | Đang làm đề | test_No |
| exam_[level]_[type]_submit_click | click | Nộp bài | test_No |
| exam_[level]_[type]_result_scr_view | view | View kết quả | test_No |
| exam_[level]_[type]_answers_scr_view | view | View đáp án chi tiết | test_No |

**test_No values:**
- topikI full: 1-40, 1-10 new, 91
- topikII full: 1-40, 91
- eps full: 1-40, 1-10 new
- mini/hard: 1-10

## 23. Premium

### Màn Premium chính

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| popup_after_premium | view | Pop-up "Vương giả" sau khi mua | package | lifetime, 1_year, 6_months |
| premium_scr_view | view | View màn premium | source | roadmap, tab, banner_top1, banner_top2 |
| premium_package_click | click | Chọn gói | package | lifetime, 1_year, 6_months |
| premium_see_more_click | click | Xem thêm lợi ích | — | — |
| premium_video_KOC_click | click | Click video KOC | KOC | 1, 2, 3, 4, 5 |
| premium_upgrade_click | click | Click nâng cấp ngay | — | — |
| premium_show_certificate_click | click | Click show chứng chỉ | — | — |
| premium_restore_click | click | Khôi phục thanh toán | — | — |
| premium_support_click | click | Click hỗ trợ | support | email, messenger, call, zalo |
| premium_scr_scroll | scroll | Cuộn trang premium | — | — |

### Thanh toán Premium

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| premium_payment_scr_view | view | View màn thanh toán | source | practice_listening, practice_reading, practice_writing, practice_speaking, theory_advance, theory_vocab, theory_grammar, full_test, mini_test, skill_test, hard_test, premium, pdf_ebook_preview, newspaper, practice_pronun |
| premium_payment_package_click | click | Đổi gói trong thanh toán | package | (các gói) |
| premium_payment_code_click | click | Áp dụng mã giảm giá | code | (mã) |
| premium_payment_method_click | click | Chọn phương thức thanh toán | package + method | lifetime/1_year/6_months + bank/store |
| premium_payment_click | click | Click thanh toán | package + method | (như trên) |
| payment_popup_bank_inf_click | click | Copy thông tin chuyển khoản | bank_account | account_name, bank_name, account_number, content, download_QR |
| payment_popup_support_click | click | Click hỗ trợ thanh toán | support | fanpage, email |

### Premium MIA (AI chấm)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| premium_mia_scr_view | view | View màn MIA | — | — |
| premium_mia_package_click | click | Chọn gói MIA | package | mia_pro, mia_plus, mia_retail |
| premium_mia_payment_scr_view | view | View thanh toán MIA | — | — |
| premium_mia_payment_package_click | click | Đổi gói MIA | package | mia_pro, mia_plus, mia_detail |
| premium_mia_method_click | click | Chọn phương thức | method | bank, store |
| premium_mia_payment_click | click | Thanh toán MIA | package + method | (tổ hợp) |

### Premium Analysis (Phân tích nâng cao)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| premium_analysis_scr_view | view | View màn PTNP | — | — |
| premium_analysis_package_click | click | Chọn gói | package | 1_year, 3_month |
| premium_analysis_payment_scr_view | view | View thanh toán | — | — |
| premium_analy_payment_package_click | click | Đổi gói | package | 1_year, 3_month |
| premium_analysis_method_click | click | Chọn phương thức | package + method | 1_year/3_month + bank/store |
| premium_analysis_payment_click | click | Thanh toán | package + method | (như trên) |

### Subscription Events

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| subscription_started | event | Đã thanh toán subscription | subscription_id, plan_name, price, currency, start_date, percent, sale | sub_1year/sub_6month/sub_mia_pro/sub_mia_plus/sub_mia_retail; percent: 0/10/30/50/70/90; sale: none/daily/event/auto1/auto2 |
| subscription_renewed | event | Gia hạn subscription | (giống started) | (giống started) |
| subscription_cancelled | event | Hủy đăng ký | subscription_id, plan_name, cancellation_date, cancel_reason | cancel_reason: user_request |
| subscription_expired | event | Hết hạn subscription | subscription_id, plan_name, expiration_date | (auto) |
| subscription_failed | event | Mua thất bại | product_id | (subscription IDs) |

### In-App Purchase Events

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| purchase_initiated | event | Bắt đầu thanh toán (chưa xác nhận) | product_id, product_name, price, currency | pre_lifetime + sale variants |
| purchase_completed | event | Thanh toán hoàn tất | product_id, product_name, price, currency, transaction_id, payment_method, percent, sale | percent: 0/50/70/90; sale: none/daily/event/auto1/auto2 |
| purchase_failed | event | Mua thất bại | product_id, product_name, price, currency, error_code, error_message | (auto) |
| refund_issued | event | Hoàn tiền | product_id, product_name, price, currency, transaction_id, refund_reason | (auto) |

## 24. Dialog / Popup

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| unlock_scr_view | view | Dialog Premium (tính năng bị khóa) | source + level | practice_listening/reading/writing/speaking, theory_advance/vocab/grammar, roadmap, full_test/mini_test/skill_test/hard_test, pronunciation, document, audio, PDF, download_manager, newspaper + topikI/topikII/eps |
| unlock_upgrade_click | click | Click "Tìm hiểu thêm" trên dialog | source + level | (như trên) |
| dialog_pre_skip_click | click | Click bỏ qua | source + level | (như trên) |
| dialog_pre_logic_scr_view | view | View dialog premium (logic tự bật) | source + level | (như trên) |
| dialog_pre_AI_scr_view | view | Dialog AI chấm viết | — | — |
| dialog_rating_AI_click | click | Đánh giá MIA | vote | 1, 2, 3, 4, 5 |
| dialog_popup_auto_sale_scr_view | view | View popup sale tự động | — | — |
| dialog_popup_auto_sale_click | click | Click sale tự động | — | — |
| dialog_event_click | click | Click icon event góc phải dưới | — | — |
| dialog_event_scr_view | view | Dialog event | — | — |
| dialog_payment_transfer_src_view | view | Dialog QR thanh toán chuyển khoản | — | — |
| dialog_payment_fail_scr_view | view | View popup từ chối thanh toán | — | — |
| dialog_payment_fail_click | click | Click lý do từ chối | reasons | change_method, change_purchase, premium_benefits, need_more_time, clicked_wrong, other_reasons, not_enough_money |

## 25. Setting (Cài đặt)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| person_progress_scr_view | view | View tiến trình | — | — |
| person_achievement_scr_view | view | View thành tựu | — | — |
| person_setting_scr_view | view | View cài đặt | — | — |
| person_setting_language_click | click | Đổi ngôn ngữ | language | en, vi, ja, fr, id, cn, tw, de, es, it, hi, pt, ru, th, tr, ne, km, si, bn, my |
| person_setting_dark_mode_click | click | Bật/tắt dark mode | — | — |
| person_setting_font_size_click | click | Đổi cỡ chữ | — | — |
| person_setting_downl_manager_click | click | Quản lý tải xuống | — | — |
| person_setting_manage_device_click | click | Quản lý thiết bị | — | — |
| person_setting_daily_reminder_click | click | Nhắc nhở hàng ngày | — | — |
| person_setting_share_click | click | Chia sẻ app | — | — |
| person_setting_code_click | click | Nhập mã | — | — |
| person_setting_rate_click | click | Đánh giá app | — | — |
| person_setting_term_click | click | Điều khoản | — | — |
| person_setting_delete_acc_click | click | Xóa tài khoản | — | — |

## 26. New Features (Tính năng mới)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| tracking_theory_icon_click | click | Click icon tracking lý thuyết | — | — |
| tracking_theory_scr_view | view | View màn tracking lý thuyết | — | — |
| download_pdf_takenote_click | click | Tải take note | — | — |
| payment_instruction_paypay_click | click | Click link HD chuyển khoản | — | — |
| search_exam_autorun_audio_click | click | Auto run audio tìm kiếm đề thi PDF | — | — |
| theory_vocab_download_pdf_click | click | Tải PDF từ vựng | — | — |
| theory_custom_notebook_click | click | Click sổ tay tự thêm | — | — |
| theory_all_custom_notebook_scr_view | view | View tất cả "Sổ tay của tôi" | — | — |
| theory_custom_notebook_scr_view | view | View sổ tay tự thêm | — | — |
| theory_create_custom_notebook_click | click | Tạo sổ tay tự thêm | — | — |
| theory_unlearned_notebook_click | click | Click "Từ vựng chưa thuộc" | — | — |
| theory_unlearned_notebook_scr_view | view | View sổ tay Từ vựng chưa thuộc | — | — |

## 27. Event Flexzone

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| event_bottomicon_click | click | Click icon Flexzone | — | — |
| event_screen1_scr_view | view | Màn điền thông tin chứng chỉ | — | — |
| event_register_click | click | Click Đăng ký | — | — |
| event_screen2_scr_view | view | Màn đã đăng ký | — | — |
| event_popup1_src_view | view | Popup thành công 1 (hiện chứng chỉ) | — | — |
| event_popup2_src_view | view | Popup thành công 2 (không hiện chứng chỉ) | — | — |
| event_popup3_src_view | view | Popup thất bại | — | — |

---

# PHẦN 2: WEB EVENTS

## 1. Home & Header Navigation

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| header_document_click | click | Click tài liệu (navbar) | source | home, document, theory, roadmap, practice, mocktest, upgrade |
| header_theory_click | click | Click lý thuyết (navbar) | source | (như trên) |
| header_roadmap_click | click | Click lộ trình (navbar) | source | (như trên) |
| header_practice_click | click | Click luyện tập (navbar) | level + source | topikI/topikII&speaking/topik_eps + (như trên) |
| header_mocktest_click | click | Click đề thi (navbar) | level + source | topikI/topikII/topik_eps + (như trên) |
| header_upgrade_click | click | Click nâng cấp (navbar) | source | (như trên) |
| header_aboutMigii_click | click | Click về Migii (navbar) | source | (như trên) |
| header_lfo_click | click | Click chọn ngôn ngữ (navbar) | source | (như trên) |
| header_signin_click | click | Click đăng nhập (navbar) | source | (như trên) |
| banner_top1_click | click | Click banner top 1 | — | — |
| home_experience_now_click | click | Click "Trải nghiệm ngay!" | — | — |
| home_faqs_click | click | Click câu hỏi thường gặp | No | 1, 2, 3, 4, 5 |
| home_scr_scroll | scroll | Cuộn trang | — | — |

## 2. Document (Web)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| document_scr_view | view | View màn tài liệu | — | — |
| document_kind_click | click | Click loại tài liệu | kind | all, vocabulary, tips, pronounce, topik_master, kyunghee, kiip, eps_topik, sejong, seoul, sogang, yonsei |
| document_download_click | click | Click download | kind | (như trên) |
| document_study_click | click | Click đọc tài liệu | kind | (như trên) |
| document_study_doing_cscr_view | view | View khi đọc tài liệu | kind | (như trên) |
| document_audio_click | click | Click audio | kind | (như trên) |

## 3. Theory (Web)

> Tương tự App nhưng có thêm events cho Web:

### Vocab
- theory_vocab_scr_view, theory_vocab_choose_level_click, theory_vocab_test_click, theory_vocab_click, theory_vocab_test_start_click, theory_vocab_level_click, theory_vocab_level_[1-6]_lesson_click, theory_vocab_level_eps_lesson_click, theory_vocab_word_scr_view, theory_vocab_exam_scr_view, theory_vocab_kind_click, theory_vocab_definition/multiple/speaking/writing/listen_write/flashcard_scr_view

### Grammar
- theory_gram_choose_level_click (level: by_level/expression), theory_gram_level_click, theory_gram_grammar_scr_view, theory_gram_grammar_click, theory_gram_detai_scr_view (popup giải thích chi tiết), theory_gram_expression_part_click, theory_gram_expression_scr_view, theory_gram_expression_gram_click, theory_gram_exp_detail_scr_view

### Advanced
- theory_advance_kind_click (kind 1-34), theory_advance_kind_scr_view, theory_advance_vocab_scr_view, theory_advance_vocab_click, theory_advance_kind_click (mode), theory_advance_definition/multiple/speaking/writing/listenwrite/flashcard/test_scr_view (kind + unit params)

## 4. Roadmap (Web)

Tương tự App: roadmap_1_scr_view → roadmap_choose_level_click → roadmap_start_click → roadmap_doing_scr_view → roadmap_submit_click → roadmap_result_scr_view → roadmap_accomplishment_goals_click → roadmap_day_scr_view → roadmap_practice/assessment/exam_q/r_scr_view

## 5. Practice (Web)

> Pattern đơn giản hơn App. Cho 3 level: TOPIK I, TOPIK II (+ speaking), EPS

| Event Pattern | Type | Description |
|--------------|------|-------------|
| [skill]_[level]_scr_view | view | View màn danh sách |
| [skill]_[level]_click | click | Chọn dạng bài |
| [skill]_[level]_inst_scr_view | view | View giới thiệu |
| [skill]_[level]_test_mode_click | click | Chọn chế độ |
| [skill]_[level]_start_click | click | Start |
| [skill]_[level]_doing_scr_view | view | Đang làm |
| [skill]_[level]_submit_click | click | Nộp bài |
| [skill]_[level]_result_scr_view | view | Kết quả |

Skills: listen, read, write (topikII), speak (topikII)

## 6. Mock Test (Web)

Tương tự App — 3 level × 3 type (full/mini/hard). Mỗi tổ hợp: scr_view → click → start_click → doing_scr_view → submit_click → result_scr_view

## 7. Premium & Payment (Web)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| premium_scr_view | view | View màn premium | — | — |
| premium_package_click | click | Chọn gói | package | lifetime, 1_year, 6_months |
| premium_payment_scr_view | view | View thanh toán | package | lifetime, 1_year, 6_months |
| premium_payment_method_click | click | Chọn phương thức | package + method | lifetime/1_year/6_months + **paypal/vietnam/japan/indonesia/russia/korean** |
| premium_payment_click | click | Thanh toán | package + method | (như trên) |
| payment_popup_bank_inf_click | click | Copy thông tin CK | copy | account_name, bank_name, account_number, content |
| payment_popup_support_click | click | Click hỗ trợ | support | fanpage, email |
| **premium_success** | **backend** | **Trigger khi nhận được tiền** | order_code, item_name, payment_method, amount_paid, coupon, discount_percent, timestamp, currency | item_name: premium_3m/1y/lifetime/mia_3m/1y/lifetime; method: bank_transfer_vn/paypal/bank_transfer_jp/ru/cn |

> **Khác biệt Web vs App**: Web có `premium_success` (backend trigger), payment method là quốc gia (paypal/vietnam/japan/indonesia/russia/korean) thay vì bank/store

## 8. Dialog / Popup (Web)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| unlock_scr_view | view | Dialog Premium (tính năng khóa) | source + level | (tương tự app) |
| unlock_upgrade_click | click | Click nâng cấp | source + level | (tương tự app) |
| popup_scr_view | view | View popup MKT/sale | — | — |
| popup_click | click | Click popup | — | — |

## 9. Auth Popup (Web — Bổ sung 04/04/2026)

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| popup_login_scr_view | view | View popup đăng nhập (tính năng khóa) | source + level | (practice/theory/roadmap/test/document + level tương ứng) |
| popup_login_click | click | Click "Login now" | source + level | (như trên) |
| popup_signin_scr_view | view | View popup đăng nhập | source + level | (như trên) |
| popup_signin_google_click | click | Đăng nhập Google | source + level | (như trên) |
| popup_signin_signin_click | click | Đăng nhập thành công | source + level | (như trên) |
| popup_signin_signup_click | click | Click đăng ký | source + level | (như trên) |
| popup_signup_scr_view | view | View màn đăng ký | source + level | (như trên) |
| popup_signup_google_click | click | Đăng ký Google | source + level | (như trên) |
| popup_signup_signup_click | click | Đăng ký thành công | source + level | (như trên) |
| popup_signup_signin_click | click | Click đăng nhập (từ đăng ký) | source + level | (như trên) |

## 10. Bổ sung Web — Exam Detail

| Event Name | Type | Description | Params | Param Values |
|------------|------|-------------|--------|--------------|
| exam_full_doing_scr_view | view | View đang làm đề full test | level + id_exam | (level + exam ID) |
| click_explain_of_kind | click | Click button giải thích | level + kind_id | (level + kind ID) |
| view_full_explain_of_kind | view | Xem hết giải thích từng câu | level + kind_id | (level + kind ID) |

---

# TỔNG KẾT

| Platform | Số screens/features | Số events (ước tính) | Ghi chú |
|----------|-------------------|---------------------|---------|
| **App** | 28 khu vực | ~280+ events | Đầy đủ Splash → Setting. Bao gồm Subscription + IAP events |
| **Web** | 10 khu vực | ~180+ events | Ít hơn App (không có Splash/LFO/Onboarding/Survey/Setting). Có premium_success (backend). Auth popup mới thêm 04/04 |
| **Tổng** | — | **~460+ events** | Bao phủ toàn bộ user journey: Onboarding → Learn → Practice → Exam → Premium → Payment |

### Các nhóm event chính theo mục đích tracking

| Nhóm | Mục đích | Ví dụ events |
|------|----------|-------------|
| **Acquisition** | Đo nguồn user, onboarding flow | survey_*, lfo_*, obd_* |
| **Activation** | User bắt đầu sử dụng core features | choose_level_*, roadmap_started_*, home_*_click |
| **Engagement** | Đo mức độ tương tác với tính năng | listen/read/write/speak_*_doing_scr_view, theory_*_scr_view |
| **Retention** | Đo quay lại, hoàn thành | roadmap_day_scr_view, history_*, redo_wrong_* |
| **Revenue** | Đo chuyển đổi và thanh toán | premium_*, subscription_*, purchase_*, unlock_*, dialog_payment_* |

---

## Related Documents

- [[product-roadmap-topik]] — Product Roadmap Migii TOPIK
- [[2026-Q1-TOPIK-lions-converted]] — LIONS Report Q1/2026
- [[2026-Q2-TOPIK-plan]] — Kế hoạch Q2/2026
- [[STRATEGY_4M_2026-2028]] — Chiến lược tổng thể
