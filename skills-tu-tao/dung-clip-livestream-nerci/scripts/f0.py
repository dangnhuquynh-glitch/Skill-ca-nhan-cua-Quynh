import numpy as np,wave,sys
n=sys.argv[1]
wf=wave.open(f'/home/claude/v/audio/{n}.wav');A=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
hop=800;win=1024;N=(len(A)-win)//hop
idx=np.arange(win)[None,:]+hop*np.arange(N)[:,None]
F0=[];RMS=[]
for s in range(0,N,2000):
    X=A[idx[s:s+2000]]*np.hanning(win)
    rms=np.sqrt((X**2).mean(1))
    S=np.fft.rfft(X,2048);ac=np.fft.irfft(np.abs(S)**2)[:, :win]
    lo,hi=int(16000/400),int(16000/70)
    seg=ac[:,lo:hi];k=seg.argmax(1)+lo
    strength=seg.max(1)/(ac[:,0]+1e-9)
    f=16000/k;f[strength<0.35]=0
    F0.append(f);RMS.append(rms)
np.save(f'/home/claude/v/{n}_f0.npy',np.vstack([np.concatenate(F0),np.concatenate(RMS)]))
print('ok',N)
