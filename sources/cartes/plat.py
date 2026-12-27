"""Redresse chaque carte sur son cadre et ramène son papier au même ton crème. Écrit plat/<fond>.png et plat/transfo.json (source vers carte redressée)."""
import cv2, numpy as np, json, sys
TON=np.array([207,228,238],np.float32)   # bleu, vert, rouge du papier commun
COINS={'europe':('teutschland.jpg',[(107,200),(9801,196),(9721,7490),(192,7540)]),
 'france':('france.jpg',[(676,598),(6645,616),(6609,6770),(699,6770)]),
 'boulogne':('boulogne.jpg',[(528,360),(6067,370),(6031,3701),(489,3712)]),
 'varsovie':('varsovie.jpg',[(362,388),(5615,400),(5618,3966),(356,3973)]),
 'paris':('paris.jpg',[(560,490),(7172,490),(7172,5099),(560,5099)])}
def papier(im,force,ferme=11,flou=9,r=16):
    """Fond de papier estimé loin du trait, puis ramené au ton commun."""
    p=cv2.resize(im,None,fx=1/r,fy=1/r,interpolation=cv2.INTER_AREA)
    # le papier : parmi les pixels clairs de chaque voisinage
    f=cv2.morphologyEx(p,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(ferme,ferme))); f=cv2.medianBlur(f,5); f=cv2.GaussianBlur(f,(0,0),flou).astype(np.float32)
    m=np.median(f.reshape(-1,3),axis=0); f=m*(f/m)**force
    g=(TON/f); g=cv2.resize(g,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_LINEAR)
    out=np.empty_like(im)
    for y in range(0,im.shape[0],512): out[y:y+512]=np.clip(im[y:y+512].astype(np.float32)*g[y:y+512],0,255).astype(np.uint8)
    return out
T={}
for k in (sys.argv[1:] or COINS):
    f,c=COINS[k]; im=cv2.imread(f); c=np.array(c,np.float32)
    w=round((np.linalg.norm(c[1]-c[0])+np.linalg.norm(c[2]-c[3]))/2); h=round((np.linalg.norm(c[3]-c[0])+np.linalg.norm(c[2]-c[1]))/2)
    M=cv2.getPerspectiveTransform(c,np.array([(0,0),(w,0),(w,h),(0,h)],np.float32)); im=cv2.warpPerspective(im,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    im=papier(im,{'europe':.75,'france':.8,'boulogne':.9,'varsovie':.8,'paris':.85}[k])
    g=cv2.cvtColor(im[::4,::4],cv2.COLOR_BGR2GRAY); b=np.bincount(g.ravel(),minlength=256); m=int(np.argmax(np.convolve(b,np.ones(5),'same')[150:])+150); s=np.median(im[::4,::4][(g>m-4)&(g<m+4)],axis=0)
    im=cv2.merge([cv2.LUT(im[:,:,c],np.clip(np.arange(256)*TON[c]/s[c],0,255).astype(np.uint8)) for c in range(3)])   # le papier, exactement au ton commun
    cv2.imwrite(f'plat/{k}.png',im,[cv2.IMWRITE_PNG_COMPRESSION,1]); print(k,w,h)
    try: T=json.load(open('plat/transfo.json'))
    except FileNotFoundError: T={}
    T[k]=dict(m=M.tolist(),l=w,h=h); json.dump(T,open('plat/transfo.json','w'))
