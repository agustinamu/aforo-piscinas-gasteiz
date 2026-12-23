"""Guarda la ocupación actual de las piscinas municipales de Vitoria-Gasteiz.

Añade una fila por piscina a datos/AAAA-MM.csv (instante en UTC). Si la petición
falla o la respuesta no es la esperada, termina con error y no escribe nada: un
hueco en los datos significa «no se pudo medir», nunca 0 personas.
"""
import csv
import json
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).parent
URL = "https://sedeelectronica.vitoria-gasteiz.org/m01-10s/ND/consultaAforoAction.do"


def interpretar(respuesta, codigos):
    """Devuelve {codigo: personas}; lanza ValueError si falta alguna o no es válida."""
    lecturas = {c["codCentro"]: int(c["aforoTReal"]) for c in respuesta["listaCentros"]}
    if set(lecturas) != set(codigos) or min(lecturas.values()) < 0:
        raise ValueError(f"respuesta inesperada: {respuesta}")
    return lecturas


def consultar(codigos):
    parametros = urllib.parse.urlencode({
        "codCentros": json.dumps([{"codCentro": c} for c in codigos]),
        "idiomaUsuario": "es",
    })
    peticion = urllib.request.Request(
        f"{URL}?{parametros}", headers={"User-Agent": "aforo-piscinas-gasteiz/1.0"})
    with urllib.request.urlopen(peticion, timeout=30) as r:
        return interpretar(json.load(r), codigos)


def guardar(lecturas, ahora, carpeta):
    fichero = carpeta / f"{ahora:%Y-%m}.csv"
    nuevo = not fichero.exists()
    with fichero.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        if nuevo:
            w.writerow(["instante_utc", "codigo", "personas"])
        for codigo, personas in lecturas.items():
            w.writerow([f"{ahora:%Y-%m-%dT%H:%M:%SZ}", codigo, personas])


def main():
    codigos = [p["codigo"] for p in json.loads((RAIZ / "piscinas.json").read_text("utf-8"))]
    try:
        lecturas = consultar(codigos)
    except OSError:  # un único reintento ante fallos de red
        time.sleep(20)
        lecturas = consultar(codigos)
    guardar(lecturas, datetime.now(timezone.utc), RAIZ / "datos")


if __name__ == "__main__":
    main()
