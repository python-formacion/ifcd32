"""Paquete de utilidades para los datos de OpenFlights."""
from .geo import haversine
from .datos import aeropuertos, rutas

__all__ = ["haversine", "aeropuertos", "rutas"]
__version__ = "1.0"
