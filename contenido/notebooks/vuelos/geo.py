"""Cálculos geográficos."""
import math

RADIO_KM = 6371.0

def haversine(lat1, lon1, lat2, lon2, radio=RADIO_KM):
    """Distancia ortodrómica en km entre dos puntos."""
    f1, f2 = math.radians(lat1), math.radians(lat2)
    a = (math.sin(math.radians(lat2 - lat1) / 2) ** 2
         + math.cos(f1) * math.cos(f2)
         * math.sin(math.radians(lon2 - lon1) / 2) ** 2)
    return 2 * radio * math.asin(math.sqrt(a))

if __name__ == "__main__":              # prueba rápida
    print(round(haversine(0, 0, 0, 1), 1), "km por grado")
