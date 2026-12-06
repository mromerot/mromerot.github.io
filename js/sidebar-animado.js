/* Sidebar animado del Sistema de conocimiento (adaptado de cuadernos-reproducibles-landing).
   Íconos Lucide (lucide.dev, licencia ISC) como SVG reales, animados por partes al pasar el cursor
   (al estilo animate-ui); resaltado que se desliza entre ítems; modo riel con botón y Ctrl/Cmd+B.
   Archivo generado por scripts/construir.py desde js/sidebar-animado.plantilla.js: no editar. */
(function(){
if(window.__aiSidebar)return;window.__aiSidebar=1;
var root=document.documentElement;
try{if(localStorage.getItem('scRiel')==='1')root.setAttribute('data-ai-rail','1');}catch(e){}
var I={"book-open": "<path d=\"M12 5v16\"/> <path d=\"M20.001 19A2 2 0 0 0 22 17V5a2 2 0 0 0-1.999-2L16 3.002A5 5 0 0 0 12 5a5 5 0 0 0-4-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 1.999 2H8a5 5 0 0 1 4 2 5 5 0 0 1 4-2z\"/>", "chart-spline": "<path d=\"M3 3v16a2 2 0 0 0 2 2h16\"/> <path d=\"M7 16c.5-2 1.5-7 4-7 2 0 2 3 4 3 2.5 0 4.5-5 5-7\"/>", "coffee": "<path d=\"M10 2v2\"/> <path d=\"M14 2v2\"/> <path d=\"M16 8a1 1 0 0 1 1 1v8a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4V9a1 1 0 0 1 1-1h14a4 4 0 1 1 0 8h-1\"/> <path d=\"M6 2v2\"/>", "flask-conical": "<path d=\"M14 2v6a2 2 0 0 0 .245.96l5.51 10.08A2 2 0 0 1 18 22H6a2 2 0 0 1-1.755-2.96l5.51-10.08A2 2 0 0 0 10 8V2\"/> <path d=\"M6.453 15h11.094\"/> <path d=\"M8.5 2h7\"/>", "folder-kanban": "<path d=\"M4 20h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.93a2 2 0 0 1-1.66-.9l-.82-1.2A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13c0 1.1.9 2 2 2\"/> <path d=\"M8 10v4\"/> <path d=\"M12 10v2\"/> <path d=\"M16 10v6\"/>", "github": "<path d=\"M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4\"/> <path d=\"M9 18c-4.51 2-5-2-7-2\"/>", "graduation-cap": "<path d=\"M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z\"/> <path d=\"M22 10v6\"/> <path d=\"M6 12.5V16a6 3 0 0 0 12 0v-3.5\"/>", "history": "<path d=\"M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8\"/> <path d=\"M3 3v5h5\"/> <path d=\"M12 7v5l4 2\"/>", "house": "<path d=\"M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8\"/> <path d=\"M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z\"/>", "info": "<circle cx=\"12\" cy=\"12\" r=\"10\"/> <path d=\"M12 16v-4\"/> <path d=\"M12 8h.01\"/>", "layout-dashboard": "<rect width=\"7\" height=\"9\" x=\"3\" y=\"3\" rx=\"1\"/> <rect width=\"7\" height=\"5\" x=\"14\" y=\"3\" rx=\"1\"/> <rect width=\"7\" height=\"9\" x=\"14\" y=\"12\" rx=\"1\"/> <rect width=\"7\" height=\"5\" x=\"3\" y=\"16\" rx=\"1\"/>", "leaf": "<path d=\"M11 20a10 10 0 0 0 10-10 25.9 25.9 0 0 0-1.04-7.281 1 1 0 0 0-1.755-.325C15.833 5.5 13 5.5 9.8 6.1A7 7 0 0 0 11 20\"/> <path d=\"M2 21a5 5 0 0 1 2.911-4.544C7.613 15.212 8.351 15.24 11 13\"/>", "linkedin": "<path d=\"M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z\"/> <rect width=\"4\" height=\"12\" x=\"2\" y=\"9\"/> <circle cx=\"4\" cy=\"4\" r=\"2\"/>", "panel-left": "<rect width=\"18\" height=\"18\" x=\"3\" y=\"3\" rx=\"2\"/> <path d=\"M9 3v18\"/>", "thermometer-sun": "<path d=\"M12 2v2\"/> <path d=\"M12 8a4 4 0 0 0-1.645 7.647\"/> <path d=\"M2 12h2\"/> <path d=\"M20 14.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0z\"/> <path d=\"m4.93 4.93 1.41 1.41\"/> <path d=\"m6.34 17.66-1.41 1.41\"/>", "triangle-alert": "<path d=\"m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3\"/> <path d=\"M12 9v4\"/> <path d=\"M12 17h.01\"/>", "waves": "<path d=\"M2 12q2.5 2 5 0t5 0 5 0 5 0\"/> <path d=\"M2 19q2.5 2 5 0t5 0 5 0 5 0\"/> <path d=\"M2 5q2.5 2 5 0t5 0 5 0 5 0\"/>", "x": "<path d=\"M4 4l11.7 16H20L8.3 4z\"/> <path d=\"M4 20l6.8-6.8m2.4-2.4L20 4\"/>"};
var MAP={"": "house", "cambios": "history", "acerca": "info", "secciones/desastres": "triangle-alert", "secciones/cambio-climatico": "thermometer-sun", "secciones/gestion-proyectos": "folder-kanban", "secciones/ciencia-tecnologia": "flask-conical", "secciones/educacion": "book-open", "secciones/biologia-ecologia": "leaf", "secciones/oceano": "waves", "secciones/ciencia-datos": "chart-spline", "secciones/tableros": "layout-dashboard", "secciones/vida-laboral": "coffee"};
function svg(n){return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'+I[n]+'</svg>';}
function iconFor(a){var h=a.getAttribute('href')||'';if(/^https?:/.test(h))return null;
  h=h.split(/[?#]/)[0].replace(/^\/+|\/+$/g,'');
  if(Object.prototype.hasOwnProperty.call(MAP,h))return MAP[h];
  for(var k in MAP){if(k&&h.slice(-k.length-1)==='/'+k)return MAP[k];}
  return null;}
var SEL='.myst-primary-sidebar a.myst-toc-item,.myst-primary-sidebar .myst-toc-item>a,.myst-primary-sidebar a.myst-primary-sidebar-item-short,.myst-primary-sidebar .myst-primary-sidebar-item>a';
var ROW='.myst-toc-item,.myst-primary-sidebar-item,a.myst-primary-sidebar-item-short';
function icons(){document.querySelectorAll(SEL).forEach(function(a){
  var n=iconFor(a),c=a.firstElementChild;c=c&&c.classList.contains('ai-icon')?c:null;
  if(c&&c.getAttribute('data-icon')===n)return;if(c)c.remove();if(!n)return;
  var s=document.createElement('span');s.className='ai-icon ai-'+n;s.setAttribute('data-icon',n);s.setAttribute('aria-hidden','true');s.innerHTML=svg(n);
  a.insertBefore(s,a.firstChild);});}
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
var q=0;function run(){q=0;icons();icos();railBtn();}
function sched(){if(!q)q=requestAnimationFrame(run);}
var n=0;function start(){var a=document.querySelector('.myst-primary-sidebar a');
  var ok=!a||Object.keys(a).some(function(k){return k.indexOf('__react')===0;});
  if(!ok&&n++<100)return setTimeout(start,100);
  root.setAttribute('data-ai-js','1');run();new MutationObserver(sched).observe(document.body,{childList:true,subtree:true});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
