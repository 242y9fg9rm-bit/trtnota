import sys, json
import numpy as np, cv2
src=sys.argv[1]
im=cv2.imread(src,0); a=(im<128).astype(np.uint8); H,W=a.shape
rs=a[:, int(W*0.30):int(W*0.50)].mean(axis=1)
ys=[y for y in range(H) if rs[y]>0.5]
g=[]
for y in ys:
    if g and y-g[-1][-1]<=4: g[-1].append(y)
    else: g.append([y])
lines=[sum(x)/len(x) for x in g]
staves=[]; i=0
while i+4<len(lines):
    d=[lines[i+k+1]-lines[i+k] for k in range(4)]
    if max(d)-min(d)<6 and max(d)<40: staves.append(lines[i:i+5]); i+=5
    else: i+=1
NAMES='CDEFGAB'
res=[]
for si,st in enumerate(staves):
    sp=(st[4]-st[0])/4
    y0=int(st[0]-5*sp); y1=int(st[4]+4*sp)
    reg=a[y0:y1].copy()
    # skew: estimate local staff line y per column using bottom line tracking
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(sp*0.95),int(sp*0.62)))
    er=cv2.erode(reg,k)
    n,lab,stats,cent=cv2.connectedComponentsWithStats(er)
    heads=[]
    for j in range(1,n):
        x,y,w,h,ar=stats[j]
        if w>sp*1.2 or h>sp*0.9: continue   # beams / clef blobs
        cx,cy=cent[j]; cy+=y0
        # local staff position: find staff lines near this column
        col=a[int(st[0]-sp):int(st[4]+sp), max(0,int(cx)-60):min(W,int(cx)+60)].mean(axis=1)
        # bottom line local y: search near st[4]
        base=int(st[0]-sp)
        def loc(yl):
            lo=int(yl-6)-base; hi=int(yl+7)-base
            seg=col[lo:hi]; return base+lo+int(np.argmax(seg))
        yb=loc(st[4]); yt=loc(st[0]); lsp=(yb-yt)/4
        step=round((yb-cy)/(lsp/2)+0.08)   # 0 = E4 (bottom line)
        idx=2+step  # E=2 in C-based index, octave 4
        name=NAMES[idx%7]+str(4+idx//7)
        heads.append((round(cx),name,round((yb-cy)/(lsp/2),2)))
    heads=[h for h in heads if abs(h[2]+0.08-round(h[2]+0.08))<0.2]
    heads.sort()
    out=[]
    for h in heads:
        if out and h[0]-out[-1][0]<14 and h[1]==out[-1][1]: continue
        out.append(h)
    heads=out
    res.append(heads)
    print(f'--- staff {si+1} (x from {0}..{W})')
    print(' '.join(f'{x}:{nm}' for x,nm,v in heads))
