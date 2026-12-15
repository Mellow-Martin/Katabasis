import numpy as np
from PIL import Image
from scipy import ndimage
SRC = "/mnt/user-data/uploads/RPG game/art/generated/"
OUT = "final/"
def fg_mask(a):
    r,g,b = [a[...,i].astype(int) for i in range(3)]
    return ~(((np.minimum(r,b) - g) > 55) & (np.abs(r-b) < 120))

def despill(a, m):
    # pull leftover magenta out of soft edges and glows
    a = a.copy(); r,g,b = a[...,0],a[...,1],a[...,2]
    spill = np.clip(np.minimum(r,b) - g, 0, None) * m
    a[...,0] = r - spill*.95; a[...,2] = b - spill*.95
    return np.clip(a,0,255)
def pixelize(a, m, W, H, colors, outline=True):
    a = despill(a, m)
    pm = Image.fromarray((a*m[...,None]).astype(np.uint8))
    num = np.asarray(pm.resize((W,H), Image.BOX)).astype(np.float32)
    den = np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((W,H), Image.BOX)).astype(np.float32)/255
    col = np.clip(num/np.maximum(den,1e-3)[...,None],0,255)
    alpha = den > 0.42
    q = np.asarray(Image.fromarray(col.astype(np.uint8)).quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')).astype(np.float32)
    if outline:
        p = np.pad(alpha,1); edge = alpha & ~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
        q[edge] = q[edge]*.45 + np.array([18,16,14])*.55
    return Image.fromarray(np.dstack([q.astype(np.uint8),(alpha*255).astype(np.uint8)]),'RGBA')

def split(name, n):
    a = np.asarray(Image.open(SRC+name).convert('RGB')); m = fg_mask(a)
    m = ndimage.binary_opening(m, iterations=1)
    lab, k = ndimage.label(m)
    areas = ndimage.sum(m, lab, range(1,k+1))
    order = np.argsort(areas)[::-1]
    big = [i+1 for i in order[:n]]
    cents = {b: ndimage.center_of_mass(m, lab, b) for b in big}
    owner = np.zeros(k+1, int)
    for i in range(1,k+1):
        if areas[i-1] < 12: continue
        c = ndimage.center_of_mass(m, lab, i)
        owner[i] = min(big, key=lambda b: (cents[b][1]-c[1])**2 + .3*(cents[b][0]-c[0])**2)
    big.sort(key=lambda b: cents[b][1])
    parts = []
    for b in big:
        mm = owner[lab] == b
        ys, xs = np.nonzero(mm); y0,y1,x0,x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
        parts.append((a[y0:y1,x0:x1].astype(np.float32), mm[y0:y1,x0:x1].astype(np.float32)))
    return parts

def icon(part, size=32, colors=20):
    a, m = part; h, w = m.shape; s = max(h,w)
    # pad to a square so the icon keeps its proportions
    A = np.zeros((s,s,3),np.float32); M = np.zeros((s,s),np.float32)
    oy, ox = (s-h)//2, (s-w)//2; A[oy:oy+h,ox:ox+w] = a; M[oy:oy+h,ox:ox+w] = m
    inner = size-2
    im = pixelize(A, M, inner, inner, colors)
    out = Image.new('RGBA',(size,size)); out.paste(im,(1,1)); return out

for i,p in enumerate(split('icons-weapons_B.png',7)): icon(p, 48, 24).save(f'{OUT}icon_w{i}.png', optimize=True)
names = ['icon_a0','icon_a1','icon_a2','icon_a3','icon_hp','icon_mp']
for nm,p in zip(names, split('icons-armor_A.png',6)): icon(p, 40, 22).save(f'{OUT}{nm}.png', optimize=True)
fxn = [('fx_slash',72),('fx_spark',36),('fx_fireball',56),('fx_burst',70),('fx_ice',46),('fx_ash',58)]
for (nm,tw),p in zip(fxn, split('effects_A.png',6)):
    a,m = p; h,w = m.shape; W = tw; H = max(1,round(h*tw/w))
    pixelize(a,m,W,H,28,outline=False).save(f'{OUT}{nm}.png', optimize=True); print(nm, W, H)

# world map: keep the full painting, downscaled onto a 2.4x grid
mp = Image.open(SRC+'worldmap_B.png').convert('RGB'); print('map src', mp.size)
mp = mp.resize((320, round(320*mp.height/mp.width)), Image.BOX).quantize(colors=72, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')
mp.save(OUT+'map_world.png', optimize=True); print('map', mp.size)
