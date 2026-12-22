# Precios de celulares y consolas en Perú

¿Qué tienda descuenta más: La Curacao o Hiraoka? ¿Y cómo se ven esos precios frente a Estados Unidos?

Comparé **348 registros** de julio de 2025, de tres fuentes: La Curacao, Hiraoka y Google Shopping (EE. UU.).

## Resultados

**La Curacao tuvo mayor descuento promedio que Hiraoka en las 5 marcas de celulares.** En Apple casi empatan (24.1 % y 23.8 %); en Honor la diferencia es la mayor (27.0 % y 12.5 %).

![Descuento promedio de celulares](graficos/descuentos_celulares.png)

En consolas, La Curacao también descontó más en Nintendo (30.7 % y 6.2 %) y Sony (27.9 % y 7.5 %). De Asus y Microsoft solo hay un producto por tienda, así que no se puede concluir.

![Precio mediano de consolas](graficos/precios_consolas.png)

## Límites

- Los precios se comparan por marca, no por modelo idéntico: cada tienda vende modelos distintos.
- Google Shopping aporta solo 31 registros, algunos de equipos básicos o reacondicionados. Sirve como referencia, no como prueba de que Perú sea más caro.
- Son precios de una sola fecha y los descuentos son los que anuncia cada tienda.

## Cómo ejecutarlo

```bash
pip install -r requirements.txt
python src/analisis.py
```

Para procesar otra página de La Curacao guardada como HTML:

```bash
python src/extraer_curacao.py apple.html data/curacao/apple.csv
```

## Estructura

```
data/       precios por fuente (CSV)
src/        extracción y análisis
graficos/   gráficos que genera el análisis
```

## Autoría

Trabajo de Lenguaje de Programación II (UNALM), hecho en dupla:

- **Alexander Villanueva:** extracción de La Curacao y análisis.
- **[Sebastián Quispe](https://github.com/SebQuispe):** extracción de Hiraoka y Google Shopping.

Esta es una versión ordenada del [repositorio original](https://github.com/SebQuispe/Trabajo_API_LP2).
