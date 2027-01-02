"""Ejemplo ilustrativo del artículo «Fundraising»: puntaje de donantes, embudo ponderado y costos indirectos."""
import csv
from pathlib import Path
P = dict(alineacion=.30, elegibilidad=.25, relacion=.20, monto_plazo=.15, cumplimiento=.10)
BRECHA = 1_000_000
F = list(csv.DictReader(open(Path(__file__).with_name('ejemplo-embudo.csv'), encoding='utf-8')))
tot = pon = 0
for f in F:
    m, p = float(f['monto_usd']), float(f['probabilidad']); tot += m; pon += m * p
    print(f"{f['oportunidad']}: puntaje {sum(P[k]*float(f[k]) for k in P):.2f} | {m:,.0f} x {p:.0%} = {m*p:,.0f}")
print(f"Nominal {tot:,.0f} ({tot/BRECHA:.0%}) | ponderado {pon:,.0f} ({pon/BRECHA:.1%}) | falta {BRECHA-pon:,.0f}")
d = 500_000 / 1.07
print(f"Convenio de 500 000 con 7 %: directos {d:,.0f}, indirectos {500_000-d:,.0f}; con costo real de 15 %: {d*.15:,.0f}; sin cubrir {d*.15-(500_000-d):,.0f}")
