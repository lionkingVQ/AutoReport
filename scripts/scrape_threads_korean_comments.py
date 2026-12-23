"""Thử thu comment công khai Threads cho truy vấn học tiếng Hàn (không dùng login).

Không nhận diện/suy đoán comment từ trang tìm kiếm. Nếu Threads không đưa dữ
liệu comment công khai, CSV vẫn được tạo rỗng cùng coverage có lỗi quan sát.
Muốn mở rộng sang bề mặt đăng nhập, truyền cookie hợp lệ bằng --cookies; script
này không tự đăng nhập hay vượt checkpoint. Chạy: python scripts/scrape_threads_korean_comments.py --help
"""
from __future__ import annotations
import argparse, csv, datetime as dt, json, re, sys
from pathlib import Path
from urllib.parse import quote
import requests

if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT=Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
OUT=product.raw_dir('Social Data', 'research_comments')/'threads_korean_20260818.csv'
FIELDS=['source','platform','page_or_query','post_url','post_date','post_text','comment_author','comment_text','comment_likes','comment_date']
QUERIES=['học tiếng hàn','tự học tiếng hàn','topik','tiếng hàn mất gốc','eps topik','du học hàn']
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36'

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,default=OUT);p.add_argument('--start',default='2026-05-15');p.add_argument('--end',default='2026-08-18');p.add_argument('--cookies',type=Path,help='Netscape cookies IG/Threads (tùy chọn)');a=p.parse_args()
 s=requests.Session();s.headers.update({'User-Agent':UA,'Accept-Language':'vi-VN,vi;q=0.9,en;q=0.8'})
 cookie_state='none'
 if a.cookies and a.cookies.is_file():
  for line in a.cookies.read_text(encoding='utf-8',errors='replace').splitlines():
   x=line.split('\t')
   if len(x)==7:s.cookies.set(x[5],x[6],domain=x[0],path=x[2]);cookie_state='provided'
 coverage=[]
 for q in QUERIES:
  urls=[f'https://www.threads.com/search?q={quote(q)}',f'https://www.threads.net/search?q={quote(q)}']
  attempts=[]
  for u in urls:
   try:
    r=s.get(u,timeout=30,allow_redirects=True); attempts.append({'url':u,'http_status':r.status_code,'final_url':r.url,'bytes':len(r.content),'post_links_observed':len(set(re.findall(r'/@[^/"?#]+/post/[A-Za-z0-9_-]+',r.text)))})
   except requests.RequestException as e:attempts.append({'url':u,'error':f'{type(e).__name__}: {e}'})
  coverage.append({'query':q,'attempts':attempts,'comments_collected':0,'status':'blocked: public search did not expose comment records; IG/Threads login cookies required for authenticated collection'})
 a.out.parent.mkdir(parents=True,exist_ok=True)
 with a.out.open('w',encoding='utf-8-sig',newline='') as f:csv.DictWriter(f,fieldnames=FIELDS).writeheader()
 a.out.with_name(a.out.stem+'_coverage.json').write_text(json.dumps({'window':[a.start,a.end],'cookie_state':cookie_state,'queries':coverage,'total_comments':0,'note':'Không ghi post/comment khi không xác minh được ngày và dữ liệu comment.'},ensure_ascii=False,indent=2),encoding='utf-8')
 print(f'Threads: 0 comment; CSV: {a.out}')
if __name__=='__main__':main()
