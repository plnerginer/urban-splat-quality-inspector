"""16 features per cell, 8x8 grid, valid overlap mask."""
import numpy as np
from PIL import Image
CELLS=[f'{chr(65+r)}{c+1}' for r in range(8) for c in range(8)]
def features(i,out):
    a,b,v=[np.asarray(Image.open(out/f'{i}_{k}.png').convert('L' if k=='valid' else 'RGB').resize((512,512)),dtype=np.float32)/255 for k in ('mesh','splat','valid')]
    rows=[];valid=[]
    for y in range(0,512,64):
        for x in range(0,512,64):
            u,w,m=[z[y:y+64,x:x+64] for z in (a,b,v)];d=np.abs(u-w);g,h=[z.mean(axis=2) for z in (u,w)]
            def stats(z):return [z.mean(),z.std(),np.abs(np.diff(z,axis=0)).mean(),np.abs(np.diff(z,axis=1)).mean(),(z>.92).mean(),(z<.12).mean()]
            rows.append([*stats(g),*stats(h),d.mean(),d.std(),np.quantile(d,.9),np.abs(g-h).mean()]);valid.append(m.mean()>.98)
    return np.array(rows),np.array(valid)
