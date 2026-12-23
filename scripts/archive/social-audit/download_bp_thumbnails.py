import sys; sys.stdout.reconfigure(encoding='utf-8')
import pandas as pd, os, urllib.request
df = pd.read_csv('D:/eUp/Mazii/Raw Data/Social Data/Raw Data/MA_EN_IGPage_2025032026.csv')
outdir = 'D:/eUp/Mazii/em-thu-ky-workspace/ig_en_samples'
os.makedirs(outdir, exist_ok=True)
bp = df['Content'].str.contains('Learn Vocabs with Mazii|Learn Japanese with Mazii', na=False, case=False)
downloaded, failed = 0, 0
for idx in df[bp].index:
    fname = os.path.join(outdir, f'bp_post_{idx}.jpg')
    if os.path.exists(fname): continue
    url = df.loc[idx, 'Post Image']
    if pd.notna(url) and str(url).startswith('http'):
        try:
            urllib.request.urlretrieve(str(url), fname)
            downloaded += 1
        except: failed += 1
print(f'BP Downloaded: {downloaded}, Failed: {failed}')
# Mazii non-bp
mazii = df['Content'].str.contains('mazii', na=False, case=False) & ~bp
d2 = 0
for idx in df[mazii].index:
    fname = os.path.join(outdir, f'mazii_post_{idx}.jpg')
    if os.path.exists(fname): continue
    url = df.loc[idx, 'Post Image']
    if pd.notna(url) and str(url).startswith('http'):
        try: urllib.request.urlretrieve(str(url), fname); d2 += 1
        except: pass
print(f'Mazii non-bp downloaded: {d2}')
# Null content
d3 = 0
for idx in df[df['Content'].isna()].index:
    fname = os.path.join(outdir, f'null_post_{idx}.jpg')
    if os.path.exists(fname): continue
    url = df.loc[idx, 'Post Image']
    if pd.notna(url) and str(url).startswith('http'):
        try: urllib.request.urlretrieve(str(url), fname); d3 += 1
        except: pass
print(f'Null content downloaded: {d3}')
