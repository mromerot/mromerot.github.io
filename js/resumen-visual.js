/* Resúmenes visuales de los artículos propios del portal (skill articulo-kn).
   En el .md va <div class="rv-lugar rv-src-<slug>"></div>; este script lo convierte en un desplegable
   <details class="rv-dd"> con un iframe a /rv/<slug>.html (copiado por scripts/inyectar_js.py desde
   secciones/(subcarpeta)/_<slug>-resumen-visual.html). El iframe se crea al abrirlo por primera vez, ajusta su alto
   con postMessage({rvAlto}) y pide ir a una sección con postMessage({rvIr}). MyST borra los data-*,
   por eso el slug va en la clase. Sobrevive a la navegación interna de MyST con un MutationObserver. */
(function(){
if(window.__scRV)return;window.__scRV=1;
var root=document.documentElement;
function oscuro(){return root.classList.contains('dark')}
function montar(div){
  if(div.dataset.rvListo)return;div.dataset.rvListo='1';
  var m=(div.className||'').match(/\brv-src-([a-z0-9-]+)/);if(!m)return;
  var d=document.createElement('details');d.className='rv-dd';
  d.innerHTML='<summary><span class="rv-dd-t">Resumen visual interactivo del artículo</span></summary>';
  var f=null;
  d.addEventListener('toggle',function(){
    if(!d.open){if(f)f.contentWindow.postMessage({rvParar:1},'*');return}
    if(!f){f=document.createElement('iframe');f.title='Resumen visual interactivo del artículo';f.loading='lazy';
      f.src='/rv/'+m[1]+'.html'+(oscuro()?'?oscuro=1':'');f.style.cssText='width:100%;height:900px;border:0;display:block';
      d.appendChild(f)}
    else f.contentWindow.postMessage({rvReiniciar:1,rvTema:oscuro()},'*')});
  div.appendChild(d);
}
function buscar(){document.querySelectorAll('.rv-lugar').forEach(montar)}
addEventListener('message',function(e){var x=e.data||{};
  document.querySelectorAll('.rv-dd iframe').forEach(function(f){if(f.contentWindow!==e.source)return;
    if(x.rvAlto)f.style.height=(x.rvAlto+4)+'px';
    if(x.rvIr){var t=document.getElementById(x.rvIr);if(t){t.scrollIntoView({behavior:'smooth',block:'start'});history.replaceState(history.state,'','#'+x.rvIr)}}})});
/* Se monta después de que React hidrata la página: tocar el DOM antes provoca el error #418 de React. */
function arrancar(){buscar();new MutationObserver(function(){buscar()}).observe(document.documentElement,{childList:true,subtree:true})}
new MutationObserver(function(){document.querySelectorAll('.rv-dd iframe').forEach(function(f){f.contentWindow&&f.contentWindow.postMessage({rvTema:oscuro()},'*')})}).observe(root,{attributes:true,attributeFilter:['class']});
function tarde(){setTimeout(arrancar,400)}
if(document.readyState==='complete')tarde();else addEventListener('load',tarde);
})();
