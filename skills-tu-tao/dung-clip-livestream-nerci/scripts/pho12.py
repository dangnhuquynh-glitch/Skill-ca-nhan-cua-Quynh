import json,numpy as np,wave,sys,os
from faster_whisper import WhisperModel
m=WhisperModel('/home/claude/pho_med_ct2',device='cpu',compute_type='int8',cpu_threads=2)
J=[('L12',a,b) for a,b in [(1130,1262),(1258,1316),(1405,1422),(260,284),(378,446),(442,498),(494,590),(594,636),(640,710),(705,784),(810,950),(982,1020),(1527,1598),(1600,1736),(1732,1795),(1830,1921),(1990,2039),(2082,2149),(2164,2199)]]
A={}
for src,a0,a1 in J:
    k=f'{src}_{a0}'
    if os.path.exists(f'/home/claude/v/tr/{k}_words.json'): continue
    if src not in A:
        wf=wave.open(f'/home/claude/v/audio/{src}.wav');A[src]=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(A[src][int(a0*16000):int(a1*16000)],language='vi',beam_size=2,word_timestamps=True,vad_filter=True)
    W=[[round(w.start+a0,2),round(w.end+a0,2),w.word.strip()] for s in segs for w in s.words]
    json.dump(W,open(f'/home/claude/v/tr/{k}_words.json','w'),ensure_ascii=False);print(k,len(W),flush=True)
print('ALLDONE')
