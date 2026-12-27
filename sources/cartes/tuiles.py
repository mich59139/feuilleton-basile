"""Découpe les cartes en morceaux de 512 pixels, à plusieurs niveaux de réduction (0 : taille réelle, 1 : moitié, 2 : quart...).
Les niveaux 0 et 1 ne sont gardés qu'autour des lieux et des routes. Écrit <site>/cartes/<fond>/<niveau>-<colonne>-<rangée>.webp et complète cartes.json."""
import cv2, numpy as np, json, os, shutil, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
SITE=sys.argv[1]; C=json.load(open('cartes.json')); D=os.path.join(SITE,'cartes'); T=512; PAPIER=(207,228,238)
shutil.rmtree(D,ignore_errors=True); TOT=0; J=[]
def ecrit(p,im,q):
    ok,b=cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q]); open(p,'wb').write(b.tobytes()); return len(b)
def force(im,g):
    """Renforce le trait des vues réduites, trop pâle après réduction : tout ce qui est plus sombre que le papier s'assombrit un peu plus."""
    return cv2.merge([cv2.LUT(im[:,:,c],np.clip(PAPIER[c]*(np.minimum(np.arange(256)/PAPIER[c],1.0))**g+np.maximum(np.arange(256)-PAPIER[c],0),0,255).astype(np.uint8)) for c in range(3)])
def pres(k,x0,y0,x1,y1,pts,r): return any(x0-r<=x<=x1+r and y0-r<=y<=y1+r for x,y in pts)
for k,(W,H,*_) in C['fonds'].items():
    os.makedirs(f'{D}/{k}'); lx=[(x,y) for f,x,y in C['lieux'].values() if f==k]; rt=[(v[i],v[i+1]) for f,v in C['routes'].values() if f==k for i in range(0,len(v),2)]
    nmax=max(2,int(np.ceil(np.log2(max(W,H)/600)))); poids={}; garde={}
    if k=='dauphine':
        coeur=cv2.imread('dauphine.jpg'); large=cv2.imread('dauphine12.jpg'); niv={0:(coeur,1792,4608),1:(cv2.resize(coeur,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),896,2304),2:(large,0,0)}
    else: niv={0:(cv2.imread(f'plat/{k}.png'),0,0)}
    for n in range(nmax+1):
        if n not in niv:
            a=niv[n-1][0]; a=cv2.copyMakeBorder(a,0,a.shape[0]%2,0,a.shape[1]%2,cv2.BORDER_REPLICATE); niv[n]=(cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA),0,0)
        im,ox,oy=niv[n]; w,h=-(-W>>n) if False else int(np.ceil(W/2**n)),int(np.ceil(H/2**n)); g={'europe':(1,1.1,1.3,1.4,1.5,1.6),'france':(1,1.1,1.25,1.35,1.4,1.5),'paris':(1,1,1.25,1.4,1.5,1.6),'varsovie':(1,1,1.15,1.25,1.3,1.4),'boulogne':(1,1,1.1,1.2,1.2,1.2)}.get(k,(1,)*9)[n]
        v=force(im,g) if g!=1 else im; garde[n]=[]; poids[n]=0
        for y in range(-(-h//T)):
            for x in range(-(-w//T)):
                s=2**n; b=(x*T*s,y*T*s,min(W,(x+1)*T*s),min(H,(y+1)*T*s))
                if n==0 and not pres(k,*b,lx,380): continue
                if n==1 and not pres(k,*b,lx+rt,620): continue
                x0,y0=x*T-ox,y*T-oy
                if k=='dauphine' and n<2 and not (x0>=0 and y0>=0 and x0+T<=im.shape[1] and y0+T<=im.shape[0]): continue
                t=v[max(0,y0):y0+T,max(0,x0):x0+T]
                if t.shape[:2]!=(T,T): t=cv2.copyMakeBorder(t,0,T-t.shape[0],0,T-t.shape[1],cv2.BORDER_CONSTANT,value=PAPIER)
                p=ecrit(f'{D}/{k}/{n}-{x}-{y}.webp',t,(66 if k!='dauphine' else 62) if n<3 else 74); poids[n]+=p; garde[n].append(f'{x}-{y}')
        TOT+=poids[n]
    C['fonds'][k]=[W,H,nmax,[garde[0],garde[1]]]; print(k,W,H,'niveaux',nmax,{n:(len(garde[n]),round(poids[n]/1024)) for n in garde})
json.dump(C,open('cartes.json','w'),separators=(',',':')); print('total Mo',round(TOT/1048576,1),'fichiers',sum(len(f) for *_,f in os.walk(D)))
