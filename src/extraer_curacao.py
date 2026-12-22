"""Extrae precios de una página de La Curacao guardada como HTML.

Uso: python src/extraer_curacao.py apple.html data/curacao/apple.csv
"""
import re
import sys

import pandas as pd
from bs4 import BeautifulSoup

# Palabras que identifican a cada marca dentro del nombre del producto
MARCAS = {
    "Apple": ["apple", "iphone"],
    "Xiaomi": ["xiaomi", "poco", "redmi"],
    "Motorola": ["motorola", "moto"],
    "Samsung": ["samsung", "galaxy"],
    "Honor": ["honor"],
    "Asus": ["asus"],
    "Microsoft": ["microsoft", "xbox"],
    "Nintendo": ["nintendo"],
    "Sony": ["sony", "playstation"],
}


def limpiar_precio(texto):
    """'S/ 1,899.00' -> 1899.0"""
    encontrado = re.search(r"\d[\d,]*(?:\.\d+)?", texto or "")
    return float(encontrado.group().replace(",", "")) if encontrado else None


def detectar_marca(modelo):
    for marca, palabras in MARCAS.items():
        if any(p in modelo.lower() for p in palabras):
            return marca
    return None


def extraer(html):
    productos = []
    for item in BeautifulSoup(html, "html.parser").select("li.product-item"):
        nombre = item.select_one("a.product-item-link")
        if not nombre:
            continue
        actual = item.select_one("span.price")
        anterior = item.select_one("span.old-price .price")
        modelo = nombre.get_text(strip=True)
        productos.append({
            "modelo": modelo,
            "marca": detectar_marca(modelo),
            "precio_actual": limpiar_precio(actual.get_text()) if actual else None,
            "precio_anterior": limpiar_precio(anterior.get_text()) if anterior else None,
        })
    df = pd.DataFrame(productos, columns=["modelo", "marca", "precio_actual", "precio_anterior"])
    return df.dropna(subset=["marca", "precio_actual"])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        tabla = extraer(f.read())
    tabla.to_csv(sys.argv[2], index=False, encoding="utf-8-sig")
    print(f"{len(tabla)} productos guardados en {sys.argv[2]}")
