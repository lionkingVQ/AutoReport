# Migii TOPIK — Feature & Payment Flow Compare
W1 (baseline): 2026-05-03 → 2026-05-09  |  W2 (current): 2026-05-10 → 2026-05-16
Generated: 2026-05-19

---

======================================================================
## 0. DAU Overview (W1: 3-9/5 | W2: 10-16/5)
======================================================================

Mkt   |   DAU W1 |   DAU W2 |    Delta
----------------------------------------
JP    |      162 |      185 |   +14.2%
KR    |    5,724 |    6,168 |    +7.8%
VN    |    9,372 |    9,532 |    +1.7%
TW    |       97 |      104 |    +7.2%
ID    |      551 |      504 |    -8.5%
----------------------------------------
TOT   |   15,906 |   16,493 |    +3.7%

======================================================================
## 1. Payment Flow — Funnel chi tiết (per market)
======================================================================

Funnel: DAU → Paywall View → Paywall Click → Payment View → Payment Click → Payment Fail

Mkt   |  DAU W1 |  DAU W2 |   PW% W1 |   PW% W2 |    ΔPW% |   CTR W1 |   CTR W2 |    ΔCTR |  PayV% W1 |  PayV% W2 |  ΔPayV% | PayClick W1 | PayClick W2 |  ΔClick | Fail W1 | Fail W2 |   ΔFail |  FailR W1 |  FailR W2
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
JP    |     162 |     185 |     3.1% |     3.8% |  +22.6% |   100.0% |    57.1% |  -42.9% |     10.5% |      7.0% |  -33.0% |           7 |           6 |  -14.3% |       3 |       2 |  -33.3% |     42.9% |     33.3%
KR    |   5,724 |   6,168 |     2.1% |     2.1% |   -1.9% |    72.1% |    71.3% |   -1.1% |      6.2% |      5.0% |  -18.5% |         122 |         135 |  +10.7% |      36 |      52 |  +44.4% |     29.5% |     38.5%
VN    |   9,372 |   9,532 |     3.8% |     3.3% |  -12.6% |    47.1% |    42.9% |   -8.8% |      6.1% |      5.6% |   -9.4% |         120 |         116 |   -3.3% |      56 |      63 |  +12.5% |     46.7% |     54.3%
TW    |      97 |     104 |     3.1% |     1.0% |  -68.9% |    33.3% |   300.0% | +800.0% |     10.3% |      8.7% |  -16.1% |           2 |           1 |  -50.0% |       2 |       1 |  -50.0% |    100.0% |    100.0%
ID    |     551 |     504 |     3.3% |     1.6% |  -51.4% |    61.1% |   100.0% |  +63.6% |     10.2% |      7.1% |  -29.7% |           9 |           3 |  -66.7% |       2 |       2 |   +0.0% |     22.2% |     66.7%
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
TOT   |  15,906 |  16,493 |     3.2% |     2.8% |  -11.7% |    54.0% |    52.6% |   -2.7% |      6.4% |      5.5% |  -14.3% |         260 |         261 |   +0.4% |      99 |     120 |  +21.2% |     38.1% |     46.0%

### Chi tiết event count từng loại (Total across all markets)

Event                               |   Count W1 |   Count W2 |    Delta
----------------------------------------------------------------------
premium_scr_view                    |        993 |        948 |    -4.5%
premium_package_click               |        537 |        590 |    +9.9%
premium_payment_scr_view            |      2,353 |      2,119 |    -9.9%
premium_payment_click               |        556 |        699 |   +25.7%
premium_payment_store_click         |          0 |          0 |       0%
premium_payment_bank_click          |          0 |          0 |       0%
dialog_payment_fail_scr_view        |        156 |        203 |   +30.1%

======================================================================
## 2. Revenue & Transactions
======================================================================

Mkt   |       Rev W1 |       Rev W2 |     ΔRev |  Trans W1 |  Trans W2 |   ΔTrans |  Conv% W1 |  Conv% W2
--------------------------------------------------------------------------------------------------------------
JP    |        45.57 |        22.77 |   -50.0% |         2 |         1 |   -50.0% |      1.2% |      0.5%
KR    |       419.43 |       574.62 |   +37.0% |        13 |        21 |   +61.5% |      0.2% |      0.3%
VN    |       271.22 |        60.21 |   -77.8% |         9 |         6 |   -33.3% |      0.1% |      0.1%
TW    |        22.22 |         4.14 |   -81.4% |         1 |         1 |    +0.0% |      1.0% |      0.9%
ID    |         0.00 |         0.00 |       0% |         0 |         0 |       0% |      0.0% |      0.0%
--------------------------------------------------------------------------------------------------------------
TOT   |       758.43 |       661.74 |   -12.7% |        25 |        29 |   +16.0% |      0.2% |      0.2%

======================================================================
## 3. Feature Flows — Engagement per tính năng
======================================================================

Metric: activeUsers / DAU (engagement rate) & eventCount (total usage volume)


### 📚 Vocab

  Event                                              |  Users W1 |  Users W2 |   ΔUsers |  Eng% W1 |  Eng% W2 |   ΔEng% |  Events W1 |  Events W2 |  ΔEvents
  ------------------------------------------------------------------------------------------------------------------------------------------------------
  theory_vocab_scr_view                              |     6,362 |     6,686 |    +5.1% |    35.2% |    35.8% |   +1.7% |     19,333 |     18,951 |    -2.0%
  theory_vocab_lesson_click                          |     3,777 |     3,832 |    +1.5% |    20.9% |    20.5% |   -1.8% |     10,750 |     10,672 |    -0.7%
  theory_vocab_level_1_lesson_click                  |     3,279 |     3,322 |    +1.3% |    18.1% |    17.8% |   -2.0% |      8,799 |      9,007 |    +2.4%
  theory_vocab_kind_click                            |     2,882 |     2,854 |    -1.0% |    15.9% |    15.3% |   -4.2% |     14,793 |     13,902 |    -6.0%
  theory_vocab_choose_level_click                    |     2,101 |     2,143 |    +2.0% |    11.6% |    11.5% |   -1.3% |      6,684 |      6,807 |    +1.8%
  theory_vocab_test_scr_view                         |     1,445 |     1,411 |    -2.4% |     8.0% |     7.6% |   -5.5% |      2,824 |      2,736 |    -3.1%
  theory_vocab_word_scr_view                         |     1,331 |     1,363 |    +2.4% |     7.4% |     7.3% |   -0.9% |      5,348 |      5,559 |    +3.9%
  theory_vocab_multiple_scr_view                     |       969 |       968 |    -0.1% |     5.4% |     5.2% |   -3.3% |      1,979 |      1,802 |    -8.9%
  theory_vocab_test_click                            |       790 |       838 |    +6.1% |     4.4% |     4.5% |   +2.6% |      1,293 |      1,359 |    +5.1%
  theory_advance_vocab_scr_view                      |       778 |       833 |    +7.1% |     4.3% |     4.5% |   +3.6% |      2,547 |      3,197 |   +25.5%
  theory_vocab_exam_scr_view                         |       697 |       766 |    +9.9% |     3.9% |     4.1% |   +6.3% |      1,127 |      1,233 |    +9.4%
  theory_vocab_flashcard_scr_view                    |       856 |       751 |   -12.3% |     4.7% |     4.0% |  -15.1% |      1,923 |      1,803 |    -6.2%
  theory_vocab_listen_write_scr_view                 |       739 |       736 |    -0.4% |     4.1% |     3.9% |   -3.6% |      1,283 |      1,372 |    +6.9%
  theory_vocab_definition_scr_view                   |       752 |       734 |    -2.4% |     4.2% |     3.9% |   -5.6% |      1,212 |      1,162 |    -4.1%
  theory_vocab_test_start_click                      |       636 |       700 |   +10.1% |     3.5% |     3.7% |   +6.5% |      1,044 |      1,148 |   +10.0%
  theory_vocab_download_pdf_click                    |       573 |       619 |    +8.0% |     3.2% |     3.3% |   +4.5% |      1,094 |      1,179 |    +7.8%
  theory_vocab_writing_game_scr_view                 |       616 |       595 |    -3.4% |     3.4% |     3.2% |   -6.5% |      1,506 |      1,438 |    -4.5%
  document_vocab_click                               |       539 |       587 |    +8.9% |     3.0% |     3.1% |   +5.4% |      1,049 |      1,026 |    -2.2%
  theory_vocab_level_2_lesson_click                  |       573 |       554 |    -3.3% |     3.2% |     3.0% |   -6.5% |      1,877 |      1,729 |    -7.9%
  theory_vocab_speaking_scr_view                     |       578 |       553 |    -4.3% |     3.2% |     3.0% |   -7.4% |        892 |        834 |    -6.5%
  theory_vocab_level_3_lesson_click                  |       490 |       522 |    +6.5% |     2.7% |     2.8% |   +3.1% |      1,569 |      1,549 |    -1.3%
  theory_vocab_click                                 |       368 |       364 |    -1.1% |     2.0% |     1.9% |   -4.3% |        809 |        828 |    +2.3%
  theory_vocab_level_eps_lesson_click                |       324 |       317 |    -2.2% |     1.8% |     1.7% |   -5.3% |      1,507 |      1,702 |   +12.9%
  theory_vocab_level_4_lesson_click                  |       245 |       240 |    -2.0% |     1.4% |     1.3% |   -5.2% |        687 |        631 |    -8.2%
  theory_advance_vocab_click                         |       114 |       138 |   +21.1% |     0.6% |     0.7% |  +17.1% |        385 |        406 |    +5.5%
  theory_vocab_level_6_lesson_click                  |       125 |       110 |   -12.0% |     0.7% |     0.6% |  -14.9% |        267 |        315 |   +18.0%
  theory_vocab_level_5_lesson_click                  |       107 |       106 |    -0.9% |     0.6% |     0.6% |   -4.2% |        365 |        272 |   -25.5%
  eps_review_vocab_click                             |        93 |        97 |    +4.3% |     0.5% |     0.5% |   +0.9% |        264 |        269 |    +1.9%
  theory_vocab_writing_scr_view                      |        52 |        58 |   +11.5% |     0.3% |     0.3% |   +7.9% |        114 |         95 |   -16.7%
  Attention_Vocab3                                   |        50 |        44 |   -12.0% |     0.3% |     0.2% |  -14.9% |         50 |         44 |   -12.0%
  theory_vocab_level_click                           |        53 |        42 |   -20.8% |     0.3% |     0.2% |  -23.3% |        136 |         92 |   -32.4%

### 📖 Grammar

  Event                                              |  Users W1 |  Users W2 |   ΔUsers |  Eng% W1 |  Eng% W2 |   ΔEng% |  Events W1 |  Events W2 |  ΔEvents
  ------------------------------------------------------------------------------------------------------------------------------------------------------
  theory_gram_grammar_scr_view                       |       288 |       316 |    +9.7% |     1.6% |     1.7% |   +6.2% |      1,391 |      1,617 |   +16.2%
  theory_gram_grammar_click                          |       203 |       222 |    +9.4% |     1.1% |     1.2% |   +5.8% |      1,630 |      2,231 |   +36.9%
  Interest_GrammarA_View                             |        56 |        44 |   -21.4% |     0.3% |     0.2% |  -24.0% |         57 |         50 |   -12.3%

### 🎧 Listening

  Event                                              |  Users W1 |  Users W2 |   ΔUsers |  Eng% W1 |  Eng% W2 |   ΔEng% |  Events W1 |  Events W2 |  ΔEvents
  ------------------------------------------------------------------------------------------------------------------------------------------------------
  home_pra_listening_click                           |     2,871 |     3,014 |    +5.0% |    15.9% |    16.1% |   +1.6% |      4,529 |      4,806 |    +6.1%
  listen_topikI_scr_view                             |     2,348 |     2,432 |    +3.6% |    13.0% |    13.0% |   +0.2% |      3,914 |      4,119 |    +5.2%
  listen_topikI_part_click                           |     1,567 |     1,621 |    +3.4% |     8.7% |     8.7% |   +0.1% |      2,984 |      3,138 |    +5.2%
  listen_topikI_part_inst_scr_view                   |     1,522 |     1,597 |    +4.9% |     8.4% |     8.5% |   +1.5% |      2,746 |      2,891 |    +5.3%
  listen_topikI_part_start_click                     |     1,347 |     1,441 |    +7.0% |     7.5% |     7.7% |   +3.5% |      2,840 |      3,202 |   +12.7%
  listen_topikII_scr_view                            |     1,184 |     1,321 |   +11.6% |     6.6% |     7.1% |   +7.9% |      2,448 |      2,937 |   +20.0%
  click_game_listen_and_write                        |       761 |       746 |    -2.0% |     4.2% |     4.0% |   -5.2% |      1,303 |      1,353 |    +3.8%
  listen_topikII_part_click                          |       700 |       741 |    +5.9% |     3.9% |     4.0% |   +2.4% |      1,652 |      1,882 |   +13.9%
  listen_topikII_part_start_click                    |       627 |       664 |    +5.9% |     3.5% |     3.6% |   +2.5% |      1,631 |      1,836 |   +12.6%
  listen_topikI_part_submit_click                    |       575 |       600 |    +4.3% |     3.2% |     3.2% |   +1.0% |      1,045 |      1,064 |    +1.8%
  listen_topikI_part_test_mode_click                 |       382 |       401 |    +5.0% |     2.1% |     2.1% |   +1.6% |        690 |        737 |    +6.8%
  listen_topikII_part_submit_click                   |       258 |       272 |    +5.4% |     1.4% |     1.5% |   +2.0% |        510 |        555 |    +8.8%
  listen_topikII_click                               |       122 |       143 |   +17.2% |     0.7% |     0.8% |  +13.4% |        330 |        463 |   +40.3%
  listen_topikII_inst_scr_view                       |       109 |       138 |   +26.6% |     0.6% |     0.7% |  +22.5% |        327 |        460 |   +40.7%
  listen_topikI_click                                |       119 |       136 |   +14.3% |     0.7% |     0.7% |  +10.6% |        261 |        322 |   +23.4%
  listen_topikII_part_test_mode_click                |       122 |       135 |   +10.7% |     0.7% |     0.7% |   +7.1% |        208 |        275 |   +32.2%
  listen_eps_scr_view                                |       144 |       131 |    -9.0% |     0.8% |     0.7% |  -12.0% |        250 |        231 |    -7.6%
  listen_topikII_start_click                         |        98 |       126 |   +28.6% |     0.5% |     0.7% |  +24.4% |        345 |        525 |   +52.2%
  listen_topikII_doing_scr_view                      |        92 |       119 |   +29.3% |     0.5% |     0.6% |  +25.1% |        265 |        380 |   +43.4%
  listen_topikI_inst_scr_view                        |       114 |       118 |    +3.5% |     0.6% |     0.6% |   +0.1% |        308 |        324 |    +5.2%
  listen_topikI_start_click                          |       103 |       107 |    +3.9% |     0.6% |     0.6% |   +0.5% |        317 |        275 |   -13.2%
  listen_topikI_doing_scr_view                       |        90 |       100 |   +11.1% |     0.5% |     0.5% |   +7.5% |        205 |        271 |   +32.2%
  theory_advance_listenwrite_scr_view                |        89 |        84 |    -5.6% |     0.5% |     0.4% |   -8.7% |        128 |        128 |    +0.0%
  eps_review_listening_click                         |        81 |        69 |   -14.8% |     0.4% |     0.4% |  -17.6% |        110 |        108 |    -1.8%
  listen_topikII_result_scr_view                     |        41 |        63 |   +53.7% |     0.2% |     0.3% |  +48.7% |        122 |        182 |   +49.2%
  listen_topikII_submit_click                        |        42 |        63 |   +50.0% |     0.2% |     0.3% |  +45.1% |        124 |        183 |   +47.6%
  listen_eps_part_click                              |        54 |        58 |    +7.4% |     0.3% |     0.3% |   +3.9% |        123 |        135 |    +9.8%
  listen_eps_part_inst_scr_view                      |        52 |        57 |    +9.6% |     0.3% |     0.3% |   +6.1% |        109 |        121 |   +11.0%
  listen_eps_part_start_click                        |        47 |        54 |   +14.9% |     0.3% |     0.3% |  +11.2% |        205 |        250 |   +22.0%
  listen_topikI_submit_click                         |        43 |        54 |   +25.6% |     0.2% |     0.3% |  +21.5% |        107 |        143 |   +33.6%
  listen_topikI_result_scr_view                      |        41 |        52 |   +26.8% |     0.2% |     0.3% |  +22.7% |        104 |        141 |   +35.6%
  listen_eps_part_submit_click                       |        25 |        31 |   +24.0% |     0.1% |     0.2% |  +20.0% |         40 |         67 |   +67.5%
  listen_topikI_test_mode_click                      |        37 |        30 |   -18.9% |     0.2% |     0.2% |  -21.6% |         46 |         49 |    +6.5%
  listen_eps_part_test_mode_click                    |        22 |        23 |    +4.5% |     0.1% |     0.1% |   +1.1% |         54 |         50 |    -7.4%
  listen_eps_click                                   |        23 |        19 |   -17.4% |     0.1% |     0.1% |  -20.1% |         41 |         33 |   -19.5%
  listening_click_part_free                          |        10 |         8 |   -20.0% |     0.1% |     0.0% |  -22.6% |         43 |         15 |   -65.1%

### 📝 Reading

  Event                                              |  Users W1 |  Users W2 |   ΔUsers |  Eng% W1 |  Eng% W2 |   ΔEng% |  Events W1 |  Events W2 |  ΔEvents
  ------------------------------------------------------------------------------------------------------------------------------------------------------
  home_pra_reading_click                             |     2,696 |     2,985 |   +10.7% |    14.9% |    16.0% |   +7.1% |      4,694 |      5,251 |   +11.9%
  read_topikII_part_inst_scr_view                    |     2,049 |     2,319 |   +13.2% |    11.3% |    12.4% |   +9.5% |      5,041 |      5,755 |   +14.2%
  read_topikI_scr_view                               |     1,754 |     1,821 |    +3.8% |     9.7% |     9.7% |   +0.4% |      2,884 |      3,044 |    +5.5%
  read_topikII_scr_view                              |     1,264 |     1,533 |   +21.3% |     7.0% |     8.2% |  +17.3% |      2,792 |      3,675 |   +31.6%
  read_topikI_part_click                             |     1,232 |     1,309 |    +6.2% |     6.8% |     7.0% |   +2.8% |      2,645 |      2,679 |    +1.3%
  read_topikII_part_click                            |       997 |     1,174 |   +17.8% |     5.5% |     6.3% |  +13.9% |      2,978 |      3,675 |   +23.4%
  read_topikI_part_start_click                       |     1,080 |     1,123 |    +4.0% |     6.0% |     6.0% |   +0.6% |      2,602 |      2,547 |    -2.1%
  read_topikII_part_start_click                      |       858 |     1,028 |   +19.8% |     4.7% |     5.5% |  +15.9% |      2,842 |      3,403 |   +19.7%
  document_reading_scr_view                          |       918 |       945 |    +2.9% |     5.1% |     5.1% |   -0.4% |      2,684 |      2,719 |    +1.3%
  read_topikI_part_inst_scr_view                     |       681 |       719 |    +5.6% |     3.8% |     3.8% |   +2.1% |      1,540 |      1,746 |   +13.4%
  read_topikII_part_submit_click                     |       514 |       643 |   +25.1% |     2.8% |     3.4% |  +21.0% |      1,157 |      1,577 |   +36.3%
  read_topikI_part_submit_click                      |       531 |       572 |    +7.7% |     2.9% |     3.1% |   +4.2% |      1,011 |        995 |    -1.6%
  read_topikI_part_test_mode_click                   |       255 |       264 |    +3.5% |     1.4% |     1.4% |   +0.2% |        533 |        506 |    -5.1%
  read_topikII_part_test_mode_click                  |       165 |       213 |   +29.1% |     0.9% |     1.1% |  +24.9% |        384 |        449 |   +16.9%
  read_topikII_click                                 |       120 |       152 |   +26.7% |     0.7% |     0.8% |  +22.6% |        468 |        708 |   +51.3%
  read_topikII_doing_scr_view                        |       109 |       144 |   +32.1% |     0.6% |     0.8% |  +27.8% |        517 |        707 |   +36.8%
  read_topikII_inst_scr_view                         |       114 |       143 |   +25.4% |     0.6% |     0.8% |  +21.4% |        440 |        690 |   +56.8%
  read_topikII_start_click                           |       110 |       143 |   +30.0% |     0.6% |     0.8% |  +25.8% |        461 |        725 |   +57.3%
  read_topikII_result_scr_view                       |        71 |        97 |   +36.6% |     0.4% |     0.5% |  +32.2% |        300 |        385 |   +28.3%
  read_topikII_submit_click                          |        71 |        97 |   +36.6% |     0.4% |     0.5% |  +32.2% |        303 |        385 |   +27.1%
  document_reading_audio_click                       |        95 |        90 |    -5.3% |     0.5% |     0.5% |   -8.3% |        312 |        365 |   +17.0%
  read_eps_scr_view                                  |        87 |        85 |    -2.3% |     0.5% |     0.5% |   -5.5% |        141 |        149 |    +5.7%
  read_topikI_click                                  |        56 |        70 |   +25.0% |     0.3% |     0.4% |  +20.9% |        136 |        227 |   +66.9%
  read_topikI_inst_scr_view                          |        47 |        63 |   +34.0% |     0.3% |     0.3% |  +29.7% |        111 |        231 |  +108.1%
  read_topikI_start_click                            |        42 |        61 |   +45.2% |     0.2% |     0.3% |  +40.5% |        143 |        230 |   +60.8%
  read_topikI_doing_scr_view                         |        42 |        59 |   +40.5% |     0.2% |     0.3% |  +35.9% |        110 |        199 |   +80.9%
  eps_review_reading_click                           |        68 |        59 |   -13.2% |     0.4% |     0.3% |  -16.1% |         90 |         94 |    +4.4%
  read_eps_part_click                                |        56 |        47 |   -16.1% |     0.3% |     0.3% |  -18.8% |        110 |        127 |   +15.5%
  read_eps_part_inst_scr_view                        |        52 |        42 |   -19.2% |     0.3% |     0.2% |  -21.9% |         92 |        106 |   +15.2%
  read_eps_part_start_click                          |        46 |        39 |   -15.2% |     0.3% |     0.2% |  -18.0% |        213 |        183 |   -14.1%
  read_topikI_result_scr_view                        |        23 |        35 |   +52.2% |     0.1% |     0.2% |  +47.2% |         66 |        116 |   +75.8%
  read_topikI_submit_click                           |        23 |        35 |   +52.2% |     0.1% |     0.2% |  +47.2% |         65 |        116 |   +78.5%
  read_topikII_test_mode_click                       |        27 |        26 |    -3.7% |     0.1% |     0.1% |   -6.8% |         39 |         42 |    +7.7%
  read_eps_part_submit_click                         |        22 |        22 |    +0.0% |     0.1% |     0.1% |   -3.2% |         35 |         51 |   +45.7%
  Click_Read_Article                                 |        32 |        19 |   -40.6% |     0.2% |     0.1% |  -42.6% |         51 |         26 |   -49.0%
  reading_click_part_free                            |        11 |        12 |    +9.1% |     0.1% |     0.1% |   +5.5% |         36 |         43 |   +19.4%

### 🗺️ Roadmap

  Event                                              |  Users W1 |  Users W2 |   ΔUsers |  Eng% W1 |  Eng% W2 |   ΔEng% |  Events W1 |  Events W2 |  ΔEvents
  ------------------------------------------------------------------------------------------------------------------------------------------------------
  home_tab_roadmap_click                             |     3,203 |     3,348 |    +4.5% |    17.7% |    17.9% |   +1.1% |      5,951 |      6,322 |    +6.2%
  roadmap_1_scr_view                                 |     2,296 |     2,378 |    +3.6% |    12.7% |    12.7% |   +0.2% |      3,215 |      3,407 |    +6.0%
  roadmap_2_scr_view                                 |     2,091 |     2,180 |    +4.3% |    11.6% |    11.7% |   +0.9% |      4,444 |      4,634 |    +4.3%
  roadmap_3_scr_view                                 |     1,347 |     1,374 |    +2.0% |     7.5% |     7.4% |   -1.3% |      1,563 |      1,567 |    +0.3%
  roadmap_4_scr_view                                 |     1,297 |     1,329 |    +2.5% |     7.2% |     7.1% |   -0.9% |      1,412 |      1,435 |    +1.6%
  roadmap_started_click                              |     1,187 |     1,201 |    +1.2% |     6.6% |     6.4% |   -2.1% |      2,296 |      2,308 |    +0.5%
  roadmap_continue_click                             |     1,124 |     1,156 |    +2.8% |     6.2% |     6.2% |   -0.5% |      3,277 |      3,400 |    +3.8%
  roadmap_doing_scr_view                             |     1,044 |       982 |    -5.9% |     5.8% |     5.3% |   -9.0% |      1,288 |      1,184 |    -8.1%
  roadmap_day_scr_view                               |       820 |       821 |    +0.1% |     4.5% |     4.4% |   -3.1% |      2,385 |      2,280 |    -4.4%
  roadmap_practice_q_scr_view                        |       607 |       591 |    -2.6% |     3.4% |     3.2% |   -5.8% |      1,811 |      1,630 |   -10.0%
  header_roadmap_click                               |       432 |       468 |    +8.3% |     2.4% |     2.5% |   +4.8% |        992 |      1,016 |    +2.4%
  roadmap_result_scr_view                            |       461 |       404 |   -12.4% |     2.6% |     2.2% |  -15.2% |        531 |        442 |   -16.8%
  roadmap_accomplishment_goals_click                 |       418 |       371 |   -11.2% |     2.3% |     2.0% |  -14.1% |        956 |      1,030 |    +7.7%
  roadmap_choose_level_click                         |       233 |       222 |    -4.7% |     1.3% |     1.2% |   -7.8% |        381 |        337 |   -11.5%
  roadmap_assessment_q_scr_view                      |       207 |       197 |    -4.8% |     1.1% |     1.1% |   -7.9% |        620 |        560 |    -9.7%
  roadmap_exam_r_scr_view                            |       145 |       190 |   +31.0% |     0.8% |     1.0% |  +26.8% |        373 |        579 |   +55.2%
  roadmap_assessment_r_scr_view                      |       194 |       177 |    -8.8% |     1.1% |     0.9% |  -11.7% |        400 |        370 |    -7.5%
  RoadmapEvaluatePrepareScreen                       |       174 |       166 |    -4.6% |     1.0% |     0.9% |   -7.7% |        369 |        321 |   -13.0%
  roadmap_start_click                                |       137 |       122 |   -10.9% |     0.8% |     0.7% |  -13.8% |        212 |        177 |   -16.5%
  roadmap_submit_click                               |       132 |       109 |   -17.4% |     0.7% |     0.6% |  -20.1% |        170 |        134 |   -21.2%
  roadmap_practice_r_scr_view                        |        90 |        89 |    -1.1% |     0.5% |     0.5% |   -4.3% |        390 |        405 |    +3.8%
  roadmap_exam_q_scr_view                            |        49 |        49 |    +0.0% |     0.3% |     0.3% |   -3.2% |        104 |        105 |    +1.0%
  home_click_menu_footer_roadmap                     |        27 |        18 |   -33.3% |     0.1% |     0.1% |  -35.5% |         49 |         35 |   -28.6%

### Other

  Event                                              |  Users W1 |  Users W2 |   ΔUsers |  Eng% W1 |  Eng% W2 |   ΔEng% |  Events W1 |  Events W2 |  ΔEvents
  ------------------------------------------------------------------------------------------------------------------------------------------------------
  home_video_learn_click                             |     1,820 |     1,846 |    +1.4% |    10.1% |     9.9% |   -1.9% |      2,369 |      2,383 |    +0.6%
  video_learn_list_src_view                          |     1,830 |     1,846 |    +0.9% |    10.1% |     9.9% |   -2.4% |      2,379 |      2,383 |    +0.2%
  home_rcm_practice_click                            |     1,220 |     1,264 |    +3.6% |     6.7% |     6.8% |   +0.2% |      1,727 |      1,682 |    -2.6%
  video_learn_detail_src_view                        |       864 |       865 |    +0.1% |     4.8% |     4.6% |   -3.1% |      1,632 |      1,584 |    -2.9%
  Attention_Practice50                               |       779 |       857 |   +10.0% |     4.3% |     4.6% |   +6.4% |      4,254 |      5,109 |   +20.1%
  practice_choose_number_click                       |       689 |       787 |   +14.2% |     3.8% |     4.2% |  +10.5% |      1,874 |      2,028 |    +8.2%
  theory_gram_exercise_click                         |       690 |       664 |    -3.8% |     3.8% |     3.6% |   -6.9% |        990 |        972 |    -1.8%
  header_practice_click                              |       482 |       575 |   +19.3% |     2.7% |     3.1% |  +15.4% |      1,157 |      1,317 |   +13.8%
  click_propose_other_kind_practice                  |       426 |       500 |   +17.4% |     2.4% |     2.7% |  +13.6% |        899 |      1,112 |   +23.7%
  video_learn_captio_click                           |       457 |       444 |    -2.8% |     2.5% |     2.4% |   -6.0% |      1,205 |      1,219 |    +1.2%
  header_mocktest_click                              |       354 |       401 |   +13.3% |     2.0% |     2.1% |   +9.6% |        758 |        891 |   +17.5%
  theory_unlearned_notebook_click                    |       342 |       379 |   +10.8% |     1.9% |     2.0% |   +7.2% |        511 |        488 |    -4.5%
  video_learn_list_voc_src_view                      |       299 |       299 |    +0.0% |     1.7% |     1.6% |   -3.2% |        403 |        421 |    +4.5%
  video_learn_feature_src_view                       |       258 |       255 |    -1.2% |     1.4% |     1.4% |   -4.4% |        603 |        599 |    -0.7%
  pron_lesson_kind_click                             |       254 |       240 |    -5.5% |     1.4% |     1.3% |   -8.6% |        561 |        566 |    +0.9%
  practice_intro_click                               |       229 |       224 |    -2.2% |     1.3% |     1.2% |   -5.4% |        317 |        358 |   +12.9%
  practice_intro_src_view                            |       229 |       224 |    -2.2% |     1.3% |     1.2% |   -5.4% |        317 |        358 |   +12.9%
  eps_review_click                                   |       224 |       205 |    -8.5% |     1.2% |     1.1% |  -11.5% |        451 |        491 |    +8.9%
  eps_practice_start                                 |       200 |       181 |    -9.5% |     1.1% |     1.0% |  -12.4% |        413 |        445 |    +7.7%
  video_learn_voc_search_click                       |       137 |       169 |   +23.4% |     0.8% |     0.9% |  +19.3% |        826 |        844 |    +2.2%
  pron_lesson_theory_scr_view                        |       172 |       164 |    -4.7% |     1.0% |     0.9% |   -7.7% |        656 |        608 |    -7.3%
  eps_learn_click                                    |       199 |       156 |   -21.6% |     1.1% |     0.8% |  -24.2% |        282 |        234 |   -17.0%
  theory_unlearned_notebook_scr_view                 |       167 |       155 |    -7.2% |     0.9% |     0.8% |  -10.2% |        258 |        221 |   -14.3%
  practice_unclock_click                             |       112 |       136 |   +21.4% |     0.6% |     0.7% |  +17.5% |        123 |        147 |   +19.5%
  theory_advance_test_scr_view                       |       122 |       119 |    -2.5% |     0.7% |     0.6% |   -5.6% |        239 |        194 |   -18.8%
  pron_lesson_practice_scr_view                      |       128 |       114 |   -10.9% |     0.7% |     0.6% |  -13.8% |        328 |        301 |    -8.2%
  eps_review_textbook1_click                         |        79 |        72 |    -8.9% |     0.4% |     0.4% |  -11.8% |        135 |        125 |    -7.4%
  eps_review_textbook2_click                         |        65 |        65 |    +0.0% |     0.4% |     0.3% |   -3.2% |        105 |        135 |   +28.6%
  theory_advance_flashcard_scr_view                  |        76 |        64 |   -15.8% |     0.4% |     0.3% |  -18.5% |        138 |        192 |   +39.1%
  pron_lesson_result_scr_view                        |        49 |        58 |   +18.4% |     0.3% |     0.3% |  +14.5% |        103 |        114 |   +10.7%
  write_topikII_part_test_mode_click                 |        48 |        58 |   +20.8% |     0.3% |     0.3% |  +16.9% |         79 |        102 |   +29.1%
  video_lesson_scr_view                              |        57 |        49 |   -14.0% |     0.3% |     0.3% |  -16.8% |         93 |         90 |    -3.2%
  video_lesson_click                                 |        57 |        49 |   -14.0% |     0.3% |     0.3% |  -16.8% |         93 |         90 |    -3.2%
  practice_more_click                                |        43 |        41 |    -4.7% |     0.2% |     0.2% |   -7.7% |         45 |         46 |    +2.2%
  video_learn_voc_save_click                         |        20 |        23 |   +15.0% |     0.1% |     0.1% |  +11.3% |         60 |         64 |    +6.7%
  history_minitest_click                             |        24 |        22 |    -8.3% |     0.1% |     0.1% |  -11.3% |         47 |         43 |    -8.5%
  eps_review_redo_wrong_click                        |        11 |        16 |   +45.5% |     0.1% |     0.1% |  +40.7% |         24 |         49 |  +104.2%
  document_study_doing_cscr_view                     |        98 |         1 |   -99.0% |     0.5% |     0.0% |  -99.0% |        317 |          7 |   -97.8%
  document_study_click                               |        93 |         1 |   -98.9% |     0.5% |     0.0% |  -99.0% |        253 |          1 |   -99.6%

### Toàn bộ feature events phát hiện được (top 50 by volume)

  Event                                                   |   Count W1 |   Count W2 |    Delta
  ------------------------------------------------------------------------------------------
  theory_vocab_scr_view                                   |     19,333 |     18,951 |    -2.0%
  theory_vocab_kind_click                                 |     14,793 |     13,902 |    -6.0%
  theory_vocab_lesson_click                               |     10,750 |     10,672 |    -0.7%
  theory_vocab_level_1_lesson_click                       |      8,799 |      9,007 |    +2.4%
  theory_vocab_choose_level_click                         |      6,684 |      6,807 |    +1.8%
  home_tab_roadmap_click                                  |      5,951 |      6,322 |    +6.2%
  theory_vocab_word_scr_view                              |      5,348 |      5,559 |    +3.9%
  read_topikII_part_inst_scr_view                         |      5,041 |      5,755 |   +14.2%
  home_pra_reading_click                                  |      4,694 |      5,251 |   +11.9%
  Attention_Practice50                                    |      4,254 |      5,109 |   +20.1%
  home_pra_listening_click                                |      4,529 |      4,806 |    +6.1%
  roadmap_2_scr_view                                      |      4,444 |      4,634 |    +4.3%
  listen_topikI_scr_view                                  |      3,914 |      4,119 |    +5.2%
  roadmap_continue_click                                  |      3,277 |      3,400 |    +3.8%
  read_topikII_part_click                                 |      2,978 |      3,675 |   +23.4%
  roadmap_1_scr_view                                      |      3,215 |      3,407 |    +6.0%
  read_topikII_scr_view                                   |      2,792 |      3,675 |   +31.6%
  read_topikII_part_start_click                           |      2,842 |      3,403 |   +19.7%
  listen_topikI_part_click                                |      2,984 |      3,138 |    +5.2%
  listen_topikI_part_start_click                          |      2,840 |      3,202 |   +12.7%
  read_topikI_scr_view                                    |      2,884 |      3,044 |    +5.5%
  theory_advance_vocab_scr_view                           |      2,547 |      3,197 |   +25.5%
  listen_topikI_part_inst_scr_view                        |      2,746 |      2,891 |    +5.3%
  theory_vocab_test_scr_view                              |      2,824 |      2,736 |    -3.1%
  document_reading_scr_view                               |      2,684 |      2,719 |    +1.3%
  listen_topikII_scr_view                                 |      2,448 |      2,937 |   +20.0%
  read_topikI_part_click                                  |      2,645 |      2,679 |    +1.3%
  read_topikI_part_start_click                            |      2,602 |      2,547 |    -2.1%
  video_learn_list_src_view                               |      2,379 |      2,383 |    +0.2%
  home_video_learn_click                                  |      2,369 |      2,383 |    +0.6%
  roadmap_day_scr_view                                    |      2,385 |      2,280 |    -4.4%
  roadmap_started_click                                   |      2,296 |      2,308 |    +0.5%
  practice_choose_number_click                            |      1,874 |      2,028 |    +8.2%
  theory_gram_grammar_click                               |      1,630 |      2,231 |   +36.9%
  theory_vocab_multiple_scr_view                          |      1,979 |      1,802 |    -8.9%
  theory_vocab_flashcard_scr_view                         |      1,923 |      1,803 |    -6.2%
  theory_vocab_level_2_lesson_click                       |      1,877 |      1,729 |    -7.9%
  listen_topikII_part_click                               |      1,652 |      1,882 |   +13.9%
  listen_topikII_part_start_click                         |      1,631 |      1,836 |   +12.6%
  roadmap_practice_q_scr_view                             |      1,811 |      1,630 |   -10.0%
  home_rcm_practice_click                                 |      1,727 |      1,682 |    -2.6%
  read_topikI_part_inst_scr_view                          |      1,540 |      1,746 |   +13.4%
  video_learn_detail_src_view                             |      1,632 |      1,584 |    -2.9%
  theory_vocab_level_eps_lesson_click                     |      1,507 |      1,702 |   +12.9%
  roadmap_3_scr_view                                      |      1,563 |      1,567 |    +0.3%
  theory_vocab_level_3_lesson_click                       |      1,569 |      1,549 |    -1.3%
  theory_gram_grammar_scr_view                            |      1,391 |      1,617 |   +16.2%
  theory_vocab_writing_game_scr_view                      |      1,506 |      1,438 |    -4.5%
  roadmap_4_scr_view                                      |      1,412 |      1,435 |    +1.6%
  read_topikII_part_submit_click                          |      1,157 |      1,577 |   +36.3%

======================================================================
## 4. Event Discovery — Toàn bộ events (top 80)
======================================================================

  Event                                                        |   W1 count |   W2 count |    Delta
  --------------------------------------------------------------------------------------------------
  screen_view                                                  |    427,713 |    456,148 |    +6.6%
  user_engagement                                              |    236,839 |    253,539 |    +7.1%
  notification_receive                                         |    159,720 |    210,471 |   +31.8%
  splash_scr_view                                              |    133,846 |    141,772 |    +5.9%
  notification_dismiss                                         |     78,916 |    102,485 |   +29.9%
  click_explain_of_kind                                        |     42,984 |     51,350 |   +19.5%
  topik105_home_card_view                                      |     37,949 |     40,517 |    +6.8%
  session_start                                                |     37,142 |     39,798 |    +7.2%
  home_scr_view                                                |     29,994 |     31,950 |    +6.5%
  signup_scr_view                                              |     19,762 |     20,957 |    +6.0%
  theory_vocab_scr_view                                        |     19,333 |     18,951 |    -2.0%
  theory_vocab_kind_click                                      |     14,793 |     13,902 |    -6.0%
  theory_vocab_lesson_click                                    |     10,750 |     10,672 |    -0.7%
  exam_scr_view                                                |      9,749 |     11,327 |   +16.2%
  EPS                                                          |      9,851 |     11,130 |   +13.0%
  theory_gram_scr_view                                         |      9,371 |      9,255 |    -1.2%
  theory_vocab_level_1_lesson_click                            |      8,799 |      9,007 |    +2.4%
  theory_gram_part_gram_click                                  |      8,660 |      8,470 |    -2.2%
  impression_MO_event                                          |      7,768 |      8,878 |   +14.3%
  exam_level_click                                             |      6,516 |      8,206 |   +25.9%
  theory_gram_part_doing_scr_view                              |      7,323 |      6,994 |    -4.5%
  home_tab_exam_click                                          |      6,291 |      7,415 |   +17.9%
  theory_vocab_choose_level_click                              |      6,684 |      6,807 |    +1.8%
  app_update                                                   |      4,962 |      7,844 |   +58.1%
  noti_permission                                              |      6,238 |      6,371 |    +2.1%
  home_tab_roadmap_click                                       |      5,951 |      6,322 |    +6.2%
  home_tab_premium_click                                       |      5,824 |      6,039 |    +3.7%
  person_setting_scr_view                                      |      5,398 |      5,913 |    +9.5%
  theory_vocab_word_scr_view                                   |      5,348 |      5,559 |    +3.9%
  theory_advance_scr_view                                      |      5,855 |      4,976 |   -15.0%
  read_topikII_part_inst_scr_view                              |      5,041 |      5,755 |   +14.2%
  home_tab_person_click                                        |      5,139 |      5,564 |    +8.3%
  page_view                                                    |      5,019 |      5,593 |   +11.4%
  home_theory_click                                            |      5,417 |      4,759 |   -12.1%
  choose_level_scr_view                                        |      4,981 |      5,107 |    +2.5%
  home_pra_reading_click                                       |      4,694 |      5,251 |   +11.9%
  dialog_popup_auto_sale_scr_view                              |      4,177 |      5,337 |   +27.8%
  obd_scr_view                                                 |      4,730 |      4,724 |    -0.1%
  Attention_Practice50                                         |      4,254 |      5,109 |   +20.1%
  home_pra_listening_click                                     |      4,529 |      4,806 |    +6.1%
  roadmap_2_scr_view                                           |      4,444 |      4,634 |    +4.3%
  lfo_scr_view                                                 |      4,358 |      4,474 |    +2.7%
  obd_scr_get_started_click                                    |      4,345 |      4,465 |    +2.8%
  daily_reminder_scr_view                                      |      4,338 |      4,456 |    +2.7%
  Interest_Premium_View                                        |      4,140 |      4,621 |   +11.6%
  first_open                                                   |      4,347 |      4,384 |    +0.9%
  daily_reminder_click                                         |      4,229 |      4,380 |    +3.6%
  listen_topikI_scr_view                                       |      3,914 |      4,119 |    +5.2%
  dialog_popup_auto_sale_click                                 |      3,601 |      4,376 |   +21.5%
  lfo_continue_click                                           |      3,895 |      4,039 |    +3.7%
  survey_scr_view                                              |      3,756 |      3,920 |    +4.4%
  survey_next_click                                            |      3,647 |      3,823 |    +4.8%
  theory_advance_kind_click                                    |      3,635 |      3,764 |    +3.5%
  theory_gram_level_1_part_click                               |      3,733 |      3,547 |    -5.0%
  signin_scr_view                                              |      3,335 |      3,828 |   +14.8%
  popup_sale_mkt_scr_view                                      |      4,228 |      2,766 |   -34.6%
  home_scr_scroll                                              |      3,198 |      3,770 |   +17.9%
  view_full_explain_of_kind                                    |      2,939 |      3,896 |   +32.6%
  unlock_scr_view                                              |      3,536 |      3,208 |    -9.3%
  roadmap_continue_click                                       |      3,277 |      3,400 |    +3.8%
  read_topikII_part_click                                      |      2,978 |      3,675 |   +23.4%
  roadmap_1_scr_view                                           |      3,215 |      3,407 |    +6.0%
  exam_topikI_full_scr_view                                    |      2,852 |      3,760 |   +31.8%
  signin_signin_google_click                                   |      3,230 |      3,240 |    +0.3%
  read_topikII_scr_view                                        |      2,792 |      3,675 |   +31.6%
  read_topikII_part_start_click                                |      2,842 |      3,403 |   +19.7%
  choose_level_topik_I_click                                   |      3,108 |      3,135 |    +0.9%
  listen_topikI_part_click                                     |      2,984 |      3,138 |    +5.2%
  listen_topikI_part_start_click                               |      2,840 |      3,202 |   +12.7%
  premium_scr_scroll                                           |      3,143 |      2,847 |    -9.4%
  dialog_pre_skip_click                                        |      3,159 |      2,796 |   -11.5%
  read_topikI_scr_view                                         |      2,884 |      3,044 |    +5.5%
  eps_home_view                                                |      2,946 |      2,937 |    -0.3%
  eps_hidden_feature_suppressed                                |      2,947 |      2,936 |    -0.4%
  home_online_trial_exam_click                                 |      2,836 |      2,951 |    +4.1%
  premium_payment_package_click                                |      2,894 |      2,865 |    -1.0%
  eps_session_end                                              |      2,890 |      2,867 |    -0.8%
  theory_advance_vocab_scr_view                                |      2,547 |      3,197 |   +25.5%
  paywall_topik_view_scr                                       |      2,913 |      2,730 |    -6.3%
  listen_topikI_part_inst_scr_view                             |      2,746 |      2,891 |    +5.3%

Tổng feature events phát hiện: 168
Tổng payment events phát hiện: 49

======================================================================
## 5. TÓM TẮT VẤN ĐỀ — W1 (3-9/5) vs W2 (10-16/5)
======================================================================


### KPI tổng thể
- DAU:       18,076 → 18,683  (+3.4%)
- Revenue:   758.43 → 661.74  (-12.7%)
- Trans:     25 → 29  (+16.0%)
- Conv%:     0.2% → 0.2%  (+11.6%)

### Luồng thanh toán
- Paywall Rate:  3.1% → 2.7%  (-11.6%)
- Payment Fail%: 39.3% → 45.2%  (+15.1%)
- Pay Click:     295 → 305  (+3.4%)

### Tính năng giảm mạnh nhất (cần điều tra):
  ⚠️  document_study_doing_cscr_view                            98 →        1  (-99.0%)
  ⚠️  document_study_click                                      93 →        1  (-98.9%)
  ⚠️  Click_Read_Article                                        32 →       19  (-40.6%)
  ⚠️  eps_learn_click                                          199 →      156  (-21.6%)
  ⚠️  Interest_GrammarA_View                                    56 →       44  (-21.4%)

### Tính năng tăng mạnh nhất:
  ✅  listen_topikII_result_scr_view                            41 →       63  (+53.7%)
  ✅  read_topikI_submit_click                                  23 →       35  (+52.2%)
  ✅  read_topikI_result_scr_view                               23 →       35  (+52.2%)
  ✅  listen_topikII_submit_click                               42 →       63  (+50.0%)
  ✅  read_topikI_start_click                                   42 →       61  (+45.2%)

### Câu hỏi ưu tiên cần giải quyết:
1. Revenue giảm -12.7% — do DAU hay do Conversion?
2. Paywall Rate giảm -11.6% — do product change hay do traffic mix?
3. Payment Fail Rate tăng +15.1% — có vấn đề kỹ thuật không?
4. Các tính năng giảm trên có liên quan đến release hay A/B test nào không?


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc