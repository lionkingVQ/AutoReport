#!/usr/bin/env python3
"""Khôi phục đề bài của Leader ở 'Trang tính1'!C12 nếu ô đang trống (không bao giờ ghi đè khi ô đã có chữ).

Nguyên văn lấy từ bản sửa đổi số 6 của sheet (c12_original_rev6.txt, 1.180 ký tự).
Ghi kiểu RAW để Google giữ nguyên chuỗi thuần (không tự đổi link thành chip/công thức).
Dùng:  python -I -X utf8 restore_c12.py
"""
import os
import sys
from google.oauth2 import service_account
from googleapiclient.discovery import build

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
SID = "1Kgjn9X4o0eMh9jytdrPOZXBcWmCEoxTSvNK43B9Iv_w"
TAB = "Trang tính1"

creds = service_account.Credentials.from_service_account_file(
    os.path.join(REPO, "config", "sa-workspace.json"), scopes=["https://www.googleapis.com/auth/spreadsheets"])
s = build("sheets", "v4", credentials=creds, cache_discovery=False)
orig = open(os.path.join(HERE, "c12_original_rev6.txt"), encoding="utf-8").read()
cur = s.spreadsheets().values().get(spreadsheetId=SID, range="'%s'!C12" % TAB, valueRenderOption="FORMULA").execute().get("values", [])
cur_txt = cur[0][0] if cur and cur[0] else ""
if cur_txt.strip():
    print("C12 đang có chữ (%d ký tự), không ghi đè. Khớp bản gốc: %s" % (len(cur_txt), cur_txt == orig))
    sys.exit(0)
s.spreadsheets().values().update(spreadsheetId=SID, range="'%s'!C12" % TAB, valueInputOption="RAW",
                                 body={"values": [[orig]]}).execute()
back = s.spreadsheets().values().get(spreadsheetId=SID, range="'%s'!C12" % TAB, valueRenderOption="UNFORMATTED_VALUE").execute()["values"][0][0]
print("Đã khôi phục C12: %d ký tự, khớp bản gốc: %s" % (len(back), back == orig))
