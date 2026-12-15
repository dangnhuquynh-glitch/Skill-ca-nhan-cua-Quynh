import json,sys
p=sys.argv[1];tl=json.load(open(p));out=[];n=0
for s in tl['subs']:
    t=s['text']
    if len(t)<=36: out.append(s);continue
    w=t.split(' ');best=None
    for i in range(1,len(w)):
        a=' '.join(w[:i]);b=' '.join(w[i:]);sc=abs(len(a)-len(b))-(6 if a.endswith(',') else 0)
        if best is None or sc<best[0]: best=(sc,i,a,b)
    _,i,a,b=best;m=s['a']+(s['b']-s['a'])*len(a)/(len(a)+len(b))
    out.append(dict(a=s['a'],b=round(m,3),text=a.rstrip(','),kw=[k for k in s['kw'] if k in a]))
    out.append(dict(a=round(m,3),b=s['b'],text=b,kw=[k for k in s['kw'] if k in b]));n+=1
tl['subs']=out;json.dump(tl,open(p,'w'),ensure_ascii=False);print(p,'split',n)
