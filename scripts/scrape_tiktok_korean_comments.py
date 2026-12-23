"""Thử API comment công khai TikTok cho video học tiếng Hàn tiếng Việt.

Script chỉ gọi endpoint web công khai và không tạo chữ ký/msToken giả. Dùng
--ms-token khi người vận hành có token phiên hợp lệ; nếu TikTok yêu cầu chữ ký
hoặc trả lỗi, lưu nguyên HTTP/body snippet trong coverage. Chạy --help.
"""
from __future__ import annotations
import argparse,csv,datetime as dt,json,re,sys
from pathlib import Path
from urllib.parse import quote
import requests
if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8',errors='replace')
ROOT=Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
OUT=product.raw_dir('Social Data', 'research_comments')/'tiktok_korean_20260818.csv'
FIELDS=['source','platform','page_or_query','post_url','post_date','post_text','comment_author','comment_text','comment_likes','comment_date']
QUERIES=['học tiếng hàn','tự học tiếng hàn','topik','tiếng hàn mất gốc','eps topik','du học hàn'];UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,default=OUT);p.add_argument('--start',default='2026-05-15');p.add_argument('--end',default='2026-08-18');p.add_argument('--ms-token',help='msToken hợp lệ (không log)');p.add_argument('--max-videos-per-query',type=int,default=10);a=p.parse_args()
 s=requests.Session();s.headers.update({'User-Agent':UA,'Accept-Language':'vi-VN,vi;q=0.9,en;q=0.8'});
 if a.ms_token:s.cookies.set('msToken',a.ms_token,domain='.tiktok.com',path='/')
 cov=[]
 for q in QUERIES:
  entry={'query':q,'search_url':f'https://www.tiktok.com/search?q={quote(q)}','videos_observed':0,'comment_attempts':[]}
  try:
   r=s.get(entry['search_url'],timeout=30); entry['search_http_status']=r.status_code;entry['search_final_url']=r.url;entry['search_body_snippet']=re.sub(r'\s+',' ',r.text)[:240]
   ids=list(dict.fromkeys(re.findall(r'/video/(\d{10,})',r.text)))[:a.max_videos_per_query];entry['videos_observed']=len(ids)
   for vid in ids:
    u='https://www.tiktok.com/api/comment/list/'
    x=s.get(u,params={'aweme_id':vid,'count':50,'cursor':0},timeout=30);entry['comment_attempts'].append({'video_id':vid,'http_status':x.status_code,'body_snippet':re.sub(r'\s+',' ',x.text)[:240]})
  except requests.RequestException as e:entry['error']=f'{type(e).__name__}: {e}'
  cov.append(entry)
 a.out.parent.mkdir(parents=True,exist_ok=True)
 with a.out.open('w',encoding='utf-8-sig',newline='') as f:csv.DictWriter(f,fieldnames=FIELDS).writeheader()
 a.out.with_name(a.out.stem+'_coverage.json').write_text(json.dumps({'window':[a.start,a.end],'ms_token_provided':bool(a.ms_token),'queries':cov,'total_comments':0,'note':'Không ghi comment khi endpoint không trả record xác minh được.'},ensure_ascii=False,indent=2),encoding='utf-8')
 print(f'TikTok: 0 comment; CSV: {a.out}')
if __name__=='__main__':main()
