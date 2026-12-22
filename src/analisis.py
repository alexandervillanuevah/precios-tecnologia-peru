"""Une las tres fuentes, resume precios y descuentos, y guarda los gráficos.

Uso (desde la raíz del repo): python src/analisis.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
CATEGORIAS = {
    "celulares": ["apple", "samsung", "honor", "motorola", "xiaomi"],
    "consolas": ["sony", "microsoft", "nintendo", "asus"],
}
COLUMNAS = ["marca", "modelo", "precio_actual", "precio_anterior", "fuente"]
COLORES = {"La Curacao": "#1F3A5F", "Hiraoka": "#E07A3F", "Google Shopping (EE. UU.)": "#9AA5B1"}


def cargar(categoria):
    curacao = pd.concat([pd.read_csv(DATA / "curacao" / f"{m}.csv") for m in CATEGORIAS[categoria]])
    curacao["fuente"] = "La Curacao"
    hiraoka = pd.read_csv(DATA / "hiraoka" / f"{categoria}.csv").rename(
        columns={"nombre": "modelo", "precio_online": "precio_actual", "precio_regular": "precio_anterior"})
    hiraoka["fuente"] = "Hiraoka"
    google = pd.read_csv(DATA / "google_shopping" / f"{categoria}.csv").rename(
        columns={"Título": "modelo", "Marca Detectada": "marca", "Precio en Soles": "precio_actual"})
    google["fuente"] = "Google Shopping (EE. UU.)"
    df = pd.concat([t.reindex(columns=COLUMNAS) for t in (curacao, hiraoka, google)], ignore_index=True)
    df["marca"] = df["marca"].str.title()
    df["descuento_pct"] = (1 - df["precio_actual"] / df["precio_anterior"].astype(float)) * 100
    return df


def graficar(tabla, titulo, eje, archivo):
    ax = tabla.plot.bar(figsize=(9, 4.8), width=0.75, color=[COLORES[c] for c in tabla.columns])
    for barras in ax.containers:
        ax.bar_label(barras, labels=[f"{b.get_height():,.0f}" if b.get_height() > 0 else "" for b in barras],
                     fontsize=8, padding=2)
    ax.set(xlabel="", ylabel=eje)
    ax.set_title(titulo, loc="left", fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(title="", frameon=False)
    ax.margins(y=0.12)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(RAIZ / "graficos" / archivo, dpi=150)
    plt.close()


if __name__ == "__main__":
    for categoria in CATEGORIAS:
        df = cargar(categoria)
        precios = df.pivot_table(index="marca", columns="fuente", values="precio_actual", aggfunc="median")
        precios = precios.reindex(columns=list(COLORES))
        locales = df.dropna(subset=["descuento_pct"])
        descuentos = locales.pivot_table(index="marca", columns="fuente", values="descuento_pct", aggfunc="mean")
        descuentos = descuentos.reindex(columns=list(COLORES)[:2])
        print(f"\n== {categoria}: {len(df)} registros ==")
        print(df.groupby(["marca", "fuente"]).size().unstack(fill_value=0))
        print("\nPrecio mediano (S/)\n", precios.round(0))
        print("\nDescuento promedio (%)\n", descuentos.round(1))
        graficar(precios, f"Precio mediano de {categoria} por marca", "Soles", f"precios_{categoria}.png")
        graficar(descuentos, f"Descuento promedio de {categoria} por marca", "% de descuento", f"descuentos_{categoria}.png")
