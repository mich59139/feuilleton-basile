import math,subprocess,io,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
Z=14; N=2**Z
def px(la,lo): return (lo+180)/360*N*256,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N*256
x0,y0=px(45.235,5.605); x1,y1=px(44.868,5.985); X0,Y0,X1,Y1=int(x0//256),int(y0//256),int(x1//256),int(y1//256); print('tuiles',X0,Y0,X1,Y1,(X1-X0+1)*(Y1-Y0+1))
os.makedirs('t',exist_ok=True)
def t(p):
    f=f't/{p[0]}_{p[1]}.jpg'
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
W.save('dauphine.jpg',quality=95); print(W.size,'manquantes',m); open('cassini.txt','w').write(f'{X0} {Y0}')
a=W.copy(); a.thumbnail((1400,1700)); a.save('/tmp/cartes/dau_p.jpg',quality=86)
