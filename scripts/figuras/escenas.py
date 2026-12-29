"""Ilustraciones de fenómenos, según la guía del portal (ciencia-datos/ilustraciones.md):
corte que deja ver el interior, estructura en grises, color solo para lo invisible o activo, recorrido por pasos con una
frase, máximo cuatro rótulos en la vista general y dos por paso, y un solo modelo que mueve el dibujo y las cifras."""
import json

CSS = """
:root{--n0:#eef0f2;--n1:#d9dde1;--n2:#b9bfc5;--n3:#8d959c;--n4:#4c5359;--mar:#dcebfa;--mar2:#c4dcf5}
body.oscuro{--n0:#30373b;--n1:#465056;--n2:#5a656c;--n3:#7f8b92;--n4:#c3cbd0;--mar:#1b3047;--mar2:#25415f}
.es{max-width:660px;margin:0 auto}.es svg{border:1px solid var(--linea);border-radius:10px}
.es svg text{font-size:15px;font-weight:600;fill:var(--tinta);paint-order:stroke;stroke:var(--fondo);stroke-width:4px;stroke-linejoin:round}
.es .guia{stroke:var(--tinta);stroke-width:1;fill:none}[data-p]{transition:opacity .4s}
.fila{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0}.fila button{font:inherit;font-size:.84rem;min-height:34px;padding:4px 11px;border-radius:17px;border:1px solid var(--linea);background:var(--caja);color:var(--tinta);cursor:pointer}
.fila button:hover{border-color:var(--tenue)}.fila button:focus-visible{outline:2px solid var(--a);outline-offset:2px}.fila button[aria-pressed=true]{background:var(--tinta);color:var(--fondo);border-color:var(--tinta)}
.ctl{align-items:center}.ctl+.fila{margin-top:6px}.fra{min-height:4.3em;margin:10px 0 0}.tel{flex:1 1 110px;font-size:.84rem;color:var(--tenue);margin:0;font-variant-numeric:tabular-nums;min-height:1.4em}
.mm{grid-template-columns:repeat(3,1fr)}@media(max-width:560px){.mm{grid-template-columns:1fr 1fr;gap:8px}.mm .p{padding:8px}}
"""

# Motor común. Cada escena define PASOS [{b, t, s, d}] y pinta(s, p, E): s = estado interpolado; p = avance del paso (0-1).
MOTOR = """
(function(){var $=function(q){return document.querySelector(q)},NS='http://www.w3.org/2000/svg',sv=$('.es svg');
var quieto=matchMedia('(prefers-reduced-motion: reduce)').matches,paso=0,ini=0,rep=false,andar=!quieto,visto=true,ult=0,reloj=0,s=Object.assign({},PASOS[0].s);
var E={pon:function(id,k,v){var n=document.getElementById(id);if(n)n.setAttribute(k,v)},tel:function(x){var n=$('.tel');if(n.textContent!==x)n.textContent=x},vel:{}};
var flujos=[].map.call(sv.querySelectorAll('.fj'),function(f){var n=+f.dataset.n||6,g=document.createElementNS(NS,'g');g.setAttribute('data-p',f.dataset.p||'*');
for(var i=0;i<n;i++){var c=document.createElementNS(NS,'circle');c.setAttribute('r',f.dataset.r||3.4);c.setAttribute('fill',f.dataset.c);g.appendChild(c)}f.parentNode.insertBefore(g,f.nextSibling);return{f:f,g:g,n:n,u:0}});
var ctl=$('.ctl'),fila=$('.pasos'),bs=PASOS.map(function(P,i){var b=document.createElement('button');b.type='button';b.textContent=P.b;b.onclick=function(){rep=false;ir(i)};fila.appendChild(b);return b});
var br=document.createElement('button');br.type='button';br.className='rep';br.onclick=function(){rep=!rep;andar=rep||andar;if(rep)ir(paso>=PASOS.length-1?0:paso);rot()};ctl.appendChild(br);
var bp=document.createElement('button');bp.type='button';bp.onclick=function(){andar=!andar;if(!andar)rep=false;rot()};ctl.appendChild(bp);
function rot(){br.textContent=rep?'Detener ciclo':'Reproducir ciclo';bp.textContent=andar?'Pausa':'Animar'}
function ir(i){paso=i;ini=reloj;bs.forEach(function(b,j){b.setAttribute('aria-pressed',j===i)});$('.fra').textContent=PASOS[i].t;
[].forEach.call(sv.querySelectorAll('[data-p]'),function(n){var p=n.dataset.p;n.style.opacity=p==='*'||p.split(' ').indexOf(String(i))>=0?1:0});
if(!andar){for(var k in PASOS[i].s)s[k]=PASOS[i].s[k]}rot();cuadro()}
function cuadro(){var P=PASOS[paso],d=P.d||3,p=andar?Math.min(1,((reloj-ini)%(d+1.4))/d):1;pinta(s,p,E,paso);
flujos.forEach(function(o){if(o.g.style.opacity==='0')return;var L=o.f.getTotalLength();for(var i=0;i<o.n;i++){var q=o.f.getPointAtLength(((o.u/L+i/o.n)%1)*L),c=o.g.childNodes[i];c.setAttribute('cx',q.x);c.setAttribute('cy',q.y)}})}
function bucle(t){var dt=Math.min(.05,(t-ult)/1000);ult=t;if(andar&&visto){reloj+=dt;var P=PASOS[paso];for(var k in P.s)s[k]+=(P.s[k]-s[k])*Math.min(1,dt*3.2);
flujos.forEach(function(o){var v=E.vel[o.f.id];o.u+=dt*(v===undefined?(+o.f.dataset.v||55):v)});
if(rep&&reloj-ini>(P.d||3)+1.4){if(paso<PASOS.length-1)ir(paso+1);else{rep=false;rot()}}cuadro()}requestAnimationFrame(bucle)}
if('IntersectionObserver' in window)new IntersectionObserver(function(e){visto=e[e.length-1].isIntersecting}).observe(sv);
var h=/step=(\\d+)/.exec(location.hash);ir(h?Math.min(PASOS.length-1,+h[1]):0);requestAnimationFrame(bucle)})();
"""

P = lambda *xy: "M" + "L".join(f"{x} {y}" for x, y in xy)


def et(x, y, txt, px, py, p, a="middle"):
    """Rótulo con línea guía hasta (px, py)."""
    x0, y0 = x, (y + 5 if py > y else y - 14)
    if abs(py - y) < 34 and abs(px - x) > 30:   # punto a un lado: la guía sale del costado del texto
        x0, y0 = x + (1 if px > x else -1) * (len(txt) * 4.3 + 5), y - 5
    return f'<g data-p="{p}"><path class="guia" d="M{x0:.0f} {y0}L{px} {py}"/><circle cx="{px}" cy="{py}" r="2.5" fill="var(--tinta)"/><text x="{x}" y="{y}" text-anchor="{a}">{txt}</text></g>'


def fj(id_, d, c, p="*", n=6, v=55, r=3.4, linea=True):
    """Flujo: trayectoria tenue y partículas que la recorren."""
    return f'<path id="{id_}" class="fj" data-p="{p}" data-n="{n}" data-v="{v}" data-r="{r}" data-c="var(--{c})" d="{d}" fill="none" stroke="var(--{c})" stroke-width="1.5" stroke-opacity="{.45 if linea else 0}"/>'


def escena(alt, dibujo, pasos, pinta, h=270, ley="", extra=""):
    js = f"var PASOS={json.dumps(pasos, ensure_ascii=False)};\nfunction pinta(s,p,E,paso){{{pinta}}}\n{MOTOR}"
    return (f'<div class="es">{ley}<svg viewBox="0 0 480 {h}" role="img" aria-label="{alt}">{dibujo}</svg><div class="fila ctl"><p class="tel"></p></div>'
            f'<div class="fila pasos" role="group" aria-label="Pasos"></div><p class="fra" aria-live="polite"></p></div>{extra}<script>{js}</script>')


ley = lambda *xs: '<div class="ley">' + "".join(f'<span><i style="background:var(--{c})"></i>{t}</span>' for c, t in xs) + "</div>"

# ---------------------------------------------------------------- tsunami
tsunami = escena(
    "Corte del mar desde la zona de subducción hasta la costa, con la ola de un tsunami",
    '<path id="mt" fill="var(--mar2)"/><path id="mf" fill="var(--mar)"/><path id="lin" fill="none" stroke="var(--a)" stroke-width="3"/>'
    '<path id="su" fill="var(--n2)"/><path id="st" fill="var(--n1)"/><path d="M0 222L112 222L250 270H0Z" fill="var(--n3)"/><path d="M112 222L250 270" stroke="var(--n4)" stroke-width="2.5"/>'
    '<g id="casa"><path d="M428 62h20v17h-20z" fill="var(--n3)"/><path d="M424 63l14-13 14 13z" fill="var(--n4)"/></g>'
    '<path id="emp" data-p="1" fill="none" stroke="var(--b)" stroke-width="5" stroke-linecap="round" d="M150 196V150M138 162L150 148L162 162"/>'
    + et(120, 256, "Falla", 150, 235, "0 1") + et(120, 42, "Mar profundo", 120, 130, "0") + et(318, 42, "Plataforma", 338, 118, "0") + et(420, 24, "Costa", 436, 48, "0")
    + et(300, 34, "La ola crece", 384, 66, "3"),
    [dict(b="Vista general", t="El mar visto en corte: a la izquierda, la zona de subducción; a la derecha, la costa. La línea azul es la superficie.", s=dict(u=0)),
     dict(b="1 Sismo", t="La placa de arriba se suelta y levanta el fondo del mar. El agua que está encima sube con él.", s=dict(u=1), d=2),
     dict(b="2 Viaja", t="La ola parte en las dos direcciones. En aguas profundas va tan rápido como un avión, pero casi no se nota.", s=dict(u=1), d=2.6),
     dict(b="3 Frena y crece", t="Al subir el fondo, la ola pierde velocidad y gana altura.", s=dict(u=1), d=4),
     dict(b="4 Inunda", t="El agua entra a tierra. En la costa más cercana puede ocurrir minutos después del sismo.", s=dict(u=1), d=2.6)],
    """
var N=95,X=[0,112,128,230,330,404,480],Y=[222,222,206,200,124,95,66],u=paso===1?p:(paso===0?0:1);
function fondo(x){for(var i=1;i<X.length;i++)if(x<=X[i]){var y=Y[i-1]+(Y[i]-Y[i-1])*(x-X[i-1])/(X[i]-X[i-1]);break}return y-(x>112&&x<230?9*u*Math.sin(Math.PI*(x-112)/118):0)}
function prof(x){return Math.max(20,(fondo(x)-N)/111*4000)}
if(!E.tab){E.tab=[[0,165]];var t=0;for(var x=165;x<396;x+=1){t+=1/Math.sqrt(Math.max(120,prof(x)));E.tab.push([t,x])}}
var T=E.tab,ini=0,fin=0,k;for(k=0;k<T.length;k++){if(T[k][1]<=290)ini=T[k][0]}fin=T[T.length-1][0];
var tt=paso<2?0:paso===2?ini*p:paso===3?ini+(fin-ini)*p:fin,xo=165;for(k=0;k<T.length;k++)if(T[k][0]<=tt)xo=T[k][1];
var h0=prof(170),h=prof(xo),A=paso===0?0:paso===1?7*p:7*Math.pow(h0/h,.25),W=Math.max(9,34*Math.sqrt(h/h0)),inu=paso===4?p:0;
function sup(x){var y=N,g=function(c,a,w){var z=(x-c)/w;return a*Math.exp(-z*z)};if(paso===4)y-=22*p*Math.max(0,Math.min(1,(x-335)/60))+g(396,A*(1-p),W);else y-=g(xo,A,W);if(paso>1)y-=g(165-(xo-165)*1.3,6,34);return y}
var a=[],b=[],c=[],d=[];for(x=0;x<=440;x+=4){var f=fondo(x),y=Math.min(sup(x),f);a.push(x+' '+y.toFixed(1));b.unshift(x+' '+f.toFixed(1));c.unshift((x+34)+' '+(y-16).toFixed(1));d.push(x+' '+f.toFixed(1));}
E.pon('mf','d','M'+a.join('L')+'L'+b.join('L')+'Z');E.pon('mt','d','M'+a.join('L')+'L'+c.join('L')+'Z');
var corte=a.filter(function(q){var z=q.split(' ');return +z[1]<fondo(+z[0])-.2});E.pon('lin','d','M'+corte.join('L'));
E.pon('su','d','M'+d.join('L')+'L440 270L0 270Z');
var e=[];for(x=440;x>=360;x-=4)if(sup(x)>=fondo(x)-.2)e.push(x);var t1=e.map(function(q){return q+' '+fondo(q).toFixed(1)}),t2=e.slice().reverse().map(function(q){return(q+34)+' '+(fondo(q)-16).toFixed(1)});
E.pon('st','d',(e.length>1?'M'+t1.join('L')+'L'+t2.join('L')+'Z':'')+'M440 '+fondo(440)+'L474 '+(fondo(440)-16)+'V270H440Z');
var v=Math.sqrt(9.81*h)*3.6;E.tel(paso===2||paso===3?'Profundidad '+Math.round(h/10)*10+' m · velocidad ≈ '+Math.round(v/10)*10+' km/h (escala ilustrativa)':'');
""", ley=ley(("a", "Superficie del agua"), ("b", "Empuje del fondo")))

# ---------------------------------------------------------------- volcán
volcan = escena(
    "Estratovolcán con un corte que muestra el conducto, y sus amenazas",
    '<path d="M20 250C120 232 178 160 206 92H250C290 166 350 232 460 250V270H20Z" fill="var(--n2)"/><path d="M20 250C120 232 178 160 206 92H222C214 170 190 230 176 270H20Z" fill="var(--n1)"/>'
    '<path d="M206 92C214 100 240 100 250 92C242 86 214 86 206 92Z" fill="var(--n4)"/><path d="M222 97L176 270H292L236 97Z" fill="var(--n3)"/>'
    '<path d="M226 97L222 226C196 232 192 262 204 270H262C274 262 268 232 238 226L234 97Z" fill="var(--n4)"/><path id="mag" fill="var(--b)"/>'
    '<path d="M330 214C350 228 390 238 452 246" fill="none" stroke="var(--n0)" stroke-width="7" stroke-linecap="round"/>'
    '<path data-p="0 2" d="M216 86C196 54 206 22 240 20C282 4 380 12 462 34C430 58 320 60 262 54C250 62 246 76 242 86Z" fill="var(--n2)" opacity=".75"/>'
    + '<g data-p="6"><path id="desl" d="M66 240C100 230 128 210 146 188L164 200C146 222 116 240 84 247Z" fill="var(--b)"/></g>'
    + fj("f1", "M233 262V100", "b", "0 1 2 3", 7, 42, 4, False)
    + fj("f2", "M229 92V34C250 22 330 26 372 40C400 52 412 110 420 224", "a", "2", 16, 60, 3)
    + fj("f2b", "M229 92V34C250 22 290 26 320 34C340 44 348 110 352 206", "a", "2", 12, 55, 3)
    + fj("f3", "M240 92C262 128 276 158 300 184C306 192 312 198 320 204", "b", "3", 12, 20, 5)
    + fj("f4", "M212 88C196 128 168 176 118 212C92 226 66 236 40 244", "b", "4", 20, 170, 5.5) + fj("f4b", "M214 80C192 114 164 160 114 198C92 212 70 226 48 236", "b", "4", 16, 150, 7, False)
    + fj("f5", "M296 176C312 200 330 216 356 226C390 238 420 242 458 246", "c", "5", 16, 90, 4)
    + et(110, 60, "Nube de ceniza", 206, 44, "0") + et(100, 120, "Ladera", 176, 160, "0") + et(330, 120, "Conducto", 231, 160, "0") + et(400, 208, "Valle", 392, 236, "0")
    + et(110, 150, "Magma", 212, 252, "1") + et(330, 90, "Cae ceniza", 409, 90, "2") + et(350, 150, "Lava", 282, 162, "3") + et(70, 150, "Piroclastos", 150, 182, "4") + et(380, 196, "Lahar", 372, 231, "5") + et(84, 170, "Ladera que cede", 112, 218, "6"),
    [dict(b="Vista general", t="Un estratovolcán con la ladera cortada para ver el conducto. Cada amenaza sale por un camino distinto y no llega igual de lejos.", s=dict(m=.2)),
     dict(b="1 Magma", t="El magma sube desde la profundidad, fractura la roca y abre paso a los gases y al calor. Los gases pueden acumularse en zonas bajas y cerradas.", s=dict(m=1)),
     dict(b="2 Ceniza", t="La explosión forma una columna. El viento arrastra la ceniza, que puede caer de decenas a miles de kilómetros más allá.", s=dict(m=1)),
     dict(b="3 Lava", t="La lava baja por la ladera o se apila en domos. Rara vez llega mucho más allá de la base.", s=dict(m=1)),
     dict(b="4 Piroclastos", t="Si la columna o un domo se derrumba, baja una avalancha caliente de roca, gas y ceniza: la corriente de densidad piroclástica.", s=dict(m=.7)),
     dict(b="5 Lahar", t="El material caliente derrite nieve o hielo, o entra a un río, y se vuelve un flujo de lodo que sigue los valles.", s=dict(m=.5)),
     dict(b="6 Deslizamiento", t="La ladera puede colapsar por gravedad, aun cuando el volcán no está en erupción.", s=dict(m=.1), d=2.4)],
    """var y=226-126*Math.max(0,(s.m-.2)/.8);E.pon('mag','d','M'+(s.m>.21?'228 '+y+'H232L236 230':'226 232H236')+'C262 234 266 260 258 270H208C200 260 200 234 224 230Z');
E.pon('desl','transform','translate('+(-38*p*(paso===6))+','+(16*p*(paso===6))+')');E.tel('')""",
    ley=ley(("b", "Material caliente o que cae"), ("a", "Ceniza en el aire"), ("c", "Lodo y agua")))

# ---------------------------------------------------------------- ENSO
enso = escena(
    "Corte del Pacífico ecuatorial entre Asia y Suramérica, en condiciones neutrales, de El Niño y de La Niña",
    '<path d="M40 110H440L470 92H70Z" fill="var(--mar2)"/><rect x="40" y="110" width="400" height="140" fill="var(--mar)"/><path id="cal" fill="var(--b)" opacity=".85"/><path id="cal2" fill="var(--b)" opacity=".55"/>'
    '<path d="M0 100H34L48 250H0Z" fill="var(--n2)"/><path d="M0 100L30 82H60L34 100Z" fill="var(--n1)"/><path d="M480 78H456L436 100L424 250H480Z" fill="var(--n2)"/><path d="M436 100L456 78H480V70H462Z" fill="var(--n1)"/>'
    '<g id="nub"><g fill="var(--n3)"><circle cx="-18" cy="42" r="15"/><circle cx="2" cy="33" r="19"/><circle cx="22" cy="42" r="14"/></g><path d="M-16 60l-6 18M2 60l-6 18M20 60l-6 18" stroke="var(--c)" stroke-width="3" stroke-linecap="round"/></g>'
    + fj("vie", "M410 86H120V20H410Z", "a", "*", 16, 55) + fj("afl", "M412 236C412 190 408 150 400 118", "c", "0 1 2 3 4", 6, 40, 4)
    + '<text x="6" y="266" >Asia y Oceanía</text><text x="474" y="266" text-anchor="end">Suramérica</text>'
    + et(250, 160, "Agua cálida", 120, 128, "0") + et(300, 218, "Agua fría que sube", 404, 180, "0 2") + et(250, 66, "Vientos alisios", 250, 86, "0 1")
    + et(300, 190, "Agua cálida", 310, 126, "3") + et(220, 190, "Agua cálida", 90, 140, "4"),
    [dict(b="Neutral", t="Los vientos alisios soplan hacia el occidente, el agua cálida se acumula cerca de Asia y allí llueve más.", s=dict(k=0)),
     dict(b="1 Viento", t="Cerca de la superficie el aire va de oriente a occidente, sube sobre el agua cálida y regresa por lo alto: es la circulación de Walker.", s=dict(k=0)),
     dict(b="2 Agua fría", t="Como el viento se lleva el agua cálida, frente a Suramérica asciende agua fría y profunda. Es el afloramiento.", s=dict(k=0)),
     dict(b="3 El Niño", t="Los alisios se debilitan. El agua cálida y la lluvia se corren hacia el centro y el oriente, y sube menos agua fría.", s=dict(k=1)),
     dict(b="4 La Niña", t="Los alisios se fortalecen. El agua cálida se recoge en el occidente y sube más agua fría.", s=dict(k=-1))],
    """
var k=s.k,xe=215+(k>0?205:95)*k,yo=178-16*k,x0=42,n=92+(k>0?150:28)*k;
E.pon('cal','d','M'+x0+' 110H'+xe+'C'+(xe-30)+' '+(122+10*k)+' '+(x0+90)+' '+(yo-6)+' '+(x0+7)+' '+yo+'Z');E.pon('cal2','d','M'+x0+' 110H'+xe+'L'+Math.min(462,xe+30)+' 92H72Z');
E.pon('nub','transform','translate('+n+',0)');E.pon('vie','d','M412 86H'+(n+14)+'V16H412Z');E.vel.vie=52*(1-.62*k);E.vel.afl=38*(1-.8*k);
E.tel(['','','','Umbral: Niño-3.4 al menos +0,5 °C','Umbral: Niño-3.4 al menos −0,5 °C'][paso]);
""", ley=ley(("a", "Viento"), ("b", "Agua cálida"), ("c", "Agua fría y lluvia")))

# ---------------------------------------------------------------- huracán
huracan = escena(
    "Corte de un huracán sobre el mar cálido: ojo, pared del ojo, bandas de lluvia y marea de tormenta",
    '<g fill="var(--n2)"><path d="M198 206C192 140 172 70 92 40C140 20 206 24 224 44L230 206Z"/><path d="M282 206C288 140 308 70 388 40C340 20 274 24 256 44L250 206Z"/></g>'
    '<g fill="var(--n1)"><path d="M112 206C116 160 108 116 82 92H132C146 120 150 160 150 206Z"/><path d="M368 206C364 160 372 116 398 92H348C334 120 330 160 330 206Z"/><path d="M34 206C38 176 32 150 18 134H56C66 152 68 180 68 206Z"/></g>'
    '<path id="mt" fill="var(--mar2)"/><path id="ma" fill="var(--mar)"/><path id="ml" fill="none" stroke="var(--c)" stroke-width="3"/><path d="M404 250L446 200H480V270H404Z" fill="var(--n3)"/><path d="M452 183h15v17h-15z" fill="var(--n2)"/><path d="M448 184l11.500-11 11.500 11z" fill="var(--n4)"/>'
    + fj("ev", "M60 214C100 200 170 202 206 196", "b", "0 1", 9, 50, 4) + fj("ev2", "M400 210C370 200 310 202 274 196", "b", "0 1", 9, 50, 4)
    + fj("su", "M206 198C210 140 200 80 212 52", "b", "2", 9, 80, 4) + fj("su2", "M274 198C270 140 280 80 268 52", "b", "2", 9, 80, 4)
    + fj("sa", "M212 44C180 28 130 28 60 42", "a", "3", 9, 60, 4) + fj("sa2", "M268 44C300 28 350 28 420 42", "a", "3", 9, 60, 4) + fj("ojo", "M240 40V180", "a", "3", 6, 28, 4)
    + fj("emp", "M290 200C330 196 380 198 428 196", "a", "4", 10, 110, 4)
    + et(240, 20, "Ojo", 240, 90, "0 3") + et(330, 158, "Pared del ojo", 276, 130, "0 2") + et(62, 78, "Bandas de lluvia", 118, 112, "0") + et(110, 252, "Mar cálido", 110, 224, "0 1") + et(356, 160, "Marea de tormenta", 418, 194, "4"),
    [dict(b="Vista general", t="Un huracán cortado por la mitad. Alrededor de un centro casi en calma, el ojo, gira un anillo de nubes de tormenta.", s=dict(m=0)),
     dict(b="1 Mar cálido", t="El aire cálido y húmedo sobre el mar es su combustible y avanza hacia el centro.", s=dict(m=0)),
     dict(b="2 Pared del ojo", t="Ese aire sube, se enfría y forma nubes de tormenta. En la pared del ojo están las más intensas.", s=dict(m=0)),
     dict(b="3 Ojo", t="Por arriba el aire sale hacia afuera. En el ojo desciende, y por eso allí hay poca nube y poco viento.", s=dict(m=0)),
     dict(b="4 Marea", t="El viento empuja el agua contra la costa y el nivel del mar sube de forma anormal: es la marea de tormenta.", s=dict(m=1))],
    """var x,a=[],c=[];for(x=0;x<=446;x+=6){var y=218-26*s.m*Math.pow(Math.max(0,(x-230)/200),1.6);a.push(x+' '+y.toFixed(1))}
E.pon('ma','d','M'+a.join('L')+'V270H0Z');E.pon('ml','d',s.m>.03?'M'+a.slice(38,72).join('L'):'');E.tel('');""",
    ley=ley(("b", "Aire cálido y húmedo"), ("a", "Aire que sale, baja o empuja"), ("c", "Nivel del mar")))

# ---------------------------------------------------------------- erosión costera
erosion = escena(
    "Costa vista desde arriba con río, represa, espigón y arena que se mueve a lo largo de la playa",
    '<rect width="480" height="270" fill="var(--mar)"/><path id="are" fill="var(--n0)" stroke="var(--n3)" stroke-width="1"/><path id="tie" fill="var(--n2)"/>'
    '<path d="M92 0C88 40 108 70 102 124" stroke="var(--mar2)" stroke-width="18" fill="none"/>'
    '<path data-p="0 1 2 3 4" d="M0 130H480" stroke="var(--n4)" stroke-width="1.500" stroke-dasharray="6 5"/>'
    '<g data-p="3 4"><path d="M296 76h12v128h-12z" fill="var(--n4)"/></g><g data-p="4"><path d="M70 34h46v11h-46z" fill="var(--n4)"/></g>'
    + fj("rio", "M92 4C88 40 108 70 102 138", "b", "0 1 2 3", 8, 40, 4, False) + fj("rio4", "M99 52C104 80 104 100 102 138", "b", "4", 2, 16, 4, False)
    + fj("der", "M104 146H470", "b", "0 2", 16, 50, 4, False) + fj("der3", "M104 148C180 148 240 160 290 166", "b", "3 4", 12, 34, 4, False)
    + fj("ola", "M150 262L196 186", "a", "2 3", 5, 45, 3.4) + fj("ola2", "M230 262L276 186", "a", "2 3", 5, 45, 3.4) + fj("ola3", "M360 262L406 186", "a", "2 3", 5, 45, 3.4)
    + et(180, 50, "Río", 104, 72, "0 1") + et(250, 92, "Playa", 236, 124, "0") + et(330, 220, "Arena en movimiento", 330, 150, "0") + et(110, 226, "Oleaje oblicuo", 168, 232, "2")
    + et(200, 88, "Se acumula", 268, 140, "3") + et(400, 60, "Se pierde", 350, 116, "3 4") + et(190, 32, "Represa", 118, 40, "4"),
    [dict(b="Vista general", t="Una costa vista desde arriba. La playa se mantiene si la arena que llega compensa la que se va. La línea punteada marca su posición inicial.", s=dict(e=0, r=0)),
     dict(b="1 Aporte", t="Los ríos llevan arena hasta la costa.", s=dict(e=0, r=0)),
     dict(b="2 Deriva", t="El oleaje que llega en diagonal mueve la arena a lo largo de la playa. Es la deriva litoral.", s=dict(e=0, r=0)),
     dict(b="3 Espigón", t="Un espigón detiene la arena: de un lado la playa crece y del otro, donde deja de llegar, retrocede.", s=dict(e=1, r=0)),
     dict(b="4 Represa", t="Si además una represa retiene la arena del río, o se extrae del cauce, llega menos y la erosión aumenta.", s=dict(e=1, r=1))],
    """var a=[],b=[];for(var x=0;x<=480;x+=6){var y=130-14*s.r+(x<302?s.e*30*Math.exp(-(302-x)/70):-s.e*30*Math.exp(-(x-302)/95));a.push(x+' '+y.toFixed(1));b.push(x+' '+Math.min(y-8,112).toFixed(1))}
E.pon('are','d','M'+a.join('L')+'V0H0Z');E.pon('tie','d','M'+b.join('L')+'V0H0Z');E.tel('');""",
    ley=ley(("b", "Arena en movimiento"), ("a", "Oleaje")))

# ---------------------------------------------------------------- movimientos en masa
LAD = '<path d="M0 40H52L150 112H200V140H0Z" fill="var(--n2)"/><path d="M0 40L16 28H68L52 40Z" fill="var(--n1)"/><path d="M52 40L68 28L166 100L150 112Z" fill="var(--n3)"/>'
MASAS = [
    ("Caída", '<path d="M0 32H86V112H200V140H0Z" fill="var(--n2)"/><path d="M0 32L14 20H100L86 32Z" fill="var(--n1)"/><path d="M86 32L100 20V100L86 112Z" fill="var(--n3)"/>',
     '<circle class="mv" data-k="caida" cx="104" cy="28" r="10"/>', "Bloques que se desprenden de un escarpe y caen, rebotan o ruedan."),
    ("Volcamiento", '<path d="M0 32H78V112H200V140H0Z" fill="var(--n2)"/><path d="M0 32L14 20H92L78 32Z" fill="var(--n1)"/>',
     '<path class="mv" data-k="volca" d="M80 112V32H102V112Z"/>', "Una masa gira hacia adelante sobre un punto de apoyo."),
    ("Deslizamiento rotacional", LAD + '<path d="M44 40C48 92 92 122 150 112L52 40Z" fill="var(--n0)"/>', '<path class="mv" data-k="rota" d="M44 40C48 92 92 122 150 112L52 40Z"/>', "La masa se mueve sobre una superficie curva y se inclina hacia atrás."),
    ("Deslizamiento traslacional", LAD, '<path class="mv" data-k="tras" d="M56 43L66 30L112 64L102 77Z"/>', "La masa se mueve sobre una superficie casi plana."),
    ("Flujo", LAD, '<path class="mv" data-k="flujo"/>', "Suelo suelto, roca y agua bajan como una mezcla fluida."),
    ("Propagación lateral", '<path d="M0 100H200V140H0Z" fill="var(--n2)"/><path d="M0 92H200V102H0Z" fill="var(--mar2)"/>',
     '<path class="mv" data-k="lat" data-i="0" d="M10 58H56V92H10Z"/><path class="mv" data-k="lat" data-i="1" d="M58 58H104V92H58Z"/><path class="mv" data-k="lat" data-i="2" d="M106 58H146V92H106Z"/>', "El terreno casi plano se extiende y se agrieta cuando el suelo saturado se licúa."),
]
masas = ('<div class="fila" style="margin:0 0 10px"><button type="button" id="mp"></button><label style="display:flex;align-items:center;gap:8px;font-size:.86rem;flex:1;min-width:180px">Avance <input id="mr" type="range" min="0" max="100" value="60" style="flex:1"></label></div><div class="pan mm">'
         + "".join(f'<div class="p"><svg viewBox="0 0 200 140" role="img" aria-label="{n}: {d}">{b}<g fill="var(--b)">{m}</g></svg><b style="margin-top:6px">{n}</b><p>{d}</p></div>' for n, b, m, d in MASAS)
         + """</div><script>(function(){var r=document.getElementById('mr'),b=document.getElementById('mp'),an=false,t0=0,mv=[].slice.call(document.querySelectorAll('.mv'));
function pinta(p){mv.forEach(function(n){var k=n.dataset.k,T='';
if(k==='caida'){var x=p<.6?30*p/.6:30+50*(p-.6)/.4,y=p<.6?74*Math.pow(p/.6,2):74-12*Math.abs(Math.sin((p-.6)/.4*Math.PI*2))*(1.2-p);T='translate('+x+','+y+')'}
if(k==='volca')T='rotate('+(82*p*p)+',102,112)';if(k==='rota')T='rotate('+(-13*p)+',142,2)';if(k==='tras')T='translate('+(46*p)+','+(34*p)+')';
if(k==='flujo'){var a=52+22*p,h=98*p,X=function(q){return q<150?40+(q-52)*.735:112},cab=Math.min(196,86+110*p),s='M'+a+' '+X(a),q;for(q=a;q<=cab;q+=4)s+='L'+q+' '+X(q);for(q=cab;q>=a;q-=4){var z=(q-a)/(cab-a);s+='L'+q+' '+(X(q)-(15-6*p)*Math.sin(Math.PI*Math.pow(z,1.5)))}n.setAttribute('d',s+'Z')}
if(k==='lat')T='translate('+(p*[4,18,34][+n.dataset.i])+','+(p*[3,5,2][+n.dataset.i])+') rotate('+(p*[-3,2,5][+n.dataset.i])+','+[33,81,126][+n.dataset.i]+',92)';
if(T)n.setAttribute('transform',T)})}
function rot(){b.textContent=an?'Pausa':'Reproducir'}r.oninput=function(){an=false;rot();pinta(r.value/100)};
b.onclick=function(){an=!an;t0=performance.now()-(r.value>=100?0:r.value*30);rot();if(an)requestAnimationFrame(paso)};
function paso(t){if(!an)return;var p=Math.max(0,((t-t0)/3000)%1.35);p=Math.min(1,p);r.value=Math.round(p*100);pinta(p);requestAnimationFrame(paso)}rot();pinta(.6)})();</script>""")

# ---------------------------------------------------------------- inundaciones
inundacion = escena(
    "Corte del terreno desde la montaña hasta el mar, con río, llanura, ciudad y costa que se inundan de distinta manera",
    '<path id="tt" fill="var(--n1)"/><path id="tf" fill="var(--n2)"/><path id="rio" fill="var(--mar2)"/><path id="agu" fill="var(--a)" opacity=".85"/>'
    '<g fill="var(--n3)"><path d="M276 134h16v34h-16zM300 118h20v50h-20zM328 140h16v28h-16z"/></g><path d="M268 168H352" stroke="var(--n4)" stroke-width="5"/>'
    '<g fill="var(--n4)"><path d="M222 166h14v11h-14zM219 167l10-9 10 9z"/><path d="M372 164h12v10h-12zM369 165l9-8 9 8z"/></g>'
    '<g id="nm"><g fill="var(--n3)"><circle cx="40" cy="30" r="14"/><circle cx="60" cy="23" r="17"/><circle cx="80" cy="31" r="13"/></g></g>'
    '<g id="nc"><g fill="var(--n3)"><circle cx="292" cy="38" r="14"/><circle cx="312" cy="31" r="17"/><circle cx="332" cy="39" r="13"/></g></g>'
    + "".join(fj(f"ll{k}", f"M{x} 46L{x - 9} {y}", "c", "1 2", 4, 95, 2.6) for k, (x, y) in enumerate([(42, 84), (60, 98), (78, 112)]))
    + "".join(fj(f"lc{k}", f"M{x} 54L{x - 9} {y}", "c", "3", 4, 95, 2.6) for k, (x, y) in enumerate([(296, 128), (316, 108), (340, 134)]))
    + fj("baja", "M20 78C60 104 104 146 150 180", "a", "2", 12, 150, 4) + fj("curso", "M165 194H198", "a", "1", 3, 14, 3, False)
    + fj("esc", "M280 164H350L384 176", "a", "3", 9, 45, 3) + fj("vto", "M474 150H400", "b", "4", 7, 70, 4)
    + et(120, 60, "Montaña", 66, 104, "0") + et(180, 120, "Río", 182, 188, "0") + et(312, 92, "Ciudad", 312, 116, "0") + et(430, 130, "Mar", 440, 198, "0")
    + et(200, 120, "El río se desborda", 214, 174, "1") + et(190, 90, "Creciente súbita", 96, 138, "2") + et(236, 100, "Suelo sellado", 272, 164, "3") + et(410, 120, "Viento y marea", 430, 150, "4"),
    [dict(b="Vista general", t="Un corte del terreno, de la montaña al mar. El agua llega por caminos distintos y con tiempos distintos.", s=dict(r=0, q=0, c=0, m=0)),
     dict(b="1 Lenta", t="El río sube por encima de sus orillas cuando llueve durante mucho tiempo en la cuenca. Cubre la llanura.", s=dict(r=1, q=0, c=0, m=0), d=4),
     dict(b="2 Súbita", t="Mucha lluvia en poco tiempo, por lo general menos de seis horas. El agua baja con fuerza y deja minutos u horas para reaccionar.", s=dict(r=.55, q=1, c=0, m=0), d=2),
     dict(b="3 Urbana", t="Techos y pavimentos no dejan que el agua entre al suelo. Escurre enseguida y se acumula en las calles.", s=dict(r=.1, q=0, c=1, m=0), d=2.5),
     dict(b="4 Costera", t="La marea más alta de lo normal entra a tierra. El viento que sopla desde el mar y la lluvia la empeoran.", s=dict(r=.1, q=0, c=0, m=1), d=3)],
    """
var X=[0,40,150,162,200,212,262,268,352,362,392,412,480],Y=[66,92,176,198,198,176,176,168,168,172,178,212,232];
function T(x){for(var i=1;i<X.length;i++)if(x<=X[i])return Y[i-1]+(Y[i]-Y[i-1])*(x-X[i-1])/(X[i]-X[i-1]);return 232}
var a=[],b=[],x;for(x=0;x<=480;x+=2){a.push(x+' '+T(x).toFixed(1));b.unshift((x+14)+' '+(T(x)-9).toFixed(1))}
E.pon('tf','d','M'+a.join('L')+'V270H0Z');E.pon('tt','d','M'+a.join('L')+'L'+b.join('L')+'Z');
function lam(x0,x1,n){var u=[],v=[];for(var x=x0;x<=x1;x+=2){var t=T(x),y=Math.min(typeof n==='function'?n(x,t):n,t);u.push(x+' '+y.toFixed(1));v.unshift(x+' '+t.toFixed(1))}return 'M'+u.join('L')+'L'+v.join('L')+'Z'}
var nr=186-21*s.r,nm=192-21*s.m;
E.pon('rio','d',lam(150,212,186)+lam(392,480,192));
E.pon('agu','d',(s.r>.02?lam(140,266,nr):'')+(s.q>.02?lam(10,160,function(x,t){return t-6*s.q}):'')+(s.c>.02?lam(268,352,168-11*s.c):'')+(s.m>.02?lam(352,480,nm):''));E.tel('');
""", ley=ley(("a", "Agua que inunda"), ("c", "Lluvia"), ("b", "Viento")))

# ---------------------------------------------------------------- incendio forestal
incendio = escena(
    "Ladera con árboles donde avanza un incendio, más o menos rápido según el combustible, el viento y la pendiente",
    '<path id="ter" fill="var(--n2)"/><path id="cara" fill="var(--n1)"/><g id="arb"></g><g id="lla" fill="var(--b)"></g>'
    + fj("vi1", "M20 40H200", "a", "2 4", 7, 120, 3.6) + fj("vi2", "M60 66H260", "a", "2 4", 7, 120, 3.6)
    + '<path id="fle" data-p="3 4" fill="none" stroke="var(--c)" stroke-width="3" stroke-linecap="round"/>'
    + et(120, 90, "Frente del fuego", 74, 160, "0") + et(330, 90, "Combustible", 330, 160, "0") + et(300, 40, "Viento", 262, 62, "2") + et(150, 100, "Ladera arriba", 196, 172, "3"),
    [dict(b="Punto de partida", t="Vegetación húmeda, terreno plano y sin viento. El fuego avanza poco, porque primero tiene que evaporar el agua.", s=dict(h=.35, w=0, a=0), d=4),
     dict(b="1 Combustible", t="Con baja humedad en el aire la vegetación se seca: prende con más facilidad y arde más rápido.", s=dict(h=1, w=0, a=0), d=4),
     dict(b="2 Viento", t="El viento trae oxígeno e inclina la llama hacia la vegetación que aún no arde.", s=dict(h=1, w=1, a=0), d=4),
     dict(b="3 Pendiente", t="El fuego suele subir más rápido de lo que baja o de lo que avanza en terreno plano.", s=dict(h=1, w=0, a=1), d=4),
     dict(b="4 Los tres", t="Combustible seco, viento y ladera juntos: de los cinco casos, el de avance más rápido.", s=dict(h=1, w=1, a=1), d=4)],
    """
var NS='http://www.w3.org/2000/svg',N=17,i,g=document.getElementById('arb'),l=document.getElementById('lla');
if(!g.childNodes.length)for(i=0;i<N;i++){g.appendChild(document.createElementNS(NS,'path'));l.appendChild(document.createElementNS(NS,'path'))}
function Y(x){return 206-s.a*105*Math.pow(Math.max(0,(x-30)/450),1.15)}
var a=[],b=[],x;for(x=0;x<=480;x+=8){a.push(x+' '+Y(x).toFixed(1));b.unshift((x+16)+' '+(Y(x)-10).toFixed(1))}
E.pon('ter','d','M'+a.join('L')+'V270H0Z');E.pon('cara','d','M'+a.join('L')+'L'+b.join('L')+'Z');
var v=s.h*(1+.9*s.w+.9*s.a),fr=48+p*125*v,inc=7*s.w+5*s.a;
for(i=0;i<N;i++){x=24+i*27;var y=Y(x)-3,h=30+(i*7%5)*3,q=x<fr-34,ar=!q&&x<fr;
var n=g.childNodes[i];n.setAttribute('d',q?'M'+(x-1.5)+' '+y+'v'+(-h*.6)+'h3v'+h*.6+'z':'M'+(x-1.5)+' '+y+'v-9h3v9zM'+(x-9)+' '+(y-8)+'L'+x+' '+(y-h)+'L'+(x+9)+' '+(y-8)+'Z');
n.setAttribute('fill',q?'var(--n4)':'var(--n3)');
var f=l.childNodes[i],H=(18+20*s.h)*(1+.12*Math.sin(p*60+i*2));f.setAttribute('d',ar?'M'+(x-10)+' '+y+'C'+(x-12)+' '+(y-H*.5)+' '+(x-2+inc)+' '+(y-H*.6)+' '+(x+inc*2)+' '+(y-H)+'C'+(x+6+inc)+' '+(y-H*.5)+' '+(x+13)+' '+(y-H*.35)+' '+(x+10)+' '+y+'Z':'')}
if(s.a>.05)E.pon('fle','d','M150 '+(Y(150)+24)+'L250 '+(Y(250)+24)+'M238 '+(Y(238)+18)+'L250 '+(Y(250)+24)+'L240 '+(Y(240)+33));
E.tel('Avance: '+(v<.6?'lento':v<1.3?'más rápido':v<2.3?'rápido':'muy rápido')+' (escala ilustrativa)');
""", ley=ley(("b", "Fuego"), ("a", "Viento"), ("c", "Pendiente")))

# ---------------------------------------------------------------- olas de calor en la ciudad
ARBOL = lambda x, y: f'<path d="M{x - 2} {y}v-14h4v14z" fill="var(--n4)"/><circle cx="{x}" cy="{y - 24}" r="13" fill="var(--c)" opacity=".75"/>'
calor = escena(
    "Ciudad y campo vecinos durante el día y la noche de una ola de calor",
    '<rect id="cie" width="480" height="270" fill="var(--n4)" opacity="0"/><g id="sol"><circle cx="240" cy="38" r="17" fill="var(--b)"/></g><path id="lun" d="M246 22a18 18 0 1 0 12 30a15 15 0 0 1-12-30z" fill="var(--n2)"/>'
    '<path d="M0 220H480V270H0Z" fill="var(--n2)"/><path d="M0 220L14 210H480V220Z" fill="var(--n1)"/><path d="M232 220V270" stroke="var(--fondo)" stroke-width="2"/>'
    + "".join(ARBOL(x, 218) for x in (30, 66, 104, 140, 178))
    + '<g stroke="var(--b)" id="edi"><path d="M250 126h36v92h-36z" fill="var(--n3)"/><path d="M300 98h40v120h-40z" fill="var(--n3)"/><path d="M356 138h34v80h-34z" fill="var(--n3)"/><path d="M404 110h40v108h-40z" fill="var(--n3)"/></g>'
    '<path id="pav" d="M236 219H480" stroke="var(--b)" stroke-width="6"/><g id="ver">' + ARBOL(293, 218) + ARBOL(348, 218) + ARBOL(397, 218) + ARBOL(456, 218) + "</g>"
    + fj("r1", "M224 54L120 178", "b", "0 1", 6, 80, 3.4) + fj("r2", "M256 54L318 94", "b", "0 1 3", 4, 80, 3.4) + fj("r3", "M262 46L420 106", "b", "0 1 3", 6, 80, 3.4)
    + fj("e1", "M66 184C60 164 72 148 64 124", "a", "1", 4, 26, 3.4) + fj("e2", "M140 184C134 164 146 148 138 124", "a", "1", 4, 26, 3.4)
    + "".join(fj(f"n{k}", f"M{x} {y}c-7 -14 7 -26 0 -44", "b", "2", 3, 20, 3.4) for k, (x, y) in enumerate([(268, 122), (320, 94), (373, 134), (424, 106), (294, 212), (348, 212)]))
    + fj("e3", "M293 182C288 166 299 154 293 136", "a", "3", 3, 26, 3.4) + fj("e4", "M456 182C451 166 462 154 456 136", "a", "3", 3, 26, 3.4)
    + et(60, 256, "Campo", 60, 224, "0 1 2") + et(420, 256, "Ciudad", 420, 224, "0 1 2 3") + et(110, 90, "Agua que se evapora", 66, 128, "1") + et(150, 110, "Calor guardado", 248, 160, "2") + et(120, 96, "Sombra y vegetación", 284, 188, "3"),
    [dict(b="Vista general", t="Una ola de calor es una sucesión de días y noches inusualmente calientes. La misma ola no se siente igual en el campo que en la ciudad.", s=dict(n=0, q=.35, v=0)),
     dict(b="1 De día", t="Pavimentos y techos absorben el calor del sol. En el campo, las plantas dan sombra y enfrían al evaporar agua.", s=dict(n=0, q=1, v=0)),
     dict(b="2 De noche", t="La ciudad libera despacio el calor que guardó. Si las noches tampoco refrescan, el estrés sobre el cuerpo se acumula y aumenta el riesgo.", s=dict(n=1, q=.8, v=0)),
     dict(b="3 Más verde", t="Con árboles y sombra, las superficies de la ciudad se calientan menos.", s=dict(n=0, q=.4, v=1))],
    """E.pon('cie','opacity',.55*s.n);E.pon('sol','opacity',1-s.n);E.pon('lun','opacity',s.n);E.pon('ver','opacity',s.v);E.pon('edi','stroke-width',(5*s.q).toFixed(2));E.pon('pav','opacity',s.q);
E.tel(['','Ciudad: +0,6 a 3,9 °C (estudios en EE. UU.)','Ciudad: +1,1 a 2,8 °C (estudios en EE. UU.)',''][paso]);""",
    ley=ley(("b", "Calor"), ("a", "Agua que se evapora"), ("c", "Vegetación")))
