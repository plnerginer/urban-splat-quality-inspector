"""Fit and evaluate the supervised Random Forest baseline."""
import argparse,json,joblib
from pathlib import Path
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_recall_fscore_support,confusion_matrix
from feature_extraction import features,CELLS
from inspection import inspect
def annotated(labels,split,out):
    x,y=[],[]
    for i,rec in labels[split].items():
        f,valid=features(i,out)
        for name,k in [('positive',1),('negative',0)]:
            for c in rec[name].split():
                n=CELLS.index(c)
                if valid[n]:x.append(f[n]);y.append(k)
    return np.array(x),np.array(y)

def main():
    p=argparse.ArgumentParser();p.add_argument('--labels',type=Path,default=Path('annotations/labels.json'));p.add_argument('--aligned',type=Path,default=Path('outputs/aligned'));p.add_argument('--out',type=Path,default=Path('outputs/model'));p.add_argument('--threshold',type=float,default=.65);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    labels=json.loads(a.labels.read_text());x,y=annotated(labels,'train',a.aligned);xx,yy=annotated(labels,'test',a.aligned)
    model=RandomForestClassifier(n_estimators=150,max_depth=7,min_samples_leaf=3,class_weight='balanced',random_state=42,n_jobs=-1).fit(x,y)
    joblib.dump(model,a.out/'model.joblib');pp=model.predict_proba(xx)[:,1]>=a.threshold
    p,r,f,_=precision_recall_fscore_support(yy,pp,average='binary',zero_division=0)
    result={'threshold':a.threshold,'train_cells':len(y),'test_cells':len(yy),'precision':float(p),'recall':float(r),'f1':float(f),'confusion_matrix':confusion_matrix(yy,pp,labels=[0,1]).tolist(),'views':{i:inspect(model,i,a.aligned,a.threshold) for i in labels['test']}}
    (a.out/'results.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items() if k!='views'},indent=2))
if __name__=='__main__':main()
