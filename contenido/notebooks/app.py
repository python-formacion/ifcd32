"""Aplicación WSGI: destinos desde un aeropuerto."""
import json, re
from html import escape
from urllib.parse import parse_qs
from repositorio import Repositorio

repo = Repositorio("vuelos.db")
HTML = "text/html; charset=utf-8"

def responder(start_response, estado, tipo, texto):
    cuerpo = texto.encode("utf-8")
    start_response(estado, [("Content-Type", tipo),
                            ("Content-Length", str(len(cuerpo)))])
    return [cuerpo]

def pagina_destinos(origen):
    aer = repo.aeropuerto(origen)
    if aer is None:
        return None
    filas = "".join(
        f"<tr><td>{d['iata']}</td><td>{escape(d['ciudad'])}</td>"
        f"<td>{d['km']:.0f}</td></tr>" for d in repo.destinos(origen))
    return (f"<h1>Destinos desde {escape(aer['nombre'])}</h1>"
            f"<table><tr><th>IATA</th><th>Ciudad</th><th>km</th>"
            f"</tr>{filas}</table>")

def app(environ, start_response):
    ruta = environ.get("PATH_INFO", "/")
    if ruta == "/":
        return responder(start_response, "200 OK", HTML,
            '<form action="/destinos"><input name="origen" '
            'maxlength="3"><button>Buscar</button></form>')
    if ruta == "/destinos":
        datos = parse_qs(environ.get("QUERY_STRING", ""))
        origen = datos.get("origen", [""])[0]
        html = pagina_destinos(origen) if origen else None
        if html:
            return responder(start_response, "200 OK", HTML, html)
        return responder(start_response, "404 Not Found", HTML,
                         f"<p>No conozco {escape(origen)}</p>")
    m = re.fullmatch(r"/api/destinos/([A-Za-z]{3})", ruta)
    if m and repo.aeropuerto(m[1]):
        texto = json.dumps(repo.destinos(m[1]), ensure_ascii=False)
        return responder(start_response, "200 OK",
                         "application/json", texto)
    return responder(start_response, "404 Not Found",
                     "application/json", '{"error": "no encontrado"}')

if __name__ == "__main__":
    from wsgiref.simple_server import make_server
    with make_server("127.0.0.1", 8000, app) as servidor:
        print("Abre http://127.0.0.1:8000/ (Ctrl+C para parar)")
        servidor.serve_forever()
