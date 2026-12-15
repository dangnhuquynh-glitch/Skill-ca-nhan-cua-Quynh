import json,subprocess,sys
d,SRC,name=sys.argv[1],sys.argv[2],sys.argv[3]
tl=json.load(open(f'{d}/timeline.json'))
# audio pieces
fl=[];labs=[]
for i,(n,o,a,b,nf) in enumerate(tl['P']):
    dur=nf/30
    fl.append(f'[0:a]atrim=start={a}:duration={dur},asetpts=PTS-STARTPTS,highpass=f=80,afftdn=nf=-30,afade=t=in:d=0.04,afade=t=out:st={dur-0.08}:d=0.08[p{i}]');labs.append(f'[p{i}]')
fl.append(''.join(labs)+f'concat=n={len(labs)}:v=0:a=1,apad=pad_dur={tl["total"]-tl["end"]},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[v]')
ev=[]
for e in tl['el']:
    if e['kind'] in('tagL','tagR','question','card','poll','scene'): ev.append(('pop',e['a']))
    if e['kind']=='card':
        for r in e['rows']: ev.append(('pop',r[2]))
    if e['kind'] in ('warn','end'): ev.append(('ting',e['a']))
    if e['kind']=='big': ev.append(('pop',e['a']+0.5))
for k in tl['P'][1:2]: ev.append(('whoosh',k[1]-0.1))
ins=['-i',sys.argv[4] if len(sys.argv)>4 else SRC]
for j,(k,t) in enumerate(ev):
    ins+=['-i',f'/home/claude/c1/sfx_{k}.wav'];ms=max(0,int(t*1000));fl.append(f'[{j+1}:a]adelay={ms}|{ms},volume=0.30[s{j}]')
fl.append('[v]'+''.join(f'[s{j}]' for j in range(len(ev)))+f'amix=inputs={len(ev)+1}:normalize=0:duration=first,alimiter=limit=0.89[a]')
subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fl),'-map','[a]','-c:a','pcm_s16le',f'{d}/mix.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{d}/base.mp4','-framerate','15' if __import__('os').path.exists(f'{d}/ovfps15') else '30','-i',f'{d}/frames/%05d.png','-i',f'{d}/mix.wav','-filter_complex','[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]','-map','[v]','-map','2:a','-c:v','libx264','-preset','fast','-crf','16','-maxrate','20M','-bufsize','30M','-profile:v','high','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',f'{d}/{name}'],check=True)
print('ok',len(ev))
