import numpy as np
from PIL import Image
exec(open('clean.py').read().split('# heroes share one scale')[0])
hw = fg_mask(np.asarray(Image.open(SRC+'warrior_B.png').convert('RGB')))
x0,y0,x1,y1 = bbox(hw); hscale = 128/(y1-y0)
def spr_arr(a, m, out, scale, colors=28):
    h, w = m.shape; W, H = max(1,round(w*scale)), max(1,round(h*scale))
    pm = Image.fromarray((a*m[...,None]).astype(np.uint8))
    num = np.asarray(pm.resize((W,H), Image.BOX)).astype(np.float32)
    den = np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((W,H), Image.BOX)).astype(np.float32)/255
    col = np.clip(num/np.maximum(den,1e-3)[...,None], 0, 255); alpha = den > 0.5
    q = np.asarray(Image.fromarray(col.astype(np.uint8)).quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')).astype(np.float32)
    pad = np.pad(alpha, 1); edge = alpha & ~(pad[:-2,1:-1] & pad[2:,1:-1] & pad[1:-1,:-2] & pad[1:-1,2:])
    q[edge] = q[edge]*0.45 + np.array([18,16,14])*0.55
    Image.fromarray(np.dstack([q.astype(np.uint8), (alpha*255).astype(np.uint8)]), 'RGBA').save(OUT+out+'.png', optimize=True); print(out, W, H)
for cls in ['warrior','mage','rogue']:
    base = np.asarray(Image.open(SRC+cls+'_B.png').convert('RGB')); bx0,by0,bx1,by1 = bbox(fg_mask(base))
    ref = None
    for arm in ['none','a0','a1','a2','a3']:
        im = Image.open(SRC+f'gear_{cls}-{arm}.png').convert('RGB')
        if im.size != (848,1264):
            # re-frame to match the class's other outfits (align figure box)
            r = fg_mask(np.asarray(Image.open(SRC+f'gear_{cls}-none.png').convert('RGB'))); rx0,ry0,rx1,ry1 = bbox(r,0)
            g = fg_mask(np.asarray(im)); gx0,gy0,gx1,gy1 = bbox(g,0); s = (ry1-ry0)/(gy1-gy0)
            big = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
            canvas = Image.new('RGB',(848,1264),(255,0,255)); canvas.paste(big,(round(rx0-gx0*s), round(ry0-gy0*s))); im = canvas
        a = np.asarray(im).astype(np.float32); m = fg_mask(a.astype(np.uint8)).astype(np.float32)
        spr_arr(a[by0:by1,bx0:bx1], m[by0:by1,bx0:bx1], f'hero_{cls}_{arm}', hscale)
