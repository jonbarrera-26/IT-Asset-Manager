"""Genera un informe JSON a partir de un archivo CSV de activos tecnológicos.

Uso:
    python3 reportes/generar_informe.py ejemplos/activos_validos.csv --salida salida/informe.json

El CSV debe tener exactamente las columnas de la entidad:
    id, nombre, descripcion, estado, fecha_creacion

Comportamiento ante registros incorrectos:
    El script revisa todas las filas y, si encuentra alguna inválida, muestra
    TODOS los errores con su número de línea y termina con código 1 sin
    generar el informe. Así ningún registro se omite en silencio y el informe
    nunca contiene datos parciales.

Códigos de salida:
    0  informe generado correctamente
    1  error en la ruta, la lectura o el contenido del CSV, o al escribir el informe
    2  argumentos de línea de comandos incorrectos (lo gestiona argparse)

Solo usa la biblioteca estándar de Python (compatible con Python 3.9 o superior).
"""

import argparse
import csv
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

# Columnas obligatorias, en el mismo orden que la entidad de la API.
COLUMNAS_REQUERIDAS = ["id", "nombre", "descripcion", "estado", "fecha_creacion"]

# Estados permitidos (iguales al enum de la base de datos).
ESTADOS_PERMITIDOS = ("activo", "inactivo")

# Ruta de salida si el usuario no indica otra.
SALIDA_PREDETERMINADA = "salida/informe_activos.json"


class ErrorInforme(Exception):
    """Error controlado: se muestra al usuario sin traza de Python.

    Puede contener una lista de errores (por ejemplo, uno por cada fila inválida).
    """

    def __init__(self, mensaje: str, detalles: Optional[List[str]] = None):
        super().__init__(mensaje)
        self.mensaje = mensaje
        self.detalles = detalles or []


def validar_ruta_entrada(ruta_texto: str) -> Path:
    """Comprueba que la ruta indicada sea un archivo CSV existente y legible.

    Devuelve la ruta como objeto Path o lanza ErrorInforme.
    """
    if not ruta_texto or not ruta_texto.strip():
        raise ErrorInforme("La ruta del archivo CSV está vacía.")

    ruta = Path(ruta_texto).expanduser()

    if not ruta.exists():
        raise ErrorInforme(f"El archivo no existe: {ruta}")
    if ruta.is_dir():
        raise ErrorInforme(f"La ruta es una carpeta, no un archivo: {ruta}")
    if ruta.suffix.lower() != ".csv":
        raise ErrorInforme(f"El archivo debe tener extensión .csv: {ruta}")

    return ruta


def descripcion_faltante(descripcion: Optional[str]) -> bool:
    """Indica si una descripción falta: es nula, vacía o solo contiene espacios."""
    return descripcion is None or descripcion.strip() == ""


def _validar_fila(fila: Dict[str, Optional[str]], numero_linea: int) -> List[str]:
    """Valida una fila del CSV y devuelve la lista de errores encontrados (vacía si es correcta)."""
    errores = []

    # DictReader guarda las columnas sobrantes bajo la clave None
    # y rellena con None las columnas que faltan.
    if None in fila:
        errores.append(f"Línea {numero_linea}: tiene más columnas de las esperadas.")
    if any(fila.get(columna) is None for columna in COLUMNAS_REQUERIDAS):
        errores.append(f"Línea {numero_linea}: tiene menos columnas de las esperadas.")
        return errores  # Sin todas las columnas no tiene sentido seguir validando.

    # id: entero positivo.
    id_texto = fila["id"].strip()
    if not id_texto.isdigit() or int(id_texto) <= 0:
        errores.append(f"Línea {numero_linea}: el id «{fila['id']}» no es un entero positivo.")

    # nombre: obligatorio.
    if fila["nombre"].strip() == "":
        errores.append(f"Línea {numero_linea}: el nombre está vacío.")

    # estado: solo los valores permitidos (se ignoran los espacios alrededor).
    if fila["estado"].strip() not in ESTADOS_PERMITIDOS:
        errores.append(
            f"Línea {numero_linea}: el estado «{fila['estado']}» no es válido "
            f"(permitidos: {', '.join(ESTADOS_PERMITIDOS)})."
        )

    # fecha_creacion: fecha ISO 8601, por ejemplo 2026-01-15T09:00:00Z.
    # En Python 3.9, fromisoformat no acepta la «Z» final; la cambiamos por +00:00.
    try:
        datetime.fromisoformat(fila["fecha_creacion"].strip().replace("Z", "+00:00"))
    except ValueError:
        errores.append(
            f"Línea {numero_linea}: la fecha_creacion «{fila['fecha_creacion']}» no tiene formato ISO 8601."
        )

    return errores


def leer_entidades(ruta: Path) -> List[Dict[str, object]]:
    """Lee el CSV, valida encabezados y filas, y devuelve la lista de entidades.

    - Acepta UTF-8 con o sin BOM (codificación «utf-8-sig»).
    - Lanza ErrorInforme si el archivo está vacío, no se puede leer,
      los encabezados no coinciden o alguna fila es inválida.
    """
    try:
        # newline="" es lo que recomienda el módulo csv para respetar saltos de línea dentro de comillas.
        with ruta.open(encoding="utf-8-sig", newline="") as archivo:
            lector = csv.DictReader(archivo)

            # Leer fieldnames obliga a leer la primera línea (encabezados).
            encabezados = lector.fieldnames
            if encabezados is None:
                raise ErrorInforme(f"El archivo está vacío (no tiene encabezados): {ruta}")

            encabezados_limpios = [encabezado.strip() for encabezado in encabezados]
            if sorted(encabezados_limpios) != sorted(COLUMNAS_REQUERIDAS):
                raise ErrorInforme(
                    "Los encabezados no coinciden con la entidad.",
                    [
                        f"Esperados: {', '.join(COLUMNAS_REQUERIDAS)}",
                        f"Encontrados: {', '.join(encabezados_limpios)}",
                    ],
                )
            # Usamos los encabezados sin espacios para acceder a las columnas.
            lector.fieldnames = encabezados_limpios

            entidades = []
            errores = []
            for fila in lector:
                # line_num es la línea física actual del archivo (la 1 son los encabezados).
                errores_fila = _validar_fila(fila, lector.line_num)
                if errores_fila:
                    errores.extend(errores_fila)
                    continue
                entidades.append(
                    {
                        "id": int(fila["id"]),
                        "nombre": fila["nombre"].strip(),
                        "descripcion": fila["descripcion"],
                        "estado": fila["estado"].strip(),
                        "fecha_creacion": fila["fecha_creacion"].strip(),
                    }
                )
    except UnicodeDecodeError:
        raise ErrorInforme(f"El archivo no está codificado en UTF-8: {ruta}")
    except csv.Error as error:
        raise ErrorInforme(f"El CSV tiene un formato incorrecto: {error}")
    except OSError as error:
        raise ErrorInforme(f"No se pudo leer el archivo: {error.strerror or error}")

    if errores:
        # Singular o plural según la cantidad de errores.
        resumen = "Se encontró 1 error" if len(errores) == 1 else f"Se encontraron {len(errores)} errores"
        raise ErrorInforme(f"{resumen} en el CSV; no se generó el informe.", errores)

    # Los ids deben ser únicos, igual que la clave primaria de la base de datos.
    ids_vistos = set()
    duplicados = []
    for entidad in entidades:
        if entidad["id"] in ids_vistos:
            duplicados.append(f"El id {entidad['id']} está repetido.")
        ids_vistos.add(entidad["id"])
    if duplicados:
        raise ErrorInforme("Hay ids repetidos en el CSV; no se generó el informe.", duplicados)

    return entidades


def generar_informe(entidades: List[Dict[str, object]]) -> Dict[str, object]:
    """Calcula los indicadores del informe a partir de las entidades ya validadas."""
    activas = [entidad for entidad in entidades if entidad["estado"] == "activo"]
    inactivas = [entidad for entidad in entidades if entidad["estado"] == "inactivo"]
    sin_descripcion = [entidad for entidad in entidades if descripcion_faltante(entidad["descripcion"])]

    return {
        "total_entidades": len(entidades),
        "entidades_activas": len(activas),
        "entidades_inactivas": len(inactivas),
        "entidades_con_descripcion_faltante": len(sin_descripcion),
        "lista_entidades_con_descripcion_faltante": [
            {"id": entidad["id"], "nombre": entidad["nombre"], "estado": entidad["estado"]}
            for entidad in sin_descripcion
        ],
    }


def escribir_informe(informe: Dict[str, object], ruta_salida: Path) -> None:
    """Guarda el informe como JSON legible (UTF-8, con sangría). Crea la carpeta si no existe."""
    if ruta_salida.is_dir():
        raise ErrorInforme(f"La ruta de salida es una carpeta: {ruta_salida}")
    try:
        ruta_salida.parent.mkdir(parents=True, exist_ok=True)
        with ruta_salida.open("w", encoding="utf-8") as archivo:
            # ensure_ascii=False conserva tildes y eñes legibles.
            json.dump(informe, archivo, ensure_ascii=False, indent=2)
            archivo.write("\n")
    except OSError as error:
        raise ErrorInforme(f"No se pudo escribir el informe: {error.strerror or error}")


def crear_parser() -> argparse.ArgumentParser:
    """Define los argumentos de línea de comandos."""
    parser = argparse.ArgumentParser(
        description="Genera un informe JSON a partir de un CSV de activos tecnológicos.",
    )
    parser.add_argument("entrada", help="Ruta del archivo CSV de entrada.")
    parser.add_argument(
        "-s",
        "--salida",
        default=SALIDA_PREDETERMINADA,
        help=f"Ruta del archivo JSON de salida (por defecto: {SALIDA_PREDETERMINADA}).",
    )
    return parser


def main(argumentos: Optional[List[str]] = None) -> int:
    """Punto de entrada. Devuelve el código de salida (0 = éxito, 1 = error)."""
    opciones = crear_parser().parse_args(argumentos)

    try:
        ruta_entrada = validar_ruta_entrada(opciones.entrada)
        entidades = leer_entidades(ruta_entrada)
        informe = generar_informe(entidades)
        ruta_salida = Path(opciones.salida).expanduser()
        escribir_informe(informe, ruta_salida)
    except ErrorInforme as error:
        # Los errores van a stderr para no mezclarse con la salida normal.
        print(f"Error: {error.mensaje}", file=sys.stderr)
        for detalle in error.detalles:
            print(f"  - {detalle}", file=sys.stderr)
        return 1

    if informe["total_entidades"] == 0:
        print("Aviso: el CSV tiene encabezados pero ningún registro; el informe tiene todos los contadores en 0.",
              file=sys.stderr)

    print(f"Informe generado en {ruta_salida} ({informe['total_entidades']} entidades).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
