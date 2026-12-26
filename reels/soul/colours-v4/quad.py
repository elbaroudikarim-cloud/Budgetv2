import cv2,numpy as np,subprocess
c=cv2.VideoCapture('src/jan15.mp4'); F=[]
while 1:
    ok,f=c.read()
    if not ok: break
    F.append(f)
d=[np.abs(F[i].astype(int)-F[i-1]).mean() for i in range(120,140)]; s=120+int(np.argmax(d)); print('coupe',s)
bg=F[s].astype(np.float32)
# masque des lettres : ce qui change et reste fixe entre l'image nette (texte plein) et la première
ref=np.median(np.stack(F[150:158]),0); D=np.abs(ref-bg).max(2)
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)); m=sum(cv2.morphologyEx(cv2.cvtColor(F[i],cv2.COLOR_BGR2GRAY),cv2.MORPH_TOPHAT,k).astype(np.float32) for i in range(174,180))/6
Z=np.zeros((640,360),bool); Z[262:364,34:324]=True
G=((m>18)|((D>14)&(np.arange(640)[:,None]<338)))&Z
wide=cv2.dilate(G.astype(np.uint8),np.ones((9,9),np.uint8)); tight=cv2.dilate((m>18).astype(np.uint8)*Z,np.ones((3,3),np.uint8))
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 360x640 -r 24 -i - -c:v libx264 -crf 8 src/quad.mp4'.split(),stdin=subprocess.PIPE)
O=[]
w=cv2.GaussianBlur((wide*(np.arange(640)[:,None]<345)).astype(np.float32),(0,0),2)[...,None]; bg0=bg; bg=bg*(1-w)+cv2.GaussianBlur(cv2.medianBlur(bg.astype(np.uint8),21),(0,0),3).astype(np.float32)*w
for i in range(s,s+34):
    f=F[i].astype(np.float32)
    # le quad et son pilote : zone sombre ou bleue mobile
    mv=((bg.mean(2)-f.mean(2))>45).astype(np.uint8); mv[:300]=0; mv=cv2.morphologyEx(mv,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); mv=cv2.dilate(mv,np.ones((13,13),np.uint8))
    a=cv2.GaussianBlur((wide*(1-mv)).astype(np.float32),(0,0),1.6)[...,None]
    g=f*(1-a)+bg*a
    t=(tight*mv).astype(np.uint8)
    if t.any(): g=cv2.inpaint(np.clip(g,0,255).astype(np.uint8),t,2,cv2.INPAINT_NS).astype(np.float32)
    g=np.clip(g,0,255).astype(np.uint8); O.append(g); p.stdin.write(g.tobytes())
p.stdin.close();p.wait()
cv2.imwrite('/tmp/look/qq.png',np.hstack([O[j] for j in (0,8,16,24,30,33)]))
