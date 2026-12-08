"""Desafío lógico: las tres entidades con las descripciones más largas.

Uso desde la carpeta python/:
    python3 -m algoritmos.top_descripciones
(muestra un ejemplo con los activos del CSV de ejemplo).
"""

from typing import Dict, List, Optional

# Cantidad de entidades que se devuelven.
CANTIDAD_RESULTADOS = 3


def longitud_descripcion(entidad: Dict[str, object]) -> int:
    """Devuelve la longitud de la descripción de una entidad.

    - Si la descripción es None, no existe la clave o no es texto, mide 0.
    - Se ignoran los espacios al principio y al final, de modo que una
      descripción formada solo por espacios también mide 0 (mismo criterio
      que el informe CSV para las descripciones faltantes).
    """
    descripcion: Optional[object] = entidad.get("descripcion")
    if not isinstance(descripcion, str):
        return 0
    return len(descripcion.strip())


def top_descripciones_mas_largas(entidades: List[Dict[str, object]]) -> List[Dict[str, object]]:
    """Devuelve las tres entidades con las descripciones más largas, de mayor a menor.

    Casos:
        - Lista vacía: devuelve una lista vacía.
        - Una o dos entidades: devuelve todas, ordenadas de mayor a menor.
        - Tres o más: devuelve solo las tres con la descripción más larga.
        - Descripciones nulas, vacías o solo con espacios: miden 0. Si hacen
          falta para completar las tres posiciones, aparecen al final.
        - Empates: se conserva el orden en que aparecían en la lista original.

    La lista original no se modifica: sorted() crea una lista nueva.
    Los elementos devueltos son los mismos diccionarios de la entrada (no copias).

    Cómo funciona:
        sorted() ordena con el algoritmo Timsort, que es ESTABLE: si dos
        elementos tienen la misma clave, mantienen su orden relativo original.
        reverse=True invierte el criterio (de mayor a menor) sin perder esa
        estabilidad. Después, [:3] se queda con los tres primeros.

    Complejidad (n = número de entidades):
        - Tiempo: O(n log n), por la ordenación. Calcular cada longitud es
          O(L) para una descripción de L caracteres, de modo que, en rigor,
          es O(n log n + suma de las longitudes).
        - Espacio: O(n), por la nueva lista que crea sorted().

    Args:
        entidades: lista de diccionarios con, al menos, la clave "descripcion".

    Returns:
        Una lista nueva con hasta tres entidades.

    Ejemplo:
        >>> datos = [{"id": 1, "descripcion": "corta"},
        ...          {"id": 2, "descripcion": "bastante más larga"},
        ...          {"id": 3, "descripcion": None}]
        >>> [e["id"] for e in top_descripciones_mas_largas(datos)]
        [2, 1, 3]
    """
    ordenadas = sorted(entidades, key=longitud_descripcion, reverse=True)
    return ordenadas[:CANTIDAD_RESULTADOS]


if __name__ == "__main__":
    # Demostración con los activos del CSV de ejemplo.
    import csv
    from pathlib import Path

    ruta_csv = Path(__file__).resolve().parent.parent / "ejemplos" / "activos_validos.csv"
    with ruta_csv.open(encoding="utf-8-sig", newline="") as archivo:
        activos = list(csv.DictReader(archivo))

    print("Las tres descripciones más largas:")
    for posicion, activo in enumerate(top_descripciones_mas_largas(activos), start=1):
        print(f"{posicion}. [{activo['id']}] {activo['nombre']} ({longitud_descripcion(activo)} caracteres)")
