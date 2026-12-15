import numpy as np, base64, io, sys
from PIL import Image
src=sys.argv[3]
a=np.asarray(Image.open(src).convert('RGB')).astype(int)
r,g,b=a[...,0],a[...,1],a[...,2]
mag=np.minimum(r,b)-g
fg=~((mag>60)&(abs(r-b)<120))
keep=fg; n=0
ys,xs=np.nonzero(keep); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
print('src bbox',x1-x0,y1-y0,'blobs',n)
c=a[y0:y1,x0:x1].astype(np.float32); m=keep[y0:y1,x0:x1].astype(np.float32)
# despill: pull magenta tint out of edge colours
cr,cg,cb=c[...,0],c[...,1],c[...,2]; sp=np.clip(np.minimum(cr,cb)-cg,0,None)*.6; c[...,0]-=sp; c[...,2]-=sp
h,w=m.shape; s=float(sys.argv[1])/max(h,w); W,H=round(w*s),round(h*s)
num=np.asarray(Image.fromarray(np.clip(c*m[...,None],0,255).astype(np.uint8)).resize((W,H),Image.BOX)).astype(np.float32)
den=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((W,H),Image.BOX)).astype(np.float32)/255
col=np.clip(num/np.maximum(den,1e-3)[...,None],0,255); al=den>.5
from PIL import ImageEnhance as E
im=Image.fromarray(col.astype(np.uint8)); im=E.Contrast(im).enhance(1.25); im=E.Color(im).enhance(1.3); im=E.Brightness(im).enhance(1.08)
q=np.asarray(im.quantize(colors=int(sys.argv[4]),method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')).astype(np.float32)
p=np.pad(al,1); e=al&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
q[e]=q[e]*.18+np.array([24,17,13])*.82
out=Image.fromarray(np.dstack([q.astype(np.uint8),(al*255).astype(np.uint8)]),'RGBA')
bb=out.getbbox(); out=out.crop(bb); print('out',out.size,len(out.getcolors(999)))
out.save(sys.argv[2],optimize=True)
buf=io.BytesIO(); out.save(buf,'PNG',optimize=True); 
