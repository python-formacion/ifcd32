"""Llama a una aplicación WSGI sin servidor, como haría este."""
import io
from wsgiref.util import setup_testing_defaults

def pedir(app, ruta, consulta="", metodo="GET", cuerpo=b""):
    entorno = {"PATH_INFO": ruta, "QUERY_STRING": consulta,
               "REQUEST_METHOD": metodo,
               "CONTENT_LENGTH": str(len(cuerpo)),
               "wsgi.input": io.BytesIO(cuerpo)}
    setup_testing_defaults(entorno)
    estado = {}
    def start_response(status, headers):
        estado["status"], estado["headers"] = status, dict(headers)
    trozos = app(entorno, start_response)
    return estado["status"], estado["headers"], b"".join(trozos)
