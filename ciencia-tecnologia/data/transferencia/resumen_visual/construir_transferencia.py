"""Resumen visual del artículo «Transferencia de conocimiento y tecnologías» (KN-REV).

Uso: python construir_transferencia.py <crc_base.py> <salida.html>
Los textos resumen ciencia-tecnologia/tecnologia-innovacion/transferencia.md: si cambia, actualízalos aquí.
"""
import importlib.util, json, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(RAIZ / 'scripts/resumen_visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

# Las cifras del tablero deben seguir en el artículo
MD = (RAIZ / 'ciencia-tecnologia/tecnologia-innovacion/transferencia.md').read_text(encoding='utf-8')
for frase in ('854 patentes concedidas a universidades', 'las nueve cesiones equivalen al 1,1 %', 'la única licencia, al 0,12 %', 'TRL 6 al 9'):
    assert frase in MD, frase

# año, documento, qué dice, a quién nombra, qué pone en marcha, a quién mira (s = mercado y sociedad, m = mercado)
DOCS = [
    ['2016', 'Política de Actores', 'Transferir a «organizaciones productivas o sociales que lo demandan».', 's', 'Oficinas que trabajan en TRL 6 al 9, con licencias y patentes como resultado.', 'm'],
    ['2017', 'Ley 1838', 'Busca «la transferencia de conocimientos a la sociedad».', 's', 'Permite crear empresas spin-off.', 'm'],
    ['2021', 'Guía de OTRI', 'Transferir «al mercado y a la sociedad».', 's', 'Reconoce oficinas que gestionan propiedad intelectual y negociación.', 'm'],
    ['2021', 'CONPES 4069', 'Transferir «hacia el sector productivo y la sociedad en general».', 's', 'Su línea de acción 8 solo menciona el sector productivo.', 'm'],
    ['2022', 'Guía de transferencia', 'Un movimiento a cambio de una contraprestación «habitualmente económica».', 'm', 'Explica cuatro vías con propiedad intelectual.', 'm'],
    ['2025', 'Tipología, versión 8', 'Llevar resultados «al mercado y a la sociedad en general».', 's', 'Beneficios tributarios para proyectos de CTeI de las empresas.', 'm'],
]

S = dict(tipo='REV', titulo_articulo='Transferencia de conocimiento y tecnologías', datos=json.dumps({'doc': DOCS}, ensure_ascii=False),
    h4='Transferir no es entregar: Minciencias ya habla de sociedad, pero sus instrumentos miran al mercado',
    pie='Ideas centrales del artículo. Pasa el cursor por los gráficos o toca un documento.')

SEC = [('tct-introduccion', 'Introducción'), ('tct-fundamentos', 'Fundamentos conceptuales'), ('tct-estado', 'Estado del conocimiento'),
       ('tct-perspectivas', 'Perspectivas en contraste'), ('tct-comparativo', 'Análisis comparativo'), ('tct-sintesis', 'Síntesis crítica'),
       ('tct-uso', 'Implicaciones y uso'), ('tct-recursos', 'Recursos y ruta'), ('tct-conclusiones', 'Conclusiones'), ('tct-referencias', 'Referencias')]
for a, _ in SEC:
    assert f'({a})=' in MD, a
MAPA = ''.join(f'<a class="ms" href="#{a}"><b>{k}</b><span>{t}</span></a>' for k, (a, t) in enumerate(SEC, 1))

S['main_html'] = f"""<div class="tl" data-i="m"><div class="lb">Lo que dicen y lo que ponen en marcha</div><div class="tx">Seis documentos, de 2016 a 2025. Toca uno para leer su texto.</div>
    <div class="fg mainfg" id="crcd-flow"><svg role="img" aria-label="Seis documentos entre 2016 y 2025: cinco nombran a la sociedad en lo que dicen; los seis miran al mercado en lo que ponen en marcha"></svg></div><div class="pn" id="crcd-doc"></div><div class="nt"><span class="es" style="background:#7a4a00">Inferido</span>Lectura del autor sobre los textos originales. <a class="ir" href="#tct-definiciones-minciencias">Ir a la sección →</a></div></div>
  <div class="tl" data-i="f"><div class="lb">Mapa del artículo</div><div class="tx">Toca una sección para ir a ella.</div><div class="mapa">{MAPA}</div></div>"""

S['main_js'] = r"""
const flEl=$('crcd-flow'),CM='#d8572a',CS='#1f6f43';let sel=0;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,n=D.doc.length,l=W<420?58:96,cw=(W-l)/n,y1=62,y2=128,X=k=>l+cw*(k+.5);
  const two=(x,y,t)=>t.map((v,i)=>`<text x="${x}" y="${y+i*13}" style="font-size:11.5px;font-weight:700">${v}</text>`).join('');
  let s=`<rect x="${l+sel*cw+1}" y="14" width="${cw-2}" height="${H-40}" rx="8" style="fill:var(--panel)"/>`+two(0,y1,W<420?['Lo que','dicen']:['Lo que dicen'])+two(0,y2,W<420?['Lo que','hacen']:['Lo que ponen','en marcha']);
  D.doc.forEach((d,k)=>{const x=X(k);s+=`<g data-k="${k}" style="cursor:pointer"><rect x="${l+k*cw}" y="10" width="${cw}" height="${H-34}" fill="transparent"/><text x="${x}" y="30" text-anchor="middle" style="font-size:12px;font-weight:800">${d[0]}</text><line x1="${x}" x2="${x}" y1="${y1+10}" y2="${y2-14}" class="ed" stroke-dasharray="3 3"/>`;
    if(d[3]==='s')s+=`<circle cx="${x-6}" cy="${y1-4}" r="9" fill="${CM}"/><circle cx="${x+7}" cy="${y1-4}" r="9" fill="${CS}"/>`;else s+=`<circle cx="${x}" cy="${y1-4}" r="9" fill="${CM}"/>`;
    s+=`<circle cx="${x}" cy="${y2}" r="9" fill="${CM}"/></g>`;});
  s+=`<circle cx="${l+8}" cy="${H-9}" r="6" fill="${CM}"/><text x="${l+18}" y="${H-5}" style="font-size:11.5px">Mercado</text><circle cx="${l+88}" cy="${H-9}" r="6" fill="${CS}"/><text x="${l+98}" y="${H-5}" style="font-size:11.5px">Sociedad</text>`;
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setDoc(k){sel=k;const d=D.doc[k];$('crcd-doc').innerHTML=`<h5>${d[1]} (${d[0]})</h5><div class="io"><b>Dice</b><span>${d[2]}</span><b>Hace</b><span>${d[4]}</span></div>`;drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setDoc(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setDoc(+g.dataset.k);});
setDoc(0);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Definición',b:'3 ideas',t:'de transferencia conviven en los documentos: movimiento, sistema y proceso.',n:'Guías y tipologías de Minciencias.',s:'doc',a:'tct-fundamentos'},
 {l:'2 · Vías',b:'4 vías',t:'de transferir con propiedad intelectual.',n:'Campinas (2009), citada por Minciencias.',s:'doc',a:'mecanismos-de-transferencia'},
 {l:'3 · Colombia',b:'1 licencia',t:'y nueve cesiones por 854 patentes concedidas a universidades, 2016-2024.',n:'Guerrero Gaitán y Lamprea (2025). Puede haber licencias sin registrar.',s:'rep',a:'tct-datos-colombia'},
 {l:'4 · Debate',b:'Vincularse',t:'se practica más que comercializar, según una revisión sistemática.',n:'Perkmann et al. (2013). La balanza es un esquema.',s:'doc',a:'tct-perspectivas'},
 {l:'5 · Decisión',b:'¿Quién recibe?',t:'Esa pregunta define el mecanismo.',n:'A partir de la comparación de mecanismos.',s:'pro',a:'tct-guia-decision'},
 {l:'6 · Desastres',b:'Sin venta',t:'En gestión del riesgo, el receptor suele ser público o comunitario.',n:'Esquema de una ruta de uso.',s:'pro',a:'transferencia-en-gestion-del-riesgo-de-desastres'}];
"""

S['dr_js'] = r"""
const B='#0279b0',G='#1f6f43',O='#d8572a',ln=(a,b,c,d,o='')=>`<line x1="${a}" y1="${b}" x2="${c}" y2="${d}" stroke="${B}" stroke-width="2" ${o}/>`,
 tx=(x,y,t,o='')=>`<text x="${x}" y="${y}" text-anchor="middle" style="font-size:11.5px;${o}">${t}</text>`,punta=(x,y)=>`<path d="M${x-7} ${y-5}L${x} ${y}L${x-7} ${y+5}" fill="none" stroke="${B}" stroke-width="2"/>`;
const VIAS=[['Cesión','Cambia el dueño'],['Licencia','Se permite el uso'],['Alianza','Se desarrolla en conjunto'],['Empresa','Nace una spin-off']];
const REC=[['Empresa con equipo técnico','Licencia y asistencia',O],['Empresa pequeña','I+D conjunta',O],['Nadie aún, pero hay mercado','Spin-off',O],['Alcaldía o entidad técnica','Formación y licencia abierta',G],['Comunidad','Apropiación y cocreación',G]];
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,w=W/3,y=H/2-10,q=ease(p);let s='';
   const a=w/2,r=w*.27;s+=`<g data-t="Movimiento: pasa de un proveedor a un receptor"><rect x="0" y="0" width="${w}" height="${H}" fill="transparent"/><circle cx="${a-r}" cy="${y}" r="9" fill="${B}"/><circle cx="${a+r}" cy="${y}" r="9" fill="none" stroke="${B}" stroke-width="2"/>${ln(a-r+12,y,a-r+12+(2*r-26)*q,y)}${q>.95?punta(a+r-13,y):''}</g>`;
   const b=w*1.5,P=[0,1,2,3,4].map(i=>[b+r*Math.cos(-Math.PI/2+i*2*Math.PI/5),y+Math.min(r,H/2-34)*Math.sin(-Math.PI/2+i*2*Math.PI/5)]);s+=`<g data-t="Sistema: muchas instituciones actúan a la vez"><rect x="${w}" y="0" width="${w}" height="${H}" fill="transparent"/>`;
   P.forEach((u,i)=>P.forEach((v,j)=>{if(j>i)s+=`<line x1="${u[0]}" y1="${u[1]}" x2="${v[0]}" y2="${v[1]}" stroke="${B}" stroke-width="1.2" opacity="${q*.6}"/>`;}));P.forEach(u=>s+=`<circle cx="${u[0]}" cy="${u[1]}" r="6.5" fill="${B}"/>`);s+='</g>';
   const c=w*2.5;s+=`<g data-t="Proceso: los resultados van con habilidades y procedimientos"><rect x="${2*w}" y="0" width="${w}" height="${H}" fill="transparent"/>`;[0,1,2,3].forEach(i=>{const o=ease(p*2-i*.3),h=9+i*9;s+=`<rect x="${c-r+i*r/2}" y="${y+18-h}" width="${r/2-3}" height="${h}" rx="2" fill="${B}" opacity="${o}"/>`;});s+='</g>';
   return s+tx(a,H-6,'Movimiento','font-weight:700')+tx(b,H-6,'Sistema','font-weight:700')+tx(c,H-6,'Proceso','font-weight:700');},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,w=W/4,y=H/2-12;const IC=[
   `<path d="M-13-17h18l8 8v26h-26z M5-17v8h8" /><path d="M-7 0h14M-7 7h9"/>`,`<circle cx="-9" cy="0" r="8"/><path d="M-1 0h20M12 0v8M18 0v6"/>`,`<circle cx="-7" cy="0" r="12"/><circle cx="7" cy="0" r="12"/>`,`<path d="M-14 17v-26l14-8 14 8v26z"/><path d="M-4 17v-10h8v10M-7-4h3M4-4h3"/>`];
   return VIAS.map((v,k)=>{const o=ease(p*2-k*.25);return `<g opacity="${o}" data-t="${v[0]}: ${v[1].toLowerCase()}"><rect x="${k*w+2}" y="4" width="${w-4}" height="${H-8}" rx="8" style="fill:var(--panel)"/><g transform="translate(${k*w+w/2} ${y})" fill="none" stroke="${B}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">${IC[k]}</g>${tx(k*w+w/2,H-18,v[0],'font-weight:700')}</g>`;}).join('');},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight,q=ease(p),top=4,hh=H-26;let c=Math.ceil(Math.sqrt(854*W/hh));while(Math.ceil(854/c)*(W/c)>hh)c++;const d=W/c;let base='',s='';const n=Math.round(854*q);
   for(let i=0;i<n;i++){const x=(i%c+.5)*d,y=top+(Math.floor(i/c)+.5)*d;if(i<10)s+=`<circle cx="${x}" cy="${y}" r="${d*.46}" fill="${i<9?B:O}"/>`;else base+=`M${(x-d*.3).toFixed(1)} ${y.toFixed(1)}h${(d*.6).toFixed(1)}`;}
   return `<g data-t="854 patentes: 9 cedidas, 1 licenciada"><rect width="${W}" height="${H}" fill="transparent"/><path d="${base}" style="stroke:var(--muted)" opacity=".45" stroke-width="${(d*.6).toFixed(1)}"/>${s}</g><circle cx="6" cy="${H-8}" r="5" fill="${B}"/><text x="15" y="${H-4}" style="font-size:11.5px">9 cedidas</text><circle cx="86" cy="${H-8}" r="5" fill="${O}"/><text x="95" y="${H-4}" style="font-size:11.5px">1 licenciada</text>`;},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,q=ease(p),cx=W/2,y=16,L=Math.min(W*.27,110),a=.1*q,dx=L*Math.cos(a),dy=L*Math.sin(a);const pl=(x,yy,c,t,r)=>`<line x1="${x}" y1="${yy}" x2="${x-22}" y2="${yy+32}" class="ed"/><line x1="${x}" y1="${yy}" x2="${x+22}" y2="${yy+32}" class="ed"/><path d="M${x-28} ${yy+32}h56a28 14 0 0 1-56 0z" fill="${c}"/>`+tx(x,yy+62,t[0],'font-weight:700')+tx(x,yy+76,t[1],'font-size:10.5px');
   return `<line x1="${cx}" y1="${y-6}" x2="${cx}" y2="${H-12}" style="stroke:var(--muted)" stroke-width="3"/><path d="M${cx-24} ${H-8}h48" style="stroke:var(--muted)" stroke-width="5"/><line x1="${cx-dx}" y1="${y-dy}" x2="${cx+dx}" y2="${y+dy}" style="stroke:var(--muted)" stroke-width="3"/><g data-t="Comercializar: patentes, licencias y empresas">${pl(cx-dx,y-dy,O,['Comercializar','patentes, licencias'])}</g><g data-t="Vincularse: investigación conjunta, contratos, consultoría y relaciones informales">${pl(cx+dx,y+dy,G,['Vincularse','I+D conjunta, asesoría'])}</g>`;},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,rh=H/5,c=W*.5,fs=W<340?9.6:11;return REC.map((r,k)=>{const y=k*rh,o=ease(p*2-k*.2);return `<g opacity="${o}" data-t="${r[0]} → ${r[1]}"><rect x="0" y="${y+1}" width="${c-12}" height="${rh-4}" rx="5" style="fill:var(--panel)"/><text x="7" y="${y+rh/2+3}" style="font-size:${fs}px">${r[0]}</text><path d="M${c-9} ${y+rh/2-5}l6 4.5-6 4.5" fill="none" stroke="${r[2]}" stroke-width="2"/><rect x="${c}" y="${y+1}" width="${W-c}" height="${rh-4}" rx="5" fill="${r[2]}"/><text x="${c+7}" y="${y+rh/2+3}" style="font-size:${fs}px;fill:#fff;font-weight:700">${r[1]}</text></g>`;}).join('');},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,N=[['Equipo','investiga'],['Entidad','aprende y opera'],['Comunidad','decide y usa']],w=W/3,y=H/2-22;let s='';
   N.forEach((n,k)=>{const x=w*(k+.5),o=ease(p*2-k*.4);s+=`<g opacity="${o}" data-t="${n[0]}: ${n[1]}"><circle cx="${x}" cy="${y}" r="17" fill="${k?G:B}"/><text x="${x}" y="${y+5}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:13px">${k+1}</text>${tx(x,y+34,n[0],'font-weight:700')}${tx(x,y+48,n[1],'font-size:10.5px')}</g>`;if(k<2)s+=`<g opacity="${o}">${ln(x+22,y,x+w-24,y)}${punta(x+w-23,y)}</g>`;});
   const q=ease(p*2-1);return s+`<g opacity="${q}"><path d="M${w*2.5} ${y+54}V${H-16}H${w*.5}V${y+56}" fill="none" stroke="${G}" stroke-width="2" stroke-dasharray="5 4"/><path d="M${w*.5-5} ${y+62}l5-7 5 7" fill="none" stroke="${G}" stroke-width="2"/>${tx(W/2,H-3,'El conocimiento local vuelve','font-size:10.5px')}</g>`;}];
"""

PLANTILLA = """1. ¿Quién recibe? (cargo u organización con nombre):
2. ¿Qué podrá hacer que hoy no puede?:
3. ¿Con qué mecanismo, y por qué ese?:
4. ¿Quién es dueño del resultado?:
5. ¿Cómo se sabrá, un año después, si lo usa?:"""

S['accion_html'] = f"""<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Úsalo</div>
  <div class="cols"><div><h5>Antes de escribir «transferencia»</h5><ul><li>Nombra a quien recibe.</li><li>Elige el mecanismo según su capacidad.</li><li>Revisa quién es dueño del resultado.</li><li>Confirma qué versión de la tipología pide la convocatoria.</li></ul><a class="ir" href="#tct-recursos">Ver la ruta de aprendizaje →</a></div>
  <div style="grid-column:span 2"><h5>Cinco preguntas para un proyecto</h5><pre id="crcd-tpl">{PLANTILLA}</pre><button class="ctl btn" id="crcd-copy">Copiar preguntas</button> <a class="ir" href="#tct-preguntas-proyecto">Ir a la sección →</a></div></div></div></div>"""

S['accion_js'] = r"""
const cb=$('crcd-copy');cb.addEventListener('click',()=>{const t=$('crcd-tpl').textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{cb.textContent='Copiadas';setTimeout(()=>cb.textContent='Copiar preguntas',1800);}).catch(()=>{cb.textContent='Selecciona y copia';});});
"""

S['css'] = ("#crcd #crcd-flow{height:180px}#crcd .mapa{display:grid;gap:4px;margin-top:6px}"
            "#crcd .ms{display:flex;gap:8px;align-items:center;padding:5px 8px;border-radius:6px;background:var(--panel);text-decoration:none;font-size:12.8px;color:var(--ink)!important}"
            "#crcd .ms b{min-width:18px;text-align:right;color:#0279b0}#crcd .ms:hover{outline:1px solid #0279b0}"
            "#rv .ac pre{white-space:pre-wrap}"
            "#rv .ac .cols>div[style]{min-width:0}@media(max-width:620px){#rv .ac .cols>div[style]{grid-column:auto!important}}")

kn_rv.construir(C, S, sys.argv[2])
