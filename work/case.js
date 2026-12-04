/* Case study pages: the homepage's jelly-dot cursor, a nav that settles a border once you scroll, and one gentle reveal. */
(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const blob=(cx,cy,r,n,t,amp,seed)=>{const P=[];for(let i=0;i<n;i++){const a=i/n*Math.PI*2,k=1+amp*(Math.sin(t*1.7+i*1.3+seed)*.6+Math.sin(t*2.9+i*2.1)*.4);P.push([cx+Math.cos(a)*r*k*1.06,cy+Math.sin(a)*r*k*(Math.sin(a)>0?.9:1)])}
 let d='';for(let i=0;i<n;i++){const a=P[(i-1+n)%n],b=P[i],c=P[(i+1)%n],e=P[(i+2)%n];if(!i)d+=`M${b[0].toFixed(1)},${b[1].toFixed(1)}`;d+=`C${(b[0]+(c[0]-a[0])/6).toFixed(1)},${(b[1]+(c[1]-a[1])/6).toFixed(1)} ${(c[0]-(e[0]-b[0])/6).toFixed(1)},${(c[1]-(e[1]-b[1])/6).toFixed(1)} ${c[0].toFixed(1)},${c[1].toFixed(1)}`}return d+'Z'};
/* ---------- cursor: a jelly dot ---------- */
if(matchMedia('(pointer:fine)').matches){
 const bd=document.getElementById('bdot'),bp=document.getElementById('bdP'),root=document.documentElement;
 const HOT='a,button,summary,label,select,[role=button],[role=tab],.tile,.jelly,.gal div,[data-cursor]';
 let x=-1e4,y=-1e4,lx=x,ly=y,hot=false,sx=0,sy=0,vsx=0,vsy=0,ang=0,R=6,press=0,live=false;
 addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;x=e.clientX;y=e.clientY;if(!live){live=true;lx=x;ly=y}root.classList.add('bc-on');const t=e.target;
  hot=!!(t.closest&&t.closest(HOT));bd.classList.toggle('off',!!(t.closest&&t.closest('input,textarea,[contenteditable]')))});
 addEventListener('pointerdown',e=>{if(e.pointerType==='mouse')press=1});
 document.addEventListener('pointerleave',()=>root.classList.remove('bc-on'));
 // coming back from another tab, window or an embedded video: show the dot again right away
 const back=e=>{if(e&&e.clientX!=null&&e.pointerType!=='touch'){x=e.clientX;y=e.clientY}if(live)root.classList.add('bc-on')};
 document.addEventListener('pointerenter',back);document.addEventListener('mouseover',back);addEventListener('focus',()=>back());document.addEventListener('visibilitychange',()=>{if(!document.hidden)back()});
 const tick=t=>{requestAnimationFrame(tick);if(!live)return;
  const dx=x-lx,dy=y-ly;lx=x;ly=y;const v=Math.hypot(dx,dy);
  if(v>.5)ang=Math.atan2(dy,dx);
  // stretch follows speed on a spring, so it wobbles back when you stop
  const target=RM?0:Math.min(v/22,.7);vsx+=(target-sx)*.22;vsx*=.72;sx+=vsx;
  vsy+=(press*.45-sy)*.3;vsy*=.6;sy+=vsy;press*=.82;
  R+=((hot?17:6)-R)*.2;
  const st=1+sx,sq=(1/(1+sx*.7))*(1-sy);
  const amp=RM?0:(hot?.07:.02)+Math.abs(vsx)*.25;
  bd.style.translate=`${x}px ${y}px`;
  bp.setAttribute('d',blob(0,0,R,9,t/300,amp,1.3));
  bp.setAttribute('transform',`rotate(${(ang*180/Math.PI).toFixed(1)}) scale(${st.toFixed(3)} ${sq.toFixed(3)})`);
  const h=(R-6)/11;bp.setAttribute('fill',`color-mix(in srgb, var(--accent) ${Math.round(100-78*h)}%, transparent)`);bp.removeAttribute('stroke');
 };requestAnimationFrame(tick);
}


/* back to the homepage: step back in history when we came from it, so it reopens where you left off */
document.querySelectorAll('a.back,a.back2').forEach(a=>a.addEventListener('click',e=>{try{const r=document.referrer&&new URL(document.referrer);if(r&&r.origin===location.origin&&!/\/work\//.test(r.pathname)&&history.length>1){e.preventDefault();history.back()}}catch(err){}}));
const nav=document.querySelector('nav');addEventListener('scroll',()=>nav.classList.toggle('stuck',scrollY>8),{passive:true});
if(!RM&&'IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
 document.querySelectorAll('.glance>div,.sec,.fig,.next').forEach(el=>{if(el.getBoundingClientRect().top>innerHeight*.9){el.classList.add('rv');io.observe(el)}})}
document.querySelectorAll('video').forEach(v=>{v.muted=true;const p=v.play&&v.play();if(p)p.catch(()=>{})});
})();
