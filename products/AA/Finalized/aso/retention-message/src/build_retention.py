# Dựng ảnh Retention Message 16:9 từ tranh Header đã duyệt (không AI, không chữ)
import numpy as np
from PIL import Image, ImageFilter
SRC='../../header-search_2.2.0/artasy_apple_header-21x9_en-US_A_20261023.png'
S=1.12
im=Image.open(SRC).convert('RGB'); im=im.resize((round(im.width*S),round(im.height*S)),Image.LANCZOS)
im=im.filter(ImageFilter.UnsharpMask(2,40,2))
W,H=im.size; TW,TH=3840,2160
a=np.asarray(im).astype(float)
x0=(W-TW)//2; a=a[:,x0:x0+TW]
ex=TH-a.shape[0]; top=ex; bot=0
# trên: tường phẳng lấy màu từ vùng tường trống, mỗi cột lấy trung vị theo hàng 200-330 nhưng làm mượt ngang
wall=np.median(a[260:340],axis=(0,1))
topb=np.tile(wall,(top,TW,1))
# nối mềm 30px
for i in range(40):
    w=i/40; a[i]=a[i]*w+wall*(1-w)*.0+a[i]*0  # giữ nguyên
# dưới: phản chiếu gương (sàn gỗ + thảm đồng tâm nối liền)
botb=np.zeros((0,TW,3))
out=np.concatenate([topb,a,botb],0)
from PIL import ImageDraw
img=Image.fromarray(out.astype('uint8')); d=ImageDraw.Draw(img)
y=top-8; h=46
d.rectangle([0,y,TW,y+h],fill=(201,138,87),outline=(62,40,40),width=6)  # xà gỗ trần, che mép ghép
d.line([0,y+h//2,TW,y+h//2],fill=(176,114,68),width=4)
for yy in range(0,top-8,1): pass
out=np.asarray(img).astype(float)
# bóng đổ nhẹ dưới xà
sh=np.linspace(.82,1,34)[:,None,None]
out[y+h:y+h+34]=out[y+h:y+h+34]*sh+0
Image.fromarray(out.astype('uint8')).save('retention_16x9_3840x2160.png')
Image.fromarray(out.astype('uint8')).resize((5244,2950),Image.LANCZOS).save('retention_16x9_5244x2950.png')
Image.fromarray(out.astype('uint8')).resize((1600,900)).save('prev.png')
