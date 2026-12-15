const ease=x=>1+2.70158*Math.pow(x-1,3)+1.70158*Math.pow(x-1,2);
const cl=x=>Math.max(0,Math.min(1,x));
function anim(t,a,b,d=0.28){const i=cl((t-a)/d),o=cl((b-t)/0.2);return [Math.min(i,o),i<1?0.6+0.4*ease(i):1,o]}
function hl(text,kw){let h=text;for(const k of kw)h=h.split(k).join('\u0001'+k+'\u0002');return h.split('\u0001').join('<b>').split('\u0002').join('</b>')}
function seek(t){
 let h='<div class=logo><img src="/home/claude/v/logo_nerci_card.png" style="width:393px"></div><div class=pill>'+(TL.pill||'HỎI ĐÁP DINH DƯỠNG · BS HÙNG')+'</div>';
 for(const s of TL.subs){ if(t>=s.a&&t<s.b){const i=cl((t-s.a)/0.1);const L=s.text.length,w=L>35?"white-space:normal;width:960px;top:1030px;text-align:center;line-height:1.2;font-size:48px;":"";h+=`<div class=sub style="${w}transform:translateX(-50%) scale(${0.94+0.06*i})">${hl(s.text,s.kw)}</div>`} }
 for(const e of TL.el){ if(t<e.a||t>=e.b) continue; const [op,sc]=anim(t,e.a,e.b);
  const st=(x)=>`style="opacity:${op};transform:${x} scale(${sc})"`;
  if(e.kind=='big') {const f1=Math.min(80,900/(0.64*e.l1.length)),f2=Math.min(42,900/(0.66*e.l2.length));h+=`<div class=big ${st('translateX(-50%)')}><div class=b1 style="font-size:${f1}px">${e.l1}</div><br><div class=b2 style="font-size:${f2}px;transform:rotate(-2deg) scale(${cl((t-e.a-0.5)/0.25)})">${e.l2}</div></div>`}
  if(e.kind=='tagL') h+=`<div class=tag style="left:40px;opacity:${op};transform:translateX(${(1-cl((t-e.a)/0.3))*-60}px)"><div class=n>${e.n}</div><div class=r>${e.r}</div></div>`;
  if(e.kind=='tagR') h+=`<div class=tag style="right:40px;opacity:${op};transform:translateX(${(1-cl((t-e.a)/0.3))*60}px)"><div class=n>${e.n}</div><div class=r>${e.r}</div></div>`;
  if(e.kind=='question') h+=`<div class=q style="opacity:${op};transform:translateY(${(1-ease(cl((t-e.a)/0.35)))*80}px)"><div class=h>?&nbsp; ${e.h}</div><div class=t>${e.t}</div></div>`;
  if(e.kind=='poll'){const r=t>=e.reveal?`<div class=rv style="opacity:${cl((t-e.reveal)/0.3)}">${e.rt||'Số 1 cũng có, số 2 cũng có!'}</div>`:'';
     h+=`<div class=poll ${st('translateX(-50%)')}><div class=ph>${e.ph||'ĐOÁN XEM! BÌNH LUẬN 1 HAY 2?'}</div><div class=opts><div class="op o1">${e.o1||'1 · DỄ NGỦ'}</div><div class="op o2">${e.o2||'2 · KHÓ NGỦ'}</div></div>${r}</div>`}
  if(e.kind=='card'){ let r=''; for(const [k,txt,ta] of e.rows){ if(t<ta) continue; const p=cl((t-ta)/0.25);
     const ic=k=='ok'?IC['circle-check']:k=='no'?IC['circle-x']:k=='dot'?IC['circle-dot']:''; r+=`<div class="row ${k}" style="opacity:${p};transform:translateX(${(1-p)*30}px)">${ic}${txt}</div>`}
     h+=`<div class=card ${st('translateX(-50%)')}><div class=ic>${e.icons.map(n=>IC[n]||'').join('')}</div><div class=rows>${r}</div></div>` }
  if(e.kind=='warn') h+=`<div class=warn ${st('translateX(-50%)')}><div class=w1>${IC['triangle-alert']}${e.t}</div><br><div class=w2>${e.s}</div></div>`;
  if(e.kind=='scene') h+=scene(t,e);
  if(e.kind=='end') h+=`<div class=end style="opacity:${op};transform:translateY(${(1-ease(cl((t-e.a)/0.35)))*80}px)"><div class=tg>${e.tag}</div><div class=cd><div class=q2>${e.q}</div><div class=c2>${e.c}</div></div></div>`;
 }
 document.getElementById('root').innerHTML=h;
}
