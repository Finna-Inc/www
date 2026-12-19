/* Native disclosures handle pointer, Enter, Space and Tab. Scope these to each header. */
(() => {
  for (const header of document.querySelectorAll('.sg .sg-header')) {
    const menus = Array.from(header.querySelectorAll('details'));
    function closeExcept(current) {
      for (const menu of menus) if (menu !== current) menu.open = false;
    }
    for (const menu of menus) {
      menu.addEventListener('toggle', () => {
        if (!menu.open) return;
        closeExcept(menu);
        // The guide can open a menu with its example halfway down a short screen.
        const panel = menu.lastElementChild;
        if (panel.getBoundingClientRect().bottom > window.innerHeight &&
            header.getBoundingClientRect().top > parseFloat(getComputedStyle(header).top) + 1) {
          header.scrollIntoView({block:'start', behavior:'instant'});
        }
      });
    }
    document.addEventListener('focusin', event => {
      closeExcept(header.contains(event.target) ? event.target.closest('details') : null);
    });
    document.addEventListener('click', event => {
      if (!header.contains(event.target) || !event.target.closest('details') || event.target.closest('a')) closeExcept();
    });
    document.addEventListener('keydown', event => {
      if (event.key !== 'Escape' || document.querySelector('dialog[open]')) return;
      const active = menus.find(menu => menu.open);
      if (!active) return;
      closeExcept();
      active.querySelector('summary').focus();
    });
    matchMedia('(max-width:920px)').addEventListener('change', () => closeExcept());
  }

  // At Home examples keep selection local to the component instance.
  const compact = matchMedia('(max-width:760px)');
  for (const grid of document.querySelectorAll('.sg .sg-desks')) {
    const desks = Array.from(grid.querySelectorAll('button[data-sg-desk]'));
    function activate(selected) {
      for (const button of desks) {
        const active = selected === button;
        button.setAttribute('aria-expanded', String(active));
        document.getElementById(button.getAttribute('aria-controls')).hidden = !active;
      }
    }
    for (const button of desks) {
      button.addEventListener('click', () => {
        const open = button.getAttribute('aria-expanded') === 'true';
        if (open && !compact.matches) return;
        activate(open ? null : button);
        if (!open && compact.matches) {
          const top = button.getBoundingClientRect().top;
          if (top < parseFloat(getComputedStyle(button).scrollMarginTop) || top > innerHeight * .55) {
            button.scrollIntoView({block:'start', behavior:'instant'});
          }
        }
      });
    }
    compact.addEventListener('change', () => {
      if (!compact.matches && !grid.querySelector('[aria-expanded="true"]')) activate(desks[0]);
    });
  }
  for (const process of document.querySelectorAll('.sg .sg-how, .sg .sg-ask')) {
    const steps = process.querySelectorAll('details[name]');
    for (const step of steps) step.addEventListener('toggle', () => {
      if (step.open) for (const other of steps) if (other !== step) other.open = false;
    });
  }
  for (const question of document.querySelectorAll('.sg .sg-paper')) {
    const options = question.querySelectorAll('.sg-option');
    for (const option of options) option.addEventListener('click', () => {
      for (const item of options) item.setAttribute('aria-pressed', String(item === option));
      question.querySelector('.sg-result').textContent = option.dataset.feedback;
    });
  }

  for (const modal of document.querySelectorAll('.sg dialog.sg-film')) {
    const player = modal.querySelector('video');
    let trigger;
    for (const button of document.querySelectorAll('.sg .sg-watch[aria-controls]')) {
      if (button.getAttribute('aria-controls') !== modal.id) continue;
      button.addEventListener('click', () => {
        trigger = button;
        modal.showModal();
        modal.scrollTop = 0;
        if (!player.hasAttribute('poster')) {
          player.poster = player.dataset.poster;
          for (const item of player.querySelectorAll('[data-src]')) item.src = item.dataset.src;
          player.load();
        }
        player.play().catch(() => { /* Keep native controls available. */ });
      });
    }
    modal.querySelector('.sg-dismiss').addEventListener('click', () => modal.close());
    modal.addEventListener('click', event => { if (event.target === modal) modal.close(); });
    modal.addEventListener('close', () => {
      const message = modal.querySelector('.sg-feedback');
      if (message) message.textContent = '';
      player.pause();
      player.currentTime = 0;
      if (trigger?.offsetWidth) trigger.focus({preventScroll:true});
    });
  }

  // Keep the example local. Real sites omit data-sg-preview and use their own routes.
  for (const demo of document.querySelectorAll('[data-sg-preview]')) {
    const status = demo.querySelector(':scope > .sg-feedback');
    let timer;
    function preview(event) {
      const action = event.target.closest('a,button');
      if (!action || action.matches('.sg-watch, .sg-dismiss, .sg-option, [data-sg-desk]')) return;
      if (action.closest('.sg-tabs')) {
        event.preventDefault();
        const key = action.hash.slice(2);
        for (const link of demo.querySelectorAll('.sg-tabs a')) {
          if (link === action) link.setAttribute('aria-current', 'page');
          else link.removeAttribute('aria-current');
        }
        for (const page of demo.querySelectorAll('[data-sg-page]')) {
          page.hidden = page.dataset.sgPage !== key;
        }
        const original = demo.closest('.fd-panel')?.querySelector('.fd-description a');
        if (original) original.hash = action.hash;
        return;
      }
      if (action.classList.contains('sg-skip')) {
        event.preventDefault();
        demo.querySelector('#site-content').focus({preventScroll:true});
        window.scrollTo({top:0, behavior:'instant'});
        return;
      }
      event.preventDefault();
      if (action.classList.contains('sg-word')) {
        demo.scrollIntoView({block:'start'});
        demo.querySelector('.sg-word').focus({preventScroll:true});
        return;
      }
      const toggle = action.closest('details')?.querySelector('summary');
      if (toggle) toggle.focus({preventScroll:true});
      const label = action.getAttribute('aria-label') || action.textContent.trim();
      const message = action.closest('dialog')?.querySelector('.sg-feedback') || status;
      status.textContent = '';
      message.textContent = 'Preview only · ' + label;
      clearTimeout(timer);
      timer = setTimeout(() => { message.textContent = ''; }, 2500);
    }
    demo.addEventListener('click', preview);
    demo.addEventListener('auxclick', event => {
      if (event.button === 1 && event.target.closest('a')) preview(event);
    });
  }
})();

// A single listening gesture when a different question is opened.
// The static portrait remains the fallback and the only reduced-motion frame.
(() => {
  if (!document.querySelector('.sg .sg-freya')) return;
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
    if(!img?.naturalWidth||!bounds.width||bounds.bottom<=0||bounds.top>=window.innerHeight)return;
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
      if(t>=1||!holder.isConnected||!holder.getClientRects().length||lessMotion.matches||document.hidden){finish();return}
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
    const item=event.target.closest('.sg .sg-freya .sg-exchange > summary')?.parentElement;
    if(!item||item.open||lessMotion.matches)return;
    requestAnimationFrame(()=>{if(item.open)listen(item.closest('.sg-freya')?.querySelector('.sg-freya-portrait'))});
  });
  lessMotion.addEventListener?.('change',()=>{if(lessMotion.matches)stop()});
  document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
  window.addEventListener('hashchange',()=>stop());
})();
