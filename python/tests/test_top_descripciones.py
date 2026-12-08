"""Pruebas automatizadas (unittest) del desafío algorítmico.

Ejecutar desde la carpeta python/:
    python3 -m unittest discover -s tests -t . -v
"""

import copy
import doctest
import unittest

from algoritmos import top_descripciones
from algoritmos.top_descripciones import longitud_descripcion, top_descripciones_mas_largas


def ids(entidades):
    """Devuelve los ids de una lista de entidades, para comparar resultados de forma legible."""
    return [entidad["id"] for entidad in entidades]


class PruebasTopDescripciones(unittest.TestCase):
    """Un caso de prueba por cada escenario pedido en la evaluación."""

    def test_lista_vacia(self):
        self.assertEqual(top_descripciones_mas_largas([]), [])

    def test_una_entidad(self):
        entidades = [{"id": 1, "descripcion": "Laptop"}]
        self.assertEqual(ids(top_descripciones_mas_largas(entidades)), [1])

    def test_dos_entidades_ordenadas_de_mayor_a_menor(self):
        entidades = [{"id": 1, "descripcion": "corta"}, {"id": 2, "descripcion": "mucho más larga"}]
        self.assertEqual(ids(top_descripciones_mas_largas(entidades)), [2, 1])

    def test_tres_entidades(self):
        entidades = [
            {"id": 1, "descripcion": "aa"},
            {"id": 2, "descripcion": "a"},
            {"id": 3, "descripcion": "aaa"},
        ]
        self.assertEqual(ids(top_descripciones_mas_largas(entidades)), [3, 1, 2])

    def test_mas_de_tres_entidades_devuelve_solo_tres(self):
        entidades = [{"id": numero, "descripcion": "x" * numero} for numero in range(1, 8)]
        self.assertEqual(ids(top_descripciones_mas_largas(entidades)), [7, 6, 5])

    def test_descripciones_nulas_vacias_o_con_espacios_miden_cero(self):
        self.assertEqual(longitud_descripcion({"descripcion": None}), 0)
        self.assertEqual(longitud_descripcion({"descripcion": ""}), 0)
        self.assertEqual(longitud_descripcion({"descripcion": "    "}), 0)
        self.assertEqual(longitud_descripcion({}), 0)  # Sin la clave "descripcion".
        self.assertEqual(longitud_descripcion({"descripcion": 123}), 0)  # No es texto.
        self.assertEqual(longitud_descripcion({"descripcion": "  ab  "}), 2)

    def test_las_descripciones_faltantes_quedan_al_final(self):
        entidades = [
            {"id": 1, "descripcion": None},
            {"id": 2, "descripcion": "texto"},
            {"id": 3, "descripcion": "   "},
            {"id": 4, "descripcion": ""},
        ]
        # La 2 es la única con texto; las tres faltantes empatan a 0 y conservan su orden (1, 3, 4).
        self.assertEqual(ids(top_descripciones_mas_largas(entidades)), [2, 1, 3])

    def test_solo_descripciones_faltantes(self):
        entidades = [{"id": 1, "descripcion": None}, {"id": 2, "descripcion": ""}]
        self.assertEqual(ids(top_descripciones_mas_largas(entidades)), [1, 2])

    def test_empates_mantienen_el_orden_original(self):
        entidades = [
            {"id": 1, "descripcion": "abc"},
            {"id": 2, "descripcion": "abcde"},
            {"id": 3, "descripcion": "xyz"},
            {"id": 4, "descripcion": "123"},
        ]
        # 2 es la más larga; 1, 3 y 4 empatan con 3 caracteres: entran 1 y 3, en ese orden.
        self.assertEqual(ids(top_descripciones_mas_largas(entidades)), [2, 1, 3])

    def test_no_modifica_la_lista_original(self):
        entidades = [
            {"id": 1, "descripcion": "a"},
            {"id": 2, "descripcion": "abc"},
            {"id": 3, "descripcion": None},
            {"id": 4, "descripcion": "ab"},
        ]
        copia = copy.deepcopy(entidades)

        resultado = top_descripciones_mas_largas(entidades)

        self.assertEqual(entidades, copia)  # Mismo contenido y mismo orden.
        self.assertIsNot(resultado, entidades)  # Es una lista nueva.

    def test_con_los_activos_del_csv_de_ejemplo(self):
        import csv
        from pathlib import Path

        ruta = Path(__file__).resolve().parent.parent / "ejemplos" / "activos_validos.csv"
        with ruta.open(encoding="utf-8", newline="") as archivo:
            activos = list(csv.DictReader(archivo))

        # Servidor SRV-001 (4), servidor SRV-004 (14) y laptop LAP-001 (1).
        self.assertEqual(ids(top_descripciones_mas_largas(activos)), ["4", "14", "1"])

    def test_el_ejemplo_del_docstring_es_correcto(self):
        # verbose=False: sin esto, doctest hereda el «-v» de unittest e imprime su propio informe.
        resultado = doctest.testmod(top_descripciones, verbose=False)
        self.assertEqual(resultado.failed, 0)
        self.assertGreater(resultado.attempted, 0)


if __name__ == "__main__":
    unittest.main()
