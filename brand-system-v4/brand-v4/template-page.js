/* Standalone templates only. Generated from brand/prototype.html by build_ai.py. */
'use strict';

const header = document.querySelector('header');
const menus = Array.from(header.querySelectorAll('details'));
function hideMenus(keep) {
  menus.forEach(menu => { if (menu !== keep) menu.open = false; });
}
menus.forEach(menu => {
  menu.addEventListener('toggle', () => { if (menu.open) hideMenus(menu); });
});
document.addEventListener('focusin', e => {
  if (!header.contains(e.target)) hideMenus();
  else hideMenus(e.target.closest('details'));
});
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape' || document.querySelector('dialog[open]')) return;
  const open = menus.find(m => m.open);
  if (open) { hideMenus(); open.querySelector('summary').focus(); }
});

const film = document.querySelector('#film video');

let restore;
document.addEventListener('click', e => {
  const button = e.target.closest('[data-open]');
  if (button) {
    restore = button.closest('details')?.querySelector('summary') || button;
    const modal = document.getElementById(button.dataset.open);
    hideMenus();
    modal.showModal();
    modal.scrollTop = 0;
    if (modal.id === 'film') {
      if (!film.getAttribute('poster')) {
        film.poster = film.dataset.poster;
        film.querySelectorAll('[data-src]').forEach(item => { item.src = item.dataset.src; });
        film.load();
      }
      film.play().catch(() => { /* Playback is also available through native controls. */ });
    }
    return;
  }
  if (e.target.closest('.dismiss')) { e.target.closest('dialog').close(); return; }
  if (e.target.matches('dialog')) { e.target.close(); return; }
  if (!e.target.closest('header details') || e.target.closest('header a')) hideMenus();
});
document.querySelectorAll('dialog').forEach(modal => {
  modal.addEventListener('close', () => {
    if (modal.id === 'film') {
      film.pause();
      film.currentTime = 0;
    }

    if (restore?.offsetWidth) restore.focus({preventScroll:true});
  });
});
document.addEventListener('click', event => {
  const answer = event.target.closest('.option');
  if (!answer) return;
  const question = answer.closest('.paper');
  question.querySelectorAll('.option').forEach(button => button.setAttribute('aria-pressed',String(answer===button)));
  question.querySelector('.feedback').textContent = answer.dataset.answerKey === '3'
    ? 'Yes. June 30 is the end of the second quarter. The SEP IRA’s Q2 statement matches the account and the date.'
    : 'Look for the same account and the same date. June 30 is the end of the second quarter.';
});

// Selecting another desk keeps the corresponding record beside its question.
// At narrow widths the record is in the reading order below its own button.
document.addEventListener('click', event => {
 const button=event.target.closest('button[data-desk]');
 if(!button) return;
 const grid=button.closest('.desks');
 const compact=window.matchMedia('(max-width:760px)').matches;
 const expanded=button.getAttribute('aria-expanded')==='true';
 if(expanded && !compact) return;
 grid.querySelectorAll('button[data-desk]').forEach(item=>{
   const selected=item===button && !expanded;
   item.setAttribute('aria-expanded',String(selected));
   document.getElementById(item.getAttribute('aria-controls')).hidden=!selected;
 });
 if(compact && !expanded) {
   const top=button.getBoundingClientRect().top;
   if(top<header.getBoundingClientRect().bottom || top>window.innerHeight*.55)
     button.scrollIntoView({block:'start',behavior:'instant'});
 }
});
const narrowScreen=window.matchMedia('(max-width:760px)');
narrowScreen.addEventListener?.('change',()=>{
 const first=document.querySelector('main [data-desk]');
 if(!narrowScreen.matches && first && !document.querySelector('main [data-desk][aria-expanded=true]')) first.click();
 hideMenus();
});
document.addEventListener('toggle',event=>{
 const d=event.target;
 if(!d.open || !d.matches('details[name]'))return;
 const group=d.getAttribute('name');
 document.querySelectorAll('main details[name]').forEach(other=>{
   if(other!==d && other.getAttribute('name')===group)other.open=false;
 });
},true);
window.matchMedia('(max-width:920px)').addEventListener?.('change',()=>hideMenus());


// A single listening gesture when a different question is opened.
// The static portrait remains the fallback and the only reduced-motion frame.
(() => {
  const lessMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  let stop = () => {};
  const clamp=(v,l=0,h=1)=>Math.min(h,Math.max(l,v));
  function smooth(v){v=clamp(v);return v*v*(3-2*v)}
  const studies=[{key:'glass',eyes:[[504,542,45,45],[790,541,43,44]],center:[627,627,1254],body:[437,560,636,525,.89]}];
  class Model{
 constructor(id){
   this.id=id;this.s=studies[id];let [cx,cy,h]=this.s.center;
   this.cx=cx;this.cy=cy;this.f=1/h;
   let [rx,ry,fx,fy,d]=this.s.body;
   // A domed face, overlapping hood and rounded lower hull.
   let N=181,H=this.H=new Float32Array(N*N);
   for(let j=0;j<N;j++)for(let i=0;i<N;i++){
     let x=i*9-180,y=j*9-180,nx=(x-cx)/rx,ny=(y-cy)/ry;
     let B=1-nx*nx-ny*ny;
     let hull=rx*Math.sqrt(.14+.86*Math.max(-.12,B))*.91;
     let face=Math.max(0,1-((x-fx)/(rx*.73))**2-((y-fy)/230)**2);
     let lip=Math.max(0,1-((x-cx-104+1.12*(y-273))/202)**2)*smooth((695-y)/331);
     H[j*N+i]=d*(hull-136+face*face*56+lip*20);
   }
 }
 depth(x,y){
   let i=x/9+20,j=y/9+20;
   if(i<=0||i>=180||j<=0||j>=180)return -22;
   let x1=i|0,y1=j|0,m=181*y1+x1,l=i-x1,t=j-y1,H=this.H;
   return (1-t)*(H[m]+l*(H[m+1]-H[m]))+t*(H[m+181]+l*(H[m+182]-H[m+181]));
 }
 pose(g){
   this.g=g;
   const C=Math.cos,S=Math.sin;
   let a=g.yaw,b=g.pitch,r=g.roll;
   let c=C(r),s=S(r),x=C(a),y=S(a),p=C(b),q=S(b);
   this.a=c*x+s*q*y;this.b=-s*p;this.c=c*y-s*q*x;
   this.d=s*x-c*q*y;this.e=c*p;this.h=s*y+c*q*x;
   let det=this.a*this.e-this.b*this.d;
   this.mx=this.e/det;this.my=-this.b/det;this.mz=-this.d/det;this.mw=this.a/det;
   this.rx=(this.mx*this.c+this.my*this.h);this.ry=(this.mz*this.c+this.mw*this.h);
 }
 texture(data,w){
   this.src=data;this.w=w;this.pristine=new Uint8ClampedArray(data);
   this.lids=[];this.closed=-1;
   let s=w/1254;
   // Interpolate the surrounding material beneath each eyelid. A curved aperture closes over the fixed bead.
   for(let eye of this.s.eyes){
     let [cx,cy,rx,ry]=eye.map(n=>n*s), max=1.145;
     let pix=[],values=[];
     for(let j=Math.floor(cy-ry*max);j<=cy+ry*max;j++)for(let i=Math.floor(cx-rx*max);i<=cx+rx*max;i++){
       let x=(i+.5-cx)/rx,y=(j+.5-cy)/ry,rr=x*x+y*y;
       if(rr>max*max)continue;
       let idx=(j*w+i)*4,t=Math.sqrt(max*max-x*x);
       let top=(Math.floor(cy-t*ry)*w+i)*4,bot=(Math.floor(cy+t*ry)*w+i)*4;
       let mix=clamp(.5+.5*y/t);
       let noise=0;
       pix.push(idx);
       for(let ch=0;ch<3;ch++){
        let A=0,B=0;
        for(let l=-3;l<=3;l++){
          let k=Math.round(l*.035*rx),p=Math.round(ry*.08);
          A+=data[top+ch+4*(k-w*p)];B+=data[bot+ch+4*(k+w*p)]
        }
        values.push((A*(1-mix)+B*mix)/7+noise)
       }
       values.push(x,y,Math.min(1,(max*max-rr)*6),Math.max(0,1-x*x));
     }
     this.lids.push({idx:new Int32Array(pix),v:new Float32Array(values)});
   }
 }
 eyes(close){
   if(this.closed===close)return;
   this.closed=close;
   let src=this.src,base=this.pristine;
   for(let lid of this.lids){
     let {idx,v}=lid;
     for(let i=0,n=0;i<idx.length;i++,n+=7){
       let p=idx[i],x=v[n+3],y=v[n+4],curve=(.12-.26*x*x)*close;
       let delta=Math.abs(y-curve),opening=Math.pow(1-close,1.35)*1.46;
       let cover=close===0?0:clamp((delta-opening+.12)*11)*v[n+5];
       let edge=clamp((.112-Math.abs(delta-opening))*19)*clamp((.951-Math.abs(x))*8)*smooth((close-.68)/.31);
       for(let c=0;c<3;c++){
         let skin=base[p+c]+cover*(v[n+c]-base[p+c]);
         src[p+c]=skin+edge*(16-skin);
       }
     }
   }
 }
 // Inverse projection of the lit relief at the mesh vertices. Evaluate the depth field at the camera intersection.
 vertex(u,v,row,k){
   let X=(u-.5)/this.f-this.g.x,Y=(v-.5)/this.f-this.g.y;
   let x=this.cx+this.mx*X+this.my*Y,y=this.cy+this.mz*X+this.mw*Y;
   x-=this.g.lean*Math.max(0,this.cy+110-y);
   let z=this.depth(x,y);
   for(let r=0;r<3;r++)z=this.depth(x-this.rx*z,y-this.ry*z);
   x-=this.rx*z;y-=this.ry*z;
   row[k]=x*this.w/1254-.5;row[k+1]=y*this.w/1254-.5;
   let highlight=0;
   if(this.g.glint!==0){
     let l=(x+.7*y-610-165*this.g.glint)/69;
     let m=(x-.33*y-656+71*this.g.glint)/48;
     let gl=(1/(1+l*l*l*l)+.72/(1+m*m*m*m))*19;
     highlight=gl*(smooth((433-y)/190)+smooth((y-680)/188)+smooth((Math.abs(x-this.cx)-238)/132))*Math.abs(this.g.glint);
   }
   row[k+2]=highlight;
 }
 draw(g,out,N){
   this.pose(g);this.eyes(g.blink);
   const tex=this.src,W=this.w,span=N>=520?10:6,count=Math.ceil(N/span),iw=1/N;
   if(!this.rowA||this.rowA.length!==3*count+3){this.rowA=new Float32Array(3*count+3);this.rowB=new Float32Array(3*count+3)}
   let A=this.rowA,B=this.rowB;
   for(let m=0;m<=count;m++)this.vertex((m*span+.5)*iw,.5*iw,A,3*m);
   for(let j=0;j<N;j+=span){
     for(let m=0;m<=count;m++)this.vertex((m*span+.5)*iw,(j+span+.5)*iw,B,3*m);
     let end=Math.min(j+span,N);
     for(let v=j;v<end;v++){
       let t=(v-j)/span,inv=1-t,dest=4*v*N;
       let x=A[0]*inv+B[0]*t,y=A[1]*inv+B[1]*t,lit=A[2]*inv+B[2]*t;
       for(let col=0,k=3;col<N;col+=span,k+=3){
         let xx=A[k]*inv+B[k]*t,yy=A[k+1]*inv+B[k+1]*t,ll=A[k+2]*inv+B[k+2]*t;
         let dx=(xx-x)/span,dy=(yy-y)/span,dl=(ll-lit)/span,last=Math.min(N,col+span);
         for(let u=col;u<last;u++,x+=dx,y+=dy,lit+=dl,dest+=4){
           if(x<=0||x>=W-1||y<=0||y>=W-1){out[dest+3]=0;continue}
           let i=x|0,l=y|0,a=(i+l*W)<<2,b=a+W*4;
           if((tex[a+3]|tex[b+3]|tex[a+7]|tex[b+7])===0){out[dest+3]=0;continue}
           let fx=x-i,fy=y-l,r=(1-fx)*(1-fy),s=fx*(1-fy),p=(1-fx)*fy,q=fx*fy;
           for(let c=0;c<4;c++){
             let z=tex[a+c]*r+tex[a+4+c]*s+tex[b+c]*p+tex[b+4+c]*q;
             out[dest+c]=c===3?z:z+(1-.0037*z)*lit;
           }
         }
         x=xx;y=yy;lit=ll;
       }
     }
     let buf=B;B=A;A=buf;
   }
 }
}

  function pose(a){
    const dip=smooth((a-.035)/.26)*(1-smooth((a-.53)/.46));
    const blink=smooth((a-.19)/.075)*(1-smooth((a-.28)/.115));
    return {x:8*dip,y:-5*dip,yaw:.069*dip,roll:.052*dip,pitch:.031*dip,lean:.011*dip,blink,glint:.34*dip};
  }
  function listen(holder) {
    stop();
    if(lessMotion.matches||document.hidden||!holder?.isConnected)return;
    const img=holder.querySelector('img'),bounds=holder.getBoundingClientRect();
    if(!img?.naturalWidth||bounds.bottom<=0||bounds.top>=window.innerHeight)return;
    const paint=document.createElement('canvas'),source=document.createElement('canvas');
    const size=Math.min(512,Math.max(192,Math.round(bounds.width*(window.devicePixelRatio||1.5))));
    const W=Math.min(672,Math.ceil(size*1.35));
    source.height=source.width=W;paint.height=paint.width=size;
    const input=source.getContext('2d',{willReadFrequently:true}),ctx=paint.getContext('2d');
    if(!input||!ctx)return;
    const model=new Model(0);
    model.f=1/1254;
    input.imageSmoothingQuality='high';
    input.drawImage(img,0,0,W,W);
    const buf=ctx.createImageData(size,size);
    try{model.texture(input.getImageData(0,0,W,W).data,W)}catch{return}
    paint.setAttribute('aria-hidden','true');
    let raf=0,began,last;
    const finish=()=>{
      cancelAnimationFrame(raf);
      paint.remove();
      holder.classList.remove('responding');
      stop=()=>{};
    };
    stop=finish;
    function frame(ms) {
      if(began===undefined)began=ms;
      const t=(ms-began)/1440;
      if(t>=1||!holder.isConnected||lessMotion.matches||document.hidden){finish();return}
      if(last===undefined||ms-last>=30){
        last=ms;
        model.draw(pose(t),buf.data,size);
        ctx.putImageData(buf,0,0);
        if(!paint.parentNode){holder.appendChild(paint);holder.classList.add('responding')}
      }
      raf=requestAnimationFrame(frame);
    }
    raf=requestAnimationFrame(frame);
  }
  document.addEventListener('click',event=>{
    const item=event.target.closest('.exchange > summary')?.parentElement;
    if(!item||item.open||lessMotion.matches)return;
    requestAnimationFrame(()=>{if(item.open)listen(item.closest('.freya')?.querySelector('.freya-portrait'))});
  });
  document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
  window.addEventListener('hashchange',()=>stop());
})();
// Preview behaviour only. The parent ignores messages from other frames.
if (window.parent !== window) {
  window.addEventListener('pageshow', () => {
    window.parent.postMessage({type:'finna-template', page:document.body.dataset.template}, '*');
  });
}
let feedbackTimer;
document.addEventListener('click', event => {
  const link = event.target.closest('a[data-preview-link]');
  if (!link) return;
  event.preventDefault();
  const status = document.querySelector('.sg-feedback');
  status.textContent = 'Preview only · ' + link.textContent.trim();
  clearTimeout(feedbackTimer);
  feedbackTimer = setTimeout(() => { status.textContent = ''; }, 2500);
});
