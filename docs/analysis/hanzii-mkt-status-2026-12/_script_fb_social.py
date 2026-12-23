import json,requests,os,time,pandas as pd
c=json.load(open(r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\config\meta-credentials.json",encoding="utf-8"))
T=c["access_token"];G="https://graph.facebook.com/v21.0"
OUT=r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data\Social Data\Facebook API"
os.makedirs(OUT,exist_ok=True)
PAGES={"110267998759662":"Hanzii VN","102239397811767":"Hanzii Chinese Dictionary","216183271577765":"Hanzii Dictionary EN","1143496785514489":"Tan Ca Hoc Tieng Trung"}
acc=requests.get(f"{G}/me/accounts?fields=id,name,access_token&limit=200&access_token={T}").json()["data"]
tok={a["id"]:a["access_token"] for a in acc}
log=[]
MET=["page_impressions","page_impressions_unique","page_post_engagements","page_follows","page_daily_follows_unique","page_daily_unfollows_unique","page_views_total","page_video_views","page_impressions_organic_v2","page_impressions_paid","page_posts_impressions","page_posts_impressions_organic","page_posts_impressions_paid"]
def g(url):
    for i in range(3):
        r=requests.get(url,timeout=90).json()
        if "error" not in r: return r
        if r["error"].get("code") in (4,17,32,613): time.sleep(20); continue
        return r
    return r
for pid,nm in PAGES.items():
    pt=tok.get(pid)
    rows={}
    for m in MET:
        for since,until in [("2026-10-01","2026-11-01"),("2026-11-01","2026-12-01"),("2026-12-01","2026-12-09"),("2025-11-01","2025-12-01"),("2025-12-01","2025-12-09")]:
            r=g(f"{G}/{pid}/insights?metric={m}&period=day&since={since}&until={until}&access_token={pt}")
            if "error" in r: log.append(f"{nm} {m} {since} ERR {r['error'].get('message')[:120]}"); break
            for d in r.get("data",[]):
                for v in d.get("values",[]):
                    val=v.get("value"); 
                    if isinstance(val,dict): val=sum(x for x in val.values() if isinstance(x,(int,float)))
                    rows.setdefault(v["end_time"][:10],{})[m]=val
    df=pd.DataFrame(rows).T.sort_index(); df.index.name="date"
    df.to_csv(os.path.join(OUT,f"fb_page_daily_{pid}.csv"),encoding="utf-8-sig")
    log.append(f"{nm}: daily rows {len(df)} cols {list(df.columns)}")
    # posts
    posts=[];url=f"{G}/{pid}/posts?fields=id,created_time,message,permalink_url,status_type,shares,reactions.summary(total_count),comments.summary(total_count),is_published&since=2026-10-01&until=2026-12-09&limit=50&access_token={pt}"
    while url:
        r=g(url)
        if "error" in r: log.append(f"{nm} posts ERR {r['error'].get('message')[:150]}"); break
        for p in r.get("data",[]):
            q={"id":p["id"],"created":p["created_time"],"type":p.get("status_type"),"msg":(p.get("message") or "")[:300].replace("\n"," "),"link":p.get("permalink_url"),
               "shares":(p.get("shares") or {}).get("count",0),"reactions":p.get("reactions",{}).get("summary",{}).get("total_count"),"comments":p.get("comments",{}).get("summary",{}).get("total_count")}
            ins=g(f"{G}/{p['id']}/insights?metric=post_impressions,post_impressions_unique,post_impressions_organic,post_impressions_paid,post_clicks,post_video_views&access_token={pt}")
            if "data" in ins:
                for d in ins["data"]: q[d["name"]]=d["values"][0]["value"] if d.get("values") else None
            else: q["ins_err"]=ins.get("error",{}).get("message","")[:80]
            posts.append(q)
        url=r.get("paging",{}).get("next")
    pd.DataFrame(posts).to_csv(os.path.join(OUT,f"fb_page_posts_{pid}_2026-10-01_2026-12-08.csv"),index=False,encoding="utf-8-sig")
    log.append(f"{nm}: posts {len(posts)}")
open("fbsocial.txt","w",encoding="utf-8").write("\n".join(log))
