/* Le déroulé : le texte avance, les illustrations se succèdent dans le volet ; sur l'accueil, les affiches s'empilent.
   Tout suit la position de la page : rien ne bouge quand le lecteur s'arrête, sauf la route qui se trace. */
(()=>{
'use strict';
document.documentElement.classList.add('js');
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],borne=(v,a,b)=>Math.max(a,Math.min(b,v));
const C=window.CARTES,CALME=matchMedia('(prefers-reduced-motion:reduce)'),LARGE=matchMedia('(min-width:1000px),(min-width:780px) and (min-aspect-ratio:9/10),(min-width:700px) and (max-height:500px)');
const doux=t=>1-(1-t)**3,elan=t=>1+2.9*(t-1)**3+1.9*(t-1)**2,sin=Math.sin,cos=Math.cos,abs=Math.abs;
const barre=()=>{const o=$$('.onglets').find(o=>o.offsetHeight);return o?o.offsetHeight:0};

/* mouvements des objets. p : l'entrée, de 0 à 1 ; q : la lecture du passage, de 0 à 1 ; b : le volet (W, H) et la place de l'objet (x, y, w, h) */
const M={
  monte:(p,q,b)=>`translateY(${(1-doux(p))*(b.H-b.y)*1.05+(.5-q)*b.H*.05}px) rotate(${(1-doux(p))*-10}deg)`,
  leve:(p,q,b)=>`translateY(${(1-doux(p))*b.h*.62}px)`,
  surgit:(p,q,b)=>`translateY(${(1-elan(borne(p*1.5-.5,0,1)))*b.h}px) rotate(${sin(q*9)*2.2*(1-q)}deg)`,
  tombe:(p,q,b)=>`translateY(${(elan(p)-1)*(b.y+b.h)}px) rotate(${(1-doux(p))*-34}deg)`,
  coiffe:(p,q,b)=>`translateY(${(elan(p)-1)*(b.y+b.h)*.9}px) rotate(${(1-doux(p))*-24+sin(q*8)*3*(1-q)}deg)`,
  roule:(p,q,b)=>`translateX(${(1-doux(p))*(b.W-b.x)*1.05}px) rotate(${(1-doux(p))*300+(q-.5)*8}deg)`,
  balance:(p,q,b)=>`translateY(${(doux(p)-1)*(b.y+b.h)*1.05}px) rotate(${17*cos(q*15)*(1-q)}deg)`,
  glisse:(p,q,b)=>`translate(${(1-doux(p))*(b.W-b.x)*1.05+(.5-q)*b.W*.06}px,${(doux(p)-1)*b.h*.12}px) rotate(${(doux(p)-1)*5}deg)`,
  nage:(p,q,b)=>`translate(${(1-doux(p))*(b.W-b.x)*1.05+(.5-q)*b.W*.08}px,${sin(q*12)*b.h*.05}px) rotate(${sin(p*9)*5*(1-p)+sin(q*12+1)*2}deg)`,
  vole:(p,q,b)=>`translate(${(1-doux(p))*b.W*.5}px,${(doux(p)-1)*(b.y+b.h)+sin(q*16)*b.H*.018}px) rotate(${9-(1-p)*22}deg) scaleX(${p<1?.6+.4*abs(cos(p*16)):1-.12*abs(sin(q*24))})`,
  vole2:(p,q,b)=>`translate(${(doux(p)-1)*b.W*.5}px,${(doux(p)-1)*(b.y+b.h)+sin(q*14+2)*b.H*.02}px) rotate(${-12+(1-p)*22}deg) scaleX(${p<1?.6+.4*abs(sin(p*15)):1-.12*abs(cos(q*22))})`,
  danse:(p,q,b)=>`translateX(${(doux(p)-1)*(b.x+b.w)*1.1}px) rotate(${-5+sin(q*11)*4*(1-q*.5)-(1-p)*16}deg)`,
  danse2:(p,q,b)=>`translateX(${(1-doux(p))*(b.W-b.x)*1.1}px) rotate(${4-sin(q*11)*4*(1-q*.5)+(1-p)*16}deg)`
};

/* place des images d'une vue, d'après la taille du volet */
function mesure(f){
  const c=$('.cadre',f),W=c.clientWidth,H=c.clientHeight;f._W=W;f._H=H;
  f._i=$$('img',c).map((im,n)=>{const w=+im.getAttribute('width'),h=+im.getAttribute('height'),d=im.dataset;
    if(d.m){const [x,y,l,t]=d.m.split(' ').slice(1).map(Number),k=Math.min(W*l/w,H*t/h),a=w*k,b=h*k,B={W,H,x:W*x-a/2,y:y===1?H-b:H*y-b/2,w:a,h:b};
      im.style.cssText=`width:${a}px;height:${b}px;left:${B.x}px;top:${B.y}px`;return{im,m:M[d.m.split(' ')[0]],b:B}}
    const nb=f.dataset.k==='toiles'?2:1,l=W/nb,k=Math.max(l/w,Math.min(Math.max(l/w,H/h),(+d.max||1.35))),a=w*k,b=h*k,[x0,y0,x1,y1]=(d.vise||'.5 .5 .5 .5').split(' ').map(Number);
    im.style.cssText=`width:${a}px;height:${b}px;left:${n*l}px;top:0`;return{im,n,nb,l,X:a-l,Y:b-H,x0,y0,x1,y1}})}
function anime(f,p,q){
  if(f._W!==f.clientWidth||!f._H||f._c!==f.clientHeight){mesure(f);f._c=f.clientHeight}
  if(CALME.matches){p=1;q=.5}
  const s=q*q*(3-2*q);
  for(const i of f._i){
    if(i.m){i.im.style.transform=i.m(p,q,i.b);continue}
    if(i.nb===2){const d=i.n?1:-1,t=(1-doux(p))*f._H*d;i.im.style.transform=`translateY(${t-(i.n?s:1-s)*Math.max(0,i.Y)}px)`;i.im.style.clipPath=i.X>0?`inset(0 ${i.X}px 0 0)`:'none';continue}
    const x=-i.X*(i.x0+(i.x1-i.x0)*s),y=i.Y<0?-i.Y/2:-i.Y*(i.y0+(i.y1-i.y0)*s);
    i.im.style.transform=`translate(${x}px,${y}px) scale(${1+.1*(1-doux(p))})`}
  if(f.dataset.k==='lunette'){const r=(Math.min(f._W,f._H)*.5-28)*doux(borne(p*1.25-.25,0,1));f.style.setProperty('--r',r+'px')}}

/* un épisode : le texte d'un côté, le volet de l'autre */
function suivi(R){
  const P=$$('.pas',R),cote=$('.cote',R),E=JSON.parse($('.etapes',R).textContent),F=$$('figure.vue',cote),boite=$('.carte',cote),credit=$('.source',cote),cpt=$('.nv span',cote),[av,ap]=$$('.nv button',cote);
  const V=E.map(e=>typeof e==='number'?F[e]:boite),U=[boite,...F].filter(v=>V.includes(v));let K=null,etape=-1,attend=false,ici=-1,proche=false;
  const va=i=>{const c=cote.getBoundingClientRect(),y=LARGE.matches?innerHeight*.27:barre()+c.height+22;scrollTo({top:scrollY+P[i].getBoundingClientRect().top-y,behavior:CALME.matches?'instant':'smooth'})};
  P.forEach((p,i)=>{const o=$('.ou',p);if(o)o.onclick=()=>va(i)});av.onclick=()=>va(Math.max(0,ici-1));ap.onclick=()=>va(Math.min(P.length-1,ici+1));
  F.forEach(f=>{const c=$('button.cadre',f);if(c)c.onclick=()=>loupe(f)});
  const lire=()=>{
    if(!proche||!R.offsetHeight)return;
    const H=innerHeight,c=cote.getBoundingClientRect(),a=H*(LARGE.matches?.985:1),b=LARGE.matches?H*.55:c.bottom+(H-c.bottom)*.5,Y=P.map(p=>p.getBoundingClientRect().top),fin=R.getBoundingClientRect().bottom;
    let n=0;for(let i=1;i<Y.length;i++)if(Y[i]<a)n=i;
    let p=n?borne((a-Y[n])/(a-b),0,1):1;if(CALME.matches)p=p<.5?0:1;
    const lu=i=>{const f=a-Y[i],r=i+1<Y.length?Y[i+1]-b:fin-c.bottom;return borne(f/Math.max(1,f+r),0,1)};
    const h=V[n],d=n?V[n-1]:null,seul=h===d||p>=1||!n;
    /* la carte : une étape suit l'autre, ou bien elle reparaît sous une image */
    if(K){let k=-1;if(h===boite)k=h===d&&p<.5?n-1:n;else if(d===boite)k=n-1;
      if(k>=0&&k!==etape){const cachee=!boite.classList.contains('on')||etape<0;etape=k;
        if(cachee&&(h===boite&&n&&p<1)){K.montrer(E[k],{vite:true});K.av=0;K.place();attend=true}else{K.montrer(E[k],{vite:cachee,garde:cachee});attend=false}}
      if(attend&&h===boite&&p>.6){attend=false;K.trace(CALME.matches)}}
    for(const v of U){const on=v===h&&p>0||v===d&&p<1;v.classList.toggle('on',on);if(v!==boite){const i=V.indexOf(v);v.hidden=!on&&(i<n-1||i>n+2)}}
    h.style.zIndex=2;h.style.clipPath=seul?'none':`inset(${((1-p)*100).toFixed(2)}% 0 0 0)`;if(d&&d!==h){d.style.zIndex=1;d.style.clipPath='none'}
    if(h!==boite)anime(h,p,lu(n));if(d&&d!==h&&d!==boite&&p<1)anime(d,1,lu(n-1));
    const m=n&&p<.5?n-1:n;if(m!==ici){ici=m;P.forEach((x,i)=>x.classList.toggle('ici',i===m));cpt.textContent=m+1+' sur '+P.length;av.disabled=!m;ap.disabled=m===P.length-1}};
  R._lire=lire;
  new IntersectionObserver(v=>{proche=v.some(x=>x.isIntersecting);if(proche){if(!K&&window.Carte)K=new Carte(boite,{change:k=>credit.innerHTML=C.fonds[k].t});lire()}},{rootMargin:'600px'}).observe(R);
  $$('img',cote).forEach(i=>i.addEventListener('load',lire,{once:true}))}

/* image agrandie */
let L=null;
function loupe(f){
  if(!L){L=document.createElement('dialog');L.className='loupe';L.innerHTML='<img alt=""><p></p><button type="button">Fermer</button>';document.body.append(L);L.onclick=e=>{if(e.target!==$('p',L)&&!e.target.closest('p'))L.close()}}
  const s=$('img',f),i=$('img',L);i.src=s.getAttribute('src');i.width=s.getAttribute('width');i.height=s.getAttribute('height');i.style.setProperty('--p',s.getAttribute('width')/s.getAttribute('height'));$('p',L).innerHTML=$('figcaption',f).innerHTML;L.showModal()}

/* les affiches : images chargées à l'approche, objet mis en scène à l'arrivée */
const approche=new IntersectionObserver(v=>{for(const x of v)if(x.isIntersecting){approche.unobserve(x.target);const [a,b]=x.target.dataset.fond.split(' ');x.target.style.setProperty('--vue',`url(${a})`);x.target.style.setProperty('--masque',`url(${b})`)}},{rootMargin:'130% 0px'});
const arrivee=new IntersectionObserver(v=>{for(const x of v)if(x.isIntersecting){arrivee.unobserve(x.target);x.target.classList.add('arrive')}},{threshold:.5});
const affiches=r=>$$('.scene[data-fond]',r).forEach(s=>{approche.observe(s);arrivee.observe(s)});

/* accueil : la carte de chaque période, tracée quand elle arrive */
const morceaux=r=>$$('.morceau',r).forEach(b=>{let K=null;const e=JSON.parse(b.dataset.etape),dit=b.parentElement;new IntersectionObserver((v,o)=>{for(const x of v){if(!x.isIntersecting||!window.Carte)continue;if(!K){K=new Carte(b,{fixe:true});K.montrer(e,{vite:true,garde:true});K.av=0;K.place()}if(x.intersectionRatio>.55){o.disconnect();K.trace(CALME.matches)}}},{threshold:[0,.56],rootMargin:'0px'}).observe(b);b.onclick=()=>$('a',dit).click()});

/* d'un épisode à l'autre : le suivant s'ajoute à la fin de la page, l'adresse et les onglets suivent */
const page=u=>(window.SUITE||(u=>fetch(u).then(r=>{if(!r.ok)throw r.status;return r.text()}).then(t=>{const d=new DOMParser().parseFromString(t,'text/html');return{a:$('article',d),t:d.title}})))(u);
const venue=new IntersectionObserver(v=>{for(const x of v)if(x.isIntersecting){venue.unobserve(x.target);suite(x.target)}},{rootMargin:'90% 0px'});
function suite(s){page(s.dataset.page).then(({a,t})=>{
  a=document.importNode(a,true);const h=$('h1',a),n=document.createElement('h2');n.innerHTML=h.innerHTML;h.replaceWith(n);
  const S=$('.scene',s);S.querySelector('.boutons')?.remove();const v=$('.scene',a);v.replaceWith(S);a.dataset.titre=t;s.replaceWith(a);prepare(a);lire()}).catch(()=>{})}
let courant=null,vu=false;
function ou(){
  const m=innerHeight*.5,A=$$('[data-id]').filter(x=>x.offsetHeight&&!x.classList.contains('prochain'));if(!A.length)return;
  let c=null;for(const x of A)if(x.getBoundingClientRect().top<=m)c=x;
  if(c===courant&&vu)return;const premier=!vu;vu=true;courant=c;const i=c&&c.dataset.id;
  for(const o of $$('.onglets a')){const s=o.dataset.o===i;s?o.setAttribute('aria-current','true'):o.removeAttribute('aria-current');if(s){const z=o.closest('.bande');z.scrollTo({left:o.offsetLeft-z.clientWidth/2+o.offsetWidth/2,behavior:premier||CALME.matches?'instant':'smooth'})}}
  if(!c)return;
  if(!premier&&c.dataset.page){try{history.replaceState(null,'',(window.ADRESSE||(u=>u))(c.dataset.page))}catch(e){}if(c.dataset.titre)document.title=c.dataset.titre}
  if(c.matches('article')){document.body.style.setProperty('--f',c.style.getPropertyValue('--f'));document.body.style.setProperty('--e',c.style.getPropertyValue('--e'))}}

/* l'affiche recouverte s'éloigne un peu */
function pile(){if(CALME.matches)return;for(const c of $$('.cale')){if(!c.offsetHeight)continue;const r=c.getBoundingClientRect(),f=c.firstElementChild,H=f.offsetHeight,t=borne((barre()-r.top)/H-.25,0,1);if(r.bottom<-H||r.top>innerHeight*1.5)continue;f.style.setProperty('--loin',t.toFixed(3))}}

let att=0;const lire=()=>{att=0;for(const R of $$('.suivi'))R._lire&&R._lire();ou();pile()};
const demande=()=>{if(!att)att=requestAnimationFrame(lire)};
function prepare(r){affiches(r);$$('.feuille>.scene',r).forEach(s=>s.onclick=e=>{if(!e.target.closest('a')&&!getSelection().toString())$('.bouton',s).click()});morceaux(r);$$('.suivi',r).forEach(suivi);$$('.prochain',r).forEach(s=>venue.observe(s))}
addEventListener('scroll',demande,{passive:true});addEventListener('resize',demande);LARGE.addEventListener('change',demande);
window.DEROULE={prepare,lire:()=>{vu=false;lire()}};prepare(document);lire();addEventListener('load',demande);
})();
