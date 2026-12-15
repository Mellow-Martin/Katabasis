import json
exec(open('held.py').read().split("if __name__ == '__main__':")[0])
M = json.load(open('wmeta.json'))
for i,p in enumerate(split('icons-weapons_B.png',7)):
    if i in (0,1,3,5):
        im = held(p, 84); im.save(f'final/held_w{i}.png', optimize=True); M[f'w{i}'] = meta(im,'sword')
p = split('weapons-extra_A.png',3)[2]; im = held(p, 96); im.save('final/held_w7.png', optimize=True); M['w7'] = meta(im,'sword')
json.dump(M, open('wmeta.json','w')); print({k:M[k] for k in ['w0','w1','w3','w5','w7']})
