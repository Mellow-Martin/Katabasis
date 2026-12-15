import numpy as np, json
from PIL import Image
from skimage.feature import match_template
SRC="/mnt/user-data/uploads/RPG game/art/generated/"
pairs={'bg_boss_moss':'tall_boss_moss','bg_boss_crypt':'tall_boss_crypt','bg_boss_peaks':'tall_boss_peaks','bg_town_inn':'tall_town_inn','bg_mosswood':'tall_mosswood','bg_crypt':'tall_crypt','bg_peaks':'tall_peaks'}
TOFF={}
for sq,tl in pairs.items():
    S=np.asarray(Image.open(f'final/{sq}.png').convert('L')).astype(float)
    T0=Image.open(SRC+tl+'.png').convert('RGB'); tw,th=T0.size
    best=None
    for wq in range(300,361,4):   # width the square occupies in a 360-wide version of the tall image... search via scaling the tall image instead
        pass
    # scale tall so it is 360/f wide, match the 360 square at full res (coarse at half res)
    for f in np.arange(0.80,1.0001,0.01):
        W2=round(360/f); H2=round(th*W2/tw)
        Tg=np.asarray(T0.resize((W2//2,H2//2),Image.BOX).convert('L')).astype(float)
        Sg=np.asarray(Image.fromarray(S.astype(np.uint8)).resize((180,180),Image.BOX)).astype(float)
        if Tg.shape[1]<180: continue
        r=match_template(Tg,Sg); i=np.unravel_index(r.argmax(),r.shape); v=r[i]
        if best is None or v>best[0]: best=(v,f,i)
    v,f,(y,x)=best
    W2=round(360/f); H2=round(th*W2/tw)
    T=T0.resize((W2,H2),Image.BOX)
    Tg=np.asarray(T.convert('L')).astype(float); r=match_template(Tg[max(0,2*y-6):2*y+366, max(0,2*x-6):2*x+366],S); j=np.unravel_index(r.argmax(),r.shape)
    yy=max(0,2*y-6)+j[0]; xx=max(0,2*x-6)+j[1]
    out=T.crop((xx,0,xx+360,H2)).quantize(colors=64,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
    out.save(f'final/t{sq}.png',optimize=True); TOFF['t'+sq]=int(yy)
    print(sq, 'score %.3f'%v, 'f %.2f'%f, 'x',xx,'y',yy,'size',out.size, 'fine %.3f'%r.max())
json.dump(TOFF,open('toff.json','w'))
