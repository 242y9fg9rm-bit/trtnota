import sys, numpy as np
from PIL import Image
# kayan bantlarda dizek satırlarını bul, her dizek için tam genişlikte şerit kes
for n in sys.argv[1:]:
    im=Image.open(f'full_{n}-1.png').convert('L'); a=np.array(im)<128; H,W=a.shape
    found={}
    for x0 in (0.2,0.35,0.5,0.65):
        rs=a[:, int(W*x0):int(W*(x0+0.15))].mean(axis=1)
        ys=[y for y in range(H) if rs[y]>0.6]; g=[]
        for y in ys:
            if g and y-g[-1][-1]<=4: g[-1].append(y)
            else: g.append([y])
        L=[sum(x)/len(x) for x in g]; i=0
        while i+4<len(L):
            d=[L[i+k+1]-L[i+k] for k in range(4)]
            if max(d)-min(d)<6 and 15<max(d)<40:
                t=L[i]; key=[k for k in found if abs(k-t)<60]
                if not key: found[t]=1
                i+=5
            else: i+=1
    tops=sorted(found)
    print(n, len(tops), [round(t) for t in tops])
    for i,t in enumerate(tops):
        c=im.crop((180,max(0,int(t)-115),W-60,min(H,int(t)+205)))
        c=c.resize((1800,int(c.height*1800/c.width)),Image.LANCZOS); c.save(f's{n}_{i+1}.png')
