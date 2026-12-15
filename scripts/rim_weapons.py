# Cut a 3-weapon Rim sheet (magenta ground, diagonal weapons) into held_<id>.png + icon_<id>.png; grips go to art_rim/wmeta_rim.json.
# usage: python scripts/rim_weapons.py <sheet.png> <sword|staff|dagger> <id1> <id2> <id3>
import sys, json, numpy as np
from PIL import Image
src, kind, ids = sys.argv[1], sys.argv[2], sys.argv[3:6]
HELD = {'sword':96, 'staff':108, 'dagger':34}[kind]      # longest side, like held_w7 / held_s4 / held_d4
a = np.asarray(Image.open(src).convert('RGB')).astype(int); r,g,b = a[...,0],a[...,1],a[...,2]
fg = ~(((np.minimum(r,b)-g) > 60) & (abs(r-b) < 120))
# connected shapes on a 1/4-size mask (diagonal weapons overlap column-wise); keep the 3 biggest, left to right
small = np.asarray(Image.fromarray((fg*255).astype(np.uint8)).resize((fg.shape[1]//4, fg.shape[0]//4), Image.BOX)) > 40
H,W = small.shape; lab = np.zeros((H,W), int); comps = []
for y in range(H):
    for x in range(W):
        if small[y,x] and not lab[y,x]:
            n = len(comps)+1; st=[(y,x)]; lab[y,x]=n; cnt=0
            while st:
                cy,cx = st.pop(); cnt+=1
                for dy in (-1,0,1):
                    for dx in (-1,0,1):
                        ny,nx = cy+dy, cx+dx
                        if 0<=ny<H and 0<=nx<W and small[ny,nx] and not lab[ny,nx]: lab[ny,nx]=n; st.append((ny,nx))
            comps.append((n,cnt))
big = sorted(comps, key=lambda c: -c[1])[:3]
boxes = []
for n,_ in big:
    ys,xs = np.nonzero(lab==n); boxes.append((xs.min()*4, ys.min()*4, min(fg.shape[1],(xs.max()+1)*4), min(fg.shape[0],(ys.max()+1)*4), n))
boxes.sort()
full = np.kron(lab, np.ones((4,4),int)); full = np.pad(full, ((0,fg.shape[0]-full.shape[0]),(0,fg.shape[1]-full.shape[1])))
def pix(crop, cm, W, H, colors):
    crop = crop.astype(np.float32); sp=np.clip(np.minimum(crop[...,0],crop[...,2])-crop[...,1],0,None)*.6; crop[...,0]-=sp; crop[...,2]-=sp
    num=np.asarray(Image.fromarray(np.clip(crop*cm[...,None],0,255).astype(np.uint8)).resize((W,H),Image.BOX)).astype(np.float32)
    den=np.asarray(Image.fromarray((cm*255).astype(np.uint8)).resize((W,H),Image.BOX)).astype(np.float32)/255
    c=np.clip(num/np.maximum(den,1e-3)[...,None],0,255); al=den>.45
    q=np.asarray(Image.fromarray(c.astype(np.uint8)).quantize(colors=colors,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')).astype(np.float32)
    p=np.pad(al,1); e=al&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]); q[e]=q[e]*.3+np.array([22,16,12])*.7
    return Image.fromarray(np.dstack([q.astype(np.uint8),(al*255).astype(np.uint8)]),'RGBA')
def meta(im):
    al=np.asarray(im)[...,3]>0; ys,xs=np.nonzero(al); pts=np.stack([xs,ys],1).astype(float); c=pts.mean(0)
    u=np.linalg.svd(pts-c, full_matrices=False)[2][0]; pr=(pts-c)@u; lo,hi=pts[pr.argmin()],pts[pr.argmax()]
    hilt,tip=(lo,hi) if lo[1]>hi[1] else (hi,lo); L=np.linalg.norm(tip-hilt); d=(tip-hilt)/L
    gpt=hilt+d*L*{'staff':.42,'sword':.13,'dagger':.16}[kind]
    return {'gx':round(float(gpt[0]),1),'gy':round(float(gpt[1]),1),'ang':round(float(np.degrees(np.arctan2(d[1],d[0]))),1)}
try: M = json.load(open('art_rim/wmeta_rim.json'))
except Exception: M = {}
for (x0,y0,x1,y1,n),wid in zip(boxes, ids):
    crop=a[y0:y1,x0:x1]; cm=(fg & (full==n))[y0:y1,x0:x1].astype(np.float32); h,w=cm.shape
    s=HELD/max(h,w); held=pix(crop,cm,max(1,round(w*s)),max(1,round(h*s)),24); held=held.crop(held.getbbox())
    held.save(f'art_rim/held_{wid}.png'); M[wid]=meta(held)
    s=44/max(h,w); ic=pix(crop,cm,max(1,round(w*s)),max(1,round(h*s)),32); ic=ic.crop(ic.getbbox())
    icon=Image.new('RGBA',(48,48),(0,0,0,0)); icon.paste(ic,((48-ic.width)//2,(48-ic.height)//2),ic); icon.save(f'art_rim/icon_{wid}.png')
    print(wid, 'held', held.size, M[wid])
json.dump(M, open('art_rim/wmeta_rim.json','w'))
