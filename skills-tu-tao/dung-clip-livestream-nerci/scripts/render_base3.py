import json,subprocess,numpy as np,cv2,sys
tl=json.load(open(sys.argv[1]));SRC=sys.argv[2];OUT=sys.argv[3]
W0,H0=720,1440
R={'wide':(0,160,720,1280),'doc':(38.5,290,643,1143)}
Z=tl['Z']
R.update(tl.get('R',{}))
MW,MP=np.load(sys.argv[4] if len(sys.argv)>4 else '/home/claude/v/n59_map.npy')
def ease(x): return x*x*(3-2*x)
def rect(t):
    cur=None;prev=None
    for k in Z:
        if k[0]<=t+1e-6: prev=cur;cur=k
    if cur is None: return R[Z[0][1]]
    dur=cur[2]
    if dur>0 and prev is not None and t<cur[0]+dur:
        x=ease((t-cur[0])/dur);a=np.array(R[prev[1]]);b=np.array(R[cur[1]]);return tuple(a+(b-a)*x)
    return R[cur[1]]
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE)
last=None
FZ=tl.get('freeze',[]);held=None
for name,o,a,b,nf in tl['P']:
    pa=float(np.interp(a,MW,MP));pb=float(np.interp(b,MW,MP))
    dec=subprocess.Popen(['ffmpeg','-v','error','-ss',str(pa),'-i',SRC,'-t',str(pb-pa+0.4),'-vf','fps=30','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    k=-1;buf=None
    for i in range(nf):
        tk=round((float(np.interp(a+i/30,MW,MP))-pa)*30)
        while k<tk:
            nb=dec.stdout.read(W0*H0*3)
            if len(nb)<W0*H0*3: break
            buf=nb;k+=1
        last_raw=buf
        stt=a+i/30;fz=[z for z in FZ if z[0]<=stt<=z[1]]
        if fz and held is not None: f=held
        else:
            f=np.frombuffer(buf,np.uint8).reshape(H0,W0,3)
            if any(z[0]-15<=stt<z[0] for z in FZ): held=f.copy()
        x0,y0,w,h=rect(o+i/30);s=1080/w
        M=np.float32([[s,0,-x0*s],[0,s,-y0*s]])
        img=cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        bl=cv2.GaussianBlur(img,(0,0),1.3);img=cv2.addWeighted(img,1.55,bl,-0.55,0)
        enc.stdin.write(img.tobytes());last=img
    dec.kill()
for i in range(round((tl['total']-tl['end'])*30)): enc.stdin.write(last.tobytes())
enc.stdin.close();enc.wait();print('ok')
