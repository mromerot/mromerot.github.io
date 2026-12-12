/* Interfaz del tema de MyST en español. El book-theme no traduce sus textos (buscador, menús,
   etiquetas de accesibilidad), así que se reemplazan en el navegador: textos visibles y los
   atributos title, aria-label, placeholder y alt. Un MutationObserver traduce también lo que aparece
   después (la ventana del buscador). Solo cambia textos que coinciden exactamente con el diccionario,
   y solo frases propias del tema (no palabras sueltas como «Tags», que pueden estar en el contenido). Se inyecta tras compilar (scripts/inyectar_js.py). */
(function(){
if(window.__scEs)return;window.__scEs=1;
var T={
  'Search':'Buscar',
  'Search Website':'Buscar en el sitio',
  'Search query':'Texto de búsqueda',
  'Search results':'Resultados de la búsqueda',
  'No results found.':'No hay resultados.',
  'Search is not enabled for this site. :(':'La búsqueda no está disponible en este sitio.',
  'Loading...':'Cargando…',
  'Toggle theme between light and dark mode':'Cambiar entre modo claro y oscuro',
  'Open Menu':'Abrir menú',
  'Close':'Cerrar',
  'Copy code to clipboard':'Copiar el código',
  'Copied':'Copiado',
  'Contents':'Contenido',
  'Open Contents':'Abrir el contenido',
  'Table of Contents':'Tabla de contenido',
  'Navigation':'Navegación',
  'Skip to article frontmatter':'Saltar al encabezado',
  'Skip to article content':'Saltar al contenido',
  'skip to content options':'opciones para saltar al contenido',
  'Download':'Descargar',
  'Downloads':'Descargas',
  'Search articles and their contents using fuzzy-search and prefix-matching':'Busca en los artículos y su contenido, también por coincidencias aproximadas y por el inicio de las palabras',
  'article frontmatter':'encabezado del artículo',
  'Breadcrumb':'Ruta de navegación',
  'Document Outline':'Esquema del documento',
  'to navigate':'para moverse',
  'to select':'para abrir',
  'to close':'para cerrar'
};
var RE=/^Link to this (\w+)$/,GH=/^GitHub Repository: (.+)$/;
/* Rótulo del pie de figuras y tablas numeradas: MyST lo fija en inglés («Figure\u00a01:») y numbering no lo cambia. */
var NUM=/^(Figure|Table)\u00a0(\S+:)$/;
function tr(s){if(!s)return null;var k=s.trim();if(!k)return null;
  if(Object.prototype.hasOwnProperty.call(T,k))return s.replace(k,T[k]);
  var m=k.match(RE);if(m)return s.replace(k,'Enlace a esta '+(m[1].toLowerCase()==='section'?'sección':m[1].toLowerCase()));
  var g=k.match(GH);if(g)return s.replace(k,'Repositorio en GitHub: '+g[1]);
  var f=k.match(NUM);if(f)return s.replace(k,(f[1]==='Figure'?'Figura':'Tabla')+'\u00a0'+f[2]);
  return null;}
var ATR=['title','aria-label','placeholder','alt'];
function nodo(n){
  if(n.nodeType===3){var p=n.parentNode;if(p&&/^(SCRIPT|STYLE|CODE|PRE)$/.test(p.nodeName))return;
    var t=tr(n.nodeValue);if(t!==null&&t!==n.nodeValue)n.nodeValue=t;return;}
  if(n.nodeType!==1)return;
  for(var i=0;i<ATR.length;i++){var v=n.getAttribute(ATR[i]);if(v){var t2=tr(v);if(t2!==null&&t2!==v)n.setAttribute(ATR[i],t2);}}
}
function arbol(r){nodo(r);if(r.nodeType!==1)return;
  var w=document.createTreeWalker(r,NodeFilter.SHOW_ELEMENT|NodeFilter.SHOW_TEXT),n;while((n=w.nextNode()))nodo(n);}
function poner(n){arbol(n);if(document.documentElement.lang!=='es')document.documentElement.lang='es';}
/* Esperar a que React hidrate la página (si no, la hidratación devuelve los textos originales) */
var k=0;function start(){var a=document.querySelector('.myst-primary-sidebar a');
  var ok=!a||Object.keys(a).some(function(x){return x.indexOf('__react')===0;});
  if(!ok&&k++<100)return setTimeout(start,100);
  arbol(document.body);document.documentElement.lang='es';
  new MutationObserver(function(ms){ms.forEach(function(m){
    if(m.type==='characterData')poner(m.target);
    else if(m.type==='attributes'){if(m.target!==document.documentElement)poner(m.target);else if(m.attributeName==='lang')poner(document.body);}
    else m.addedNodes.forEach(poner);});})
    .observe(document.documentElement,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:ATR.concat(['lang'])});}
/* Arranca cuando React ya enganchó la página: si se cambia el HTML antes, React avisa del error #418
   (el texto no coincide con el del servidor). También espera la carga completa y un momento libre del navegador. Límite de 5 s. */
(function esperar(i){var e=document.querySelector('article, .myst-primary-sidebar');if((e&&Object.keys(e).some(function(k){return k.indexOf('__reactFiber')===0})&&document.readyState==='complete')||i>100)(window.requestIdleCallback||function(f){setTimeout(f,50)})(start,{timeout:800});else setTimeout(function(){esperar(i+1)},50)})(0);
})();
