import numpy as np, math
V=[];T=[];C=[]
def quad(a,b,c,d,col):
    n=len(V); V.extend([a,b,c,d]); T.extend([[n,n+1,n+2],[n,n+2,n+3]]); C.extend([col,col])
A=(.30,.30,.32); W=(.92,.92,.90); BL=(.15,.30,.75); YE=(.95,.80,.15); G=(.55,.60,.32); G2=(.45,.55,.30); H=(.33,.47,.30)
# renderer coords: X forward is -X, Z lateral (right of car = -Z), Y up
quad((-400,0,6),(60,0,6),(60,0,-2.0),(-400,0,-2.0),A)
quad((-400,0.002,-2.0),(60,0.002,-2.0),(60,0.002,-2.12),(-400,0.002,-2.12),W)
for i,x in enumerate(np.arange(60,-400,-1.0)):
    quad((x-1,0.003,-2.12),(x,0.003,-2.12),(x,0.003,-3.0),(x-1,0.003,-3.0),BL if i%2 else YE)
quad((-400,0,-3.0),(60,0,-3.0),(60,0,-80),(-400,0,-80),G)
quad((-400,0,6),(60,0,6),(60,0,80),(-400,0,80),G2)
xs=np.linspace(-80,-600,60)
for i in range(len(xs)-1):  # hills on the right side, far
    h0=18+9*math.sin(xs[i]/40); h1=18+9*math.sin(xs[i+1]/40)
    quad((xs[i],0,-160),(xs[i+1],0,-160),(xs[i+1],h1,-160),(xs[i],h0,-160),H)
zs=np.linspace(-160,160,40)
for i in range(len(zs)-1):  # hills ahead
    h0=22+8*math.sin(zs[i]/30); h1=22+8*math.sin(zs[i+1]/30)
    quad((-600,0,zs[i]),(-600,0,zs[i+1]),(-600,h1,zs[i+1]),(-600,h0,zs[i]),H)
Va=np.array(V,np.float32);Ta=np.array(T,np.int32);Ca=np.array(C,np.float32)
with open('env_track.bin','wb') as f: np.array([len(Va),len(Ta)],np.int32).tofile(f); Va.tofile(f); Ta.tofile(f); Ca.tofile(f)
print('ok')
