# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_barras_pastel.py
#
# Requiere: pandas, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

from pathlib import Path

import matplotlib

#matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter
from pandas.core.algorithms import value_counts_internal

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
    # TODO 1: carga data/ventas_diarias.csv en `ventas`
    #         Pista: pd.read_csv("data/ventas_diarias.csv")
    # ------------------------------------------------------------------
    Ventas = pd.read_csv("data/ventas_diarias.csv")
    # ------------------------------------------------------------------
    # TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
    #         Pista: value_counts() y value_counts(normalize=True)
    #         Verifica que las absolutas suman 280 y las relativas 1.0.
    # ------------------------------------------------------------------
    frecuencia_absoluta = Ventas[["region", "sucursal"]].value_counts().sort_index()
    frecuencia_relativa = Ventas[["region", "sucursal"]].value_counts(normalize=True).sort_index()
    # ------------------------------------------------------------------
    # TODO 3: barras de días por región
    #         - `plot(kind="bar")`
    #         - título, xlabel "Región", ylabel "Días registrados"
    #         - escala desde cero (set_ylim(0, 200))
    #         - guardar con guardar(fig, "barras_dias_region")
    # ------------------------------------------------------------------
    plt.figure(figsize=(6,5))
    Ventas["region"].value_counts().plot(kind="bar", rot=0, color=["#4E79A7", "#F28E2B"])
    plt.title("Días registrados por región",fontweight="bold")
    plt.xlabel("Región",fontweight="bold")
    plt.ylabel("Días registrados",fontweight="bold")
    plt.ylim(0, 200)
    for barra in plt.gca().patches:
        plt.text(
            barra.get_x() + barra.get_width() / 2,
            barra.get_height() + 2,
            str(int(barra.get_height())),
            ha="center",
            va="bottom"
        )
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    plt.savefig(
        SALIDA / "barras_dias_region.png",
        dpi=150,
        bbox_inches="tight",
        facecolor="white"
    )
    guardar(plt.gcf(), "barras_dias_region")
    # ------------------------------------------------------------------
    # TODO 4: barras de días por sucursal
    #         - horizontales: `plot(kind="barh")`
    #         - xlabel "Días registrados", xlim 0–60
    #         - guardar con guardar(fig, "barras_dias_sucursal")
    # ------------------------------------------------------------------
    plt.figure(figsize=(6, 5))
    Ventas["sucursal"].value_counts().plot(kind="barh", rot=0, color=["#4E79A7", "#F28E2B"])

    plt.title("Días registrados por sucursal", fontweight="bold")
    plt.xlabel("Días registrados", fontweight="bold")
    plt.ylabel("Sucursal", fontweight="bold")

    for barra in plt.gca().patches:
        plt.text(
            barra.get_width() + 1,
            barra.get_y() + barra.get_height() / 2,
            str(int(barra.get_width())),
            va="center"
        )
    plt.xlim(0, 60)
    plt.grid(axis="x", linestyle="--", alpha=0.4)
    guardar(plt.gcf(), "barras_dias_sucursal")
    # ------------------------------------------------------------------
    # TODO 5: volumen por región y por sucursal
    #         Pista: ventas.groupby("region")["ventas"].sum()
    #                ventas.groupby("sucursal")["ventas"].sum()
    #         Calcula también la venta media por día (volumen / días).
    # ------------------------------------------------------------------
    vol_region = Ventas.groupby("region")["ventas"].sum().sort_values(ascending=False)
    dias_region = Ventas["region"].value_counts()
    media_region = vol_region / dias_region

    vol_sucursal = Ventas.groupby("sucursal")["ventas"].sum().sort_values(ascending=False)
    dias_sucursal = Ventas["sucursal"].value_counts()
    media_sucursal = vol_sucursal / dias_sucursal
    # ------------------------------------------------------------------
    # TODO 6: barras de volumen
    #         - por región: barras verticales, eje Y "Ventas (USD)",
    #           escala desde cero y separador de miles.
    #         - por sucursal: barras horizontales y ordenadas por magnitud,
    #           eje X "Ventas (USD)".
    #         - guardar "barras_volumen_region" y "barras_volumen_sucursal".
    # ------------------------------------------------------------------
    plt.figure(figsize=(6, 5))
    vol_region.plot(kind="bar", rot=0, color=["#4E79A7", "#F28E2B"])
    plt.title("Volumen de ventas por región", fontweight="bold")
    plt.xlabel("Región", fontweight="bold")
    plt.ylabel("Ventas (USD)", fontweight="bold")
    plt.ylim(0, vol_region.max() * 1.15)
    plt.gca().yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))
    for barra in plt.gca().patches:
        plt.text(
            barra.get_x() + barra.get_width() / 2,
            barra.get_height() + 3000,
            f"{barra.get_height():,.0f}",
            ha="center",
            va="bottom"
        )
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    guardar(plt.gcf(), "barras_volumen_region")

    plt.figure(figsize=(7, 5))
    vol_sucursal.sort_values().plot(kind="barh", rot=0, color=["#4E79A7", "#F28E2B"])
    plt.title("Volumen de ventas por sucursal", fontweight="bold")
    plt.xlabel("Ventas (USD)", fontweight="bold")
    plt.ylabel("Sucursal", fontweight="bold")
    plt.xlim(0, vol_sucursal.max() * 1.2)
    plt.gca().xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))
    for barra in plt.gca().patches:
        plt.text(
            barra.get_width() + 2000,
            barra.get_y() + barra.get_height() / 2,
            f"{barra.get_width():,.0f}",
            va="center"
        )
    plt.grid(axis="x", linestyle="--", alpha=0.4)
    guardar(plt.gcf(), "barras_volumen_sucursal")
    # ------------------------------------------------------------------
    # TODO 7: pastel de región (2 categorías)
    #         - `plot(kind="pie", autopct="%.1f%%", startangle=90)`
    #         - sin ylabel; título "Proporción de días por región"
    #         - guardar "pastel_dias_region"
    #         - En el informe: ¿aporta algo frente a las barras?
    # ------------------------------------------------------------------
    plt.figure(figsize=(6, 5))
    dias_region.plot(kind="pie", autopct="%.1f%%", startangle=90, colors=["#4E79A7", "#F28E2B"])
    plt.title("Proporción de días por región", fontweight="bold")
    plt.ylabel("")
    guardar(plt.gcf(), "pastel_dias_region")
    # ------------------------------------------------------------------
    # TODO 8: pastel de sucursal (5 categorías)
    #         - mismo esquema, con la participación por volumen
    #         - guardar "pastel_volumen_sucursal"
    #         - En el informe: ¿se distingue la porción mayor de la segunda?
    # ------------------------------------------------------------------
    plt.figure(figsize=(6, 5))
    vol_sucursal.plot(kind="pie", autopct="%.1f%%", startangle=90)
    plt.title("Participación de volumen por sucursal", fontweight="bold")
    plt.ylabel("")
    guardar(plt.gcf(), "pastel_volumen_sucursal")
    # ------------------------------------------------------------------
    # TODO 9: imprime las tablas de referencia y confirma los 6 gráficos
    #         Pista: print(pd.DataFrame({...})) y un print final.
    # ------------------------------------------------------------------
    print("====================================================")
    print("Tabla de frecuencia absoluta por región y sucursal\n")
    print(frecuencia_absoluta)
    print(f"Suma de las absolutas: {frecuencia_absoluta.sum()}")
    print("----------------------------------------------------")
    print("Tabla de frecuencia relativa por región y sucursal\n")
    print(frecuencia_relativa)
    print(f"Suma de las relativas: {frecuencia_relativa.sum()}")
    print("====================================================")
    print("Resumen por Región \n")
    print(pd.DataFrame({"Días": dias_region, "Volumen (USD)": vol_region, "Media diaria": media_region.round(2)}))
    print("----------------------------------------------------")
    print("Resumen por Sucursal \n")
    print(pd.DataFrame({"Días": dias_sucursal, "Volumen (USD)": vol_sucursal, "Media diaria": media_sucursal.round(2)}))
    print("====================================================")
    print(f"Listo: revisa los gráficos en {SALIDA}/")

if __name__ == "__main__":
    main()
