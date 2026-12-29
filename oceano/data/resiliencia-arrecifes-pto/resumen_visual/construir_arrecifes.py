"""Resumen visual del artículo «Arrecifes del Pacífico Tropical Oriental» (portal, oceano/resiliencia-arrecifes-pto.md, KN-REV).

Uso: python construir_arrecifes.py <crc_base.py> <salida.html>
El panel y la caja 3 leen dhw_por_regimen.csv y repeticion_dhw8.csv (los escribe ../dhw_por_regimen.py).
El resto de textos y cifras resume el artículo; si el artículo cambia, actualízalos aquí.
Cajas y título aprobados por el autor el 2026-12-28.
"""
import csv, importlib.util, json, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]          # raíz del portal
sys.path.insert(0, str(RAIZ / 'scripts/resumen_visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

leer = lambda n: list(csv.DictReader(open(AQUI.parent / n, encoding='utf-8')))
EV = ['1982-83', '1997-98', '2015-16', '2023-24']
COL = {'Afloramiento ecuatorial (Galápagos)': '#9e1f1a', 'Afloramiento tropical': '#0279b0', 'Térmicamente estable': '#d8572a', 'Estacional': '#1f6f43'}
reg = [{'n': r['regimen'], 'c': COL[r['regimen']], 'v': [float(r['mediana_' + e]) for e in EV]} for r in leer('dhw_por_regimen.csv')]
reg.sort(key=lambda r: list(COL).index(r['n']))
rep = {r['periodo']: r for r in leer('repeticion_dhw8.csv')}
A, B = rep['2003-2014'], rep['2015-2026']
datos = json.dumps({'reg': reg, 'px': int(B['pixeles']), 'antes': int(A['con_1_o_mas']), 'ahora': int(B['con_1_o_mas']), 'dos': int(B['con_2_o_mas'])}, ensure_ascii=False)

S = dict(tipo='REV', titulo_articulo='Arrecifes del Pacífico Tropical Oriental', datos=datos,
    h4='Se recuperaron con tiempo, corales tolerantes y refugios; hoy las tres condiciones se debilitan',
    pie='Estado: borrador · Fuentes verificadas el 2026-12-28. Toca un evento de la línea de tiempo o pasa el cursor por los gráficos.')

S['main_html'] = """<div class="tl" data-i="m" style="grid-column:1/-1"><div class="lb">Cuatro El Niño, cuatro regímenes oceanográficos</div><div class="tx">Calor acumulado típico (DHW, °C-semanas) en cada régimen. Desde 8 se espera blanqueamiento severo y mortalidad. Toca un evento.</div>
    <div class="lgd" id="rv-lg"></div><div class="fg mainfg" id="rv-lt" style="height:230px"><svg role="img" aria-label="DHW típico de cada régimen oceanográfico en los El Niño de 1982-83, 1997-98, 2015-16 y 2023-24"></svg></div><div class="pn" id="rv-ev"></div></div>
  <div class="tl" data-i="s" style="grid-column:1/-1"><div class="lb">Mapa del artículo</div><div class="tx">Toca una sección para ir a ella.</div>
    <ol class="pn" style="margin:6px 0 0;padding-left:20px;columns:5 150px;column-gap:18px;font-size:12.5px">
      <li><a href="#introduccion">Introducción</a></li><li><a href="#arrecifes-pto-fundamentos">Fundamentos</a></li>
      <li><a href="#arrecifes-pto-estado">Estado del conocimiento</a></li><li><a href="#arrecifes-pto-perspectivas">Perspectivas</a></li>
      <li><a href="#arrecifes-pto-comparativo">Análisis comparativo</a></li><li><a href="#arrecifes-pto-sintesis">Síntesis crítica</a></li>
      <li><a href="#arrecifes-pto-uso">Implicaciones y uso</a></li><li><a href="#arrecifes-pto-recursos">Recursos y ruta</a></li>
      <li><a href="#conclusiones">Conclusiones</a></li><li><a href="#referencias">Referencias</a></li></ol></div>"""

S['main_js'] = r"""
const EV=[['1982-83',1982.5,'El evento que más daño dejó: mortalidad de hasta 70-95 % en arrecifes de Costa Rica, Panamá, Colombia y Ecuador, y más del 95 % en la mayoría de los de Galápagos.'],
 ['1997-98',1997.5,'Calor extremo en Galápagos, pero menos mortalidad: 26,2 % allí, 13,1 % en Chiriquí y 0 % en el golfo de Panamá.'],
 ['2015-16',2015.5,'Daño muy desigual: la cobertura cayó en promedio 50 % en los arrecifes estudiados del sur del Pacífico de Costa Rica e isla del Coco, pero casi no cambió en las islas del Coco y del Caño.'],
 ['2023-24',2023.5,'Galápagos ya no es un caso aparte. En Huatulco, México, la mortalidad media fue del 70 % y alcanzó el 93 % en La Entrega.']];
const dc=v=>String(v).replace('.',',');
$('rv-lg').innerHTML=D.reg.map(r=>`<span><i style="background:${r.c}"></i>${esc(r.n)}</span>`).join('');
const ltEl=$('rv-lt');let es=3;
function drawFlow(){const W=ltEl.clientWidth;if(!W)return;const H=ltEl.clientHeight,l=24,r=6,b=H-34,top=16,mx=32,X=y=>l+(y-1978)/(2027-1978)*(W-l-r),Y=v=>b-v/mx*(b-top);
  const bw=Math.max(5,Math.min(13,(X(2023.5)-X(2015.5)-8)/4)),lab=W>520;let s='';
  [0,10,20,30].forEach(v=>s+=`<line x1="${l}" x2="${W-r}" y1="${Y(v)}" y2="${Y(v)}" stroke="${css('--line')}"/><text class="ax" x="${l-5}" y="${Y(v)+4}" text-anchor="end" style="font-size:10.5px">${v}</text>`);
  s+=`<line x1="${l}" x2="${W-r}" y1="${Y(8)}" y2="${Y(8)}" stroke="#9e1f1a" stroke-dasharray="4 3"/><text x="${X(2006.5)}" y="${Y(8)-5}" text-anchor="middle" style="font-size:10.5px;font-weight:700">DHW = 8</text>`;
  EV.forEach(([t,y],k)=>{const on=k===es,x0=X(y)-2*bw;s+=`<g data-k="${k}" style="cursor:pointer" opacity="${on?1:.6}"><rect x="${x0-3}" y="${top-14}" width="${4*bw+6}" height="${H-top+12}" rx="6" fill="${on?css('--blue'):'transparent'}" fill-opacity=".12"/>`;
    D.reg.forEach((g,j)=>{const v=g.v[k];s+=`<rect x="${x0+j*bw+.5}" y="${Y(v)}" width="${bw-1}" height="${b-Y(v)}" rx="2" fill="${g.c}"/>`;});
    const yy=!lab&&k===2?H-4:H-18;s+=`<text x="${X(y)}" y="${yy}" text-anchor="middle" style="font-size:11px;font-weight:${on?800:600}">${t}</text></g>`;});
  ltEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(ltEl);
function setEv(k){es=k;$('rv-ev').innerHTML=`<h5>El Niño ${EV[k][0]}</h5>${D.reg.map(r=>`<b>${esc(r.n)}:</b> ${dc(r.v[k])}`).join(' · ')}<br>${EV[k][2]}`;drawFlow();}
ltEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==es)setEv(+g.dataset.k);});
ltEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setEv(+g.dataset.k);});
setEv(3);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Qué es',b:'Resistir no es recuperarse',t:'Un arrecife puede mejorar en una y empeorar en la otra.',n:'Conceptos simplificados a partir de Lam et al. (2020).',s:'doc',a:'arrecifes-pto-fundamentos'},
 {l:'2 · Lo que se sabe',b:'10 a 15 años',t:'Tiempo que tomó a menudo la recuperación.',n:'Romero-Torres et al. (2020), datos de 1970 a 2014.',s:'doc',a:'arrecifes-pto-estado'},
 {l:'3 · El calor hoy',b:`${D.ahora} de ${D.px} píxeles`,t:'Tuvieron DHW ≥ 8 entre 2015 y 2026.',n:`Cálculo propio con OISST; ${D.dos} lo repitieron. 2026 está incompleto.`,s:'pro',a:'arrecifes-pto-calor-por-regimen'},
 {l:'4 · En disputa <span class="tg">Parcial</span>',b:'¿Refugio o riesgo?',t:'El afloramiento enfría, pero trae acidez y agua muy fría.',n:'Randall et al. (2020) frente a Palmer et al. (2022) y Manzello et al. (2014).',s:'doc',a:'arrecifes-pto-perspectivas'},
 {l:'5 · Comparación',b:'5 explicaciones',t:'No compiten: el tiempo es la condición de base.',n:'Confianza según cantidad, concordancia y tipo de estudios.',s:'pro',a:'arrecifes-pto-comparativo'},
 {l:'6 · El vacío',b:'Sin serie regional desde 2014',t:'Falta cobertura coralina comparable.',n:'No se encontró en la búsqueda de este artículo.',s:'inf',a:'arrecifes-pto-sintesis'},
 {l:'7 · Cómo usarlo',b:'Un protocolo común',t:'Mismas fechas, mismo método y datos abiertos.',n:'Entre los países de la región; un evento de El Niño cruza todas las fronteras.',s:'pro',a:'arrecifes-pto-uso'}];
"""

S['dr_js'] = r"""
const line=(P,c,q,w=2.5,x='')=>`<polyline points="${P.map(a=>a.join(',')).join(' ')}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" pathLength="1" ${x||`stroke-dasharray="1" stroke-dashoffset="${1-q}"`}/>`;
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,q=ease(p),b=H-16,X=v=>v*W,Y=v=>14+(1-v)*(b-14);
   let s=`<line x1="0" x2="${W}" y1="${b}" y2="${b}" stroke="${css('--line')}"/><line x1="${X(.22)}" x2="${X(.22)}" y1="10" y2="${b}" stroke="#9e1f1a" stroke-dasharray="3 3"/><text class="ax" x="${X(.22)+4}" y="${H-3}" style="font-size:10.5px">evento de calor</text><text class="ax" x="${W}" y="${H-3}" text-anchor="end" style="font-size:10.5px">tiempo →</text>`;
   s+=`<g data-t="Esquema: pierde poco coral, pero no lo recupera">${line([[0,Y(.9)],[X(.22),Y(.9)],[X(.3),Y(.62)],[W,Y(.6)]],'#0279b0',q)}<text x="${X(.32)}" y="${Y(.62)-6}" style="font-size:10.5px;font-weight:700">resiste, no se recupera</text></g>`;
   s+=`<g data-t="Esquema: pierde mucho coral y luego lo recupera">${line([[0,Y(.86)],[X(.22),Y(.86)],[X(.3),Y(.08)],[X(.55),Y(.16)],[X(.8),Y(.7)],[W,Y(.84)]],'#d8572a',q)}<text x="${X(.36)}" y="${Y(.2)}" style="font-size:10.5px;font-weight:700">cae y se recupera</text></g>`;
   return s;},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,q=ease(p),b=H-18,x0=W*.1,x1=W*.18,xa=W*.62,xb=W*.86,yt=18,yb=b-8;
   let s=`<line x1="0" x2="${W}" y1="${b}" y2="${b}" stroke="${css('--line')}"/><g data-t="Rango de años en que muchos arrecifes de la región se recuperaron"><rect x="${xa}" y="${yt-8}" width="${(xb-xa)*q}" height="${b-yt+8}" fill="#1f6f43" fill-opacity=".16"/></g>`;
   s+=line([[0,yt],[x0,yt],[x1,yb],[W*.35,yb-12],[W*.55,yt+26],[W*.74,yt+3],[W,yt]],'#1f6f43',q);
   s+=`<text class="ax" x="${x1}" y="${H-4}" text-anchor="middle" style="font-size:10.5px">El Niño</text><text x="${xa}" y="${H-4}" text-anchor="middle" style="font-size:10.5px;font-weight:700">10 años</text><text x="${xb}" y="${H-4}" text-anchor="middle" style="font-size:10.5px;font-weight:700">15 años</text><text class="ax" x="${x1+10}" y="${yt+4}" style="font-size:10.5px">cobertura coralina (esquema)</text>`;return s;},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight,n=D.px,g=(W-2)/n,r=Math.min(6,g/2-1);let s='';
   [['2003 a 2014',D.antes],['2015 a 2026',D.ahora]].forEach(([t,v],j)=>{const y=14+j*(H/2);s+=`<g data-t="${t}: ${v} de ${n} píxeles con algún año de DHW ≥ 8"><rect x="0" y="${y-12}" width="${W}" height="${H/2-4}" fill="transparent"/><text x="0" y="${y}" style="font-size:11px;font-weight:700">${t}: ${v} de ${n}</text>`;
     for(let i=0;i<n;i++){const on=i<v&&ease(p*1.8-i*.03)>.3;s+=`<circle cx="${g*i+g/2+1}" cy="${y+18}" r="${r}" fill="${on?'#9e1f1a':'none'}" stroke="${on?'#9e1f1a':css('--muted')}" stroke-width="1.2"/>`;}s+='</g>';});return s;},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,cx=W/2,a=Math.sin(ease(p)*Math.PI*3)*(1-ease(p))*.16,L=Math.min(W*.3,130),y0=20,x1=cx-L*Math.cos(a),y1=y0-L*Math.sin(a),x2=cx+L*Math.cos(a),y2=y0+L*Math.sin(a),bw=Math.min(W*.44,170);
   const c=(x,y,t,col,LN)=>{const X=Math.max(bw/2,Math.min(W-bw/2,x));return `<g data-t="${t}"><line x1="${x}" x2="${X}" y1="${y}" y2="${y+14}" stroke="${css('--muted')}"/><rect x="${X-bw/2}" y="${y+14}" width="${bw}" height="56" rx="8" fill="${col}" fill-opacity=".14" stroke="${col}"/>${LN.map((z,k)=>`<text x="${X}" y="${y+30+k*15}" text-anchor="middle" style="font-size:10.5px;${k?'':'font-weight:800'}">${z}</text>`).join('')}</g>`;};
   return `<path d="M${cx} ${y0}L${cx} ${H-6}M${cx-20} ${H-6}L${cx+20} ${H-6}" stroke="${css('--muted')}" stroke-width="3" stroke-linecap="round"/><line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${css('--navy')}" stroke-width="4" stroke-linecap="round"/>`+c(x1,y1,'En 2016 los corales del golfo de Panamá, con más afloramiento, estuvieron mejor que los de Chiriquí','#0279b0',['Refugio','menos calor en','el golfo de Panamá'])+c(x2,y2,'En bahía Culebra, agua muy fría y algas nocivas se asocian a la mortandad de 2009; en Galápagos no han vuelto arrecifes donde el pH era menor de 8,0','#9e1f1a',['Riesgo','frío y algas nocivas,','más acidez']);},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,B=[['Tiempo entre eventos',4,'Alta'],['Simbiontes tolerantes',3,'Media-alta'],['Afloramiento como refugio',2,'Media'],['Conexión entre arrecifes',1,'Media-baja'],['Pocas presiones locales',1,'Media-baja']],lw=Math.min(150,W*.46),rh=H/5,sg=Math.min(26,(W-lw-74)/4);let s='';
   B.forEach(([t,v,e],k)=>{const y=k*rh;s+=`<g data-t="${t}: confianza ${e.toLowerCase()}"><text x="0" y="${y+rh/2+4}" style="font-size:10.8px;${k?'':'font-weight:800'}">${t}</text>`;
     for(let i=0;i<4;i++)s+=`<rect x="${lw+i*sg}" y="${y+rh/2-6}" width="${sg-3}" height="12" rx="3" fill="${i<v&&ease(p*2-k*.15-i*.1)>.3?'#6b3fa0':css('--line')}"/>`;
     s+=`<text class="ax" x="${lw+4*sg+4}" y="${y+rh/2+4}" style="font-size:10.5px">${e}</text></g>`;});return s;},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,q=ease(p),X=y=>6+(y-1970)/(2026-1970)*(W-12),y=H/2-8,h=26;
   let s=`<g data-t="Serie regional de cobertura coralina, 1970 a 2014 (Romero-Torres et al., 2020)"><rect x="${X(1970)}" y="${y}" width="${(X(2014)-X(1970))*q}" height="${h}" rx="5" fill="#1f6f43" fill-opacity=".85"/><text x="${(X(1970)+X(2014))/2}" y="${y+17}" text-anchor="middle" style="font-size:11px;font-weight:700;fill:#fff">cobertura coralina, 44 años</text></g>`;
   s+=`<g data-t="No se encontró una serie regional comparable posterior a 2014"><rect x="${X(2014)+3}" y="${y}" width="${X(2026)-X(2014)-3}" height="${h}" rx="5" fill="${css('--panel')}" stroke="#9e1f1a" stroke-width="1.5" stroke-dasharray="4 3"/><text x="${(X(2014)+X(2026))/2+1}" y="${y+18}" text-anchor="middle" style="font-size:14px;font-weight:800">?</text></g>`;
   [[1970,'start'],[2014,'middle'],[2026,'end']].forEach(([a,k])=>s+=`<text class="ax" x="${X(a)}" y="${y+h+16}" text-anchor="${k}" style="font-size:10.5px">${a}</text>`);
   [1982.5,1997.5,2015.5,2023.5].forEach(a=>s+=`<path d="M${X(a)-4} ${y-12}h8l-4 7z" fill="#d8572a"/>`);return s+`<text x="6" y="${y-17}" style="font-size:10.5px">▾ El Niño fuertes</text>`.replace('▾ ','');},
 p=>{const f=figs[6],W=f.clientWidth,H=f.clientHeight,w=Math.min(W,560),x0=(W-w)/2,N=[['México',.06,.2],['El Salvador',.27,.42],['Nicaragua',.42,.16],['Costa Rica',.5,.62],['Panamá',.68,.4],['Colombia',.86,.24],['Ecuador',.84,.76],['Clipperton',.14,.76]],E=[[0,1],[1,2],[2,3],[1,3],[3,4],[4,5],[4,6],[5,6],[0,7],[1,7],[3,6]],P=N.map(([,x,y])=>[x0+30+x*(w-60),10+y*(H-34)]);let s='';
   E.forEach(([a,b],k)=>{const q=ease(p*1.8-k*.08);s+=`<line x1="${P[a][0]}" y1="${P[a][1]}" x2="${P[a][0]+(P[b][0]-P[a][0])*q}" y2="${P[a][1]+(P[b][1]-P[a][1])*q}" stroke="#6b3fa0" stroke-opacity=".4" stroke-width="1.5"/>`;});
   N.forEach(([t],k)=>{const[x,y]=P[k];s+=`<g data-t="${t}: mismas fechas, mismo método y datos abiertos"><circle cx="${x}" cy="${y}" r="7" fill="#6b3fa0" stroke="${css('--bg')}" stroke-width="2"/><text x="${x}" y="${y+19}" text-anchor="middle" style="font-size:10.5px;font-weight:600;paint-order:stroke;stroke:${css('--bg')};stroke-width:4px">${t}</text></g>`;});return s;}];
"""

S['accion_html'] = """<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Por dónde empezar</div>
  <div class="cols"><div><h5>Empieza aquí</h5><ul><li><a href="https://doi.org/10.1111/gcb.15126">Romero-Torres et al. (2020): resiliencia en la región</a></li><li><a href="https://doi.org/10.1073/pnas.2202388120">Palacio-Castro et al. (2023): simbiontes tolerantes</a></li><li><a href="https://mromerot.github.io/cuaderno-resiliencia-arrecifes-etp/">Cuaderno: calcula el DHW de la región</a></li></ul></div>
  <div><h5>Ruta de aprendizaje</h5><ul><li>1 · Qué es el calor acumulado (DHW)</li><li>2 · Resistencia y recuperación</li><li>3 · Qué pasó en la región</li><li>4 · Qué pone en duda la recuperación</li></ul></div>
  <div><h5>Antes de llamarlo refugio, pregunta</h5><ul><li>¿Se midió la temperatura en el arrecife?</li><li>¿Hay datos de pH?</li><li>¿Resistió varios eventos o solo uno?</li></ul><a class="ir" href="#arrecifes-pto-recursos">Ver todos los recursos →</a></div></div></div></div>"""

S['css'] = """#rv .pn ol a{text-decoration:none}#rv .ac .cols a{overflow-wrap:anywhere}
#rv .row{flex-direction:column;gap:4px}#rv .row .bg{font-size:21px;line-height:1.15}
#rv .tl[data-i="3"]{border-style:dashed;border-color:#9e1f1a}
#rv .lgd{display:flex;flex-wrap:wrap;gap:2px 14px;font-size:12px;margin-top:4px}#rv .lgd i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:5px}"""

kn_rv.construir(C, S, sys.argv[2])
