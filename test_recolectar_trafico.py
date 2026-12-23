import tempfile
import unittest
from pathlib import Path

from recolectar_trafico import guardar, interpretar


def respuesta(fin):
    return {"features": [{"id": i, "properties": {
        "volume": 92.0, "occupancy": 0.5, "load": 8.3, "endDate": fin}} for i in ("a", "b")]}


class Pruebas(unittest.TestCase):
    def test_filtra_y_pasa_a_utc(self):
        self.assertEqual(interpretar(respuesta("2026-12-23T20:45:00"), {"a"}),
                         [["2026-12-23T19:45:00Z", "a", 92.0, 0.5, 8.3]])
        self.assertEqual(interpretar(respuesta("2026-07-01T20:45:00"), {"a"})[0][0],
                         "2026-07-01T18:45:00Z")

    def test_sin_sensores_conocidos(self):
        with self.assertRaises(ValueError):
            interpretar(respuesta("2026-12-23T20:45:00"), {"z"})

    def test_no_repite_intervalos(self):
        with tempfile.TemporaryDirectory() as d:
            filas = interpretar(respuesta("2026-12-23T20:45:00"), {"a", "b"})
            guardar(filas, Path(d))
            guardar(filas, Path(d))
            self.assertEqual(len((Path(d) / "2026-12-23.csv").read_text().splitlines()), 3)


if __name__ == "__main__":
    unittest.main()
