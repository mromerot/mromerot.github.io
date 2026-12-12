/* Sidebar del Sistema de conocimiento (adaptado de cuadernos-reproducibles-landing).
   Resaltado que se desliza entre ítems y modo riel con botón y Ctrl/Cmd+B. Los íconos del sidebar
   son las máscaras CSS estáticas de estilo/sistema.css (los SVG animados se quitaron el 2026-12-06
   porque en el celular se veían dos íconos por sección). En el panal y la introducción de sección
   los íconos Lucide (lucide.dev, licencia ISC) siguen como SVG animados por partes.
   PLANTILLA: scripts/construir.py rellena los marcadores de íconos y mapa y escribe js/sidebar-animado.js. */
(function(){
if(window.__aiSidebar)return;window.__aiSidebar=1;
var root=document.documentElement;
try{if(localStorage.getItem('scRiel')==='1')root.setAttribute('data-ai-rail','1');}catch(e){}
var I=__ICONOS__;
function svg(n){return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'+I[n]+'</svg>';}
var ROW='.myst-toc-item,.myst-primary-sidebar-item,a.myst-primary-sidebar-item-short';
function pill(nav){var p=nav.querySelector(':scope>.ai-hl');if(!p){p=document.createElement('div');p.className='ai-hl';p.setAttribute('aria-hidden','true');nav.appendChild(p);}return p;}
function railBtn(){var ptr=document.querySelector('.myst-primary-sidebar-pointer');if(!ptr||ptr.querySelector(':scope>.ai-rail-btn'))return;
  var b=document.createElement('button');b.type='button';b.className='ai-rail-btn';b.innerHTML='<span class="ai-icon ai-panel-left" aria-hidden="true">'+svg('panel-left')+'</span><span class="ai-rail-label"></span>';
  b.addEventListener('click',function(){setRail(root.getAttribute('data-ai-rail')!=='1');});ptr.appendChild(b);label();}
function label(){var on=root.getAttribute('data-ai-rail')==='1',t=on?'Expandir menú':'Contraer menú';
  document.querySelectorAll('.ai-rail-btn').forEach(function(b){b.setAttribute('aria-label',t);b.title=t+' (Ctrl+B)';b.querySelector('.ai-rail-label').textContent=t;});}
function setRail(on){if(on)root.setAttribute('data-ai-rail','1');else root.removeAttribute('data-ai-rail');try{localStorage.setItem('scRiel',on?'1':'0');}catch(e){}label();}
document.addEventListener('keydown',function(e){if((e.ctrlKey||e.metaKey)&&!e.altKey&&!e.shiftKey&&(e.key==='b'||e.key==='B')&&!/INPUT|TEXTAREA/.test(e.target.tagName)&&!e.target.isContentEditable){e.preventDefault();setRail(root.getAttribute('data-ai-rail')!=='1');}});
document.addEventListener('mouseover',function(e){var row=e.target.closest&&e.target.closest(ROW);if(!row)return;var nav=row.closest('.myst-primary-sidebar-nav');if(!nav)return;
  var p=pill(nav),r=row.getBoundingClientRect(),c=nav.getBoundingClientRect(),x=r.left-c.left+nav.scrollLeft,y=r.top-c.top+nav.scrollTop;
  if(p.style.opacity!=='1'){p.style.transition='none';}
  p.style.width=r.width+'px';p.style.height=r.height+'px';p.style.transform='translate('+x+'px,'+y+'px)';p.style.opacity='1';
  if(p.style.transition==='none'){p.offsetWidth;p.style.transition='';}});
document.addEventListener('mouseout',function(e){var nav=e.target.closest&&e.target.closest('.myst-primary-sidebar-nav');if(!nav||nav.contains(e.relatedTarget))return;var p=nav.querySelector(':scope>.ai-hl');if(p)p.style.opacity='0';});
/* Íconos del panal (.hx) y de la introducción de sección: la máscara CSS se cambia por el SVG real
   para animarlo por partes con las mismas reglas que el sidebar */
function icos(){document.querySelectorAll('.ico:not([data-svg])').forEach(function(el){
  var m=(el.className||'').match(/\bi-([a-z0-9-]+)/);if(!m||!I[m[1]])return;
  el.innerHTML=svg(m[1]);el.classList.add('ai-'+m[1]);el.setAttribute('data-svg','1');el.setAttribute('aria-hidden','true');});}
var q=0;function run(){q=0;icos();railBtn();}
function sched(){if(!q)q=requestAnimationFrame(run);}
var n=0;function start(){var a=document.querySelector('.myst-primary-sidebar a');
  var ok=!a||Object.keys(a).some(function(k){return k.indexOf('__react')===0;});
  if(!ok&&n++<100)return setTimeout(start,100);
  root.setAttribute('data-ai-js','1');run();new MutationObserver(sched).observe(document.body,{childList:true,subtree:true});}
/* Arranca cuando React ya enganchó la página: si se cambia el HTML antes, React avisa del error #418
   (el texto no coincide con el del servidor). También espera la carga completa y un momento libre del navegador. Límite de 5 s. */
(function esperar(i){var e=document.querySelector('article, .myst-primary-sidebar');if((e&&Object.keys(e).some(function(k){return k.indexOf('__reactFiber')===0})&&document.readyState==='complete')||i>100)(window.requestIdleCallback||function(f){setTimeout(f,50)})(start,{timeout:800});else setTimeout(function(){esperar(i+1)},50)})(0);
})();
