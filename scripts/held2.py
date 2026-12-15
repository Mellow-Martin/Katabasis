import json
exec(open('held.py').read().split("if __name__ == '__main__':")[0])
M = json.load(open('wmeta.json'))
for i,p in enumerate(split('weapons-daggers_A.png',5)):
    icon(p, 48, 24).save(f'final/icon_d{i}.png', optimize=True)
    im = held(p, 34); im.save(f'final/held_d{i}.png', optimize=True); M[f'd{i}'] = meta(im,'dagger')
for (i,p),(id,k,sz) in zip(enumerate(split('weapons-extra_A.png',3)), [('s0','staff',104),('s4','staff',108),('w7','sword',66)]):
    icon(p, 48, 24).save(f'final/icon_{id}.png', optimize=True)
    im = held(p, sz); im.save(f'final/held_{id}.png', optimize=True); M[id] = meta(im,k)
json.dump(M, open('wmeta.json','w')); print({k:M[k] for k in M if k[0] in 'ds' or k=='w7'})
from PIL import Image
fs=[f'final/icon_d{i}.png' for i in range(5)]+['final/icon_s0.png','final/icon_s4.png','final/icon_w7.png']+[f'final/held_d{i}.png' for i in range(5)]+['final/held_s0.png','final/held_s4.png','final/held_w7.png']
c=Image.new('RGBA',(16*112,240),(80,80,80,255)); x=0
for f in fs:
    im=Image.open(f); im=im.resize((im.width*2,im.height*2),Image.NEAREST); c.alpha_composite(im,(x,0)); x+=im.width+8
c.save('wcheck.png')
