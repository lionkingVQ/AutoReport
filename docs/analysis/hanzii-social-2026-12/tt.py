import pandas as pd, re, numpy as np
pd.set_option("display.width",250)
R="C:/Claude - Hanzii/eUp-Marketing-Agents-main/products/HA/Raw Data/Social Data/TikTok Organic/"
OUT="C:/Claude - Hanzii/eUp-Marketing-Agents-main/docs/analysis/hanzii-social-2026-12/"
def cat(r):
    m=str(r.description) if pd.notna(r.description) else ""
    cap=re.sub(r"#\S+","",m).strip(); u=cap.upper()
    if r.view_count>=4000 and r.like_count/r.view_count<0.005 and r.repost_count<50: return "Đẩy quảng cáo (nghi)"
    if cap=="" : return "Không có mô tả"
    if re.search(r"\?\?\?|DỊCH (LÀ|TỘC)|NGHĨA LÀ GÌ|CÓ NGHĨA|LÀ GÌ|NÓI SAO|NÓI NHƯ THẾ NÀO|NHÌN VẬY|GENZ|THÀNH NGỮ|KHẨU NGỮ|QUÁN DỤNG|CỤM TỪ|❌|ĐỐ MNG|ĐỐ BIẾT|CÂU 我|CHỮ NÀY|ÂM HÁN VIỆT|NHIỀU NGHĨA|26 NGHĨA|REMEMBER|TỪ TIẾNG TRUNG",u): return "Giải nghĩa từ / chơi chữ"
    if re.search(r"HANZII (VIP|CÓ|ƠI|QUÁ|ĐỒNG|VỪA)|TÍNH NĂNG|AI HANZII|CỦA TỪ ĐIỂN|TRÊN HANZII|DÙNG HANZII|GAME|VOUCHER|WEBSITE|THI THỬ|TỪ ĐIỂN QUỐC DÂN|TRA TỪ|CÓ XU|VÒNG QUAY|NHANH TAY|COMBO|GÓP Ý CHO HANZII|LÝ DO|ĐỀ THI HSK|TẢI APP|NGƯỜI DÙNG HANZII|ĐƯỢC NGAY",u): return "Giới thiệu app / tính năng"
    if re.search(r"TIPS|CÁCH |PHÂN BIỆT|KHÁC NHAU|3 ĐIỀU|VĂN HOÁ|KIÊNG|LƯỢNG TỪ|TAKE NOTE|TAKENOTE|CHỦ ĐỀ|HSKK|TÀI LIỆU|LUYỆN|CHÚC|DANH TÁC|TEST|NHẦM LẪN|100 TỪ",u): return "Mẹo học / kiến thức"
    return "Meme / tình huống hài"
fr=[]
for u in ["hanzii.dict_vn","bonanhlasigmahan"]:
    d=pd.read_csv(R+f"tiktok_{u}_videos_pulled_2026-12-10.csv"); d["kenh"]=u; fr.append(d)
d=pd.concat(fr); d["t"]=pd.to_datetime(d.created_vn)
d["nhom"]=d.apply(cat,axis=1)
d.loc[d.kenh=="bonanhlasigmahan","nhom"]=d.loc[d.kenh=="bonanhlasigmahan","nhom"].where(lambda s:s=="Đẩy quảng cáo (nghi)","Skit công sở / meme")
d["eng"]=d.like_count+d.comment_count+d.repost_count+d.save_count
d["er"]=d.eng/d.view_count*100
d["h"]=d.t.dt.hour; d["khung"]=pd.cut(d.h,[0,10,12,14,17,19,21,24],right=False,labels=["<10h","10–12h","12–14h","14–17h","17–19h","19–21h","21–24h"])
d.to_csv(OUT+"10_tiktok_videos_classified.csv",index=False,encoding="utf-8-sig")
def S(g): return pd.Series(dict(video=len(g),view_tv=g.view_count.median(),view_tb=g.view_count.mean(),tren10k=(g.view_count>=10000).sum(),
    like_tv=g.like_count.median(),share_tv=g.repost_count.median(),save_tv=g.save_count.median(),er_tv=g.er.median(),tong_view=g.view_count.sum()))
a=d[d.kenh=="hanzii.dict_vn"]
print("== dict all"); T=a.groupby("nhom").apply(S).sort_values("view_tv",ascending=False); T["%view"]=T.tong_view/T.tong_view.sum()*100; print(T.round(1).to_string())
o=a[a.nhom!="Đẩy quảng cáo (nghi)"]
print("== dict giờ (bỏ quảng cáo)"); print(o.groupby("khung",observed=True).apply(S).round(1).to_string())
print(o.groupby(["khung"],observed=True).view_count.apply(lambda s:(s>=2000).mean()*100).round(0))
print("== thứ"); print(o.groupby(o.t.dt.day_name()).apply(S)[["video","view_tv","tren10k","er_tv"]].round(1).to_string())
print("== tháng"); print(a.groupby(a.t.dt.to_period("M")).apply(S)[["video","view_tv","tren10k","tong_view"]].round(0).to_string())
print("== thời lượng"); o2=o.assign(dur=pd.cut(o.duration,[0,15,30,45,60,1000],labels=["≤15s","16–30s","31–45s","46–60s",">60s"])); print(o2.groupby("dur",observed=True).apply(S)[["video","view_tv","tren10k","er_tv"]].round(1).to_string())
print(a.sort_values("view_count",ascending=False).head(15)[["created_vn","nhom","view_count","like_count","repost_count","save_count","duration","description"]].assign(description=lambda y:y.description.astype(str).str.slice(0,50)).to_string())
print(a[a.nhom=="Đẩy quảng cáo (nghi)"][["created_vn","view_count","like_count","description"]].assign(description=lambda y:y.description.astype(str).str.slice(0,50)).to_string())
b=d[d.kenh=="bonanhlasigmahan"]
print("== bon"); print(S(b).round(1)); print(b.groupby("khung",observed=True).apply(S)[["video","view_tv","er_tv"]].round(1).to_string())
print(b.groupby(b.t.dt.to_period("M")).apply(S)[["video","view_tv"]].round(0))
print("dict Oct-Nov 2026"); print(S(o[o.t>="2026-10-01"]).round(1))
