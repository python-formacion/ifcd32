# IFCD32 · Programación en Python · Recursos del libro

Material complementario del libro *Programación en Python*, que desarrolla la especialidad
formativa IFCD32. Cada código QR del libro lleva a uno de estos recursos:

| Tipo | Qué es |
|---|---|
| Ejecuta | Cuaderno de Python que se ejecuta en el navegador (JupyterLite), sin instalar nada |
| Explora | Herramienta interactiva para experimentar con un concepto |
| Compruébalo | Test de autoevaluación con la explicación de cada respuesta |

Web: https://python-formacion.github.io/ifcd32/

- `recursos.csv`: tabla única de códigos QR (código, tipo, título y destino).
- `contenido/notebooks/`: cuadernos de las siete unidades y el material que comparten: los
  datos de OpenFlights (`datos/`, con su `LEEME.txt`), el paquete `vuelos` y los módulos de la
  aplicación web.
- `contenido/recursos/`: exploradores, tests y `datos/red.json`, la red de rutas que usan los
  exploradores.
- `herramientas/construir.py`: construye la web en `site/`.
- `.github/workflows/pages.yml`: ejecuta todos los cuadernos con Python 3.14 y publica la
  web en GitHub Pages.

## Datos

Los ficheros `airports.dat`, `airlines.dat`, `routes.dat` y `countries.dat` proceden de
[OpenFlights](https://openflights.org/data) (base de rutas a junio de 2014) y se distribuyen
con la licencia [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/).
`contenido/recursos/datos/red.json` es una base de datos derivada de ellos y se distribuye
con la misma licencia. El código de este repositorio puede reutilizarse citando la fuente.

Este repositorio no es un sitio oficial del SEPE ni de FUNDAE. Ninguna página pide registro,
usa cookies ni envía datos de quien la visita.
