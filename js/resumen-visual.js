/* Resúmenes visuales de los artículos propios del portal (skill articulo-kn).
   En el .md va <div class="rv-lugar rv-src-<slug>"></div>; este script lo convierte en un desplegable
   <details class="rv-dd"> con un iframe a /rv/<slug>.html (copiado por scripts/inyectar_js.py desde
   <sección>/_<slug>-resumen-visual.html). El iframe se crea al abrirlo por primera vez, ajusta su alto
   con postMessage({rvAlto}) y pide ir a una sección con postMessage({rvIr}). MyST borra los data-*,
   por eso el slug va en la clase. Sobrevive a la navegación interna de MyST con un MutationObserver. */
(function(){
if(window.__scRV)return;window.__scRV=1;
var root=document.documentElement;
function oscuro(){return root.classList.contains('dark')}
function montar(div){
  if(div.dataset.rvListo)return;div.dataset.rvListo='1';
  var m=(div.className||'').match(/\brv-src-([a-z0-9-]+)/);if(!m)return;
  /* Título propio opcional: el texto del div (páginas migradas con varios resúmenes, p. ej. por eje). */
  var tit=(div.textContent||'').trim()||'Resumen visual interactivo del artículo';if(div.textContent.trim())div.classList.add('rv-con-titulo');
  var d=document.createElement('details');d.className='rv-dd';
  d.innerHTML='<summary><span class="rv-dd-t"></span></summary>';d.querySelector('.rv-dd-t').textContent=tit;
  /* Botón al pie: encoge el tablero sin volver arriba y deja a la vista el encabezado del desplegable. */
  var pie=document.createElement('div');pie.className='rv-dd-pie';
  pie.innerHTML='<button type="button" class="rv-dd-cerrar">▲ Ocultar resumen visual</button>';
  pie.firstChild.addEventListener('click',function(){d.open=false;
    var y=d.getBoundingClientRect().top;if(y<0||y>innerHeight)d.scrollIntoView({behavior:'smooth',block:'start'})});
  d.appendChild(pie);
  var f=null;
  d.addEventListener('toggle',function(){
    if(!d.open){if(f)f.contentWindow.postMessage({rvParar:1},'*');return}
    if(!f){f=document.createElement('iframe');f.title=tit;f.loading='lazy';
      f.src='/rv/'+m[1]+'.html'+(oscuro()?'?oscuro=1':'');f.style.cssText='width:100%;height:900px;border:0;display:block';
      d.insertBefore(f,pie)}
    else f.contentWindow.postMessage({rvReiniciar:1,rvTema:oscuro()},'*')});
  div.appendChild(d);
}
/* Pódcast: <div class="pod-lugar pod-src-<slug>"> → reproductor de /audio/<slug>.mp3 (scripts/podcast.py).
   Con la clase pod-breve (página Podcast) va solo el audio y la descarga: el título y la nota ya están en la página. */
function montarPod(div){ if(div.dataset.podListo)return;div.dataset.podListo='1';
  var m=(div.className||'').match(/\bpod-src-([a-z0-9-]+)/);if(!m)return;var src='/audio/'+m[1]+'.mp3';
  var breve=div.classList.contains('pod-breve');
  var c=document.createElement('div');c.className='pod-caja';
  if(!breve)c.innerHTML='<div class="pod-cab"><span class="pod-t">Escuchar el pódcast del artículo</span><span class="pod-dur"></span></div>';
  var a=document.createElement('audio');a.controls=true;a.preload='metadata';a.src=src;c.appendChild(a);
  a.addEventListener('play',function(){document.querySelectorAll('.pod-caja audio').forEach(function(o){if(o!==a)o.pause()})});
  if(!breve)a.addEventListener('loadedmetadata',function(){if(isFinite(a.duration))c.querySelector('.pod-dur').textContent=Math.round(a.duration/60)+' min'});
  var p=document.createElement('p');p.className='pod-nota';
  p.innerHTML=(breve?'':'Conversación con voces sintéticas (Gemini) a partir del texto del artículo; puede simplificar o omitir matices. El artículo es la fuente. ')+'<a download href="'+src+'">Descargar MP3</a>';
  c.appendChild(p);div.appendChild(c);}
/* Objeto virtual de aprendizaje: <div class="ova-lugar ova-src-<slug>"> → iframe visible a /ova/<slug>.html
   (copiado por inyectar_js.py desde <sección>/_<slug>-ova.html). Usa los mismos mensajes que el resumen visual. */
function montarOva(div){ if(div.dataset.ovaListo)return;div.dataset.ovaListo='1';
  var m=(div.className||'').match(/\bova-src-([a-z0-9-]+)/);if(!m)return;var src='/ova/'+m[1]+'.html';
  var c=document.createElement('div');c.className='ova-caja';
  c.innerHTML='<div class="ova-cab"><span>Objeto virtual de aprendizaje</span><a href="'+src+'" target="_blank" rel="noopener">Abrir en una pestaña aparte</a></div>';
  var f=document.createElement('iframe');f.title='Objeto virtual de aprendizaje';f.loading='lazy';
  f.src=src+(oscuro()?'?oscuro=1':'');f.style.cssText='width:100%;height:760px;border:0;display:block';c.appendChild(f);div.appendChild(c);}
/* Bloque HTML de una página migrada de MR-Web: <div class="bloque-html bloque-src-<id>"> → iframe visible a
   /bloque/<id>.html (scripts/qmd_a_myst.py lo escribe en bloques-html/; inyectar_js.py lo copia). Ajusta su alto. */
function montarBloque(div){ if(div.dataset.bqListo)return;div.dataset.bqListo='1';
  var m=(div.className||'').match(/\bbloque-src-([a-z0-9-]+)/);if(!m)return;
  var c=document.createElement('div');c.className='bloque-caja';
  var f=document.createElement('iframe');f.title='Contenido interactivo';f.loading='lazy';
  f.src='/bloque/'+m[1]+'.html'+(oscuro()?'?oscuro=1':'');f.style.cssText='width:100%;height:320px;border:0;display:block';
  c.appendChild(f);div.appendChild(c);}
function buscar(){document.querySelectorAll('.bloque-html').forEach(montarBloque);document.querySelectorAll('.rv-lugar').forEach(montar);document.querySelectorAll('.pod-lugar').forEach(montarPod);document.querySelectorAll('.ova-lugar').forEach(montarOva)}
addEventListener('message',function(e){var x=e.data||{};
  document.querySelectorAll('.rv-dd iframe, .ova-caja iframe, .bloque-caja iframe').forEach(function(f){if(f.contentWindow!==e.source)return;
    if(x.rvAlto)f.style.height=(x.rvAlto+4)+'px';
    if(x.rvIr){var t=document.getElementById(x.rvIr)||document.querySelector('[id$="-'+CSS.escape(x.rvIr)+'"]');if(t){t.scrollIntoView({behavior:'smooth',block:'start'});history.replaceState(history.state,'','#'+t.id)}}})});
/* Se monta después de que React hidrata la página: tocar el DOM antes provoca el error #418 de React. */
function arrancar(){buscar();new MutationObserver(function(){buscar()}).observe(document.documentElement,{childList:true,subtree:true})}
new MutationObserver(function(){document.querySelectorAll('.rv-dd iframe, .ova-caja iframe, .bloque-caja iframe').forEach(function(f){f.contentWindow&&f.contentWindow.postMessage({rvTema:oscuro()},'*')})}).observe(root,{attributes:true,attributeFilter:['class']});
var yaArranco=false;function tarde(){setTimeout(function(){if(!yaArranco){yaArranco=true;arrancar()}},400)}
if(document.readyState==='complete')tarde();else{addEventListener('load',tarde);
/* Un iframe externo lento (p. ej. el visor satelital de Huracanes) puede retrasar «load» casi un minuto:
   si React ya enganchó el artículo, se monta 4 s después sin esperar más. */
(function esperar(i){var e=document.querySelector('article');if(e&&Object.keys(e).some(function(k){return k.indexOf('__reactFiber')===0}))setTimeout(tarde,4000);else if(i<240)setTimeout(function(){esperar(i+1)},250)})(0)}
})();
