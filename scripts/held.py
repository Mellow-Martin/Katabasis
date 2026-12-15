import numpy as np, json, sys
from PIL import Image
from scipy import ndimage
exec(open('slice.py').read().split("for i,p in enumerate(split('icons-weapons_B.png'")[0])
def held(part, size, colors=24):
    a, m = part; h, w = m.shape; s = size/max(h,w)
    return pixelize(a, m, max(1,round(w*s)), max(1,round(h*s)), colors)
def meta(im, kind):
    al = np.asarray(im)[...,3] > 0; ys, xs = np.nonzero(al); pts = np.stack([xs, ys], 1).astype(float)
    c = pts.mean(0); u = np.linalg.svd(pts - c, full_matrices=False)[2][0]
    proj = (pts - c) @ u; lo, hi = pts[proj.argmin()], pts[proj.argmax()]
    hilt, tip = (lo, hi) if lo[1] > hi[1] else (hi, lo)          # hilt = lower end
    L = np.linalg.norm(tip - hilt); d = (tip - hilt)/L
    f = {'staff':.42, 'sword':.13, 'dagger':.16}[kind]           # where the fist closes, from the butt
    g = hilt + d*L*f
    return {'gx':round(float(g[0]),1), 'gy':round(float(g[1]),1), 'ang':round(float(np.degrees(np.arctan2(d[1], d[0]))),1)}
if __name__ == '__main__':
    M = {}
    kinds = ['sword','sword','staff','sword','staff','sword','staff']
    for i,p in enumerate(split('icons-weapons_B.png',7)):
        k = kinds[i]; im = held(p, 104 if k=='staff' else 60); im.save(f'final/held_w{i}.png', optimize=True); M[f'w{i}'] = meta(im, k)
    json.dump(M, open('wmeta.json','w'), indent=0); print(M)
