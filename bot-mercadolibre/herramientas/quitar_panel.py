"""Saca el panel amarillo (logo + carita) del guante renderizado y lo rellena con la malla negra del mismo guante.
Uso: quitar.py ENTRADA SALIDA [--roi x0,y0,x1,y1] [--excluir "x1,y1,x2,y2,ancho;..."] [--dil N] [--rim N] [--debug f]
--excluir: segmentos (correa, etc.) que no se usan como fuente de textura."""
import cv2, numpy as np, argparse
from scipy import ndimage as ndi
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('dst')
ap.add_argument('--roi'); ap.add_argument('--dil',type=int,default=22); ap.add_argument('--rim',type=float,default=45)
ap.add_argument('--rel',type=float,default=0.35); ap.add_argument('--excluir',default=''); ap.add_argument('--debug')
ap.add_argument('--margen',type=float,default=35); ap.add_argument('--extra',type=float,default=40); ap.add_argument('--fmax',type=int,default=120); ap.add_argument('--brillo',type=float,default=1.0); ap.add_argument('--claro',type=int,default=150)
a=ap.parse_args()
img=cv2.imread(a.src); h,w=img.shape[:2]
roi=np.ones((h,w),bool)
if a.roi:
    x0,y0,x1,y1=map(int,a.roi.split(',')); roi[:]=False; roi[y0:y1,x0:x1]=True
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV).astype(int)
yel=(hsv[...,0]>=12)&(hsv[...,0]<=38)&(hsv[...,1]>=100)&(hsv[...,2]>=100)&roi
lab,n=ndi.label(yel); sizes=ndi.sum(yel,lab,range(1,n+1)); big=max(sizes)
panel=np.zeros_like(yel); tab=np.zeros_like(yel)
for k,s in enumerate(sizes,1):
    if s>a.rel*big: panel|=lab==k
    elif s>30: tab|=lab==k
panel=ndi.binary_fill_holes(ndi.binary_closing(panel,iterations=8))
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
light=ndi.binary_opening(gray>a.claro,iterations=2)&~panel
cand=ndi.binary_fill_holes(~light)
lab3,_=ndi.label(cand); ids=list(set(np.unique(lab3[panel]))-{0})
glove=np.isin(lab3,ids)
rim=ndi.distance_transform_edt(glove)<a.rim
excl=np.zeros((h,w),np.uint8)
for seg in [s for s in a.excluir.split(';') if s.strip()]:
    x1,y1,x2,y2,wd=map(int,seg.split(',')); cv2.line(excl,(x1,y1),(x2,y2),1,wd)
mask=((ndi.distance_transform_edt(~panel)<a.dil)&glove&~rim&roi)|ndi.binary_dilation(panel,iterations=3)&glove
mask&=~(excl.astype(bool)&~panel)
clean=glove&~(ndi.distance_transform_edt(~excl.astype(bool))<a.extra)&~(ndi.distance_transform_edt(glove)<a.rim+a.margen)&~(ndi.distance_transform_edt(~mask)<20)&~ndi.binary_dilation(tab,iterations=25)&~excl.astype(bool)&(gray<a.fmax)&roi
out=img.astype(np.float32)
todo=mask.copy(); src_id=np.zeros((h,w),np.int32)
ys,xs=np.where(mask); bw=xs.max()-xs.min(); bh=ys.max()-ys.min()
shifts=[]
for mag in np.linspace(0.3,2.2,12):
    for ang in np.linspace(0,2*np.pi,24,endpoint=False):
        shifts.append((int(mag*bh*np.sin(ang)),int(mag*bw*np.cos(ang))))
k=0
while todo.any() and k<len(shifts):
    dy,dx=shifts[k]; k+=1
    ty,tx=np.where(todo); sy,sx=ty-dy,tx-dx
    ok=(sy>=0)&(sy<h)&(sx>=0)&(sx<w)
    ok[ok]&=clean[sy[ok],sx[ok]]
    if ok.sum()<0.02*mask.sum() and ok.sum()<todo.sum(): continue
    out[ty[ok],tx[ok]]=img[sy[ok],sx[ok]]; todo[ty[ok],tx[ok]]=False; src_id[ty[ok],tx[ok]]=k
if todo.any():
    out=cv2.inpaint(out.astype(np.uint8),todo.astype(np.uint8)*255,5,cv2.INPAINT_TELEA).astype(np.float32)
# costuras entre fuentes distintas + borde de la máscara: suavizar un poco
edges=(ndi.grey_dilation(src_id,3)!=ndi.grey_erosion(src_id,3))&mask
bl=cv2.GaussianBlur(out,(0,0),1.5); out[edges]=bl[edges]
ring=ndi.binary_dilation(mask,iterations=25)&~ndi.binary_dilation(mask,iterations=4)&glove&~rim&(gray<90)
if ring.sum()>100:
    g=(img[ring].astype(np.float32).mean(0)+1)/(out[mask].mean(0)+1); out[mask]*=np.clip(g,0.6,1.6)*a.brillo
alpha=cv2.GaussianBlur(mask.astype(np.float32),(0,0),1.5)[...,None]; alpha[mask]=1
res=np.clip(img*(1-alpha)+out*alpha,0,255).astype(np.uint8)
h2=cv2.cvtColor(res,cv2.COLOR_BGR2HSV).astype(int)
resto=(h2[...,0]>=8)&(h2[...,0]<=40)&(h2[...,1]>=50)&(h2[...,2]>=45)&(ndi.distance_transform_edt(~panel)<a.dil+25)&~ndi.binary_dilation(tab,iterations=4)
if resto.any(): res=cv2.inpaint(res,ndi.binary_dilation(resto,iterations=3).astype(np.uint8)*255,4,cv2.INPAINT_TELEA)
cv2.imwrite(a.dst,res,[cv2.IMWRITE_JPEG_QUALITY,95])
if a.debug:
    d=img.copy(); d[mask]=(0,0,255); d[clean]=(d[clean]*0.5+np.array([0,120,0])).astype(np.uint8); cv2.imwrite(a.debug,d)
print('ok paneles',ndi.label(panel)[1],'px',int(mask.sum()),'fuentes',len(np.unique(src_id))-1,'inpaint',int(todo.sum()))
