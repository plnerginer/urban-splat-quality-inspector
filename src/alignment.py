"""Align paired mesh/splat screenshots using SIFT and RANSAC."""
import cv2,numpy as np
import argparse,json
from pathlib import Path
def align(root,i,out):
    a,b=[cv2.imread(str(root/k/f'{i}.png')) for k in ('mesh','splat')]
    a,b=[cv2.resize(x,None,fx=1000/max(x.shape[:2]),fy=1000/max(x.shape[:2]),interpolation=cv2.INTER_AREA) for x in (a,b)]
    sift=cv2.SIFT_create(nfeatures=3500)
    ka,da=sift.detectAndCompute(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),None)
    kb,db=sift.detectAndCompute(cv2.cvtColor(b,cv2.COLOR_BGR2GRAY),None)
    matches=[m for m,n in cv2.BFMatcher().knnMatch(da,db,k=2) if m.distance<.72*n.distance]
    p=np.float32([ka[m.queryIdx].pt for m in matches]);q=np.float32([kb[m.trainIdx].pt for m in matches])
    M,mask=cv2.estimateAffinePartial2D(p,q,method=cv2.RANSAC,ransacReprojThreshold=3)
    if M is None: raise ValueError(f'Alignment failed: {i}')
    h,w=b.shape[:2]
    warp=cv2.warpAffine(a,M,(w,h))
    valid=cv2.warpAffine(np.ones(a.shape[:2],np.uint8)*255,M,(w,h))
    for k,x in [('mesh',warp),('splat',b),('valid',valid)]:cv2.imwrite(str(out/f'{i}_{k}.png'),x)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('dataset',type=Path);p.add_argument('--labels',type=Path,default=Path('annotations/labels.json'));p.add_argument('--out',type=Path,default=Path('outputs/aligned'));a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    ids=json.loads(a.labels.read_text())
    for i in [*ids['train'],*ids['test']]:
        align(a.dataset,i,a.out);print('Aligned',i)
