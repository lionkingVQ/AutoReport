import pandas as pd, numpy as np, re
pd.set_option("display.width",250); pd.set_option("display.max_colwidth",70)
R="C:/Claude - Hanzii/eUp-Marketing-Agents-main"; F=R+"/products/HA/Raw Data/Social Data/Facebook API/"
OUT=R+"/docs/analysis/hanzii-social-2026-12"
PG={"102239397811767":"Hanzii Chinese Dictionary","110267998759662":"Hanzii VN"}
dd=[]
for p,n in PG.items():
    d=pd.read_csv(F+f"fb_page_posts_{p}_2026-10-01_2026-12-08.csv"); d["page"]=n; dd.append(d)
d=pd.concat(dd); d["t"]=pd.to_datetime(d.created,utc=True).dt.tz_convert("Asia/Ho_Chi_Minh")
for c in ["reactions","comments","shares"]: d[c]=d[c].fillna(0)
d["eng"]=d.reactions+d.comments+d.shares; d["msg"]=d.msg.fillna("")
def cat(m):
    u=m.upper()
    if re.search(r"CHUYỂN KHOẢN BÉ GIẢM|FLASH SALE|DEAL|SALE ĐẦU THÁNG|SALE SẬP|SĂN SALE",u): return "Sale / ưu đãi"
    if re.search(r"ĐẤU BÚT|CHALLENGE|VẠN TỰ|MEGA HUNT|HUNTER|HALLOWEEN|CHAPANDA|BÓ HOA|BXH|BẢNG CÔNG TRẠNG|QUAY THƯỞNG|QUAY QUÀ|BÀI THI|FEEDBACK GAME|RINH QUÀ|NHẬN QUÀ|THI THỬ|ĐẤU TRƯỜNG|CUỘC THI|CHƠI GAME|BÙA VIP|LIVESTREAM|SỰ KIỆN",u): return "Sự kiện / minigame"
    if re.search(r"TÍNH NĂNG|ĐĂNG NHẬP MỚI|LOCKET|TẠO NHÓM",u): return "Giới thiệu tính năng"
    if re.search(r"20/10 CHÚC|教师节|CHÚC CÁC BÔNG HOA|QUÀ GÌ TẶNG",u): return "Lễ / chúc mừng"
    if re.search(r"CÂU TIẾNG TRUNG (HAY|SIÊU HAY)|HỌC THÊM MỘT NGÔN NGỮ LÀ SỐNG",u): return "Câu nói hay / quote"
    if re.search(r"PHÂN BIỆT|THÀNH NGỮ|CẢNH BÁO NGAY|MỚI BIK CÍ NÀY|MỚI ĐỌC ĐƯỢC CÁI NÀY|NHỚ THÊM MẤY TỪ|VÌ SAO NGƯỜI|LUYỆN ĐỀ|DÙNG NHƯ NÀO|LỖI NÀY|HỌC KỸ PHẦN PHÁT ÂM|PHÁT ÂM SAI|KHÔNG NÓI \" ANH YÊU EM",u): return "Mẹo học / kiến thức"
    if re.search(r"\?\?\?|❌|✅|/[a-zàáảãạāǎèéēěìíīǐòóōǒùúūǔǚü ]+/|[\u4e00-\u9fff].{0,4}=",m,re.I) and re.search(r"[\u4e00-\u9fff]|❌|PINYIN|DORAMON|DOREAMON",u+m): return "Giải nghĩa từ / chơi chữ"
    if re.search(r"TỔNG TÀI|NGÔN TÌNH|NỮ CHÍNH|BẠCH NGUYỆT|XUYÊN|THANH XUÂN VƯỜN TRƯỜNG|TÁC GIẢ|NỮ 9|CỔ ĐẠI|LOAN NIỆM|DỊCH XONG CẢ BỘ",u): return "Ngôn tình / phim Trung"
    return "Meme học tiếng Trung"
d["nhom"]=d.msg.map(cat)
d["fmt"]=d.type.map({"added_photos":"Ảnh","mobile_status_update":"Chữ (status)","added_video":"Video"}).fillna("Khác")
d["h"]=d.t.dt.hour
d["khung"]=pd.cut(d.h,[0,8,10,12,14,16,18,20,24],right=False,labels=["0–8h","8–10h","10–12h","12–14h","14–16h","16–18h","18–20h","20–24h"])
d["dow"]=d.t.dt.dayofweek
d[["page","t","nhom","fmt","khung","reactions","comments","shares","eng","msg"]].assign(msg=d.msg.str.slice(0,160)).sort_values("t").to_csv(OUT+"/01_posts_classified.csv",index=False,encoding="utf-8-sig")
def summ(g):
    return pd.Series(dict(bai=len(g),tb=g.eng.mean(),trung_vi=g.eng.median(),cmt=g.comments.mean(),share=g.shares.mean(),
        tren1000=(g.eng>=1000).sum(),tong=g.eng.sum()))
for pg in ["Hanzii Chinese Dictionary","Hanzii VN"]:
    x=d[d.page==pg]; print("\n==",pg,len(x)); S=x.groupby("nhom").apply(summ).sort_values("trung_vi",ascending=False); S["%tong"]=S.tong/S.tong.sum()*100; print(S.round(1).to_string())
    S.round(1).to_csv(OUT+f"/02_nhom_{'A' if 'Dict' in pg else 'B'}.csv",encoding="utf-8-sig")
    print(x.groupby("fmt").apply(summ).round(1).to_string())
    org=x[~x.nhom.isin(["Sale / ưu đãi","Sự kiện / minigame","Giới thiệu tính năng","Lễ / chúc mừng"])]
    K=org.groupby("khung",observed=True).apply(summ); print("-- giờ (bài nội dung):"); print(K.round(1).to_string()); K.round(1).to_csv(OUT+f"/03_khung_{'A' if 'Dict' in pg else 'B'}.csv",encoding="utf-8-sig")
    print(org.groupby(["khung","nhom"],observed=True).eng.agg(["count","median"]).round(0).to_string())
    print("-- thứ:"); print(org.groupby("dow").eng.agg(["count","median","mean"]).round(0).to_string())
    print("-- tháng:"); print(x.groupby([x.t.dt.month,"nhom"]).eng.agg(["count","median"]).unstack().round(0).to_string())
    print(x.sort_values("eng",ascending=False).head(12)[["t","nhom","fmt","eng","comments","shares","msg"]].assign(msg=lambda y:y.msg.str.slice(0,60),t=lambda y:y.t.dt.strftime("%d/%m %H:%M")).to_string())
