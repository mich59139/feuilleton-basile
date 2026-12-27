import math,subprocess,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
Z=12; N=2**Z
def px(la,lo): return (lo+180)/360*N,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N
x0,y0=px(45.33,5.53); x1,y1=px(44.72,6.75); X0,Y0,X1,Y1=2110,1465,2124,1481; print('tuiles',X0,Y0,X1,Y1,(X1-X0+1)*(Y1-Y0+1))
os.makedirs('t12',exist_ok=True)
def t(p):
    f=f't12/{p[0]}_{p[1]}.jpg'
    for k in range(4):
        if os.path.exists(f) and os.path.getsize(f)>400: break
        subprocess.run(['curl','-sL','-m','40','-o',f,f'https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=AN-IGNF_GEOGRAPHICALGRIDSYSTEMS.CASSINI&STYLE=normal&FORMAT=image/jpeg&TILEMATRIXSET=PM_0_14&TILEMATRIX={Z}&TILEROW={p[1]}&TILECOL={p[0]}'])
    try: return p,Image.open(f).convert('RGB')
    except Exception: return p,None
P=[(i,j) for j in range(Y0,Y1+1) for i in range(X0,X1+1)]
with ThreadPoolExecutor(8) as E: R=list(E.map(t,P))
W=Image.new('RGB',((X1-X0+1)*256,(Y1-Y0+1)*256),'#fff'); m=0
for (i,j),im in R:
    if im is None: m+=1; continue
    W.paste(im,((i-X0)*256,(j-Y0)*256))
# hors de France, l'image est vide : le papier commun la prolonge
import numpy as np, cv2
a=np.array(W); g=a.astype(int); vide=(np.abs(g-np.array([239,231,222])).max(axis=2)<=5).astype(np.uint8); vide=cv2.morphologyEx(vide,cv2.MORPH_OPEN,np.ones((25,25),np.uint8)); vide=cv2.dilate(vide,np.ones((5,5),np.uint8)); print('vide %',vide.mean()*100, 'coin',a[5,-5])
a[vide>0]=(238,228,207); W=Image.fromarray(a); W.save('dauphine12.jpg',quality=95); print(W.size,'manquantes',m); open('cassini12.txt','w').write(f'{X0} {Y0}')
W.thumbnail((1700,1700)); W.save('/tmp/cartes/dau12_p.jpg',quality=86)
