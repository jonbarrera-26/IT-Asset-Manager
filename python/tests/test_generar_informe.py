"""Pruebas automatizadas (unittest) del script reportes/generar_informe.py.

Ejecutar desde la carpeta python/:
    python3 -m unittest discover -s tests -t . -v
"""

import contextlib
import csv
import io
import json
import tempfile
import unittest
from pathlib import Path

from reportes.generar_informe import (
    ErrorInforme,
    descripcion_faltante,
    generar_informe,
    leer_entidades,
    main,
    validar_ruta_entrada,
)

# Carpetas del repositorio usadas por las pruebas.
CARPETA_PYTHON = Path(__file__).resolve().parent.parent
CARPETA_EJEMPLOS = CARPETA_PYTHON / "ejemplos"
JSON_FRONTEND = CARPETA_PYTHON.parent / "frontend" / "public" / "data" / "activos.json"


def ejecutar_main(argumentos):
    """Ejecuta main() capturando stdout y stderr. Devuelve (código, salida, errores)."""
    salida, errores = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(errores):
        codigo = main(argumentos)
    return codigo, salida.getvalue(), errores.getvalue()


class PruebasGenerarInforme(unittest.TestCase):
    """Casos de prueba del informe a partir de CSV."""

    def setUp(self):
        # Carpeta temporal que se borra al terminar cada prueba.
        self.temporal = tempfile.TemporaryDirectory()
        self.carpeta = Path(self.temporal.name)

    def tearDown(self):
        self.temporal.cleanup()

    def crear_csv(self, nombre, contenido, codificacion="utf-8"):
        """Crea un CSV temporal con el contenido indicado y devuelve su ruta."""
        ruta = self.carpeta / nombre
        ruta.write_text(contenido, encoding=codificacion)
        return ruta

    # --- CSV válido y generación del JSON ---

    def test_csv_valido_genera_el_informe_esperado(self):
        salida = self.carpeta / "informe.json"
        codigo, texto, _ = ejecutar_main([str(CARPETA_EJEMPLOS / "activos_validos.csv"), "--salida", str(salida)])

        self.assertEqual(codigo, 0)
        self.assertIn("15 entidades", texto)
        informe = json.loads(salida.read_text(encoding="utf-8"))
        self.assertEqual(informe["total_entidades"], 15)
        self.assertEqual(informe["entidades_activas"], 9)
        self.assertEqual(informe["entidades_inactivas"], 6)
        self.assertEqual(informe["entidades_con_descripcion_faltante"], 4)
        self.assertEqual(
            [entidad["id"] for entidad in informe["lista_entidades_con_descripcion_faltante"]],
            [3, 6, 9, 13],
        )

    def test_el_json_generado_tiene_las_claves_y_tipos_correctos(self):
        salida = self.carpeta / "subcarpeta" / "informe.json"  # La carpeta se crea sola.
        ejecutar_main([str(CARPETA_EJEMPLOS / "activos_validos.csv"), "-s", str(salida)])

        informe = json.loads(salida.read_text(encoding="utf-8"))
        self.assertEqual(
            list(informe.keys()),
            [
                "total_entidades",
                "entidades_activas",
                "entidades_inactivas",
                "entidades_con_descripcion_faltante",
                "lista_entidades_con_descripcion_faltante",
            ],
        )
        self.assertEqual(informe["lista_entidades_con_descripcion_faltante"][0],
                         {"id": 3, "nombre": "Impresora láser IMP-003", "estado": "inactivo"})

    def test_acepta_utf8_con_bom(self):
        entidades = leer_entidades(CARPETA_EJEMPLOS / "activos_validos_bom.csv")
        self.assertEqual(len(entidades), 15)
        # Sin el manejo del BOM, la primera columna se llamaría "﻿id".
        self.assertEqual(entidades[0]["id"], 1)

    def test_encabezados_en_otro_orden_y_con_espacios_son_validos(self):
        ruta = self.crear_csv(
            "orden.csv",
            " estado ,id,nombre,descripcion,fecha_creacion\nactivo,1,Laptop LAP-1,,2026-01-01T00:00:00Z\n",
        )
        self.assertEqual(leer_entidades(ruta)[0]["estado"], "activo")

    # --- Descripciones faltantes ---

    def test_detecta_descripciones_nulas_vacias_o_con_espacios(self):
        self.assertTrue(descripcion_faltante(None))
        self.assertTrue(descripcion_faltante(""))
        self.assertTrue(descripcion_faltante("   "))
        self.assertTrue(descripcion_faltante("\t\n"))
        self.assertFalse(descripcion_faltante(" Monitor "))

    def test_el_informe_lista_solo_las_descripciones_faltantes(self):
        entidades = [
            {"id": 1, "nombre": "A", "descripcion": "Con texto", "estado": "activo"},
            {"id": 2, "nombre": "B", "descripcion": "", "estado": "inactivo"},
            {"id": 3, "nombre": "C", "descripcion": "   ", "estado": "activo"},
            {"id": 4, "nombre": "D", "descripcion": None, "estado": "activo"},
        ]
        informe = generar_informe(entidades)
        self.assertEqual(informe["entidades_con_descripcion_faltante"], 3)
        self.assertEqual([e["id"] for e in informe["lista_entidades_con_descripcion_faltante"]], [2, 3, 4])

    # --- Ruta y existencia del archivo ---

    def test_archivo_inexistente(self):
        codigo, _, errores = ejecutar_main([str(self.carpeta / "no_existe.csv")])
        self.assertEqual(codigo, 1)
        self.assertIn("El archivo no existe", errores)

    def test_ruta_vacia(self):
        with self.assertRaises(ErrorInforme) as contexto:
            validar_ruta_entrada("   ")
        self.assertIn("vacía", contexto.exception.mensaje)

    def test_ruta_que_es_una_carpeta(self):
        with self.assertRaises(ErrorInforme) as contexto:
            validar_ruta_entrada(str(self.carpeta))
        self.assertIn("carpeta", contexto.exception.mensaje)

    def test_extension_distinta_de_csv(self):
        ruta = self.crear_csv("datos.txt", "id,nombre\n")
        with self.assertRaises(ErrorInforme) as contexto:
            validar_ruta_entrada(str(ruta))
        self.assertIn(".csv", contexto.exception.mensaje)

    def test_sin_argumentos_argparse_termina_con_codigo_2(self):
        with self.assertRaises(SystemExit) as contexto, contextlib.redirect_stderr(io.StringIO()):
            main([])
        self.assertEqual(contexto.exception.code, 2)

    # --- Archivos vacíos ---

    def test_archivo_completamente_vacio(self):
        codigo, _, errores = ejecutar_main([str(CARPETA_EJEMPLOS / "vacio.csv"), "-s", str(self.carpeta / "x.json")])
        self.assertEqual(codigo, 1)
        self.assertIn("vacío", errores)
        self.assertFalse((self.carpeta / "x.json").exists())

    def test_csv_sin_registros_genera_informe_en_cero_con_aviso(self):
        salida = self.carpeta / "informe.json"
        codigo, _, errores = ejecutar_main([str(CARPETA_EJEMPLOS / "vacio_solo_encabezados.csv"), "-s", str(salida)])
        self.assertEqual(codigo, 0)
        self.assertIn("Aviso", errores)
        informe = json.loads(salida.read_text(encoding="utf-8"))
        self.assertEqual(informe["total_entidades"], 0)
        self.assertEqual(informe["lista_entidades_con_descripcion_faltante"], [])

    # --- Encabezados y estructura ---

    def test_encabezados_incorrectos(self):
        codigo, _, errores = ejecutar_main([str(CARPETA_EJEMPLOS / "invalido_encabezados.csv"), "-s", str(self.carpeta / "x.json")])
        self.assertEqual(codigo, 1)
        self.assertIn("Los encabezados no coinciden", errores)
        self.assertIn("Encontrados: id, titulo, detalle, status, creado", errores)

    def test_falta_una_columna(self):
        ruta = self.crear_csv("faltan.csv", "id,nombre,estado,fecha_creacion\n1,A,activo,2026-01-01T00:00:00Z\n")
        with self.assertRaises(ErrorInforme):
            leer_entidades(ruta)

    def test_filas_con_columnas_de_menos_o_de_mas(self):
        with self.assertRaises(ErrorInforme) as contexto:
            leer_entidades(CARPETA_EJEMPLOS / "invalido_estructura.csv")
        self.assertIn("Línea 3: tiene menos columnas de las esperadas.", contexto.exception.detalles)

        ruta = self.crear_csv(
            "sobran.csv",
            "id,nombre,descripcion,estado,fecha_creacion\n1,A,B,activo,2026-01-01T00:00:00Z,extra\n",
        )
        with self.assertRaises(ErrorInforme) as contexto:
            leer_entidades(ruta)
        self.assertIn("Línea 2: tiene más columnas de las esperadas.", contexto.exception.detalles)

    def test_id_no_numerico_repetido_nombre_vacio_y_fecha_invalida(self):
        ruta = self.crear_csv(
            "varios.csv",
            "id,nombre,descripcion,estado,fecha_creacion\n"
            "x,A,,activo,2026-01-01T00:00:00Z\n"
            "2, ,,activo,2026-01-01T00:00:00Z\n"
            "3,C,,activo,ayer\n",
        )
        with self.assertRaises(ErrorInforme) as contexto:
            leer_entidades(ruta)
        detalles = " ".join(contexto.exception.detalles)
        self.assertIn("Línea 2: el id «x»", detalles)
        self.assertIn("Línea 3: el nombre está vacío", detalles)
        self.assertIn("Línea 4: la fecha_creacion «ayer»", detalles)

        repetido = self.crear_csv(
            "repetido.csv",
            "id,nombre,descripcion,estado,fecha_creacion\n"
            "1,A,,activo,2026-01-01T00:00:00Z\n1,B,,activo,2026-01-01T00:00:00Z\n",
        )
        with self.assertRaises(ErrorInforme) as contexto:
            leer_entidades(repetido)
        self.assertIn("El id 1 está repetido.", contexto.exception.detalles)

    # --- Estados ---

    def test_estados_invalidos_se_informan_todos_con_su_linea(self):
        salida = self.carpeta / "x.json"
        codigo, _, errores = ejecutar_main([str(CARPETA_EJEMPLOS / "invalido_estados.csv"), "-s", str(salida)])
        self.assertEqual(codigo, 1)
        self.assertIn("Se encontraron 2 errores", errores)
        self.assertIn("Línea 3: el estado «en reparacion» no es válido", errores)
        self.assertIn("Línea 4: el estado «ACTIVO » no es válido", errores)
        # No se genera un informe parcial.
        self.assertFalse(salida.exists())

    # --- Errores de lectura ---

    def test_archivo_que_no_es_utf8(self):
        ruta = self.carpeta / "latin1.csv"
        ruta.write_bytes("id,nombre,descripcion,estado,fecha_creacion\n1,Impresora láser,,activo,2026-01-01T00:00:00Z\n".encode("latin-1"))
        with self.assertRaises(ErrorInforme) as contexto:
            leer_entidades(ruta)
        self.assertIn("UTF-8", contexto.exception.mensaje)

    def test_error_de_lectura_del_sistema_operativo(self):
        ruta = self.crear_csv("sin_permiso.csv", "id\n")
        ruta.chmod(0o000)
        try:
            # Si se ejecuta como root (por ejemplo en Docker), los permisos no impiden leer.
            try:
                ruta.open().close()
                self.skipTest("El usuario actual puede leer archivos sin permiso (root).")
            except PermissionError:
                pass
            with self.assertRaises(ErrorInforme) as contexto:
                leer_entidades(ruta)
            self.assertIn("No se pudo leer el archivo", contexto.exception.mensaje)
        finally:
            ruta.chmod(0o644)

    def test_salida_que_es_una_carpeta(self):
        codigo, _, errores = ejecutar_main([str(CARPETA_EJEMPLOS / "activos_validos.csv"), "-s", str(self.carpeta)])
        self.assertEqual(codigo, 1)
        self.assertIn("La ruta de salida es una carpeta", errores)


class PruebasCoherenciaDeDatos(unittest.TestCase):
    """Comprueba que el CSV de ejemplo coincide con el JSON estático de React."""

    def test_csv_y_json_del_frontend_tienen_los_mismos_activos(self):
        with JSON_FRONTEND.open(encoding="utf-8") as archivo:
            datos_json = json.load(archivo)
        with (CARPETA_EJEMPLOS / "activos_validos.csv").open(encoding="utf-8", newline="") as archivo:
            datos_csv = list(csv.DictReader(archivo))

        self.assertEqual(len(datos_json), len(datos_csv))
        for fila_json, fila_csv in zip(datos_json, datos_csv):
            self.assertEqual(str(fila_json["id"]), fila_csv["id"])
            self.assertEqual(fila_json["nombre"], fila_csv["nombre"])
            # En CSV no existe el valor nulo: un null del JSON se guarda como celda vacía.
            self.assertEqual(fila_json["descripcion"] or "", fila_csv["descripcion"])
            self.assertEqual(fila_json["estado"], fila_csv["estado"])
            self.assertEqual(fila_json["fecha_creacion"], fila_csv["fecha_creacion"])


if __name__ == "__main__":
    unittest.main()
