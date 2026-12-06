/* Filtro por tipo: al hacer clic en un tag de la leyenda de una sección (.leyenda-tags .tag) se
   muestran solo las tarjetas con ese tag; otro clic (o «Quitar filtro») lo quita. El estado vive en
   <html data-filtro="…">; las reglas que ocultan tarjetas y grupos vacíos las genera
   scripts/construir.py en estilo/sistema.css, así sobreviven a los re-renders de MyST (pestañas).
   Enlace directo con filtro: ?tipo=<slug>, p. ej. secciones/desastres?tipo=ficha-de-amenaza */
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
  var todas=document.querySelectorAll('.myst-tab-set .tarjetas:first-of-type .tarjeta, .tarjetas .tarjeta');
  var vistas=new Set(),total=new Set();
  todas.forEach(function(c){var k=c.getAttribute('href');total.add(k);if(c.querySelector('.tag-'+f))vistas.add(k);});
  var nombre=(document.querySelector('.leyenda-tags .tag-'+f)||{}).textContent||f;
  a.hidden=false;a.innerHTML='Mostrando <b>'+vistas.size+'</b> de '+total.size+' tarjetas · '+nombre+' <button type="button" class="filtro-quitar">Quitar filtro</button>';}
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
    if(location.pathname!==ruta){ruta=location.pathname;root.removeAttribute('data-filtro');}pintar();});}).observe(document.body,{childList:true,subtree:true});
  var ini=new URLSearchParams(location.search).get('tipo');if(ini)root.setAttribute('data-filtro',ini);
  pintar();}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
