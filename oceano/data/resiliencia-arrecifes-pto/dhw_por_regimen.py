"""DHW máximo anual por régimen térmico (cálculo propio del artículo).
Une maxDHW_1982_2026.csv (cuaderno-resiliencia-arrecifes-etp) con el régimen térmico que Romero-Torres et al. (2020)
asignan a cada sitio (Coral_Cover_ETP.csv y RoC_DHW.csv, anampc/ETP_reef_resilience V1.4).
Los sitios que caen en el mismo píxel de OISST (0,25°) se cuentan una sola vez."""
from pathlib import Path
import pandas as pd
AQUI = Path(__file__).resolve().parent
CUAD = AQUI.parents[3] / "cuadernos-ejecutables/cuaderno-resiliencia-arrecifes-etp/data"
U = "https://raw.githubusercontent.com/anampc/ETP_reef_resilience/V1.4/Data/"
r = pd.concat([pd.read_csv(U + f, encoding="latin-1")[["Site", "Thermal_regime"]] for f in ("Coral_Cover_ETP.csv", "RoC_DHW.csv")])
# El repositorio escribe los regímenes de dos formas y llama «Culebra_Bay» a Bahia_Culebra (mismas coordenadas)
r["Thermal_regime"] = r.Thermal_regime.replace({"Thermally stable": "Thermally_Stable", "Tropical upwelling": "Upwelling", "Equatorial upwelling": "Galapagos_Islands"})
r["Site"] = r.Site.str.strip().replace({"Culebra_Bay": "Bahia_Culebra"})
r = r[r.Site != "Cacaluta_Island"].drop_duplicates()   # homónimo en dos regiones; no está en la serie de DHW
assert not r.Site.duplicated().any()
s = pd.read_csv(CUAD / "sitios_coordenadas.csv").merge(r, on="Site", how="left")
assert s.Thermal_regime.notna().all()
s["px"] = ((s.lat // .25).astype(int)).astype(str) + "_" + ((s.lon // .25).astype(int)).astype(str)
d = pd.read_csv(CUAD / "maxDHW_1982_2026.csv").query("Year >= 1982").merge(s.dropna(subset=["Thermal_regime"]), on="Site")
d = d.drop_duplicates(["px", "Year"])
assert (d.groupby("px").Thermal_regime.nunique() == 1).all()
d["periodo"] = d.Year.map(lambda y: "1982-2014" if y <= 2014 else "2015-2026")
nombres = {"Thermally_Stable": "Térmicamente estable", "Upwelling": "Afloramiento tropical", "Galapagos_Islands": "Afloramiento ecuatorial (Galápagos)", "Seasonal": "Estacional"}
filas = []
for reg, g in d.groupby("Thermal_regime"):
    f = {"regimen": nombres[reg], "pixeles": g.px.nunique()}
    for p, h in g.groupby("periodo"):
        f |= {f"pixel_anio_{p}": len(h), f"pct_ge4_{p}": round(100 * (h.maxDHW >= 4).mean(), 1), f"pct_ge8_{p}": round(100 * (h.maxDHW >= 8).mean(), 1), f"max_{p}": round(h.maxDHW.max(), 1)}
    for e, (a, b) in {"1982-83": (1982, 1983), "1997-98": (1997, 1998), "2015-16": (2015, 2016), "2023-24": (2023, 2024)}.items():
        f[f"mediana_{e}"] = round(g[g.Year.between(a, b)].groupby("px").maxDHW.max().median(), 1)
    f["sitios"] = "; ".join(sorted(g.Site.unique())); filas.append(f)
t = pd.DataFrame(filas); t.to_csv(AQUI / "dhw_por_regimen.csv", index=False)
print(t.drop(columns="sitios").T.to_string()); print(t[["regimen", "sitios"]].to_string())
# Repetición del estrés severo por píxel: años con DHW >= 8 en periodos de 12 años
rep = []
for p, (a, b) in {"1982-1993": (1982, 1993), "1994-2005": (1994, 2005), "2003-2014": (2003, 2014), "2015-2026": (2015, 2026)}.items():
    n = d[d.Year.between(a, b)].assign(s=lambda x: x.maxDHW >= 8).groupby("px").s.sum()
    rep.append({"periodo": p, "pixeles": len(n), "con_1_o_mas": int((n >= 1).sum()), "con_2_o_mas": int((n >= 2).sum())})
pd.DataFrame(rep).to_csv(AQUI / "repeticion_dhw8.csv", index=False); print(rep)
print(d[d.Site.isin(["La_Entrega", "Leptoseris_reef", "Saboga_Island"]) & d.Year.between(2015, 2026)].pivot(index="Year", columns="Site", values="maxDHW").round(1).to_string())
