"""Positions des villes sur les cartes : ajustement d'un polynôme de degré 2 (ou 3) sur des repères relevés, puis extraits de contrôle."""
import numpy as np, cv2, sys
def base(la,lo,d):
    u=(lo-10)/10; v=(la-49)/5
    return [u**i*v**j for i in range(d+1) for j in range(d+1-i)]
def ajuste(R,d=2):
    A=np.array([base(la,lo,d) for la,lo,_,_ in R]); X=np.array([[x,y] for *_,x,y in R],float)
    C,*_=np.linalg.lstsq(A,X,rcond=None); e=A@C-X
    return (lambda la,lo: tuple(np.array(base(la,lo,d))@C)), np.hypot(*e.T)
def planche(im,P,h,sortie,cols=5,ech=1.0):
    """Vignettes centrées sur chaque position prévue, avec une croix et une graduation."""
    v=[]
    for n,(x,y) in P.items():
        x,y=int(round(x)),int(round(y)); c=np.full((2*h,2*h,3),255,np.uint8)
        x0,y0,x1,y1=max(0,x-h),max(0,y-h),min(im.shape[1],x+h),min(im.shape[0],y+h)
        if x1>x0 and y1>y0: c[y0-(y-h):y1-(y-h),x0-(x-h):x1-(x-h)]=im[y0:y1,x0:x1]
        c=cv2.resize(c,None,fx=ech,fy=ech,interpolation=cv2.INTER_AREA if ech<1 else cv2.INTER_CUBIC); H=c.shape[0]//2
        cv2.line(c,(H-14,H),(H+14,H),(0,0,255),1); cv2.line(c,(H,H-14),(H,H+14),(0,0,255),1)
        for k in range(0,2*h,50): cv2.line(c,(int(k*ech),0),(int(k*ech),6 if k%100 else 12),(200,0,0),1); cv2.line(c,(0,int(k*ech)),(6 if k%100 else 12,int(k*ech)),(200,0,0),1)
        cv2.rectangle(c,(0,0),(c.shape[1]-1,c.shape[0]-1),(0,0,0),1); cv2.putText(c,f'{n} {x-h},{y-h}',(16,c.shape[0]-10),0,.6,(0,0,220),2); v.append(c)
    while len(v)%cols: v.append(np.full_like(v[0],255))
    cv2.imwrite(sortie,np.vstack([np.hstack(v[i:i+cols]) for i in range(0,len(v),cols)]),[1,88])
