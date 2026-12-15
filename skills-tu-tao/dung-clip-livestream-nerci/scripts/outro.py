"""Append a 4s outro (follow + message CTA, no hotline) to a finished clip.
usage: python3 outro.py in.mp4 out.mp4"""
import sys, os, subprocess, json, shutil, base64
from playwright.sync_api import sync_playwright

src, dst = sys.argv[1], sys.argv[2]
D = '/home/claude/outro_work_' + os.path.basename(dst).split('.')[0]
DUR = 4.0
FPS = 30
F = '/home/claude/fonts/package/files/'
VN = 'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'
ff = ''.join(f"@font-face{{font-family:BVP;src:url({F}be-vietnam-pro-latin-{w}-normal.woff2);font-weight:{w}}}"
             f"@font-face{{font-family:BVP;src:url({F}be-vietnam-pro-vietnamese-{w}-normal.woff2);font-weight:{w};unicode-range:{VN}}}"
             for w in (600, 700, 800))
ICON = '/home/claude/fonts/lucide/package/icons/'
def ic(n, col):
    s = open(ICON + n + '.svg').read()
    return s.replace('stroke="currentColor"', f'stroke="{col}"').replace('width="24"', 'width="100%"').replace('height="24"', 'height="100%"')
logo = base64.b64encode(open('/home/claude/v/logo_nerci_card.png', 'rb').read()).decode()

HTML = f"""<!doctype html><html><head><meta charset=utf-8><style>{ff}
*{{margin:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;background:transparent;overflow:hidden;font-family:BVP}}
#r>div{{position:absolute;left:50%;transform-origin:50% 50%}}
.logo{{top:300px;width:470px}}
.logo img{{width:100%;display:block;border-radius:22px;box-shadow:0 8px 26px #0005}}
.ch{{top:640px;text-align:center;white-space:nowrap}}
.ch .k{{color:#fff;font-weight:700;font-size:44px;text-shadow:0 3px 10px #0008}}
.ch .n{{color:#fff;font-weight:800;font-size:78px;margin-top:6px;text-shadow:0 4px 14px #0009}}
.fb{{top:860px;background:#ffd23f;color:#1f2a1f;font-weight:800;font-size:56px;padding:22px 54px 22px 40px;border-radius:60px;display:flex;align-items:center;gap:20px;box-shadow:0 8px 24px #0006;white-space:nowrap}}
.fb i{{display:block;width:62px;height:62px}}
.ph{{top:1130px;width:900px;background:#fff;border-radius:34px;box-shadow:0 10px 30px #0006;overflow:hidden;text-align:center}}
.ph .t{{background:#1b7a43;color:#fff;font-weight:800;font-size:40px;padding:18px 20px}}
.ph .b{{display:flex;align-items:center;justify-content:center;gap:22px;padding:26px 20px 30px}}
.ph .b i{{display:block;width:70px;height:70px;flex:none}}
.ph .num{{color:#1b7a43;font-weight:800;font-size:48px;white-space:nowrap}}
.cs{{top:1400px;width:900px;background:#ffd23f;color:#1f2a1f;font-weight:800;font-size:40px;padding:20px 24px;border-radius:26px;box-shadow:0 8px 22px #0005;display:flex;align-items:center;justify-content:center;gap:16px;white-space:nowrap}}
.cs i{{display:block;width:54px;height:54px}}
</style></head><body><div id=r>
<div class=logo id=a><img src="data:image/png;base64,{logo}"></div>
<div class=ch id=b><div class=k>Theo dõi kênh</div><div class=n>BS Hùng Daily Vloy</div></div>
<div class=fb id=c><i>{ic('user-plus','#1f2a1f')}</i>Theo dõi ngay</div>
<div class=ph id=d><div class=t>Cần tư vấn dinh dưỡng?</div><div class=b><i>{ic('message-circle-more','#1b7a43')}</i><div class=num>Nhắn tin ngay để được hỗ trợ</div></div></div>
<div class=cs id=e><i>{ic('graduation-cap','#1f2a1f')}</i>Đăng ký khóa học dinh dưỡng tại NERCI</div>
</div><script>
const cl=x=>Math.max(0,Math.min(1,x));
const eo=x=>1-Math.pow(1-x,3);
const back=x=>{{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)}};
function pop(el,t,a){{const p=cl((t-a)/0.45);el.style.opacity=cl((t-a)/0.2);return p}}
function seek(t){{
 let p=pop(a,t,0.05);a.style.transform=`translateX(-50%) translateY(${{(1-eo(p))*-60}}px)`;
 p=pop(b,t,0.30);b.style.transform=`translateX(-50%) translateY(${{(1-eo(p))*40}}px)`;
 p=pop(c,t,0.60);let s=0.6+0.4*back(p);
 if(t>1.3){{s*=1+0.05*Math.sin((t-1.3)*Math.PI*2.2)}}
 c.style.transform=`translateX(-50%) scale(${{s}})`;
 p=pop(d,t,1.00);d.style.transform=`translateX(-50%) translateY(${{(1-eo(p))*90}}px)`;
 p=pop(e,t,1.35);e.style.transform=`translateX(-50%) translateY(${{(1-eo(p))*90}}px)`;
 const q=t>1.6?1+0.035*Math.sin((t-1.6)*Math.PI*2):1;d.querySelector('.num').style.transform=`scale(${{q}})`;
}}
seek(0);</script></body></html>"""

shutil.rmtree(D, ignore_errors=True); os.makedirs(D + '/fr')
open(D + '/o.html', 'w').write(HTML)
N = int(DUR * FPS)
with sync_playwright() as p:
    br = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg = br.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto(f'file://{D}/o.html'); pg.wait_for_timeout(600)
    for i in range(N):
        pg.evaluate(f'seek({i/FPS:.4f})'); pg.screenshot(path=f'{D}/fr/{i:04d}.png', omit_background=True)
    br.close()

dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))
# blurred, darkened freeze of last frame as background
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.15', '-i', src, '-frames:v', '1', f'{D}/last.png'], check=True)
sfx = '/home/claude/c1/'
fc = (f"[0:v]scale=1080:1920,boxblur=28:2,eq=brightness=-0.12:saturation=0.8,"
      f"drawbox=c=0x0f3d22@0.45:t=fill,loop=loop={N}:size=1,fps={FPS},trim=duration={DUR},setpts=PTS-STARTPTS[bg];"
      f"[bg][1:v]overlay=0:0:format=auto,format=yuv420p[v];"
      f"[2:a]volume=0.30[w];[3:a]adelay=600|600,volume=0.30[p];[4:a]adelay=1000|1000,volume=0.30[t];"
      f"anullsrc=r=48000:cl=stereo,atrim=duration={DUR}[sil];"
      f"[sil][w][p][t]amix=inputs=4:normalize=0:duration=first[a]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', f'{D}/last.png', '-framerate', str(FPS), '-i', f'{D}/fr/%04d.png',
                '-i', sfx + 'sfx_whoosh.wav', '-i', sfx + 'sfx_pop.wav', '-i', sfx + 'sfx_ting.wav',
                '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-t', str(DUR),
                '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-profile:v', 'high', '-r', str(FPS),
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', f'{D}/outro.mp4'], check=True)
# concat (re-encode audio join only via concat filter for safety)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-i', f'{D}/outro.mp4', '-filter_complex',
                '[0:v]fps=30,format=yuv420p[v0];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];'
                '[1:v]fps=30,format=yuv420p[v1];[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];'
                '[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]',
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-maxrate', '20M', '-bufsize', '30M',
                '-profile:v', 'high', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', dst], check=True)
print('ok', dur, '->', dur + DUR)
shutil.rmtree(D, ignore_errors=True)
