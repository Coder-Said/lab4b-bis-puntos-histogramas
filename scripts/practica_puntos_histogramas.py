# practica_puntos_histogramas.py — Práctica guiada 4b-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_puntos_histogramas.py
#
# Requiere: pandas, numpy, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_express.csv en `ventas`
    #         Imprime shape, dtypes y las primeras filas.
    #         Pista: pd.read_csv("data/ventas_express.csv")
    # ------------------------------------------------------------------
ventas = pd.read_csv("data/ventas_express.csv")

print("=======FORMA Y TIPOS=========")
print(ventas.shape)
print(ventas.dtypes)
print("=======PRIMERAS FILAS========")
print(ventas.head())
    # ------------------------------------------------------------------
    # TODO 2: tablas resumen por tienda y por tipo_dia
    #         Columnas: count, mean, median, std, min, max.
    #         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
    #         Pista: ventas.groupby("tienda")["ventas"].agg([...])
    # ------------------------------------------------------------------
resumen_tienda = ( ventas.groupby("tienda")["ventas"]
                  .agg(["count","mean","median","min","max"])
                  .sort_values("median",ascending=False)
                  .round(1)
                  )

resumen_tipo = ( ventas.groupby("tipo_dia")["ventas"]
                .agg(["count","mean","median","min","max"])
                .sort_values("median",ascending=False)
                .round(1)
                )

print("== Resumenes por tienda=======")
print(resumen_tienda)
print("==== Resumen por tipo de día ========")
print(resumen_tipo)
print("==== Global =====")
print(ventas["ventas"].describe().round(1))
    # ------------------------------------------------------------------
    # TODO 3: gráfico de puntos por tienda
    #         - Ordena las tiendas por mediana descendente.
    #         - Un punto por observación: ax.scatter(x + jitter, ventas)
    #         - Jitter reproducible: rng = np.random.default_rng(7)
    #           jitter = rng.uniform(-0.16, 0.16, size=len(ventas))
    #         - Marca la mediana de cada tienda con un segmento dorado (ax.hlines).
    #         - Título, xlabel "Tienda", ylabel "Ventas diarias (USD)", ylim (0, 4000).
    #         - Leyenda con la mediana; guardar "puntos_ventas_tienda".
    # ------------------------------------------------------------------
orden = list(resumen_tienda.index)
posicion = { tienda: i for i, tienda in enumerate(orden)}
print(posicion)
x = ventas["tienda"].map(posicion).to_numpy(dtype=float)
#jitter reproducible
rng = np.random.default_rng(7)
jitter = rng.uniform(-0.16,0.16,size=len(ventas))

# Grafico de puntos (scatter plot)
# Puntos por tienda

fig, ax = plt.subplots(figsize=(7,4))
ax.scatter(x + jitter, ventas["ventas"], s=30, color="#4582D9",
           alpha=0.65, edgecolor="white", linewidth=0.4)
ax.set_xticks(range(len(orden)))
ax.set_xticklabels(orden)
ax.set_ylim(0,4000)
ax.set_title("Ventas diarias por tienda - piloto expres (30 días)")
ax.set_xlabel("Tienda")
ax.set_ylabel("Ventas diarias (USD)")
    # ------------------------------------------------------------------
    # TODO 4: los mismos puntos, coloreados por tipo_dia
    #         - Un color por tipo de día (AZUL laborable, ORO fin de semana).
    #         - Leyenda con el título "Tipo de día"; mismo orden de tiendas y mismo jitter.
    #         - Guardar "puntos_ventas_tipo_dia".
    # ------------------------------------------------------------------
#Los mismos puntos coloreados por tipo de día (2 grupos)
colores = ventas["tipo_dia"].map({"Laborable":"#6771C7","Fin de semana":"#3DFE2F"})
fig, ax = plt.subplots(figsize=(7,4))
ax.scatter(x+jitter, ventas["ventas"], s=30, c=colores, alpha=0.65, edgecolor="white",
           linewidth=0.4)
ax.set_xticks(range(len(orden)))
ax.set_xticklabels(orden)
ax.set_ylim(0,4000)
ax.set_title("Ventas diarias por tienda y tipo de dia")
ax.set_xlabel("Tienda")
ax.set_ylabel("Ventas diarias (USD)")
    # ------------------------------------------------------------------
    # TODO 5: histogramas de 10 y 40 intervalos
    #         - Mismos límites en los dos: range=(ventas.min(), ventas.max()).
    #         - Título, xlabel "Ventas diarias (USD)", ylabel "Días", xlim (0, 4000).
    #         - Guardar "hist_bins10" y "hist_bins40".
    # ------------------------------------------------------------------
# Histogramas
valores = ventas["ventas"]
limites = (valores.min(),valores.max()) # tupla
media, mediana = valores.mean(), valores.median()
for bins in (8,10,20,40):
  fig, ax = plt.subplots(figsize=(7,4))
  ax.hist(valores, bins=bins, range=limites, color="#6771C7", edgecolor="white")
  ax.axvline(media,color="#872116", linewidth=1.8, label=f"Media: {media:,.0f} USD")
  ax.axvline(mediana,color="#C4DE5B", linewidth=1.8, label=f"Mediana {mediana:,.0f} USD",linestyle="--")
  ax.set_title(f"Distribucion de ventas diarias con {bins} intervalos")
  ax.set_xlabel("Ventas diarias en USD")
  ax.set_ylabel("Dias")
  ax.set_xlim(0,4000)
  ax.legend()

    # ------------------------------------------------------------------
    # TODO 6: histograma elegido (20 intervalos) con media y mediana
    #         - ax.axvline para la media (línea sólida) y la mediana (discontinua).
    #         - Leyenda con los valores redondeados.
    #         - Guardar "hist_bins20".
    # ------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(ventas["ventas"], bins=20, range=limites, color="#6771C7", edgecolor="white")
ax.axvline(media, color="#872116", linestyle="-", linewidth=1.8, label=f"Media: {media:.0f}")
ax.axvline(mediana, color="#C4DE5B", linestyle="--", linewidth=1.8, label=f"Mediana: {mediana:.0f}")
ax.legend()
ax.set_title("Ventas (20 bins)")
fig.savefig("figuras/hist_bins20.png")
plt.show()
    # ------------------------------------------------------------------
    # TODO 7: histograma por tipo de día (dos paneles)
    #         - fig, axes = plt.subplots(1, 2, sharex=True, sharey=True)
    #         - Mismos bins (20) y el mismo range en los dos paneles.
    #         - Una línea vertical con la mediana de cada grupo.
    #         - Guardar "hist_por_tipo_dia".
    # ------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, sharex=True, sharey=True, figsize=(10, 4))
tipos_dia = ventas["tipo_dia"].unique()

for ax, tipo in zip(axes, tipos_dia):
    datos_tipo = ventas[ventas["tipo_dia"] == tipo]["ventas"]
    mediana_tipo = datos_tipo.median()
    
    ax.hist(datos_tipo, bins=20, range=limites, color="#4582D9", edgecolor="white")
    ax.axvline(mediana_tipo, color="black", linestyle="--", linewidth=1.5, label=f"Mediana: {mediana_tipo:.0f}")
    ax.set_title(tipo)
    ax.legend()
    
fig.savefig("figuras/hist_por_tipo_dia.png")
plt.show()
    # ------------------------------------------------------------------
    # TODO 8: verificación final
    #         - Imprime los conteos por bin para 10, 20 y 40
    #           (np.histogram con el mismo range).
    #         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
    #         - Confirma que hay 6 gráficos en figuras/.
    # ------------------------------------------------------------------
print("=== Conteos por bin ===")
for b in [10, 20, 40]:
    conteos, _ = np.histogram(ventas["ventas"], bins=b, range=limites)
    print(f"{b} bins: {conteos}")

print("\n=== 3 Valores Más Bajos ===")
print(ventas.nsmallest(3, "ventas")[["fecha", "ventas"]])

print("\n=== 3 Valores Más Altos ===")
print(ventas.nlargest(3, "ventas")[["fecha", "ventas"]])

print("\n=== Verificación de gráficos en figuras/ ===")
archivos = os.listdir("figuras")
print(f"Total de archivos: {len(archivos)}")
print(archivos)
    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
