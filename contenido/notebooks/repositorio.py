"""Acceso a la base de datos de rutas."""
import sqlite3
from vuelos import haversine

class Repositorio:
    def __init__(self, ruta="vuelos.db"):
        self.con = sqlite3.connect(ruta, check_same_thread=False)
        self.con.row_factory = sqlite3.Row
        self.con.create_function("km", 4, haversine,
                                 deterministic=True)

    def __enter__(self):
        return self

    def __exit__(self, *error):
        self.con.close()

    def aeropuerto(self, iata):
        fila = self.con.execute(
            "SELECT * FROM aeropuertos WHERE iata = ?",
            (iata.upper(),)).fetchone()
        return dict(fila) if fila else None

    def destinos(self, origen):
        sql = """SELECT r.destino AS iata, d.ciudad, d.pais,
                        ROUND(km(o.lat, o.lon, d.lat, d.lon)) AS km,
                        COUNT(DISTINCT r.aerolinea) AS aerolineas
                 FROM rutas r
                 JOIN aeropuertos o ON o.iata = r.origen
                 JOIN aeropuertos d ON d.iata = r.destino
                 WHERE r.origen = ?
                 GROUP BY r.destino ORDER BY km"""
        return [dict(f) for f in
                self.con.execute(sql, (origen.upper(),))]
