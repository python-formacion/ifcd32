"""Lectura de los ficheros de OpenFlights."""
import csv
from pathlib import Path

CARPETA = Path("datos")

def _filas(nombre):
    """Generador: devuelve las filas de un fichero una a una."""
    with open(CARPETA / nombre, encoding="utf-8") as f:
        yield from csv.reader(f)

def aeropuertos():
    """Diccionario IATA -> (nombre, país, lat, lon)."""
    return {f[4]: (f[1], f[3], float(f[6]), float(f[7]))
            for f in _filas("airports.dat") if f[4] != r"\N"}

def rutas(origen=None):
    """Generador de tuplas (aerolínea, origen, destino)."""
    for r in _filas("routes.dat"):
        if origen is None or r[2] == origen:
            yield r[0], r[2], r[4]
