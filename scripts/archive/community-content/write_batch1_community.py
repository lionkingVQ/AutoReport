# -*- coding: utf-8 -*-
import gspread, sys
from google.oauth2.service_account import Credentials

SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
creds = Credentials.from_service_account_file(
    r'd:\mazii-strategy\config\svc-mazii-community.json', scopes=SCOPES
)
gc = gspread.authorize(creds)
sh = gc.open_by_key('1-9Rb8x2G3-rGzqu31y08OFefOHZ-Yf2NL5vFdTVB-k8')
cd = sh.get_worksheet_by_id(1286621492)

# 33 cols: 0=id,1=persona_id,2=persona_name,3=cohort,4=pillar,5=topic_id,
#          6=concept_name,7=sequence,...,22=community_topic,
#          23=post_title,24=post_title_v2,25=final_draft_v2(colZ)

def make_row(id_, persona_id, persona_name, cohort, pillar, topic_id, concept_name,
             sequence, community_topic, post_title, post_title_v2, final_draft_v2):
    row = [''] * 33
    row[0] = id_
    row[1] = persona_id
    row[2] = persona_name
    row[3] = cohort
    row[4] = pillar
    row[5] = topic_id
    row[6] = concept_name
    row[7] = str(sequence)
    row[22] = community_topic
    row[23] = post_title
    row[24] = post_title_v2
    row[25] = final_draft_v2
    return row


batch1 = [
    make_row(
        id_='thanh-dat-01',
        persona_id='17',
        persona_name='Thành Đạt',
        cohort='sang-nhat-lam-viec',
        pillar='Motivation',
        topic_id='MO-04',
        concept_name='failed-n2-tam-su',
        sequence=1,
        community_topic='Góc Chia Sẻ',
        post_title='Tâm sự sau trượt N2 T12',
        post_title_v2='Trượt N2 T12 thiếu 15 điểm — ngồi nhìn màn hình kết quả tê cả người, chia sẻ để nhẹ bớt thôi mn',
        final_draft_v2=(
            "Trượt N2 T12/2025, mình ngồi nhìn màn hình kết quả mà tê người mn ạ :(\n\n"
            "Thiếu 15 điểm. 2 năm tự học, bao lần bỏ chơi bỏ tụ tập vì ở nhà học. Ra kết quả thế này.\n\n"
            "Phần tệ nhất không phải điểm. Là mình phải scroll qua story mấy đứa bạn cùng lứa đã pass, đang ở Tokyo. "
            "Không có gì để nói cả, ngồi im thôi.\n\n"
            "Mình 26t đang làm IT ở FPT outsource cty Nhật, kế hoạch cuối 2026 apply job Tokyo trực tiếp. "
            "Giờ phải thi lại T7/2026, còn 7 tháng.\n\n"
            "Không biết lần này có khác không. Nhưng bỏ thì không phải option.\n\n"
            "Ai trong đây từng trượt rồi thi lại không ạ, share câu chuyện xuống đi, "
            "không cần happy ending, mình chỉ muốn biết có người từng qua giai đoạn này không thôi :v"
        )
    ),
    make_row(
        id_='thanh-dat-02',
        persona_id='17',
        persona_name='Thành Đạt',
        cohort='sang-nhat-lam-viec',
        pillar='JLPT Pre',
        topic_id='JP-10',
        concept_name='n2-fail-score-analysis',
        sequence=2,
        community_topic='Học Tiếng Nhật',
        post_title='Phân tích điểm N2 sau khi trượt',
        post_title_v2='Phân tích điểm N2 T12 sau khi trượt — mình yếu nhất chỗ nào, ai cùng cảnh tham khảo',
        final_draft_v2=(
            "Sau khi trượt N2 T12/2025, mình mới chịu ngồi phân tích xem mình tệ ở chỗ nào. "
            "Share cho ai cùng cảnh tham khảo.\n\n"
            "Điểm tổng: 127/180. Thiếu 15 để pass.\n\n"
            "Breakdown theo phần:\n"
            "- 文字語彙 (từ vựng/chữ): 35/60\n"
            "- 文法・読解 (ngữ pháp + đọc hiểu): 47/60\n"
            "- 聴解 (nghe hiểu): 45/60\n\n"
            "Nhìn qua thì trông ổn hết, nhưng 文法・読解 47/60 là không đủ.\n\n"
            "Mình cứ nghĩ phần đọc hiểu là thế mạnh vì đọc nhiều. Hóa ra mình không quản lý được thời gian "
            "với bài dài, cứ dùng 15-17 phút/bài là bị hụt cuối.\n\n"
            "Phần nghe thì mình luyện bằng YouTube chung chung. Nó không giúp được nhiều cho JLPT format T_T\n\n"
            "Ai có cách luyện 聴解 và đọc hiểu dài có cấu trúc hơn không ạ, "
            "không phải kiểu nghe/đọc nhiều vào chung chung. Mình cần method có target output cụ thể."
        )
    ),
    make_row(
        id_='thanh-dat-03',
        persona_id='17',
        persona_name='Thành Đạt',
        cohort='sang-nhat-lam-viec',
        pillar='JLPT Pre',
        topic_id='JP-11',
        concept_name='7month-plan-n2-retry',
        sequence=3,
        community_topic='Học Tiếng Nhật',
        post_title='Plan 7 tháng ôn lại N2',
        post_title_v2='Plan 7 tháng ôn lại N2 thi T7/2026 của mình — ai thấy thiếu gì chỉ mình với',
        final_draft_v2=(
            "Mình đang lập plan 7 tháng để ôn lại N2 thi T7/2026, share xuống đây xin mn góp ý.\n\n"
            "T1-T2 (Jan-Feb): Fix nền ngữ pháp — ôn lại Shinkanzen Master Bunpou N2 từ đầu, "
            "chú trọng pattern hay ra trong bài dài. Thêm 15 phút choukai mini mỗi ngày.\n\n"
            "T3-T4 (Mar-Apr): Đẩy đọc hiểu — mỗi ngày 1 bài đọc hiểu dài, "
            "tập quản lý thời gian (không dùng quá 12 phút/bài). "
            "Luyện choukai bằng đề N2 chuyên biệt thay vì YouTube chung chung.\n\n"
            "T5-T6 (May-Jun): Thi thử tổng hợp 1 đề/tuần, fix điểm yếu theo đề. "
            "Song song ôn từ vựng bằng sổ tay Mazii mỗi ngày 10 từ mới.\n\n"
            "T7 (trước thi): Chỉ thi thử + review sai, không học mới.\n\n"
            "Mình học sau giờ làm (2-3h/ngày, tự học hoàn toàn, không trung tâm).\n\n"
            "Ai từng ôn lại sau trượt N2: plan này thiếu gì không ạ, "
            "đặc biệt phần choukai mình vẫn chưa có cách tiếp cận tốt."
        )
    ),
    make_row(
        id_='thanh-dat-04',
        persona_id='17',
        persona_name='Thành Đạt',
        cohort='sang-nhat-lam-viec',
        pillar='JLPT Pre',
        topic_id='JP-07',
        concept_name='choukai-method-ask',
        sequence=4,
        community_topic='Học Tiếng Nhật',
        post_title='Luyện choukai N2 sao cho hiệu quả',
        post_title_v2='Luyện choukai N2 theo kiểu nào thì khỏi học mãi mà điểm vẫn không lên — mn chỉ mình với',
        final_draft_v2=(
            "Mình đang bí choukai (nghe hiểu) N2 quá mn ạ :(\n\n"
            "Nghe hội thoại bình thường mình hiểu khoảng 60-70%, nhưng vào đề thi là hổng ngay. "
            "Câu hỏi kiểu \"男の人は次に何をしますか\" (người đàn ông sẽ làm gì tiếp theo) thì hay bị vậy: "
            "nghe câu hỏi xong chưa kịp định hướng thì hội thoại chạy luôn rồi.\n\n"
            "Những gì mình đã thử:\n"
            "- Nghe YouTube tiếng Nhật chung chung (không giúp được nhiều)\n"
            "- Nghe NHK Web Easy (hơi dễ so với N2)\n"
            "- Làm đề thi thử có phần choukai (6 tuần vẫn 45/60, không cải thiện mấy)\n\n"
            "Mình đoán mình cần tập cách đọc câu hỏi trước khi đoạn hội thoại bắt đầu, "
            "nhưng chưa biết tập theo cách cụ thể nào.\n\n"
            "Ai có method không ạ, kiểu bài tập shadowing, cách ghi chú khi nghe, "
            "hay nguồn học phù hợp với JLPT N2 format? "
            "Mình muốn cải thiện từ 45 lên 50+ trong 5 tháng, "
            "mục tiêu khiêm tốn thôi nhưng không có method thì cũng không làm được T_T"
        )
    ),
    make_row(
        id_='thanh-dat-05',
        persona_id='17',
        persona_name='Thành Đạt',
        cohort='sang-nhat-lam-viec',
        pillar='Motivation',
        topic_id='MO-02',
        concept_name='progress-6weeks-update',
        sequence=5,
        community_topic='Góc Chia Sẻ',
        post_title='Update tiến độ 6 tuần sau trượt N2',
        post_title_v2='6 tuần sau trượt N2 mình được 138/180 — update tiến độ cho ai đang ôn cùng đợt T7',
        final_draft_v2=(
            "Update tiến độ sau 6 tuần ôn lại N2 từ sau khi trượt T12/2025.\n\n"
            "Điểm thi thử đầu tiên (T1/2026): 127 — đúng điểm trượt thật của mình.\n"
            "Thi thử tuần này: 138.\n\n"
            "Tăng 11 điểm sau 6 tuần. Chưa đến mức pass (cần 142+) nhưng đang đi đúng hướng.\n\n"
            "Thay đổi lớn nhất: mình không còn làm đề tổng cả ngày Chủ nhật nữa. "
            "Chuyển sang ôn từng phần: 3 ngày đầu tuần đọc hiểu, 2 ngày cuối tuần choukai.\n\n"
            "Choukai cải thiện hơn chút vì mình tập đọc câu hỏi trước khi đoạn hội thoại bắt đầu. "
            "Nghe có vẻ đơn giản nhưng trước mình không làm vậy bao giờ =))\n\n"
            "Mình cũng dùng sổ tay Mazii để lưu action words hay ra trong choukai: "
            "確認する (xác nhận), 連絡する (liên lạc), 渡す (đưa/chuyển), 送る (gửi). "
            "Nhỏ nhưng thấy nhớ lâu hơn khi ôn lại.\n\n"
            "Còn 5 tháng nữa. Sẽ update thêm.\n\n"
            "Ai đang ôn N2 đợt T7/2026 share tiến độ xuống cmt đi, mình đọc để có động lực :v"
        )
    ),
]

print(f"Prepared {len(batch1)} rows for Thành Đạt")
for r in batch1:
    print(f"  {r[0]} | {r[4]} | {r[24][:55]}...")

# Append rows
cd.append_rows(batch1, value_input_option='RAW')
print(f"\nDone! Appended {len(batch1)} rows.")

# Verify
all_vals = cd.get_all_values()
print(f"Sheet now has {len(all_vals)} rows (was 97)")
# Confirm last 5 rows
for row in all_vals[-5:]:
    print(f"  id={row[0]}, colZ_preview={row[25][:60] if len(row)>25 else 'EMPTY'}...")
