import numpy as np
from PIL import Image
from scipy import ndimage
exec(open('slice.py').read().split("for i,p in enumerate(split('icons-weapons_B.png'")[0])
SRC = "/mnt/user-data/uploads/RPG game/art/generated/"
def load(n):
    a = np.asarray(Image.open(SRC+n).convert('RGB')).astype(np.float32); return a, fg_mask(a.astype(np.uint8)).astype(np.float32)
def cell(a, m, x0,y0,x1,y1):
    sub = m[y0:y1,x0:x1] > 0
    sub = ndimage.binary_opening(sub, iterations=1)
    lab,k = ndimage.label(sub); 
    if not k: return None
    areas = ndimage.sum(sub,lab,range(1,k+1)); keep = np.isin(lab, [i+1 for i,v in enumerate(areas) if v > areas.max()*.02])
    ys,xs = np.nonzero(keep); 
    return a[y0+ys.min():y0+ys.max()+1, x0+xs.min():x0+xs.max()+1], keep[ys.min():ys.max()+1, xs.min():xs.max()+1].astype(np.float32)
def fit(part, maxw, colors, outline=True):
    a,m = part; h,w = m.shape; s = maxw/max(h,w)
    return pixelize(a, m, max(1,round(w*s)), max(1,round(h*s)), colors, outline)
# backgrounds
for src,out in [('rootmaw-lair_A.png','bg_boss_moss'),('chapel-lair_A.png','bg_boss_crypt'),('caldera-lair_A.png','bg_boss_peaks'),('town-inn_B.png','bg_town_inn')]:
    Image.open(SRC+src).convert('RGB').resize((360,360), Image.BOX).quantize(colors=64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB').save(f'final/{out}.png', optimize=True)
# hit fx: 3x3 grid, first two rows
for sheet, names in [('hitfx-1_A.png',['claw','bite','slime','bone','spectral','rock']),('hitfx-2_A.png',['lava','fire','root','sigil','ember','miasma'])]:
    a,m = load(sheet); H,W = m.shape
    for i,n in enumerate(names):
        r,c = divmod(i,3); p = cell(a,m, c*W//3, r*H//3, (c+1)*W//3, (r+1)*H//3)
        fit(p, 56, 24, False).save(f'final/fxh_{n}.png', optimize=True)
# icons-misc 4x4 grid
a,m = load('icons-misc_A.png'); H,W = m.shape
for i,n in enumerate(['icon_pouch','icon_coins','icon_coin','icon_chest']):
    p = cell(a,m, i*W//4, 0, (i+1)*W//4, H//4); fit(p, 40, 24).save(f'final/{n}.png', optimize=True)
# slot silhouettes: drop the grey tile behind each silhouette
for idx,n in [(4,'slot_head'),(5,'slot_chest'),(6,'slot_hands'),(7,'slot_feet'),(8,'slot_ring'),(9,'slot_amulet'),(10,'slot_shield'),(11,'slot_pack')]:
    r,c = divmod(idx,4); a2,m2 = cell(a,m, c*W//4, r*H//4, (c+1)*W//4, (r+1)*H//4)
    h,w = m2.shape; tile = np.median(a2[int(h*.08):int(h*.14), int(w*.3):int(w*.7)].reshape(-1,3),axis=0)
    d = np.abs(a2 - tile).sum(-1); keep = (d > 38) & (m2 > 0)
    # cut the tile's own frame: keep only inner 86%
    inner = np.zeros_like(keep); y0,x0 = int(h*.09), int(w*.09); inner[y0:h-y0, x0:w-x0] = True; keep &= inner
    keep = ndimage.binary_opening(keep, iterations=1); lab,k = ndimage.label(keep); ar = ndimage.sum(keep,lab,range(1,k+1)); keep = np.isin(lab,[j+1 for j,v in enumerate(ar) if v > ar.max()*.05])
    ys,xs = np.nonzero(keep); part = (a2[ys.min():ys.max()+1, xs.min():xs.max()+1], keep[ys.min():ys.max()+1, xs.min():xs.max()+1].astype(np.float32))
    fit(part, 32, 12).save(f'final/{n}.png', optimize=True)
# ui kit: components by position
a,m = load('ui-kit_A.png'); H,W = m.shape
lab,k = ndimage.label(ndimage.binary_opening(m>0, iterations=1)); objs = ndimage.find_objects(lab); ar = ndimage.sum(m>0,lab,range(1,k+1))
big = sorted([(i,o) for i,o in enumerate(objs) if ar[i] > 3000], key=lambda t:(round(t[1][0].start/120), t[1][1].start))
for i,o in big: print(i, o[0].start,o[0].stop,o[1].start,o[1].stop)
np.save('uikit_objs.npy', np.array([[o[0].start,o[0].stop,o[1].start,o[1].stop,i+1] for i,o in big]))
np.save('uikit_lab.npy', lab)
