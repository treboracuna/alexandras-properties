/* Ezra public pages. Every moving thing here is the product doing its job. */
(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=x=>Math.max(0,Math.min(1,x)),io=k=>k*k*(3-2*k),out=k=>1-(1-k)**3;
const money=c=>'$'+(c/100).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});

/* 1. the statement. 1,284 marks, one for each line. All but one find their client. */
const st=$('#state');
if(st){
 const N=1284,TOTAL=1438250,ODD=2700,cv=$('canvas',st),c=cv.getContext('2d'),field=$('.field',st),M=$('#m'),D=$('#d');
 let W,H,d,cols,rows,px,py,odd,wide,t0=null,phase='check',tp=0,raf=0,seed=11;
 const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,len=Array.from({length:N},()=>.32+.6*rnd()**1.4);
 const size=()=>{const r=field.getBoundingClientRect();W=r.width;H=r.height;d=Math.min(devicePixelRatio||1,2);cv.width=Math.round(W*d);cv.height=Math.round(H*d);
  wide=innerWidth>820;cols=Math.max(12,Math.round(Math.sqrt(N*W/H*(wide?.34:.42))));rows=Math.ceil(N/cols);px=W/cols;py=H/rows;
  odd=Math.floor(cols*(wide?.36:.5))*rows+Math.floor(rows*(wide?.42:.6))};
 const at=i=>[Math.floor(i/rows)*px,(i%rows+.5)*py];
 const draw=now=>{
  const t=(now-t0)/1000,p=phase==='check'?cl((t-.35)/3.1):1,e=io(p),head=e*(N+40),q=phase==='check'?0:(now-tp)/1000;
  c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,W,H);const th=Math.max(1.6,Math.min(py*.42,5)),[ox,oy]=at(odd);
  const dim=phase==='ask'?1-.62*io(cl(q/.7)):1,r=q*Math.max(W,H)*.95;
  for(let i=0;i<N;i++){if(i===odd)continue;const[x,y]=at(i),g=cl((head-i)/40);let a=.15+.6*g*dim;
   if(phase==='check'&&g>0&&g<1)a=1;
   if(phase==='done'){const k=cl((r-Math.hypot(x-ox,y-oy))/120);a=.38+(.75-.38)*k+(k>0&&k<1?.5*(1-k):0)}
   c.fillStyle='#fff';c.globalAlpha=Math.min(1,a);c.fillRect(x,y-th/2,len[i]*px*.86,th)}
  c.globalAlpha=1;
  const k=phase==='ask'?out(cl(q/.6)):phase==='done'?1-out(cl(q/.5)):0,w=px*.8+k*(wide?px*.9:px*.8),h=th+k*(wide?9:7);
  c.fillStyle=head>odd&&phase!=='done'?'#E6D3AE':phase==='done'?'#fff':'rgba(255,255,255,.15)';
  if(k>0){c.save();c.globalAlpha=k;c.fillStyle='#131F40';c.fillRect(ox-7,oy-h/2-7,w+14,h+14);c.restore()}
  c.fillRect(ox,oy-h/2,w,h);
  if(phase==='ask'){const L=out(cl((q-.35)/.6));c.strokeStyle='#E6D3AE';c.lineWidth=2;c.beginPath();
   if(wide){const cw=$('.card',st).offsetLeft-field.offsetLeft;c.moveTo(ox+w,oy);c.lineTo(ox+w+(cw-ox-w)*L,oy)}else{c.moveTo(ox+w/2,oy+h/2);c.lineTo(ox+w/2,oy+h/2+(H-oy)*L)}c.stroke()}
  if(phase==='check'){const m=Math.round((TOTAL-ODD)*e);M.textContent=money(m);D.textContent=money(TOTAL-m);
   if(p>=1){phase='ask';tp=now;st.classList.add('asking')}}
  if(phase==='done'){const f=out(cl(q/.6));M.textContent=money(TOTAL-Math.round(ODD*(1-f)));D.textContent=money(Math.round(ODD*(1-f)))}
 };
 const settled=now=>phase==='ask'?now-tp>1200:phase==='done'?now-tp>2600:false;
 const loop=now=>{if(t0===null)t0=now;draw(now);raf=settled(now)?0:requestAnimationFrame(loop)};
 const wake=()=>{if(!raf)raf=requestAnimationFrame(loop)};
 const still=()=>{t0=-1e5;tp=-1e5;draw(0)};
 const open=()=>{if(calm){phase='ask';st.classList.add('asking');M.textContent=money(TOTAL-ODD);D.textContent=money(ODD);still()}else wake()};
 $$('.pick button',st).forEach(b=>b.addEventListener('click',()=>{const n=b.textContent;$('#whose').textContent=n;phase='done';tp=performance.now();st.classList.remove('asking');st.classList.add('done');$('.after .big',st).focus({preventScroll:true});calm?still():wake()}));
 $('#again').addEventListener('click',()=>{phase='check';t0=null;st.classList.remove('done','asking');if(calm)open();else wake()});
 size();new ResizeObserver(()=>{size();if(t0!==null)calm?still():draw(performance.now())}).observe(field);
 // it starts when it can be seen, so nobody misses the count
 new IntersectionObserver((es,o)=>es.forEach(e=>{if(e.isIntersecting){o.disconnect();open()}}),{threshold:.25}).observe(field);
}

/* 2. one client in four places, then on one page. The scroll does the filing. */
const crack=$('.crack');
if(crack&&!calm){
 const pin=$('.pin',crack),S=$$('.scrap',crack),one=$('.one',crack),h=$$('.pin .h>*',crack);
 const P=()=>innerWidth>820?[[-32,-8,-5],[-9,19,2.5],[13,-13,4],[33,13,-3]]:[[-13,-9,-5],[13,3,4],[-13,14,3],[12,27,-4]];
 let q=false;const go=()=>{q=false;const r=crack.getBoundingClientRect(),p=cl((72-r.top)/(r.height-innerHeight)),k=io(cl((p-.16)/.42)),v=io(cl((p-.5)/.2)),w=pin.clientWidth,hh=pin.clientHeight,pos=P();
  S.forEach((s,i)=>{const[x,y,a]=pos[i],m=1-k;s.style.transform=`translate(-50%,-50%) translate(${x/100*w*m}px,${(y/100*m-.02*k)*hh}px) rotate(${a*m}deg) scale(${1-.25*k})`;s.style.opacity=1-v;s.style.visibility=v>=1?'hidden':''});
  one.style.opacity=v;one.style.transform=`translateX(-50%) translateY(${(1-v)*30}px) scale(${.94+.06*v})`;
  const u=io(cl((p-.4)/.12)),z=io(cl((p-.54)/.12));h[0].style.opacity=1-u;h[1].style.opacity=z;h[0].style.visibility=u>=1?'hidden':'';h[1].style.visibility=z<=0?'hidden':''};
 const ask=()=>{if(!q){q=true;requestAnimationFrame(go)}};addEventListener('scroll',ask,{passive:true});addEventListener('resize',ask);go();
}

/* 3. four questions an owner asks; each one opens the screen that answers it */
const tabs=$$('.asks button');
const show=b=>{tabs.forEach(t=>{const on=t===b;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;$('#'+t.getAttribute('aria-controls')).hidden=!on})};
tabs.forEach((b,i)=>{b.addEventListener('click',()=>show(b));b.addEventListener('keydown',e=>{const n=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(n){const t=tabs[(i+n+tabs.length)%tabs.length];show(t);t.focus()}})});

/* the menu closes itself */
const menu=$('.menu');if(menu){addEventListener('click',e=>{if(!menu.contains(e.target))menu.open=false});addEventListener('keydown',e=>{if(e.key==='Escape')menu.open=false})}

/* the demo form */
const f=$('#lead');
if(f){const btn=$('.btn',f),err=$('.err',f),FAIL='That did not go through. Give it a minute and try again, or call (956) 381-0055.';
 let begun=false;f.addEventListener('input',()=>{if(begun)return;begun=true;if(window.gtag)gtag('event','lead_form_start',{form:'Ezra demo'})});
 f.addEventListener('submit',e=>{e.preventDefault();err.textContent='';
  const p=$('#f-phone'),n=p.value.replace(/\D/g,'').length;if(!$('#f-email').value.trim()&&n<10){err.textContent=n?'That phone number looks short. Check it, or add an email.':'Add a phone number or an email so we can reach you.';p.focus();return}
  btn.disabled=true;
  fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}}).then(r=>{if(!r.ok){err.textContent=FAIL;return}
   if(window.gtag)gtag('event','generate_lead',{form:'Ezra demo'});if(window.fbq)fbq('track','Lead',{content_name:'Ezra demo'});
   f.classList.add('sent');$('.ok h2',f).focus()}).catch(()=>{err.textContent=FAIL}).then(()=>{btn.disabled=false})})}
})();
