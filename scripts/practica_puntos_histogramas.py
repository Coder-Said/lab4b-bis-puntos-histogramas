# practica_puntos_histogramas.py — Práctica guiada 4b-bis (Python)
# Ejecuta desde la raíz del repositorio:
#   python scripts/practica_puntos_histogramas.py
#
# Requiere: pandas, numpy, matplotlib.
#
# Reglas del buen gráfico aplicadas:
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


def estilizar_eje(ax):
    """Aplica un estilo limpio y consistente a los ejes."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.25, linestyle="-", linewidth=0.6)
    ax.set_axisbelow(True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # 1. Carga de datos y verificación de estructura y faltantes
    # ------------------------------------------------------------------
    ventas = pd.read_csv("data/ventas_express.csv")

    print("=== VERIFICACIÓN DE DATOS ===")
    print("Forma (filas, columnas):", ventas.shape)
    print("\nTipos de datos:")
    print(ventas.dtypes)
    print("\nValores faltantes por columna:")
    print(ventas.isna().sum())
    print("\nConteo por tienda:")
    print(ventas["tienda"].value_counts())
    print("\nConteo por tipo de día:")
    print(ventas["tipo_dia"].value_counts())
    print("\nPrimeras filas:")
    print(ventas.head())

    assert len(ventas) == 120, "Se esperaban 120 registros."
    assert int(ventas.isna().sum().sum()) == 0, "No debe haber valores faltantes."
    assert (ventas["tienda"].value_counts() == 30).all(), "Debe haber 30 días por tienda."
    assert ventas["tipo_dia"].value_counts().to_dict() == {
        "Laborable": 80,
        "Fin de semana": 40,
    }, "Se esperaban 80 laborables y 40 fines de semana."

    # ------------------------------------------------------------------
    # 2. Tablas resumen por tienda, por tipo de día y global
    # ------------------------------------------------------------------
    metricas = ["count", "mean", "median", "std", "min", "max"]

    resumen_tienda = (
        ventas.groupby("tienda")["ventas"]
        .agg(metricas)
        .sort_values("median", ascending=False)
        .round(1)
    )

    resumen_tipo = (
        ventas.groupby("tipo_dia")["ventas"]
        .agg(metricas)
        .reindex(["Laborable", "Fin de semana"])
        .round(1)
    )

    resumen_global = pd.Series(
        {
            "count": len(ventas),
            "mean": ventas["ventas"].mean(),
            "median": ventas["ventas"].median(),
            "std": ventas["ventas"].std(ddof=1),
            "min": ventas["ventas"].min(),
            "max": ventas["ventas"].max(),
        }
    ).round(1)

    print("\n=== RESUMEN POR TIENDA (ordenado por mediana) ===")
    print(resumen_tienda)
    print("\n=== RESUMEN POR TIPO DE DÍA ===")
    print(resumen_tipo)
    print("\n=== RESUMEN GLOBAL ===")
    print(resumen_global)

    # ------------------------------------------------------------------
    # 3. Gráfico de puntos por tienda (con jitter reproducible y mediana)
    # ------------------------------------------------------------------
    orden = list(resumen_tienda.index)
    posicion = {tienda: i for i, tienda in enumerate(orden)}
    x = ventas["tienda"].map(posicion).to_numpy(dtype=float)

    rng = np.random.default_rng(7)
    jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.scatter(
        x + jitter,
        ventas["ventas"],
        s=32,
        color=AZUL,
        alpha=0.65,
        edgecolor="white",
        linewidth=0.4,
    )
    for i, tienda in enumerate(orden):
        med = resumen_tienda.loc[tienda, "median"]
        ax.hlines(med, i - 0.25, i + 0.25, color=ORO, linewidth=2.4, zorder=4)

    leyenda_mediana = [
        Line2D([0], [0], color=ORO, linewidth=2.4, label="Mediana por tienda"),
        Line2D(
            [0],
            [0],
            marker="o",
            color="w",
            markerfacecolor=AZUL,
            markersize=6.5,
            alpha=0.75,
            label="Venta diaria (1 día)",
        ),
    ]
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda — piloto Express (30 días)")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.legend(handles=leyenda_mediana, frameon=False, loc="upper right")
    estilizar_eje(ax)
    guardar(fig, "puntos_ventas_tienda")

    # ------------------------------------------------------------------
    # 4. Los mismos puntos, coloreados por tipo de día
    # ------------------------------------------------------------------
    colores_tipo = [("Laborable", AZUL), ("Fin de semana", ORO)]

    fig, ax = plt.subplots(figsize=(7, 4.2))
    for tipo, color in colores_tipo:
        mask = ventas["tipo_dia"] == tipo
        ax.scatter(
            x[mask] + jitter[mask],
            ventas.loc[mask, "ventas"],
            s=32,
            color=color,
            alpha=0.70,
            edgecolor="white",
            linewidth=0.4,
            label=tipo,
        )

    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda y tipo de día")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.legend(title="Tipo de día", frameon=False, loc="upper right")
    estilizar_eje(ax)
    guardar(fig, "puntos_ventas_tipo_dia")

    # ------------------------------------------------------------------
    # 5. Histogramas de 10 y 40 intervalos con los mismos límites
    # ------------------------------------------------------------------
    valores = ventas["ventas"]
    limites = (float(valores.min()), float(valores.max()))
    media, mediana = valores.mean(), valores.median()

    for b in (10, 40):
        fig, ax = plt.subplots(figsize=(7, 4.2))
        ax.hist(valores, bins=b, range=limites, color=AZUL, edgecolor="white")
        ax.set_title(f"Distribución de ventas diarias con {b} intervalos")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_ylabel("Días")
        ax.set_xlim(0, 4000)
        estilizar_eje(ax)
        guardar(fig, f"hist_bins{b}")

    # ------------------------------------------------------------------
    # 6. Histograma elegido (20 intervalos) con media y mediana
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.hist(valores, bins=20, range=limites, color=AZUL, edgecolor="white")
    ax.axvline(media, color=ORO, linestyle="-", linewidth=1.8, label=f"Media: {media:,.1f} USD")
    ax.axvline(
        mediana,
        color=ORO,
        linestyle="--",
        linewidth=1.8,
        label=f"Mediana: {mediana:,.1f} USD",
    )
    ax.set_title("Distribución de ventas diarias (20 intervalos)")
    ax.set_xlabel("Ventas diarias (USD)")
    ax.set_ylabel("Días")
    ax.set_xlim(0, 4000)
    ax.legend(frameon=False, loc="upper right")
    estilizar_eje(ax)
    guardar(fig, "hist_bins20")

    # ------------------------------------------------------------------
    # 7. Histograma por tipo de día (dos paneles, mismos bins y escala)
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, sharex=True, sharey=True, figsize=(9.2, 4.0))

    for ax, (tipo, color) in zip(axes, colores_tipo):
        datos_tipo = ventas.loc[ventas["tipo_dia"] == tipo, "ventas"]
        mediana_tipo = datos_tipo.median()

        ax.hist(datos_tipo, bins=20, range=limites, color=color, edgecolor="white")
        ax.axvline(
            mediana_tipo,
            color="black",
            linestyle="--",
            linewidth=1.5,
            label=f"Mediana: {mediana_tipo:,.1f} USD",
        )
        ax.set_title(tipo)
        ax.set_xlabel("Ventas diarias (USD)")
        ax.set_xlim(0, 4000)
        ax.set_ylim(0, 30)
        loc_leyenda = "upper right" if tipo == "Laborable" else "upper left"
        ax.legend(frameon=False, loc=loc_leyenda)
        estilizar_eje(ax)

    axes[0].set_ylabel("Días")
    fig.suptitle("Distribución de ventas diarias por tipo de día (20 intervalos)", y=1.02)
    guardar(fig, "hist_por_tipo_dia")

    # ------------------------------------------------------------------
    # 8. Verificación final: conteos por bin, extremos y archivos
    # ------------------------------------------------------------------
    print("\n=== CONTEOS POR BIN (rango 320–3,781 USD) ===")
    for b in (10, 20, 40):
        conteos, _ = np.histogram(valores, bins=b, range=limites)
        print(f"{b:2d} bins: {conteos.tolist()} (ceros={int((conteos == 0).sum())}, máx={int(conteos.max())})")

    cols_extremos = ["fecha", "dia_semana", "tienda", "tipo_dia", "ventas", "clientes"]
    print("\n=== 3 VALORES MÁS BAJOS ===")
    print(ventas.nsmallest(3, "ventas")[cols_extremos].to_string(index=False))

    print("\n=== 3 VALORES MÁS ALTOS ===")
    print(ventas.nlargest(3, "ventas")[cols_extremos].to_string(index=False))

    print("\n=== LABORABLE MÁS ALTO ===")
    laborables = ventas[ventas["tipo_dia"] == "Laborable"]
    print(laborables.nlargest(3, "ventas")[cols_extremos].to_string(index=False))

    archivos = sorted(p.name for p in SALIDA.glob("*.png"))
    print("\n=== VERIFICACIÓN DE GRÁFICOS EN figuras/ ===")
    print(f"Total de gráficos PNG: {len(archivos)}")
    for nombre in archivos:
        print(f"  - {nombre}")

    assert len(archivos) == 6, f"Se esperaban 6 gráficos PNG, se encontraron {len(archivos)}."
    print(f"\nListo: revisa los 6 gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
