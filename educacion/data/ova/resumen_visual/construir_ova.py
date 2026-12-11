"""Resumen visual del artículo «Objetos virtuales de aprendizaje (OVA)» (portal, educacion/ova.md, KN-REV).

Uso: python construir_ova.py <crc_base.py> <salida.html>
Los textos y cifras resumen el artículo; si el artículo cambia, actualízalos aquí.
Cifras: 649 publicaciones (Gutiérrez González et al., 2023); g = 0,226 (Berney y Bétrancourt, 2016) y
d = 0,37 (Höffler y Leutner, 2007); g = 0,653 GeoGebra (Zhang et al., 2023); 622 personas (Poehls et al., 2025);
3 de 7 componentes y la envoltura de 7 componentes salen de «Análisis comparativo» e «Implicaciones y uso».
La posición de cada recurso en la regla del panel principal es una lectura del autor a partir de la tabla de vecinos.
"""
import importlib.util, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]          # raíz del portal
sys.path.insert(0, str(RAIZ / 'scripts/resumen_visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

S = dict(tipo='REV', titulo_articulo='Objetos virtuales de aprendizaje (OVA)', datos='{}',
    h4='Un OVA es contenido con propósito, actividad, contexto y metadatos; una animación sola todavía no lo es',
    pie='Estado: borrador · 34 fuentes verificadas el 2026-12-11. Pasa el cursor por los gráficos y toca un recurso de la regla.')

S['main_html'] = """<div class="tl" data-i="m" style="grid-column:1/-1"><div class="lb">Dos varas para medir</div><div class="tx">Con la definición amplia (Wiley, IEEE) todo recurso reutilizable es objeto de aprendizaje; con la de Chiappe y el MEN solo lo es el que trae actividad, contexto y metadatos. Toca un recurso.</div>
    <div class="fg mainfg" id="rv-regla" style="height:200px"><svg role="img" aria-label="Recursos digitales ordenados según cuántos componentes de un OVA reúnen"></svg></div><div class="pn" id="rv-rc"></div></div>
  <div class="tl" data-i="s" style="grid-column:1/-1"><div class="lb">Mapa del artículo</div><div class="tx">Toca una sección para ir a ella.</div>
    <ol class="pn" style="margin:6px 0 0;padding-left:20px;columns:5 150px;column-gap:18px;font-size:12.5px">
      <li><a href="#introduccion">Introducción</a></li><li><a href="#fundamentos">Fundamentos</a></li>
      <li><a href="#estado">Estado del conocimiento</a></li><li><a href="#perspectivas">Perspectivas</a></li>
      <li><a href="#comparativo">Análisis comparativo</a></li><li><a href="#sintesis">Síntesis crítica</a></li>
      <li><a href="#implicaciones">Implicaciones y uso</a></li><li><a href="#recursos">Recursos y ruta</a></li>
      <li><a href="#conclusiones">Conclusiones</a></li><li><a href="#referencias">Referencias</a></li></ol></div>"""

S['main_js'] = r"""
/* [recurso, posición 0-1, nota] — lectura del autor a partir de la tabla «Vecinos del concepto» */
const RC=[['Imagen o video suelto',.04,'Objeto de aprendizaje en sentido amplio; para el MEN, como mucho un contenido.'],
 ['Animación por pasos',.2,'Muestra un proceso; el aprendiz controla el ritmo, no el modelo. Efecto pequeño sin tarea.'],
 ['Ilustración interactiva del portal',.38,'Contenido y contexto (pie con límites); le faltan objetivo, actividad con propósito, evaluación y licencia.'],
 ['Simulación con tarea',.6,'El aprendiz manipula un modelo; enseña cuando hay guía o una secuencia pensada.'],
 ['REA con licencia abierta',.74,'Se puede adaptar y redistribuir; la licencia no exige actividad ni evaluación.'],
 ['OVA completo',.96,'Propósito + contenido + actividad + contexto + metadatos (Chiappe, 2009; MEN).']];
const rgEl=$('rv-regla');let rs=2;
function drawFlow(){const W=rgEl.clientWidth;if(!W)return;const H=rgEl.clientHeight,l=14,r=14,X=v=>l+v*(W-l-r),y0=H*.52;
  let s=`<rect x="${X(0)}" y="18" width="${X(1)-X(0)}" height="20" rx="10" fill="#0279b0" fill-opacity=".14"/><text x="${X(0)+8}" y="32" style="font-size:10.5px;font-weight:700;fill:#0279b0">Wiley e IEEE: objeto de aprendizaje</text>`;
  s+=`<rect x="${X(.86)}" y="42" width="${X(1)-X(.86)}" height="20" rx="10" fill="#1f6f43" fill-opacity=".9"/><text x="${X(1)-8}" y="56" text-anchor="end" style="font-size:10.5px;font-weight:700;fill:#fff">MEN: OVA</text>`;
  s+=`<line x1="${X(0)}" x2="${X(1)}" y1="${y0+20}" y2="${y0+20}" stroke="${css('--line')}" stroke-width="3" stroke-linecap="round"/>`;
  s+=`<text class="ax" x="${X(0)}" y="${H-6}" style="font-size:10.5px">solo contenido</text><text class="ax" x="${X(1)}" y="${H-6}" text-anchor="end" style="font-size:10.5px">contenido + actividad + contexto + metadatos →</text>`;
  RC.forEach((c,k)=>{const on=k===rs,x=X(c[1]);s+=`<g data-k="${k}" style="cursor:pointer"><circle cx="${x}" cy="${y0+20}" r="${on?9:6}" fill="${k===5?'#1f6f43':k===2?'#d8572a':'#0279b0'}" stroke="#fff" stroke-width="1.5"/>${W>560||on?`<text x="${x}" y="${y0+(k%2?44:4)}" text-anchor="${c[1]<.1?'start':c[1]>.9?'end':'middle'}" style="font-size:10.5px;${on?'font-weight:800':''}">${esc(c[0])}</text>`:''}</g>`;});
  rgEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(rgEl);
function setRc(k){rs=k;const c=RC[k];$('rv-rc').innerHTML=`<h5>${esc(c[0])}</h5>${esc(c[2])}`;drawFlow();}
rgEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==rs)setRc(+g.dataset.k);});
rgEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setRc(+g.dataset.k);});
setRc(2);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Qué es un OVA',b:'5 componentes',t:'propósito, contenido, actividad, contexto y metadatos hacen un OVA.',n:'Chiappe (2009, p. 263), base de la definición del MEN.',s:'doc',a:'fundamentos'},
 {l:'2 · Dónde se usa',b:'649',t:'publicaciones sobre OVA y recursos digitales: Colombia lidera la producción.',n:'Gutiérrez González et al. (2023), 2000 a 2021.',s:'doc',a:'estado'},
 {l:'3 · Animación',b:'g = 0,226',t:'la animación sola ayuda poco; con tarea, mucho más.',n:'Berney y Bétrancourt (2016); GeoGebra con tarea: g = 0,653.',s:'doc',a:'estado'},
 {l:'4 · Interactividad',b:'622',t:'personas: artículo interactivo y video dieron la misma retención.',n:'Poehls et al. (2025); el video fue 29 % más eficiente.',s:'doc',a:'estado'},
 {l:'5 · Los vecinos',b:'4 vecinos',t:'REA, microaprendizaje, simulación e IA se repartieron el OVA.',n:'Lectura de la síntesis: cada rasgo tiene hoy un vecino más visible.',s:'inf',a:'perspectivas'},
 {l:'6 · Las ilustraciones',b:'3 de 7',t:'componentes cumplen las ilustraciones del portal.',n:'Tienen contenido, contexto y metadatos mínimos; les faltan cuatro.',s:'inf',a:'comparativo'},
 {l:'7 · Cómo completarlas',b:'7 componentes',t:'en una envoltura convierten una ilustración en OVA, sin rehacerla.',n:'Objetivo, predicción, autoexplicación, autoevaluación, guía, metadatos, licencia.',s:'pro',a:'implicaciones'}];
"""

S['dr_js'] = r"""
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,L=[['Metadatos','para encontrarlo y reutilizarlo','#6b3fa0'],['Contexto','a quién va, cómo se usa, límites','#0279b0'],['Actividad','lo que hace el aprendiz','#d8572a'],['Contenido','la animación, el texto, el video','#1f6f43']],w0=Math.min(W,300),x0=(W-w0)/2,y0=20,h0=H-y0-2,dx=Math.min(26,w0*.09),dy=(h0-24)/4;let s='';
   const q0=ease(p*1.6);s+=`<g data-t="Propósito educativo declarado: qué se debe aprender" opacity="${q0}"><text x="${W/2}" y="12" text-anchor="middle" style="font-size:11px;font-weight:800;fill:#7a4a00">Propósito educativo declarado</text></g>`;
   L.forEach(([t,d,c],k)=>{const q=ease(p*1.8-k*.2),x=x0+k*dx,y=y0+k*dy,w=w0-2*k*dx,h=h0-k*dy;s+=`<g data-t="${t}: ${d}" opacity="${q}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" fill="${c}" fill-opacity="${.14+k*.1}" stroke="${c}"/><text x="${x+8}" y="${y+14}" style="font-size:10.5px;font-weight:700">${t}</text></g>`;});
   return s;},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,q=ease(p*1.4),n=Math.round(649*q),cols=Math.max(10,Math.floor(W/9)),sz=Math.min(8,(W-2)/cols-1.4),rows=Math.ceil(649/cols);let s=`<g data-t="649 publicaciones sobre RED y OVA, 2000 a 2021 (Gutiérrez González et al., 2023)">`;
   const hh=Math.min(H-20,rows*(sz+1.4)),sc=hh/(rows*(sz+1.4));
   for(let i=0;i<n;i++){const r=Math.floor(i/cols),c=i%cols;s+=`<rect x="${c*(sz+1.4)}" y="${4+r*(sz+1.4)*sc}" width="${sz}" height="${sz*sc}" rx="1" fill="#0279b0" fill-opacity=".55"/>`;}
   return s+`</g><text class="ax" x="0" y="${H-4}" style="font-size:10.5px">${fmt(n)} publicaciones · Colombia, primer país en producción</text>`;},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight,B=[['Animación vs. imagen fija',.226,'Berney y Bétrancourt (2016)','#0279b0'],['Animación (otro metaanálisis)',.37,'Höffler y Leutner (2007), d','#0279b0'],['GeoGebra dentro de una tarea',.653,'Zhang et al. (2023)','#1f6f43']],l=8,rh=(H-14)/3,mx=.8;let s='';
   B.forEach(([t,v,a,c],k)=>{const q=ease(p*1.7-k*.2),w=(W-l-60)*(v/mx)*q,y=k*rh;s+=`<g data-t="${t}: ${String(v).replace('.',',')} · ${a}"><text x="${l}" y="${y+11}" style="font-size:10.5px">${t}</text><rect x="${l}" y="${y+15}" width="${Math.max(w,2)}" height="${rh-22}" rx="4" fill="${c}" fill-opacity="${k===2?.9:.55}"/><text x="${l+w+6}" y="${y+15+(rh-22)/2+4}" style="font-size:11px;font-weight:700">${q>.9?String(v).replace('.',','):''}</text></g>`;});
   return s;},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,B=[['Artículo interactivo','#d8572a'],['Video explicativo','#0279b0']],bw=Math.min(70,W*.22),g=W*.12,x0=(W-bw*2-g)/2,hb=(H-40)*.78;let s='';
   B.forEach(([t,c],k)=>{const q=ease(p*1.6-k*.15),h=hb*q,x=x0+k*(bw+g);s+=`<g data-t="${t}: misma retención inmediata y a una semana"><rect x="${x}" y="${H-24-h}" width="${bw}" height="${h}" rx="5" fill="${c}" fill-opacity=".8"/><text x="${x+bw/2}" y="${H-8}" text-anchor="middle" style="font-size:10.5px">${t}</text></g>`;});
   const q=ease(p*1.5-.6);return s+`<line x1="${x0-10}" x2="${x0+bw*2+g+10}" y1="${H-24-hb}" y2="${H-24-hb}" stroke="${css('--muted')}" stroke-dasharray="4 3" opacity="${q}"/><text x="${W/2}" y="${H-30-hb}" text-anchor="middle" opacity="${q}" style="font-size:10.5px;font-weight:700">= retención · n = 622</text>`;},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,cx=W/2,cy=H/2,V=[['REA','apertura','#1f6f43'],['Microaprendizaje','brevedad','#0279b0'],['Simulación','interacción','#d8572a'],['IA','producción','#6b3fa0']],rx=Math.min(W*.36,150),ry=H*.36;let s='';
   V.forEach(([t,d,c],k)=>{const a=-Math.PI/2+k*Math.PI/2+Math.PI/4,q=ease(p*1.8-k*.15),x=cx+Math.cos(a)*rx*q,y=cy+Math.sin(a)*ry*q;
     s+=`<line x1="${cx}" y1="${cy}" x2="${x}" y2="${y}" stroke="${c}" stroke-opacity=".5"/><g data-t="${t} se llevó la ${d}"><rect x="${x-46}" y="${y-15}" width="92" height="30" rx="15" fill="${c}" fill-opacity=".9"/><text x="${x}" y="${y-1}" text-anchor="middle" style="font-size:10.5px;font-weight:700;fill:#fff">${t}</text><text x="${x}" y="${y+10}" text-anchor="middle" style="font-size:9.5px;fill:#fff">${d}</text></g>`;});
   return s+`<g data-t="El OVA conserva la exigencia de actividad y contexto"><circle cx="${cx}" cy="${cy}" r="20" fill="${css('--panel')}" stroke="${css('--navy')}" stroke-width="2"/><text x="${cx}" y="${cy+4}" text-anchor="middle" style="font-size:11px;font-weight:800">OVA</text></g>`;},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,K=[['Propósito declarado',0],['Contenido',1],['Actividad con propósito',0],['Evaluación',0],['Contexto',1],['Metadatos (mínimos)',.5],['Licencia',0]],cw=Math.min(W/2,230),rh=(H-4)/4;let s='';
   K.forEach(([t,v],k)=>{const q=ease(p*1.8-k*.1),c=k<4?0:1,r=k<4?k:k-4,x=c*cw+(W-cw*2)/2,y=r*rh+rh/2+2,col=v===1?'#1f6f43':v?'#e4a11b':'#c0392b';
     s+=`<g opacity="${q}" data-t="${t}: ${v===1?'sí':v?'mínimos':'falta'}"><circle cx="${x+10}" cy="${y}" r="8" fill="${col}"/><text x="${x+10}" y="${y+4}" text-anchor="middle" style="font-size:10px;fill:#fff;font-weight:800">${v===1?'✓':v?'~':'✗'}</text><text x="${x+24}" y="${y+4}" style="font-size:11px">${t}</text></g>`;});
   return s;},
 p=>{const f=figs[6],W=f.clientWidth,H=f.clientHeight,P=['Objetivo','Predicción','Autoexplicación','Autoevaluación','Guía de uso','Metadatos','Licencia'],n=P.length,g=6,bw=(W-g*(n-1))/n,y=H/2-18;let s='';
   P.forEach((t,k)=>{const q=ease(p*2-k*.13),x=k*(bw+g);s+=`<g opacity="${q}" data-t="${k+1} · ${t}"><rect x="${x}" y="${y}" width="${bw}" height="36" rx="8" fill="#6b3fa0" fill-opacity="${.45+k*.07}"/><text x="${x+bw/2}" y="${y+15}" text-anchor="middle" style="font-size:12px;font-weight:800;fill:#fff">${k+1}</text>${bw>62?`<text x="${x+bw/2}" y="${y+29}" text-anchor="middle" style="font-size:9.5px;fill:#fff">${t}</text>`:''}</g>`;});
   const q=ease(p*1.6-.8);return s+`<text class="ax" x="${W/2}" y="${y+56}" text-anchor="middle" opacity="${q}" style="font-size:10.5px">envoltura delgada alrededor del HTML de la ilustración</text>`;}];
"""

S['accion_html'] = """<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Por dónde empezar</div>
  <div class="cols"><div><h5>Empieza aquí</h5><ul><li><a href="https://doi.org/10.4067/s0718-07052009000100016">Chiappe (2009): lo pedagógico en los objetos de aprendizaje</a></li><li><a href="https://www.unesco.org/en/legal-affairs/recommendation-open-educational-resources-oer">UNESCO (2019): recomendación sobre REA</a></li><li><a href="https://doi.org/10.1007/s10648-023-09842-1">Mayer (2024): aprendizaje multimedia</a></li></ul></div>
  <div><h5>Ruta de aprendizaje</h5><ul><li>1 · Distingue OVA, REA y RED</li><li>2 · Por qué una animación sola enseña poco</li><li>3 · Las tensiones actuales del concepto</li><li>4 · Envuelve una ilustración en un OVA</li></ul></div>
  <div><h5>Antes de llamarlo OVA, pregunta</h5><ul><li>¿Dice qué se aprende?</li><li>¿Pide al aprendiz hacer algo?</li><li>¿Cómo sabe si lo logró?</li><li>¿Tiene metadatos y licencia?</li></ul><a class="ir" href="#recursos">Ver todos los recursos →</a></div></div></div></div>"""

S['css'] = "#rv .pn ol a{text-decoration:none}#rv .ac .cols a{overflow-wrap:anywhere}"

kn_rv.construir(C, S, sys.argv[2])
