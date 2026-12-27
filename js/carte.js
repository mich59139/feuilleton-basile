/* Les cartes du feuilleton : un même moteur pour six cartes d'époque.
   Les positions sont en pixels de chaque carte (js/donnees.js, écrit par sources/construit.py). */
(()=>{
'use strict';
/* sans la bibliothèque de carte, le texte reste lisible sur toute la largeur */
if(!window.L||!window.CARTES){document.documentElement.classList.add('sans-carte');return}
const C=window.CARTES,RACINE=window.RACINE||'',CALME=matchMedia('(prefers-reduced-motion:reduce)');
const NET=devicePixelRatio>1.4&&!(navigator.connection&&navigator.connection.saveData),TS=NET?256:512,DZ=NET?-1:0;
const VIDE='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const el=(n,c,h)=>{const e=document.createElement(n);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e};
const fichier=(k,m)=>`${RACINE}cartes/${k}/${m}.webp`,pt=(x,y)=>L.latLng(-y,x),borne=(v,a,b)=>Math.max(a,Math.min(b,v));
for(const f of Object.values(C.fonds))f.a=f.m.map(l=>new Set(l));

/* un morceau de carte n'est demandé que s'il existe ; sur un écran très fin, le niveau supérieur donne un dessin plus net */
const Morceaux=L.GridLayer.extend({
  initialize(k,o){this.k=k;L.GridLayer.prototype.initialize.call(this,{tileSize:TS,minZoom:-14,maxZoom:6,updateWhenZooming:false,keepBuffer:1,...o})},
  /* sur un écran ordinaire, le niveau le plus fin des deux est préféré : le trait reste net */
  _setView(c,z,np,nu){let t=NET?Math.round(z):Math.ceil(z-.3);t=t>this.options.maxZoom||t<this.options.minZoom?undefined:this._clampZoom(t);
    if(!nu){this._tileZoom=t;if(this._abortLoading)this._abortLoading();this._updateLevels();this._resetGrid();if(t!==undefined)this._update(c);if(!np)this._pruneTiles();this._noPrune=!!np}
    this._setZoomTransforms(c,z)},
  _initTile(t){L.GridLayer.prototype._initTile.call(this,t);t.style.width=t.style.height=TS+1+'px'},
  createTile(c,fini){
    const i=el('img'),n=DZ-c.z,f=C.fonds[this.k],p=512*2**n;i.alt='';i.decoding='async';
    const la=c.x>=0&&c.y>=0&&c.x*p<f.l&&c.y*p<f.h&&(n>1||f.a[n].has(c.x+'-'+c.y));
    i.onload=()=>fini(null,i);i.onerror=()=>{i.onerror=null;i.src=VIDE};
    const s=la?(window.MORCEAU||fichier)(this.k,`${n}-${c.x}-${c.y}`):VIDE;s.then?s.then(u=>i.src=u):i.src=s;return i}
});

/* une route : les points des tronçons, bout à bout ; un signe - devant un tronçon le fait lire à l'envers */
const chemin=t=>{const P=[];for(const k of (t||'').split(' ').filter(Boolean)){const v=C.routes[k.replace(/^-/,'')],q=[];for(let i=0;i<v.length;i+=2)q.push([v[i],v[i+1]]);if(k[0]==='-')q.reverse();for(const a of q){const b=P[P.length-1];if(!b||b[0]!==a[0]||b[1]!==a[1])P.push(a)}}
  let s=0;P.forEach((a,i)=>{if(i)s+=Math.hypot(a[0]-P[i-1][0],a[1]-P[i-1][1]);a[2]=s});return P};
const cadre=P=>{const X=P.map(p=>p[0]),Y=P.map(p=>p[1]);return[Math.min(...X),Math.min(...Y),Math.max(...X),Math.max(...Y)]};

class Carte{
  constructor(boite,o={}){
    this.b=boite;this.o=o;this.k=null;this.n=0;this.R=[];this.P=[];this.E=[];this.av=1;boite.classList.add('carte');
    const f=!o.fixe;this.d=el('div','fond');boite.prepend(this.d);
    this.m=L.map(this.d,{crs:L.CRS.Simple,zoomControl:false,attributionControl:false,zoomSnap:0,zoomDelta:1,wheelPxPerZoomLevel:140,wheelDebounceTime:16,zoomAnimation:false,minZoom:-9,maxZoom:1.2,scrollWheelZoom:!!o.roue,dragging:f,touchZoom:f,doubleClickZoom:f,boxZoom:false,keyboard:f}).setView(pt(0,0),-3);
    this.s=el('div','sur','<svg aria-hidden="true"><path class="passe"/><path class="bord"/><path class="trait"/><path class="vif"/><circle r="7"/></svg><div class="noms"></div>');boite.append(this.s);
    this.v=$('svg',this.s);this.N=$('.noms',this.s);this.q=$$('path',this.v);this.t=$('circle',this.v);
    this.m.on('move zoom resize',()=>this.place());
    this.m.on('zoomend',()=>{if(this.pose&&!this.vol)this.noms()});
    if(f)this.m.on('dragend',()=>setTimeout(()=>{if(this.vol||!this.k)return;const f=C.fonds[this.k],c=this.m.getCenter(),k=2**this.m.getZoom(),x=borne(c.lng,0,f.l),y=borne(-c.lat,0,f.h);if(Math.abs(x-c.lng)*k>3||Math.abs(y+c.lat)*k>3)this.m.panTo(pt(x,y),{animate:!CALME.matches})},350));
    if(f){const z=el('div','zoom','<button type="button" aria-label="Agrandir">+</button><button type="button" aria-label="Réduire">−</button>');boite.append(z);$$('button',z).forEach((b,i)=>b.onclick=()=>{this.fini();const v=borne(this.m.getZoom()+(i?-1:1),this.m.getMinZoom(),this.m.getMaxZoom());CALME.matches?this.m.setView(this.m.getCenter(),v,{animate:false}):this.m.flyTo(this.m.getCenter(),v,{duration:.45})});
      if(!o.roue){this.m.on('click',()=>this.m.scrollWheelZoom.enable());this.m.on('mouseout',()=>this.m.scrollWheelZoom.disable())}
      this.m.on('dragstart',()=>this.fini())}
    let r=0;new ResizeObserver(()=>{clearTimeout(r);r=setTimeout(()=>{if(!boite.clientWidth)return;this.m.invalidateSize({pan:false});if(this.k)this.mini();if(this.e)this.montrer(this.e,{vite:true,garde:true})},120)}).observe(boite)}
  mini(){const f=C.fonds[this.k],s=this.m.getSize();this.m.setMinZoom(Math.log2(Math.min(s.x/f.l,s.y/f.h))-.25)}
  /* change de carte */
  fond(k){if(k===this.k)return;(this.c||[]).forEach(c=>c.remove());this.k=k;const f=C.fonds[k],B=L.latLngBounds(pt(0,0),pt(f.l,f.h));this.b.dataset.fond=k;
    const c=(a,b,o)=>new Morceaux(k,{bounds:B,minNativeZoom:DZ-a,maxNativeZoom:DZ-b,...o}).addTo(this.m);
    this.c=[c(f.n,2),c(1,1,{minZoom:DZ-1}),c(0,0,{minZoom:DZ})];this.mini();if(this.o.change)this.o.change(k)}
  fini(){this.vol=false;this.m.stop()}
  marges(e,s=this.m.getSize()){const p=this.o.marges?this.o.marges(s,e):[];const g=Math.min(96,s.x*.13);return[p[0]??borne(s.y*.13,60,84),p[1]??g,p[2]??Math.max(Math.min(78,s.y*.14),(($('.source',this.b)||{}).offsetHeight||0)+22),p[3]??g]}
  /* où se placer pour tout voir */
  vise(e){const Q=e.l.map(l=>C.lieux[l[0]].slice(1)).concat((e.c||[]).map(k=>C.lieux[k].slice(1)),chemin(e.r)),[x0,y0,x1,y1]=cadre(Q),S=this.m.getSize(),[cx,cy]=this.o.couvre?this.o.couvre(S):[0,0],s={x:S.x-cx,y:S.y-cy},[h,d,b,g]=this.marges(e,s),H=h+(e.o?Math.min(130,s.y*.2):0);
    const f=C.fonds[this.k],w=x1-x0,t=y1-y0,plein=Math.log2(Math.max(s.x/f.l,s.y/f.h));let z=borne(Math.min(e.z??0,w?Math.log2(Math.max(40,s.x-g-d)/w):9,t?Math.log2(Math.max(40,s.y-H-b)/t):9),this.m.getMinZoom(),this.m.getMaxZoom());if(z<plein&&!e.epingles&&w*2**plein<s.x-36&&t*2**plein<s.y-(e.o?H:0)-44)z=plein;const k=2**z;
    /* la carte remplit le cadre : pas de bande vide quand elle est assez grande */
    const serre=(c,lon,taille)=>{const m=taille/2/k,j=18/k;return lon*k>=taille?borne(c,m-j,lon-m+j):lon/2};
    return{c:pt(serre((x0+x1)/2+(d-g)/2/k,f.l,s.x)-cx/2/k,serre((y0+y1)/2+(b-H)/2/k,f.h,s.y)-cy/2/k),z}}
  /* montre une étape : la carte se déplace, puis la route se trace et les noms apparaissent */
  montrer(e,{vite=false,garde=false}={}){
    if(!this.b.clientWidth){this.e=e;return}this.m.invalidateSize({pan:false});const jeton=++this.n,k=C.lieux[e.l[0][0]][0],neuf=k!==this.k,doux=!vite&&!CALME.matches,avant=this.k;this.e=e;this.fini();this.pose=false;
    this.s.classList.remove('pret');cancelAnimationFrame(this.a);
    const suite=()=>{if(jeton!==this.n)return;this.vol=false;this.pose=true;this.noms();this.s.classList.add('pret');this.trace(garde||!doux)};
    const pars=()=>{if(jeton!==this.n)return;this.fond(k);this.P=e.p?[chemin(e.p)]:[];this.R=chemin(e.r);this.av=garde?1:0;this.b.style.setProperty('--f',e.f||'');this.b.style.setProperty('--e',e.e||'');
      const v=this.vise(e);
      if(!doux){this.m.setView(v.c,v.z,{animate:false});this.place();suite();return}
      if(neuf)this.m.setView(v.c,v.z-.55,{animate:false});
      const a=this.m.getCenter(),k2=2**Math.min(v.z,this.m.getZoom()),dist=Math.hypot(a.lng-v.c.lng,a.lat-v.c.lat)*k2+Math.abs(this.m.getZoom()-v.z)*160;
      if(dist<2){this.place();suite();return}
      this.vol=true;this.m.once('moveend',suite);this.m.flyTo(v.c,v.z,{duration:neuf?1.1:borne(.7+dist/900,.8,2.1),easeLinearity:.22})};
    if(neuf&&avant&&doux){this.b.classList.add('voile');setTimeout(()=>{if(jeton!==this.n){this.b.classList.remove('voile');return}pars();this.b.classList.remove('voile')},260)}else pars()}
  /* la route se dessine */
  trace(vite){const R=this.R;if(!R.length||vite){this.av=1;this.place();return}
    const lg=R[R.length-1][2]*2**this.m.getZoom(),D=borne(700+lg*1.7,900,2600);let t0=0;this.av=0;
    const pas=t=>{t0=t0||t;const u=Math.min(1,(t-t0)/D);this.av=u<.5?2*u*u:1-(2-2*u)**2/2;this.place();if(u<1)this.a=requestAnimationFrame(pas)};this.a=requestAnimationFrame(pas)}
  /* noms des lieux : chacun cherche la place où il ne cache ni un autre nom, ni un point, ni un bouton */
  noms(){const e=this.e;if(!e)return;this.N.textContent='';this.E=[];const s=this.m.getSize(),{k,x:ox,y:oy}=this.repere(),bb=this.b.getBoundingClientRect(),[cx,cy]=this.o.couvre?this.o.couvre(s):[0,0],dans=[cx+6,cy+6,s.x-cx-12,s.y-cy-12];
    const X=(a,b)=>Math.max(0,Math.min(a[0]+a[2],b[0]+b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[1]+a[3],b[1]+b[3])-Math.max(a[1],b[1]));
    const obst=$$('[data-gene]',this.b).filter(n=>n.offsetWidth).map(n=>{const r=n.getBoundingClientRect();return[r.left-bb.left-5,r.top-bb.top-5,r.width+10,r.height+10]});
    if(e.o){const[n,l]=e.o.split('@'),q=C.lieux[l],i=el('img','objet');i.src=`${RACINE}images/objets/${n}.webp`;i.alt='';const h=borne(s.y*.21,84,168),w=Math.min(h/C.objets[n],s.x*.42),H=w*C.objets[n];i.style.width=w+'px';i.style.height=H+'px';this.N.append(i);const px=borne(q[1]*k+ox,w/2+8,s.x-w/2-8)-(q[1]*k+ox);this.E.push({n:i,x:q[1],y:q[2],dx:px-w/2,dy:-H-15});obst.push([q[1]*k+ox+px-w/2+w*.1,q[2]*k+oy-H-15,w*.8,H+6])}
    const court=s.x-cx<560;   /* sur un petit cadre, les noms secondaires s'effacent, leur point reste */
    const G=e.l.map(([l,nom,bis],i)=>{if(court&&bis){const q=C.lieux[l],p=el('i','point');this.N.append(p);this.E.push({n:p,x:q[1],y:q[2],dx:0,dy:0});obst.push([q[1]*k+ox-9,q[2]*k+oy-9,18,18]);return null}const q=C.lieux[l],chef=!i&&!e.nu,p=el('i','point'+(chef?' vif':'')),n=el('span','nom'+(chef?' vif':''),nom);this.N.append(p,n);const x=q[1]*k+ox,y=q[2]*k+oy,w=n.offsetWidth,h=n.offsetHeight,r=chef?15:11,g=r*.75;
      this.E.push({n:p,x:q[1],y:q[2],dx:0,dy:0});
      return{n,q,x,y,w,h,r,i,j:0,c:[[r,-h/2],[-r-w,-h/2],[-w/2,-r-h],[-w/2,r],[g,-g-h],[-g-w,-g-h],[g,g],[-g-w,g],[-g-8,-r-h],[g+8-w,-r-h],[-g-8,r],[g+8-w,r]]}}).filter(Boolean);
    /* la route compte aussi : un nom évite de la recouvrir */
    const V=[];for(const P of [this.R,...this.P])for(let i=0,d=-99;i<P.length;i++){const q=P[i][2]*k;if(q-d>16){d=q;V.push([P[i][0]*k+ox-5,P[i][1]*k+oy-5,10,10])}}
    const boite=(g,j)=>[g.x+g.c[j][0],g.y+g.c[j][1],g.w,g.h],prix=(g,j)=>{const a=boite(g,j);let p=j*14+(a[2]*a[3]-X(a,dans))*8;const m=[a[0]-4,a[1]-3,a[2]+8,a[3]+6];for(const f of G)if(f!==g)p+=X(m,boite(f,f.j))*6+X(a,[f.x-f.r,f.y-f.r,2*f.r,2*f.r])*5;for(const o of obst)p+=X(a,o)*6;for(const v of V)p+=X(a,v)*1.6;return p};
    let mieux=1e12,J=[];for(let d=0;d<12;d++){G.forEach((g,i)=>g.j=d?(d*5+i*7)%12:0);for(let n=0;n<8;n++){let ch=false;for(const g of G){let b=g.j,m=prix(g,b);for(let j=0;j<12;j++){const p=prix(g,j);if(p<m-.5){m=p;b=j}}if(b!==g.j){g.j=b;ch=true}}if(!ch)break}
      const t=G.reduce((a,g)=>a+prix(g,g.j),0);if(t<mieux-.5){mieux=t;J=G.map(g=>g.j)}}
    G.forEach((g,i)=>{g.j=J[i];const a=boite(g,g.j),dx=g.c[g.j][0]+(borne(a[0],cx+6,Math.max(cx+6,s.x-g.w-6))-a[0]);this.E.push({n:g.n,x:g.q[1],y:g.q[2],dx,dy:g.c[g.j][1]})});this.place()}
  repere(){const z=this.m.getZoom(),o=this.m.latLngToContainerPoint(pt(0,0));return{k:2**z,x:o.x,y:o.y}}
  /* tout ce qui est posé sur la carte suit ses mouvements, sans changer de taille */
  place(){const{k,x,y}=this.repere(),f=v=>v.toFixed(1);
    for(const e of this.E)e.n.style.transform=`translate(${f(e.x*k+x+e.dx)}px,${f(e.y*k+y+e.dy)}px)`;
    const D=(P,a)=>{if(!P.length)return'';const F=P[P.length-1][2]*a;let d='';for(let i=0;i<P.length;i++){const p=P[i];if(p[2]>F){const q=P[i-1],u=(F-q[2])/(p[2]-q[2]);this.w=[q[0]+(p[0]-q[0])*u,q[1]+(p[1]-q[1])*u];return d+'L'+f(this.w[0]*k+x)+' '+f(this.w[1]*k+y)}d+=(i?'L':'M')+f(p[0]*k+x)+' '+f(p[1]*k+y);this.w=p}return d};
    this.q[0].setAttribute('d',this.P.map(p=>D(p,1)).join(''));const r=this.av>0?D(this.R,this.av):'';for(let i=1;i<4;i++)this.q[i].setAttribute('d',r);
    const m=this.R.length&&this.av>0&&this.av<1;this.t.style.display=m?'':'none';if(m){this.t.setAttribute('cx',f(this.w[0]*k+x));this.t.setAttribute('cy',f(this.w[1]*k+y))}
    if(this.o.place)this.o.place(k,x,y)}
}
window.Carte=Carte;
})();
