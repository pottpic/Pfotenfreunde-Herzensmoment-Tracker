import sys
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]
W,H=1080,1920
F="/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
EM=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
def emoji(ch,size):
    im=Image.new("RGBA",(160,160),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),ch,font=EM,embedded_color=True)
    im=im.crop(im.getbbox()); s=size/im.height
    return im.resize((int(im.width*s),int(size)),Image.LANCZOS)
def line(d,img,y,txt,size,em=None,fill=(255,255,255)):
    f=ImageFont.truetype(F,size); sw=max(4,size//10)
    tw=f.getlength(txt); ew=0
    if em: e=emoji(em,size*1.05); ew=e.width+14
    x=(W-tw-ew)/2
    d.text((x,y),txt,font=f,fill=fill,stroke_width=sw,stroke_fill=(10,10,10))
    if em: img.alpha_composite(e,(int(x+tw+14),int(y+size*0.1)))
def state(n):
    img=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
    y=1215
    line(d,img,y,"Lieber Weihnachtsmann,",64); y+=82
    line(d,img,y,"falls du fragst, wer die Plätzchen",56); y+=72
    line(d,img,y,"vom Tisch geklaut hat …",56); y+=90
    if n>=2: line(d,img,y,"das war die Katze.",76,"😇",(255,225,120)); y+=110
    if n>=3: line(d,img,y,"Wir haben keine Katze.",52,None,(235,235,235))
    img.save(f"{out}/text{n}.png")
for n in (1,2,3): state(n)
