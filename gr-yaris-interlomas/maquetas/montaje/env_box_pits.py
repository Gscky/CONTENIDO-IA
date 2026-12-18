import numpy as np, math
V=[];T=[];C=[]
def R(p): gx,gy,gz=p; return [-gy,gz,-gx]
def quad(a,b,c,d,col):
    n=len(V); V.extend([R(a),R(b),R(c),R(d)]); T.extend([[n,n+1,n+2],[n,n+2,n+3]]); C.extend([col,col])
def box(x0,x1,y0,y1,z0,z1,col):
    quad((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1),col); quad((x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1),col)
    quad((x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1),col); quad((x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1),col)
    quad((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1),col); quad((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),col)
COL=dict(floor=(.60,.60,.58),walls=(.80,.80,.78),ceil=(.70,.70,.70),front=(.40,.46,.56),jamb=(.30,.35,.44),
         asph=(.28,.28,.30),grass1=(.46,.64,.34),pitwall=(.74,.70,.62),cap=(.84,.80,.72),grass2=(.52,.70,.40),hill=(.33,.50,.30),hill2=(.42,.58,.36))
GW,GD,GH,DX0,DX1,DH,TH=7,11,4.2,2.6,6.4,3.3,0.25
PIT=10.0; GRS=3.0; WH=1.2
def build(fn):
    V.clear();T.clear();C.clear()
    quad((0,0,0),(GW,0,0),(GW,GD,0),(0,GD,0),COL['floor'])
    quad((0,0,0),(0,GD,0),(0,GD,GH),(0,0,GH),COL['walls']); quad((GW,0,0),(GW,GD,0),(GW,GD,GH),(GW,0,GH),COL['walls'])
    quad((0,0,0),(GW,0,0),(GW,0,GH),(0,0,GH),COL['walls']); quad((0,0,GH),(GW,0,GH),(GW,GD,GH),(0,GD,GH),COL['ceil'])
    # muro frontal del box (cara interior) alrededor del porton
    quad((0,GD,0),(DX0,GD,0),(DX0,GD,GH),(0,GD,GH),COL['front']); quad((DX1,GD,0),(GW,GD,0),(GW,GD,GH),(DX1,GD,GH),COL['front'])
    quad((DX0,GD,DH),(DX1,GD,DH),(DX1,GD,GH),(DX0,GD,GH),COL['front'])
    # espesor del vano (jambas y dintel)
    quad((DX0,GD,0),(DX0,GD+TH,0),(DX0,GD+TH,DH),(DX0,GD,DH),COL['jamb']); quad((DX1,GD,0),(DX1,GD+TH,0),(DX1,GD+TH,DH),(DX1,GD,DH),COL['jamb'])
    quad((DX0,GD,DH),(DX1,GD,DH),(DX1,GD+TH,DH),(DX0,GD+TH,DH),COL['jamb'])
    quad((DX0,GD,0),(DX1,GD,0),(DX1,GD+TH,0),(DX0,GD+TH,0),COL['floor'])
    y0=GD+TH
    quad((-80,y0,0),(90,y0,0),(90,GD+PIT,0),(-80,GD+PIT,0),COL['asph'])
    quad((-80,GD+PIT,0),(90,GD+PIT,0),(90,GD+PIT+GRS,0),(-80,GD+PIT+GRS,0),COL['grass1'])
    yw=GD+PIT+GRS; box(-80,90,yw,yw+0.30,0,WH,COL['pitwall']); quad((-80,yw,WH),(90,yw,WH),(90,yw+0.3,WH),(-80,yw+0.3,WH),COL['cap'])
    quad((-400,yw+0.3,0),(400,yw+0.3,0),(400,600,0),(-400,600,0),COL['grass2'])
    # cerros a ~600 m, perfil ondulado de 20 a 45 m
    xs=np.linspace(-1500,1500,121)
    for i in range(len(xs)-1):
        h0=28+12*math.sin(xs[i]/170)+6*math.sin(xs[i]/53); h1=28+12*math.sin(xs[i+1]/170)+6*math.sin(xs[i+1]/53)
        quad((xs[i],600,0),(xs[i+1],600,0),(xs[i+1],600,h1),(xs[i],600,h0),COL['hill'] if i%2 else COL['hill2'])
    Va=np.array(V,np.float32);Ta=np.array(T,np.int32);Ca=np.array(C,np.float32)
    with open(fn,'wb') as f: np.array([len(Va),len(Ta)],np.int32).tofile(f); Va.tofile(f); Ta.tofile(f); Ca.tofile(f)
if __name__=='__main__': build('env_box.bin'); print('ok',len(T))
