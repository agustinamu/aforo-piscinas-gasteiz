"""Guarda el último intervalo de 15 minutos de los sensores de tráfico elegidos.

Añade una fila por sensor a datos/trafico/AAAA-MM-DD.csv. El instante es el final
del intervalo que indica la API, en UTC; un intervalo ya guardado no se repite.
"""
import csv
import json
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).parent
URL = "https://www.vitoria-gasteiz.org/c11-01w/traffic?action=data&format=GEOJSON"
CABECERA = ["fin_intervalo_utc", "sensor", "volumen", "ocupacion", "carga"]


def interpretar(respuesta, sensores):
    """Devuelve las filas de los sensores pedidos; ValueError si no hay ninguna."""
    filas = []
    for f in respuesta["features"]:
        if f["id"] in sensores:
            p = f["properties"]
            fin = datetime.fromisoformat(p["endDate"]).replace(tzinfo=ZoneInfo("Europe/Madrid"))
            filas.append([f"{fin.astimezone(timezone.utc):%Y-%m-%dT%H:%M:%SZ}", f["id"],
                          p["volume"], p["occupancy"], p["load"]])
    if not filas:
        raise ValueError("la respuesta no contiene ningún sensor conocido")
    return sorted(filas)


def guardar(filas, carpeta):
    carpeta.mkdir(parents=True, exist_ok=True)
    for dia in sorted({f[0][:10] for f in filas}):
        fichero = carpeta / f"{dia}.csv"
        vistas = set()
        if fichero.exists():
            with fichero.open(newline="", encoding="utf-8") as f:
                vistas = {(r[0], r[1]) for r in csv.reader(f)}
        with fichero.open("a", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            if not vistas:
                w.writerow(CABECERA)
            w.writerows(r for r in filas if r[0][:10] == dia and (r[0], r[1]) not in vistas)


def consultar(sensores):
    peticion = urllib.request.Request(URL, headers={"User-Agent": "aforo-piscinas-gasteiz/1.0"})
    with urllib.request.urlopen(peticion, timeout=30) as r:
        return interpretar(json.load(r), sensores)


def main():
    sensores = {s["sensor"] for s in json.loads((RAIZ / "sensores.json").read_text("utf-8"))}
    try:
        filas = consultar(sensores)
    except OSError:  # un único reintento ante fallos de red
        time.sleep(20)
        filas = consultar(sensores)
    guardar(filas, RAIZ / "datos" / "trafico")


if __name__ == "__main__":
    main()
