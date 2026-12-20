const sl=[...document.querySelectorAll('.slide')];
let i=Math.min(sl.length-1,Math.max(0,(parseInt(location.hash.slice(1))||1)-1));
const deck=document.getElementById('deck'),nt=document.getElementById('notes'),toc=document.getElementById('toc');
toc.innerHTML=sl.map((s,k)=>`<a href="#${k+1}" data-k="${k}">${k+1}. ${s.dataset.t}</a>`).join('');
toc.addEventListener('click',ev=>{const a=ev.target.closest('a');if(!a)return;ev.preventDefault();go(+a.dataset.k);k=0;paint();toc.classList.remove('on')});
function fit(){const s=Math.min(innerWidth/1920,innerHeight/1080);deck.style.transform=`translate(-50%,-50%) scale(${s})`}

/* 움직임: 장마다 요소를 찾아 차례로 들여보낸다 */
const FX=[
 ['.kicker','fx-right'],['h1,h2','fx-rise'],['.big-num','fx-slam'],
 ['.card,.fac-row>*,.law,.law2,.ex,.result,.aha,.facts>div,.now3>figure,.mach>figure,.cols3>*,.psteps>li,.vs>*,.ppl>*,.quote,.film,.five>*,.ftbl tr,.tt>div','fx-pop'],
 ['.qrpanel','fx-pop'],['.lead,.sub,.by,.cap,.fine,.who,.dv-text>p,li','fx-up'],
 ['.shot:not(.full)>img','fx-kb'],['.sp-photo','fx-img'],['.shot.full>img','fx-fade'],
 ['.split img,.twocol img,.pic','fx-img'],['b.hl','fx-mark']];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
function prep(x){
  if(x.dataset.fx)return;x.dataset.fx=1;
  const tagged=new Set();
  FX.forEach(([q,c])=>x.querySelectorAll(q).forEach(el=>{
    if(tagged.has(el)||el.closest('.frieze,.pg')||el.closest('.stepped>*'))return;
    if(c!=='fx-mark'&&c!=='fx-kb'){let a=el.parentElement;while(a&&a!==x){if(tagged.has(a))return;a=a.parentElement}}
    tagged.add(el);el.classList.add('fx',c)}));
  const order=[...x.querySelectorAll('.fx')];let n=0;
  order.forEach(el=>{if(el.classList.contains('fx-kb')){el.style.setProperty('--d','0s');return}
    el.style.setProperty('--d',Math.min(n*.11+.1,2.4).toFixed(2)+'s');n++});
  x.querySelectorAll('.tgrid').forEach(g=>[...g.children].forEach((t,k)=>{t.classList.add('fx','fx-tile');t.style.setProperty('--d',(.15+(k%7)*.05+Math.floor(k/7)*.07).toFixed(2)+'s')}));
}
function count(x){
  if(RM)return;
  x.querySelectorAll('.facts b,.card .num,.big-num').forEach(b=>{
    const tn=[...b.childNodes].find(c=>c.nodeType===3&&c.textContent.trim());if(!tn)return;
    const raw=tn.__raw??(tn.__raw=tn.textContent);const m=raw.match(/^(\s*)(\d[\d,]*)(.*)$/s);if(!m)return;
    const to=+m[2].replace(/,/g,''),comma=m[2].includes(','),d=parseFloat(getComputedStyle(b).getPropertyValue('--d'))||.3,t0=performance.now()+d*1000,dur=1100;
    const f=now=>{const p=Math.max(0,Math.min(1,(now-t0)/dur)),e=1-Math.pow(1-p,3),v=Math.round(to*e);
      tn.textContent=m[1]+(comma?v.toLocaleString('ko-KR'):String(v).padStart(m[2].length,'0'))+m[3];if(p<1&&x.classList.contains('play'))requestAnimationFrame(f);else tn.textContent=raw};
    requestAnimationFrame(f)});
}
function play(x){prep(x);x.classList.remove('play');void x.offsetWidth;x.classList.add('play');count(x)}

/* 한 장 안 단계 */
let k=0;
const parts=x=>x?[...x.querySelectorAll('.stepped>*:not(i)')]:[];
function paint(){const ps=parts(sl[i]);ps.forEach((e,j)=>{e.classList.toggle('shown',j<k);e.classList.toggle('cur',j===k-1&&k<ps.length)});
  let c=sl[i].querySelector('.stepcount');if(ps.length){if(!c){c=document.createElement('div');c.className='stepcount';sl[i].appendChild(c)}c.textContent=k+' / '+ps.length}}
function next(){const n=parts(sl[i]).length;if(k<n){k++;paint()}else{go(i+1);k=0;paint()}}
function prev(){if(k>0){k--;paint()}else if(i>0){go(i-1);k=parts(sl[i]).length;paint()}}
function go(n){
  i=Math.max(0,Math.min(sl.length-1,n));
  sl.forEach((x,k)=>{x.classList.toggle('on',k===i);if(k===i)play(x);else x.classList.remove('play');x.querySelectorAll('video').forEach(v=>{if(k===i){v.currentTime=0;v.play().catch(()=>{})}else v.pause()})});
  nt.innerHTML='<b>'+(i+1)+' / '+sl.length+'</b>　'+NOTES[i];
  toc.querySelectorAll('a').forEach((a,k)=>a.classList.toggle('cur',k===i));
  history.replaceState(null,'','#'+(i+1));
}
addEventListener('keydown',ev=>{
  const key=ev.key;
  if(key==='r'||key==='R'){play(sl[i]);k=0;paint();return}
  if(['ArrowRight','ArrowDown',' ','PageDown','Enter'].includes(key)){next();ev.preventDefault()}
  else if(['ArrowLeft','ArrowUp','PageUp','Backspace'].includes(key)){prev();ev.preventDefault()}
  else if(key==='Home'){go(0);k=0;paint()}else if(key==='End'){go(sl.length-1);k=0;paint()}
  else if(key==='n'||key==='N')nt.classList.toggle('on');
  else if(key==='g'||key==='G')toc.classList.toggle('on');
  else if(key==='Escape')toc.classList.remove('on');
  else if(key==='f'||key==='F'){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
  else if(key==='p'||key==='P')print();
});
addEventListener('click',ev=>{if(ev.target.closest('#notes,#toc,video'))return;ev.clientX<innerWidth/3?prev():next()});
let tx=null;addEventListener('touchstart',ev=>{tx=ev.touches[0].clientX},{passive:true});
addEventListener('touchend',ev=>{if(tx===null)return;const d=ev.changedTouches[0].clientX-tx;if(Math.abs(d)>50)d<0?next():prev();tx=null});
addEventListener('resize',fit);fit();go(i);paint();requestAnimationFrame(()=>document.body.classList.add('ready'));
