# Tô màu tranh line-art "gấu ngủ bên đèn bàn" (1940700001.svg, Drive) bằng tô vùng kín — tông đèn vàng/cam ấm.
# Làm được ở mọi độ phân giải: bản đồ vùng chốt ở 2048px (id -> màu), rồi tra lại bằng điểm lõi của vùng.
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
def hx(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
WALL='#F4C9A0'; WOOD='#E0A870'; WOOD_D='#C98B55'; CREAM='#FFF6E2'; FUR='#C48552'; FUR_L='#D69A66'
PINK='#F58FA8'; LAV='#B8A5EC'; SAGE='#8CCB9B'; YEL='#FFD35E'; PURP='#9B5CE0'
M={1:WALL,2:WALL,28:WALL,3:'#C8854E',5:'#C8854E',7:'#C8854E',8:'#C8854E',11:'#C8854E',35:'#C8854E',37:'#C8854E',
   4:'#FFF1DA',6:'#FFF1DA',26:'#F7DCB8',9:'#3A3A9A',10:'#3A3A9A',14:YEL,12:YEL,
   19:'#FFB43A',24:'#F09A2E',22:'#FFD65C',25:'#FFF6C4',21:'#FFEBD2',36:'#FFEBD2',30:'#FFEBD2',49:'#F7A08A',
   27:FUR,29:'#F7A6B8',41:'#F6DDBF',16:PINK,23:'#FFE8EC',38:YEL,
   42:LAV,44:'#9F8BDD',45:FUR_L,56:FUR_L,55:LAV,54:'#9F8BDD',39:LAV,40:'#D9CEF5',47:FUR,48:FUR,
   31:SAGE,34:'#74B586',
   53:CREAM,59:CREAM,57:CREAM,65:CREAM,61:PURP,62:'#8446CC',66:'#8446CC',
   58:'#F79FB0',60:'#EE8499',68:'#F084A4',72:YEL,81:SAGE,
   64:LAV,67:'#FFE8EC',71:CREAM,73:'#9F8BDD',77:CREAM,82:CREAM,87:SAGE,86:'#74B586',88:CREAM,
   43:'#E3AC74',74:'#C98B55',85:'#B97A47',46:WOOD,50:WOOD}
def seeds_from_ref(ref_lab):
    """điểm lõi (xa biên nhất) của từng vùng ở bản 2048"""
    out={}
    for i in M:
        mk=ref_lab==i
        if not mk.any(): continue
        dt=ndi.distance_transform_edt(mk)
        y,x=np.unravel_index(dt.argmax(),dt.shape); out[i]=(y,x)
    return out
def color_lines(png,ref_lab,ref_size=2048):
    g=np.asarray(Image.open(png).convert('L')).astype(float)
    f=g.shape[0]/ref_size
    lab,n=ndi.label(g>140)
    sizes=np.bincount(lab.ravel(),minlength=n+1)
    big=[i for i in range(1,n+1) if sizes[i]>600*f*f]
    col=np.zeros((n+1,3))
    for i in big: col[i]=hx(WOOD)
    for k,(y,x) in seeds_from_ref(ref_lab).items():
        l=lab[min(int(y*f),g.shape[0]-1),min(int(x*f),g.shape[1]-1)]
        if l>0: col[l]=hx(M[k])
    assigned=np.isin(lab,big)
    idx=ndi.distance_transform_edt(~assigned,return_distances=False,return_indices=True)
    nearest=lab[idx[0],idx[1]]
    fill=col[nearest]
    t=(g/255.0)[...,None]
    out=hx('#4A2A1E')*(1-t)+fill*t
    return np.clip(out,0,255).astype('uint8')
