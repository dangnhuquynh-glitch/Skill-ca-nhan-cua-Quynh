import sys,json,os,subprocess,re
sys.path.insert(0,'/home/claude')
from tlgen import TL,split_silence
SRC={'m2':'/mnt/user-data/uploads/464ddf8b7e214d2b1eeb2d55477e1a5e_2.mov','m3':'/mnt/user-data/uploads/464ddf8b7e214d2b1eeb2d55477e1a5e_3.mov','m4':'/mnt/user-data/uploads/71a94132bc3039204c94c348e06e4a2d.mov','m5':'/mnt/user-data/uploads/71a94132bc3039204c94c348e06e4a2d_1.mov','m6':'/mnt/user-data/uploads/3e183f6e2c1b86c9f360cbab01fde1d3.mp4'}
RAW={'m2':'v/audio/m2raw.wav','m3':'v/audio/m3raw.wav','m4':'v/audio/m4raw.wav','m5':'v/audio/m5raw.wav','m6':'v/audio/m6raw.wav'}
MAP={'m2':'v/m2_map.npy','m3':'v/m3_map.npy','m4':'v/m4_map.npy','m5':'v/m5_map.npy','m6':'v/m6_map.npy'}
R_SOLO={'wide':[0,40,720,1280],'doc':[38.5,95,643,1143]}

def words(c):
    W=[]
    for f in c['wfiles']: W+=json.load(open(f'/home/claude/v/tr/{f}_words.json'))
    W.sort();out=[];last=-1
    for w in W:
        if w[0]>=last-0.01: out.append(w);last=w[1]
    return out

FILL={'á','à','ạ','ha','hả','nhá','nha','nè','ờ','ừ','ok','ơ','hen','nhé.','á.','ha.','nha.','nhá.'}
CONJ={'nhưng','thì','là','vì','nên','và','mà','để','khi','nếu','giống','bởi','còn','chứ','rồi','tại','do','cho','với','hay','hoặc','chúng','mình','mọi','ví','tức'}
GLUE={'người','chúng','đúng','ví','tương','giống','một','cái','các','những','rất','của','về','là','thì','mà','nó','đó','này','bị','được','phải','sẽ','đang','đã','cho','với','bởi','tại','nếu','khi','và','nhưng','vì','để','hay','từ','trong','ra','lên','khá','quá','hơi','mấy','hai','ba','bốn','năm','sáu','bảy','tám','chín','mười'}
def wfix(W,fixes):
    W=[list(w) for w in W]
    for a,b in fixes:
        A=a.split(' ');Bs=b.split(' ');i=0
        while i<=len(W)-len(A):
            if [x[2].strip('.,?!').lower() for x in W[i:i+len(A)]]==[x.lower() for x in A] or ' '.join(x[2] for x in W[i:i+len(A)])==a:
                t0,t1=W[i][0],W[i+len(A)-1][1];n=max(1,len(Bs));d=(t1-t0)/n
                W[i:i+len(A)]=[[round(t0+k*d,2),round(t0+(k+1)*d,2),Bs[k]] for k in range(len(Bs))];i+=len(Bs)
            else: i+=1
    return [w for w in W if w[2].strip()]
def chunks(W,fixes,maxc=32):
    W=wfix(W,fixes)
    W=[w for w in W if w[2].lower().strip() not in FILL]
    for w in W: w[2]=w[2].strip('.,') if w[2] not in('?',) else w[2]
    n=len(W)
    if not n: return []
    import math
    best=[0]+[1e9]*n;prv=[0]*(n+1)
    for j in range(1,n+1):
        for i in range(max(0,j-12),j):
            txt=' '.join(x[2] for x in W[i:j]);L=len(txt)
            if L>maxc and j-i>1: continue
            c=(L-22)**2*0.08 if L<22 else (L-22)*0.5
            if j<n:
                gap=W[j][0]-W[j-1][1];c-=min(gap,0.6)*25
                if W[j][2].lower() in CONJ: c-=6
                if W[j-1][2].lower() in GLUE: c+=14
            c+=10
            if best[i]+c<best[j]: best[j]=best[i]+c;prv[j]=i
    seg=[];j=n
    while j>0: seg.append((prv[j],j));j=prv[j]
    rows=[]
    for i,j in reversed(seg):
        t=' '.join(x[2] for x in W[i:j]).strip()
        if t: rows.append([W[i][0],W[j-1][1],t[0].lower()+t[1:] if not t[:2].isupper() else t])
    return rows

def rel(v,A):
    return round(v-A,2)

def build(c):
    d=f"/home/claude/{c['id']}";os.makedirs(d,exist_ok=True)
    src=c['src'];P=[]
    if c.get('cold'): P.append(('P0',)+tuple(c['cold']))
    k=0
    for a,b in c['main']:
        for n,x,y in split_silence(src,a,b,minsil=c.get('minsil',0.7),prefix=f'M{k}_'): P.append((n,x,y))
        k+=1
    t=TL(P);T2=t.T2;E_=t.E
    W=words(c)
    drop=c.get('drop',[])
    W=[w for w in W if not any(a<=w[0]<b for a,b in drop)]
    kw=c.get('kw',[])
    def K(txt): return [x for x in kw if x in txt]
    if c.get('cold'):
        a0,b0=c['cold'];rows=chunks([w for w in W if a0-0.05<=w[0]<b0],c.get('fixes',[]))
        t.S('P0',[(a,min(b,b0),tx,K(tx)) for a,b,tx in rows])
    allrows=[]
    for a,b in c['main']:
        allrows+=chunks([w for w in W if a-0.05<=w[0]<b],c.get('fixes',[]))
    t.S2([(a,b,tx,K(tx)) for a,b,tx in allrows])
    # zooms
    if c.get('cold'): t.z(c['cold'][0],'P0',c.get('coldzoom','doc'))
    for x,m in c.get('zooms',[(c['main'][0][0],'wide')]): t.z2(x,m,0.6 if x!=c['main'][0][0] else 0)
    endA=T2(c['end_at']) if c.get('end_at') else t.END-3.0
    if c.get('big'): E_('big',0,t.T(c['cold'][1],'P0') if c.get('cold') else 4.0,l1=c['big'][0],l2=c['big'][1])
    for side,n,r,a,b in c.get('tags',[]): E_('tag'+side,T2(a),T2(b),n=n,r=r)
    qs=c.get('question');qs=[qs] if qs and isinstance(qs[0],str) else (qs or [])
    for h,tx,a,b in qs: E_('question',T2(a),T2(b),h=h,t=tx)
    for name,a,b,kw2 in c.get('scenes',[]):
        A=T2(a);B=T2(b);p={}
        for kk,v in kw2.items():
            if kk[0]=='t' and isinstance(v,(int,float)) and kk not in('title',): p[kk]=rel(T2(v),A)
            elif kk=='items': p[kk]=[[i[0],i[1],rel(T2(i[2]),A)]+list(i[3:]) for i in v]
            elif kk=='steps': p[kk]=[[i[0],rel(T2(i[1]),A)]+list(i[2:]) for i in v]
            elif kk=='pts': p[kk]=[[i[0],i[1],rel(T2(i[2]),A)] for i in v]
            elif kk=='band': p[kk]=[v[0],v[1],rel(T2(v[2]),A)]+list(v[3:])
            elif kk=='causes': p[kk]=[[i[0],rel(T2(i[1]),A)] for i in v]
            elif kk in('L','R'): p[kk]=[v[0],v[1],rel(T2(v[2]),A)]+list(v[3:])
            else: p[kk]=v
        p={**c.get('panel',{}),**p}
        firsts=[i[2] for i in p.get('items',[])]+[i[1] for i in p.get('steps',[])]+[i[2] for i in p.get('pts',[])]+[p[k][2] for k in ('L','R') if k in p]
        if firsts and min(firsts)>0.6:
            sh=round(min(firsts)-0.45,2);A+=sh
            for k in list(p):
                if k[0]=='t' and k!='title' and isinstance(p[k],(int,float)): p[k]=round(p[k]-sh,2)
            for k in ('items','pts'):
                for i in p.get(k,[]): i[2]=round(i[2]-sh,2)
            for i in p.get('steps',[]): i[1]=round(i[1]-sh,2)
            for k in ('L','R'):
                if k in p: p[k][2]=round(p[k][2]-sh,2)
            if 'band' in p: p['band'][2]=round(p['band'][2]-sh,2)
            for i in p.get('causes',[]): i[1]=round(i[1]-sh,2)
        B=min(B,endA-0.05)
        if name=='scale': A=0.15;B=t.T(c['cold'][1],'P0')
        E_('scene',A,B,s=name,**p)
    for w_ in c.get('warn',[]):
        tx,s2,a,b=w_;E_('warn',T2(a),T2(b),t=tx,s=s2)
    E_('end',endA,t.TOTAL,tag=c['pill'],q=c['endq'],c=c.get('endc','Bình luận để bác sĩ giải đáp nhé!'))
    t.save(f'{d}/timeline.json')
    T=json.load(open(f'{d}/timeline.json'));T['pill']=c['pill'];T['R']=c.get('R',R_SOLO);T['freeze']=c.get('freeze',[]);json.dump(T,open(f'{d}/timeline.json','w'),ensure_ascii=False)
    subprocess.run(['python3','/home/claude/splitsubs.py',f'{d}/timeline.json'],check=True)
    subprocess.run(['python3','/home/claude/build_ov2.py',f'{d}/timeline.json',f'{d}/ov.html'],check=True)
    return d,T

def render(c,check_ts=None):
    d=f"/home/claude/{c['id']}";src=c['src']
    os.chdir('/home/claude')
    if not os.path.exists(f'{d}/base.mp4') or c.get('rebase'): subprocess.run(['python3','render_base3.py',f'{d}/timeline.json',SRC[src],f'{d}/base.mp4',MAP[src]],check=True,stdout=subprocess.DEVNULL)
    if check_ts:
        subprocess.run(['python3','render_ov.py',d,check_ts],check=True);subprocess.run(['python3','check.py',d,check_ts],check=True)
    subprocess.run(f'rm -rf {d}/frames',shell=True)
    open(f'{d}/ovfps15','w').close()
    subprocess.run(['python3','render_ov.py',d],check=True,stdout=subprocess.DEVNULL)
    subprocess.run(['python3','finish2.py',d,'x',c['out'],RAW[src]],check=True)
    subprocess.run(f'rm -rf {d}/frames {d}/mix.wav',shell=True)
    if c.get('outro'):
        subprocess.run(['python3','outro.py',f"{d}/{c['out']}",f"out/{c['out']}"],check=True,stdout=subprocess.DEVNULL)
        os.remove(f"{d}/{c['out']}"); subprocess.run(f'rm -rf {d}/base.mp4',shell=True)
        return f"out/{c['out']}"
    return f"{d}/{c['out']}"

if __name__=='__main__':
    spec=json.load(open(sys.argv[1]))
    if sys.argv[2]=='build':
        d,T=build(spec)
        for s in T['subs']: print(round(s['a'],1),s['text'])
        print('TOTAL',T['total'])
    else: print(render(spec,sys.argv[3] if len(sys.argv)>3 else None))
