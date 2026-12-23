import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from recolectar import guardar, interpretar


class Pruebas(unittest.TestCase):
    def test_respuesta_valida(self):
        r = {"listaCentros": [{"aforoTReal": "160", "codCentro": "2"}]}
        self.assertEqual(interpretar(r, ["2"]), {"2": 160})

    def test_respuestas_no_validas(self):
        for r, codigos in [
            ({"listaCentros": [{"aforoTReal": "1", "codCentro": "2"}]}, ["2", "4"]),
            ({"listaCentros": [{"aforoTReal": "", "codCentro": "2"}]}, ["2"]),
            ({"listaCentros": [{"aforoTReal": "-3", "codCentro": "2"}]}, ["2"]),
        ]:
            with self.assertRaises(ValueError):
                interpretar(r, codigos)

    def test_cabecera_una_sola_vez(self):
        with tempfile.TemporaryDirectory() as d:
            t = datetime(2026, 12, 23, 20, 0, tzinfo=timezone.utc)
            guardar({"2": 5}, t, Path(d))
            guardar({"2": 6}, t, Path(d))
            self.assertEqual((Path(d) / "2026-12.csv").read_text(),
                             "instante_utc,codigo,personas\n"
                             "2026-12-23T20:00:00Z,2,5\n2026-12-23T20:00:00Z,2,6\n")


if __name__ == "__main__":
    unittest.main()
