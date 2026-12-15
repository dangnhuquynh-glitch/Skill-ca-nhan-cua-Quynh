import json
class TL:
    def __init__(s,P):
        s.P=P;s.off={};o=0
        for n,a,b in P:
            nf=round((b-a)*30);s.off[n]=(o,a,b,nf);o+=nf/30
        s.END=o;s.TOTAL=o+1.0;s.subs=[];s.el=[];s.Z=[]
    def T(s,x,n=None):
        for k,(oo,a,b,nf) in s.off.items():
            if (n is None or k==n) and a-0.01<=x<=b+0.01: return round(oo+x-a,3)
        raise Exception(f'{x} not in {n}')
    def z(s,x,n,mode,d=0): s.Z.append((s.T(x,n),mode,d))
    def S(s,n,rows):
        for a,b,t,k in rows:
            a=max(a,s.off[n][1]);b=min(b,s.off[n][2])
            s.subs.append(dict(a=s.T(a,n),b=s.T(b,n),text=t,kw=list(k)))
    def E(me,kind,a,b,**k):
        if kind=='card' and k.get('rows'):
            f=min(r[2] for r in k['rows'])
            if a<f<b: a=f
        me.el.append(dict(kind=kind,a=round(a,2),b=round(b,2),**k))
    def save(s,path):
        s.subs.sort(key=lambda x:x['a'])
        for i in range(len(s.subs)-1):
            if 0<s.subs[i+1]['a']-s.subs[i]['b']<0.35: s.subs[i]['b']=s.subs[i+1]['a']
            if s.subs[i]['b']>s.subs[i+1]['a']: s.subs[i]['b']=s.subs[i+1]['a']
        json.dump(dict(total=s.TOTAL,end=s.END,P=[[n]+list(s.off[n]) for n,_,_ in s.P],Z=s.Z,subs=s.subs,el=s.el),open(path,'w'),ensure_ascii=False)
        print(round(s.TOTAL,2),len(s.subs))

import numpy as np,wave
_A={}
def audio(name):
    if name not in _A:
        wf=wave.open(f'/home/claude/v/audio/{name}.wav');_A[name]=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
    return _A[name]
def split_silence(name,a,b,minsil=0.8,keep=0.22,thr=0.012,prefix='Q'):
    A=audio(name);hop=320
    seg=A[int(a*16000):int(b*16000)]
    r=np.array([np.sqrt(np.mean(seg[k:k+hop]**2)) for k in range(0,len(seg)-hop,hop)])
    quiet=r<thr;pieces=[];st=a;i=0;n=len(r)
    while i<n:
        if quiet[i]:
            j=i
            while j<n and quiet[j]: j+=1
            if (j-i)*0.02>=minsil and i>0 and j<n:
                s0=a+i*0.02;s1=a+j*0.02
                pieces.append((st,s0+keep/2));st=s1-keep/2
            i=j
        else: i+=1
    pieces.append((st,b))
    return [(f'{prefix}{k}',round(x,2),round(y,2)) for k,(x,y) in enumerate(pieces)]
def _find(self,x):
    for k,(oo,a,b,nf) in sorted(self.off.items(),key=lambda kv: kv[0]=='P0'):
        if a-0.01<=x<=b+0.01: return k
    return None
TL.find=_find
def _S2(self,rows):
    for a,b,t,k in rows:
        best=None;bo=0
        for n,(oo,x,y,nf) in self.off.items():
            if n=='P0': continue
            o=min(b,y)-max(a,x)
            if o>bo: bo=o;best=n
        if best is None: continue
        n=best;a=max(a,self.off[n][1]);b=min(b,self.off[n][2])
        if b-a<0.15: continue
        self.subs.append(dict(a=self.T(a,n),b=self.T(b,n),text=t,kw=list(k)))
TL.S2=_S2
def _z2(self,x,mode,d=0):
    n=self.find(x)
    if n is None:
        # first piece starting after x
        cands=[(v[1],k) for k,v in self.off.items() if v[1]>=x-0.01 and k!='P0']
        n=min(cands)[1];x=self.off[n][1]
    self.Z.append((self.T(x,n),mode,d))
TL.z2=_z2
def _T2(self,x):
    n=self.find(x)
    if n=='P0':
        n=None
        for k,(oo,a,b,nf) in self.off.items():
            if k!='P0' and a-0.01<=x<=b+0.01: n=k
    if n is None:
        cands=[(v[1],k) for k,v in self.off.items() if v[1]>=x-0.01 and k!='P0']
        if not cands: return self.END
        n=min(cands)[1];x=self.off[n][1]
    return self.T(x,n)
TL.T2=_T2
