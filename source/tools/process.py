import sys,os
from PIL import Image
D='/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/v16tools/dl/'
R='/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol16/images/raw/'
jobs=[l.split() for l in open(sys.argv[1]) if l.strip()]
for j in jobs:
    src,out=j[0],j[1]; im=Image.open(D+src)
    if im.mode in ('P','LA','RGBA','L','1'):
        bg=Image.new('RGB',im.size,'white'); im2=im.convert('RGBA'); bg.paste(im2,mask=im2.split()[3]); im=bg
    im=im.convert('RGB')
    if len(j)>2:
        box=tuple(int(round(float(v)*s)) for v,s in zip(j[2].split(','),(im.width,im.height,im.width,im.height))); im=im.crop(box)
    if im.width>1400: im=im.resize((1400,round(im.height*1400/im.width)),Image.LANCZOS)
    q=90
    while True:
        im.save(R+out,'JPEG',quality=q,optimize=True,progressive=True)
        if os.path.getsize(R+out)<=340*1024 or q<=50: break
        q-=5
    print(out,im.size,os.path.getsize(R+out)//1024,'KB q',q)
