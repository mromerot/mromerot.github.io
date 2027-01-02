"""Resumen visual del artículo «Fundraising» (gestion-proyectos/fundraising.md, KN-MTH).

Uso: python construir_fundraising.py <crc_base.py> <salida.html>
La matriz de habilidades y el embudo se leen de los CSV del artículo; los textos lo resumen: si cambia, actualízalos aquí.
"""
import csv, importlib.util, json, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(RAIZ / 'scripts/resumen_visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)


def leer(n):
    with open(AQUI.parent / n, encoding='utf-8') as f:
        return list(csv.reader(f))[1:]


HAB = leer('vacantes-habilidades_2027-01-01.csv')
EMB = [[r[0], int(r[1]), float(r[2])] for r in leer('ejemplo-embudo.csv')]
assert sum(m for _, m, _ in EMB) == 1_530_000 and round(sum(m * p for _, m, p in EMB)) == 497_000
assert [all(v == 'pide' for v in r[1:]) for r in HAB].count(True) == 3

S = dict(tipo='MTH', titulo_articulo='Fundraising', datos=json.dumps({'hab': HAB, 'emb': EMB}, ensure_ascii=False),
    h4='Conseguir fondos es gestionar relaciones y oportunidades, no solo escribir propuestas',
    pie='Ideas centrales del artículo. Pasa el cursor por los gráficos o toca un paso.')

SEC = [('introduccion', 'Introducción'), ('fundamentos', 'Fundamentos conceptuales'), ('metodo', 'El método paso a paso'),
       ('tutorial', 'Tutorial aplicado'), ('variantes', 'Variantes y alternativas'), ('limitaciones', 'Limitaciones y errores'),
       ('aplicaciones', 'Aplicaciones y habilidades'), ('recursos', 'Recursos y ruta'), ('conclusiones', 'Conclusiones'), ('referencias', 'Referencias')]
MAPA = ''.join(f'<a class="ms" href="#{a}"><b>{k}</b><span>{t}</span></a>' for k, (a, t) in enumerate(SEC, 1))

S['main_html'] = f"""<div class="tl" data-i="m"><div class="lb">El método en siete pasos</div><div class="tx">Toca un paso para ver qué entra, qué se hace y qué sale.</div>
    <div class="fg mainfg" id="crcd-flow"><svg role="img" aria-label="Ciclo de siete pasos: definir, investigar, cultivar, codiseñar, solicitar, negociar y rendir cuentas"></svg></div><div class="pn" id="crcd-paso"></div></div>
  <div class="tl" data-i="f"><div class="lb">Mapa del artículo</div><div class="tx">Toca una sección para ir a ella.</div><div class="mapa">{MAPA}</div></div>"""

S['main_js'] = r"""
const PS=[['Definir','Definir la necesidad','Plan y presupuesto de la organización','Calcular la brecha y escribir el caso de apoyo','Brecha en dinero y plazo; caso de una página'],
 ['Investigar','Investigar y priorizar','Caso de apoyo y fuentes públicas','Mapear financiadores, revisar requisitos y puntuar','Lista corta de financiadores'],
 ['Cultivar','Cultivar la relación','Lista corta y red de contactos','Reunirse, compartir evidencia, escuchar prioridades','Plan de relación con responsable'],
 ['Codiseñar','Codiseñar el proyecto','Prioridades del financiador y del territorio','Taller con socios, roles y presupuesto preliminar','Nota conceptual'],
 ['Solicitar','Solicitar','Nota conceptual y términos de la convocatoria','Redactar, presupuestar, revisar y enviar','Propuesta completa'],
 ['Negociar','Negociar y formalizar','Respuesta del financiador','Ajustar alcance, costos, indicadores y obligaciones','Convenio firmado'],
 ['Rendir','Rendir cuentas y renovar','Convenio y datos del proyecto','Informar, agradecer, comunicar y proponer continuidad','Informes y relación vigente']];
const flEl=$('crcd-flow');let sel=0;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,n=PS.length,cx=W/2,cy=H/2,rx=Math.min(W/2-46,190),ry=H/2-32,A=k=>-Math.PI/2+k*2*Math.PI/n,X=k=>cx+rx*Math.cos(A(k)),Y=k=>cy+ry*Math.sin(A(k));
  const el=`M${cx} ${cy-ry}A${rx} ${ry} 0 1 1 ${cx-.1} ${cy-ry}`;
  let s=`<path d="${el}" fill="none" class="ed"/><circle r="4" fill="#d8572a"><animateMotion dur="9s" repeatCount="indefinite" path="${el}"/></circle><text x="${cx}" y="${cy-2}" text-anchor="middle" style="font-size:12px;font-weight:800">Pedir llega</text><text x="${cx}" y="${cy+13}" text-anchor="middle" style="font-size:12px;font-weight:800">a mitad del ciclo</text>`;
  PS.forEach((p,k)=>{const on=k===sel,c=k===4?'#d8572a':'#0279b0';s+=`<g data-k="${k}" style="cursor:pointer"><circle cx="${X(k)}" cy="${Y(k)}" r="${on?15:12}" fill="${on?c:css('--bg')}" stroke="${c}" stroke-width="2"/><text x="${X(k)}" y="${Y(k)+4.5}" text-anchor="middle" style="font-weight:800;font-size:12.5px;fill:${on?'#fff':c}">${k+1}</text><text x="${X(k)}" y="${Y(k)+27}" text-anchor="middle" style="font-size:10.5px;paint-order:stroke;stroke:${css('--bg')};stroke-width:5px;stroke-linejoin:round">${p[0]}</text></g>`;});
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setPaso(k){sel=k;const p=PS[k];$('crcd-paso').innerHTML=`<h5>${k+1}. ${p[1]}</h5><div class="io"><b>Entra</b><span>${p[2]}</span><b>Se hace</b><span>${p[3]}</span><b>Sale</b><span>${p[4]}</span></div>`;drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setPaso(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setPaso(+g.dataset.k);});
setPaso(0);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Contexto',b:'−23,1 %',t:'cayó la ayuda oficial al desarrollo en 2025, en términos reales.',n:'Datos preliminares de la OCDE, según RTÉ (2026).',s:'doc',a:'introduccion'},
 {l:'2 · Ciclo',b:'5 momentos',t:'en la cooperación y en la filantropía: la relación va antes y después de pedir.',n:'CFS (2020) y Blackbaud (s. f.).',s:'doc',a:'fundamentos'},
 {l:'3 · Embudo',b:'49,7 %',t:'de la brecha cubre el embudo ponderado, aunque parecía cubrir el 153 %.',n:'Ejemplo ilustrativo con cifras inventadas.',s:'pro',a:'tutorial'},
 {l:'4 · Vías',b:'5 vías',t:'de captación: en cada una decide alguien distinto.',n:'Comparación a partir de vacantes y fuentes.',s:'inf',a:'variantes'},
 {l:'5 · Límites',b:'7 %',t:'de los costos directos: tasa máxima habitual de la Unión Europea para costos indirectos.',n:'Reglamento 2024/2509; admite excepciones motivadas.',s:'doc',a:'limitaciones'},
 {l:'6 · Habilidades',b:'3 de 9',t:'habilidades las piden las cinco vacantes: estrategia, relaciones y coordinación.',n:'Cuatro de las cinco son de TNC: no es una muestra del mercado.',s:'inf',a:'habilidades'}];
"""

S['dr_js'] = r"""
const LIM=['Depender de un solo financiador','Desviar la misión','Ocultar los costos reales','Confundir actividad con avance','Prometer de más','Hablar por las comunidades'];
const VIA=[['Públicos y multilaterales','Gobiernos y entidades acreditadas','Prioridad nacional'],['Fundaciones','Personal técnico y junta','Encaje temático'],['Empresas','Sostenibilidad y dirección','Interés común'],['Individuos','Cada persona','Confianza'],['Inversión de impacto','Inversionistas y gestores','Retorno y riesgo']];
const mil=x=>String(Math.round(x/1000))+' mil';
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,q=ease(p),B=[['Total',23.1,'#0279b0'],['Estados Unidos',56.9,'#d8572a'],['Alemania',17.4,'#f39a4c']],l=96,rh=(H-18)/3;let s=ttl('Reducción en 2025 (%)');
   B.forEach(([t,v,c],k)=>{const y=20+k*rh,w=(W-l-44)*v/60*q;s+=`<g data-t="${t}: −${String(v).replace('.',',')} %"><text x="${l-6}" y="${y+rh/2+2}" text-anchor="end" style="font-size:11.5px">${t}</text><rect x="${l}" y="${y}" width="${w}" height="${rh-8}" rx="4" fill="${c}"/><text x="${l+w+5}" y="${y+rh/2+2}" style="font-size:11.5px;font-weight:700">${String(v).replace('.',',')}</text></g>`;});return s;},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,R2=[['Cooperación',['Identificar','Involucrar','Negociar','Administrar','Comunicar'],'#0279b0'],['Filantropía',['Identificar','Calificar','Cultivar','Solicitar','Fidelizar'],'#1f6f43']],g=4,w=(W-g*4)/5;let s='';
   R2.forEach(([t,L,c],j)=>{const y=j*(H/2);s+=`<text x="0" y="${y+12}" style="font-size:11px;font-weight:700;fill:${c}">${t}</text>`;L.forEach((x,k)=>{const o=ease(p*2-k*.2-j*.15);s+=`<g opacity="${o}" data-t="${k+1}. ${x}"><rect x="${k*(w+g)}" y="${y+18}" width="${w}" height="${H/2-26}" rx="6" fill="${c}"/><text x="${k*(w+g)+w/2}" y="${y+18+(H/2-26)/2+4}" text-anchor="middle" style="fill:#fff;font-weight:700;font-size:${w<62?8.5:10.5}px">${x}</text></g>`;});});return s;},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight,q=ease(p),M=D.emb.reduce((a,r)=>a+r[1],0),PO=D.emb.reduce((a,r)=>a+r[1]*r[2],0),C5=['#0a2f5c','#0279b0','#1f6f43','#f39a4c','#d8572a'],sc=(W-4)/M;let s='';
   [['Monto solicitado: 1 530 000 dólares',r=>r[1],0],['Monto ponderado: 497 000 dólares',r=>r[1]*r[2],H/2]].forEach(([t,v,y])=>{let x=0;s+=`<text x="0" y="${y+12}" style="font-size:11.5px;font-weight:700">${t}</text>`;D.emb.forEach((r,k)=>{const w=v(r)*sc*q;s+=`<rect data-t="${esc(r[0])}: ${mil(v(r))} dólares" x="${x}" y="${y+18}" width="${Math.max(0,w-1)}" height="${H/2-28}" fill="${C5[k]}"/>`;x+=w;});});
   const bx=1e6*sc;return s+`<line x1="${bx}" x2="${bx}" y1="16" y2="${H-4}" stroke="${css('--ink')||'#14213d'}" stroke-width="1.5" stroke-dasharray="4 3"/><text x="${bx+4}" y="${H-12}" style="font-size:10.5px">brecha: 1 000 000</text>`;},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,rh=H/5,c1=W*.42;let s='';
   VIA.forEach((r,k)=>{const y=k*rh,o=ease(p*2-k*.2);s+=`<g opacity="${o}" data-t="${r[0]} · decide: ${r[1].toLowerCase()} · pesa: ${r[2].toLowerCase()}"><rect x="0" y="${y+1}" width="${c1}" height="${rh-4}" rx="5" fill="#0279b0"/><text x="7" y="${y+rh/2+3}" style="fill:#fff;font-weight:700;font-size:${W<330?9:10.5}px">${r[0]}</text><rect x="${c1+4}" y="${y+1}" width="${W-c1-4}" height="${rh-4}" rx="5" fill="${css('--panel')}"/><text x="${c1+11}" y="${y+rh/2+3}" style="font-size:${W<330?9:10.5}px">${r[2]}</text></g>`;});return s;},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,rh=(H-2)/LIM.length;let s='';
   LIM.forEach((t,k)=>{const q=ease(p*1.8-k*.13),y=k*rh;s+=`<g opacity="${q}" data-t="${t}"><rect x="0" y="${y+1}" width="${W*q}" height="${rh-3}" rx="4" fill="${k===2?'#d8572a':css('--panel')}"/><text x="8" y="${y+rh/2+4}" style="font-size:11.5px;${k===2?'fill:#fff;font-weight:700':''}">${t}</text></g>`;});return s;},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,N=D.hab.length,top=16,rh=(H-top-18)/N,CO={pide:'#0279b0',desea:'#fcc88a','no menciona':css('--line')},V=['Fondos públicos','Inversión','Individuos','Empresas y fundaciones','Fondo ambiental'],l=Math.min(W*.66,250),cw=(W-l)/5,SH=['Estrategia y planes','Gestión de relaciones','Coordinación de equipos','Propuestas y materiales','Seguimiento y CRM','Investigación de donantes','Idiomas','Negociación','Mecanismos financieros'],CC=['Públ.','Inver.','Indiv.','Empr.','F. amb.'];let s=CC.map((c,j)=>`<text data-t="${V[j]}" x="${l+j*cw+cw/2}" y="10" text-anchor="middle" style="font-size:${cw<30?7:9.5}px">${c}</text>`).join('');
   D.hab.forEach((r,k)=>{const y=top+k*rh;s+=`<text x="0" y="${y+rh/2+4}" style="font-size:11px;${k<3?'font-weight:800':''}">${SH[k]}</text>`;for(let j=0;j<5;j++){const o=ease(p*2-(k+j)*.07);s+=`<rect data-t="${esc(r[0])} · ${V[j]}: ${r[j+1]}" opacity="${o}" x="${l+j*cw+1}" y="${y+1.5}" width="${cw-3}" height="${rh-3}" rx="3" fill="${CO[r[j+1]]}"/>`;}});
   [['pide','Pide'],['desea','Desea'],['no menciona','No menciona']].forEach(([k,x],i)=>{s+=`<rect x="${i*62}" y="${H-12}" width="10" height="10" rx="2" fill="${CO[k]}"/><text x="${i*62+14}" y="${H-3}" style="font-size:10.5px">${x}</text>`;});return s;}];
"""

PLANTILLA = """financiador;contacto;responsable;monto;probabilidad;ponderado;estado;próxima acción;fecha
...;...;...;0;0 %;=monto*probabilidad;investigar;...;AAAA-MM-DD

¿Participamos? Sigue solo si las cinco respuestas son «sí»
1. ¿Cumplimos todos los requisitos de elegibilidad?
2. ¿El proyecto se haría aunque este financiador no existiera?
3. ¿Tenemos socios y avales, o tiempo real para conseguirlos?
4. ¿Podemos administrar e informar lo que exige el convenio?
5. ¿El presupuesto cubre lo que de verdad cuesta hacerlo?"""

S['accion_html'] = f"""<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Pruébalo</div>
  <div class="cols"><div><h5>Por dónde empezar</h5><ul><li>Calcula tu brecha y escribe el caso de apoyo en una página.</li><li>Puntúa de 5 a 10 financiadores.</li><li>Haz el autodiagnóstico de habilidades.</li><li>Base de filantropía: los cursos de UC Davis. Para fondos públicos, suma las guías del GEF y del GCF.</li></ul><a class="ir" href="#recursos">Ver la ruta de aprendizaje →</a></div>
  <div style="grid-column:span 2"><h5>Plantilla de seguimiento y decisión</h5><pre id="crcd-tpl">{PLANTILLA}</pre><button class="ctl btn" id="crcd-copy">Copiar plantilla</button> <a class="ir" href="#tutorial">Ver el ejemplo resuelto →</a></div></div></div></div>"""

S['accion_js'] = r"""
const cb=$('crcd-copy');cb.addEventListener('click',()=>{const t=$('crcd-tpl').textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{cb.textContent='Copiada';setTimeout(()=>cb.textContent='Copiar plantilla',1800);}).catch(()=>{cb.textContent='Selecciona y copia';});});
"""

S['css'] = ("#crcd #crcd-flow{height:230px}#crcd .mapa{display:grid;gap:4px;margin-top:6px}"
            "#crcd .ms{display:flex;gap:8px;align-items:center;padding:5px 8px;border-radius:6px;background:var(--panel);text-decoration:none;font-size:12.8px;color:var(--ink)!important}"
            "#crcd .ms b{min-width:18px;text-align:right;color:#0279b0}#crcd .ms:hover{outline:1px solid #0279b0}"
            "#crcd .tl[data-i='5'] .fg{height:205px}"
            "#rv .ac .cols>div[style]{min-width:0}@media(max-width:620px){#rv .ac .cols>div[style]{grid-column:auto!important}}")

kn_rv.construir(C, S, sys.argv[2])
