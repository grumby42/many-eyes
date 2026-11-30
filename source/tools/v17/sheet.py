import sys
from PIL import Image
# usage: sheet.py out.jpg img1 img2 ... (fits each into 600x600 cells, 3 per row)
out=sys.argv[1]; fs=sys.argv[2:]; C=600; cols=min(3,len(fs)); rows=(len(fs)+cols-1)//cols
S=Image.new('RGB',(cols*C,rows*C),'white')
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); im.thumbnail((C-10,C-10)); S.paste(im,((i%cols)*C+5,(i//cols)*C+5))
S.save(out,quality=85)
