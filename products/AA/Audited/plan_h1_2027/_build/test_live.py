"""Thử trực tiếp trên sheet (ghi số thử vào ô vàng rồi XOÁ/khôi phục ngay):
  python -I -X utf8 test_live.py gate   # máy tính cổng 31/01: các ca A/B/C/D, thiếu số
  python -I -X utf8 test_live.py moc    # ô chọn mốc T10 = 1/2/3, rồi trả về 1
Chỉ ghi vào 2 tab của kế hoạch; không đụng Trang tính1.
"""
import json, os, sys, time
from google.oauth2 import service_account
from googleapiclient.discovery import build
HERE=os.path.dirname(os.path.abspath(__file__))
REPO=os.path.abspath(os.path.join(HERE,"..","..","..","..",".."))
spec=json.load(open(os.path.join(HERE,"sheet_spec.json"),encoding="utf-8"))
reg=spec["registry"]; SID=spec["spreadsheet_id"]
creds=service_account.Credentials.from_service_account_file(os.path.join(REPO,"config","sa-workspace.json"),scopes=["https://www.googleapis.com/auth/spreadsheets"])
s=build("sheets","v4",credentials=creds,cache_discovery=False)
T2="Định hướng truyền thông H1"; T1="Plan số H1/2027"
def get(tab,a1,render="UNFORMATTED_VALUE"):
    r=s.spreadsheets().values().get(spreadsheetId=SID,range="'%s'!%s"%(tab,a1),valueRenderOption=render).execute().get("values",[])
    return r
def put(tab,a1,v):
    s.spreadsheets().values().update(spreadsheetId=SID,range="'%s'!%s"%(tab,a1),valueInputOption="RAW",body={"values":[[v]]}).execute()
def clear(tab,a1):
    s.spreadsheets().values().clear(spreadsheetId=SID,range="'%s'!%s"%(tab,a1)).execute()
rows={k:v["row"] for k,v in reg.items()}
if sys.argv[1]=="gate":
    tin=rows["g_tep_in"]; din=rows["g_dt_in"]; res=rows["g_res"]; rr=rows["g_r"]
    t10=get(T2,"C%d"%rows["g_tep10"])[0][0]; d10=get(T2,"C%d"%rows["g_dt10"])[0][0]
    print("mốc T10 tep/ngày",t10,"đơn mới đúng tệp/ngày",d10)
    cases=[("chưa nhập gì",None,None),("chỉ nhập user, U=1,3 (chưa nhập đơn)",1.3,None),("chỉ nhập đơn",None,1.3),
           ("U=1,3 O=1,0 (đơn phẳng) -> A",1.3,1.0),("U=1,3 O=1,3 -> B",1.3,1.3),("U=1,3 O=1,15 -> C",1.3,1.15),("U=1,05 O=1,2 -> D",1.05,1.2),
           ("U=1,15 O=1,0 -> A",1.15,1.0),("U=2,0 O=1,0 -> A",2.0,1.0),("U=1,3 O=0,8 (đơn giảm) -> A",1.3,0.8),("U=1,5 O=1,4 -> R=0,8 -> B",1.5,1.4),("U=1,15 O=1,12 (R=0,8) -> B",1.15,1.12)]
    for name,u,o in cases:
        if u is None: clear(T2,"C%d"%tin)
        else: put(T2,"C%d"%tin,u*t10)
        if o is None: clear(T2,"C%d"%din)
        else: put(T2,"C%d"%din,o*d10)
        time.sleep(0.6)
        R=get(T2,"C%d"%rr); out=get(T2,"C%d"%res)
        print("%-45s R=%s -> %s"%(name,R[0][0] if R and R[0] else "''",out[0][0][:70]))
    clear(T2,"C%d"%tin); clear(T2,"C%d"%din)
    time.sleep(0.6); print("sau khi xoá:",get(T2,"C%d"%res)[0][0])
if sys.argv[1]=="moc":
    pk=rows["moc_pick"]
    for pick in (2,3,1):
        put(T1,"C%d"%pk,pick); time.sleep(1.2)
        out=[]
        for k in ("Re_moc","User_moc","CR_moc","ARPPU_moc","dm_moc"):
            out.append("%s=%s"%(k,get(T1,"C%d"%rows[k])[0][0]))
        dev=[get(T1,"%s%d"%(c,rows["chk_dev"]))[0][0] for c in "CDEFGH"]
        wu=get(T1,"C%d"%rows["wU"])[0][0]
        print("pick",pick,"|"," ".join(out)); print("   chk_dev T1..T6:",[round(d,6) for d in dev],"| u2 T1:",get(T1,"C%d"%rows["u2"])[0][0])
    print("pick sau cùng:",get(T1,"C%d"%pk)[0][0])
