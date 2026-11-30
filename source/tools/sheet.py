import sys,os
from PIL import Image,ImageDraw
D,out=sys.argv[1],sys.argv[2]; files=sys.argv[3:]
W=420;H=420;cols=3;rows=(len(files)+cols-1)//cols
S=Image.new('RGB',(W*cols,(H+20)*rows),'white');d=ImageDraw.Draw(S)
for i,f in enumerate(files):
    im=Image.open(os.path.join(D,f)).convert('RGB');im.thumbnail((W-10,H-10))
    x,y=(i%cols)*W,(i//cols)*(H+20);S.paste(im,(x+5,y+5));d.text((x+5,y+H+2),f,fill='black')
S.save(out,quality=85)
