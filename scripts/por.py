from PIL import Image, ImageDraw
import json,sys
CROP = json.loads(open('crop.json').read())
def crop(k,c):
  im=Image.open(f'final/{k}.png').convert('RGBA'); W,H=im.size
  sz=W*c[2]; sx=W*c[0]-sz/2; sy=H*c[1]-sz/2; sc=68/sz
  bg=Image.new('RGBA',(72,72),(60,55,50,255))
  big=im.resize((max(1,round(W*sc)),max(1,round(H*sc))),Image.NEAREST)
  bg.alpha_composite(big,(round(2-sx*sc),round(4-sy*sc))) if True else None
  bg=bg.resize((144,144),Image.NEAREST)
  m=Image.new('L',(144,144),0); ImageDraw.Draw(m).ellipse((0,0,143,143),fill=255)
  out=Image.new('RGBA',(144,144),(255,255,255,255)); out.paste(bg,(0,0),m)
  d=ImageDraw.Draw(out); d.line((72,0,72,144),fill=(255,0,0,90)); d.line((0,72,144,72),fill=(255,0,0,90))
  return out
ks=list(CROP)
sheet=Image.new('RGB',(150*6,170*3),'white'); d=ImageDraw.Draw(sheet)
for i,k in enumerate(ks):
  x=(i%6)*150; y=(i//6)*170
  sheet.paste(crop(k,CROP[k]).convert('RGB'),(x,y)); d.text((x,y+148),k[:22],fill='black')
sheet.save('por_sheet.png')
