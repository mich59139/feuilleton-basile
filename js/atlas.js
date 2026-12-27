/* La carte complète : six cartes à explorer et trois parcours guidés */
(()=>{
'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],C=window.CARTES,B=$('#atlas');if(!B||!window.L)return;
const D=JSON.parse($('#donnees-atlas').textContent),choix=$('.choix'),fiche=$('.etape'),credit=$('.source',B),corps=document.body,petit=()=>B.clientWidth<760;
const el=(n,c,h)=>{const e=document.createElement(n);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e};
let vue='',tour='',n=0,E=[];const BASE=B.dataset.base||'',adresse=x=>{try{history.replaceState(null,'',x||BASE?'#'+BASE.replace(/-$/,x?'-':'')+x:location.pathname+location.search)}catch(e){}};
const boite=el('div','epingles'),taille=o=>{const r=C.objets[o],w=Math.min(118,76/r);return`width="${Math.round(w)}" height="${Math.round(w*r)}"`};
const K=new Carte(B,{roue:true,change:k=>{credit.innerHTML=C.fonds[k].t},
  marges:(s,e)=>e.epingles?(petit()?[44,40,44,40]:e.l[0][0][0]==='e'?[96,84,52,92]:[140,110,60,110]):[],
  place:(k,x,y)=>{let d='';boite.classList.toggle('petit',petit());for(const p of E){const q=petit()?.36:1,X=p.x*k+x,Y=p.y*k+y,a=X+p.dx*q,b=Y+p.dy*q;p.n.style.transform=`translate(${a.toFixed(1)}px,${b.toFixed(1)}px)`;if(p.dx||p.dy)d+=`M${X.toFixed(1)} ${Y.toFixed(1)}L${a.toFixed(1)} ${b.toFixed(1)}`}fil.setAttribute('d',d)}});
const fil=document.createElementNS('http://www.w3.org/2000/svg','path');fil.setAttribute('class','fil');K.v.prepend(fil);K.s.append(boite);

/* les objets des épisodes, épinglés sur la carte */
function epingler(k){boite.textContent='';E=(k?D.vues[k].p:[]).map(([i,lieu,dx,dy])=>{const q=C.lieux[lieu],e=D.ep[i],a=el(e?'a':'button','epingle');
    if(e){a.href=e.u;a.style.setProperty('--f',e.f);a.style.setProperty('--e',e.e);a.innerHTML=`<img src="images/objets/${e.o}.webp" ${taille(e.o)} alt=""><span><b>${e.n}</b><em>${e.r}</em><u> : ${e.t}</u></span>`}
    else{a.type='button';a.innerHTML=`<img src="images/objets/portrait.webp" ${taille('portrait')} alt=""><span><b>Vizille</b><em>Autour de Vizille</em></span>`;a.onclick=()=>explorer('dauphine',true)}
    $$('img,span',a).forEach(x=>x.dataset.gene='');boite.append(a);return{n:a,x:q[1],y:q[2],dx,dy}})}

function explorer(k,anime){vue=k;tour='';corps.classList.remove('en-parcours');fiche.hidden=true;choix.hidden=false;$$('[data-carte]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.carte===k));
  K.s.classList.remove('pret');epingler(k);K.montrer({...D.vues[k].e,f:'#f2a04e',e:'#17233f',epingles:true},{vite:!anime});adresse(k==='europe'?'':k)}

function etape(k,i,anime=true){const T=D.parcours[k],s=T.e[i],e=D.ep[s.i],N=T.e.length,ids=Object.keys(D.parcours),ap=ids[ids.indexOf(k)+1],prem=tour!==k;tour=k;n=i;
  corps.classList.add('en-parcours');choix.hidden=true;fiche.hidden=false;epingler('');fiche.style.setProperty('--f',e.f);fiche.style.setProperty('--e',e.e);
  fiche.innerHTML=`<div class="haut"><p>${T.t}</p><button type="button" class="quitter">Quitter</button></div>
<img class="grand-objet o-${e.o}" src="images/objets/${e.o}.webp" alt="">
<div class="dire"><p class="quand">${s.q}</p><h2 tabindex="-1">${s.t}</h2><p>${s.x}</p><a class="lire" href="${e.u}">Lire ${s.i==='prologue'?'le prologue':'l’'+e.r.toLowerCase()}</a></div>
<div class="bas"><p>Étape ${i+1} sur ${N}</p><div class="avance" aria-hidden="true">${T.e.map((x,j)=>`<i${j<=i?' class="fait"':''}></i>`).join('')}</div>
<div class="marche"><button type="button" class="avant"${i?'':' disabled'}>Précédent</button><button type="button" class="apres">${i<N-1?'Suivant':ap?'Période suivante':'Terminer'}</button></div></div>`;
  $('.quitter',fiche).onclick=()=>explorer(C.lieux[s.v.l[0][0]][0],true);$('.avant',fiche).onclick=()=>etape(k,i-1);$('.apres',fiche).onclick=()=>i<N-1?etape(k,i+1):ap?etape(ap,0):explorer('europe',true);
  if(anime){const b=$(document.activeElement===corps||prem?'.apres':'.apres',fiche);b.focus({preventScroll:true})}
  K.montrer({...s.v,f:e.f,e:e.e},{vite:!anime});adresse(k+(i?'-'+(i+1):''));if(prem&&anime&&innerWidth<=900)scrollTo({top:0,behavior:'smooth'})}

$$('[data-carte]').forEach(b=>b.onclick=()=>{explorer(b.dataset.carte,true);if(innerWidth<=900)scrollTo({top:0,behavior:'smooth'})});
$$('[data-parcours]').forEach(b=>b.onclick=()=>etape(b.dataset.parcours,0));
addEventListener('keydown',e=>{if(!tour||e.target.closest('.leaflet-container')||e.metaKey||e.ctrlKey||e.altKey)return;if(e.key==='ArrowRight')$('.apres',fiche).click();else if(e.key==='ArrowLeft'){const b=$('.avant',fiche);if(!b.disabled)b.click()}else if(e.key==='Escape')$('.quitter',fiche).click()});
const lire=()=>{let h=location.hash.slice(1);if(BASE){if(!(h+'-').startsWith(BASE)){corps.classList.remove('en-parcours');return}h=h.slice(BASE.length)}const m=h.match(/^([a-z]+)(?:-(\d+))?$/),k=m&&m[1];if(k&&D.parcours[k])etape(k,Math.min(D.parcours[k].e.length,Math.max(1,+(m[2]||1)))-1,false);else explorer(k&&D.vues[k]?k:'europe',false)};
addEventListener('hashchange',lire);lire();
})();
