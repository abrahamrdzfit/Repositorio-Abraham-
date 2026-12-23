# Separa cada historia en capas con transparencia (s1a/s2a/s3a.png) y mide las palabras (capas.js)
import numpy as np, json
from PIL import Image
from numpy.lib.stride_tricks import sliding_window_view as W
bands={1:dict(h1=(620,762),h2=(764,900),b1=(1035,1110)),
       2:dict(h1=(620,745),h2=(764,880),b1=(950,1012),b2=(1014,1080),b3=(1110,1172),b4=(1174,1235)),
       3:dict(h1=(765,885),h2=(898,1015),b1=(1070,1132),b2=(1134,1195))}
out={}
for n in bands:
    im=np.array(Image.open(f's{n}.png').convert('RGB')).astype(float); bg=im[5,5]
    d=np.abs(im-bg).sum(2); solid=d>9
    r=4; p=np.pad(d,r); H,X=d.shape
    best=np.zeros_like(d); fg=im.copy()
    near=np.zeros_like(solid); bgp=np.pad(~solid,2)
    for dy in range(-2,3):
        for dx in range(-2,3): near|=bgp[2+dy:2+dy+H,2+dx:2+dx+X]
    pi=np.pad(im,((r,r),(r,r),(0,0)),'edge')
    for dy in range(-r+1,r):
        for dx in range(-r+1,r):
            q=p[r+dy:r+dy+H,r+dx:r+dx+X]; m=q>best
            best[m]=q[m]; fg[m]=pi[r+dy:r+dy+H,r+dx:r+dx+X][m]
    v=fg-bg; a=np.clip(((im-bg)*v).sum(2)/np.maximum((v*v).sum(2),1),0,1)
    edge=near&solid; A=np.where(solid,1.,0.); A[edge]=a[edge]
    C=im.copy(); C[edge]=fg[edge]
    rgba=np.dstack([C,A*255]).round().astype('uint8')
    Image.fromarray(rgba).save(f's{n}a.png')
    comp=C*A[...,None]+bg*(1-A[...,None]); print(n,bg,'err max/mean',np.abs(comp-im).max(),np.abs(comp-im).mean())
    o={}
    for k,(y0,y1) in bands[n].items():
        c=np.where(solid[y0:y1].any(0))[0]; gap=22 if k[0]=='h' else 999
        cuts=np.where(np.diff(c)>gap)[0]; s=[c[0],*c[cuts+1]]; e=[*c[cuts],c[-1]]
        o[k]=[[int(x)-2,y0,int(z-x)+5,y1-y0] for x,z in zip(s,e)]
    out[n]=o
    ys=np.where(solid.any(1))[0]; print([ (int(a[0]),int(a[-1])) for a in np.split(ys,np.where(np.diff(ys)>1)[0]+1)])
open('capas.js','w').write('window.CAPAS='+json.dumps(out)); print(json.dumps(out))
