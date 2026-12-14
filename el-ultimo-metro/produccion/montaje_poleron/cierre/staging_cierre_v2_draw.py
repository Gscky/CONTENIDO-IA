# Staging v2: primer plano. Cabeza/capucha grandes, manos apenas en el borde inferior,
# barra vertical DETRAS del hombro izquierdo (lado derecho del cuadro).
from PIL import Image, ImageDraw
import numpy as np, sys
W,H=1080,1920
BLUE=(95,125,170); GREY=(150,150,150); GRID=(236,236,236)
dx=int(sys.argv[1]); ang=float(sys.argv[2]); out=sys.argv[3]
def S(pts): return [(x+dx,y) for x,y in pts]
def B(b): return (b[0]+dx,b[1],b[2]+dx,b[3])
L=Image.new('L',(W,H),0); d=ImageDraw.Draw(L); w=6
M=Image.new('L',(W,H),0); m=ImageDraw.Draw(M)   # silueta rellena solo para tapar la barra
# capucha exterior
d.ellipse(B((200,120,700,880)),outline=255,width=w); m.ellipse(B((200,120,700,880)),fill=255)
# borde de la capucha justo sobre las cejas
d.arc(B((288,452,612,600)),180,360,fill=255,width=w)
# cara: solo la parte bajo el borde de la capucha
d.arc(B((300,330,600,790)),-4,184,fill=255,width=w)
# caida de la capucha a los hombros
d.line(S([(212,720),(150,985)]),fill=255,width=w); d.line(S([(688,710),(760,965)]),fill=255,width=w)
# pliegue en V bajo el menton
d.line(S([(370,840),(450,915),(530,840)]),fill=255,width=w)
# hombros
d.line(S([(150,985),(-60,1090)]),fill=255,width=w); d.line(S([(760,965),(890,1020)]),fill=255,width=w)
# brazos (exterior e interior) bajando hacia el bolsillo
d.line(S([(890,1020),(915,1450),(850,1920)]),fill=255,width=w)
d.line(S([(795,1110),(805,1500),(745,1850)]),fill=255,width=w)
d.line(S([(-40,1110),(-55,1500),(20,1920)]),fill=255,width=w)
d.line(S([(105,1120),(95,1500),(160,1850)]),fill=255,width=w)
# borde superior del bolsillo canguro, cortado por el borde inferior
d.line(S([(190,1920),(215,1835),(700,1835),(720,1920)]),fill=255,width=w)
# punas/manos asomando en las aberturas del bolsillo, apenas
d.arc(B((150,1830,250,1930)),180,300,fill=255,width=w); d.arc(B((660,1830,760,1930)),240,360,fill=255,width=w)
m.polygon(S([(-60,1090),(150,985),(300,800),(600,800),(760,965),(890,1020),(915,1450),(850,1920),(-200,1920)]),fill=255)
c=(450+dx,int(sys.argv[4]) if len(sys.argv)>4 else 1920)
L=L.rotate(ang,center=c,resample=Image.BICUBIC); M=M.rotate(ang,center=c,resample=Image.BICUBIC)
a=np.array(M); rows=a[950:1150]; rx=np.where(rows.max(axis=0)>128)[0].max()
img=Image.new('RGB',(W,H),'white'); g=ImageDraw.Draw(img)
for x in range(0,W,60): g.line((x,0,x,H),fill=GRID,width=1)
for y in range(0,H,60): g.line((0,y,W,y),fill=GRID,width=1)
P=Image.new('L',(W,H),0); pd=ImageDraw.Draw(P)
px=rx-38
pd.line((px,0,px,H),fill=255,width=6); pd.line((px+70,0,px+70,H),fill=255,width=6)
P=Image.fromarray((np.array(P)*(np.array(M)<128)).astype(np.uint8))
img.paste(Image.new('RGB',(W,H),GREY),(0,0),P)
img.paste(Image.new('RGB',(W,H),BLUE),(0,0),L)
img.save(out); print('pole x',px)
