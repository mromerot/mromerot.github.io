/* Filtro por tipo y barra de grupos.
   Filtro por tipo: al hacer clic en un tag de la leyenda de una sección (.leyenda-tags .tag) se
   muestran solo las tarjetas con ese tag; otro clic (o «Quitar filtro») lo quita. El estado vive en
   <html data-filtro="…">; las reglas que ocultan tarjetas y grupos vacíos las genera
   scripts/construir.py en estilo/sistema.css, así sobreviven a los re-renders de MyST (pestañas).
   Enlace directo con filtro: ?tipo=<slug>, p. ej. /desastres?tipo=ficha-de-amenaza */
(function(){
if(window.__scFiltro)return;window.__scFiltro=1;
var root=document.documentElement,ruta=location.pathname;
function slug(t){var m=(t.className||'').match(/\btag-([a-z0-9-]+)/);return m&&m[1]!=='estado'?m[1]:null;}
function aviso(){var l=document.querySelector('.leyenda-tags');if(!l)return null;
  var a=document.querySelector('.filtro-aviso');
  if(!a){a=document.createElement('div');a.className='filtro-aviso';a.setAttribute('aria-live','polite');l.insertAdjacentElement('afterend',a);}
  return a;}
function pintar(){var f=root.getAttribute('data-filtro');
  document.querySelectorAll('.leyenda-tags .tag').forEach(function(t){var s=slug(t);if(!s)return;
    t.setAttribute('role','button');t.setAttribute('tabindex','0');t.setAttribute('aria-pressed',String(s===f));
    t.title=s===f?'Quitar filtro':'Mostrar solo «'+t.textContent+'»';});
  var a=aviso();if(!a)return;
  if(!f){a.hidden=true;a.textContent='';return;}
  var todas=document.querySelectorAll('.tarjetas .tarjeta');
  var vistas=new Set(),total=new Set();
  todas.forEach(function(c){var k=c.getAttribute('href');total.add(k);if(c.querySelector('.tag-'+f))vistas.add(k);});
  var nombre=(document.querySelector('.leyenda-tags .tag-'+f)||{}).textContent||f;
  a.hidden=false;a.innerHTML='Mostrando <b>'+vistas.size+'</b> de '+total.size+' tarjetas · '+nombre+' <button type="button" class="filtro-quitar">Quitar filtro</button>';}
/* Barra de grupos (.barra-grupos > a.grupo-btn.g-<slug>): un clic muestra solo ese grupo (<html data-grupo>;
   las reglas que ocultan los demás las genera construir.py) y deja el enlace #g-<slug> en la dirección.
   «Todas» (g-todas) quita el filtro. MyST borra role/aria-*, así que se ponen aquí. */
function gslug(a){var m=(a.className||'').match(/\bg-([a-z0-9-]+)/);return m?m[1]:null;}
function marcarGrupos(){var g=root.getAttribute('data-grupo')||'todas';
  document.querySelectorAll('.barra-grupos').forEach(function(b){b.setAttribute('role','navigation');b.setAttribute('aria-label','Grupos de tarjetas');});
  document.querySelectorAll('.grupo-btn').forEach(function(a){var on=gslug(a)===g;a.classList.toggle('activo',on);
    if(on)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current');});}
function grupo(g,empujar){if(!g||g==='todas')root.removeAttribute('data-grupo');else root.setAttribute('data-grupo',g);marcarGrupos();
  if(empujar)history.replaceState(history.state,'',g&&g!=='todas'?'#g-'+g:location.pathname+location.search);}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.grupo-btn');if(!a)return;
  e.preventDefault();e.stopPropagation();grupo(gslug(a),true);a.scrollIntoView({block:'nearest',inline:'center',behavior:'smooth'});},true);  /* captura: antes que el enrutador de MyST */
function grupoInicial(){var m=location.hash.match(/^#(?:[a-z0-9-]+?-)?g-([a-z0-9-]+)$/);  /* #<sección>-g-<grupo> o el viejo #g-<grupo> */
  var btn=m&&document.querySelector('.grupo-btn.g-'+m[1]);
  if(!btn){root.removeAttribute('data-grupo');marcarGrupos();return;}
  grupo(m[1],false);
  /* sin el salto del navegador al ancla: la página arriba (el botón activo lo centra barras()) */
  setTimeout(function(){window.scrollTo(0,0);},60);}
function centrar(r){var a=r.querySelector('.grupo-btn.activo');if(!a||a.classList.contains('g-todas'))return;
  r.scrollTo({left:r.scrollLeft+a.getBoundingClientRect().left-r.getBoundingClientRect().left-(r.clientWidth-a.offsetWidth)/2,behavior:'instant'});bordes(r);}
/* Barra en una línea: difuminado en el borde que tiene más botones y rueda vertical → horizontal */
function bordes(r){var m=r.scrollWidth-r.clientWidth;r.classList.toggle('desborda-izq',r.scrollLeft>2);r.classList.toggle('desborda-der',m>2&&r.scrollLeft<m-2);}
function barras(){marcarGrupos();document.querySelectorAll('.barra-grupos').forEach(function(r){bordes(r);if(r.__sc)return;r.__sc=1;centrar(r);
  r.addEventListener('scroll',function(){bordes(r);},{passive:true});
  r.addEventListener('wheel',function(e){if(r.scrollWidth<=r.clientWidth||Math.abs(e.deltaX)>Math.abs(e.deltaY))return;e.preventDefault();r.scrollLeft+=e.deltaY;},{passive:false});});
  marcarGrupos();}
window.addEventListener('resize',function(){document.querySelectorAll('.barra-grupos').forEach(bordes);});
function poner(s){if(!s||root.getAttribute('data-filtro')===s)root.removeAttribute('data-filtro');else root.setAttribute('data-filtro',s);pintar();}
document.addEventListener('click',function(e){
  if(e.target.closest&&e.target.closest('.filtro-quitar')){root.removeAttribute('data-filtro');pintar();return;}
  var t=e.target.closest&&e.target.closest('.leyenda-tags .tag');if(t){poner(slug(t));}});
document.addEventListener('keydown',function(e){var t=e.target.closest&&e.target.closest('.leyenda-tags .tag');
  if(t&&(e.key==='Enter'||e.key===' ')){e.preventDefault();poner(slug(t));}});
/* Esperar a que React hidrate la página (si no, la hidratación borra el atributo y el aviso) */
var n=0;function start(){var a=document.querySelector('.myst-primary-sidebar a');
  var ok=!a||Object.keys(a).some(function(k){return k.indexOf('__react')===0;});
  if(!ok&&n++<100)return setTimeout(start,100);
  var q=0;new MutationObserver(function(){if(q)return;q=requestAnimationFrame(function(){q=0;
    if(location.pathname!==ruta){ruta=location.pathname;root.removeAttribute('data-filtro');grupoInicial();}pintar();barras();});}).observe(document.body,{childList:true,subtree:true});
  var ini=new URLSearchParams(location.search).get('tipo');if(ini)root.setAttribute('data-filtro',ini);
  grupoInicial();pintar();barras();}
/* Arranca cuando React ya enganchó la página: si se cambia el HTML antes, React avisa del error #418
   (el texto no coincide con el del servidor). También espera la carga completa y un momento libre del navegador. Límite de 5 s. */
(function esperar(i){var e=document.querySelector('article, .myst-primary-sidebar');if((e&&Object.keys(e).some(function(k){return k.indexOf('__reactFiber')===0})&&document.readyState==='complete')||i>100)(window.requestIdleCallback||function(f){setTimeout(f,50)})(start,{timeout:800});else setTimeout(function(){esperar(i+1)},50)})(0);
})();
