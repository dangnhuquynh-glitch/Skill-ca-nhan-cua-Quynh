// Animated illustration scenes. Each returns inner SVG (viewBox 0 0 440 560) for local time u (s).
var G='#1b7a43',R='#d62828',Y='#f4b400',B='#2b7bd6',INK='#1f2a1f',CREAM='#fdf6ea';
const eo=x=>1-Math.pow(1-cl(x),3);
const pop=(u,a,d=0.35)=>{const x=cl((u-a)/d);return x<=0?0:x>=1?1:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2)};
function lbl(x,y,txt,size,color,u,a,anchor='middle',bg=null){const p=pop(u,a);if(p<=0)return '';
 const tb=bg?`<rect x="${x-(anchor=='middle'?txt.length*size*0.31:0)-14}" y="${y-size*0.95}" width="${txt.length*size*0.62+28}" height="${size*1.35}" rx="${size*0.3}" fill="${bg}"/>`:'';
 return `<g transform="translate(${x} ${y}) scale(${p}) translate(${-x} ${-y})">${tb}<text x="${x}" y="${y}" font-size="${size}" font-weight="800" fill="${color}" text-anchor="${anchor}" font-family="BVP">${txt}</text></g>`}
function body(cx,top,w,col,op=1){ // simple person silhouette, w = body width factor
 return `<g opacity="${op}"><circle cx="${cx}" cy="${top+34}" r="30" fill="${col}"/><rect x="${cx-46*w}" y="${top+72}" width="${92*w}" height="150" rx="${40*w}" fill="${col}"/><rect x="${cx-30}" y="${top+200}" width="24" height="80" rx="12" fill="${col}"/><rect x="${cx+6}" y="${top+200}" width="24" height="80" rx="12" fill="${col}"/></g>`}
const SC={
 // cold open: bathroom scale, needle jumps while "air" flows in
 scale(u,e){let s='';
  for(let i=0;i<3;i++){const x=440-((u*260+i*120)%520);s+=`<path d="M${x} ${150+i*34} q30 -18 60 0 t60 0" stroke="${B}" stroke-width="7" fill="none" stroke-linecap="round" opacity="${0.35+0.2*i}"/>`}
  s+=`<rect x="70" y="250" width="300" height="230" rx="40" fill="#fff" stroke="${INK}" stroke-width="6"/>`;
  s+=`<circle cx="220" cy="345" r="70" fill="${CREAM}" stroke="${INK}" stroke-width="5"/>`;
  const ang=-70+cl((u-0.4)/0.9)*130+Math.sin(u*14)*6*cl((u-0.4)/0.9);
  s+=`<line x1="220" y1="345" x2="${220+58*Math.sin(ang*Math.PI/180)}" y2="${345-58*Math.cos(ang*Math.PI/180)}" stroke="${R}" stroke-width="7" stroke-linecap="round"/><circle cx="220" cy="345" r="9" fill="${INK}"/>`;
  s+=lbl(220,80,'HÍT KHÔNG KHÍ...',40,G,u,0.1)+lbl(220,540,'CŨNG MẬP?!',52,'#fff',u,1.3,'middle',R);
  return s},
 // body composition scan: silhouette + sweeping line, then 3 bars fill in
 scan(u,e){let s=lbl(220,52,'PHÂN TÍCH',38,G,u,0)+lbl(220,96,'THÀNH PHẦN CƠ THỂ',34,G,u,0.15);
  s+=body(100,140,1,'#9fb8a8');
  const sy=150+cl(u/1.4)*290; if(u<1.6) s+=`<rect x="20" y="${sy}" width="160" height="8" rx="4" fill="${G}" opacity="0.9"/><rect x="20" y="${sy-40}" width="160" height="40" fill="${G}" opacity="0.15"/>`;
  const bars=[['CƠ',R,e.t1],['MỠ',Y,e.t2],['NƯỚC',B,e.t3]];
  bars.forEach(([n,c,ta],i)=>{const y=190+i*110,p=eo((u-ta)/0.7);if(u<ta)return;
   s+=lbl(215,y,'KHỐI '+n,32,INK,u,ta,'start')+`<rect x="215" y="${y+16}" width="200" height="34" rx="17" fill="#e7e1d4"/><rect x="215" y="${y+16}" width="${200*p*(0.55+0.15*i)}" height="34" rx="17" fill="${c}"/>`});
  return s},
 // "not overweight, but thinks she is fat": slim body + thought bubble with puffy body
 think(u,e){let s=body(110,240,0.95,'#7fa58c');
  s+=lbl(110,190,'CHƯA DƯ CÂN',30,G,u,0.2);
  const p=pop(u,e.t2-0.1,0.4);
  if(p>0){ s+=`<g transform="translate(300 250) scale(${p}) translate(-300 -250)"><circle cx="190" cy="390" r="10" fill="#fff" stroke="${INK}" stroke-width="3"/><circle cx="215" cy="345" r="16" fill="#fff" stroke="${INK}" stroke-width="3"/><ellipse cx="315" cy="215" rx="120" ry="150" fill="#fff" stroke="${INK}" stroke-width="4"/>`;
   const w=1.3+0.6*eo((u-e.t2)/1.2);
   s+=`<g transform="translate(315 100) scale(0.62) translate(-110 0)">${body(110,0,w,'#e0a458')}</g></g>`;
   s+=lbl(315,470,'NGHĨ MÌNH',30,R,u,e.t2+0.3)+lbl(315,512,'RẤT BÉO',38,R,u,e.t2+0.5);}
  return s},
 // scan result: fat bar crossed "DƯ MỠ", muscle bar low and blinking "THIẾU CƠ"
 result(u,e){let s=lbl(220,60,'KẾT QUẢ ĐO',40,G,u,0);
  const p=eo(u/0.6);
  s+=lbl(40,150,'KHỐI MỠ',34,INK,u,0.1,'start')+`<rect x="40" y="170" width="360" height="44" rx="22" fill="#e7e1d4"/><rect x="40" y="170" width="${200*p}" height="44" rx="22" fill="${Y}"/>`;
  const st=pop(u,0.8,0.3); if(st>0) s+=`<g transform="translate(250 190) rotate(-8) scale(${st}) translate(-250 -190)"><rect x="150" y="150" width="210" height="76" rx="12" fill="none" stroke="${R}" stroke-width="7"/><text x="255" y="207" font-size="44" font-weight="800" fill="${R}" text-anchor="middle" font-family="BVP">DƯ MỠ ✗</text></g>`;
  const ta=e.t2||1.6,blink=u>ta?(0.55+0.45*Math.abs(Math.sin((u-ta)*5))):0;
  if(u>ta){s+=lbl(40,320,'KHỐI CƠ',34,INK,u,ta,'start')+`<rect x="40" y="340" width="360" height="44" rx="22" fill="#e7e1d4"/><rect x="40" y="340" width="${90*eo((u-ta)/0.6)}" height="44" rx="22" fill="${R}" opacity="${blink}"/>`;
   s+=lbl(220,470,'THIẾU CƠ',58,'#fff',u,ta+0.5,'middle',G);}
  return s},
 // balance: 1 kg muscle (small dense) vs 1 kg fat (big puffy), beam level
 vs(u,e){let s=`<rect x="212" y="200" width="16" height="250" fill="${INK}"/><path d="M150 470 h140 l-20 -24 h-100z" fill="${INK}"/><rect x="60" y="192" width="320" height="14" rx="7" fill="${INK}"/>`;
  s+=`<line x1="90" y1="206" x2="90" y2="300" stroke="${INK}" stroke-width="4"/><line x1="350" y1="206" x2="350" y2="300" stroke="${INK}" stroke-width="4"/><rect x="40" y="300" width="100" height="10" rx="5" fill="${INK}"/><rect x="300" y="300" width="100" height="10" rx="5" fill="${INK}"/>`;
  const a=pop(u,0.1);if(a>0) s+=`<g transform="translate(90 300) scale(${a}) translate(-90 -300)"><rect x="52" y="226" width="76" height="74" rx="10" fill="${R}"/><path d="M58 244h64M58 262h64M58 280h64" stroke="#fff6" stroke-width="5"/></g>`;
  const b=pop(u,e.t1,0.4);if(b>0){const r=38+46*eo((u-e.t1)/0.9);s+=`<g transform="translate(350 300) scale(${b}) translate(-350 -300)"><circle cx="350" cy="${300-r}" r="${r}" fill="${Y}"/><circle cx="${350-r*0.5}" cy="${300-r*1.1}" r="${r*0.55}" fill="${Y}"/><circle cx="${350+r*0.45}" cy="${300-r*1.2}" r="${r*0.5}" fill="${Y}"/></g>`}
  s+=lbl(90,350,'1 KÝ CƠ',30,R,u,0.2)+lbl(350,350,'1 KÝ MỠ',30,'#a06a00',u,e.t1);
  s+=lbl(220,60,'CÙNG TRỌNG LƯỢNG',36,G,u,e.t2)+lbl(220,530,'KHÁC KHÔNG GIAN',38,'#fff',u,e.t3,'middle',R);
  return s},
 // gain muscle, not fat
 grow(u,e){let s='';const p=pop(u,0.1,0.45),k=1+0.12*Math.sin(cl(u-0.5)*Math.PI*3);
  if(p>0) s+=`<g transform="translate(220 190) scale(${p*k*9}) translate(-12 -12)">${(IC['biceps-flexed']||'').replace('<svg','<svg x="0" y="0" width="24" height="24" stroke="'+G+'"')}</g>`;
  s+=lbl(220,400,'TĂNG CƠ ✓',56,'#fff',u,0.4,'middle',G);
  const q=pop(u,e.t2,0.3);if(q>0) s+=`<g opacity="${q}">${lbl(220,500,'TĂNG MỠ',46,R,u,e.t2)}<line x1="110" y1="486" x2="330" y2="486" stroke="${R}" stroke-width="7" stroke-linecap="round" transform="scale(${q} 1)" transform-origin="110 486"/></g>`;
  return s}
};
function scene(t,e){const u=t-e.a,[op,sc]=anim(t,e.a,e.b,0.35);
 return `<div class=scene style="left:${e.x||550}px;top:${e.y||370}px;opacity:${op};transform:scale(${sc})"><svg viewBox="0 0 440 560" width="${e.w||500}" height="${Math.round((e.w||500)*560/440)}">${SC[e.s](u,e)}</svg></div>`}
// ---------- generic reusable scenes ----------
function icon(name,x,y,size,color,sw=2.2){const s=IC[name]||'';return `<g transform="translate(${x-size/2} ${y-size/2}) scale(${size/24})">${s.replace(/<svg[^>]*>/,'').replace('</svg>','').replace(/<(path|circle|rect|line|polyline|polygon|ellipse)/g,`<$1 fill="none" stroke="${color}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round"`)}</g>`}
function popg(u,a,cx,cy,inner,d=0.35){const p=pop(u,a,d);return p>0?`<g transform="translate(${cx} ${cy}) scale(${p}) translate(${-cx} ${-cy})">${inner}</g>`:''}
function wrapT(txt,n){const w=txt.split(' ');const L=[];let c='';for(const x of w){if((c+' '+x).trim().length>n){L.push(c.trim());c=x}else c+=' '+x}L.push(c.trim());return L}
function textLines(x,y,txt,size,color,u,a,n=16,bg=null){return wrapT(txt,n).map((l,i)=>lbl(x,y+i*size*1.2,l,size,color,u,a+i*0.08,'middle',bg)).join('')}
Object.assign(SC,{
 // items:[[icon,label,at,color?,mark?]] up to 3, stacked; mark 'x'|'ok'
 icons(u,e){let s=e.title?textLines(220,58,e.title,36,G,u,0,18):'';const n=e.items.length,top=e.title?(n==1?150:120):60,h=(560-top-10)/n;
  e.items.forEach(([ic,l,a,c,mk],i)=>{const cy=top+h*i+h*(n>1?0.3:0.38),col=c||G,sz=Math.min(130,h*(n>1?0.42:0.55));const bob=Math.sin((u-a)*3)*4;
   s+=popg(u,a,220,cy,`<circle cx="220" cy="${cy+bob}" r="${sz*0.62}" fill="${col}22"/>`+icon(ic,220,cy+bob,sz,col,2));
   s+=textLines(220,cy+sz*0.62+(n>1?(n>=4?26:30):38),l,n>1?(n>=4?25:30):36,INK,u,a+0.15,n>1?(n>=4?28:22):16);
   if(mk){const q=pop(u,a+0.5,0.3);if(q>0)s+=`<g transform="translate(${220+sz*0.55} ${cy-sz*0.4}) scale(${q})"><circle r="30" fill="${mk=='x'?R:G}"/><text y="12" font-size="40" font-weight="800" fill="#fff" text-anchor="middle" font-family="BVP">${mk=='x'?'✗':'✓'}</text></g>`}});
  return s},
 // two sides: L:[icon,label,at,color], R:[...], mid:'VS'|'≠'|'→', markL/markR:'x'|'ok' at tm
 versus(u,e){let s=e.title?textLines(220,58,e.title,34,G,u,0,20):'';const cy=e.title?250:220;
  [[e.L,110],[e.R,330]].forEach(([it,x],k)=>{if(!it)return;const [ic,l,a,c]=it,col=c||G;s+=popg(u,a,x,cy,`<circle cx="${x}" cy="${cy}" r="80" fill="${col}22"/>`+icon(ic,x,cy,110,col,2));s+=textLines(x,cy+130,l,30,INK,u,a+0.15,11)});
  const ma=Math.max(e.L?e.L[2]:0,e.R?e.R[2]:0);s+=lbl(220,cy+14,e.mid||'VS',42,R,u,ma+0.1);
  for(const [side,x] of [['markL',110],['markR',330]]){if(!e[side])continue;const q=pop(u,e.tm||ma+0.6,0.3);if(q>0)s+=`<g transform="translate(${x+60} ${cy-60}) scale(${q})"><circle r="34" fill="${e[side]=='x'?R:G}"/><text y="14" font-size="46" font-weight="800" fill="#fff" text-anchor="middle" font-family="BVP">${e[side]=='x'?'✗':'✓'}</text></g>`}
  if(e.foot) s+=textLines(220,520,e.foot,34,'#fff',u,e.tf||ma+1,22,e.footc||R);
  return s},
 // numbered steps: steps:[[label,at]]
 steps(u,e){let s=e.title?textLines(220,58,e.title,36,G,u,0,18):'';const top=e.title?140:60,n=e.steps.length,h=Math.min(120,(540-top)/n);
  e.steps.forEach(([l,a,c],i)=>{const y=top+i*h+h/2,p=pop(u,a);if(p<=0)return;const col=c||G;
   s+=`<g opacity="${cl((u-a)/0.2)}" transform="translate(${(1-p)*-40} 0)"><circle cx="58" cy="${y}" r="32" fill="${col}"/><text x="58" y="${y+13}" font-size="36" font-weight="800" fill="#fff" text-anchor="middle" font-family="BVP">${i+1}</text>`+(()=>{let fs=32,wn=15,lh=36,L=wrapT(l,wn);if(L.length*lh>h-8){fs=27;wn=18;lh=31;L=wrapT(l,wn)}if(L.length*lh>h-8){fs=23;wn=22;lh=27;L=wrapT(l,wn)}return L.map((t,j,A)=>`<text x="106" y="${y+fs*0.38+(j-(A.length-1)/2)*lh}" font-size="${fs}" font-weight="800" fill="${INK}" font-family="BVP">${t}</text>`).join('')})()+`</g>`});
  return s},
 // plant with yellow leaves; t1 scissors cut leaf (✗), t2 roots glow (label root), t3 green again
 tree(u,e){let s=e.title?textLines(220,58,e.title,34,G,u,0,20):'';const g=cl((u-(e.t3||99))/0.8);
  const lc=(i)=>{const yel=[230,190,60],grn=[46,140,80];const m=g;return `rgb(${yel.map((v,k)=>Math.round(v+(grn[k]-v)*m)).join(',')})`};
  s+=`<path d="M150 470 h140 l-16 70 h-108z" fill="#b5651d"/><rect x="214" y="250" width="12" height="225" fill="#6b4226"/>`;
  [[170,280,-30],[270,300,30],[160,360,-35],[280,380,35],[220,230,0]].forEach(([x,y,r],i)=>s+=`<ellipse cx="${x}" cy="${y}" rx="44" ry="22" transform="rotate(${r} ${x} ${y})" fill="${lc(i)}"/>`);
  const gl=e.t2!==undefined?cl((u-e.t2)/0.5):0;
  s+=`<g opacity="${0.35+0.65*gl}"><path d="M220 475 q-30 30 -70 50 M220 475 q0 35 0 60 M220 475 q30 30 70 50" stroke="${gl>0?R:'#6b4226'}" stroke-width="${4+4*gl}" fill="none"/></g>`;
  if(e.t1!==undefined&&u>e.t1){const q=pop(u,e.t1,0.3);s+=`<g transform="translate(330 270) scale(${q})">`+icon('scissors',0,0,80,INK)+`<circle cx="0" cy="0" r="52" fill="none" stroke="${R}" stroke-width="7"/><line x1="-36" y1="-36" x2="36" y2="36" stroke="${R}" stroke-width="7"/></g>`}
  if(e.lt1) s+=lbl(330,360,e.lt1,28,R,u,e.t1+0.2);
  (e.causes||[]).forEach(([l,a],i)=>{s+=lbl(i%2?330:110,150+Math.floor(i/2)*0+i*0,'',1,INK,u,a);s+=lbl(i%2?345:95,(e.title?140:90)+Math.floor(i/2)*50,l,28,'#fff',u,a,'middle',['#b5651d',B,'#7c4dff'][i%3])});
  if(e.lt2) s+=textLines(220,515,e.lt2,34,'#fff',u,e.t2+0.2,22,G);
  return s},
 // pipe with debris; level rises at t1 (0..1 by lv1); labels
 pipe(u,e){let s=e.title?textLines(220,58,e.title,34,G,u,0,20):'';
  const lv=(e.t1!==undefined?eo((u-e.t1)/1):0)*(e.lv||0.8)+0.12;
  s+=`<rect x="30" y="200" width="380" height="140" rx="20" fill="#cfd8dc" stroke="${INK}" stroke-width="5"/>`;
  s+=`<rect x="34" y="${336-120*lv}" width="372" height="${120*lv}" rx="14" fill="#7c8c4a"/>`;
  const sp=Math.max(0.15,1-lv);for(let i=0;i<6;i++){const x=40+((u*240*sp+i*70)%360);s+=`<circle cx="${x}" cy="${215+((i*37)%(120*(1-lv)+1))}" r="9" fill="${B}" opacity="${0.4+0.6*sp}"/>`}
  if(e.l0) s+=lbl(220,410,e.l0,32,INK,u,0.2);
  if(e.l1) s+=textLines(220,470,e.l1,34,'#fff',u,(e.t1||0)+0.6,22,R);
  return s},
 // line chart: pts:[[label,val,at]], band:[lo,hi,at]
 chart(u,e){let s=e.title?textLines(220,52,e.title,32,G,u,0,22):'';const X0=50,X1=410,Y0=430,Y1=130;const vals=e.pts.map(p=>p[1]);const mn=e.min||Math.min(...vals)-10,mx=e.max||Math.max(...vals)+10;
  const px=i=>X0+(X1-X0)*i/(e.pts.length-1),py=v=>Y0-(Y0-Y1)*(v-mn)/(mx-mn);
  s+=`<line x1="${X0}" y1="${Y0}" x2="${X1}" y2="${Y0}" stroke="${INK}" stroke-width="3"/>`;
  if(e.band&&u>e.band[2]){const q=cl((u-e.band[2])/0.5);s+=`<rect x="${X0-10}" y="${py(e.band[1])}" width="${(X1-X0+20)*q}" height="${py(e.band[0])-py(e.band[1])}" fill="${G}" opacity="0.22"/>`+lbl(X1-10,py(e.band[1])-10,e.band[3]||'',26,G,u,e.band[2]+0.3,'end')}
  let d='';e.pts.forEach(([l,v,a],i)=>{if(u<a)return;d+=(d?'L':'M')+px(i)+' '+py(v);});
  if(d)s+=`<path d="${d}" stroke="${B}" stroke-width="6" fill="none" stroke-linejoin="round"/>`;
  e.pts.forEach(([l,v,a],i)=>{if(u<a)return;s+=popg(u,a,px(i),py(v),`<circle cx="${px(i)}" cy="${py(v)}" r="12" fill="${B}"/><text x="${px(i)}" y="${py(v)-22}" font-size="30" font-weight="800" fill="${INK}" text-anchor="middle" font-family="BVP">${v}</text>`)});
  if(e.foot) s+=textLines(220,510,e.foot,32,'#fff',u,e.tf,22,G);
  return s},
 // staircase of stages, highlight / arrow from i to j at t1
 stairs(u,e){let s=e.title?textLines(220,52,e.title,32,G,u,0,22):'';const n=e.st.length,w=360/n;
  e.st.forEach(([l,c],i)=>{const h=60+i*55,x=40+i*w,y=470-h,p=eo((u-0.1*i)/0.4);s+=`<rect x="${x+4}" y="${470-h*p}" width="${w-8}" height="${h*p}" rx="10" fill="${c||'#9fb8a8'}"/><text x="${x+w/2}" y="505" font-size="28" font-weight="800" fill="${INK}" text-anchor="middle" font-family="BVP">${l}</text>`});
  if(e.arr&&u>e.t1){const [i,j]=e.arr,q=eo((u-e.t1)/0.6),x1=40+i*w+w/2,x2=40+j*w+w/2,y1=470-(60+i*55)-30,y2=470-(60+j*55)-30;
   s+=`<path d="M${x1} ${y1} Q ${(x1+x2)/2} ${Math.min(y1,y2)-110} ${x1+(x2-x1)*q} ${y1+(y2-y1)*q}" stroke="${R}" stroke-width="8" fill="none" stroke-linecap="round"/>`}
  if(e.foot) s+=textLines(220,130,e.foot,34,'#fff',u,e.tf,20,R);
  return s},
 // big word transform: w1 shown, struck at t1, replaced by w2 at t2
 swap(u,e){let s=e.title?textLines(220,80,e.title,34,G,u,0,20):'';
  s+=lbl(220,230,e.w1,60,INK,u,0.1);
  if(u>e.t1){const q=eo((u-e.t1)/0.4);s+=`<line x1="${220-e.w1.length*19*q}" y1="210" x2="${220+e.w1.length*19*q}" y2="210" stroke="${R}" stroke-width="9" stroke-linecap="round"/>`+lbl(220,300,e.w1b||'',40,R,u,e.t1+0.2)}
  if(u>e.t2) s+=lbl(220,420,e.w2,58,'#fff',u,e.t2,'middle',G);
  if(e.foot) s+=textLines(220,510,e.foot,30,INK,u,e.tf||e.t2+0.6,24);
  return s}
});

SC.sugar=function(u,e){let s=e.title?textLines(220,58,e.title,34,G,u,0,20):'';
 const fill=0.85;s+=`<path d="M110 150 L140 470 H300 L330 150 Z" fill="#fff" stroke="${INK}" stroke-width="6"/>`;
 const sw=eo((u-(e.t2||99))/1.0);const col=`rgb(${Math.round(244+(255-244)*sw)},${Math.round(140+(255-140)*sw)},${Math.round(40+(255-40)*sw)})`;
 s+=`<path d="M${110+30*(1-fill)} ${470-320*fill} L140 466 H300 L${330-30*(1-fill)} ${470-320*fill} Z" fill="${col}" opacity="0.85"/>`;
 const n=e.n||6;for(let i=0;i<n;i++){const a=(e.t1||0)+i*0.35;if(u<a)continue;const p=cl((u-a)/0.45),y=40+p*(200+i*8);
  s+=`<g transform="translate(${170+(i%3)*45} ${y}) rotate(${-30+p*20})" opacity="${1-cl((u-a-0.45)/0.3)}"><ellipse cx="0" cy="0" rx="26" ry="16" fill="#cfd8dc" stroke="${INK}" stroke-width="3"/><rect x="18" y="-4" width="60" height="8" rx="4" fill="#cfd8dc" stroke="${INK}" stroke-width="2"/><circle cx="-4" cy="-6" r="6" fill="#fff"/><circle cx="6" cy="-2" r="5" fill="#fff"/></g>`;
  s+=lbl(390,140+((i)%n)*0,'',1,INK,u,a);}
 if(u>(e.t1||0)) s+=lbl(220,120,(e.l1||'5–6 MUỖNG ĐƯỜNG'),36,INK,u,e.t1||0);
 if(e.t2!==undefined) s+=lbl(220,530,e.l2||'= LY NƯỚC ĐƯỜNG',44,'#fff',u,e.t2,'middle',R);
 return s};
