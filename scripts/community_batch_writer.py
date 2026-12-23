# -*- coding: utf-8 -*-
"""
Reusable batch writer for community in-app content.
Usage: python community_batch_writer.py <batch_data_file.py>
Or import and call write_batch(rows)
"""
import gspread
from google.oauth2.service_account import Credentials
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
SHEET_ID = '1-9Rb8x2G3-rGzqu31y08OFefOHZ-Yf2NL5vFdTVB-k8'
WORKSHEET_GID = 1286621492

def get_sheet():
    creds = Credentials.from_service_account_file(
        str(REPO_ROOT / "config" / "svc-mazii-community.json"), scopes=SCOPES
    )
    gc = gspread.authorize(creds)
    sh = gc.open_by_key(SHEET_ID)
    return sh.get_worksheet_by_id(WORKSHEET_GID)

def make_row(id_, persona_id, persona_name, cohort, pillar, topic_id, concept_name,
             sequence, community_topic, post_title, post_title_v2, final_draft_v2):
    row = [''] * 33
    row[0]  = id_
    row[1]  = str(persona_id)
    row[2]  = persona_name
    row[3]  = cohort
    row[4]  = pillar
    row[5]  = topic_id
    row[6]  = concept_name
    row[7]  = str(sequence)
    row[22] = community_topic
    row[23] = post_title
    row[24] = post_title_v2
    row[25] = final_draft_v2
    return row

def write_batch(rows, label='batch'):
    cd = get_sheet()
    before = len(cd.get_all_values())
    cd.append_rows(rows, value_input_option='RAW')
    after = len(cd.get_all_values())
    print(f"[{label}] appended {after - before} rows  (sheet: {before} → {after})")
    for r in rows:
        print(f"  {r[0]:25s} | {r[4]:12s} | {r[24][:55]}")
