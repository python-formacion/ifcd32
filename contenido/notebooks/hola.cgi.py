#!/usr/bin/env python3
"""Programa CGI: lee la petición de variables de entorno."""
import os
from urllib.parse import parse_qs
from html import escape

datos = parse_qs(os.environ.get("QUERY_STRING", ""))
nombre = datos.get("nombre", ["mundo"])[0]
print("Content-Type: text/html; charset=utf-8")
print()                                   # línea en blanco
print(f"<p>Hola, {escape(nombre)}. Método: "
      f"{os.environ.get('REQUEST_METHOD')}</p>")
