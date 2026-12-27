"""python3 grille.py carte x0 y0 x1 y1 echelle sortie : extrait avec un quadrillage gradué tous les 100 pixels."""
import cv2, sys
c,x0,y0,x1,y1=sys.argv[1],*map(int,sys.argv[2:6]); e=float(sys.argv[6]); s=sys.argv[7]
im=cv2.imread(c)[y0:y1,x0:x1]; im=cv2.resize(im,None,fx=e,fy=e,interpolation=cv2.INTER_AREA if e<1 else cv2.INTER_CUBIC)
pas=int(sys.argv[8]) if len(sys.argv)>8 else 100
for x in range(-(-x0//pas)*pas,x1,pas):
    X=int((x-x0)*e); cv2.line(im,(X,0),(X,im.shape[0]),(230,120,0) ,1); cv2.putText(im,str(x),(X+2,11),0,.4,(0,0,230),1)
for y in range(-(-y0//pas)*pas,y1,pas):
    Y=int((y-y0)*e); cv2.line(im,(0,Y),(im.shape[1],Y),(230,120,0),1); cv2.putText(im,str(y),(2,Y-2),0,.4,(0,0,230),1)
cv2.imwrite(s,im,[1,86]); print(im.shape)
