import sys, numpy as np
from PIL import Image
SRC = "/mnt/user-data/uploads/RPG game/art/generated/"
OUT = "/tmp/claude-0/-home-claude/d047a727-6548-5ee5-a2dc-6c8c885c0515/scratchpad/final/"

def fg_mask(a):
    r,g,b = a[...,0].astype(int), a[...,1].astype(int), a[...,2].astype(int)
    magenta = (np.minimum(r,b) - g)          # high for magenta / pink fringe
    return ~((magenta > 70) & (np.abs(r-b) < 110))

def bbox(m, pad=4):
    ys, xs = np.nonzero(m)
    return max(xs.min()-pad,0), max(ys.min()-pad,0), xs.max()+pad+1, ys.max()+pad+1

def sprite(name, out, scale, colors=28):
    im = Image.open(SRC+name+'.png').convert('RGB'); a = np.asarray(im)
    m = fg_mask(a)
    # keep the largest blobs only: drop stray specks
    x0,y0,x1,y1 = bbox(m)
    a = a[y0:y1, x0:x1].astype(np.float32); m = m[y0:y1, x0:x1].astype(np.float32)
    h, w = m.shape; W, H = max(1,round(w*scale)), max(1,round(h*scale))
    pm = Image.fromarray((a*m[...,None]).astype(np.uint8))
    num = np.asarray(pm.resize((W,H), Image.BOX)).astype(np.float32)
    den = np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((W,H), Image.BOX)).astype(np.float32)/255
    col = np.clip(num/np.maximum(den,1e-3)[...,None], 0, 255)
    alpha = den > 0.5
    rgb = Image.fromarray(col.astype(np.uint8))
    q = rgb.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')
    q = np.asarray(q).astype(np.float32)
    # crisp ink outline: opaque pixels touching transparency get darkened
    pad = np.pad(alpha, 1)
    edge = alpha & ~(pad[:-2,1:-1] & pad[2:,1:-1] & pad[1:-1,:-2] & pad[1:-1,2:])
    q[edge] = q[edge]*0.45 + np.array([18,16,14])*0.55
    rgba = np.dstack([q.astype(np.uint8), (alpha*255).astype(np.uint8)])
    Image.fromarray(rgba, 'RGBA').save(OUT+out+'.png', optimize=True)
    print(out, W, H, 'src h', h)
    return h

def bg(name, out, colors=64):
    im = Image.open(SRC+name+'.png').convert('RGB').resize((360,360), Image.BOX)
    im = im.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')
    im.save(OUT+out+'.png', optimize=True); print(out, im.size)

# heroes share one scale so they read as the same race of people
hw = fg_mask(np.asarray(Image.open(SRC+'warrior_B.png').convert('RGB')))
x0,y0,x1,y1 = bbox(hw); hscale = 128/(y1-y0)
for n,o in [('warrior_B','hero_warrior'),('mage_B','hero_mage'),('rogue_B','hero_rogue')]: sprite(n,o,hscale)
def by_h(n, target):
    m = fg_mask(np.asarray(Image.open(SRC+n+'.png').convert('RGB'))); x0,y0,x1,y1 = bbox(m); return target/(y1-y0)
for n,o,t in [('bog-slime_A','enemy_bog-slime_1',64),('bog-slime_B','enemy_bog-slime_2',64),
              ('thornwolf_A','enemy_thornwolf_1',76),('thornwolf_B','enemy_thornwolf_2',80),
              ('mossling_A','enemy_mossling',108),('rootmaw_A','boss_rootmaw',170)]:
    sprite(n,o,by_h(n,t), colors=32 if 'boss' in o else 28)
bg('mosswood-bg_B','bg_mosswood'); bg('town-bg_B','bg_town')
