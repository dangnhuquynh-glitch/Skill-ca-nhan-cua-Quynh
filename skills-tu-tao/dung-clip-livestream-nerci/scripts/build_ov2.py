import json,re,sys
tlp,out=sys.argv[1],sys.argv[2]
F='/home/claude/fonts/package/files/'
VN='U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'
ff=''.join(f"@font-face{{font-family:BVP;src:url({F}be-vietnam-pro-latin-{w}-normal.woff2);font-weight:{w}}}@font-face{{font-family:BVP;src:url({F}be-vietnam-pro-vietnamese-{w}-normal.woff2);font-weight:{w};unicode-range:{VN}}}" for w in (500,600,700,800))
icons={}
for n in ['wine','beer','moon','moon-star','clock','bed','triangle-alert','circle-check','circle-x','eye','brain','circle-dot','coffee','sun','smartphone','alarm-clock','cup-soda','candy','leaf','flower','utensils','heart-pulse','stethoscope','lightbulb','droplet','fish','milk','nut','house','briefcase','users','calendar','heart-crack','dumbbell','footprints','bath','cigarette','hand','shield-check','frown','smile','hourglass','eye-off','sunrise','lamp','tv','dumbbell','music','biceps-flexed']:
    try: icons[n]=re.sub(r'<!--.*?-->','',open(f'/home/claude/fonts/lucide/package/icons/{n}.svg').read(),flags=re.S).strip()
    except Exception: pass
tl=json.load(open(tlp))
import os
def walk(x):
    if isinstance(x,str):
        p=f'/home/claude/fonts/lucide/package/icons/{x}.svg'
        if x not in icons and os.path.exists(p): icons[x]=re.sub(r'<!--.*?-->','',open(p).read(),flags=re.S).strip()
    elif isinstance(x,dict): [walk(v) for v in x.values()]
    elif isinstance(x,list): [walk(v) for v in x]
walk(tl.get('el',[]))
css=open('/home/claude/ov_style.css').read()+'.sub{top:1190px}.big{top:1325px}.tag{top:1330px}.card{top:1450px}.scene{background:rgba(253,246,234,.96);border-radius:32px;box-shadow:0 8px 24px #0005;transform-origin:50% 50%}'
js=open('/home/claude/scenes.js').read()+open('/home/claude/ov_script.js').read()
html=f"<html><head><meta charset=utf-8><style>{ff}{css}</style></head><body><div id=root></div><script>const TL={json.dumps(tl,ensure_ascii=False)};const IC={json.dumps(icons)};{js}</script></body></html>"
open(out,'w').write(html)
