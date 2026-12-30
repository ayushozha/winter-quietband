import numpy as np
import csv,sys
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

def classify(manifest):
    # Each row identifies a five-second window and its originating volunteer.
    with open(manifest,encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    root=Path(manifest).resolve().parent
    X=[]
    current=path=None
    for r in rows:
        p=(root/r['file']).resolve()
        if root not in p.parents: raise ValueError('Input files must share the manifest directory')
        if path!=p:
            current=np.loadtxt(p,delimiter=',',skiprows=1,usecols=list(map(int,r['columns'].split())))
            path=p
        start=int(r['start'])
        clip=current[start:start+1250].T
        if start<0 or clip.shape!=(8,1250) or not np.isfinite(clip).all(): raise ValueError('Invalid cue window')
        X.append(features(clip))
    X=np.asarray(X)
    subjects=np.array([r['subject'] for r in rows])
    labels=np.array([r['label'] for r in rows])
    if set(labels)!={'rest','move',''}:raise ValueError('Expected rest, move, and blank test labels')
    test=labels==''
    answers=np.full(len(rows),'',dtype='<U4')
    for subject in set(subjects[test]):
        train=(subjects==subject)&~test
        target=(subjects==subject)&test
        estimator=make_pipeline(StandardScaler(),LogisticRegression(C=.25,max_iter=1000))
        estimator.fit(X[train],labels[train])
        answers[target]=estimator.predict(X[target])
    pairs=[(r['ID'],answers[i]) for i,r in enumerate(rows) if test[i]]
    if len({i for i,_ in pairs})!=len(pairs) or not all(i and v for i,v in pairs):raise ValueError('Check test IDs')
    return pairs

def features(clip):
    p=np.abs(np.fft.rfft((clip-clip.mean(axis=1,keepdims=True))*np.hanning(1250),axis=1))**2
    f=np.fft.rfftfreq(1250,1/250)
    return np.concatenate([np.log(p[:,(f>=a)&(f<b)].mean(axis=1)+1e-10) for a,b in [(6,9),(9,13),(13,20),(20,30)]])

if __name__=='__main__':
    pairs=classify(sys.argv[1])
    with open('submission.csv','x',encoding='utf8',newline='') as f:
        w=csv.writer(f)
        w.writerow(['ID','TARGET'])
        w.writerows(pairs)
